"""Tests for kb.py. Every test builds a throwaway vault; the real notes are never touched.

Meaning-search tests run only where model2vec and its model are installed (skipped in CI).
"""
import hashlib
import json
import os
import sqlite3
import tempfile
import time
import unittest
from pathlib import Path

from kb import Embedder, Index, Searcher, brief, health, new_note

CONFIG = {
    'default_engine': 'Roblox', 'default_project': 'Library', 'stale_after_days': 180,
    'projects': {
        'Game A': {'name': 'Game A', 'aliases': ['gamea'], 'engine': 'Roblox', 'kind': 'project'},
        'Unity Game': {'name': 'Unity Game', 'aliases': [], 'engine': 'Unity', 'kind': 'project'},
        'Vendor': {'name': 'Vendor', 'aliases': [], 'engine': 'Roblox', 'kind': 'third-party', 'read_only': True},
    },
    'concepts': [['detect', 'detection', 'perception', 'aggro', 'sight'], ['ai', 'npc', 'enemy', 'enemies']],
}


def model_ready():
    return Embedder.get() is not None


class KbTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / '_tools').mkdir()
        (self.root / '_tools' / 'kb-config.json').write_text(json.dumps(CONFIG), encoding='utf-8')

    def note(self, rel, body, status='researched', extra=''):
        path = self.root / f'{rel}.md'
        path.parent.mkdir(parents=True, exist_ok=True)
        title = path.stem
        path.write_text(f'---\ntitle: {title}\ndate: 2026-11-02\ntags: [test]\nstatus: {status}\n{extra}---\n\n{body}',
                        encoding='utf-8')
        return path

    def index(self, model=False):
        ix = Index(self.root, use_model=model).open()
        self.addCleanup(ix.close)
        ix.sync()
        return ix

    def titles(self, hits):
        return [h['title'] for h in hits]

    # ---- search modes
    def test_keyword_search_ranks_title_and_reports_why(self):
        self.note('Data Saving', 'How to save player data with retries.')
        self.note('Other', 'Mentions data once.')
        hits = Searcher(self.index()).search('data saving', mode='keyword')
        self.assertEqual(hits[0]['title'], 'Data Saving')
        self.assertTrue(any('keyword' in w for w in hits[0]['why']))
        for key in ('title', 'path', 'excerpt', 'why', 'related', 'project', 'confidence'):
            self.assertIn(key, hits[0])

    def test_exact_phrase_search_finds_error_text(self):
        self.note('Errors', 'Seen in output: attempt to index nil with Position after death.')
        self.note('Noise', 'Index of nil things and attempts.')
        hits = Searcher(self.index()).search('"attempt to index nil with Position"')
        self.assertEqual(self.titles(hits), ['Errors'])

    def test_concept_expansion_finds_synonyms_without_model(self):
        self.note('NPC Perception', 'Use sight cones and aggro radius.')
        self.note('Shop', 'Sell items for coins.')
        hits = Searcher(self.index()).search('how do enemies detect players', mode='hybrid')
        self.assertEqual(hits[0]['title'], 'NPC Perception')

    @unittest.skipUnless(model_ready(), 'model2vec model not installed')
    def test_semantic_search_matches_meaning(self):
        self.note('Enemy Awareness', 'Guards notice intruders by line of sight and noise, then chase them.')
        self.note('Shop Prices', 'Price gamepasses between 49 and 499 Robux.')
        hits = Searcher(self.index(model=True)).search('how does a monster spot someone sneaking', mode='semantic')
        self.assertEqual(hits[0]['title'], 'Enemy Awareness')
        self.assertTrue(any(w.startswith('meaning') for w in hits[0]['why']))

    @unittest.skipUnless(model_ready(), 'model2vec model not installed')
    def test_hybrid_combines_keyword_and_meaning(self):
        self.note('Reload Timing', 'Reload takes 2 seconds; cancel it by sprinting.')
        self.note('Ammo Feel', 'Running out of bullets mid-fight should feel tense.')
        self.note('Lobby', 'Players wait here between rounds.')
        hits = Searcher(self.index(model=True)).search('reload and ammo pacing')
        self.assertEqual(set(self.titles(hits[:2])), {'Reload Timing', 'Ammo Feel'})

    # ---- graph
    def test_graph_links_backlinks_and_broken_links(self):
        self.note('Hub', 'See [[Leaf]] and [[Leaf|alias]] and [[Missing Note]].\n```\n[[Fake Link]]\n```')
        self.note('Leaf', 'Back to [[Hub#Section]].')
        self.note('Far', 'Links to [[Leaf]].')
        ix = self.index()
        hub, leaf = ix.resolve('Hub')[0], ix.resolve('Leaf')[0]
        out, back = ix.neighbors(hub)
        self.assertEqual(out, [leaf])
        self.assertEqual(back, [leaf])
        related = Searcher(ix).related(hub)
        self.assertIn('Far', [r['title'] for r in related['two_hops']])
        report = health(ix)
        self.assertEqual([b['target'] for b in report['broken_links']], ['Missing Note'])

    def test_ambiguous_link_prefers_same_top_folder(self):
        self.note('Game A/Open Questions', 'A questions.')
        self.note('Vendor/Open Questions', 'Vendor questions.')
        self.note('Game A/Home', 'See [[Open Questions]].')
        ix = self.index()
        home = ix.resolve('Game A/Home')[0]
        out, _ = ix.neighbors(home)
        self.assertEqual(ix.note_row(out[0])['path'], 'Game A/Open Questions.md')
        self.assertIn('open questions', health(ix, include_third_party=True)['duplicate_titles'])

    # ---- projects and engines
    def test_project_filter_and_aliases(self):
        self.note('Game A/Rarity Table', 'Weapon rarity odds for Game A.')
        self.note('Rarity Guide', 'General weapon rarity advice.')
        ix = self.index()
        hits = Searcher(ix).search('weapon rarity', project='gamea')
        self.assertEqual(self.titles(hits), ['Rarity Table'])
        self.assertEqual(hits[0]['project'], 'Game A')
        self.assertEqual(hits[0]['confidence'], 'documented')

    def test_engine_filter_keeps_unity_code_out_of_roblox(self):
        self.note('Unity Game/Enemy Detection', 'Use Physics.Raycast for enemy sight.\n```csharp\nvoid Update() {}\n```')
        self.note('Roblox Detection', 'Use workspace:Raycast for enemy sight.\n```lua\nlocal r = workspace:Raycast()\n```')
        ix = self.index()
        hits = Searcher(ix).search('enemy sight raycast', engine='Roblox')
        self.assertEqual(self.titles(hits), ['Roblox Detection'])
        unity = Searcher(ix).search('enemy sight raycast', engine='Unity')
        self.assertEqual(unity[0]['code_langs'], ['csharp'])

    def test_third_party_can_be_excluded_and_is_read_only(self):
        self.note('Vendor/Pathing', 'Pathfinding tips.')
        self.note('Pathing Notes', 'Pathfinding tips.')
        ix = self.index()
        self.assertEqual(self.titles(Searcher(ix).search('pathfinding', include_third_party=False)), ['Pathing Notes'])
        with self.assertRaises(ValueError):
            new_note(ix, 'Added', 'Vendor', [], 'untested', '')

    def test_confidence_from_status_and_override(self):
        self.note('A', 'alpha topic', status='verified')
        self.note('B', 'alpha topic', status='stub')
        self.note('C', 'alpha topic', status='researched', extra='confidence: deprecated\n')
        ix = self.index()
        rows = {h['title']: h['confidence'] for h in Searcher(ix).search('alpha topic')}
        self.assertEqual(rows, {'A': 'verified', 'B': 'stub', 'C': 'deprecated'})
        self.assertEqual(Searcher(ix).search('alpha topic')[0]['title'], 'A')

    # ---- retrieval
    def test_note_resolution_by_title_and_path(self):
        self.note('Folder/Thing', 'body')
        ix = self.index()
        self.assertEqual(len(ix.resolve('Thing')), 1)
        self.assertEqual(ix.resolve('folder/thing.md'), ix.resolve('Thing'))
        self.assertEqual(ix.resolve('Nope'), [])

    def test_brief_lists_sources(self):
        self.note('Game A/Daily Reward', 'Streak of seven days with grace.')
        self.note('Retention', 'Daily reward streaks raise return rate. See [[Daily Reward]].')
        text = brief(self.index(), 'daily reward streak', project='Game A', k=4)
        self.assertIn('`Retention.md`', text)
        self.assertIn('From project: Game A', text)

    # ---- indexing
    def test_incremental_index_detects_new_changed_deleted(self):
        self.note('One', 'first text')
        path_two = self.note('Two', 'second text')
        ix = self.index()
        self.assertEqual(ix.last_sync['added'], 2)
        info = ix.sync()
        self.assertEqual((info['added'], info['changed'], info['deleted']), (0, 0, 0))
        self.note('Three', 'third text')
        time.sleep(0.01)
        self.note('One', 'first text, now about zebras')
        path_two.unlink()
        info = ix.sync()
        self.assertEqual((info['added'], info['changed'], info['deleted']), (1, 1, 1))
        self.assertEqual(self.titles(Searcher(ix).search('zebras', mode='keyword')), ['One'])
        self.assertEqual(Searcher(ix).search('second', mode='keyword'), [])

    def test_touch_without_change_is_not_reindexed(self):
        path = self.note('Same', 'unchanged')
        ix = self.index()
        os.utime(path, (time.time() + 5, time.time() + 5))
        self.assertEqual(ix.sync()['changed'], 0)

    def test_corrupt_index_is_rebuilt(self):
        self.note('Kept', 'resilient note')
        ix = self.index()
        db_path = ix.db_path
        ix.close()
        for suffix in ('-wal', '-shm'):
            Path(str(db_path) + suffix).unlink(missing_ok=True)
        db_path.write_bytes(b'not a database' * 100)
        ix2 = Index(self.root, use_model=False).open()
        self.addCleanup(ix2.close)
        self.assertIn('unreadable', ix2.last_sync.get('reset', ''))
        ix2.sync()
        self.assertEqual(self.titles(Searcher(ix2).search('resilient')), ['Kept'])

    def test_indexing_changes_no_vault_files(self):
        self.note('Plain', 'text [[Missing]]')
        graphify = self.root / 'graphify-out'
        graphify.mkdir()
        (graphify / 'graph.json').write_text('{"nodes": []}', encoding='utf-8')

        def snapshot():
            return {p.relative_to(self.root).as_posix(): hashlib.sha1(p.read_bytes()).hexdigest()
                    for p in self.root.rglob('*') if p.is_file() and '.cache' not in p.parts}

        before = snapshot()
        ix = self.index()
        Searcher(ix).search('text')
        health(ix)
        self.assertEqual(snapshot(), before)

    def test_new_note_refuses_duplicates_and_passes_vault_check(self):
        from vault import check
        self.note('Guides/Guides MOC', 'Map.')
        self.note('00 Home', 'Home.')
        ix = self.index()
        path, _, moc = new_note(ix, 'Fresh Idea', 'Guides', ['design'], 'untested', '')
        self.assertTrue(path.is_file())
        self.assertEqual(moc, ['Guides MOC'])
        self.assertFalse(check(self.root)['errors'])
        ix.sync()
        with self.assertRaises(ValueError):
            new_note(ix, 'Fresh Idea', 'Guides', [], 'untested', '')

    # ---- scale
    def test_large_vault_performance(self):
        words = 'alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu'.split()
        for i in range(2000):
            body = ' '.join(words[(i + j) % len(words)] for j in range(60)) + f' unique{i} [[Note {i // 2}]]'
            (self.root / f'Note {i}.md').write_text(f'---\ntitle: Note {i}\n---\n\n## Part\n{body}\n', encoding='utf-8')
        start = time.perf_counter()
        ix = self.index()
        build = time.perf_counter() - start
        start = time.perf_counter()
        hits = Searcher(ix).search('unique1234 gamma')
        query = time.perf_counter() - start
        start = time.perf_counter()
        ix.sync()
        resync = time.perf_counter() - start
        self.assertEqual(hits[0]['title'], 'Note 1234')
        self.assertLess(build, 60)
        self.assertLess(query, 2)
        self.assertLess(resync, 5)


class SqliteCheck(unittest.TestCase):
    def test_fts5_available(self):
        sqlite3.connect(':memory:').execute('CREATE VIRTUAL TABLE t USING fts5(x)')


if __name__ == '__main__':
    unittest.main()
