---
title: AI Roblox Dev Playbook - MomentumCash and OddBlock
date: 2026-12-04
tags: [creator-research, playbook, ai-agents, claude-code, roblox, checklist]
status: researched
---

# AI Roblox Dev Playbook - MomentumCash and OddBlock

A working checklist merged from 120 videos by two creators: [[MomentumCash - Creator Knowledge Hub]] and [[OddBlock Studios - Creator Knowledge Hub]]. Use it when building a Roblox game with Claude. Each prompt below is written in our own words, in the shape both creators use: one goal, a few narrow roles, something to report, and a fix rule. Claims behind them are checked in [[MomentumCash - Claims and Verification]] and [[OddBlock Studios - Claims and Verification]].

## Ideas both creators share

1. **Specialist subagents beat one generalist.** Give each a narrow role and only the tools it needs.
2. **The agent keeps a lessons file and reads it first.** Mistakes become one-line rules.
3. **References before building.** Images plus numeric specs for models; top competitor games for design.
4. **Test as a real player,** including with the sound off.
5. **Never accept "done" without evidence.**

## Prompt library, by build phase

### 1. Before coding
- **Genre research:** "Use subagents to study the top five games in this genre: one on thumbnails, one on passes and prices, one on update logs, one on descriptions. Report three things they do that we do not." ([[OB 2026-11-20 Tear Apart the Top 5]], [[MomentumCash - Research and Game Ideation]])
- **One-sentence loop:** "Write the core loop as one sentence a trailer could say in one breath." ([[OB 2026-11-30 Rob a Ragdoll Boss Trailer]])

### 2. Building assets
- **Spec before build:** "From this hero image, turnaround and exploded diagram, write a spec in studs with part counts, hex colors, what glows and what moves. Build from the spec, part by part, then compare the silhouette with the reference, up to N passes." ([[OddBlock Studios - Reference-Driven 3D Model Pipeline]])
- **Layered sound:** "For each key sound, stack a transient, a body and a tail from free Creator Store audio, plus one theme layer. Vary pitch slightly on repeats." ([[OddBlock Studios - Sound Design Workflows]])

### 3. QA before release
- **Rage quit:** "Review every developer product, crate and reward path. Confirm the grant is saved before `PurchaseGranted`, receipt ids are recorded, rolls are decided on the server before the animation, and data saves on leave and shutdown." ([[OB 2026-11-28 Rage Quit Test]], *Developer Products and ProcessReceipt* (LihFolk V2))
- **Fake players:** "Play-test as a speedrunner, a shop hacker, a button-masher and a new player who must know what to do within 10 seconds. Report where each quits or breaks something." ([[OB 2026-11-19 Fake Player Test]])
- **Lag hunt:** "One subagent each on scripts, models, effects, and sounds and UI. Find what slows a phone down; fix the worst first." ([[OB 2026-11-20 Lag Hunt]], [[MomentumCash - Performance Optimization Prompts]])
- **Mute and mobile:** "Play with sound off and add a visual cue to every unclear moment. Open every menu on the smallest phone preset and fix overlap and small buttons." ([[OB 2026-11-19 Mute Test]], [[OB 2026-11-30 Mobile GUI Emulator Pass]])
- **Sound audit:** "List every sound, confirm each one loads in a test server, and replace the broken ones." ([[OB 2026-11-20 Sound Audit Method]])

### 4. After launch
- **Drop-off:** "Find the onboarding or shop step with the biggest drop, play that moment, and suggest one fix." ([[OB 2026-11-20 Drop-Off Method]], *Analytics and Funnels* (LihFolk V2))
- **Pricing:** "Convert every price into minutes of play. Make sure something useful is affordable before the typical quit time." ([[OB 2026-11-13 Price in Minutes of Play]], [[Monetization Patterns]])
- **Ghost features:** "List buttons nobody clicks, items nobody buys and areas nobody visits." ([[OB 2026-11-21 Ghost Feature Test]])
- **Thumbnails:** "Render the scene from real game assets, then add only light and effects. A/B test one change at a time." ([[OddBlock Studios - Thumbnails Icons and Store Presence]])

### 5. Every week
- **Lessons review:** "Read this week's session logs. For each failure, wasted step or correction, write a one-line rule with its root cause." ([[OddBlock Studios - Agent Memory and Self-Improvement]], [[Agent Mistakes and Lessons]])

## Limits

- Neither creator shows much output; these are test plans, not proven results.
- Agents do not play like people. Real playtests still win.
- Numbers quoted by either creator are unverified unless the claims notes say otherwise.

## References

- [[MomentumCash - Creator Knowledge Hub]] — 60 videos, 2026
- [[OddBlock Studios - Creator Knowledge Hub]] — 60 videos, 2026-11-12 to 2026-11-30

Links: [[MomentumCash - AI Agent Workflows]] · [[OddBlock Studios - Subagent Prompt Patterns]] · [[00 Home]]
