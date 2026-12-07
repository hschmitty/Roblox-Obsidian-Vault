---
title: Clean the Party - Research-Backed Improvements
date: 2026-12-07
tags: [clean-the-party, improvements, roblox-dev-intel]
status: researched
---

# Clean the Party - Research-Backed Improvements

Every improvement for Clean the Party that the December 2026 Roblox Development Intelligence research turned up, in one ordered list. Each item gives:

- the source;
- an evidence label;
- the place in the code;
- the guide that explains it.

**Applied so far: P1 items 1, 2, 4 and 5 (2026-12-07, project commit 294d171, project log CTP-091). Item 3 is blocked, and nothing else has been applied.** The game's code was read on 2026-12-06. The order follows the current work order (UI and look first, then core gameplay), with safety items first because they protect players' Robux.

What was already reviewed is not repeated here:

- loop, tutorial and engagement in [[Clean the Party - Design Checklist 2026-12]];
- scores in [[Clean the Party - Scoreboard]].

## 1. First 100-point score (provisional)

This is a conversion of the latest [[Clean the Party - Scoreboard]] evidence (re-scores up to 2026-12-06, late night) into the [[Roblox Game Quality Scorecard]]. Nothing was re-tested for this conversion. Monetization & Economy has no scoreboard row, so it was scored here from the scoreboard's Robux and fairness evidence.

| Category | Weight | Criteria scores (label) | Category score | Points |
|---|---|---|---|---|
| Core Gameplay | 15 | Gameplay 6 (Tested full loop; fun is a Hypothesis, capped at 6), Originality 5 (Hypothesis) | 5.5 | 8 |
| Replayability & Retention | 15 | Progression 5 (Tested systems, Simulated pacing); no retention data | 5 | 7.5 |
| UI/UX/UFX | 15 | UI/UX 7 (Tested on desktop and the Galaxy A06; no benchmark, so capped at 7) | 7 | 10.5 |
| Monetization & Economy | 10 | Catalog in the loop 6 (Observed: 10 products and 7 passes live). Fair presentation 6 (Tested: gate Q6 yes, offer cooldowns, a 24-hour starter window). Receipts 6 (Tested through the real handler: made-up receipts, and since 2026-12-07 also overlapping duplicates, failed saves, a rejoin, a purchase during leave and the real test-purchase dialog. Real DataStore pending; capped at 6 without real players). Economy 5 (wheel priced against upgrades; pacing only simulated) | 5.75 | 5.5 |
| Models & Visual Quality | 10 | Visuals 7 (Tested: voxel pass, all 10 rooms walked; capped at 7) | 7 | 7 |
| Audio & Animations | 10 | Sound 6 (Observed by probes, not heard in context). Mute test 6 (Observed: every SFX has a visual). Hatch animation 6 (Tested by recording) | 6 | 6 |
| Scripting & Architecture | 10 | Technical quality 6 (Tested; real saving and 2+ players pending) | 6 | 6 |
| Performance & Optimization | 10 | Performance 5 (Tested by one probe; no phone frame rate or memory run) | 5 | 5 |
| Onboarding & First Impressions | 5 | Click appeal 3 (thumbnail 3, icon 4, side by side, 2026-12-05). First 10 seconds 6 (Tested). Funnel pending | 4 (mean 4.5, capped at weakest + 1) | 2 |
| **Total** | **100** | | | **57.5; gate failed** (Q4, Q5 and Q8 unverified) |

Update, 2026-12-07: the P1 tests changed the evidence for Receipts and Technical quality but not their scores. Real DataStore saving and a 2-player test are still pending, and monetization stays capped at 6 without real players, so the total is unchanged at 57.5.

**How to read it.** 57.5 sits below the pre-launch ceiling of about 66 that the caps allow. The fastest real gains are:
- the store-page thumbnail and icon (the weakest criterion, 3);
- a real low-end phone run (Performance 5, gate Q5);
- one save test with Studio API access on, plus a 2-player test (Scripting).

Fun and retention cannot pass 6 until real players have played.

## 2. Ordered improvements

### P1 · Protect purchases and saves (before real players spend Robux)

| # | Improvement | Why | Evidence | Where | Guide |
|---|---|---|---|---|---|
| 1 | Add an in-flight guard to `GrantReceipt` (a duplicate call during a save answers "retry"), and replace the whole-data rollback with save retries | A concurrent duplicate can be answered "granted" before the save lands. The rollback also erases coins earned during the save | **Done 2026-12-07** · *Tested* in Studio on the in-memory store: an overlapping call answered "retry" at 0.0 s, and a failed save kept both the grant and the coins earned meanwhile. It was a *Hypothesis* from code reading | `PlayerData.luau` `GrantReceipt` and `Save` (commit 294d171) | [[Monetization Master Guide]] §6.1, §8 |
| 2 | Run the receipt tests not yet done: a concurrent duplicate, an unknown product, leaving mid-purchase, DataStore down, and a real purchase dialog. Done already (2026-12-05): all 10 products grant once and a repeated PurchaseId grants nothing, using made-up receipts through the real handler | Real-money paths are only partly tested | **Done 2026-12-07** · *Tested* (in-memory store): every case listed, with "DataStore down" stood in for by forced save failures. Also tested: Server Party effects run once, and a grant survives a rejoin. Each purchase granted once (project log CTP-091) | `ShopService.luau`, `PlayerData.luau` | [[Monetization Master Guide]] §6.4 |
| 3 | Verify saving in a live test with Studio API access on | Saving fell back to an in-memory store in Studio (scoreboard, 2026-12-05) | **Blocked** · *Observed* again 2026-12-07 ("Studio access to APIs is not allowed"). The owner must turn on Enable Studio Access to API Services | Game Settings → Security | [[Development Checklists]] |
| 4 | Switch `GetProductInfo` to `GetProductInfoAsync` | The old call is deprecated; prices can differ per player | **Done 2026-12-07** · *Tested*: the R$ Store shows 27 / 117 / 225 / 450 R$ and the Starter 144 → 72 R$, with no "?" placeholders | `UI.luau` `price()`, `ShopShowroom.luau` `productPrice()` | [[Monetization Master Guide]] §2 |
| 5 | Put the project under git and commit before the next big change | The folder is not a repository, so changes can't be diffed or undone | **Done 2026-12-07** · *Observed*: local repository, baseline commit 8b65382, P1 commit 294d171. No remote; images, screenshots and build output are ignored | Project root | [[Roblox Engineering Guide]] §1 |

Still untested for P1: saving to the real DataStore (item 3), two servers or a session-lock handover, and Roblox's real retry timing for `NotProcessedYet`.

### P2 · Performance before launch

| # | Improvement | Why | Evidence | Where | Guide |
|---|---|---|---|---|---|
| 6 | Worst-case mess spawn plus a memory and render check on a real low-end phone | Phones crash on memory (about 600 MB of content) | Source-backed (RDC 2025) | A `CTPDebug` spawn command | [[Roblox Engineering Guide]] §4 |
| 7 | Set `PlayerCharacterDestroyBehavior`, `ClientAnimatorThrottling` and `PhysicsSteppingMethod = Adaptive`, then measure | Cheap wins; only `StreamingEnabled` is set now | Source-backed; *Hypothesis* for this game | `default.project.json` | [[Roblox Engineering Guide]] §4 |
| 8 | Audit the 57 `SetAttribute`/`AddTag`/`CollectionService` uses in 13 files for server-only data on many instances | Instance data replicates and costs memory | Source-backed | `src/` | [[Roblox Development Discoveries 2026-12]] D-06 |
| 9 | Triangle count × worst-case count for each repeated prop (mess pieces, presents) | One repeated asset can sink a scene | Source-backed | `assets/models/report.json` | [[Modeling and Asset Pipeline Master Guide]] §1 |

### P3 · UI phase (the current work order)

| # | Improvement | Why | Evidence | Where | Guide |
|---|---|---|---|---|---|
| 10 | Click counts for HUD buttons through the existing Analytics service | Discoverability is measured, not assumed | Source-backed | `src/server/Services/Analytics.luau` | [[UI UX and UFX Master Guide]] §2 |
| 11 | Spam-click audit of every panel's tweens | Stuck or double animations | Source-backed | `src/client/UI.luau` | [[UI UX and UFX Master Guide]] §3 |
| 12 | Purchase celebration plus "where it went" for every product and pass | Confirms value and cuts confusion | Source-backed | Shop and showroom | [[UI UX and UFX Master Guide]] §4 |
| 13 | Gamepad focus states on all buttons | Console players | *Analysis* | `UI.luau` | [[UI UX and UFX Master Guide]] §2 |
| 14 | A larger-text option (reduced motion already exists) | Young players and accessibility | *Hypothesis* | Settings panel | [[UI UX and UFX Master Guide]] §2 |
| 15 | Extract kit components (button, card, pill) when a screen is next changed, keeping every existing entry point | Faster, consistent screens without a rewrite | Source-backed (RDC 2024) | `UI.luau` | [[Roblox Development Discoveries 2026-12]] D-08 |
| 16 | Check that each `COLORS` entry has one job | Consistency | Source-backed | `UI.luau` | [[UI UX and UFX Master Guide]] §2 |
| 16b | Close the open scoreboard items: the AUTO switch is 14 px tall, the Starter Pack card text is about 10 px on the A06, and the tutorial card overlaps the multiplier text on the A06 | Phone readability and tap size | Tested (scoreboard, 2026-12-06) | `UI.luau` | [[Clean the Party - Scoreboard]] |

### P4 · Gameplay and retention phase

| # | Improvement | Why | Evidence | Guide |
|---|---|---|---|---|
| 17 | Silent playtest with a non-gamer (watch, don't explain) | Behaviour beats opinions | Source-backed (99 Nights) | [[Hooks Retention and Replayability Master Guide]] §7 |
| 18 | Test what players think the mess colors mean (red can read as "danger") | Colors carry meaning | Source-backed; *Hypothesis* here | [[Modeling and Asset Pipeline Master Guide]] §5 |
| 19 | From spawn, the first mess and the trash truck should be visible, and each room lit with intent | The next goal is visible | Source-backed (RDC 2024) | [[Modeling and Asset Pipeline Master Guide]] §1 |
| 20 | A co-op room goal with a party bonus. This also answers the age-10 walkthrough's "the long room grind is solo" | Reasons to play together | *Hypothesis* | [[Hooks Retention and Replayability Master Guide]] §4 |
| 21 | A shareable before-and-after moment when a room is fully cleaned | Shareable moments on purpose | *Hypothesis* | [[Hooks Retention and Replayability Master Guide]] §4 |
| 22 | Plan room and event drops as a schedule | Content pacing | *Hypothesis* | [[Hooks Retention and Replayability Master Guide]] §1 |
| 23 | Graybox any new room and walk it before modeling | Cheap layout fixes | Source-backed | [[Modeling and Asset Pipeline Master Guide]] §1 |

### P5 · Price tests (need real traffic; one change at a time, retention as a guardrail)

| # | Test | Why | Evidence |
|---|---|---|---|
| 24 | A permanent 2x Coins pass (about 199–299 R$) | Multipliers are the most common pass type (56% of 1K+ CCU games) and the game has none | Observed market; *Hypothesis* for this game |
| 25 | VIP at 299 against 399 | The market median is 299 | Observed market; *Hypothesis* |
| 26 | Auto Clean at 199 against 299 | The auto-pass median is 149, but this is the core pass | Observed market; *Hypothesis* |

### Tooling and housekeeping

| # | Improvement | Why | Evidence |
|---|---|---|---|
| 27 | Add Selene (`roblox` standard library) and StyLua through Rokit | Selene's undefined-variable rule should also catch what `lint_forward_refs.py` catches | *Hypothesis*: confirm on the codebase |
| 28 | Fix `README.md` lines 10–11: a garbled repeat of the Rojo and MCP path line, with its backslashes eaten | Same root cause as lesson 11 (a heredoc ate the backslashes) | Observed; cause is a *Hypothesis* |

## 3. Already good (keep)

- `StreamingEnabled` is on, and fidelity presets are set at edit time; small parts have CastShadow off.
- The physical shop showroom gives an in-world preview.
- Receipts are saved before `PurchaseGranted`, and the handler was tested with made-up receipts: every product grants once, and a repeated PurchaseId grants nothing. `PolicyService` fails closed, and paid random items are hidden for restricted players.
- Offers wait 180 or 300 seconds and then cool down; there is no shop pop-up on join.
- The voxel style is consistent across all 10 rooms (Visuals 7). Background music has a mute, and small parts don't cast shadows (3,082 checked).
- Odds are shown on every wheel slice and present row.
- The starter offer runs for a fair 24 hours and is never re-armed.
- 7 passes and 10 products on a ladder from 29 to 499 R$, all priced at market-normal points (Observed).
- Custom lint tools, a touch audit, `NoPasses` testing and priced playthroughs are already in use.

## 4. Limits

- The code was read on 2026-12-06 and nothing was run, so every *Hypothesis* above needs a test before it is fixed or dismissed.
- The market comparisons cover passes only. Developer-product sales and all revenue are invisible.
- The score in §1 reuses the scoreboard's evidence up to 2026-12-06 without re-testing it. Re-score at the next milestone.

Links: [[Clean the Party - Scoreboard]] · [[Clean the Party - Research to Design Brief]] · [[Roblox Development Intelligence - Master Index]] · [[00 Home]]
