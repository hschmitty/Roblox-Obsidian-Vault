---
title: Game Development Workflow Master Guide
date: 2026-12-06
tags: [workflow, process, playtesting, live-ops, master-guide, roblox-dev-intel]
status: researched
---

# Game Development Workflow Master Guide

The end-to-end process for building a Roblox game with Claude and this vault. The phases are research → concept → graybox prototype → vertical slice → content → soft launch → live ops. Each phase has a gate that needs evidence, and the other master guides plug in at each step.

It ties together:

- [[Development Intelligence System]]
- [[Reference Driven Roblox Workflow]]
- [[Feature Triage and Build Contract]]
- [[Roblox Quality Standard]]
- [[Evidence and Quality Review]]
- [[Device and Multiplayer Test Plan]]
- [[Release and Rollback Runbook]]
- [[Capability Self-Assessment]]
- [[Agent Mistakes and Lessons]]

## 1. Phases and gates

| Phase | Goal | Do | Gate (evidence needed) |
|---|---|---|---|
| 0. Research | Know the genre and the competition | Run `kb.py brief`, `rmi.py niches` and `rmi.py compare`, and read the relevant video notes ([[Top 20 Roblox Development Videos]]) | A brief that names 3 competitors with observed stats ([[Roblox - Market Intelligence Hub]]) |
| 1. Concept | One-line premise and core loop | Pick from [[Original Gameplay Loop Concepts]]: a familiar core plus 1–2 new mechanics (Source: 99 Nights) | The loop fits one sentence, and the 10-second test is planned |
| 2. Graybox prototype | Prove the loop is fun | Graybox, placeholder UI, no art ([[Modeling and Asset Pipeline Master Guide]] §1) | In a silent playtest, players repeat the loop unprompted |
| 3. Vertical slice | One complete, polished slice | Component kit and UFX ([[UI UX and UFX Master Guide]]), one area at final quality, onboarding funnel and analytics | [[Roblox Game Quality Scorecard]] scored, with screenshots |
| 4. Content | Fill to launch scope | Assets through the pipeline, budgets kept, products built into the loop ([[Monetization Master Guide]]) | Worst-case performance test on a phone; the receipt tests pass ([[Roblox Engineering Guide]]) |
| 5. Soft launch | Real data | Small ad spend; flags at 10% → 50% → 100% | D1 and D7 retention, the onboarding funnel and the shop funnel measured ([[Hooks Retention and Replayability Master Guide]] §5) |
| 6. Live ops | Grow | Small scheduled drops, experiments, the 48 hours after each update staffed | One change at a time, with a goal metric and guardrails |

Every gate uses the evidence labels of [[Roblox Quality Standard]]. Fun and retention scores stay at 6 or below until real players have played.

## 2. Daily loop with Claude

1. **Before work:** read the project's `mistakes_and_lessons.md` and [[Agent Mistakes and Lessons]], then run `kb.py brief` for the task.
2. **Plan:** write a build contract for anything non-trivial ([[Feature Triage and Build Contract]]).
3. **Build:** small, targeted changes; focused tests first, broader ones after.
4. **Done means seen:** a screenshot, video or remote probe for every ticked item, with untested items listed as untested.
5. **Record:** every meaningful failure or success becomes a lesson, and a mistake that repeats becomes a mechanical check.
6. **Milestones:** re-score the [[Roblox Game Quality Scorecard]], [[Capability Self-Assessment]] and the project scoreboard.

## 3. Tools

| Need | Tool | Guide |
|---|---|---|
| Code sync, packages, lint, format | Rojo, Wally, Selene, StyLua, git | [[Roblox Engineering Guide]] |
| Knowledge lookup | `_tools/kb.py` (search, brief, note) | [[Vault Tools and Evidence]] |
| Market data | `Roblox-Market-Intel/rmi.py` | [[Market Intel Infrastructure]] |
| Video research | The yt-dlp pipeline in `C:\Users\Hayde\Roblox-Dev-Research\tools` | [[Roblox Development Intelligence - README and Methodology]] |
| Repo research | `gh_meta.py`, shallow clone, red-flag grep, Rojo build test | [[Roblox GitHub Repository Evaluations]] |
| Studio control | Roblox Studio MCP (skills: unit tests, debugging, profiling, configs) | [[Roblox Engineering Guide]] §5 |

## 4. Rules that hold in every phase

- **Retention before monetization; the loop before systems** ([[Hooks Retention and Replayability Master Guide]]).
- **Server validates everything** ([[Roblox Engineering Guide]]).
- **One change at a time, then measure again.**
- **Never fabricate data.** Revenue and retention of other games are not public; label every estimate.
- **Original work only.** Study competitors for patterns; never copy their names, characters, art, music, levels or look.

## 5. Apply to Clean the Party

Observed on 2026-12-06:

- Clean the Party is past the vertical slice for most systems.
- The current work order is UI and look first, then core gameplay (user decision, 2026-12-05).
- Its quality is tracked in [[Clean the Party - Scoreboard]], and the launch checklist is the project's `LAUNCH_CHECKLIST.md`.

From this research, the next process steps are:

1. Put the project under git before the next big change (see [[Roblox Engineering Guide]] §6).
2. Score it against the [[Roblox Game Quality Scorecard]] at the next milestone.
3. Before the soft launch:
   - run the receipt tests ([[Monetization Master Guide]] §6.4);
   - run the worst-case phone test;
   - log the onboarding and shop funnels.
4. Work through the list in [[Clean the Party - Research-Backed Improvements]] in the order the work order allows.

## References

- [They Built 99 Nights in 3 Months (Made on Roblox)](https://www.youtube.com/watch?v=hohwBQGQO7c): familiar core plus new mechanics, soft launch.
- [How Top Studios Use Analytics and Experimentation (RDC 2025)](https://www.youtube.com/watch?v=j6OPA95-1O0): flags, staged rollout, guardrails.
- [The Retention Playbook (RDC 2025)](https://www.youtube.com/watch?v=YgyfcMfxQcI): pacing, the 48-hour update window.

Links: [[Roblox Development Intelligence - Master Index]] · [[Reference Workflows MOC]] · [[00 Home]]
