---
title: Vault Tools and Evidence
date: 2026-11-02
tags: [tools, evidence, reference-workflow]
status: researched
---

# Vault Tools and Evidence

Use the bundled local search and checker to find references and keep the library navigable. Use [[Troubleshooting Index]] for symptom-based starting points and [[Evidence and Quality Review]] to distinguish a researched idea from a tested result.

## Search and read

From this vault's root folder, run:

```shell
python _tools/vault.py search "mobile UI"
python _tools/vault.py search "data saving" --json
python _tools/vault.py read "Reference Driven Roblox Workflow" --heading "1. Define the decision"
```

Search shows the note's existing status. A result marked `stub` identifies a gap, not a researched implementation. `untested` code still needs execution in Studio. The tool uses local text ranking, not image understanding; open any selected images or clips before making visual claims. No model, API key or network connection is required.

## Validate the library

```shell
python _tools/vault.py check
python -m unittest discover -s _tools -p test_vault.py
```

The checker covers required note properties, unresolved or ambiguous wikilink/file-embed targets, media path containment, byte lengths and SHA-256 hashes. It exits unsuccessfully when it finds errors. The repository's GitHub Actions workflow runs these checks and regression tests on pushes and pull requests.

The checker does not verify external websites, heading anchors, Roblox API currency, snippet compilation, security or gameplay correctness. Passing it means those structural checks passed, not that every note is true or every system works. Original chart data and incomplete coding notes retain their existing evidence limits.

## Knowledge search (kb.py)

`_tools/kb.py` is a faster, smarter search over the whole vault, including the imported LihFolk notes and the Roll & Reload project notes. It finds notes by exact words, by meaning (so "how do enemies notice the player" also finds notes that say "aggro" or "line of sight") and by the links between notes. The notes stay the only source of truth; the tool keeps a throwaway index in `.cache/kb/` and refreshes only the notes that changed.

### Everyday use

```shell
python _tools/kb.py search "how should enemies detect the player"
python _tools/kb.py search "weapon rarity" --project "Roll & Reload"
python _tools/kb.py search "\"attempt to index nil\""          # exact text, e.g. an error message
python _tools/kb.py note "Data Saving and Player Profiles"       # read a note with its links and backlinks
python _tools/kb.py related "Data Saving and Player Profiles"    # linked, two links away, similar but unlinked
python _tools/kb.py brief "add a daily reward streak" --project gunrng --out brief.md
python _tools/kb.py health                                       # cleanup report; changes nothing
python _tools/kb.py new "Recoil Tuning" --folder "08 Coding" --tags coding,weapons
```

Each result shows the title, path, section, a short excerpt, why it matched, related notes, the project, the engine and a confidence level. Read the excerpt as a lead and open the note before relying on details.

| Confidence | Comes from | Meaning |
|---|---|---|
| verified | `status: verified` | Tested and confirmed |
| documented | `status: researched` | Backed by sources, not tested here |
| experimental | `status: untested` | Ideas or code not yet run |
| stub | `status: stub` | A gap, not an answer |
| deprecated | `confidence: deprecated` | Kept for history; do not follow |
| unspecified | no status (imported notes) | Judge from the note itself |

A note can set `confidence:`, `project:` and `engine:` in its frontmatter to override these defaults. Folders are mapped to projects in `_tools/kb-config.json`; add a new game there with its engine so its notes stay separate. Use `--engine` to keep, for example, Unity C# notes out of a Roblox Luau task. Ideas can cross engines; code should not.

### What the health report means

`health` lists broken and ambiguous links, notes with no links, notes with the same title, possible duplicates, stubs and notes older than the stale limit. It is a list of suggestions only: it never deletes, merges or rewrites a note. Very similar visual reference boards show up as possible duplicates because they share the same layout; that is expected.

### Meaning search and Graphify

Meaning search uses the small, free `model2vec` model `potion-base-8M` (about 30 MB, downloaded once, then offline). Without it, kb.py still works with keyword and link search, widened by the related-word groups in `kb-config.json`. The note graph comes from the vault's own wikilinks; no links are guessed, and "similar but not linked" results are labelled as suggestions. The Graphify cloud service indexes code repositories, not these notes, so use it for game code questions and kb.py for the vault.

## Attribution and implementation scope

The search, check and evidence-workflow ideas were informed by inspecting LihFolk Vault V2. The tools and notes in this release were independently written for our repository. No LihFolk executable code, plugin hooks, gameplay modules, scene-reset scripts or asset-pack files were imported.

## References

- [LihFolk Vault V2 tools guide](https://github.com/lihfolk-cy/v2-vault/blob/43ba05dbad93e9ff4e4b06633d10260ca59f0602/LihFolk%20Vault%20V2/_tools/README.md) — upstream primary source · organizational inspiration.
- [[Media Attribution and Reuse]] — offline media provenance and checksums.
- [[Reference Workflows MOC]] — existing build briefs.
- `_tools/README.md` — command reference for vault.py and kb.py.

Links: [[Reference Workflows MOC]] · [[00 Home]]
