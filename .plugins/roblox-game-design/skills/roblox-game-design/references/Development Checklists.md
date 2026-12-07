---
title: Development Checklists
date: 2026-12-07
tags: [checklists, quality, launch, qa, roblox-dev-intel]
status: researched
---

# Development Checklists

Short checklists for each phase of a Roblox project, from concept to every update after launch. Each line points to the guide that explains it. The phases follow [[Game Development Workflow Master Guide]], and the scoring is in [[Roblox Game Quality Scorecard]].

Copy the phase you are in into the project's notes, tick items only with evidence, and list unticked items as untested.

## Concept

- [ ] Genre researched: 3 competitors named with observed stats (`rmi.py compare`, [[Roblox - Market Intelligence Hub]]).
- [ ] One-line premise and a 30-second core loop written ([[Original Gameplay Loop Concepts]]).
- [ ] A familiar core plus 1–2 new mechanics; nothing copied from a specific game.
- [ ] The 10-second hook and the first reward within a minute are planned ([[Hooks Retention and Replayability Master Guide]]).
- [ ] Repeatable developer products fit the loop (planned, not built) ([[Monetization Master Guide]] §4).
- [ ] The audience and the age-rating questionnaire answers are known (paid random items, trading).

## Graybox prototype

- [ ] Project in git, Rojo, Selene and StyLua from day one ([[Roblox Engineering Guide]] §1).
- [ ] Loop playable with graybox parts and placeholder UI.
- [ ] Silent playtest: players repeat the loop unprompted (recording saved).
- [ ] Layout graybox and an overhead map before any art ([[Modeling and Asset Pipeline Master Guide]] §1).

## Vertical slice

- [ ] A component kit and a theme table; every screen built from the kit ([[UI UX and UFX Master Guide]] §1).
- [ ] UFX on every interaction, and the mute test passes.
- [ ] One area at final quality, side by side with its reference.
- [ ] Onboarding funnel and shop funnel events logged on the server.
- [ ] Scorecard filled in, with evidence labels.

## Before launch

**Gameplay and retention**
- [ ] Priced playthrough with every pass off, then on; each reward checked against the next upgrade's price.
- [ ] Walkthroughs as a new player, a 10-year-old and a skeptical teen.

**UI**
- [ ] Device Simulator touch audit at the top three aspect ratios plus a small phone.
- [ ] Spam-click test on every panel; no element under Roblox's buttons.
- [ ] Emoji lint passes (Unicode 12 or older).

**Monetization**
- [ ] All receipt tests pass ([[Monetization Master Guide]] §6.4).
- [ ] Prices read at runtime with `GetProductInfoAsync`; off-sale items hidden.
- [ ] Odds shown on every paid random item; the `PolicyService` path tested with the policy failing.
- [ ] No shop pop-up on join; offers come at relevant moments, with a cooldown.

**Assets and audio**
- [ ] Every asset passes the asset-quality checklist ([[Modeling and Asset Pipeline Master Guide]] §3).
- [ ] Every sound heard in context; a source and license recorded for every asset and sound.

**Engineering and performance**
- [ ] Every remote validated: types, rate, range, ownership ([[Roblox Engineering Guide]] §3).
- [ ] Data survives a rejoin, a server shutdown and two servers (session lock).
- [ ] Worst-case spawn test plus a memory and render check on a real low-end phone.
- [ ] Incoming network under about 50 KB/s in the busiest scene.
- [ ] Studio API access and the DataStore turned on for the place; data saving verified in a live test.

**Store page**
- [ ] Icon, thumbnail and title side by side with the genre leaders ([[Thumbnails Icons and Titles]]).
- [ ] The description is honest, with no money-giveaway claims.

## Launch day and soft launch

- [ ] Risky features behind flags, rolled out at 10% → 50% → 100%.
- [ ] The first 48 hours staffed: console errors, the receipt log, the funnels.
- [ ] A rollback plan ready ([[Release and Rollback Runbook]]).

## Every update

- [ ] One main change, with a goal metric and guardrails named before release.
- [ ] Remodels add beside what exists and never replace it; every old entry point still works.
- [ ] Focused tests, then a playtest with evidence; untested items listed.
- [ ] Lessons recorded in the project's `mistakes_and_lessons.md` and in [[Agent Mistakes and Lessons]].

Links: [[Roblox Development Intelligence - Master Index]] · [[Roblox Game Quality Scorecard]] · [[Game Development Workflow Master Guide]] · [[00 Home]]
