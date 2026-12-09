# Changelog

## v2.6.10 — Clean the Party tutorial card clears the 3D guides — 2026-12-08

- `14 Clean the Party`: a Scoreboard addendum for project CTP-127.
  - From the spawn camera on the Galaxy A06, the CTP-122 tutorial card hid the 3D guide arrow and the character's head. The overnight check had moved the camera first.
  - Phones now get a short card that slides clear of the guides, and the overlap probe has a GUIDES section. Steps 0 to 5 clear on three screens.
  - The overnight row is flagged; no category moves; the overall stays 5 (average 6.0).
- Agent lessons:
  - M-042: a 3D guide checked from a moved camera; a card hid it on phones.
  - Promoted rule 8 covers the 3D guides as the spawn camera shows them (its seventh case).

## v2.6.9 — Clean the Party houses, room codes and real pet icons — 2026-12-08

- `14 Clean the Party`: a Scoreboard re-score with five feature rows (project log CTP-122 to CTP-126).
  - Every party room is a house: a hallway, back rooms, windows, ceilings and a door to the next house; a secret code in each house.
  - Pet icons are the real voxel models; the inventory orbs now contrast with their pet.
  - The UI session's tutorial card checked on the Galaxy A06, the iPhone 17 Pro and 1080p.
  - No category moves; the overall stays 5 (average 6.0). The performance risk grows (31,117 stud textures, 76 pet viewports) and is unmeasured on phones.
- Agent lessons:
  - M-039: a pet icon on a disc of its own colour vanished.
  - M-040: a light with its shadows off lit the room behind the wall.
  - M-041: ceilings went on before the tallest props were probed, and the first probe read `Size.Y`.
  - Promoted rule 2 (clicks from the GUI) recorded its fourth repeat.

## v2.6.8 — Clean the Party store art re-rendered with the new models — 2026-12-08

- `14 Clean the Party`: a Scoreboard re-score for the v2 store art (project log CTP-119).
  - The icon and three thumbnails were re-rendered as `_v2` files beside the first set, which showed the old pets, broom and bags.
  - T2 is now a daylight sale with no passes (+1.4B coins), and T3 shows the new pets.
  - Gate Q3 stays Unverified (the avatar clause) and Q8 stays No. No score moves; the overall stays 5 (average 6.0). Nothing is uploaded to Roblox.
  - A finding for the models: the new pets' white Neon eye highlights glare at close range.
- Agent lessons:
  - M-038: a moving effect shot from along its path; five flying bags stacked into one black blob.
  - P-020 gains two lines: rebuild an effect's frame from its own code at a chosen time, and redo the art when any model it shows changes.

## v2.6.7 — Clean the Party models, no climbing, STATS tab — 2026-12-08

- `14 Clean the Party`: a Scoreboard re-score with three feature rows (project log CTP-115 to CTP-118).
  - Every item a voxel model: 56 pet recipes, 8 unique tools and 8 polished back items, seen in captures.
  - No climbing and no way out: per-prop columns, wall tops, lids and a server bounds guard, checked static and live.
  - The party stats moved from Room 1's TV to a STATS tab in Roblox's top bar.
  - No category moves; the overall stays 5 (average 6.0).
- Agent lessons:
  - M-037: per-weld state in a weak table keyed by the Weld vanished, and a vacuum head's turn compounded to -172 degrees.
  - P-021: no climbing and no way out of the map, in three invisible layers.
  - Recurrence lines on M-021 (seventh and eighth cases: the party banner over windows, a tab on a frame the button audit missed), M-024 (a test input that never reached the game made a false pass) and M-035 (third case; the slot rule is now measured: only read locals take one).
- Capability Self-Assessment: a history row; no score moves.

## v2.6.6 — Clean the Party store-page art — 2026-12-08

- `14 Clean the Party`: a Scoreboard re-score for the new store-page icon and three thumbnails (project log CTP-114).
  - All four are real Play-mode renders of the voxel game, compared side by side with four hits.
  - Visual scores: the icon goes from 4 to 5 and the thumbnails from 3 to 6.
  - Gate Q3: the store-art clause is fixed, and the avatar clause is Unverified. Q8 stays No.
  - The overall stays 5, with an average of 6.0. Nothing is uploaded to Roblox.
- Agent lessons:
  - M-036: a posed character was treated as a picture. A root anchored on the client does not replicate, and AnimationConstraint poses need PreSimulation.
  - Recurrence line on M-017: a heredoc with a backslash again, caught by the hook.
- Agent pattern P-020: store-page art from real gameplay renders, frozen at the right moment, judged at 150 px.

## v2.6.5 — Clean the Party phone pass 2 — 2026-12-08

- `14 Clean the Party`: a Scoreboard re-score for the second phone pass (project log CTP-113). Everything the first phone check left open was fixed and seen on a Galaxy A06, an iPhone 17 Pro and a 1080p desktop in the Device Simulator. Overall polish 6→7; the category average is 6.0, and the overall stays 5.
- Agent lessons:
  - Recurrence lines on M-034 (the older screens failed on phones too, a window shrunk to fit shrank its buttons, and the empty state went unmeasured), M-028 (an audit read billboard canvases as screen positions) and M-021 (window edges cut HUD buttons twice; the overlap probe was never run with a window open).
  - M-004: the per-device click offsets were measured before a "dead" button was logged; the rule held.
  - Rule 7 gains the unit formula, ceil(36 / overall scale), with the same clause added to the global CLAUDE.md.
  - New promoted rule 8 (M-021, six cases): run the overlap probe with each new card, toast or open window on screen, on each phone and at 16:9. It is also in the global CLAUDE.md.
- Agent pattern P-019: a phone pass over every screen, with a scroll scan and per-device click calibration.
- Capability Self-Assessment: a history row; no score moves (UI/UX design stays 5).

## v2.6.4 — Clean the Party phone check — 2026-12-07

- `14 Clean the Party`: a Scoreboard re-score for the phone check of the evening's UI. On a Galaxy A06 and an iPhone 17 Pro in the Device Simulator, 10 layout problems were found, fixed and seen (project log CTP-112). The phone touch audits read 0 on both. No category moves.
- Agent lessons:
  - M-034: new UI was checked in the desktop Studio window only, and failed on phones in 10 ways. Promoted as rule 7 and into CLAUDE.md.
  - M-035: hit Luau's 200-local limit twice in one task, the second time from a closure capture with no new local.
  - Recurrence lines on M-018 (a moved button sat on something: twice more) and M-019 (a new tool lacked the old tools' 200k-character fallback).

## v2.6.3 — Clean the Party whole-game playtest — 2026-12-07

- `14 Clean the Party`: a Scoreboard re-score for the whole-game playtest, with timed pass offers and ages 5/10/16. 17 findings were fixed and seen (project log CTP-093 to CTP-111). The placement and colour audits read 0 in all 10 rooms, and three feature rows were added. No category moves: phones were not re-run, and the gate still fails on Q3 and Q8.
- Agent lessons:
  - M-031: 14 props floated, found by a placement audit, not by captures.
  - M-032: colours were checked part by part, and four things vanished into what they sat on.
  - M-033: pass offers a player without passes could not find, read or trust.
  - Recurrence lines on M-021 (on-screen overlap, now with a mechanical probe), M-024 (a test camera made a false bug) and M-028 (a detector's spot-check caught its own miss).
- Agent pattern P-018: a whole-game polish pass driven by audits, debug hooks and crafted remotes.
- Capability Self-Assessment: environment design 4→5; average 5.3.

## v2.6.2 — Purchase sound lesson — 2026-12-07

- Agent lesson M-030: a purchase played a 6.5 s crowd applause that had been picked by name and never measured. Clean the Party now plays a coin clink and a bright ding; the user approved it by ear.
- Agent pattern P-017: measure a sound's envelope (attack, length, level) to choose it without hearing it.

## v2.6.1 — Clean the Party purchase safety applied — 2026-12-07

- `14 Clean the Party`: P1 items 1, 2, 4 and 5 of Research-Backed Improvements are done and tested in Studio on the in-memory store. These are the in-flight receipt guard with no whole-save rollback, the receipt edge-case tests, `GetProductInfoAsync`, and git. Item 3 (a real DataStore save) is blocked until Studio API access is on.
- Scoreboard: purchase-safety re-score. No category moves, and the 100-point total stays 57.5.
- Monetization Master Guide: the in-flight-guard rule and the §8 Clean the Party rows now record the applied, tested fix. §8 also notes live prices seen at about 10% below the config comments (cause unknown).
- Agent pattern P-016: fault hooks for purchase-safety tests in Studio.

## v2.6.0 — Roblox Development Intelligence — 2026-12-07

- New section `16 Roblox Development Intelligence`, with a master index and a README and methodology note. It contains:
  - 18 video notes from full transcripts, ranked on an 8-criterion rubric (2 more slots are blocked by rate limits and marked pending), plus a tutorial-comparison note;
  - 32 GitHub repos scored /100. 5 were cloned and inspected without running any code, and 31 modules were built with Rojo;
  - a game-pass market analysis of 52,666 on-sale passes in 6,305 games (observed prices only).
- Six master guides: Monetization (with secure `ProcessReceipt`, game-pass and policy code, untested as written), UI UX and UFX, Hooks Retention and Replayability, Modeling and Asset Pipeline, Roblox Engineering, and Game Development Workflow.
- Also added:
  - a 100-point Roblox Game Quality Scorecard built on the Roblox Quality Standard;
  - Development Checklists;
  - 13 discoveries in an 11-field format;
  - an Original Gameplay Loop Concepts library.
- `14 Clean the Party`: Research-Backed Improvements, with 29 ordered items (none applied) and a provisional score of 57.5/100.
- Filled the three `08 Coding` stubs: Open Source Libraries, Project Architecture and Frameworks, and Code Performance and Optimization.
- Agent lessons M-027 to M-029 and patterns P-013 to P-015. Promoted rule 6: define a data measure before publishing it.
- Plugins: the new guides are bundled into `roblox-ui`, `roblox-game-design`, `roblox-3d-models` and `roblox-coding`.

## v2.5.0 — Brainrot Games and Voxel Models — 2026-11-20

- Added Brainrot Games Roundup, comparing Steal a Brainrot, Grow a Garden, Steal An Egg, Escape Tsunami for Brainrots and Plants vs Brainrots. It covers their loops, rarity × mutation systems, timers and lessons.
- Expanded the Steal a Brainrot profile from a stub to a full profile.
- Added Brainrot and Simulator UI Patterns. It covers the income-per-second HUD, conveyor, base lock and restock timers, and an original rarity and mutation colour ladder, with a typed Luau overhead unit tag and number abbreviator (untested in Studio).
- Added Voxel and Brainrot Model Style, which compares the voxel, Part-built and low-poly routes. It covers style rules, a tool chooser and the pipeline into Roblox. Its Blender 5.1 script turns a voxel grid into one merged, palette-textured GLB. The script ran headless and its self-check passed; the GLB has not yet been imported into Studio. The original example model (render + GLB) is in `_Media/Voxel/`.
- New plugin `voxel-models` bundles these notes with LihFolk's voxel deep dive.
- `build_plugins.py` now copies the Roblox CC BY licence only next to Roblox docs media.

## v2.4.0 — Claude Code plugins — 2026-11-20

- The repo is now a Claude Code plugin marketplace (`roblox-obsidian-vault`) with ten topic plugins, each holding one skill and copies of its notes: `cartoony-ui`, `horror-ui`, `roblox-ui`, `roblox-top-games`, `roblox-game-design`, `roblox-3d-models`, `roblox-animation`, `roblox-audio`, `roblox-vfx` and `roblox-coding`.
- `_tools/build_plugins.py` generates `.plugins/` and `.claude-plugin/marketplace.json` from the notes. Images embedded by notes are copied; videos are not.
- CI rebuilds the plugins and fails if the committed copies are out of date. `vault.py` skips `.plugins/`.

## v2.3.0 — UI and Model Reference Boards — 2026-11-20

- Added five visual boards with 1135 in-game screenshots collected from Fandom wikis: cartoony UI (282, led by Pet Simulator 99), horror UI (209, led by Forsaken), Fisch islands and props (180), towns, islands and buildings (315) and horror rooms and props (149).
- Each image has a caption and a link to its wiki file page. Sources, sizes and checksums are in `_Data/reference-media-2026-11-20.json`.
- Images are hotlinked from Fandom and not redistributed. A few non-Roblox games (Brawl Stars, Clash Royale, Dead by Daylight, Phasmophobia, Sea of Thieves, Animal Crossing, Genshin Impact) are included as style anchors.
- Linked the boards from the Visual References, UI and 3D MOCs and from the Fisch and Pet Simulator 99 profiles.

## v2.2.0 — Top 50 UI and Figma Workflow — 2026-11-19

- Added a companion study covering 20 more experiences from the November 19 Top Playing Now chart (ranks 31–50 plus the next uncovered titles). Entries with only store art are labelled so they are not used as HUD references.
- Added a Figma workflow guide: file setup with auto layout, components and variables; a Figma-to-Roblox translation table; asset export and 9-slice rules; third-party importers; rules for AI agents using the Figma MCP server; 13 videos.
- Added two agent-ready style briefs from Kek's Figma tutorials: cartoony layered-stroke menus and stud-texture HUD buttons.
- Linked the new notes from the UI MOC, UI References, UI Tools and the Visual References MOC.

## v2.1.0 — Roblox UI Reference Study — 2026-11-19

- Added a dated study of 30 experiences from Roblox's Top Playing Now chart. Each entry links an inspected gameplay capture or clip and records its layout, approximate screen footprint, color and a design takeaway.
- Added a UI patterns guide organized by player task, with a workflow for adapting references and an example for a pre-game class shop and quest board.
- Linked the new notes from the UI and visual reference indexes. The gameplay evidence is hosted at its original sources.

## v2.0.0 — v2: LihFolk V2 Import and Visual Boards — 2026-11-02

- Imported 1,360 notes and images from LihFolk Vault V2 (CC BY 4.0, pinned commit) into `11 LihFolk V2/`, unchanged and credited in `ABOUT THIS IMPORT.md`. This adds sections the vault lacked: anti-exploit, physics and vehicles, level design, accessibility, player QoL, thumbnails and CTR, engine reference cards, an API atlas, a bug-symptom table (`SYMPTOMS.md`) and a topic router (`ROUTER.md`).
- Security review: no exfiltration, credential access or prompt-injection instructions found. Excluded the upstream Claude plugin hook (runs a script on every edit), multi-agent council commands (high token use), Obsidian plugin, tools, rig files and benchmarks.
- Added 16 visual boards: 407 UI, 599 high-fidelity model, 200 thumbnail and 100 VFX references plus a 100-video animation library. Images are **remote embeds** from their original hosts rather than bundled files, a change from earlier releases; they need internet access and Roblox CDN links can expire.
- `_tools/vault.py check` searches the imported folder but does not hold it to this vault's metadata and link rules.

## v1.4.0 — Research and Practical Workflows — 2026-11-02

- Expanded seven stubs: persistence, networking, security, coding references, flipbooks, environmental VFX and DOORS. Added a source-scoped Pressure reference and a research coverage map.
- Embedded three existing offline images and one existing clip directly in the new VFX guidance; linked official online thumbnails in the horror profiles. No third-party game media was bundled.
- Updated coverage/status navigation; retained historical chart data and separated research, original exercises and untested implementation.

- Added four original, passive Markdown guides and four blank worksheets for feature contracts, third-party asset intake, device/multiplayer test evidence and release recovery planning.
- Linked the additions from Home, the workflow hub, troubleshooting and relevant area maps. Existing evidence conventions, runtime limitations and coding-stub statuses are preserved.
- Credited AshExplained's reviewed planning ideas at a pinned revision. No upstream skills, setup blocks, scripts, dependencies, remote embeds, automatic actions or agent-configuration changes are included.

## v1.3.0 — 2026-11-02

- Added original Python-standard-library local search, exact note/section reading and structured JSON search results with evidence status preserved.
- Added a vault checker for note metadata, wiki/file-embed targets, media path containment and SHA-256 integrity; regression tests cover errors as well as successful checks.
- Added GitHub Actions validation using pinned official actions and read-only repository permissions.
- Added an original troubleshooting index, evidence review guidelines and project evidence template, linked from Home and area maps.
- Added the missing researched status to the dated chart note; existing chart data and incomplete system notes are preserved.
- Credited LihFolk's tooling ideas without importing its code, hooks, gameplay modules, plugin or separately restricted assets. Existing 21 images and 9 videos remain included.

## v1.2.0 — 2026-11-02

- Added a pinned guide and machine-readable catalog of izzyfrm/roblox-ai's 12 visual reference collections, with independently counted files and explicit review limits.
- Added five original build briefs for environments, UI, animation/cutscenes, VFX/audio and branding/thumbnails.
- Added a reference selection worksheet and a workflow connecting inspected media to implementation and acceptance evidence.
- Linked the additions from Home, visual references and relevant area maps.
- Credited the upstream organizational inspiration without importing mixed-rights images, copied prompts or an unverified plugin package. The existing 21 offline images and 9 videos are preserved.

## v1.1.0 — 2026-11-02

- Added five visual study boards containing 21 offline images and 9 offline demonstration videos from Roblox Creator Documentation.
- Added a visual reference hub, observation workflow and reusable capture template.
- Linked visual boards from Home, area MOCs, reference libraries and relevant topic notes.
- Included per-asset provenance, pinned upstream revision, SHA-256 checksums, CC BY 4.0 license and attribution.
- Preserved the existing game research and dated chart snapshot. Studio implementation and device performance are not verified by this update.
