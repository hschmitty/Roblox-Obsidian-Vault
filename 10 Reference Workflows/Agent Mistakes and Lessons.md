---
title: Agent Mistakes and Lessons
date: 2026-12-04
tags: [workflow, lessons, agent, mistakes]
status: verified
---

Claude's own mistake log and library of working patterns, shared across every project (the "Adapt or die" self-correction protocol in the global CLAUDE.md). Each entry records a failure, its root cause, and the prevention rule that stops it from happening again. Search it before substantial work with `kb.py search "<task> mistake"` or `kb.py note "Agent Mistakes and Lessons"`. Project-specific entries go in that project's `mistakes_and_lessons.md`; lessons that apply everywhere go here. For game-design lessons from a shipped project, see the LihFolk V2 "Lessons Learned Index" note (`kb.py note "Lessons Learned Index"`).

Status labels: **Confirmed** (tested or reliable evidence), **Probable**, **Unconfirmed**, **Resolved** (the original issue passed a verification test).

## Prevention rules (promoted)

Rules from mistakes seen more than once. None yet: a rule is promoted here, and into CLAUDE.md, the second time its mistake appears.

## Mistakes

### M-001: Wrote a new note into the read-only LihFolk V2 folder
- **Date:** 2026-12-04
- **Task:** Create a mistake log note in the vault.
- **What happened:** Created this note by hand inside `11 LihFolk V2/13 Production and Case Studies/`, a folder the game-knowledge skill marks as do-not-edit. It was also outside the `kb.py` index, so search could not find it.
- **Root cause:** Picked a folder by matching it to an existing "Lessons Learned Index" note, without first reading the vault's rules (`AGENTS.md`, the game-knowledge skill) on where new notes go and how they are created.
- **Previous assumption:** Any folder holding similar notes is a fine home, and writing the file directly is enough.
- **Correct understanding:** `11 LihFolk V2/` is imported and read-only. New notes go through `kb.py new`, which picks up the template, refuses duplicates and updates the search index.
- **Solution:** Removed the hand-written file and recreated the note in `10 Reference Workflows/` with `kb.py new`, then added it to [[Reference Workflows MOC]].
- **Prevention rule:** Before writing to any knowledge base, read its rules file and use its own creation tool. Never write into an imported or read-only folder.
- **Related files:** `AGENTS.md`, `_tools/kb.py`, `~/.claude/skills/game-knowledge/SKILL.md`
- **Status:** Resolved (`kb.py search` returns the note; `vault.py check` run after the move)

### M-002: Called a theme "close to empty" from tracker data alone
- **Date:** 2026-12-04
- **Task:** Find an underground Roblox niche for young players ([[New Niche Concepts 2026-12]]).
- **What happened:** Recommended "Dino Dig Clean-Up" because dinosaur, fossil and museum games looked nearly empty in the tracker. A Roblox search for "dino dig" showed 25+ such games (Dig to Dino, Dig For Fossils, Dig Up Dinosaurs with a spray bottle, Dig Your Dinos with a museum display), several of them paying for ads. Almost all had 0-18 players; the best were Dig For Eggs (947) and Pull a Dino (386).
- **Root cause:** Treated "few games in the tracker" as "few games exist". The tracker only follows games that already have players, so it measures demand, not supply.
- **Previous assumption:** A low tracker count means low competition.
- **Correct understanding:** Supply has to be checked in Roblox's own search. Many copies with no players is a warning sign: either the demand is weak or the format already failed.
- **Solution:** Withdrew the recommendation and added a correction to the concept note.
- **Prevention rule:** Before calling any niche underground or uncontested, search Roblox for 3-4 keyword variants and count the games and their players.
- **Related files:** `13 Market Research/New Niche Concepts 2026-12.md`, `Roblox-Market-Intel/rmi.py`
- **Status:** Confirmed (user's Roblox search screenshot, 2026-12-04)

### M-003: Marked tasks done without testing them in play
- **Date:** 2026-12-04
- **Task:** Clean the Party! animation, R15, first-person and tutorial overhaul.
- **What happened:** Several requested items were marked complete after the code was synced but before any playtest. The user said a ton had been skipped.
- **Root cause:** Treated "code synced without errors" as "feature works".
- **Previous assumption:** A clean sync plus code review is enough to call a UI or feel task done.
- **Correct understanding:** Only a playtest screenshot, video or replicated-state probe proves it. Untested items must be listed as untested.
- **Solution:** Re-ran every step in play (tutorial steps 1-6, SKIP, all 8 tool tiers, first person, 2 device sizes).
- **Prevention rule:** Before ticking a task, name the playtest evidence for it. With no evidence, it stays open.
- **Related files:** `non-Slop  Roblox Game #1/CLEAN_THE_PARTY_MISTAKE_LOG.md` (CTP-018)
- **Status:** Resolved

### M-004: Clicked with screenshot coordinates in Studio MCP
- **Date:** 2026-12-04
- **What happened:** user_mouse_input clicks missed the buttons; the coordinates were read off a downscaled screenshot (1920 wide) while the viewport was 3125 wide.
- **Root cause:** Assumed screenshot pixels equal input pixels.
- **Correct understanding:** Scale by viewportWidth / screenshotWidth (check `workspace.CurrentCamera.ViewportSize`) and subtract the GUI inset for y.
- **Prevention rule:** Read ViewportSize before the first click in a session.
- **Status:** Resolved

### M-003: Blender material cache keyed by name only
- **Date:** 2026-12-04
- **Task:** Clean the Party! headless Blender model script (40 pets, 7 rooms, truck)
- **What happened:** Pets after the first reused its colours; materials cached across scene resets pointed at purged data.
- **Root cause:** Assumed a material name identifies a material. Here one name ("Body") meant a different colour per pet, and the reset purged orphan materials the cache still held.
- **Previous assumption:** Same name, same material; purging orphans between models is harmless.
- **Correct understanding:** A cache key must include every property that differs (name, colour, metal, roughness, emission), and nothing a cache references may be purged.
- **Solution:** Key the cache by (name, rgb, metal, rough, emit); stop purging materials in reset().
- **Prevention rule:** Whenever you cache generated assets, write down what makes two entries different and put all of it in the key.
- **Related files:** `tools/blender/make_models.py` (Clean the Party! project)
- **Status:** Resolved (re-export and preview contact sheet show distinct pet colours)

### M-004: Rotated FBX imports with rotation_euler and placed pets by pivot
- **Date:** 2026-12-04
- **Task:** Clean the Party! promo renders (icon, thumbnail) from exported FBX
- **What happened:** Pets faced away from the camera, then sat half underground; two re-renders were spent on lighting before the placement was fixed.
- **Root cause:** Assumed imported FBX roots have identity rotation and a ground-level pivot. The importer adds an axis rotation, so adding to rotation_euler.z spun them about the wrong axis, and the pet pivot is mid-body.
- **Previous assumption:** Imported objects behave like objects created in the scene.
- **Correct understanding:** Inspect imported objects (bounds, rotation) before placing them; transform in world space.
- **Solution:** `obj.matrix_world = T @ Rz @ S @ obj.matrix_world`; lift pets by the pivot height (1.15 × scale).
- **Prevention rule:** When a render looks wrong, print the bounds of the imported objects first instead of tweaking the camera or lighting.
- **Related files:** `tools/blender/make_promo.py`
- **Status:** Resolved (final render checked)

### M-005: Treated every TikTok post as a video
- **Date:** 2026-12-04
- **Task:** Download the 60 most recent @oddblockstudios posts for creator research
- **What happened:** Five downloads failed with "unknown error" and empty stderr; the batch reported them as broken instead of different.
- **Root cause:** Assumed every post in a profile feed is a video, and swallowed an empty error message instead of inspecting the post.
- **Previous assumption:** A failed download means a network or extractor problem.
- **Correct understanding:** TikTok photo slideshows expose only the audio track and a cover image publicly; there is no video stream to download.
- **Solution:** `research.py` detects slideshows, keeps the audio and cover (`frames/cover.jpg`), and flags the record `photo_slideshow` with status needs review.
- **Prevention rule:** When one item in a batch fails, run `yt-dlp -F <url>` on it to list its formats before retrying; never treat empty stderr as an explanation.
- **Related files:** `creator-research/research.py`, `creator-research/make_notes.py`
- **Status:** Resolved (all 60 posts processed; 5 marked as slideshows)

<!-- Template
### M-00X: short title
- **Date:**
- **Task:**
- **What happened:**
- **Root cause:** (the reasoning failure, not just the error text)
- **Previous assumption:**
- **Correct understanding:**
- **Solution:**
- **Prevention rule:**
- **Related files:**
- **Status:** Confirmed / Probable / Unconfirmed / Resolved
-->

## Patterns that work

### P-001: Create vault notes with `kb.py new`
- **What worked:** `python _tools/kb.py new "<title>" --folder "<folder>" --tags "..."` created the note from the template, re-indexed search, and listed related notes and the MOC to link.
- **Why:** One command handles the template, the duplicate check and the search index, so nothing is left unfindable.
- **When to reuse:** Every new vault note.
- **Limits:** It writes a placeholder body; replace it, then add the note to its folder MOC by hand.
- **Project standard?** Yes (already required by `AGENTS.md`).

### P-002: Preview contact sheet for generated models
- **What worked:** Rendering a Workbench PNG per exported model and pasting them into one contact sheet (PIL) to inspect 49 models in a single image.
- **Why:** One image read instead of 49; it shows broken geometry, wrong colours and wrong facing at a glance.
- **When to reuse:** Any batch-generated 3D or 2D asset set.
- **Limits:** Shows shape and colour, not how Roblox's importer treats scale or materials.
- **Project standard?** Yes, for generated asset batches.

### P-003: Creator research pipeline for short-video creators
- **What worked:** yt-dlp (public posts, no login) → faster-whisper transcript → ffmpeg frames → a hand-written analysis module per creator → `make_notes.py` generates one record per video plus an index; topic notes and a claims note are written by hand.
- **Why:** Generated records keep 60 notes consistent; hand-written topic notes hold the judgement; a separate claims note keeps the creator's claims apart from checked facts.
- **When to reuse:** Any new creator: add a `creators/<name>.toml` and `analysis/<name>.py`. Used for MomentumCash and OddBlock Studios.
- **Limits:** On-screen prompt text is often unreadable in sampled frames; photo slideshows give audio and cover only (M-005). Results shown in videos are rarely enough to verify.
- **Project standard?** Yes, for creator research.

<!-- Template
### P-00X: short title
- **What worked:**
- **Why:**
- **When to reuse:**
- **Limits:**
- **Project standard?** yes / no
-->

### P-003: Studio-only debug bindable for reaching late-game states
- **What worked:** A `BindableFunction` in ServerStorage, created only when `RunService:IsStudio()`, that sets one profile field and re-applies the character. The command bar can't reach live module state (separate require copies), but it can invoke this.
- **When to reuse:** Testing any progression tier (tools, rebirths) in Studio without grinding.
- **Limits:** Must never exist in live servers (the IsStudio guard); use it only for test shortcuts and say so in the report.
- **Project standard?** Yes, for Clean the Party!

### P-004: Device check of the tutorial with the Device Simulator
- **What worked:** Set the device in Edit (`StudioDeviceSimulatorService:SetDeviceAsync`), then play and screenshot the first tutorial step on the shortest phone (Galaxy A06, 705x338 viewport) and a large tablet. `StopSimulationAsync()` afterwards.
- **Limits:** Setters fail on the Server datamodel; SetOrientationAsync errors unless a phone or tablet is active.

## References

- `AGENTS.md` (vault rules) and the game-knowledge skill: folder rules and the note-creation workflow.

Links: [[Reference Workflows MOC]] · [[00 Home]]
