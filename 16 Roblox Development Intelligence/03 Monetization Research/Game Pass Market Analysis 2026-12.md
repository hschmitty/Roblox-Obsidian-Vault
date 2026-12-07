---
title: Game Pass Market Analysis 2026-12
date: 2026-12-06
tags: [monetization, game-passes, market-research, pricing, roblox-dev-intel]
status: researched
---

# Game Pass Market Analysis 2026-12

This note measures pass counts, price points, price ladders and pass types across 52,666 on-sale game passes in 6,305 tracked Roblox games that have recent player data. Every number here is **observed**: pass names and prices are public. Developer-product prices, sales and revenue are not public, so this shows **what games offer, not what sells**.

It extends the monetization section of [[Top Games Analysis 2026-12]]. The data source and its rules are in [[Market Intel Infrastructure]], and the guide built on these findings is [[Monetization Master Guide]].

## Data and method

| Item | Value |
|---|---|
| Source | Third-party trend-tracker dataset (`tracker.db`), read-only, through `Roblox-Market-Intel` ([[Market Intel Infrastructure]]) |
| Games | 7,591 tracked. 7,455 have player data in the 7-day window 2026-11-26 → 2026-12-02 |
| Passes | 71,065 listed. 53,590 on sale (price above 0). 17,475 (25%) off sale or unpriced |
| Analysis base | 6,305 games with player data and at least one on-sale pass (52,666 passes) |
| Pass reading dates | 2026-10-06 → 2026-12-03, one reading per game |
| Popularity measure | Mean of the daily average concurrent players (CCU) over the 7-day window |
| Size tiers | T0 under 100 CCU · T1 100–999 · T2 1K–9.9K · T3 10K+ |
| Pass types | English keyword rules on pass names. 57% of passes matched at least one type |
| Script | `C:\Users\Hayde\Roblox-Dev-Research\tools\pass_analysis.py` (run `python -I -X utf8 pass_analysis.py <tracker.db>`) |

## Findings (observed)

1. **Passes are standard, and having more doesn't make a game big.** 80–88% of games in every size tier sell at least one pass. The median game sells 6–7 in every tier (T0 6, T1 7, T2 7, T3 6). Across the 6,305 games, the rank correlation with 7-day CCU is 0.06 for pass count and 0.05 for median price, which is essentially none.
2. **The biggest games sell few passes.** Among the 15 biggest games by 7-day CCU, on-sale pass counts run from 1 ([[99 Nights in the Forest]]) and 2 ([[Steal An Egg]], Throw Food For Animals) up to 26 (Hyper Realistic Ragdoll). Several big games list far more passes than they sell:

   | Game | Passes listed | Passes on sale |
   |---|---|---|
   | [[Murder Mystery 2]] | 73 | 3 |
   | [[Adopt Me]] | 26 | 5 |
   | [[Brookhaven RP]] | 24 | 18 |

   The pass counts in [[Top Games Analysis 2026-12]] include off-sale passes.
3. **Prices are the same at every size.** The median price is 199 R$ in T0–T2 and 249 R$ in T3. The quartiles are about 99 and 399, and the 90th percentile is about 750 in every tier.
4. **Five price points cover about 31% of all passes:** 99 (7.9%), 199 (7.5%), 299 (5.7%), 399 (4.9%) and 149 (4.9%). The next most common are 49, 499, 249 and 79. 68% of prices end in 9, rising to 72% among games with 1K+ CCU.
5. **Price ladders are wide.** In games with 3+ passes:

   | Measure | All games | 1K+ CCU |
   |---|---|---|
   | Median cheapest pass | 50 R$ | 67 R$ |
   | Median middle pass | 199 R$ | 199 R$ |
   | Median priciest pass | 500 R$ | 599 R$ |
   | Priciest vs cheapest | about 9× | about 9× |
   | Entry pass at 99 R$ or less | 77% | 76% |
   | Anchor pass at 999 R$ or more | 29% | 30% |
6. **What passes sell.** This table shows the share of games with passes that sell at least one pass of each type, and that type's median price:

   | Type | Share of games (1K+ / all) | Median price R$ (1K+ / all) |
   |---|---|---|
   | Multiplier (2x, x3, double) | 56% / 53% | 199 / 199 |
   | VIP | 49% / 45% | 299 / 259 |
   | Starter, bundle, pack | 28% / 24% | 230 / 199 |
   | Speed | 27% / 31% | 129 / 99 |
   | Cosmetic (trail, aura, tag, colour) | 26% / 25% | 149 / 149 |
   | Storage, slots | 21% / 18% | 159 / 150 |
   | Gear, weapon | 16% / 17% | 199 / 199 |
   | Luck | 14% / 14% | 225 / 200 |
   | Auto (auto-farm, auto-sell) | 14% / 15% | 149 / 125 |
   | Vehicle | 9% / 6% | 250 / 249 |
   | Pet, egg | 8% / 9% | 149 / 150 |
   | Skip, instant | 8% / 7% | 149 / 149 |
   | Radio, music | 8% / 7% | 149 / 110 |
   | Admin, commands | 7% / 10% | 499 / 569 |
   | Flight | 6% / 8% | 199 / 250 |
   | Private-server related | 5% / 4% | 390 / 300 |
   | Donation | 4% / 5% | 100 / 100 |
   | Teleport, revive | under 3% | — |
7. **Genre changes the price more than the number of passes.** These figures cover games with 1K+ CCU:

   | Genre group | Median pass price | Passes per game (median) |
   |---|---|---|
   | Obby, Party & Casual, Puzzle | 99 R$ | — |
   | Action, Shooter, RPG, Strategy | 299 R$ | — |
   | Simulation (largest group, 501 games) | 199 R$ | 8 |
   | Roleplay & Avatar Sim | 279 R$ | 9.5 (most) |
   | Obby | 99 R$ | 9 (next most) |

## What this means (analysis)

- **Pass shelf size.** Selling 5–8 passes is normal and does not make a game big. Design time is better spent on the loop and on repeatable developer products, which the leading new games rely on. That reliance cannot be measured here; see [[Top Games Analysis 2026-12]].
- **Default price ladder:**
  - an entry pass at 49–99 R$;
  - core passes at 149–399 R$;
  - at most one anchor pass at 499–999 R$, only when its value is obvious.
- **Pass types.** Multiplier and VIP passes are by far the most common, followed by speed, storage, auto and luck. A game without a multiplier or VIP pass is unusual. That is a reason to test one, not proof that it would sell.
- **Genre pricing.** Price for the genre: casual and obby games sit around 99 R$, action and RPG games around 299 R$.
- **Retiring passes.** Big games retire old passes rather than adding more and more ([[Murder Mystery 2]], [[Adopt Me]]).

## Limits

- **This shows what is offered, not what sells.** Sales counts, conversion rates and revenue are not public. Any earnings figure is an estimate and must be labelled as one.
- **Developer products are missing.** Their prices and sales are not visible here, even though they are the main repeatable revenue source.
- **Selection bias.** The tracker follows games that reached Roblox's charts or discovery lists, so it over-represents successful games.
- **One price reading per game.** There is no price history. Price optimization and regional pricing can show some players a different price (`11 LihFolk V2/11 Monetization Publishing and Live Ops/Game Passes.md`).
- **Type shares are lower bounds.** The type rules are English keywords. 43% of passes (item names, other languages) matched no type.
- **One week of player data.** The window includes US Thanksgiving week (2026-11-26), which can lift some games.

## References

- [Sirrseals03/roblox-trend-tracker](https://github.com/Sirrseals03/roblox-trend-tracker): third-party dataset with CCU history and pass lists. It has no license, so it is used locally and not redistributed.

Links: [[Monetization Master Guide]] · [[Top Games Analysis 2026-12]] · [[Roblox - Market Intelligence Hub]] · [[Roblox Development Intelligence - Master Index]] · [[00 Home]]
