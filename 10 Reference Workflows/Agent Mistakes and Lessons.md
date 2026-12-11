---
title: Agent Mistakes and Lessons
date: 2026-12-04
tags: [workflow, lessons, agent, mistakes]
status: verified
---

Claude's own mistake log and library of working patterns, shared across every project (the "Adapt or die" self-correction protocol in the global CLAUDE.md). Each entry records a failure, its root cause, and the prevention rule that stops it from happening again. Search it before substantial work with `kb.py search "<task> mistake"` or `kb.py note "Agent Mistakes and Lessons"`. Project-specific entries go in that project's `mistakes_and_lessons.md`; lessons that apply everywhere go here. For game-design lessons from a shipped project, see the LihFolk V2 "Lessons Learned Index" note (`kb.py note "Lessons Learned Index"`).

Status labels: **Confirmed** (tested or reliable evidence), **Probable**, **Unconfirmed**, **Resolved** (the original issue passed a verification test).

## Prevention rules (promoted)

Rules from mistakes seen more than once. Each is also in the global CLAUDE.md, which is loaded every session, because a rule that lives only in a log was not read at the moment it mattered (M-008).

1. **Done means seen.** Tick a task only with named playtest evidence (screenshot, video, remote probe). Untested items are listed as untested. (M-003; repeated across the Clean the Party! passes)
2. **Roblox clicks come from the GUI, not the image.** Read `AbsolutePosition + AbsoluteSize/2` in the Client datamodel before every user_mouse_input click. A dead click means "wrong coordinates" before "broken feature". (M-004; repeated 4 times, the last in Clean the Party! CTP-126: a click read off a screenshot landed on the wrong button, because screen y is GUI y plus the 58 px top bar)
3. **Roblox emoji: Unicode 12 or older only.** 🪙 🪶 🛝 🦭 render as boxes. Run an automated check (Clean the Party!: `tools/lint_emoji.py`) before syncing UI text. (M-009; repeated)
4. **execute_luau `require` returns a separate module copy.** Inspect instances or GUI, or call the real remotes; never read module tables for live state. (M-010; repeated)
5. **Never judge a Roblox prompt or AlwaysOnTop billboard from an MCP capture.** MCP `screen_capture` leaves them out, and a prompt hides while its anchor is off screen or the camera is Scriptable. Probe the prompt's bubble in PlayerGui (Clean the Party!: `tools/probe_prompt.luau`) or take a real desktop screenshot. (M-015; repeated)
6. **Define a data measure before publishing it.** Before publishing a number from a dataset, tracker or detector:
   - write in one line what a row, count or score actually measures;
   - spot-check it against one case you know.

   (M-002, M-026, M-028: three cases of reading a data source at face value)
7. **Roblox UI is checked on phones and 16:9, not only in the Studio window.** Every new button or card goes through a short Android (Galaxy A06) and an iPhone in the Device Simulator, with the project's touch audit, plus a 16:9 screen. Touch targets must be at least 36 px and text at least 10 px at the phone's UI scale. Work them out from the overall scale (the UI scale times every fit scale above): ceil(36 / scale) units for a target, ceil(10 / scale) for text. (M-034; CTP-107, the CTP-112 batch, then the older screens in CTP-113)
8. **Check what a new on-screen moment or an open window covers.** With the new card, toast, banner or window on screen, run the project's overlap probe (Clean the Party!: `tools/audit_ui_overlap.luau`, whose GUIDES section also projects the 3D guides) on each phone and at 16:9. A card over the 3D view is checked against the guides and the character as the spawn camera shows them, with no camera moves. Hold the new thing, or hide what it would cut and bring it back on close. (M-021: six cases, the last two windows whose edges cut HUD buttons; M-042: a tutorial card hid the 3D guide arrow on phones, missed because the check moved the camera)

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
- **Correct understanding:** Scale by viewportWidth / screenshotWidth (check `workspace.CurrentCamera.ViewportSize`) and subtract the GUI inset for y. user_mouse_input x/y are GUI space, the same space as `AbsolutePosition`: pass `AbsolutePosition + AbsoluteSize/2` as it is and never add the inset to it, because the tool adds the inset itself (Clean the Party! CTP-060, 2026-12-05).
- **Prevention rule:** Read ViewportSize before the first click in a session.
- **Status:** Resolved
- **Recurred 2026-12-08 (Clean the Party CTP-113), caught by the rule:** in the Device Simulator the MCP click lands offset from the GUI by a different amount per device. A click 20 px too high on the iPhone 17 Pro made the shop's Back button look dead. A `UserInputService.InputBegan` probe measured the offsets before any bug was logged: Galaxy A06 x+47; iPhone 17 Pro x+62, y+20; hd_1080 1:1. Measure again after changing the device or the window size.

### M-006: Blender material cache keyed by name only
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

### M-007: Rotated FBX imports with rotation_euler and placed pets by pivot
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

### M-008: Repeated logged mistakes because the rule was not checked at action time
- **Date:** 2026-12-04
- **Task:** Clean the Party! expansion pass (quests, store tabs, rooms panel)
- **What happened:** Three mistakes that were already in the project log happened again in one session: a 🪙 emoji (CTP-006), clicks at screenshot coordinates (CTP-022), and reading module state through execute_luau (lessons file).
- **Root cause:** The log was read once at the start of the task. The rules were not in front of me when I typed an emoji, picked a click point, or probed state. Knowing a rule is not the same as having it at the point of action.
- **Previous assumption:** Writing a lesson down prevents the repeat.
- **Correct understanding:** Prevention has to sit where the action happens: an automated check (a lint in the sync path), a rule in the always-loaded CLAUDE.md, or a short "read first" list at the top of the project log.
- **Solution:** Added `tools/lint_emoji.py`, a "Read before any work" list in the project's `mistakes_and_lessons.md`, and promoted rules here and in CLAUDE.md.
- **Prevention rule:** Whenever a mistake repeats, add a mechanical check if one is possible. Otherwise promote the rule into CLAUDE.md the same day. A second log entry is not enough.
- **Related files:** `non-Slop  Roblox Game #1/mistakes_and_lessons.md`, `CLEAN_THE_PARTY_MISTAKE_LOG.md` (CTP-025, 026, 031), `tools/lint_emoji.py`
- **Status:** Confirmed (the lint flags all 4 known-broken emoji; src is clean)

### M-009: Used an emoji Roblox can't render (twice)
- **Date:** 2026-12-04
- **What happened:** 🪙 showed as an empty box, first in prices (CTP-006) and again in a new quest row (CTP-025).
- **Root cause:** Assumed any emoji renders; Roblox's fonts lag behind Unicode 13+.
- **Prevention rule:** Unicode 12 or older only; run the lint before syncing; check new UI text in a screenshot.
- **Status:** Resolved (💰 renders; lint passes)

### M-010: Read live state through a module required from execute_luau
- **Date:** 2026-12-04
- **What happened:** `PlayerData.Profiles` came back empty and `ClientState.Data` nil, although the game was running fine.
- **Root cause:** execute_luau has its own module cache, so `require` builds a fresh copy with no live data.
- **Prevention rule:** Probe instances, PlayerGui, or the real remotes (`Request:InvokeServer`); use a Studio-only debug bindable (P-005) when server state must change.
- **Status:** Resolved. Repeated a third time on 2026-12-04 (`require(WorldBuilder).Rooms` was nil); the project now has a client audit script instead of ad-hoc probes.

### M-011: Verified the config, not the symptom the user reported
- **Date:** 2026-12-04
- **What happened:** "Fixed the avatar" was checked as R15 plus a scale clamp. The user's complaint was how the body looks, and a bundle body still looks bulky.
- **Root cause:** Checked the setting that should cause the fix instead of the thing the user sees.
- **Prevention rule:** Verify the user's own words: take a screenshot of the exact symptom (a character like theirs) before saying it is fixed.
- **Status:** Resolved: the user chose default body parts; checked with a front screenshot of the spawned avatar, not the config.

### M-012: UI copy that names a role instead of an action
- **Date:** 2026-12-04
- **What happened:** The tutorial line "You're a party cleaner" made the user ask what it meant.
- **Prevention rule:** Every player-facing line is a verb plus a target ("Clean the mess", "Go to the truck"). Read it as a 10-year-old first.
- **Status:** Resolved

### M-013: Sized props against real life, not against the avatar
- **Date:** 2026-12-04
- **What happened:** New party-trash models were true-to-life sizes and read as specks next to the avatar in the first playtest screenshot (Clean the Party! CTP-040).
- **Root cause:** Judged scale in Blender instead of at the game's camera.
- **Prevention rule:** Check every new prop's scale in a playtest screenshot beside the character before tuning anything else. Keep one SCALE constant that gameplay radii also read.
- **Status:** Resolved

### M-014: Hand-placed circle blockers for spawn exclusion
- **Date:** 2026-12-04
- **What happened:** Random spawns landed inside a 16-stud bench and a 30-stud counter. Circle blockers written for placeholder props could not cover long or swapped-in models (CTP-041).
- **Prevention rule:** Derive spawn exclusion from the room's real parts (oriented boxes in a height band), and audit with `GetPartBoundsInBox` from the client: 0 inside props, 0 overlaps, in every room.
- **Status:** Resolved

### M-015: Judged a ProximityPrompt from an MCP capture
- **Date:** 2026-12-05
- **Project:** Clean the Party!
- **Category:** Studio, QA
- **Task:** Playtest a present prompt and redesign the room gates.
- **What happened:** A prompt "never showed" in MCP captures, and a prompt bubble covering a door's text went unseen until a real desktop screenshot. The same class of mistake happened before, with a camera left Scriptable after a capture (Clean the Party! CTP-047 and CTP-064).
- **Root cause:** Treated MCP captures as what the player sees. They leave out AlwaysOnTop billboards, prompt bubbles included, and the test camera put the prompt's anchor off screen.
- **Previous assumption / failed approach:** No bubble in the capture means no bubble on screen.
- **Correct understanding / correct approach:** The default prompt UI puts a BillboardGui "Prompt" in `PlayerGui.ProximityPrompts`, adorned to the prompt's part. Probe it, and check Enabled, distance against MaxActivationDistance, the anchor on screen and the camera type. Confirm the look with a real desktop screenshot.
- **Solution:** A probe script that reports SHOWN or NOT SHOWN with the reason; tested both ways in play.
- **Prevention rule:** Promoted rule 5 above.
- **Reusable knowledge:** `ProximityPrompt.UIOffset` is in pixels, and positive Y moves the bubble up. Connections made inside execute_luau keep running after the call returns; disconnect them.
- **Related files:** Clean the Party! `tools/probe_prompt.luau`, `mistakes_and_lessons.md` rule 9.
- **Status:** Resolved

### M-016: A remodel replaced a screen's entry point (user correction)
- **Date:** 2026-12-06
- **Project:** Clean the Party!
- **Category:** UI, scope
- **Task:** "Remodel the upgrades section" into a lit R$ Store for passes and products.
- **What happened:** The new store went where the Shop tile was, so the tile that opened the 3D shop room was gone. The user: "You needed to keep the previous shop things, not whatever you just replaced it with".
- **Root cause:** Changed a screen without first listing what each tile and button opened.
- **Previous assumption / failed approach:** A remodel means rebuilding the entry.
- **Correct understanding / correct approach:** A remodel adds beside, never replaces. Keep every entry point working, and say where anything moved.
- **Solution:** Shop tile restored; the Upgrades slot became the R$ Store; the star upgrades moved to the Next Party page.
- **Prevention rule:** Before changing a screen, list its entry points; afterwards, check that each one still opens.
- **Reusable knowledge:** A Device Simulator left running made the whole UI look shrunken to the user; stop it after phone checks.
- **Related files:** Clean the Party! `CLEAN_THE_PARTY_MISTAKE_LOG.md` CTP-073, `mistakes_and_lessons.md`.
- **Status:** Resolved

### M-017: A bash heredoc ate a backslash in an edit script (repeated)
- **Date:** 2026-12-06
- **Project:** Clean the Party!
- **Category:** Studio, Luau, QA
- **Task:** Edit a Luau file with a Python script passed through `python - <<'EOF'`.
- **What happened:** `"\\n"` in the script reached Python as `\n`, which put a raw line break inside a Luau string. The project's rule 11 already warned about heredocs eating backslashes (CTP-068 and two earlier cases).
- **Root cause:** Trusted a quoted heredoc to pass text unchanged, and the rule had no mechanical check.
- **Previous assumption / failed approach:** `<<'EOF'` passes backslashes through untouched.
- **Correct understanding / correct approach:** On this setup, backslashes can change before the shell sees them. Put any edit script that needs a backslash in a file (Write tool), or build it with `chr(92)`.
- **Solution:** Fixed the line; new `tools/lint_strings.py` flags any Luau short string that runs into a line break (0 false positives on 35 scripts).
- **Prevention rule:** Seen more than twice: lint before every sync. Studio's `loadstring` compile check in the patch is the second net.
- **Reusable knowledge:** A string lint is about 80 lines of Python. It must understand `--` comments, `--[[ ]]` blocks, `[[ ]]` / `[=[ ]=]` long strings and escapes.
- **Related files:** Clean the Party! `tools/lint_strings.py`, `CLEAN_THE_PARTY_MISTAKE_LOG.md` CTP-084, `mistakes_and_lessons.md` rules 11-12.
- **Status:** Resolved
- **Recurred 2026-12-07:** VideoIntelligence VI-L018. A Windows path in a Markdown patch lost its doubled backslashes; the output was right only because the path had no `\n` or `\t`. Per-project lints don't cover new projects, so the general guard is a Claude Code PreToolUse hook that rejects Bash commands combining `python`, a heredoc and a backslash.
- **Hook installed 2026-12-07 (user approved):** `~/.claude/hooks/block_python_heredoc_backslash.py`, registered under PreToolUse/Bash in `~/.claude/settings.json`.
  - Its self-test (`--self-test`) covers 10 block and 8 allow cases.
  - Verified live: a heredoc with a backslash was denied with the fix in the message, and a clean heredoc ran.
  - Each run takes about 0.16 s. It fails open on internal errors.
  - Probe findings: only a doubled backslash collapses; a single `\d`, `\"` or `\$` passes unchanged. The hook sees the command before the collapse, so the collapse happens when the Bash tool hands the command to bash. The Edit and Write tools keep backslashes.
- **Recurred 2026-12-08 (Clean the Party CTP-114), caught by the hook:** a Python edit with a backslash went into a heredoc again. The hook denied it before it ran, and I made the change with the Edit tool. Nothing wrong was written: the mechanical check works where my memory of the rule did not.
- **Recurred again 2026-12-08 night (Clean the Party CTP-117), caught by the hook:** a Python heredoc to add a table row to this vault's Scoreboard used `"\n"`. Denied before it ran; the Edit tool made the change. Twice in a day: any edit that needs a line break goes through the Edit tool or a script file, never `python - <<EOF`.

### M-018: A phone layout fix moved a button onto the thumbstick
- **Date:** 2026-12-06
- **Project:** Clean the Party!
- **Category:** UI, QA
- **Task:** Fix the Settings button hanging off the bottom of a Galaxy A06 screen.
- **What happened:** Squeezing the menu put Settings on screen, with the centre of the resting thumbstick circle inside it, so a thumb pressing the stick to walk would open Settings. The phone audit passed: it checked off-screen buttons, not what sits under the stick. The same class of miss as the Party Wheel over CLEAN (CTP-074).
- **Root cause:** Checked the reported symptom ("off screen") and not what the moved button now covers.
- **Previous assumption / failed approach:** On screen and not overlapping other game buttons means tappable.
- **Correct understanding / correct approach:** Roblox's own touch controls take space too. A GUI button over the thumbstick's resting circle takes the touch and the stick never starts.
- **Solution:** On short phones Settings moves next to Rebirth and the stack pins to the top. The audit gained STICK: a button over the inner 80% of `TouchGui...ThumbstickStart`.
- **Prevention rule:** Seen twice (CTP-074, CTP-083): after any phone layout change, audit COVER and STICK, and look at what each moved button sits on.
- **Reusable knowledge:** `PlayerGui:GetGuiObjectsAtPosition(x, y)` at the stick centre lists anything that would take that touch.
- **Related files:** Clean the Party! `tools/audit_touch.luau`, `CLEAN_THE_PARTY_MISTAKE_LOG.md` CTP-081 and CTP-083.
- **Status:** Resolved
- **Recurred 2026-12-07 (twice, CTP-112):**
  - The AUTO button, moved beside CLEAN, drew over the Rooms panel. Only the capture showed it, and AUTO now hides while a window is up.
  - On the iPhone 17 Pro, the menu skipped its compact layout because four rows fit. But its lift is capped, so Settings sat on the stick, 0 px from its centre. The menu now goes compact whenever it can't be lifted clear. Run the audit on each phone, not only the shortest one.

### M-019: Fixed a tool bug in the one tool that failed, not in its siblings
- **Date:** 2026-12-06
- **Project:** Clean the Party!
- **Category:** Studio, QA
- **Task:** Patch a 275k-character client script into Studio with `patch_studio.py`.
- **What happened:** The write failed with "Provided string length (274852) is greater than or equal to max length (200000)". The same limit had already been fixed in `make_patch.py`, but not in `patch_studio.py` or `sync_full.py`, which write Source the same way.
- **Root cause:** The first fix treated the failing tool as the bug, when the bug was in the operation all three tools share.
- **Previous assumption / failed approach:** Fix the tool that broke.
- **Correct understanding / correct approach:** Grep every tool for the same operation (`grep -n "Source = " tools/*.py`) and fix them together.
- **Solution:** Each writer uses `Source` under 200k characters and `ScriptEditorService:UpdateSourceAsync(script, function() return src end)` above it.
- **Prevention rule:** Seen twice: a tooling fix is not done until a grep shows every tool doing the same thing has it.
- **Reusable knowledge:** Setting `Script.Source` stops at 200,000 characters; `UpdateSourceAsync` from plugin context takes larger sources.
- **Related files:** Clean the Party! `tools/make_patch.py`, `tools/patch_studio.py`, `tools/sync_full.py`, `CLEAN_THE_PARTY_MISTAKE_LOG.md` CTP-085.
- **Status:** Resolved
- **Recurred 2026-12-07 (CTP-112):** a new fourth tool, `tools/sync_pairs.py`, was written without the fallback and failed on the same limit. Nothing was written. Rule extension: a new tool copies the existing tools' safeguards before its first run. It now has the fallback and also hashes the source after writing.

### M-020: Debugged a black world that was a minimized Studio window
- **Date:** 2026-12-06
- **Project:** Clean the Party!
- **Category:** Studio, QA
- **Task:** Screenshot the map during a playtest.
- **What happened:** `screen_capture` returned the full HUD over a black screen, twice (the first time I moved on without finding out why). Probes of the camera, Lighting and full-screen GUI were all normal.
- **Root cause:** Studio was minimized. A minimized Studio stops drawing the 3D view, but the MCP capture still draws the GUI layer.
- **Previous assumption / failed approach:** A black world means a game bug (lighting, streaming or a cover frame).
- **Correct understanding / correct approach:** Check the window first: a desktop screenshot showed no Studio window on either monitor, and restoring it from the taskbar fixed every capture.
- **Solution:** Restore the window, then capture.
- **Prevention rule:** Seen twice: HUD over black in a capture means take a desktop screenshot before any game debugging.
- **Reusable knowledge:** MCP captures depend on the Studio window being drawn; minimized or occluded windows give misleading images.
- **Related files:** Clean the Party! `CLEAN_THE_PARTY_MISTAKE_LOG.md` CTP-086.
- **Status:** Resolved

### M-021: A new full-screen moment printed its title over the HUD
- **Date:** 2026-12-06
- **Project:** Clean the Party!
- **Category:** UI, QA
- **Task:** A hatch animation (a 3D present that shakes, opens and lets the pet out) before the pet cards.
- **What happened:** The reveal's title printed over the tutorial card on desktop. On a Galaxy A06 the reveal filled the screen's height, so the title sat on the coin bar and its hint on the bag bar. It was the second overlay that ignored what was already on screen (the first was a level-up banner landing on the pet card, a timing miss).
- **Root cause:** Checked the overlay's own pieces, not what lies under its title and footer rows in the states a player is in (tutorial phase, phone).
- **Previous assumption / failed approach:** A dark backdrop makes whatever is under it not matter.
- **Correct understanding / correct approach:** A 35% backdrop still shows text through it. Hide the HUD pieces in those rows while the moment runs and restore them through their own refresh functions, so their other show/hide rules still hold.
- **Solution:** The tutorial card, coin bar, day lines and bottom bars hide while the backdrop exists, driven by `ChildAdded`/`ChildRemoved` on the ScreenGui.
- **Prevention rule:** Seen twice: before shipping any overlay, look at its title and footer rows on the tutorial-phase screen and on the smallest phone.
- **Reusable knowledge:** Restore hidden HUD through the code that owns each piece, not from a saved table of Visible values, so its other show/hide rules (open panels, banners) still hold.
- **Related files:** Clean the Party! `src/client/UI.luau` (hatch reveal, `refreshTutCard`, `bottomHud`), `CLEAN_THE_PARTY_MISTAKE_LOG.md` CTP-075 and CTP-087.
- **Status:** Resolved
- **Recurred 2026-12-07 (third and fourth cases):** Clean the Party CTP-107: an offer card covered the room line. CTP-109: with the inventory open, toasts hid under the party banner. Mechanical check added: `tools/audit_ui_overlap.luau` lists every visible text or button that overlaps a new card or toast, and says which one is drawn on top. Spot-checked on CTP-107: the room line at its old spot gave 2 overlaps, and the fix gave 0.
- **Recurred 2026-12-08 (fifth and sixth cases, by windows):** Clean the Party CTP-113. The 1080p inventory's edge cut 65 px off the FREE SPIN widget and about 10 px off the menu tiles. An A06 panel covered 43 of the 50 px of the compact menu's Settings tile, leaving a sliver beside it. Only captures showed them: the mechanical check existed, but I ran it for new cards only, never with a window open. Windows count as on-screen moments: run the overlap probe with each window open, on each phone and at 16:9. The fix pattern is to hide what a window would cut, and bring it back on close.
- **Recurred 2026-12-08 (seventh and eighth cases):** Clean the Party CTP-117. The party banner drew over every window's title on phones; the scans ran while it was down, and a capture showed it. The first STATS tab ran 5 px into the star pill, and the touch audit passed it because its COVER check compares buttons only. With a window open, force the timed moments too (the party banner's phase), and measure a new element against every drawn frame.

### M-022: A setting was read everywhere and set nowhere
- **Date:** 2026-12-06
- **Project:** Clean the Party!
- **Category:** UI, Luau
- **Task:** Test the hatch's Reduced Motion path.
- **What happened:** A Reduced Motion flag gated the hatch's drop and shakes, pet bursts, spinning props and the dance floor, about 25 reads in three modules. Its only writes were the `= false` defaults, so no player could turn it on and the calm path had never run.
- **Root cause:** I built the readers of a setting and never its writer. Every effect's review passed because each one did respect the flag.
- **Previous assumption / failed approach:** An effect that checks the flag means the feature exists.
- **Correct understanding / correct approach:** A setting is a writer (a UI control or a platform default), storage and readers. Check all three.
- **Solution:** A Settings row saved on the server, defaulting to Roblox's own `GuiService.ReducedMotionEnabled` when unset, and applied to both modules with the state.
- **Prevention rule:** For each flag a feature reads, grep for its assignment. A flag set only by its default is dead.
- **Reusable knowledge:** On Roblox, `GuiService.ReducedMotionEnabled` is readable from a LocalScript; `UserGameSettings().ReducedMotion` is not (capability error).
- **Related files:** Clean the Party! `src/client/UI.luau` (Settings row, state apply), `src/client/WorldFX.luau`, `CLEAN_THE_PARTY_MISTAKE_LOG.md` CTP-088.
- **Status:** Resolved

### M-023: A tutorial-gated menu hid what the player got out of order
- **Date:** 2026-12-06
- **Project:** Clean the Party!
- **Category:** UI, retention
- **Task:** A real present purchase, end to end.
- **What happened:** A player on tutorial step 1 opened a present. The pet was saved, equipped and followed them, but the Pets button stayed hidden until the tutorial ended.
- **Root cause:** Menu unlocks keyed only on the tutorial step assume players follow its order; the present stands work at any time. Earlier tests used a finished save or a crafted payload, which never hit the gate.
- **Previous assumption / failed approach:** New players do things in tutorial order.
- **Correct understanding / correct approach:** Unlock a menu on what the player has as well as on the step: owning a pet shows Pets.
- **Solution:** Pets unlocks once a pet is owned, held until the hatch reveal closes, then announced with the usual "New" toast.
- **Prevention rule:** List what a player can get outside the tutorial order (shops, gifts, codes, prizes) and check each has a way in. Test real purchases as a fresh player.
- **Reusable knowledge:** Hold an unlock toast until a full-screen moment closes (see M-021).
- **Related files:** Clean the Party! `src/client/UI.luau` (`refreshMenuUnlocks`), `CLEAN_THE_PARTY_MISTAKE_LOG.md` CTP-089.
- **Status:** Resolved

### M-024: A debug setter didn't replicate, and a working feature looked broken
- **Date:** 2026-12-06
- **Project:** Clean the Party!
- **Category:** QA, Studio
- **Task:** Check that Reduced Motion stops the spinning props.
- **What happened:** After a Studio-only debug call set the save's setting, a 1 s sample still showed a prop spinning. The client only heard of the change at the next 5 s state resend.
- **Root cause:** The debug setter wrote server data without the dirty mark gameplay writes use. I had trusted it because an earlier change seemed to appear at once; that was the periodic resend.
- **Previous assumption / failed approach:** A debug write is live on the client immediately.
- **Correct understanding / correct approach:** Debug writes go through the same replication step as gameplay writes, and a probe confirms the client received the change before judging the feature.
- **Solution:** The setter now marks the session dirty; the real remote path confirmed the feature works.
- **Prevention rule:** Same class as M-004, M-010 and M-015: before calling a feature broken, prove the test's input reached it (click landed, state arrived, prompt on screen). The same holds before calling it working (2026-12-08, CTP-116): a climb test set `Humanoid.Jump = true`, which the control script resets every frame, so the character never jumped and the truck "passed" with no rise at all. `Humanoid:ChangeState(Enum.HumanoidStateType.Jumping)` jumps.
- **Reusable knowledge:** Log replicated-state arrival times on the client when testing server-driven settings.
- **Related files:** Clean the Party! `src/server/Main.server.luau` (CTPDebug), `CLEAN_THE_PARTY_MISTAKE_LOG.md` CTP-090.
- **Status:** Resolved
- **Recurred 2026-12-07:** Clean the Party CTP-100. I logged a capture with a pink screen as a camera bug: the camera sat 12.8 studs back, behind a present box. My own test code had placed the camera, so Poppercam never ran. With the player's camera (CameraType Custom), it stayed 3.4 studs from the head with nothing in between. A camera finding needs the player's own camera before it is logged.

### M-025: Trusted the GitHub API's licence field when choosing a dependency
- **Date:** 2026-12-06
- **Project:** VideoIntelligence (`OneDrive/Desktop/making money pls/VideoIntelligence`)
- **Category:** research
- **Task:** Rank and clone open-source repositories for video research.
- **What happened:** IQA-PyTorch was selected; the API reported `NOASSERTION`, but the LICENSE file is PolyForm **Noncommercial** (plus a non-commercial S-Lab licence). The project's channels are monetized.
- **Root cause:** Treated API metadata as the licence check.
- **Previous assumption / failed approach:** `license.spdx_id` is enough.
- **Correct understanding / correct approach:** Read LICENSE and LICENSE-* files (and model cards for weights) before selecting anything.
- **Solution:** Rejected it; measured the same image properties with OpenCV instead.
- **Prevention rule:** A dependency is not "selected" until its licence file's first line has been read; VideoIntelligence `tools/audit_repos.py` prints it for every clone.
- **Reusable knowledge:** Unauthenticated GitHub API = 60 requests/hour.
- **Related files:** VideoIntelligence `knowledge_base/lessons_learned/ADAPT_OR_DIE.md` VI-L001
- **Status:** Resolved

### M-026: Built statistics on a detector I had not validated, an hour after writing the rule to validate first
- **Date:** 2026-12-06
- **Project:** VideoIntelligence
- **Category:** research, QA (same family as M-008 and M-011)
- **Task:** Cross-creator thumbnail statistics.
- **What happened:** OpenCV Haar face counts went into a published table; a spot check showed it missed a half-frame face (Veritasium "0% faces") and found two false faces on a MrBeast thumbnail. The project's rule "validate a detector on ground truth first" had been written for cut detection the same hour.
- **Root cause:** The rule lived in a document, not in the code path that produced the numbers.
- **Previous assumption / failed approach:** A standard OpenCV detector is good enough.
- **Correct understanding / correct approach:** Hand-label a small set with a contact sheet (P-002), score detectors against it, and make the aggregator refuse to run without a fresh passing validation. YuNet scored 12/12, Haar 83% presence / 42% count.
- **Solution:** `validate_thumbs.py` + a guard in `aggregate_creators.py` (checks the validation is newer than the detector code and above threshold).
- **Prevention rule:** Seen twice in one project, so it became a mechanical guard: statistics scripts check a saved validation before running.
- **Reusable knowledge:** Guard the aggregator, not the analyst: a rule the code checks holds even when nobody remembers it.
- **Related files:** VideoIntelligence `tools/validate_thumbs.py`, `tools/aggregate_creators.py`, VI-L007, VI-L012
- **Status:** Resolved (guard tested: blocked, then passed)

### M-027: Wikilinked into the read-only LihFolk folder from new notes
- **Date:** 2026-12-06
- **Project:** Roblox Development Intelligence (vault section `16 Roblox Development Intelligence`)
- **Category:** research
- **Task:** Write about 20 research notes and connect them to related vault notes.
- **What happened:** 12 new or rewritten notes carried about 38 `[[...]]` links to LihFolk V2 notes (for example Declarative UI - React-Lua and Fusion). `vault.py check` then failed with "missing link/embed" for each one.
- **Root cause:** I assumed any title in the vault is a valid wikilink target, and I didn't run the checker until many notes were written. `kb.py search` shows LihFolk "See also" lines in `[[...]]` form, which invites copying them.
- **Previous assumption / failed approach:** Obsidian resolves any title, so the link is fine.
- **Correct understanding / correct approach:** `vault.py` treats `11 LihFolk V2` and `12 GunRNG Vault` as vendored, so they are not link targets. Reference them as backtick paths (`` `11 LihFolk V2/<folder>/<note>.md` ``), like the existing notes do.
- **Solution:** A script rewrote each wikilink whose title exists only in LihFolk into its backtick path and reported ambiguous titles (`C:\Users\Hayde\Roblox-Dev-Research\tools\fix_vendored_links.py`). The check then passed, apart from planned forward links.
- **Prevention rule:** Run `vault.py check` after every 2–3 new notes. Never wikilink into a vendored folder. Related to M-001 (same folder, different mistake): if it repeats, promote it.
- **Reusable knowledge:** The checker strips inline code before checking links, so backtick paths are the house style for cross-references to read-only notes.
- **Related files:** `_tools/vault.py` (`VENDORED`), the script above
- **Status:** Resolved (check passes)

### M-028: Counted listed game passes as passes on sale (third case of trusting what a dataset seems to measure)
- **Date:** 2026-12-06
- **Project:** Market research (`Roblox-Market-Intel`, [[Top Games Analysis 2026-12]])
- **Category:** research, monetization (same family as M-002 and M-026)
- **Task:** Analyze game-pass pricing across the tracker's 7.5K games.
- **What happened:** The earlier analysis reported 73 passes for Murder Mystery 2 and 26 for Adopt Me. Only 3 and 5 are on sale. 25% of all listed passes (17,475 of 71,065) have no price.
- **Root cause:** I took a table's row count as the quantity I wanted, without defining the measure or spot-checking one known game. This is the third time a data source was read at face value: M-002 (tracker coverage read as market supply) and M-026 (an unvalidated detector) are the other two.
- **Previous assumption / failed approach:** One row in `passes` is one pass a game sells.
- **Correct understanding / correct approach:** Define every metric in one line (on sale = price above 0) and spot-check it against one known case before publishing.
- **Solution:** `pass_analysis.py` filters `price > 0` ([[Game Pass Market Analysis 2026-12]]). A note in Top Games Analysis now flags the old counts.
- **Prevention rule:** Promoted, as the third case of the family: rule 6 above, and in the global CLAUDE.md.
- **Reusable knowledge:** In the trend tracker, a pass with no price is off sale, or possibly a fetch gap. Big games keep retired passes listed.
- **Related files:** `C:\Users\Hayde\Roblox-Dev-Research\tools\pass_analysis.py`
- **Status:** Resolved (recounted with the filter)
- **Caught 2026-12-07 (the rule worked):** Clean the Party CTP-111. A new colour check (BLEND) was spot-checked on the case it was written for, with the sand set back to the floor's colour, and it reported nothing. It required floor contact, but the sand sits 0.25 studs above the floor inside its frame. It was fixed before any of its numbers were used.
- **Recurred 2026-12-08 (Clean the Party CTP-113):** a UI audit reported "prompt billboards draw over the menu", and the finding was kept as a judgement call for a day. The audit had read the children of BillboardGuis, which lay out in their own canvas, as screen positions. A spot-check of one flagged case against the prompt's real position would have shown it. The audit now skips BillboardGuis and SurfaceGuis.

### M-029: Converted a project's score from its first table and missed three later re-scores
- **Date:** 2026-12-07
- **Project:** Clean the Party (vault: [[Clean the Party - Scoreboard]], [[Clean the Party - Research-Backed Improvements]])
- **Category:** QA, research
- **Task:** Convert the project scoreboard into the new 100-point [[Roblox Game Quality Scorecard]].
- **What happened:** I read only the first 60 lines of the 187-line scoreboard and converted its 2026-12-05 baseline table to 39.5/100, with 20 points pending. Three dated re-scores further down had moved Gameplay, UI/UX, Visuals, Audio and Technical quality up, and the receipt handler had been tested. With the latest evidence, the conversion is 57.5. I caught it while linking the hubs, before commit.
- **Root cause:** I took the top of a living document as its current state. The token-saving rule "read only what you need" was applied to a note whose later sections changed the answer.
- **Previous assumption / failed approach:** The first scoreboard table is the current score.
- **Correct understanding / correct approach:** A note with dated sections (re-scores, history, updates) is current only at its latest entry. Read the History table or the last dated section first.
- **Solution:** Re-converted from the latest re-scores and noted the correction in the scorecard's use log.
- **Prevention rule:** Before quoting a score, status or count from a vault note, `grep -n "^## "` for dated sections and read the newest one. If this repeats, add it to the promoted rules.
- **Reusable knowledge:** Project scoreboards here are append-only logs. The newest re-score and the History table hold the current state.
- **Related files:** `14 Clean the Party/Clean the Party - Scoreboard.md`
- **Status:** Resolved (corrected before commit)

### M-030: Reused a 6.5 s crowd applause as the purchase sound, picked by name without measuring it
- **Date:** 2026-12-07
- **Project:** Clean the Party (project log CTP-092)
- **Category:** sound, monetization
- **Task:** Choose the sound a player hears when a purchase goes through.
- **What happened:** After a Studio test purchase, the user said the purchase sound was annoying, not satisfying. Every purchase played the crowd applause also used for a 100% room and a rebirth. Measured, it is 6.47 s long, swells for 0.73 s before it lands, and has a peak of 1.00 and an RMS of 0.31. The two clips that replaced it measure 0.56/0.11 and 0.17/0.08.
- **Root cause:** The sounds were picked by name and store description; none was listened to or measured (SOUNDS.md said so). Then one celebration clip was reused for a different moment that happens often. [[UI Sounds]] already gave the purchase target (a coin or register layer plus a bright chime, 300-800 ms), and I never checked the pick against it.
- **Previous assumption / failed approach:** A celebration sound fits every reward moment, and a clip's name says what it sounds like.
- **Correct understanding / correct approach:** A purchase cue lands at once and is over in under a second. A long swell delays the reward and repeats on every purchase. Measure each candidate's length, attack and level (P-017) and check them against the event's row in [[UI Sounds]] and against [[What Makes a Sound Satisfying]]. The user's ear decides last.
- **Solution:** A coin clink (0.02 s attack, loud for 0.30 s), then a sparkle ding 60 ms later at pitch 1.05 ±3 %. The applause stays only on a 100% room and a rebirth. A SoundService probe checked two test purchases, and the user approved the result by ear.
- **Prevention rule:** Before assigning a sound to an event, check its measured length and attack against the event's row in [[UI Sounds]]. Never reuse a long stinger for another moment. This is the first case in the sound category.
- **Reusable knowledge:** A Pro Sound Effects name describes what was recorded, not how long the clip swells or how loud it is. For example, Cash Register 2 starts 0.53 s late, which rules it out as a purchase cue despite its name.
- **Related files:** Clean the Party `src/client/Sounds.luau`, `src/client/UI.luau` (the `bought` handler), `SOUNDS.md`
- **Status:** Resolved (probe in play, and the user's approval by ear)

### M-031: Placed props by typed coordinates and judged them by eye from a distance, and 14 floated
- **Date:** 2026-12-07
- **Project:** Clean the Party (project log CTP-093, CTP-101)
- **Category:** world building, QA
- **Task:** Make every room "fully polished, no oddly placed items" (the user's whole-game playtest request).
- **What happened:** In 7 rooms, centrepieces, mirror balls and chandeliers hung on ropes that ended in open sky, and the voxel pass had turned round props into plain cubes. After those fixes, a placement audit still found 7 floaters that no capture had shown:
  - balloon strings that ended in mid-air;
  - bench planks with no legs, 1.3 studs above the grass;
  - balls over a thin pit fill;
  - a bench back 0.15 above its seat;
  - an LED wall 0.45 off its wall;
  - windows 0.4 out from the wall.
- **Root cause:** Positions were typed in per prop and checked in captures from a distance, where a 0.15-1.3 stud gap doesn't show. Nothing asked what a hanging prop hangs from.
- **Previous assumption / failed approach:** A capture that looks fine means the props are placed right.
- **Correct understanding / correct approach:** Measure placement, then look:
  - group the parts that touch, and report any group that touches no structure (floor, walls, beams);
  - report parts through a wall, parts sunk into the floor, overlapping objects and blocked paths;
  - then capture each hit before fixing it.
- **Solution:** Clean the Party `tools/audit_props.luau` reports FLOAT, WALL, CLASH, SUNK, BLEND and PATH for each room. Fixes: a ceiling beam for every hanging prop, plus legs, strings, weights and flush back panels for the rest. Final run: every count was 0 in all 10 rooms (3,386 parts), except one clash that is by design.
- **Prevention rule:** After any world edit, run the placement audit and get every count to 0, or explain each line, before calling a room done.
- **Reusable knowledge:**
  - Union-find over touching world-space boxes (0.15 stud tolerance) finds the floating groups.
  - A ceiling beam must count as structure, or every hanging prop reports as floating.
  - `PathfindingService` with agent radius 2 checks that each door, truck and present can be reached.
- **Related files:** Clean the Party `tools/audit_props.luau`, `src/server/Services/RoomDressing.luau`, `src/server/Services/WorldBuilder.luau`, `PLAYTEST_2026-12-07.md`
- **Status:** Resolved (audit at 0 in every room, plus captures)

### M-032: Checked colours part by part, so four things vanished into what they sat on
- **Date:** 2026-12-07
- **Project:** Clean the Party (CTP-094, CTP-102, CTP-103, CTP-111)
- **Category:** art, readability
- **Task:** The same whole-game polish pass.
- **What happened:** Four times in one playtest, a part took the colour of what it sat on or what lay over it:
  - The first-step broom was the same orange as its stand.
  - After that fix, the tutorial's orange highlight turned the new blue stand and yellow broom back into one orange block. Its text still said "orange stand".
  - The sandbox's sand was the floor's exact colour (240, 210, 150). A full sandbox read as empty, and I first logged it as "no sand".
  - In the kitchen, a white present pedestal and a white plinth trim vanished into the white floor.
- **Root cause:** Colours were chosen per part and never compared with the part's neighbour, with the floor in every room a reused part is placed on, or with the states the game draws it in (highlighted, tutorial).
- **Previous assumption / failed approach:** A part that exists and has a colour can be seen.
- **Correct understanding / correct approach:** Readability is contrast with neighbours. Measure it as RGB distance where a script can, and capture every state the part is drawn in where it can't.
- **Solution:**
  - A blue stand and a yellow broom.
  - A lighter highlight fill on models.
  - Golden sand.
  - Pedestals in their present's colour.
  - A gold rim under the pink plinth.
  - The placement audit's BLEND check flags any low, flat part within 0.07 RGB distance of the floor tile under it.
- **Prevention rule:** After any colour change, run the BLEND check and look at the part in every state the game draws it in. A part reused across rooms takes its colour from what it belongs to.
- **Reusable knowledge:** The first BLEND version required floor contact, so it missed the very sand it was written for: that sand sits 0.25 above the floor. Spot-check a detector on its known bad case first (M-026, M-028).
- **Related files:** Clean the Party `tools/audit_props.luau`, `src/client/UI.luau` (`pointAt`), `src/server/Services/RoomDressing.luau`, `src/server/Services/WorldBuilder.luau` (`buildStand`)
- **Status:** Resolved (BLEND at 0 in every room, plus captures)

### M-033: Pass offers a player without passes could not find, read or trust
- **Date:** 2026-12-07
- **Project:** Clean the Party (CTP-096, CTP-097, CTP-105, CTP-108)
- **Category:** monetization, UI
- **Task:** Well-timed game pass pop-ups, including an Auto Clean pass. The user's example: a full bag offers Infinite Storage.
- **What happened:**
  - Auto Clean's only entries were a 57x14 px switch and the store. Nothing ever offered it.
  - The bag-full pass button showed a name and a price, but no reason to buy.
  - Offer cards were text only, with no price before Roblox's prompt.
  - Their button said "Show me" but opened the purchase prompt.
  - A pop-up's pass price stayed "…" for good, because the price helper refreshes only open panels.
- **Root cause:** The offers were judged from the code and on the creator's account, which owns every pass. The screens a player without passes sees were never looked at as a child would see them.
- **Previous assumption / failed approach:** If the pass exists and a store sells it, players will find it.
- **Correct understanding / correct approach:** Every pass needs three things:
  - an entry where players look, beside the action it changes;
  - one offer at the moment its need is felt, with gates for the session start, the gap between offers and once a session;
  - a card with a picture, one line, the real price and a button that says it buys.
- **Solution:**
  - An "🤖 AUTO 270" button beside CLEAN.
  - An Auto Clean offer at a sale after 120 pieces cleaned by hand.
  - "♾️ Never full again!" on the bag-full card.
  - Picture-first offer cards with the price, and "Get it" on the button.
  - `setPriced`, which re-sets a priced text until it loads.
- **Prevention rule:** Play with no passes (P-010) and look at every pass's entry, offer and card on screen. A button that opens a purchase prompt says so.
- **Reusable knowledge:** A Studio debug action that ages the session (`CTPDebug Session`) tests time-gated offers without waiting minutes.
- **Related files:** Clean the Party `src/client/UI.luau` (`showOffer`, `bagFullPopup`, `setPriced`, `autoAction`), `src/server/Services/EconomyService.luau`, `src/shared/Config.luau`
- **Status:** Resolved in play. The real purchase dialogs are untested: there are no real-money purchases, and the prompt can't be hooked.

### M-034: Checked new UI in the desktop Studio window only, and it failed on phones in 10 ways
- **Date:** 2026-12-07
- **Project:** Clean the Party!
- **Category:** UI, QA
- **Task:** Check the evening's new buttons and cards (an AUTO button, offer cards, a bag-full card, toasts beside a window, a codes row, badges) on phones.
- **What happened:** All of it had been verified in a 965x396 Studio window. In the Device Simulator (Galaxy A06 and iPhone 17 Pro, UI scale 0.55) it failed in 10 ways:
  - tap targets of 22 to 30 px, and 8 to 9 px text;
  - the offer card over the bag bar, which also happens on a 16:9 desktop;
  - toasts over an open window's ✖, and a toast with icons whose text overflowed its box;
  - a second copy of the toast placement code that undid the first;
  - Settings on the iPhone's thumbstick.
- **Root cause:** Sizes were picked in layout units for a mouse, and the check ran in one viewport. Things placed beside a window used fixed widths.
- **Previous assumption / failed approach:** If it looks right in the Studio window, which runs at the same 0.55 scale, it looks right on phones.
- **Correct understanding / correct approach:** Phones add things the Studio window lacks:
  - Roblox's jump button and thumbstick, which take space and touches;
  - safe-area insets;
  - screens only 280 to 323 px tall;
  - fingers, which need 36 px targets.

  At scale 0.55, that means at least 66 units for a tap target and 18 units for 10 px text.
- **Solution:** Tap areas (`growTap`); touch-only sizes for the badge and the AUTO button; the toast column sized from the open window's measured room; the menu going compact when it can't be lifted clear of the stick; and icon rows that grow their label.
- **Prevention rule:** Seen twice: the offer card fix (CTP-107) passed at 965x396 and failed at 16:9 and on phones, and now this batch. Every new Roblox button or card goes through a short Android (Galaxy A06), an iPhone and 16:9 before it is done. Promoted to CLAUDE.md.
- **Reusable knowledge:**
  - The touch audit (`tools/audit_touch.luau`) catches size, top bar, jump, screen edges, covering and thumbstick problems.
  - An overlap probe (`tools/audit_ui_overlap.luau`) catches cards drawn over HUD.
  - Neither catches a fixed-width element beside a window. Measure the window's edge and its ✖ against the element.
- **Related files:** Clean the Party! `src/client/UI.luau` (`placeToasts`, `showOffer`, `bagFullPopup`, the menu loop), `src/shared/Icons.luau` (`buildFlow`), `tools/audit_touch.luau`, `CLEAN_THE_PARTY_MISTAKE_LOG.md` CTP-107 and CTP-112.
- **Status:** Resolved in the Device Simulator. Real phones and a 1080p desktop are untested.
- **Recurred 2026-12-08 (Clean the Party CTP-113):** the older screens had the same fault.
  - The pet inventory, a 1000x620 desktop window shrunk to fit a phone, drew its buttons at 11 to 21 px and its text at 4 to 9 px. No size change inside a shrunk window can reach 36 px. Phones now get their own 1230x490 layout at full scale.
  - Rows, badges, the wheel and the shop room drew lines at 8 to 9 px, and seven buttons were under 36 px.
  - The 1080p desktop, untested before, showed the inventory over the FREE SPIN widget and the menu's tiles. Both now step aside while it is open.
  - New rule: a window that would fit below 1 on a phone gets its own phone layout. Rule 7 now gives the unit formula.
  - Mechanical check: the project's scroll scan (`tools/scan_touch.luau`) runs the touch audit at each scroll step of every list. It found the 8 to 9 px rows below the fold that the HUD-only runs had missed.
  - The test player had pets, so the empty inventory, every new player's first view, went unmeasured until the last run; its line drew at 9 px. Measure each screen's empty state too.

### M-035: Hit Luau's 200-local limit twice in one task
- **Date:** 2026-12-07
- **Project:** Clean the Party!
- **Category:** Luau, Studio
- **Task:** Small UI fixes in a 290k-character client script (`UI.luau`).
- **What happened:**
  - First, two new script-wide locals failed the compile: "Out of local registers ... exceeded limit 200".
  - Second, the error came with no new local at all, from a closure that captured an existing top-level local function.
  - Both times the sync compiled with `loadstring` before writing, so Studio never got a broken script.
- **Root cause:** Treated the limit as "count your `local` lines". Luau seems to give a local function no register while nothing captures it (Probable). Tests in one call: a new `local zz = 1` compiled; a closure capturing `placeToasts` failed; closures capturing locals that were already captured compiled.
- **Previous assumption / failed approach:** Removing one local frees room for another. In fact, removing an uncaptured local function freed nothing.
- **Correct understanding / correct approach:** In a script at the limit:
  - keep new state in block scopes, attributes or instance names;
  - connect existing functions directly (`signal:Connect(fn)`) instead of wrapping them;
  - when a compile fails, bisect it by edit pair, compiling after each pair.
- **Solution:** Toast placement listens through direct connections plus a "Fit" attribute that the inventory sets. The tutorial's duplicate function was removed.
- **Prevention rule:** Seen twice in one task: the rule is now in the project's `mistakes_and_lessons.md` (rule 23). The mechanical check is the sync's compile step.
- **Reusable knowledge:** The limit applies per function, and the main chunk counts every top-level local still in scope. A `do ... end` block frees its locals at `end`. Splitting a big script into modules is the lasting fix.
- **Related files:** Clean the Party! `src/client/UI.luau`, `tools/sync_pairs.py`, `CLEAN_THE_PARTY_MISTAKE_LOG.md` CTP-112.
- **Status:** Resolved (why a capture costs a slot: Confirmed 2026-12-08, below)
- **Recurred 2026-12-08 (third case):** Clean the Party CTP-117. A `local function` added at UI.luau's top level failed the sync's compile at `nextSlotLevel`; I had not re-read rule 23 before editing. Measured in Studio's compiler the same day: only locals that code reads take a slot (250 unused `local aN = {}` compiled, 201 read ones failed), and a never-written literal folds into a constant. That explains the "Probable" above: a capture is a read. A lint that counted the script's layout ended 12 off (UI.luau's `local clientEvent`, read later, took no slot either), so it was not kept. The exact measure is a Studio probe, `tools/locals_headroom.luau`: it prepends K read locals and compiles until one fails, giving the headroom and where the chunk fills (UI.luau 0, ShopShowroom 92, WorldBuilder 162).

### M-037: Kept per-weld state in a weak table keyed by the Weld, and the vacuum head spun to -172 degrees
- **Date:** 2026-12-08
- **Project:** Clean the Party!
- **Category:** Luau, animation
- **Task:** Keep an upright vacuum's floor head flat on the floor whatever the push angle, every frame.
- **What happened:** Each frame turned the head's welds from their built C0, saved in a table with weak keys (`__mode = "k"`) keyed by the Weld. In play the head turned further every time, to -172.6 degrees.
- **Root cause:** Luau can collect an Instance's Lua wrapper while the Instance still exists. The entry vanished, the already-turned C0 was read back as the base, and the turn compounded.
- **Previous assumption / failed approach:** A weak-keyed table entry lives as long as the Instance does.
- **Correct understanding / correct approach:** Keep state that must last on the Instance (an attribute), or in a strong table cleaned on `Destroying`.
- **Solution:** `ToolModels.BuiltC0` stores the built C0 in a "LevelBase" attribute on the weld; `ToolModels.LevelHead` turns from it. Probes read 4 to 9 degrees, stable, at three tool levels.
- **Prevention rule:** Never key a weak table by Instances for lasting state. In the project's `mistakes_and_lessons.md` as a once-so-far rule.
- **Reusable knowledge:** A pose recomputed every frame must start from a stored rest value, never from the current one. `Clone` copies a live pose too: reset Motor6D and AnimationConstraint `Transform` on a cloned avatar.
- **Related files:** Clean the Party! `src/shared/ToolModels.luau`, `src/client/ToolAnimator.luau`, `src/client/ShopShowroom.luau`, `CLEAN_THE_PARTY_MISTAKE_LOG.md` CTP-118.
- **Status:** Resolved

### M-036: Posed the character like a picture, and the server and the physics rig still acted on it
- **Date:** 2026-12-08
- **Project:** Clean the Party!
- **Category:** Studio, animation, QA
- **Task:** Stage store-page shots (icon and thumbnails) from real gameplay moments in Play mode.
- **What happened:**
  - With the HumanoidRootPart anchored on the client for posing, holding E cleaned 0 pieces at 25 spots, and a new room loaded 0 mess pieces.
  - A pose written in RenderStepped, PreRender or PostSimulation never showed on the avatar.
- **Root cause:** I treated a posed character as a still picture. An anchored root does not replicate, so the server kept its old position: it refused cleans on reach and sent mess for the old room. The avatar's joints are AnimationConstraints, so physics drives them, and the game's animator wrote Transform in PreSimulation, after my writes in the other events.
- **Previous assumption / failed approach:** Anchoring only freezes the body, and any per-frame event can override a joint.
- **Correct understanding / correct approach:** Move the root for real (unanchored) whenever the server must see the player, and anchor only for shots that stay on the client. Find the joint type and the event the game's animator writes in first, then write in that event, connected after it.
- **Solution:** Unanchor and move before cleaning or loading a room, then anchor for the shot. Poses are written in a PreSimulation connection made after the animator's.
- **Prevention rule:** In the project's `mistakes_and_lessons.md` as two once-so-far rules (CTP-114).
- **Reusable knowledge:** An InputBegan probe that proves the key arrived points the search at the server side. A client-anchored root is invisible to every server position check: reach, streaming and region triggers.
- **Related files:** Clean the Party! `src/client/ToolAnimator.luau`, `src/client/CleanController.luau`, `CLEAN_THE_PARTY_MISTAKE_LOG.md` CTP-114.
- **Status:** Resolved

### M-038: Shot a moving effect from along its path, and five flying bags stacked into one black blob
- **Date:** 2026-12-08
- **Project:** Clean the Party!
- **Category:** Studio, 3D, QA
- **Task:** Re-render a store thumbnail of a sale: trash bags thrown from the player into the truck, under the real sold banner.
- **What happened:** The camera looked along the throw (13 to 29 degrees off its line), so the bags in flight overlapped into one dark shape that read as a rock. Moving the camera closer made it bigger, not clearer.
- **Root cause:** I framed the subjects (the avatar and the truck) and never checked the camera's angle to the path the effect travels. Seen end-on, an arc collapses to a vertical line and its pieces overlap.
- **Previous assumption / failed approach:** Any frozen moment of a real effect reads in a still.
- **Correct understanding / correct approach:** Project the path's points to the screen for the candidate camera (its CFrame and field of view) before capturing. Keep the camera well off the path's line, and pick a freeze time that spaces the pieces along the path.
- **Solution:** The throw was rebuilt from the game's own code at 0.6 s (5 bags in the air) and the camera moved about 60 degrees off the throw's line. The arc now reads from the player to the truck (`thumb_2_sell_v2.jpg`).
- **Prevention rule:** In the project's `mistakes_and_lessons.md` as a once-so-far rule (CTP-119).
- **Reusable knowledge:** The same holds for any still or trailer frame of a thrown, flying or falling effect, and for in-game cameras that show one.
- **Related files:** Clean the Party! `src/client/UI.luau` (truck throw), `CLEAN_THE_PARTY_MISTAKE_LOG.md` CTP-119.
- **Status:** Resolved

### M-039: Filled a pet icon's disc with the pet's own colour, and the pet vanished into it
- **Date:** 2026-12-08
- **Project:** Clean the Party!
- **Category:** UI
- **Task:** Replace the AI-drawn pet icons, which looked nothing like the pets, with each pet's real voxel model.
- **What happened:** The inventory slot kept its old orb, filled with the pet's colour. That is also the model's body colour, so on the iPhone 17 Pro a 42 px Balloon Dog was a pink shape on a pink disc, and every white pet would have been white on white.
- **Root cause:** I swapped the subject inside a frame and never re-read the frame against the new subject. The orb was designed for an emoji drawn in other colours.
- **Previous assumption / failed approach:** The model reads on any background because it has shading.
- **Correct understanding / correct approach:** An icon on a disc needs contrast with the disc. Keep the subject's hue at the other end of lightness: a deep shade behind light subjects, a pale tint behind dark ones.
- **Solution:** Luminance 0.4 or more: the hue 60% toward black (golden pets: deep gold). Under 0.4: 70% toward white. Seen with light, dark, white and golden pets on the iPhone and at 1080p (`iphone_orbs_after`, `hd1080_pet_inventory`).
- **Prevention rule:** In the project's `mistakes_and_lessons.md` as a once-so-far rule (CTP-126).
- **Reusable knowledge:** Any portrait, avatar or item icon on a coloured badge, tile or rarity disc.
- **Related files:** Clean the Party! `src/client/UI.luau` (inventory grid), `CLEAN_THE_PARTY_MISTAKE_LOG.md` CTP-126.
- **Status:** Resolved

### M-040: A light with its shadows off lit the room behind the wall
- **Date:** 2026-12-08
- **Project:** Clean the Party!
- **Category:** environment
- **Task:** Turn each party room into a house, with a hallway behind its north wall.
- **What happened:** The new hallway glowed pink. The party room's corner PointLights had shadows off, so their light went straight through the wall.
- **Root cause:** I treated walls as blocking light. In Roblox a light without shadows ignores geometry; it was harmless only while nothing stood behind the walls.
- **Previous assumption / failed approach:** Lights that looked right before the change stay right after it.
- **Correct understanding / correct approach:** A shadowless light reaches everything in its range, behind walls included. When geometry is added beside a lit space, re-check every light in range of it.
- **Solution:** Aimed SpotLights (Angle 180) on Attachments in the corners, facing into the room. Seen in Play: the hallway is no longer pink and the corners still glow.
- **Prevention rule:** In the project's `mistakes_and_lessons.md` as a once-so-far rule (CTP-123).
- **Reusable knowledge:** Shadows off is a performance choice that only holds while the light has nothing to leak into.
- **Related files:** Clean the Party! `src/server/Services/WorldBuilder.luau`, `src/client/WorldFX.luau`, CTP-123.
- **Status:** Resolved

### M-041: Put ceilings on rooms before probing their tallest props, and probed them first with Size.Y
- **Date:** 2026-12-08
- **Project:** Clean the Party!
- **Category:** environment, 3D, QA
- **Task:** Ceilings for 10 party rooms.
- **What happened:** The ceilings cut a ferris wheel's top, a castle's turrets and flags, and a tree. My first probe read each part's `Size.Y` and flagged rotated parts (a chandelier disc, a carousel roof) that were not tall at all. A skylight slot, tried first, still hid the wheel's top from across the room.
- **Root cause:** Two shortcuts: a ceiling height taken from the walls instead of from what stands in the room, and a probe that read a size along the part's own axis instead of its world box.
- **Previous assumption / failed approach:** One ceiling height fits every room; a part's height is its `Size.Y`.
- **Correct understanding / correct approach:** Probe every prop's rotated (world) bounding box against the planned ceiling. Where a prop is taller than the walls, raise that room's ceiling and carry the walls up.
- **Solution:** Taller great rooms in three rooms (25 to 28 studs). Their brick bands are one piece per wall piece and a multiple of the 8-stud tile high: a Roblox `Texture` starts its tiling at each part's face edge, so neighbouring parts line up only if their extents do.
- **Prevention rule:** In the project's `mistakes_and_lessons.md` as a once-so-far rule (CTP-123).
- **Reusable knowledge:** Any enclosing change (a ceiling, a roof, a lid, a camera box) gets a world-box probe of what it encloses first.
- **Related files:** Clean the Party! `src/server/Services/HouseBuilder.luau`, `src/shared/Studs.luau`, CTP-123.
- **Status:** Resolved

### M-042: Checked a 3D guide from a camera I had moved, and missed a card hiding it on phones
- **Date:** 2026-12-08
- **Project:** Clean the Party!
- **Category:** UI, QA
- **Task:** Test the redesigned tutorial card (project CTP-122) on the Galaxy A06, the iPhone 17 Pro and 1080p.
- **What happened:** At step 4 on the A06 the ribbon to the truck looked missing. I blamed the camera, moved it twice (above the new ceiling, then facing away) until the ribbon showed, and logged step 4 as checked with that capture. The overlap probe said 0. From the spawn camera the card hid the whole arrow over the truck, part of the arrows at steps 1 and 2, and the top of the character's head at every step. Another session found it.
- **Root cause:** I explained away a missing guide instead of asking what hid it, and took my evidence from a view no new player has. The overlap probe compared GUI text boxes only, so its 0 said nothing about 3D guides, and I read it as if it did.
- **Previous assumption / failed approach:** A capture that shows the guide proves the player sees it; overlap 0 means nothing is covered.
- **Correct understanding / correct approach:** Check a guide from the player's own camera at that moment (spawn, default zoom, no moves). When something looks missing, find what hides it before moving the camera. Know what a probe measures before quoting its number (promoted rule 6, applied to probes).
- **Solution:** The other session gave phones a short card that slides clear of the guides ten times a second, and added a GUIDES section to the overlap probe. It projects the arrow's whole bob-and-spin space, the ribbon, the head and the outlined target against the card. Steps 0 to 5 on the three screens: no guide covered (project CTP-127).
- **Prevention rule:** Promoted rule 8 now covers 3D guides seen from the spawn camera; this is its seventh case.
- **Reusable knowledge:** Any tutorial arrow, waypoint beam, quest marker or nameplate under a HUD card on a short landscape phone. `Camera:WorldToScreenPoint` returns AbsolutePosition's space, so a projected point compares directly with a GuiObject's box.
- **Related files:** Clean the Party! `src/client/UI.luau` (tutorial block), `tools/audit_ui_overlap.luau` (GUIDES), `CLEAN_THE_PARTY_MISTAKE_LOG.md` (CTP-122's correction, CTP-127).
- **Status:** Resolved in the Device Simulator; a real phone pending

### M-043: Dressed a cleaning game's floor with static litter, and players swept at it
- **Date:** 2026-12-09
- **Project:** Clean the Party!
- **Category:** 3D, environment, gameplay
- **Task:** Make the party houses look lived-in after a party.
- **What happened:** Static popped balloons, party hats, gift wrap and confetti lay on the floors as decor. They looked exactly like the cleanable mess, so the player tried to clean them and nothing happened ("What is left behind? I'm not able to clean it up").
- **Root cause:** I dressed the scene for mood without asking what a player reads as interactive. In a game whose verb acts on the floor, the floor is gameplay space.
- **Previous assumption / failed approach:** Flavour litter is harmless set dressing.
- **Correct understanding / correct approach:** Anything that looks like the game's targets must be a target. Flavour goes where the verb does not reach (tables, shelves, walls, ceilings).
- **Solution:** Removed all floor litter from the house builders; the only litter is real mess.
- **Prevention rule:** Before placing decor, name the game's verbs and keep look-alikes of their targets out of the space the verbs act on.
- **Reusable knowledge:** Any game with pickups, collectables, enemies or cleanables: decor that resembles them creates false targets (the same goes for coin-coloured props in a coin game).
- **Related files:** Clean the Party! `src/server/Services/HouseBuilder.luau`, `HousePlans.luau`, `CLEAN_THE_PARTY_MISTAKE_LOG.md` (CTP-128).
- **Status:** Resolved

### M-044: Checked "text doesn't overlap" on ScreenGui text only, and world signs drew under the HUD
- **Date:** 2026-12-09
- **Project:** Clean the Party!
- **Category:** UI, QA
- **Task:** "Make sure all the text on the screen doesn't overlap each other" (with a shop restyle and a present window redesign), on the Galaxy A06, iPhone 17 Pro and 1080p.
- **What happened:** The text probe found and I fixed five ScreenGui problems (a window title over the HUD's day lines on short screens, a grid's short last row off-centre, a ribbon clearance box that shrank a column to 10 px text, a 10 px bonus label, a tab marker the same yellow as the 3D sign behind it). The probe then passed, but from the spawn camera a present's name billboard sat behind the tutorial card and the guide arrow, cut to "...kle Present".
- **Root cause:** "Text on the screen" meant ScreenGui text to my probe, while the player reads world billboards too. Promoted rule 8's lesson (know what a probe measures) applied again.
- **Previous assumption / failed approach:** A text probe over PlayerGui covers all the text a player sees.
- **Correct understanding / correct approach:** Project every billboard the camera shows to a viewport box (its StudsOffset in camera axes, its scale size times pixels per stud at its depth) and check it with the ScreenGui text, from the spawn camera on each device. In the game, a sign hides itself while its box meets the HUD or the guide arrow's projected bounding box.
- **Solution:** The present-sign loop hides a sign under the currency bar, day lines, tutorial card or guide arrow; `tools/probe_text_signs.luau` counts signs as text.
- **Prevention rule:** An overlap check names what it measures (ScreenGui text, billboards, 3D guides) and covers all three from the spawn camera before it is quoted as "no overlap".
- **Reusable knowledge:**
  - `WorldToViewportPoint` is in viewport pixels; add the GUI inset to an AbsolutePosition to compare (or use `WorldToScreenPoint`).
  - UIGridLayout centres the block of cells, never a short last row: place such grids by hand with centre anchors.
  - A clearance box must use the element's own drawn size, not a neighbour's.
- **Related files:** Clean the Party! `src/client/UI.luau` (`dayLines`, the present-sign loop, `builders.Present`), `src/client/ShopShowroom.luau`, `tools/probe_text_signs.luau`, `CLEAN_THE_PARTY_MISTAKE_LOG.md` (CTP-129).
- **Status:** Resolved in the Device Simulator; a real phone pending

### M-045: Reviewed an anti-cheat against honest lag, and a cheat beat it three times
- **Date:** 2026-12-09
- **Project:** Clean the Party!
- **Category:** multiplayer, QA
- **Task:** "Make sure it's not able to be cheated", on the server, and stop teleports into rooms the player has not unlocked.
- **What happened:** A server movement guard passed my review three times and failed a play test each time. It looks at each player twice a second against a distance budget and sends them back to the last legal spot.
  - Round 1: the pull-back went through the server-move helper, which refilled the budget and granted its grace. A cheat teleporting every frame got through every other look.
  - Round 2: each catch forgave the debt, and the return spot followed the cheat, because the server sees the client about 0.1 s late. A 60 studs/s speed hack kept 48.6 studs/s.
  - Round 3: a 92-stud teleport passed in two looks, because the server sees a client's jump part-way. Cleaning also went through in the half-second before the first look.
- **Root cause:** I sized the check for a laggy honest player and reasoned about the cheat on paper. I never ran what a cheat does right after it is caught.
- **Previous assumption / failed approach:** A distance budget with a lag allowance, reviewed by reading the code, stops teleports and speed hacks.
- **Correct understanding / correct approach:**
  - A pull-back is not a server move. It refunds nothing, grants no grace and keeps the debt. The return spot stays put while the player keeps being caught.
  - Size the limit for two looks, since the server can see one jump split in two.
  - Deny the action that gains something (here, cleaning) whenever the check would fire now or fired in the last few seconds, because the check only samples.
  - After every change, run the cheats themselves, then walk honestly under the network simulator and look for false catches.
- **Solution:**
  - Settings: 1.4x walk speed, 1.5 s saved up, 8 studs lent. The debt is kept, the spot is frozen for 3 s after a catch, and the clean handler asks `Suspect` live.
  - Locked rooms: undone in 0.32 to 0.42 s.
  - Single jumps: 111, 92 and 60 studs undone; 40 studs kept.
  - Speed hack at 60 studs/s: pinned from 2.1 s.
  - Teleporting every frame: 0 cleans.
  - Honest walks: 509 studs under 3G and at the simulator's cap, with 0 pull-backs.
- **Prevention rule:** An anti-cheat change is done only when the cheats themselves were run against it in play, and an honest walk under a bad-network profile gets 0 pull-backs.
- **Reusable knowledge:**
  - The Roblox server smooths a client-owned character's jump over a frame or two. A sampled check can see a teleport part-way: one sample here saw 79 studs of a 115-stud teleport.
  - A sampled position check measures net distance between samples, so a zig-zag inside one interval is invisible. Cap what that can gain somewhere else (reach checks, rate limits).
  - The network simulator's `settings().Network` values persist across Studio restarts and places. Record them before a test and write them back after.
  - Roblox's Server Authority (`Workspace.AuthorityMode`) is the platform's stronger answer to movement cheats.
- **Related files:** Clean the Party! `src/server/Services/WorldBuilder.luau` (`GuardBounds`, `Teleport`, `Suspect`), `src/server/Services/EconomyService.luau` (the clean handler), `CLEAN_THE_PARTY_MISTAKE_LOG.md` (CTP-138).
- **Status:** Resolved for the cheats tested; a real phone on a real bad connection pending

### M-046: Nearly restored a save to an old backup that predated the user's own play
- **Date:** 2026-12-09
- **Project:** Clean the Party!
- **Category:** Studio, QA
- **Task:** Restore the user's real save after a Play test in Studio (Studio's DataStore is the real one, so every test changes it).
- **What happened:** The plan was to restore the backup taken at CTP-138. A dump before the test showed a rebirth, a wheel spin and 1 room where the backup had 0 rebirths and 5 rooms. I had sent no game input then: the user had played in the same Studio (and then asked for a better rebirth screen). Restoring the CTP-138 backup would have wiped their own rebirth.
- **Root cause:** I treated the newest backup as "the user's save". But the user plays between my tests, so a backup only stays true until they next play.
- **Previous assumption / failed approach:** One backup taken at the start of the session is the state to restore after every test.
- **Correct understanding / correct approach:** Take a fresh dump at the start of each test session, diff it against the last backup, and match every change to my own actions in the transcript. Keep what I did not do, and restore to the fresh dump.
- **Solution:** Dumped the save before the test, restored to that dump through the Studio-only debug hook, and verified in Edit with `GetAsync`. The only difference was 2 seconds of play time.
- **Prevention rule:** No restore without a dump taken at the start of that same test. Before restoring, report any change I can't account for.
- **Reusable knowledge:** In any project whose Studio tests use the real DataStore, the user's save is live data: back it up per test, not per session.
- **Related files:** Clean the Party! `mistakes_and_lessons.md`, `CLEAN_THE_PARTY_MISTAKE_LOG.md` (CTP-141).
- **Status:** Resolved

### M-047: A floor-following arm passed straight-line tests, then clipped stairs on turns and at 60 fps
- **Date:** 2026-12-10
- **Project:** Clean the Party!
- **Category:** animation, QA
- **Task:** Held brooms and mops ride the floor and stairs smoothly with no clipping, for every tool ("no mistakes").
- **What happened:** A per-frame solve lifted the arm so the tool's head cleared the floor under and ahead of it. It passed every straight approach at Studio's 160 to 240 fps. Then I tested at an emulated 60 fps, walking along a flight's foot and turning beside it, and the head went up to 2 studs into the steps:
  - The turn's look-ahead sampled only where the turn ends, not what the head swept through on the way.
  - Once the look-ahead saw the step, the arm lifted at 300 degrees a second and arrived 50 degrees late.
  - A fast lift applied to everything ahead threw the arm over the head, for steps 9 studs away.
- **Root cause:** I tested the cases I had designed for: straight walking, at the desktop's frame rate. Players also turn, come in from the side and play on phones at 60 fps. At 240 fps each frame shows only a quarter of a 60 fps frame's error.
- **Previous assumption / failed approach:** A look-ahead along the walking direction plus a capped turn rate is enough, and Studio's frame rate stands in for a player's.
- **Correct understanding / correct approach:**
  - Probes emulate 60 fps (each Heartbeat busy-waits to 1/60 s).
  - Test every state and approach: idle, walking, the action itself, jumps, landings, turns and reversals, and side approaches.
  - A look-ahead samples the path the moving part sweeps (a turn's arc). The movement it asks for must arrive before the part does. A fast catch-up covers only what is about to be hit.
  - A/B each heuristic in one session through a runtime tune hook, several runs per variant, with the frame cost (P-022).
- **Solution:** The head's lines are sampled at up to 3 headings round the turn, the short way. The humanoid turned the short way in 22 of 24 reversals. The arm lifts at 1200 degrees a second over that sweep only, and holds until the turn ends. Result at 60 fps:
  - Clipped runs: 0 of 12, against 6 of 8 before.
  - Frame cost: 1.7 ms at most.
- **Prevention rule:** A motion change is done only when 60 fps probes have covered every movement state and approach, and each variant was A/B'd in one session over several runs. Promoted in the project after its second time (Clean the Party! `mistakes_and_lessons.md` rule 26).
- **Reusable knowledge:**
  - A Roblox humanoid turns at up to about 22 radians a second: about 21 degrees a frame at 60 fps.
  - With Studio on screen, the default control script zeroes `Move` and resets `Jump` every render step. Drive `Move` from a render-step binding just after input, and jump with `ChangeState`. `MoveTo` still walks, but it leaves `MoveDirection` at zero.
  - A clearance check on a long part samples along its edges, not only its corners: a stick crossing a step's nose dips between its corners.
  - A ray that starts inside a part misses that part. Set `RespectCanCollide` when only solid floors count.
- **Related files:** Clean the Party! `CLEAN_THE_PARTY_MISTAKE_LOG.md` (CTP-146), `mistakes_and_lessons.md` (rule 26).
- **Status:** Resolved on desktop at 60 fps; phones and other players' view unconfirmed

### M-048: Fixed one clipping spot at a time, and each fix pushed the tool into the wall beside it
- **Date:** 2026-12-10
- **Project:** Clean the Party!
- **Category:** animation, QA
- **Task:** Walk every held tool into a real room's furniture, walls and deck stairs, and fix what clips.
- **What happened:** A swing of the tool arm out of the way cut clipping from 72 to 88% of pushing frames to 15 to 27%. Then I chased the spots left over with four targeted fixes, each A/B'd on its own spot. Three cleared that spot and made the next one worse:
  - A lower furniture threshold for vacuums removed a pop at a cooler, but with a wall on the other side no heading was left: 1% to 100% of frames in the cooler.
  - A cap on how far a vacuum swings out: walls went from 1 to 5% to 94 to 96%.
  - Keeping the working end in front of you moved the clipping from the way down a stair to the way back.
  - A waist twist cleared nothing (24% against 23%) and raised the worst jump.
- **Root cause:** I judged each fix by the spot it was written for. The swing picks from a fixed set of headings, so taking headings away for one obstacle leaves another with none.
- **Previous assumption / failed approach:** A fix that clears its target spot is a net gain.
- **Correct understanding / correct approach:** Run every obstacle kind in each A/B, in the same session, and compare the whole room's numbers and the worst jump. Where both sides are blocked (a bed with a nightstand beside it, a wall on the tool side), some clipping is the geometry's, and the arm itself hangs outside the collision box.
- **Solution:** Kept only the changes that won across the whole room: the swing, low furniture ridden over like a step, and rays that go on past low things. The cooler pop and the both-sides-blocked spots are reported as remaining.
- **Prevention rule:** A spot fix is A/B'd over the whole room before it stays.
- **Reusable knowledge:**
  - A probe that counts what you can see must use effective visibility (`Transparency` and `LocalTransparencyModifier`): a locally hidden stand was counted as 25 to 62% of one obstacle's clips.
  - A clearance ray that stops at the first low hit misses what stands behind it: a 1-stud base slab hid the present on it, and the tool went 1.4 to 2.2 studs into it.
  - Keep one long probe run per Studio call, and define its helpers in the same call: a call over about 3 minutes timed out, and `_G` helpers are gone after a Play restart.
  - The Bash hook blocked a Python heredoc with a backslash again (M-017): write such scripts with the Write tool, or edit with the Edit tool.
- **Related files:** Clean the Party! `CLEAN_THE_PARTY_MISTAKE_LOG.md` (CTP-147), `mistakes_and_lessons.md`.
- **Status:** Resolved on desktop at 60 fps for the kept changes; the listed spots remain

<!-- Template
### M-00X: short title
- **Date:**
- **Project:**
- **Category:** (Studio, Luau, gameplay, 3D, environment, UI, animation, sound, economy, monetization, retention, performance, multiplayer, QA, research)
- **Task:**
- **What happened:**
- **Root cause:** (the reasoning failure, not just the error text)
- **Previous assumption / failed approach:**
- **Correct understanding / correct approach:**
- **Solution:**
- **Prevention rule:** (seen twice: promote to CLAUDE.md and add a mechanical check)
- **Reusable knowledge:** (what any future project should take from this)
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
- **Limits:** On-screen prompt text is often unreadable in sampled frames; photo slideshows give audio and cover only (M-005). Results shown in videos are rarely enough to verify. **2026-12-06:** yt-dlp now gets "Your IP address is blocked" on public TikTok posts unless it impersonates a browser (curl_cffi). That is anti-bot bypass, so don't add it; use TikTok's Research API, the creator's own exports, or a manual log (VideoIntelligence VI-L002, `tools/tiktok_research.py`).
- **Project standard?** Yes, for creator research.

<!-- Template
### P-00X: short title
- **What worked:**
- **Why:**
- **When to reuse:**
- **Limits:**
- **Project standard?** yes / no
-->

### P-005: Studio-only debug bindable for reaching late-game states
- **What worked:** A `BindableFunction` in ServerStorage, created only when `RunService:IsStudio()`, that sets one profile field and re-applies the character. The command bar can't reach live module state (separate require copies), but it can invoke this.
- **When to reuse:** Testing any progression tier (tools, rebirths) in Studio without grinding.
- **Limits:** Must never exist in live servers (the IsStudio guard); use it only for test shortcuts and say so in the report.
- **Project standard?** Yes, for Clean the Party!

### P-004: Device check of the tutorial with the Device Simulator
- **What worked:** Set the device in Edit (`StudioDeviceSimulatorService:SetDeviceAsync`), then play and screenshot the first tutorial step on the shortest phone (Galaxy A06, 705x338 viewport) and a large tablet. `StopSimulationAsync()` afterwards.
- **Limits:** Setters fail on the Server datamodel; SetOrientationAsync errors unless a phone or tablet is active.

### P-006: Hash-verified source patching into Studio (no Rojo, no HTTP)
- **What worked:** Hash each local file (fnv of the file with CRLF→LF). In the Edit datamodel, replace snippets in `.Source` (sent as Luau long strings). Assert each old snippet matches exactly once, the result equals the local hash, and `loadstring` succeeds, then write. Finish with one call that compares every script's hash to local.
- **Why:** A bad patch is refused before it lands, and drift between disk and Studio is visible in one line ("ALL 25 MATCH").
- **When to reuse:** Any Studio MCP project where Rojo/HTTP sync is unavailable.
- **Limits:** Long patches must fit one execute_luau call. On a mismatch, diff per-line hashes to find the line. Re-hash Studio into the line-hash file right before every patch build: a stale base (seen 2026-12-04, Clean the Party CTP-050) produced 36 hunks for a 13-hunk change. Far more hunks than edits means stop.
- **Project standard?** Yes, for Clean the Party!

### P-007: Same look from the id on server and client
- **What worked:** `Random.new(id)` picks a piece's model variant, colours, yaw and scale. The server spaces pieces using the real footprint, and every client draws the same thing, with only the id and position sent.
- **When to reuse:** Any many-object spawner (trash, coins, pickups) with cosmetic variety.

### P-008: Measure drawn parts per room before trusting a cull distance
- **What worked:** Teleport into each room, count rendered parts, and set the cull distance from room geometry. 110 studs drew three rooms (5,100 parts); 35 drew one (760 to 1,860).
- **When to reuse:** Any client-side culling or streaming radius.

### P-009: Sample timed UI moments in-game instead of screenshotting later
- **What worked:** Start a client loop with `execute_luau` that writes each change (time and what is on screen) to a PlayerGui attribute, play the moment for real, then read the attribute. It showed a level-up banner at 5.4 s, after a pet reveal closed at 4.7 s.
- **Why:** MCP tool calls are seconds apart, so a 3 s banner is gone before the next capture. A late capture made a working banner look broken.
- **When to reuse:** Toasts, banners, tweens and anything else on screen for under about 10 s.
- **Limits:** A loop started inside execute_luau keeps running after the call returns; give it an end time.

### P-010: Play the new-player path with no passes and price every reward
- **What worked:** A full playthrough as a new player with every pass removed (Clean the Party! `CTPDebug NoPasses`). Every coin amount was written down next to what it buys. It found two high-severity bugs every audit had passed: one tap on "Next Party!" wiped 1.3M coins, and the first free spin paid 20-40 bags to a player who had earned 83 coins. Running it again with every pass owned found a tutorial an Infinite Storage owner could never finish.
- **Why:** Audits check layout and code paths. They don't ask "is this number sane at this moment" or "what does one careless tap cost".
- **When to reuse:** Before every launch, and after any economy or reward change. Check rewards at the start, middle and late game.
- **Limits:** It is still me playing, not real players: fun and retention stay capped at 6.

### P-011: Review an animation from a recording's frame sheet
- **What worked:** `video_capture` start, trigger the moment, stop, then lay out time-stamped frames from the mp4 with OpenCV (Clean the Party! `tools/video_sheet.py`, which finds the stretch where a backdrop darkens the screen). Three recordings checked a 2-second hatch animation beat by beat (drop, shakes, lid, pet, cards) on desktop and on a phone simulator, and caught a title overlapping the HUD.
- **Why:** Tool calls are seconds apart, so single captures miss a 2 s animation. The frame sheet shows every beat in one image.
- **When to reuse:** Any tween or 3D animation under about 10 s: hatches, level-ups, purchases, transitions.
- **Limits:** The recording includes the latency of the calls around it; anchor times to a visible event (here the backdrop), not to the call.

### P-012: Test client visuals with a crafted remote payload
- **What worked:** From the Server datamodel, fire the real client remote with a hand-picked payload (Clean the Party!: `HatchResult:FireClient(plr, { present = "gem", pets = {...} })`). It showed a triple hatch, a ball pet with a face overlay, a Secret and the gem box in a few minutes, with no purchase and no save change.
- **Why:** Real rolls rarely give the edge cases, and buying costs saved currency.
- **When to reuse:** Any client-only presentation driven by one server event (rewards, hatches, unlock reveals).
- **Limits:** It skips the server path (cost, odds, saving); test that separately with a real purchase.

### P-013: Long-form video research by rubric, not views
- **What worked:** A pipeline in `C:\Users\Hayde\Roblox-Dev-Research\tools`:
  1. `yt_search.py` and `yt_channel.py` find candidates.
  2. `yt_meta.py` fetches metadata only (no video downloads).
  3. An 8-criterion rubric (/40) ranks them, with ties broken by applicability, then credibility, then modernity.
  4. `tx_fetch.py` gets caption transcripts.
  5. One hand-written note per video gives timestamps, takeaways, weaknesses and a confidence label ([[Top 20 Roblox Development Videos]]).
- **Why:** Views mislead. The top 5 by rubric averaged about 37K views and the bottom 5 about 147K. Timestamps make every claim checkable.
- **When to reuse:** Any topic research from talks and tutorials.
- **Limits:**
  - **Rate limits.** Caption downloads hit HTTP 429. Stop, retry once later with the same plain client, then record the video as blocked. Never switch clients or impersonate a browser to get around it (see P-003).
  - **Encoding.** `python -I` ignores `PYTHONIOENCODING`, so use `-X utf8` on Windows.
  - **Copyright.** Keep transcripts outside the vault, and paraphrase.
- **Project standard?** Yes, for research.

### P-014: Vet a GitHub library without running it
- **What worked:**
  1. Fetch unauthenticated REST metadata (`gh_meta.py`; 60 requests an hour, so stop early).
  2. Score each repo /100 against a written rubric.
  3. Shallow-clone only the top picks.
  4. Read the LICENSE file (M-025).
  5. Grep for red flags: install scripts, `curl | sh`, network calls.
  6. Read the key sources.
  7. Build the library modules into a test place with Rojo (31 modules built).
- **Why:** It finds licence traps and broken layouts with no untrusted code executed.
- **When to reuse:** Before adding any dependency.
- **Limits:** A build proves layout, not behaviour; runtime tests in Studio still need the user's go-ahead.
- **Project standard?** Yes.

### P-015: Master guides that link instead of copying
- **What worked:** Each guide is short and has the same parts:
  1. An order of work.
  2. Rules with an evidence label on each.
  3. A small budget or checklist.
  4. An "Apply to <project>" table with file and line references.

  Depth stays in the existing notes, which the guide links ([[Roblox Development Intelligence - Master Index]]).
- **Why:** No duplicate knowledge to drift. The evidence labels show what is official, sourced, observed or a guess. The apply table turns research into a work list.
- **When to reuse:** Any new research area or project audit.
- **Limits:** A guide goes stale when its linked notes change. Re-check its numbers against them when you update it.

### P-016: Fault hooks for purchase-safety tests in Studio
- **What worked:** Two Studio-only switches in the save layer: fail the next N save attempts, and wait S seconds before each attempt. A Studio-only bindable exposes them (Clean the Party!: `ShopDebug` `FailSaves`, `SaveDelay`, `RawReceipt`, `ReceiptState`), next to a real leave-and-rejoin hook (`CTPDebug Rejoin`), as in P-005. Together they ran every `ProcessReceipt` edge case through the real handler without real money:
  - an overlapping duplicate (two `task.spawn` calls under a slow save);
  - a failed save while the player kept earning;
  - after-purchase effects running once;
  - a grant surviving a rejoin;
  - a purchase arriving during the leave save;
  - an unknown product and an absent player.

  To prove an effect ran exactly once, count the analytics console lines and read the effect's attribute.
- **Why:** Studio's in-memory store never yields, so races and DataStore outages can't happen there on their own. The hooks make them happen on demand.
- **When to reuse:** Any game with developer products or saves (Roll & Reload, future projects).
- **Limits:**
  - Guard the hooks with `RunService:IsStudio()`, and reset them in a `pcall`-wrapped test.
  - The autosave uses up failure counts too, so keep tests short.
  - It does not replace a real-DataStore test with Studio API access on, or a 2-server test.
- **Project standard?** Yes, for Clean the Party! (project log CTP-091)

### P-017: Measure a sound's envelope to choose it without hearing it
- **What worked:** Run a play session and work in the Client datamodel. Play each candidate through an `AudioPlayer` wired to an `AudioAnalyzer` that has no output, so nothing is heard. Sample `PeakLevel` and `RmsLevel` every RenderStepped. Report these measures:
  - attack: the time to half the peak;
  - loud: how long the RMS stays within 20 dB of its maximum;
  - gone: the point where it is 40 dB down;
  - peak and RMS.

  `GetSpectrum` (512 bins) gives a spectral centroid as a brightness measure.
- **Why:** An agent can't listen, but the envelope shows the faults that annoy players: late starts, long swells, and clips much louder than the rest. It explained why the Clean the Party purchase applause grated (M-030), and it screened out a cash register that starts 0.53 s late.
- **When to reuse:** Choosing or auditing any sound, such as UI cues, rewards or stingers, in any Roblox project.
- **Limits:**
  - It measures timing and level, not taste: the user judges the final pick in play.
  - Spot-check that `TimeLength` matches the length the library states.
  - The sampling window was capped at 5 s.
- **Project standard?** Yes, for Clean the Party! (SOUNDS.md "Purchase sound", CTP-092)

### P-018: A whole-game polish pass driven by audits, debug hooks and crafted remotes
- **What worked:** The order was audit, then capture, then fix, then audit again:
  - **World:** `tools/audit_props.luau` (FLOAT, WALL, CLASH, SUNK, BLEND, PATH) runs in the Server datamodel during Play, in all 10 rooms.
  - **UI layering:** `tools/audit_ui_overlap.luau` runs in the Client datamodel with the new card or toast on screen.
  - **Timed offers:** a Studio-only `CTPDebug:Invoke("Session", plr, key, value)` ages the session or sets session counters. `Remotes.Notify:FireClient` from the Server datamodel shows offers, toasts and round results on demand.
  - **Sync:** exact old-to-new text pairs on `m.Source` in Edit, with the result's FNV compared with the local file's hash and `loadstring` checked before writing. A 36-script hash compare closes the pass.
  - **Players:** walkthroughs as a 5-, 10- and 16-year-old. Each answer to "buy, hooked, play again" names the feature that makes it a yes, or is logged as a gap.
- **Why:** The audits found 7 floaters and 2 white-on-white spots that the captures had missed. The hooks showed 3- and 5-minute offer gates in seconds. Each detector was first checked on a known bad case (M-028).
- **When to reuse:** Any "playtest the whole game and polish it" request on a Roblox build with many rooms or areas.
- **Limits:**
  - The audits measure boxes and colours, not taste: look at a capture of each hit.
  - Persona answers are simulated. They cap fun and retention scores at 6 and don't replace real players.
  - A debug hook's write must reach the client the way gameplay writes do (M-024).
- **Project standard?** Yes, for Clean the Party! (`PLAYTEST_2026-12-07.md`, `mistakes_and_lessons.md` rules 16 and 20-21)

### P-019: A phone pass over every screen, with a scroll scan and per-device click calibration
- **What worked:**
  - Install the touch audit and a scroll scan in the Client datamodel during Play only (Clean the Party!: `tools/make_audit_installer.py`), so nothing is saved into the place.
  - The scan audits each screen as it stands, then at each scroll step of every shown list, so rows below the fold are measured too.
  - Before any "dead button" verdict, calibrate clicks for each simulated device with a `UserInputService.InputBegan` probe.
  - A full-screen phone window hides what it would sit on and restores it on close. `GuiService.TouchControlsEnabled = false` removes the jump button and stick. HUD widgets sit in full-screen holder frames, so their own Visible logic stays untouched.
  - Before closing a pass, run the overlap probe with each window open, on each phone and at 16:9, and measure each window's empty state (a new player's first view).
- **Why:** It found what the HUD-only audit had missed: a window shrunk to 0.36 scale, 8 to 9 px rows in scrolled lists, and a desktop window over two HUD widgets. It also turned a "dead" button into a measured click offset instead of a false bug.
- **When to reuse:** Any Roblox UI pass that must hold on phones.
- **Limits:**
  - The Device Simulator checks layout, not real thumbs or real phone speed.
  - MCP captures never draw prompts (rule 5).
  - The scan reads boxes and text sizes, not taste: look at a capture of each screen.
- **Project standard?** Yes, for Clean the Party! (CTP-113, `mistakes_and_lessons.md` rule 13)

### P-020: Store-page art from real gameplay renders, frozen at the right moment
- **What worked:**
  - Render at 4K: a 3840x2160 Device Simulator device at ActualResolution. `screen_capture` scales it down to 1920x1080, supersampled.
  - Use real moments, frozen: play the moment for real (a sale through the real remote), then clone its effects mid-flight (thrown bags, cleaned pieces) and set emitter TimeScale to 0. The number on screen comes from the real payload.
  - To choose the frame instead of catching it, rebuild the effect from its own code at a chosen time, with the same sizes, colours and spin (the truck throw at 0.6 s, CTP-119). Shoot it from well off its path's line (M-038).
  - Redo the art when any model it shows changes, not only the style: the first set went stale within hours of a models pass (CTP-119).
  - For big UI text at 4K, put the game's own label on a camera-facing SurfaceGui card, because TextScaled stops at 100 px.
  - Keep a generic avatar with no name on screen, and stage it in Play only, so nothing is saved.
  - Judge the result side by side with hit icons at the size the home page shows (150 px, rounded tiles).
- **Why:** It fixed a "style" gate failure honestly: every pixel is the real game, and the side-by-side showed exactly where it still trails the hits (smaller subjects, busier scenes than custom renders).
- **When to reuse:** Any Roblox store-page icon or thumbnail, and any trailer still.
- **Limits:** Hits use custom renders with one huge subject. Real renders win on honesty, not boldness. Click-through needs the live page (Roblox's thumbnail test).
- **Project standard?** Yes, for Clean the Party! (CTP-114, `mistakes_and_lessons.md` patterns)

### P-021: No climbing and no way out of the map, in three invisible layers
- **What worked:**
  - Every prop standing on a floor gets an invisible column over its footprint, from the floor up to a lid; the prop's own parts stop colliding. Footprints are merged into a few dozen rectangles per room (compress the edges into a grid, merge cells greedily). Parts no higher than a step stay as they are; parts above every head stop colliding.
  - The walls run on, invisible, to a lid over every room and corridor, set high enough that a jump from the highest floor never bumps it.
  - A server sweep, twice a second, sends anyone outside every room and corridor back to the last spot the server saw them standing inside. Spots are server-sampled, so a client cannot choose where it lands.
  - All of it invisible, with no shadow and CanTouch off. Prompts have RequiresLineOfSight off and the camera sees through fully transparent parts, so the blocks never stop a click, a prompt or the view.
- **Checked two ways:** static (no collidable part outside the blockers stands over a step: 0 of 5,639 in 10 rooms) and live (walk into the tallest props with real jumps and read where the character comes to rest; put it 70 studs outside and time the return: 0.36 s).
- **Why:** One rule covers every prop, today's and future ones, and mess placement is unchanged because the columns are built after the floor boxes.
- **When to reuse:** Any Roblox map with props players should not stand on, or walls they should not leave by.
- **Limits:** A turned part's column covers the axis-aligned box around it, so the floor around a rotated prop shrinks a little. Not checked against exploit clients flying inside the lid.
- **Project standard?** Yes, for Clean the Party! (CTP-116)

### P-022: A/B a motion heuristic in one play session through a tune hook
- **What worked:**
  - A Studio-only hook on the animator takes new values for the heuristic's constants: the turn look-ahead's step and number of headings, and the lift and drop rates. Another action starts a per-frame cost log and returns it.
  - One probe call per variant runs the same scripted walk several times at an emulated 60 fps. For each variant it reports:
    - the runs that clipped and the deepest frame;
    - the biggest single-frame steps;
    - the frame cost at p50, p99 and max.
  - The old behaviour stays one set of values away, so "before" is measured in the same session as "after".
- **Why:** There is no re-sync between variants, so the comparison uses the same build, place and session. Several runs per variant beat the spread between runs, which flipped single-run answers.
- **When to reuse:** Tuning any motion, camera or physics heuristic in Roblox Studio, and any change claimed to fix something that needs a before and after.
- **Limits:**
  - Keep the hook Studio-only, and set the shipped values back after the test.
  - An emulated 60 fps on a desktop stands in for a phone, but does not replace one.
- **Project standard?** Yes, for Clean the Party! (CTP-146)

### P-023: Measure held-item clipping in the real rooms, not only on a test flight
- **What worked:** A play-mode probe finds the room's furniture columns, wall faces and deck. For each tool it walks the character into each obstacle, slides along it and walks out, and runs the deck up and down, at an emulated 60 fps. Per stretch it reports the share of frames with a tool part inside a visible part, the depth, the hand and arms apart, and the biggest one-frame jump.
- **Why:** The test flight passed with 0 clipping frames, while the real rooms showed 72 to 88% against furniture and walls. Real furniture combinations (a bed beside a nightstand, a wall beside a cooler) made the cases worth fixing.
- **When to reuse:** Any held item, pet or follower that moves near level geometry.
- **Limits:**
  - A full room takes about 45 s per tool. Run one variant per call.
  - The R15 arms hang outside the collision box, so some arm clipping against walls on that side is the rig's, not the animation's.
- **Project standard?** Yes, for Clean the Party! (CTP-147)

## References

- `AGENTS.md` (vault rules) and the game-knowledge skill: folder rules and the note-creation workflow.

Links: [[Reference Workflows MOC]] · [[00 Home]]
