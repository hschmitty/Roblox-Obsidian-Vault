---
title: Roblox Development Discoveries 2026-12
date: 2026-12-07
tags: [discoveries, research, roblox-dev-intel]
status: researched
---

# Roblox Development Discoveries 2026-12

The most useful and least obvious findings from the December 2026 research pass, each recorded in the same 11 fields. Sources:

- the video research ([[Top 20 Roblox Development Videos]]);
- the repo research ([[Roblox GitHub Repository Evaluations]]);
- the pass-market data ([[Game Pass Market Analysis 2026-12]]);
- a code reading of Clean the Party.

Confidence follows the evidence:

| Confidence | Meaning |
|---|---|
| **High** | Official, or observed in data |
| **Medium** | One credible source, or two that agree |
| **Low** | Our own hypothesis, not yet reproduced |

New discoveries go at the end with the next number.

## D-01 · Game passes don't predict success

| Field | Entry |
|---|---|
| Discovery | Neither the number of passes nor their price tracks player count |
| Source | [[Game Pass Market Analysis 2026-12]] (trend-tracker data, observed) |
| Explanation | Across 6,305 games, the rank correlation with 7-day CCU is 0.06 for on-sale pass count and 0.05 for median pass price. 80–88% of games in every size tier sell passes, and the median game sells 6–7 |
| Why it matters | It stops effort going into a big pass shelf. Design time belongs to the loop and to repeatable developer products |
| Implementation | Ship 5–8 passes on a ladder: an entry pass at 99 R$ or less, core passes at 149–399, an optional anchor. Put the real effort into products built into the loop |
| Example | [[99 Nights in the Forest]] sells 1 pass at about 188K CCU; [[Steal An Egg]] sells 2 at about 715K |
| Difficulty | Low |
| Performance impact | None |
| Limitations | Passes only: developer-product sales and revenue are invisible. The tracker over-represents successful games, and the data covers one week |
| Recommendations | Treat passes as standard equipment, then measure your own conversion |
| Confidence | High for the observation; Medium for the implication |

## D-02 · Listed passes are not on-sale passes

| Field | Entry |
|---|---|
| Discovery | A quarter of listed passes are off sale, and big games keep retired passes listed |
| Source | Trend-tracker `passes` table (observed, 2026-12-02 readings) |
| Explanation | 17,475 of 71,065 listed passes (25%) have no price. [[Murder Mystery 2]] lists 73 passes but sells 3; [[Adopt Me]] lists 26 and sells 5 |
| Why it matters | Counting listed passes overstates how many passes successful games sell. Our own [[Top Games Analysis 2026-12]] did this; a note there now flags it |
| Implementation | Count only passes with a price above 0 in any `rmi.py` or tracker query |
| Example | `pass_analysis.py` filters `price > 0` |
| Difficulty | Low |
| Performance impact | None |
| Limitations | A missing price can also be a fetch gap, not only a retired pass |
| Recommendations | Add the filter to the market tools; recheck older notes that quote pass counts |
| Confidence | High |

## D-03 · ProcessReceipt can wait until the grant is saved

| Field | Entry |
|---|---|
| Discovery | Store the PurchaseId with the grant, and answer `PurchaseGranted` only once the saved data contains it |
| Source | ProfileStore developer-product docs (`docs/devproducts/index.md`); [[YT - Sell Developer Products with ProfileStore (Rileybytes)]] |
| Explanation | `ProcessReceipt` tolerates yielding. With a capped PurchaseId cache in `profile.Data`, the callback can wait until `profile.LastSavedData` contains the ID |
| Why it matters | It closes the rare window where a server crash after an unsaved grant loses a paid item, and retries can never grant twice |
| Implementation | [[Monetization Master Guide]] §6.1 |
| Example | The `grantAndSave` function in that guide |
| Difficulty | Medium |
| Performance impact | About one extra DataStore write per purchase |
| Limitations | Relies on ProfileStore's `LastSavedData` and `OnAfterSave`, and on yielding being allowed, which the ProfileStore authors observed rather than Roblox documenting. Not tested by us |
| Recommendations | Adopt it together with the in-flight guard (D-04), then run the tests in §6.4 |
| Confidence | Medium |

## D-04 · An in-memory dedupe can answer "granted" before the save lands

| Field | Entry |
|---|---|
| Discovery | Checking the purchase ID only in memory lets a concurrent duplicate call return `PurchaseGranted` while the first save is still pending |
| Source | Code reading: Clean the Party `src/server/Services/PlayerData.luau` lines 278–305 |
| Explanation | `GrantReceipt` answers "already" as soon as the ID is in memory (line 284). If the first save then fails and rolls back, Roblox has already closed the purchase. The rollback also restores a copy taken before the save, which would erase coins earned meanwhile |
| Why it matters | A paid item can be lost on a rare path, and coins can vanish on a failed save |
| Implementation | Keep a pending set: a duplicate call during a save answers "retry". Replace the rollback with a save retry (the pattern in D-03) |
| Example | [[Monetization Master Guide]] §8 |
| Difficulty | Low |
| Performance impact | None |
| Limitations | Not reproduced. Concurrent duplicate calls for one purchase in one server are rare |
| Recommendations | Fix it before real money flows. Add a test that calls the handler twice at once |
| Confidence | Low (not reproduced) |

## D-05 · Memory is the crash risk on phones

| Field | Entry |
|---|---|
| Discovery | Low-end phones crash on memory, not CPU. Budget about 600 MB of content |
| Source | [[YT - Top Game Performance Tales (RDC 2025)]] (Roblox staff) |
| Explanation | The crash threshold on low-end devices is about 1.4 GB. After the engine's own share, about 600 MB is left for the game's content |
| Why it matters | A game that runs at 240 FPS on a dev PC can still crash on a player's phone |
| Implementation | Measure the Developer Console memory categories on a real low-end phone. Build a worst-case spawn tool |
| Example | The Clean the Party scoreboard lists performance as dev-PC only (Observed, 2026-12-05) |
| Difficulty | Medium |
| Performance impact | Large: crash prevention |
| Limitations | A staff rule of thumb; the right figure depends on the device |
| Recommendations | Make a phone memory run part of every pre-launch checklist ([[Development Checklists]]) |
| Confidence | Medium-High |

## D-06 · Data on instances replicates and costs memory

| Field | Entry |
|---|---|
| Discovery | Attributes and tags on thousands of instances cost memory and replication. Server-only data belongs in Luau tables |
| Source | [[YT - Top Game Performance Tales (RDC 2025)]] |
| Explanation | Everything set on an instance is replicated to clients and stored per instance |
| Why it matters | A habit that is harmless on 10 parts becomes a memory and network cost on 10,000 |
| Implementation | Audit `SetAttribute`, `AddTag` and `CollectionService` uses on mass-placed instances. Move server-only fields to tables keyed by instance |
| Example | Clean the Party has 57 such uses in 13 files to audit (Observed) |
| Difficulty | Low to medium |
| Performance impact | Medium on large scenes |
| Limitations | Client-needed data must still replicate; this applies only to server-only data |
| Recommendations | Add the audit to the engineering review ([[Roblox Engineering Guide]] §6) |
| Confidence | Medium-High |

## D-07 · Move visuals on the client, timed by server time

| Field | Entry |
|---|---|
| Discovery | Spin and bob decorations on each client with `Workspace:GetServerTimeNow()` and `BulkMoveTo`, instead of moving parts on the server |
| Source | [[YT - Your Roblox Game Lags and How to Fix It (Crusherfire)]] |
| Explanation | Server-moved parts replicate every frame. A client loop driven by absolute server time draws the same pose on every screen at no network cost |
| Why it matters | It cuts incoming network traffic and server load |
| Implementation | The snippet in the Crusherfire note: absolute server time modulo a period, then one `BulkMoveTo` per frame |
| Example | That snippet originally used a per-client start time and was corrected to absolute server time during this research |
| Difficulty | Low |
| Performance impact | Medium to large for many moving parts |
| Limitations | Purely visual: anything that collides with players must stay on the server. Our snippet is untested at runtime |
| Recommendations | Use it for all decorative motion |
| Confidence | Medium |

## D-08 · The framework win is the component kit plus a storybook

| Field | Entry |
|---|---|
| Discovery | Most of the gain from a UI framework comes from a component library and a storybook, not from the framework itself |
| Source | [[YT - Using UI Frameworks to Conquer Code Complexity (RDC 2024)]]; [[YT - How Modern Roblox UI Actually Works (Leif)]] |
| Explanation | Pages become kit-bashing, and components are tuned without pressing Play |
| Why it matters | Imperative UI can capture much of the benefit without a rewrite |
| Implementation | Extract button, card, panel and pill components with one theme table; add UI Labs stories |
| Example | [[UI UX and UFX Master Guide]] §6 for Clean the Party |
| Difficulty | Medium |
| Performance impact | None to small |
| Limitations | UI Labs is GPL-3.0, which matters only if you copy its code. React and Fusion have a learning cost |
| Recommendations | Kit first, framework later, if ever |
| Confidence | Medium (two sources agree) |

## D-09 · Discovery rewards long-term retention, not session spikes

| Field | Entry |
|---|---|
| Discovery | Roblox discovery weighs D1, D2–7 and D8–28 retention plus spend days |
| Source | [[YT - What Drives Discovery (RDC 2026)]] (Roblox staff) |
| Explanation | A spike in sessions does not help if players don't return, and early monetization pressure that costs retention is a bad trade |
| Why it matters | It sets what to optimize after launch |
| Implementation | Use the benchmark tab; attack the weakest signal first |
| Example | [[Hooks Retention and Replayability Master Guide]] §5 |
| Difficulty | Medium |
| Performance impact | None |
| Limitations | The exact weights are not public |
| Recommendations | Track the three retention windows from soft launch on |
| Confidence | High |

## D-10 · Contextual offers win without costing retention

| Field | Entry |
|---|---|
| Discovery | Offers shown at the moment of intent were a measured win with no retention cost |
| Source | [[YT - How Top Studios Use Analytics and Experimentation (RDC 2025)]] |
| Explanation | A prompt tied to a real need (bag full, out of lives) converts better than a generic shop push, and players don't leave over it |
| Why it matters | It is the honest way to sell: relevant, not pushy |
| Implementation | Trigger the offer on the need, with a cooldown after "no". Never pop up the shop on join ([[Monetization Master Guide]] §5) |
| Example | Bag full → offer the bigger bag |
| Difficulty | Low |
| Performance impact | None |
| Limitations | The data came from specific studios' games; test it in yours |
| Recommendations | A/B test it with retention as a guardrail |
| Confidence | Medium |

## D-11 · Views don't predict how useful a tutorial is

| Field | Entry |
|---|---|
| Discovery | The most-viewed Roblox development videos scored lowest on our rubric |
| Source | [[Top 20 Roblox Development Videos]] (rubric over 18 analyzed videos) |
| Explanation | The top 5 by rubric score average about 37K views; the bottom 5 average about 147K |
| Why it matters | Ranking research by views would have dropped the best sources (RDC talks) |
| Implementation | Score videos on credibility, applicability, modernity and depth, and break ties by applicability |
| Example | The RDC 2025 Performance Tales talk (38/40) versus popular quick-tip videos |
| Difficulty | Low |
| Performance impact | None |
| Limitations | Small sample, and the rubric is ours |
| Recommendations | Keep the rubric for future research passes |
| Confidence | Medium |

## D-12 · Read prices at runtime with GetProductInfoAsync

| Field | Entry |
|---|---|
| Discovery | `GetProductInfo` is marked deprecated, and prices can differ per player |
| Source | `11 LihFolk V2/11 Monetization Publishing and Live Ops/Game Passes.md` (quoting the docs, October 2026) |
| Explanation | Price optimization and regional pricing mean the price must be read on the client, for that player |
| Why it matters | A hard-coded or server-read price can show the wrong number |
| Implementation | `GetProductInfoAsync(id, infoType)` on the client; hide passes with `IsForSale == false` ([[Monetization Master Guide]] §6.3) |
| Example | Clean the Party still calls `GetProductInfo` (`UI.luau:1208`, `ShopShowroom.luau:724`) |
| Difficulty | Low |
| Performance impact | None |
| Limitations | Secondary source; check the API reference when changing it |
| Recommendations | Switch at the next shop change |
| Confidence | Medium-High |

## D-13 · The triangle limit is 20,000 per mesh

| Field | Entry |
|---|---|
| Discovery | Older tutorials quote 10,000 triangles per mesh; the current official limit is 20,000 |
| Source | [[Modeling for Roblox]] (official mesh specifications) versus [[YT - How I Made 9000 Assets (HollyHollers)]] |
| Explanation | The limit was raised. Videos recorded earlier still teach the old figure |
| Why it matters | Splitting meshes at 10K wastes work; the real budget is the scene and the phone |
| Implementation | Keep each mesh at 20K or fewer; keep repeated decoration around 500 or fewer |
| Example | [[YouTube Tutorial Comparisons]] lists it among the disagreements |
| Difficulty | Low |
| Performance impact | Indirect |
| Limitations | Per-mesh limits say nothing about scene cost |
| Recommendations | Check limits against the official docs, never against a video |
| Confidence | High |

Links: [[Roblox Development Intelligence - Master Index]] · [[Top 20 Roblox Development Videos]] · [[00 Home]]
