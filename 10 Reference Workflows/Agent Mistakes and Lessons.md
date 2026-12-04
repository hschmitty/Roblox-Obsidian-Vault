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

<!-- Template
### P-00X: short title
- **What worked:**
- **Why:**
- **When to reuse:**
- **Limits:**
- **Project standard?** yes / no
-->

## References

- `AGENTS.md` (vault rules) and the game-knowledge skill: folder rules and the note-creation workflow.

Links: [[Reference Workflows MOC]] · [[00 Home]]
