---
title: Roblox Game Quality Scorecard
date: 2026-12-07
tags: [quality, scorecard, qa, adapt-or-die, roblox-dev-intel]
status: untested
---

# Roblox Game Quality Scorecard

A 100-point weighted score for a whole Roblox game. It builds on [[Roblox Quality Standard]] and uses that note's score anchors (1–10), evidence labels, caps and no-slop gate. This card only adds category weights, named criteria per category and a mechanical way to total them.

**Points are never given because a feature exists.** A feature that exists but is generic scores 4–5 of 10 at best, and a score without evidence is pending, which counts as 0.

The status stays `untested` until two scorings have been checked against real playtests.

## 1. How to score

1. **Score each criterion 1–10** on the anchors in [[Roblox Quality Standard]] and give it an evidence label: Tested, Observed, Source-backed, Hypothesis or Pending. A criterion with no evidence is **Pending**.
2. **Category score** = the mean of its scored criteria, but never more than the weakest criterion + 1. A weak criterion can't be averaged away.
3. **Category points** = weight × category score ÷ 10, rounded **down** to the nearest 0.5.
4. **Caps.** These apply before the points are computed:

   | Score above | Needs | Categories |
   |---|---|---|
   | 7 | A side-by-side comparison with a named benchmark game | UI, visuals, audio and animation |
   | 7 | Measured numbers on a real low-end phone | Performance |
   | 7 | Passing receipt, rejoin and multi-client tests | Scripting |
   | 6 | Real-player data | Core gameplay fun, retention, monetization and the onboarding funnel |
5. **Total** = the sum of category points. Always report it as **"N/100, with P points pending"** and give the result of the no-slop gate. If the gate fails, write "gate failed" next to the total.
6. **What the caps mean.** Before launch, with no benchmark comparisons, the highest possible total is about 66. That is by design: higher scores need evidence that only benchmarks and real players can give.

## 2. Categories and criteria

| Category (weight) | Criteria | Evidence that earns the score |
|---|---|---|
| **Core Gameplay (15)** | (a) The loop is fun with no systems attached. (b) The 30-second loop is clear without text. (c) Every action gets feedback: a sound, a visual and a number or motion. (d) Depth: round 10 is played differently from round 1. (e) Distinct: a player can name what makes it different | A silent playtest where players repeat the loop unprompted; recordings; a side-by-side with a genre benchmark |
| **Replayability & Retention (15)** | (a) Session goals and a visible long-term goal. (b) Reasons to return: timed systems, collection, progression. (c) Social reasons: co-op, trading, party perks. (d) Measured D1 and D7 against the genre benchmark | Progression walkthrough; priced playthrough with and without passes; D1/D7 from analytics (Pending before launch) |
| **UI/UX/UFX (15)** | (a) The 10-second read on a phone. (b) Layout: thumb zones, top three aspect ratios, nothing under Roblox buttons. (c) UFX: every interaction responds, and the mute test passes. (d) Consistency: each color has one job; icons and fonts are consistent | Device Simulator plus a touch audit; spam-click test; a screen montage; a side-by-side with a benchmark ([[UI UX and UFX Master Guide]]) |
| **Monetization & Economy (10)** | (a) Products are built into the loop, with a genre-appropriate price ladder. (b) Honest presentation: no pressure patterns, odds shown, a free path. (c) Secure receipts. (d) Economy: each reward checked against the next upgrade's price early, mid and late game; sources ≈ sinks | The receipt tests in [[Monetization Master Guide]] §6.4; a pricing sheet; the economy simulation; shop funnel data (Pending before launch) |
| **Models & Visual Quality (10)** | (a) Style consistency with the art brief. (b) Readability: silhouettes, color meanings, composition from spawn. (c) Lighting in each area | Captures at player height next to the reference; the room walk; the asset-quality checklist ([[Modeling and Asset Pipeline Master Guide]] §3) |
| **Audio & Animations (10)** | (a) Every action has a sound, with slight pitch variation and a balanced mix. (b) The game still reads with the sound off. (c) Animations have weight, anticipation and follow-through | Heard in context (a recording with sound); mute test; a frame sheet compared with the animation standard (`11 LihFolk V2/08 Animation/03 Authoring/Animation Quality Standard.md`) |
| **Scripting & Architecture (10)** | (a) Server authority: every remote is validated. (b) Data safety: session lock, receipts, rejoin. (c) Maintainability: version control, lint and format, module structure. (d) Tests: unit tests for pure logic; multi-client tests | A code review against [[Roblox Engineering Guide]] §3; test logs; git history |
| **Performance & Optimization (10)** | (a) Phone memory within about 600 MB of content. (b) Render: draw calls and triangles within budget in the most crowded view. (c) Network and physics: incoming traffic under about 50 KB/s, no server-moved visuals, the worst-case test passed | MicroProfiler, the Developer Console and render stats on a real low-end phone; a worst-case spawn run |
| **Onboarding & First Impressions (5)** | (a) Click appeal of the icon, thumbnail and title against the genre leaders. (b) A hook within 10 seconds, a first reward within a minute, a celebrated first milestone. (c) An onboarding funnel with a measured end point | Side-by-side with store-page benchmarks; a first-time walkthrough as a new player, a 10-year-old and a skeptical teen; funnel data (Pending before launch) |

## 3. Score sheet template

| Category | Weight | Criteria scores (label) | Category score | Points | Pending |
|---|---|---|---|---|---|
| Core Gameplay | 15 | | | | |
| Replayability & Retention | 15 | | | | |
| UI/UX/UFX | 15 | | | | |
| Monetization & Economy | 10 | | | | |
| Models & Visual Quality | 10 | | | | |
| Audio & Animations | 10 | | | | |
| Scripting & Architecture | 10 | | | | |
| Performance & Optimization | 10 | | | | |
| Onboarding & First Impressions | 5 | | | | |
| **Total** | **100** | | | **N** | **P** |

No-slop gate (8 questions in [[Roblox Quality Standard]]): pass or fail.

## 4. Mapping to the project scoreboard

Each project keeps its 1–10 scoreboard ([[Project Scoreboard]]). The scorecard turns it into a weighted 100-point total:

| Scorecard category | Scoreboard row it comes from |
|---|---|
| Core Gameplay | Gameplay, plus Originality |
| Replayability & Retention | Progression |
| UI/UX/UFX | UI/UX |
| Monetization & Economy | (none: score it here) |
| Models & Visual Quality | Visuals |
| Audio & Animations | Audio |
| Scripting & Architecture | Technical quality |
| Performance & Optimization | Performance |
| Onboarding & First Impressions | Overall polish, plus the store-page art rows |

## 5. Use log

- 2026-12-07, first use: Clean the Party, a provisional conversion of [[Clean the Party - Scoreboard]] (evidence up to 2026-12-06, not re-tested). Result: **57.5/100, gate failed** (Q4, Q5 and Q8 unverified). The weakest criterion is store-page click appeal (3). Monetization & Economy needed scoring from raw evidence because the scoreboard has no row for it. Details in [[Clean the Party - Research-Backed Improvements]] §1.
- Lesson from that first use: a scoreboard with dated re-scores must be read to its latest entry. A first draft used only the opening table and got 39.5.

## References

- [[Roblox Quality Standard]]: anchors, evidence rule, caps and gate.
- [[Evidence and Quality Review]]: evidence labels.
- [[Hit vs Average Roblox Games]]: where the benchmark bar sits.

Links: [[Roblox Development Intelligence - Master Index]] · [[Development Checklists]] · [[Development Intelligence System]] · [[00 Home]]
