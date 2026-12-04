"""Vault knowledge base: cached index plus hybrid (keyword + meaning + link graph) search. Python 3.10+.

The Markdown notes stay the source of truth. The index is a disposable SQLite cache in .cache/kb/
that updates only the notes that changed since the last run. Meaning search uses the optional
model2vec package (potion-base-8M, runs offline on CPU); without it, searches fall back to keyword
search widened by the concept groups in kb-config.json.

Run from anywhere:  python _tools/kb.py search "how do enemies detect the player"
See _tools/README.md and "10 Reference Workflows/Vault Tools and Evidence.md".
"""
import argparse
import datetime as dt
import hashlib
import json
import math
import os
import re
import sqlite3
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from vault import EXCLUDED, ROOT, prose, read_section  # noqa: E402

INDEX_VERSION = '3'
MODEL_NAME = 'minishlab/potion-base-8M'
SKIP_DIRS = set(EXCLUDED) | {'.trash', 'node_modules'}
CHUNK_CHARS = 1800
CONFIDENCE = {'verified': 'verified', 'researched': 'documented', 'documented': 'documented',
              'untested': 'experimental', 'experimental': 'experimental', 'stub': 'stub',
              'deprecated': 'deprecated', 'outdated': 'deprecated'}
CONFIDENCE_WEIGHT = {'verified': 1.15, 'documented': 1.05, 'unspecified': 1.0, 'experimental': 0.95,
                     'stub': 0.7, 'deprecated': 0.5}
RRF_K = 60
WIKILINK = re.compile(r'(!?)\[\[([^\]\n]+)\]\]')
FENCE_LANG = re.compile(r'^[ \t]*(?:`{3,}|~{3,})[ \t]*([A-Za-z0-9_+#-]+)[ \t]*\r?$', re.M)
INLINE_TAG = re.compile(r'(?<![\w&/#])#([A-Za-z][\w/-]{1,40})')


# ---------------------------------------------------------------- parsing

def load_config(root):
    for path in (root / '_tools' / 'kb-config.json', Path(__file__).resolve().parent / 'kb-config.json'):
        if path.is_file():
            return json.loads(path.read_text(encoding='utf-8'))
    return {'projects': {}, 'concepts': []}


def frontmatter(text):
    """Tiny YAML subset reader (key: value, key: [a, b], key:\\n  - a). No dependency."""
    match = re.match(r'\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)', text, re.S)
    if not match:
        return {}, text
    meta, key = {}, None
    for line in match[1].splitlines():
        item = re.match(r'^\s*-\s+(.*)$', line)
        if item and key:
            if not isinstance(meta.get(key), list):
                meta[key] = []
            meta[key].append(item[1].strip().strip('"\''))
            continue
        name, sep, value = line.partition(':')
        if not sep or line[:1].isspace():
            continue
        key, value = name.strip(), value.strip()
        if value.startswith('[') and value.endswith(']'):
            meta[key] = [v.strip().strip('"\'') for v in value[1:-1].split(',') if v.strip()]
        else:
            meta[key] = value.strip('"\'')
    return meta, text[match.end():]


def as_list(value):
    if not value:
        return []
    return value if isinstance(value, list) else [v.strip() for v in str(value).split(',') if v.strip()]


def tokens(text):
    return re.findall(r'[a-z0-9]+', text.casefold())


def chunk_body(title, body):
    """Split a note into heading sections; long sections split on paragraphs."""
    clean = prose(body)
    parts, stack, current = [], [], []

    def flush():
        text = '\n'.join(current).strip()
        if text:
            parts.append((' > '.join(stack), text))

    for line in clean.splitlines():
        heading = re.match(r'^(#{1,6})\s+(.+?)\s*#*$', line)
        if heading:
            flush()
            current = []
            level = len(heading[1])
            stack = stack[:level - 1] + [heading[2].strip()]
            continue
        current.append(line)
    flush()
    chunks = []
    for heading, text in parts or [('', title)]:
        while len(text) > CHUNK_CHARS:
            cut = text.rfind('\n\n', 0, CHUNK_CHARS)
            cut = cut if cut > CHUNK_CHARS // 3 else CHUNK_CHARS
            chunks.append((heading, text[:cut].strip()))
            text = text[cut:].strip()
        if text:
            chunks.append((heading, text))
    return chunks


def classify(rel, meta, config):
    top = rel.split('/', 1)[0] if '/' in rel else ''
    project_cfg = config.get('projects', {}).get(top, {})
    project = meta.get('project') or project_cfg.get('name') or config.get('default_project', 'Vault')
    engine = meta.get('engine') or project_cfg.get('engine') or config.get('default_engine', '')
    status = str(meta.get('status', '')).casefold()
    confidence = str(meta.get('confidence', '')).casefold() or CONFIDENCE.get(status, 'unspecified')
    if confidence not in CONFIDENCE_WEIGHT:
        confidence = CONFIDENCE.get(confidence, 'unspecified')
    kind = project_cfg.get('kind') or ('template' if top == '_Templates' else 'reference')
    if rel.split('/', 1)[0] == '_Templates':
        kind = 'template'
    return project, engine, confidence, kind


def parse_note(root, path, config):
    raw = path.read_bytes()
    text = raw.decode('utf-8-sig', errors='replace').replace('\r\n', '\n')
    meta, body = frontmatter(text)
    rel = path.relative_to(root).as_posix()
    title = path.stem
    project, engine, confidence, kind = classify(rel, meta, config)
    clean = prose(body)
    tags = set(t.casefold() for t in as_list(meta.get('tags')))
    tags |= {t.casefold() for t in INLINE_TAG.findall(clean)}
    related = as_list(meta.get('related_projects'))
    summary = next((p.strip() for p in clean.split('\n\n')
                    if p.strip() and not p.lstrip().startswith(('#', '|', 'Links:', '>', '---'))), '')
    links = []
    navigable = re.sub(r'`[^`\n]*`', '', clean)
    for bang, target in WIKILINK.findall(navigable):
        target = target.split('|')[0].split('#')[0].strip()
        if target:
            links.append((target, 'embed' if bang else 'link'))
    return {
        'path': rel, 'title': title, 'folder': str(Path(rel).parent.as_posix()), 'project': project,
        'related_projects': related, 'engine': engine, 'status': str(meta.get('status', 'unspecified')),
        'confidence': confidence, 'kind': kind, 'tags': sorted(tags), 'date': str(meta.get('updated') or meta.get('date') or ''),
        'sha': hashlib.sha1(raw).hexdigest(), 'summary': re.sub(r'\s+', ' ', summary)[:400],
        'code_langs': sorted({m.casefold() for m in FENCE_LANG.findall(body)}),
        'meta': meta, 'chunks': chunk_body(title, body), 'links': links,
    }


def walk(root):
    """Yield (markdown files, attachment names) without descending into skipped folders."""
    notes, files = [], set()
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for name in filenames:
            path = Path(dirpath) / name
            rel = path.relative_to(root).as_posix()
            files.add(rel)
            if name.endswith('.md'):
                notes.append(path)
    return sorted(notes), files


# ---------------------------------------------------------------- embeddings

class Embedder:
    """Lazy model2vec wrapper. available is False when the package or model is missing."""
    _model = None
    _tried = False

    @classmethod
    def get(cls):
        if not cls._tried:
            cls._tried = True
            if os.environ.get('KB_NO_MODEL'):
                return None
            try:
                import warnings
                warnings.filterwarnings('ignore')
                from model2vec import StaticModel
                previous = os.environ.get('HF_HUB_OFFLINE')
                os.environ['HF_HUB_OFFLINE'] = '1'
                try:
                    cls._model = StaticModel.from_pretrained(MODEL_NAME)
                except Exception:
                    if previous is None:
                        os.environ.pop('HF_HUB_OFFLINE', None)
                    else:
                        os.environ['HF_HUB_OFFLINE'] = previous
                    cls._model = StaticModel.from_pretrained(MODEL_NAME)
            except Exception:
                cls._model = None
        return cls._model

    @classmethod
    def name(cls):
        return MODEL_NAME if cls.get() is not None else ''

    @classmethod
    def encode(cls, texts):
        import numpy as np
        vectors = cls.get().encode(list(texts))
        vectors = np.asarray(vectors, dtype='float32')
        norms = np.linalg.norm(vectors, axis=1, keepdims=True)
        norms[norms == 0] = 1
        return (vectors / norms).astype('float16')


def to_blob(vec):
    return None if vec is None else vec.tobytes()


def from_blob(blob):
    import numpy as np
    return np.frombuffer(blob, dtype='float16').astype('float32')


# ---------------------------------------------------------------- index

SCHEMA = """
CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE IF NOT EXISTS notes(id INTEGER PRIMARY KEY, path TEXT UNIQUE, title TEXT, folder TEXT, project TEXT,
  related_projects TEXT, engine TEXT, status TEXT, confidence TEXT, kind TEXT, tags TEXT, date TEXT, mtime REAL,
  size INTEGER, sha TEXT, summary TEXT, code_langs TEXT, meta_json TEXT, vec BLOB);
CREATE TABLE IF NOT EXISTS chunks(id INTEGER PRIMARY KEY, note_id INTEGER, ord INTEGER, heading TEXT, text TEXT, vec BLOB);
CREATE INDEX IF NOT EXISTS chunks_note ON chunks(note_id);
CREATE VIRTUAL TABLE IF NOT EXISTS chunks_fts USING fts5(title, heading, tags, body, tokenize='porter unicode61');
CREATE TABLE IF NOT EXISTS raw_links(src INTEGER, target TEXT, kind TEXT);
CREATE INDEX IF NOT EXISTS raw_links_src ON raw_links(src);
CREATE TABLE IF NOT EXISTS links(src INTEGER, dst INTEGER, target TEXT, kind TEXT, status TEXT);
CREATE INDEX IF NOT EXISTS links_src ON links(src);
CREATE INDEX IF NOT EXISTS links_dst ON links(dst);
"""


class Index:
    def __init__(self, root=ROOT, db_path=None, use_model=True):
        self.root = Path(root).resolve()
        self.config = load_config(self.root)
        self.db_path = Path(db_path) if db_path else self.root / '.cache' / 'kb' / 'index.sqlite'
        self.use_model = use_model
        self.db = None
        self.last_sync = {}

    # -- lifecycle
    def open(self):
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        try:
            self._connect()
            self.db.execute('SELECT count(*) FROM notes').fetchone()
            self.db.execute("SELECT count(*) FROM chunks_fts").fetchone()
        except sqlite3.DatabaseError:
            self.reset('index was unreadable; rebuilt')
        signature = hashlib.sha1(json.dumps(self.config, sort_keys=True).encode()).hexdigest()
        if self.get_meta('version') != INDEX_VERSION or self.get_meta('config') != signature:
            if not self.last_sync.get('reset'):
                self.reset('index format or config changed')
            self.set_meta('version', INDEX_VERSION)
            self.set_meta('config', signature)
        return self

    def _connect(self):
        self.db = sqlite3.connect(self.db_path)
        self.db.execute('PRAGMA journal_mode=WAL')
        self.db.executescript(SCHEMA)

    def reset(self, reason=''):
        if self.db:
            self.db.close()
        for suffix in ('', '-wal', '-shm'):
            p = Path(str(self.db_path) + suffix)
            if p.exists():
                p.unlink()
        self._connect()
        self.last_sync['reset'] = reason

    def close(self):
        if self.db:
            self.db.close()
            self.db = None

    def get_meta(self, key):
        row = self.db.execute('SELECT value FROM meta WHERE key=?', (key,)).fetchone()
        return row[0] if row else None

    def set_meta(self, key, value):
        self.db.execute('INSERT OR REPLACE INTO meta VALUES(?,?)', (key, value))

    # -- sync
    def sync(self, force=False):
        started = time.perf_counter()
        paths, files = walk(self.root)
        known = {row[1]: row for row in self.db.execute('SELECT id, path, mtime, size, sha FROM notes')}
        seen, added, changed = set(), [], []
        model = Embedder.get() if self.use_model else None
        model_name = MODEL_NAME if model is not None else ''
        reembed_all = model_name and self.get_meta('embed_model') != model_name
        for path in paths:
            rel = path.relative_to(self.root).as_posix()
            seen.add(rel)
            stat = path.stat()
            row = known.get(rel)
            if row and not force and row[2] == stat.st_mtime and row[3] == stat.st_size:
                continue
            note = parse_note(self.root, path, self.config)
            if row and not force and row[4] == note['sha']:
                self.db.execute('UPDATE notes SET mtime=?, size=? WHERE id=?', (stat.st_mtime, stat.st_size, row[0]))
                continue
            note['mtime'], note['size'] = stat.st_mtime, stat.st_size
            (changed if row else added).append(note)
        deleted = [row for rel, row in known.items() if rel not in seen]
        with self.db:
            for row in deleted:
                self._remove(row[0])
            for note in added + changed:
                self._store(note, known.get(note['path']))
            if reembed_all:
                self._embed_where('1=1')
            elif model_name:
                self._embed_where('vec IS NULL')
            self.set_meta('embed_model', model_name if (reembed_all or model_name) else (self.get_meta('embed_model') or ''))
            if added or changed or deleted or force or self.get_meta('files') != str(len(files)):
                self._resolve_links(files)
                self.set_meta('files', str(len(files)))
        self.last_sync.update({'added': len(added), 'changed': len(changed), 'deleted': len(deleted),
                               'notes': len(seen), 'seconds': round(time.perf_counter() - started, 2),
                               'embed_model': model_name or None})
        return self.last_sync

    def _remove(self, note_id):
        for (cid,) in self.db.execute('SELECT id FROM chunks WHERE note_id=?', (note_id,)).fetchall():
            self.db.execute('DELETE FROM chunks_fts WHERE rowid=?', (cid,))
        self.db.execute('DELETE FROM chunks WHERE note_id=?', (note_id,))
        self.db.execute('DELETE FROM raw_links WHERE src=?', (note_id,))
        self.db.execute('DELETE FROM notes WHERE id=?', (note_id,))

    def _store(self, note, previous):
        if previous:
            self._remove(previous[0])
        cur = self.db.execute(
            'INSERT INTO notes(path,title,folder,project,related_projects,engine,status,confidence,kind,tags,date,'
            'mtime,size,sha,summary,code_langs,meta_json) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
            (note['path'], note['title'], note['folder'], note['project'], json.dumps(note['related_projects']),
             note['engine'], note['status'], note['confidence'], note['kind'], ' '.join(note['tags']), note['date'],
             note['mtime'], note['size'], note['sha'], note['summary'], ' '.join(note['code_langs']),
             json.dumps(note['meta'], ensure_ascii=False, default=str)))
        note_id = cur.lastrowid
        tags = ' '.join(note['tags'])
        for ord_, (heading, text) in enumerate(note['chunks']):
            cid = self.db.execute('INSERT INTO chunks(note_id, ord, heading, text) VALUES(?,?,?,?)',
                                  (note_id, ord_, heading, text)).lastrowid
            self.db.execute('INSERT INTO chunks_fts(rowid,title,heading,tags,body) VALUES(?,?,?,?,?)',
                            (cid, note['title'], heading, tags, text))
        self.db.executemany('INSERT INTO raw_links VALUES(?,?,?)', [(note_id, t, k) for t, k in note['links']])

    def _embed_where(self, where):
        import numpy as np
        rows = self.db.execute(
            f'SELECT c.id, c.note_id, n.title, c.heading, c.text FROM chunks c JOIN notes n ON n.id=c.note_id '
            f'WHERE c.{where}' if where != '1=1' else
            'SELECT c.id, c.note_id, n.title, c.heading, c.text FROM chunks c JOIN notes n ON n.id=c.note_id').fetchall()
        if not rows:
            return
        touched = set()
        for start in range(0, len(rows), 512):
            batch = rows[start:start + 512]
            vectors = Embedder.encode(f'{t}. {h}. {x[:1200]}' for _, _, t, h, x in batch)
            self.db.executemany('UPDATE chunks SET vec=? WHERE id=?',
                                [(to_blob(v), r[0]) for v, r in zip(vectors, batch)])
            touched.update(r[1] for r in batch)
        for note_id in touched:
            vecs = [from_blob(b) for (b,) in self.db.execute('SELECT vec FROM chunks WHERE note_id=? AND vec IS NOT NULL', (note_id,))]
            if vecs:
                mean = np.mean(vecs, axis=0)
                mean /= (np.linalg.norm(mean) or 1)
                self.db.execute('UPDATE notes SET vec=? WHERE id=?', (to_blob(mean.astype('float16')), note_id))

    def _resolve_links(self, files):
        notes = self.db.execute('SELECT id, path, title FROM notes').fetchall()
        by_name, by_path, path_of = defaultdict(list), {}, {}
        for nid, path, title in notes:
            by_name[title.casefold()].append(nid)
            by_path[path.casefold()] = nid
            by_path[path[:-3].casefold()] = nid
            path_of[nid] = path
        attachments = defaultdict(list)
        for rel in files:
            if not rel.endswith('.md'):
                attachments[rel.rsplit('/', 1)[-1].casefold()].append(rel)
                attachments[rel.casefold()].append(rel)
        self.db.execute('DELETE FROM links')
        out = []
        for src, target, kind in self.db.execute('SELECT src, target, kind FROM raw_links').fetchall():
            key = target.casefold()
            if key in by_path:
                out.append((src, by_path[key], target, kind, 'ok'))
                continue
            name = key.rsplit('/', 1)[-1]
            name = name[:-3] if name.endswith('.md') else name
            candidates = [n for n in by_name.get(name, []) if path_of[n].casefold()[:-3].endswith(key)] or by_name.get(name, [])
            if len(candidates) > 1:
                top = path_of[src].split('/', 1)[0]
                same = [n for n in candidates if path_of[n].split('/', 1)[0] == top]
                candidates = same if len(same) == 1 else candidates
            if len(candidates) == 1:
                out.append((src, candidates[0], target, kind, 'ok'))
            elif len(candidates) > 1:
                out.append((src, candidates[0], target, kind, 'ambiguous'))
            elif key in attachments or key.rsplit('/', 1)[-1] in attachments:
                out.append((src, None, target, 'attachment', 'ok'))
            else:
                out.append((src, None, target, kind, 'broken'))
        self.db.executemany('INSERT INTO links VALUES(?,?,?,?,?)', out)

    # -- lookups
    def note_row(self, note_id):
        cols = ('id', 'path', 'title', 'folder', 'project', 'related_projects', 'engine', 'status', 'confidence',
                'kind', 'tags', 'date', 'summary', 'code_langs')
        row = self.db.execute(f'SELECT {", ".join(cols)} FROM notes WHERE id=?', (note_id,)).fetchone()
        return dict(zip(cols, row)) if row else None

    def resolve(self, name):
        """Note ids matching an exact title or vault-relative path (case-insensitive)."""
        key = name.strip().replace('\\', '/').casefold()
        key = key[:-3] if key.endswith('.md') else key
        rows = self.db.execute('SELECT id FROM notes WHERE lower(title)=? OR lower(substr(path,1,length(path)-3))=?',
                               (key, key)).fetchall()
        if not rows:
            rows = self.db.execute("SELECT id FROM notes WHERE lower(path) LIKE ?", (f'%/{key}.md',)).fetchall()
        return [r[0] for r in rows]

    def neighbors(self, note_id):
        out = self.db.execute("SELECT DISTINCT dst FROM links WHERE src=? AND dst IS NOT NULL AND dst!=src", (note_id,)).fetchall()
        back = self.db.execute("SELECT DISTINCT src FROM links WHERE dst=? AND src!=dst", (note_id,)).fetchall()
        return [r[0] for r in out], [r[0] for r in back]

    def degree(self, note_id):
        """Distinct notes linked to or from this one."""
        out, back = self.neighbors(note_id)
        return len(set(out) | set(back))


# ---------------------------------------------------------------- search

def match_project(config, value):
    if not value:
        return None
    key = value.casefold().strip()
    for folder, cfg in config.get('projects', {}).items():
        names = [cfg.get('name', ''), folder] + cfg.get('aliases', [])
        if any(key == n.casefold() for n in names):
            return cfg.get('name', folder)
    return value


def expand_terms(config, query_tokens):
    extra = []
    stems = {t.rstrip('s') for t in query_tokens}
    for group in config.get('concepts', []):
        if any(w in query_tokens or w.rstrip('s') in stems for w in group):
            extra += [w for w in group if w not in query_tokens and w.rstrip('s') not in stems]
    seen = set()
    return [w for w in extra if not (w in seen or seen.add(w))][:24]


def fts_query(terms):
    safe = [t.replace('"', '') for t in terms if t]
    return ' OR '.join(f'"{t}"' for t in safe)


def excerpt(text, terms, size=280):
    flat = re.sub(r'\s+', ' ', text).strip()
    if len(flat) <= size:
        return flat
    best, best_score = 0, -1
    lowered = flat.casefold()
    for match in re.finditer(r'(?:^|(?<=[.!?:]\s))', flat):
        window = lowered[match.start():match.start() + size]
        score = sum(window.count(t) for t in terms)
        if score > best_score:
            best, best_score = match.start(), score
    snippet = flat[best:best + size]
    return ('… ' if best else '') + snippet.rsplit(' ', 1)[0] + ' …'


class Searcher:
    def __init__(self, index):
        self.ix = index
        self.db = index.db
        self.config = index.config
        self._matrix = None

    def _keyword(self, terms, limit=200, phrase=None):
        if phrase:
            rows = self.db.execute(
                'SELECT id, note_id, text FROM chunks WHERE instr(lower(text), ?) > 0 LIMIT ?',
                (phrase.casefold(), limit)).fetchall()
            return [(cid, nid, 1.0) for cid, nid, _ in rows]
        q = fts_query(terms)
        if not q:
            return []
        rows = self.db.execute(
            'SELECT f.rowid, c.note_id, bm25(chunks_fts, 8.0, 3.0, 4.0, 1.0) AS s FROM chunks_fts f '
            'JOIN chunks c ON c.id=f.rowid WHERE chunks_fts MATCH ? ORDER BY s LIMIT ?', (q, limit)).fetchall()
        return [(cid, nid, -s) for cid, nid, s in rows]

    def _semantic(self, query, limit=200):
        if Embedder.get() is None or not self.ix.get_meta('embed_model'):
            return []
        import numpy as np
        if self._matrix is None:
            rows = self.db.execute('SELECT id, note_id, vec FROM chunks WHERE vec IS NOT NULL').fetchall()
            if not rows:
                return []
            self._ids = [(r[0], r[1]) for r in rows]
            self._matrix = np.vstack([np.frombuffer(r[2], dtype='float16') for r in rows]).astype('float32')
        qv = Embedder.encode([query])[0].astype('float32')
        sims = self._matrix @ qv
        top = np.argsort(-sims)[:limit]
        return [(self._ids[i][0], self._ids[i][1], float(sims[i])) for i in top]

    def search(self, query, mode='hybrid', k=8, project=None, engine=None, include_third_party=True,
               expand=False, include_templates=False):
        query = query.strip()
        phrase = query[1:-1] if len(query) > 2 and query[0] == query[-1] == '"' else None
        q_tokens = tokens(phrase or query)
        if not q_tokens:
            return []
        project = match_project(self.config, project)
        lists, notes_best_chunk, sem_scores, kw_terms = {}, {}, {}, defaultdict(set)
        semantic_used = False

        allowed = {}

        def ok(nid):
            if nid not in allowed:
                row = self.ix.note_row(nid)
                allowed[nid] = row if row and self._allowed(row, project, engine, include_third_party,
                                                            include_templates) else None
            return allowed[nid] is not None

        filtered = bool(project or engine or not include_third_party)
        pool = 2000 if filtered else 200

        def add(name, hits, weight):
            ranked, seen = [], set()
            top = max((score for _, _, score in hits), default=0) or 1
            for cid, nid, score in hits:
                if nid in seen or not ok(nid):
                    continue
                seen.add(nid)
                ranked.append((nid, max(0.0, min(1.0, score / top))))
                notes_best_chunk.setdefault(nid, (cid, name))
                if name == 'meaning':
                    sem_scores[nid] = score
            lists[name] = (ranked, weight)

        if mode in ('hybrid', 'keyword'):
            add('keyword', self._keyword(q_tokens, limit=pool, phrase=phrase), 1.0)
        if mode in ('hybrid', 'semantic') and not phrase:
            sem = self._semantic(query, limit=pool * 4)
            semantic_used = bool(sem)
            if sem:
                add('meaning', sem, 1.0)
        extra = []
        if (mode == 'hybrid' or (mode == 'semantic' and not semantic_used)) and not phrase:
            extra = expand_terms(self.config, set(q_tokens))
            if extra:
                add('related terms', self._keyword(extra, limit=pool), 0.35 if semantic_used or mode == 'hybrid' else 1.0)
        if mode == 'semantic' and not semantic_used and 'related terms' not in lists:
            add('keyword', self._keyword(q_tokens, limit=pool), 1.0)

        fused, why = defaultdict(float), defaultdict(list)
        for name, (ranked, weight) in lists.items():
            for rank, (nid, strength) in enumerate(ranked[:150]):
                # Reciprocal rank fusion, scaled by how strong the hit is within its own list.
                fused[nid] += weight * (0.5 + 0.5 * strength) / (RRF_K + rank)
                if rank < 20:
                    why[nid].append(f'{name} #{rank + 1}')
        rows = {}
        for nid in list(fused):
            row = allowed[nid]
            rows[nid] = row
            title_tokens = set(tokens(row['title']))
            hit = len(set(q_tokens) & title_tokens)
            boost = 1 + 0.25 * hit / max(len(set(q_tokens)), 1)
            boost *= CONFIDENCE_WEIGHT.get(row['confidence'], 1.0)
            tag_hit = set(q_tokens) & set(tokens(row['tags']))
            if tag_hit:
                boost *= 1.1
                why[nid].append('tags: ' + ', '.join(sorted(tag_hit)))
            if row['kind'] == 'template':
                boost *= 0.6
            fused[nid] *= boost
        # Graph boost: notes linked to two or more of the leading results are probably central.
        leaders = sorted(fused, key=fused.get, reverse=True)[:6]
        link_counts = Counter()
        lead_titles = {}
        for nid in leaders:
            out, back = self.ix.neighbors(nid)
            lead_titles[nid] = rows[nid]['title']
            for other in set(out) | set(back):
                link_counts[other] += 1
        top_score = fused[leaders[0]] if leaders else 0
        for other, count in link_counts.items():
            if phrase:
                break
            if other in fused and count >= 1 and other not in leaders[:1]:
                hub = max(1.0, math.log2(max(self.ix.degree(other), 1) / 4))  # hubs link to everything
                fused[other] += 0.06 * top_score * count / hub
                why[other].append(f'linked with {count} top result(s)')
            elif expand and other not in fused and count >= 2:
                row = self.ix.note_row(other)
                if row and self._allowed(row, project, engine, include_third_party, include_templates):
                    rows[other] = row
                    fused[other] = 0.25 * top_score * count / 6
                    why[other].append(f'graph: linked with {count} top results')
        ranked = sorted(fused, key=lambda n: (-fused[n], rows[n]['path']))[:k]
        results = []
        all_terms = [t.casefold() for t in q_tokens + extra[:8]]
        for nid in ranked:
            row = rows[nid]
            cid = notes_best_chunk.get(nid, (None,))[0]
            chunk = self.db.execute('SELECT heading, text FROM chunks WHERE id=?', (cid,)).fetchone() if cid else None
            if not chunk:
                chunk = self.db.execute('SELECT heading, text FROM chunks WHERE note_id=? ORDER BY ord LIMIT 1', (nid,)).fetchone() or ('', '')
            out, back = self.ix.neighbors(nid)
            related = [self.ix.note_row(n)['title'] for n in (out + back)[:40]]
            related = sorted(set(related), key=related.index)[:5]
            reasons = why[nid] + ([f'meaning {sem_scores[nid]:.2f}'] if nid in sem_scores else [])
            results.append({
                'title': row['title'], 'path': row['path'], 'section': chunk[0], 'excerpt': excerpt(chunk[1], all_terms),
                'why': reasons, 'related': related, 'project': row['project'], 'engine': row['engine'],
                'confidence': row['confidence'], 'status': row['status'], 'kind': row['kind'],
                'code_langs': row['code_langs'].split(), 'score': round(fused[nid] * 1000, 2),
            })
        return results

    @staticmethod
    def _allowed(row, project, engine, include_third_party, include_templates):
        if project and row['project'].casefold() != project.casefold() and \
                project.casefold() not in [p.casefold() for p in json.loads(row['related_projects'] or '[]')]:
            return False
        if engine and row['engine'] and row['engine'].casefold() != engine.casefold():
            return False
        if not include_third_party and row['kind'] == 'third-party':
            return False
        if not include_templates and row['kind'] == 'template':
            return False
        return True

    def related(self, note_id, k=8):
        """Direct links (out/back), two-hop links, and similar-but-unlinked notes (flagged as suggestions)."""
        out, back = self.ix.neighbors(note_id)
        direct = set(out) | set(back)
        two_hop = Counter()
        for n in direct:
            o, b = self.ix.neighbors(n)
            for m in set(o) | set(b):
                if m != note_id and m not in direct:
                    two_hop[m] += 1
        similar = []
        vec = self.db.execute('SELECT vec FROM notes WHERE id=?', (note_id,)).fetchone()
        if vec and vec[0]:
            import numpy as np
            rows = self.db.execute('SELECT id, vec FROM notes WHERE vec IS NOT NULL AND id!=?', (note_id,)).fetchall()
            if rows:
                mat = np.vstack([np.frombuffer(r[1], dtype='float16') for r in rows]).astype('float32')
                sims = mat @ from_blob(vec[0])
                for i in np.argsort(-sims)[:k * 3]:
                    if rows[i][0] not in direct:
                        similar.append((rows[i][0], float(sims[i])))
                similar = similar[:k]
        title = lambda n: self.ix.note_row(n)  # noqa: E731
        return {
            'links_to': [title(n) for n in out],
            'linked_from': [title(n) for n in back],
            'two_hops': [dict(title(n), via=c) for n, c in two_hop.most_common(k)],
            'similar_unlinked': [dict(title(n), similarity=round(s, 3)) for n, s in similar],
        }


# ---------------------------------------------------------------- health

def health(ix, include_third_party=False):
    db = ix.db
    rows = {r[0]: r for r in db.execute('SELECT id, path, title, kind, confidence, date, status, vec FROM notes')}
    keep = {i for i, r in rows.items() if include_third_party or r[3] != 'third-party'}
    report = {}
    report['broken_links'] = [
        {'note': rows[s][1], 'target': t} for s, t in
        db.execute("SELECT src, target FROM links WHERE status='broken'") if s in keep]
    report['ambiguous_links'] = [
        {'note': rows[s][1], 'target': t} for s, t in
        db.execute("SELECT src, target FROM links WHERE status='ambiguous'") if s in keep]
    linked = {r[0] for r in db.execute('SELECT src FROM links WHERE dst IS NOT NULL')} | \
             {r[0] for r in db.execute('SELECT dst FROM links WHERE dst IS NOT NULL')}
    report['orphans'] = sorted(rows[i][1] for i in keep if i not in linked and rows[i][3] not in ('template',)
                               and not rows[i][1].split('/')[-1] in ('README.md', 'CHANGELOG.md', 'AGENTS.md', 'CLAUDE.md', 'LICENSE.md'))
    titles = defaultdict(list)
    for i in keep:
        titles[rows[i][2].casefold()].append(rows[i][1])
    for i, r in rows.items():
        if i not in keep and r[2].casefold() in titles:
            titles[r[2].casefold()].append(r[1])
    report['duplicate_titles'] = {t: p for t, p in titles.items() if len(p) > 1}
    report['stubs'] = sorted(rows[i][1] for i in keep if rows[i][4] == 'stub')
    report['deprecated'] = sorted(rows[i][1] for i in keep if rows[i][4] == 'deprecated')
    cutoff = dt.date.today() - dt.timedelta(days=int(ix.config.get('stale_after_days', 180)))
    stale = []
    for i in keep:
        try:
            if dt.date.fromisoformat(rows[i][5][:10]) < cutoff:
                stale.append(rows[i][1])
        except ValueError:
            pass
    report['stale'] = sorted(stale)
    near = []
    vec_ids = [i for i in keep if rows[i][7]]
    if vec_ids:
        import numpy as np
        mat = np.vstack([np.frombuffer(rows[i][7], dtype='float16') for i in vec_ids]).astype('float32')
        sims = mat @ mat.T
        np.fill_diagonal(sims, 0)
        for a, b in zip(*np.where(np.triu(sims) > 0.93)):
            near.append({'a': rows[vec_ids[a]][1], 'b': rows[vec_ids[b]][1], 'similarity': round(float(sims[a, b]), 3)})
    report['possible_duplicates'] = sorted(near, key=lambda d: -d['similarity'])[:50]
    report['summary'] = {k: len(v) for k, v in report.items()}
    return report


# ---------------------------------------------------------------- brief

def brief(ix, task, project=None, engine=None, k=8):
    s = Searcher(ix)
    hits = s.search(task, k=k, project=None, engine=engine)
    lines = [f'# Knowledge brief: {task}', '', f'_Built {dt.date.today().isoformat()} from the vault index. '
             'Excerpts are leads: open the note before relying on details._', '']
    lines += ['## Most relevant notes', '']
    for h in hits:
        lines.append(f"- **{h['title']}** ({h['confidence']} · {h['project']} · {h['engine']}) — `{h['path']}`"
                     + (f" § {h['section']}" if h['section'] else ''))
        lines.append(f"  > {h['excerpt']}")
    if project:
        p_hits = s.search(task, k=6, project=project, engine=engine)
        lines += ['', f'## From project: {match_project(ix.config, project)}', '']
        for h in p_hits:
            lines.append(f"- **{h['title']}** — `{h['path']}`: {h['excerpt']}")
        problems = s.search(task + ' problem bug known issue lesson mistake', k=4, project=project)
        if problems:
            lines += ['', '## Known problems and lessons to check', '']
            lines += [f"- **{h['title']}** — `{h['path']}`: {h['excerpt']}" for h in problems]
    connected = Counter()
    for h in hits[:4]:
        for r in h['related']:
            if r not in {x['title'] for x in hits}:
                connected[r] += 1
    if connected:
        lines += ['', '## Connected systems (via links)', '']
        lines += [f'- [[{t}]]' for t, _ in connected.most_common(8)]
    caution = [h for h in hits if h['confidence'] in ('stub', 'experimental', 'deprecated')]
    if caution:
        lines += ['', '## Treat with care', '']
        lines += [f"- {h['title']}: {h['confidence']}" for h in caution]
    langs = {l for h in hits for l in h['code_langs']}
    if engine or langs:
        lines += ['', f"_Code languages seen in these notes: {', '.join(sorted(langs)) or 'none'}. "
                  'Reuse ideas across engines, not code._']
    return '\n'.join(lines) + '\n'


# ---------------------------------------------------------------- new note

def new_note(ix, title, folder, tags, status, kind, body=None, force=False):
    if re.search(r'[\\/:*?"<>|#^\[\]]', title):
        raise ValueError('Title has characters Obsidian links cannot use')
    folder_path = (ix.root / folder).resolve()
    if not folder_path.is_relative_to(ix.root):
        raise ValueError('Folder must be inside the vault')
    top = folder.replace('\\', '/').split('/', 1)[0]
    if ix.config.get('projects', {}).get(top, {}).get('read_only'):
        raise ValueError(f'{top} is a read-only third-party import')
    existing = ix.resolve(title)
    if existing:
        raise ValueError(f'A note titled "{title}" already exists: {ix.note_row(existing[0])["path"]}. Update it instead.')
    similar = Searcher(ix).search(title, k=5)
    close = [h for h in similar if any((m := re.fullmatch(r'meaning (\d+(?:\.\d+)?)', r)) and float(m.group(1)) > 0.8 for r in h['why'])]
    if close and not force:
        names = ', '.join(f"{h['title']} ({h['path']})" for h in close)
        raise ValueError(f'Very similar notes exist: {names}. Update one of them, or pass --force.')
    folder_path.mkdir(parents=True, exist_ok=True)
    path = folder_path / f'{title}.md'
    today = dt.date.today().isoformat()
    tag_list = ', '.join(tags) if tags else top.split(' ', 1)[-1].casefold().replace(' ', '-')
    fm = f'---\ntitle: {title}\ndate: {today}\ntags: [{tag_list}]\nstatus: {status}\n'
    if kind:
        fm += f'type: {kind}\n'
    fm += '---\n\n'
    moc = sorted(p.stem for p in folder_path.glob('*MOC*.md'))
    links = 'Links: ' + ' · '.join(f'[[{m}]]' for m in moc[:1] + ['00 Home']) if moc and top not in ix.config.get('projects', {}) else ''
    text = fm + (body or f'One-paragraph summary.\n\n## Details\n\n## References\n\n{links}\n')
    path.write_text(text, encoding='utf-8')
    return path, similar, moc


# ---------------------------------------------------------------- CLI

def fmt_hits(hits):
    if not hits:
        return 'No matching notes. Try other words, --mode semantic, or drop filters.'
    out = []
    for i, h in enumerate(hits, 1):
        section = f" § {h['section']}" if h['section'] else ''
        langs = f" · code: {', '.join(h['code_langs'])}" if h['code_langs'] else ''
        out.append(f"{i}. {h['title']}  [{h['confidence']} · {h['project']} · {h['engine']}{langs}]\n"
                   f"   {h['path']}{section}\n   why: {'; '.join(h['why'][:4])}\n   > {h['excerpt']}"
                   + (f"\n   related: {' · '.join(h['related'])}" if h['related'] else ''))
    return '\n\n'.join(out)


def open_index(args, sync=True):
    ix = Index(ROOT, use_model=not getattr(args, 'no_model', False)).open()
    if sync:
        info = ix.sync()
        if info.get('reset') or info['added'] + info['changed'] + info['deleted'] and not getattr(args, 'json', False):
            print(f"[index] +{info['added']} ~{info['changed']} -{info['deleted']} in {info['seconds']}s"
                  + (f" ({info['reset']})" if info.get('reset') else ''), file=sys.stderr)
    return ix


def pick(ix, name):
    ids = ix.resolve(name)
    if not ids:
        hits = Searcher(ix).search(name, k=5, mode='keyword')
        raise SystemExit(f'No note named "{name}". Closest: ' + ', '.join(h['title'] for h in hits))
    if len(ids) > 1:
        raise SystemExit('Several notes share that name; pass a path:\n' + '\n'.join(ix.note_row(i)['path'] for i in ids))
    return ids[0]


def main(argv=None):
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--no-model', action='store_true', help='skip meaning search (keyword + graph only)')
    sub = p.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('search', help='hybrid search (default), or --mode keyword|semantic; quote for exact text')
    s.add_argument('query')
    s.add_argument('--mode', choices=['hybrid', 'keyword', 'semantic'], default='hybrid')
    s.add_argument('-k', type=int, default=8)
    s.add_argument('--project', help='only notes of this project (name or alias, e.g. "Roll & Reload")')
    s.add_argument('--engine', help='only notes for this engine (e.g. Roblox, Unity)')
    s.add_argument('--no-third-party', action='store_true', help='leave out the LihFolk import')
    s.add_argument('--expand', action='store_true', help='also add notes linked to several top results')
    s.add_argument('--templates', action='store_true', help='include _Templates')
    s.add_argument('--json', action='store_true')
    n = sub.add_parser('note', help='print a note (or one heading) with its links and backlinks')
    n.add_argument('name')
    n.add_argument('--heading')
    n.add_argument('--json', action='store_true')
    r = sub.add_parser('related', help='links, backlinks, two-hop links and similar-but-unlinked notes')
    r.add_argument('name')
    r.add_argument('-k', type=int, default=8)
    r.add_argument('--json', action='store_true')
    b = sub.add_parser('brief', help='build a short knowledge brief for a task')
    b.add_argument('task')
    b.add_argument('--project')
    b.add_argument('--engine')
    b.add_argument('-k', type=int, default=8)
    b.add_argument('--out')
    h = sub.add_parser('health', help='broken links, orphans, duplicates, stubs, stale notes (report only)')
    h.add_argument('--third-party', action='store_true')
    h.add_argument('--json', action='store_true')
    i = sub.add_parser('index', help='update the index (or --rebuild) and show its status')
    i.add_argument('--rebuild', action='store_true')
    i.add_argument('--json', action='store_true')
    w = sub.add_parser('new', help='create a note with frontmatter after a duplicate check')
    w.add_argument('title')
    w.add_argument('--folder', required=True)
    w.add_argument('--tags', default='')
    w.add_argument('--status', default='untested', choices=['stub', 'researched', 'untested', 'verified', 'deprecated'])
    w.add_argument('--type', default='')
    w.add_argument('--force', action='store_true')
    sub.add_parser('projects', help='list projects and note counts')
    args = p.parse_args(argv)

    if args.cmd == 'index':
        ix = Index(ROOT, use_model=not args.no_model).open()
        if args.rebuild:
            ix.reset('rebuild requested')
            ix.set_meta('version', INDEX_VERSION)
            ix.set_meta('config', hashlib.sha1(json.dumps(ix.config, sort_keys=True).encode()).hexdigest())
            ix.db.commit()
        info = ix.sync(force=args.rebuild)
        info['chunks'] = ix.db.execute('SELECT count(*) FROM chunks').fetchone()[0]
        info['links'] = ix.db.execute("SELECT count(*) FROM links WHERE dst IS NOT NULL").fetchone()[0]
        info['index_file'] = str(ix.db_path)
        print(json.dumps(info, indent=2))
        return 0
    ix = open_index(args)
    if args.cmd == 'search':
        hits = Searcher(ix).search(args.query, args.mode, max(1, min(args.k, 50)), args.project, args.engine,
                                   not args.no_third_party, args.expand, args.templates)
        if args.mode != 'keyword' and Embedder.get() is None:
            print('[note] meaning search unavailable (model2vec not installed); used keyword + related terms.', file=sys.stderr)
        print(json.dumps(hits, indent=2, ensure_ascii=False) if args.json else fmt_hits(hits))
    elif args.cmd == 'note':
        nid = pick(ix, args.name)
        row = ix.note_row(nid)
        out, back = ix.neighbors(nid)
        try:
            text = read_section(ix.root, row['path'], args.heading)
        except ValueError as error:
            raise SystemExit(str(error))
        if args.json:
            print(json.dumps(dict(row, text=text, links_to=[ix.note_row(n)['path'] for n in out],
                                  linked_from=[ix.note_row(n)['path'] for n in back]), indent=2, ensure_ascii=False))
        else:
            print(f"{row['title']}  [{row['confidence']} · {row['project']} · {row['engine']}]  tags: {row['tags'] or '-'}")
            print(f"links to: {', '.join(ix.note_row(n)['title'] for n in out) or '-'}")
            print(f"linked from: {', '.join(ix.note_row(n)['title'] for n in back) or '-'}\n")
            print(text)
    elif args.cmd == 'related':
        data = Searcher(ix).related(pick(ix, args.name), args.k)
        if args.json:
            print(json.dumps(data, indent=2, ensure_ascii=False))
        else:
            label = lambda r: f"{r['title']} ({r['path']})"  # noqa: E731
            print('Links to:\n  ' + ('\n  '.join(map(label, data['links_to'])) or '-'))
            print('Linked from:\n  ' + ('\n  '.join(map(label, data['linked_from'])) or '-'))
            print('Two hops away (count of shared links):\n  ' +
                  ('\n  '.join(f"{label(r)} ×{r['via']}" for r in data['two_hops']) or '-'))
            print('Similar text but NOT linked (suggestions, not facts):\n  ' +
                  ('\n  '.join(f"{label(r)} {r['similarity']}" for r in data['similar_unlinked']) or '- (meaning search off)'))
    elif args.cmd == 'brief':
        text = brief(ix, args.task, args.project, args.engine, args.k)
        if args.out:
            Path(args.out).write_text(text, encoding='utf-8')
            print(f'Wrote {args.out}')
        else:
            print(text)
    elif args.cmd == 'health':
        report = health(ix, args.third_party)
        if args.json:
            print(json.dumps(report, indent=2, ensure_ascii=False))
        else:
            print('Recommendations only. Nothing was changed.\n')
            for key, value in report['summary'].items():
                print(f'{key.replace("_", " ")}: {value}')
            for key in ('broken_links', 'ambiguous_links'):
                for item in report[key][:15]:
                    print(f"  {key[:-1].replace('_', ' ')}: {item['note']} -> [[{item['target']}]]")
            for title, paths in list(report['duplicate_titles'].items())[:15]:
                print(f'  same title "{title}": ' + ' | '.join(paths))
            for item in report['possible_duplicates'][:15]:
                print(f"  possible duplicate ({item['similarity']}): {item['a']} | {item['b']}")
            for path in report['orphans'][:15]:
                print(f'  orphan (no links in or out): {path}')
            print('\nUse --json for the full lists.')
    elif args.cmd == 'new':
        try:
            path, similar, moc = new_note(ix, args.title, args.folder, [t.strip() for t in args.tags.split(',') if t.strip()],
                                          args.status, args.type, force=args.force)
        except ValueError as error:
            raise SystemExit(str(error))
        print(f'Created {path.relative_to(ix.root).as_posix()}')
        if similar:
            print('Link these related notes where useful: ' + ', '.join(f"[[{h['title']}]]" for h in similar[:5]))
        if moc:
            print(f'Add it to the folder map: [[{moc[0]}]]')
        ix.sync()
    elif args.cmd == 'projects':
        for project, count, engine in ix.db.execute('SELECT project, count(*), engine FROM notes GROUP BY project, engine ORDER BY 2 DESC'):
            print(f'{count:5}  {project}  ({engine})')
    ix.close()
    return 0


if __name__ == '__main__':
    sys.exit(main())
