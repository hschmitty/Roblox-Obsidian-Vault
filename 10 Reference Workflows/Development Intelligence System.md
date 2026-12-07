---
title: Development Intelligence System
date: 2026-12-05
tags: [reference-workflows, adapt-or-die, self-improvement]
status: untested
---

How Claude learns between Roblox projects. Claude's weights do not change, so "training" here means persistent files that are read before work and updated after it: a self-assessment, research on hit games, a quality standard, a mistake log with promoted rules, and mechanical checks. Status is `untested` until one full project milestone has been run through this loop and re-scored. Related earlier methods: [[OddBlock Studios - Agent Memory and Self-Improvement]].

## The parts

| Layer | Where | When it is read |
|---|---|---|
| 1. Always-on rules | Global `CLAUDE.md` (promoted rules) and Claude's memory index | Every session, automatically |
| 2. Before work | The project's mistake log, [[Agent Mistakes and Lessons]], `kb.py brief "<task>"` | Before any substantial task |
| 3. Research | `01 Games/` profiles, [[Hit vs Average Roblox Games]], `13 Market Research/`, design notes in `02`–`09` | When designing a feature |
| 4. Standards | [[Roblox Quality Standard]], [[Roblox Development Principles]], [[Capability Self-Assessment]] | When building and before calling anything done |
| 5. Mechanical checks | In each project: emoji lint, `audit_upright`, `audit_mess`, the `[budget]` line | Before syncing and after every import |
| 6. Master guides and scorecard | [[Roblox Development Intelligence - Master Index]]: six master guides, [[Roblox Game Quality Scorecard]] (100 points), [[Development Checklists]] | When planning a game, at each milestone and before launch |

## Workflow for every feature

1. **Understand:** the goal, the player and the core loop it serves.
2. **Research:** pick a benchmark game for gameplay, one for visuals and one for retention. Label each fact (Observed, Source-backed, Hypothesis).
3. **Plan:** a [[Feature Build Contract]], with the time and economy numbers simulated first.
4. **Prototype:** the smallest playable version; the server owns the logic.
5. **Verify:** playtest with evidence: screenshots, probes, audits.
6. **Review:** score it against [[Roblox Quality Standard]] and run the no-slop gate.
7. **Improve:** fix whatever is below 6, one change at a time.
8. **Retest:** the same evidence again.
9. **Document:** project docs, the [[Playtest Record]] and the scoreboard.
10. **Lessons:** add mistakes and patterns to the logs; promote repeats.

## Learning loop (Adapt or Die)

1. A mistake goes in the **project log**, with Project, Category, What happened, Root cause, Failed approach, Correct approach, Prevention rule, Reusable knowledge and Status.
2. If it applies beyond the project, it also goes in [[Agent Mistakes and Lessons]] as an M- entry.
3. **Seen twice:** the prevention rule moves into `CLAUDE.md` and gets a mechanical check where possible.
4. A working approach goes in as a P- entry ("Patterns that work").
5. A general lesson becomes a numbered rule in [[Roblox Development Principles]], with its evidence.
6. **At each milestone:** re-score [[Capability Self-Assessment]] and the project scoreboard ([[Project Scoreboard]] template). Add a dated row so the trend is visible.
7. Retry labels: a new approach, a change on new evidence, or a repeat (to avoid). The same error twice means stop and investigate.

## Research database

- One profile per game from the Game Profile template, with an evidence level (played, observed, assumed), weaknesses and player complaints, what not to copy, and opportunities.
- A deeper teardown when a game is a project benchmark; LihFolk's format is a good model (`11 LihFolk V2/59 Viral and Trend Game Teardowns/Teardown - Plants vs Brainrots.md`). Played teardowns need clips the user records, because Claude cannot join live games.

## Not done yet

- Clean the Party! was scored first on 2026-12-05 ([[Clean the Party - Scoreboard]]: overall 5, gate failed). No other project has been scored yet.
- The benchmark library holds marketing art only. Gameplay captures are needed before any in-game score can reach 8.
- No benchmark game has been played. All gameplay research is Observed at best.
- Multi-client tests, real-device tests and real retention data are still missing ([[Capability Self-Assessment]]).

## References

- [[Agent Mistakes and Lessons]] — learning log
- [[Evidence and Quality Review]] — evidence labels
- [[OddBlock Studios - Agent Memory and Self-Improvement]] — earlier research on agent memory

Links: [[Reference Workflows MOC]] · [[00 Home]]
