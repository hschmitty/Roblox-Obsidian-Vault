---
title: Roblox Quality Standard
date: 2026-12-05
tags: [reference-workflows, quality, qa, adapt-or-die]
status: untested
---

The quality bar for every feature and every project: a 7-category rubric with fixed score anchors, an evidence rule, score caps, the 8-question no-slop gate and a project scoreboard. It extends [[Evidence and Quality Review]] (evidence labels) and the launch gate in [[What Every Roblox Game Needs]]. Animation keeps its own detailed standard: `11 LihFolk V2/08 Animation/03 Authoring/Animation Quality Standard.md`. Status is `untested` until it has been used on a real feature and the scores checked against a playtest. Hub: [[Development Intelligence System]].

## Score anchors (all categories)

| Score | Meaning |
|---|---|
| 1–3 | Broken, placeholder or missing |
| 4–5 | Works, but generic: nothing a player would remember or mention |
| 6–7 | Solid and consistent with the rest of the game; no visible defects |
| 8 | Matches a named benchmark game side by side, at the same framing or action |
| 9–10 | Beats the benchmark, and real-player data backs it up |

## Evidence rule

- Every score carries a label from [[Evidence and Quality Review]]: **Tested** (playtest with a screenshot, video or probe), **Observed**, **Source-backed**, **Hypothesis** or **Pending**.
- A score with no evidence is written as **pending**, not as a number.
- **Caps:** no score above 7 without a side-by-side benchmark comparison. Fun, retention and monetization stay at 6 or below until real players have played.
- Never round up. If two categories disagree, report both; do not average away a weak one.

## Feature rubric (score every feature before calling it done)

| Category | Question | Typical evidence |
|---|---|---|
| Functionality | Does it do what it should, every time, including edge cases? | Playtest steps, server probe, audit script |
| Visual quality | Does it look intentional and match the style sheet? | Screenshot next to a benchmark screenshot |
| User experience | Does a new player understand it in 10 s with no text wall? | First-time walkthrough, Device Simulator |
| Performance | Is it within the triangle, part and script budgets on a low-end phone? | `[budget]` line, MicroProfiler, scene analysis |
| Reliability | Does it survive rejoin, lag, two players, bad input? | Multi-client test, network simulator |
| Consistency | Same palette, fonts, sounds and wording as the rest of the game? | Screenshot montage, lint |
| Professional presentation | Feedback on every action, no debug text, no placeholder art? | Feedback checklist, mute test |

A feature is **done** when every category has evidence, none is below 6, and the no-slop gate passes. Record it in a [[Playtest Record]].

## No-slop gate (8 questions, all must be "yes")

1. Does the feature have a clear purpose in the core loop, not just exist?
2. Does every player action get feedback: a sound, a visual and a number or motion?
3. Does it look like it belongs to this game (style sheet, palette, scale to the avatar)?
4. Would a new player understand it within 10 seconds?
5. Does it run on a low-end phone within budget?
6. Is it fair: no fake urgency, no pay wall in the way of fun, odds shown on paid random items?
7. Was it checked in a playtest, with evidence saved?
8. Would a player who loves the benchmark game call it well made, not a cheap copy?

## Project scoreboard

Copy [[Project Scoreboard]] into each project and update it at each milestone. Categories: Gameplay, Visuals, UI/UX, Audio, Progression, Performance, Technical quality, Originality, Overall polish. Each row has the score, the evidence label and the benchmark used.

## Use log

- 2026-12-05, first use: [[Clean the Party - Scoreboard]] (overall 5, gate failed). It surfaced two problems that earlier checks had missed: Store cards cut off at the panel edge, and store-page art far below the benchmarks.
- Gap found: the benchmark screenshots in `13 Market Research/Screenshots/` are marketing art. They support marketing-art comparisons only. An in-game score of 8 needs gameplay captures at the same framing, and the vault has none yet.

## References

- [[Evidence and Quality Review]] — evidence labels · base of the evidence rule
- [[What Every Roblox Game Needs]] — launch gate · release checklist
- [[Hit vs Average Roblox Games]] — what the benchmarks do · where the bar sits
- [[Roblox Game Quality Scorecard]] — a weighted 100-point total built on these anchors, labels and caps · first used on Clean the Party 2026-12-07

Links: [[Reference Workflows MOC]] · [[Development Intelligence System]] · [[00 Home]]
