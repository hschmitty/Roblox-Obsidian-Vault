---
title: Roblox - Market Intelligence Hub
date: 2026-12-04
tags: [market-research, moc, hub]
status: researched
---

# Roblox - Market Intelligence Hub

Central map for Roblox market research: what is big, what is rising, which niches are open, and which original game to build next. Observed data (CCU, visits, likes, pass prices, creation dates) is kept apart from analysis, which is always marked. **Revenue is never published by Roblox**; any earnings figure is an estimate and labelled so.

## Research status

| Item | Value |
|---|---|
| Research date | 2026-12-04 |
| History covered | 2026-10-06 → 2026-12-02 (tracker rollups, 7,563 games) |
| Live snapshot | 2026-12-04 05:04Z (Charts sorts + games API) |
| Progress | Phases 0–10 done; **game concept awaiting approval**, no development started |
| Refresh | `python rmi.py update && python rmi.py report` in `C:\Users\Hayde\Roblox-Market-Intel` ([[Market Intel Infrastructure]]) |

## Market snapshot (observed)

- Same-game market CCU: **−2.9%** over 7 days, **−22.8%** over 21 days (post-Halloween drop).
- Top live: [[Adopt Me]] 653.7K (December event), [[Steal An Egg]] 527.8K, [[Blox Fruits]] 355.5K, [[Brookhaven RP]] 229.1K, [[99 Nights in the Forest]] 140.9K, [[Pet Simulator 99]] 113.6K, Snipe For Animals 110.3K (created 11-14).
- 5 of the top 30 were created in the last 30 days.
- Full table and month-over-month changes: [[Market Snapshot 2026-12-04]].

## Emerging niches (details in [[Emerging Niches 2026-12]])

| Niche | Class |
|---|---|
| Physics Sim / ragdoll sandbox | Growing / Emerging |
| "Throw/Cast/Snipe X for Y" distance-collect | Growing, saturating |
| Co-op night survival / disaster | Growing |
| Board and card | Emerging, low ceiling |
| Quiz / word party | Experimental |
| Steal-a, brainrot, RNG, runner | Declining |

## Key observations (*analysis*)

1. Physics spectacle is the newest wave: 9 of the top 10 Physics Sim games were made in Oct–Nov, and most have no progression. That is the clearest gap.
2. Formula copies arrive within 2 months and fade fast (Break and Steal an Egg 148K → 21K; the Throw Food originator −34% week over week).
3. Titles that state the premise ("Throw Food For Animals", "Stay the Night") and thumbnails with one big number dominate new hits ([[Top Games Analysis 2026-12]]).

## Highest-opportunity concepts ([[Game Concepts and Opportunity Scores 2026-12]])

1. **Launch Lab** (79/100), recommended first game: build a launcher, fling a crash-test dummy, distance decides the rarity of what you collect.
2. Stormchasers (70): co-op storm chasing.
3. Wobble Cup (69): ragdoll party sports.

## Notes in this folder

- [[Market Intel Infrastructure]]: tools compared, architecture, commands, validation rules
- [[Market Snapshot 2026-12-04]]: top 30 table, month-over-month, earnings labels
- [[Top Games Analysis 2026-12]]: why 30 games work, monetization and UI research
- [[Emerging Niches 2026-12]]: classifications, underserved niches, criteria
- [[Game Concepts and Opportunity Scores 2026-12]]: 12 concepts, scores, top 5 visuals, MVP roadmap
- [[New Niche Concepts 2026-12]]: niche search, supply checks; Dino Dig withdrawn, recommends Clean the Party! (awaiting approval)
- [[Clean the Party - Design Checklist 2026-12]]: everything the vault says the game needs (loop, tutorial, kids, co-op, retention, monetization, feel, performance, live ops)
- [[Screenshot Reference Index 2026-12]]: 88 icons and gallery images (local only, research reference)

## Related vault notes

[[Games MOC]] · [[Top Games Chart 2026-11-02]] · `12 GunRNG Vault/Lessons/Market Research 2026-12` (third-party revenue sources) · [[Roblox Discovery Algorithm and Metrics]] · [[What Makes a Roblox Game Go Viral]] · [[Genre Playbooks]] · [[Monetization Patterns]] · [[Thumbnails Icons and Titles]] · [[Media Attribution and Reuse]] · [[Game Pass Market Analysis 2026-12]] · [[Monetization Master Guide]]

## Sources

- [Roblox games API](https://games.roblox.com/v1/games?universeIds=10766972131) — official endpoint · live CCU, visits, descriptions
- [Roblox explore-api get-sorts](https://apis.roblox.com/explore-api/v1/get-sorts) — official endpoint · Charts placement
- [Roblox thumbnails API](https://thumbnails.roblox.com/v1/games/icons?universeIds=10766972131&size=512x512&format=Png) — official endpoint · icons and gallery images
- [Sirrseals03/roblox-trend-tracker](https://github.com/Sirrseals03/roblox-trend-tracker) — third-party dataset · CCU history, tags, passes

Links: [[00 Home]]
