# Vault tools

Original tools for this repository. Python 3.10 or later. `vault.py` uses the standard library only; `kb.py` adds one optional package (see below). No telemetry, shell hooks or plugin installation. Search and read commands only read local files. Check reads notes and the media manifest; it returns a nonzero exit code when validation fails. No command executes the Luau examples in notes.

Run from the vault root:

```shell
python _tools/vault.py search "mobile UI"
python _tools/vault.py search "data saving" --json -k 5
python _tools/vault.py read "UI Layout and Motion Visual Study"
python _tools/vault.py read "Reference Driven Roblox Workflow" --heading "1. Define the decision"
python _tools/vault.py check
python -m unittest discover -s _tools -p test_vault.py
```

Search weights titles, headings, tags and body terms and returns short summaries, paths, headings and the existing status. A highly ranked stub is still a stub. Ranking is a simple lexical heuristic; no retrieval benchmark or token savings are claimed. Supply alternate terms when a query has no match. Section reading uses an exact title or vault-relative path and exact heading; ambiguous titles are rejected.

Validation checks note properties, unique wikilink/file-embed targets and the existing media manifest's paths, sizes and SHA-256 values. Markdown examples in fenced blocks and inline code are ignored for link checking. Templates may have placeholder titles/dates. Root administrative documents are exempt from note metadata. External URLs, heading anchors, runtime code behavior, API freshness and security are not checked. Existing source stubs remain visible.

CI uses official GitHub Actions pinned to verified commits, read-only repository permission and no retained checkout credentials. Python tests create isolated temporary fixtures. They exercise ranking/status, section boundaries, broken links/embeds, template examples, metadata errors, tampered media and path containment. CI does not install upstream code or download/run a Luau compiler.

Organizational inspiration: [LihFolk Vault V2](https://github.com/lihfolk-cy/v2-vault/tree/43ba05dbad93e9ff4e4b06633d10260ca59f0602). This implementation is independently written for this vault; no upstream scripts, hooks, skills or assets are bundled.

## kb.py: knowledge search

`kb.py` builds a cached index of every note (SQLite with full-text search, stored in `.cache/kb/`, which git ignores) and searches it three ways at once: exact words (BM25), meaning (vector similarity) and the wikilink graph. Results are fused with reciprocal rank fusion and adjusted for title and tag matches, confidence level and links shared with other top results.

```shell
python _tools/kb.py search "QUERY" [--mode hybrid|keyword|semantic] [-k 8] [--project NAME] [--engine NAME] [--no-third-party] [--expand] [--json]
python _tools/kb.py search '"exact text"'      # quoted: literal substring match, for errors and code
python _tools/kb.py note TITLE_OR_PATH [--heading H] [--json]
python _tools/kb.py related TITLE_OR_PATH [-k 8] [--json]
python _tools/kb.py brief "TASK" [--project NAME] [--engine NAME] [--out FILE]
python _tools/kb.py health [--third-party] [--json]
python _tools/kb.py new "TITLE" --folder FOLDER [--tags a,b] [--status untested] [--force]
python _tools/kb.py index [--rebuild]
python _tools/kb.py projects
python -m unittest discover -s _tools -p test_kb.py
```

- **Indexing** runs before every command and only re-reads notes whose size or time changed, then only re-stores those whose content hash changed. Added, changed and deleted notes are detected. A damaged or outdated index is deleted and rebuilt automatically; it holds nothing that is not in the notes.
- **Meaning search** needs `pip install model2vec` and downloads `minishlab/potion-base-8M` (MIT licence, about 30 MB) on first use. It runs on the CPU, offline after that. Set `KB_NO_MODEL=1` or pass `--no-model` to turn it off. Without it, hybrid search uses keyword search plus the concept groups in `kb-config.json`.
- **Projects and engines** come from `kb-config.json` (folder to project, aliases, engine) and can be overridden per note with `project:`, `engine:` and `related_projects:` frontmatter. Results list the code languages found in fenced blocks.
- **Graph**: wikilinks and embeds are resolved like Obsidian (path, then file name; ties prefer the same top folder). `related` separates real links from "similar but not linked" suggestions.
- **Writes**: only `new` creates a file, after refusing exact titles and very similar notes. No command edits, merges or deletes notes. The LihFolk import is read-only.
- **Tests** use temporary vaults. They cover keyword, exact, concept, meaning and hybrid search, links, backlinks, broken and ambiguous links, project and engine filters, confidence, note lookup, briefs, incremental indexing, corrupted indexes, unchanged vault files and a 2,000-note timing check. Meaning tests skip where the model is not installed (as in CI).
