---
title: New Niche Concepts 2026-12
date: 2026-12-04
tags: [market-research, niches, concepts, kids, monetization]
status: researched
---

# New Niche Concepts 2026-12

> [!warning] Correction 2026-12-04: Dino Dig Clean-Up is withdrawn
> A Roblox search for "dino dig" turned up 25+ dinosaur dig games (fossil digging, egg hatching, a spray-bottle cleaning thumbnail, a museum display), some of them running ads. Almost all had 0-18 players; the best were Dig For Eggs (947) and Pull a Dino (386). The theme is **crowded with copies that found no players**, not empty: the tracker only follows games that already have players, so it missed them. Before choosing a concept, check every remaining one with a Roblox search. Lesson: [[Agent Mistakes and Lessons]] M-002.

The aim: a **new, fairly underground niche** for **young players** (the age group that plays and spends most), built on the parts every big game has (a one-line premise, numbers that go up, collecting, currency, eggs/pets, skins, spins). Hub: [[Roblox - Market Intelligence Hub]]. Builds on [[Emerging Niches 2026-12]] and [[Game Concepts and Opportunity Scores 2026-12]].

**Data:** tracker DB, 7,563 games, rollups to 2026-12-02. The last CCU check was 2026-12-04. Kid-safe means a Minimal or Mild label. Niche counts come from keyword matches on game names and are approximate. **No revenue figure here is confirmed:** Roblox does not publish earnings.

**GitHub:** no new repository was needed. The tracker already covers the questions, and the doubts that remain can only be settled by a prototype and playtest, not by more data.

## Evidence: small, rising, kid-safe niches

| Niche (name keywords) | Games | CCU 12-04 | Leader | Read |
|---|---|---|---|---|
| Cleaning ("Clean the X") | 96 | ~137K | Clean The Ballpit! 26-32K (created 10-31) | Proven demand, 82% young audience, **getting crowded** |
| Cleaning **plus pets/eggs** | 8 | ~35K | Ballpit, [MUSEUM] Clean Everything 6.8K | Few games combine the two |
| Dig / fossil / excavate | 31 | ~12K | Dig to Escape 3.6K, Dig For Eggs 1.2K | Underground, 94% young |
| Dinosaur (new games) | 28 | ~25K | +1 Melt Ice for Dinos 7.8K (Sept 2026) | Dinosaurs reliably appeal to kids; few new games |
| Museum | 5 | ~6.9K | almost entirely Clean Everything | **Nearly empty**. The earlier "+171%" figure was mostly one game |
| Bakery / café (cozy) | 12 | ~42K | Build a Bakery 31.8K (like ratio 0.98, rising) | Cozy theme rising week on week |
| Shrink / tiny | 18 | ~9.5K | Tiny Snipers 2.4K | 72% young, small |

Read: the **cleaning action** is proven with kids. **Dinosaurs, fossils and museums** are close to empty. No current game combines them.

## Concepts

Each concept is scored 1-10 on six measures: demand, room to grow, competition gap, kid appeal, how well micro-transactions fit, and build scope (10 means smallest to build).

| # | Concept | One-line premise | Dem | Room | Gap | Kid | Mtx | Scope | Total /60 |
|---|---|---|---|---|---|---|---|---|---|
| **1** | **Dino Dig Clean-Up** | Brush and wash giant muddy dig sites to uncover fossil eggs, hatch baby dinos that help you clean, and show them off in your museum | 8 | 9 | 9 | 10 | 10 | 7 | **53** |
| 2 | Clean & Hatch (generic) | Clean giant messes; every mess hides eggs | 9 | 6 | 5 | 9 | 10 | 8 | 47 |
| 3 | Pet Bakery | Bake treats, feed pets, pets run your bakery | 8 | 7 | 6 | 9 | 9 | 6 | 45 |
| 4 | Tiny Cleaners | Shrunk to bug size, clean a giant kid's bedroom | 7 | 7 | 7 | 8 | 8 | 7 | 44 |
| 5 | Frozen Pet Rescue | Melt ice blocks to free frozen pets | 7 | 6 | 5 | 9 | 9 | 8 | 44 |
| 6 | Hide in Drawings + pets | 1v1 hide inside drawings | 6 | 7 | 7 | 8 | 6 | 5 | 39 |

Notes:
- **6 is ruled out for Roblox Kids.** Free-form drawing games are excluded from Roblox Kids and Select by default (`11 LihFolk V2/49 Roblox Platform Features/Policy and Age Rules 2026.md` §2).
- **2 is the safest bet on demand but has the smallest gap.** Ballpit-style copies are arriving fast.
- **1 keeps cleaning's proven action** and moves it into an empty theme. Cleaning fossils is what real excavation looks like, so the theme fits the action.

## Recommended: Dino Dig Clean-Up (working title)

**Why it is a new niche:** "clean the X" games are crowded, and dinosaur, fossil and museum games are close to empty. Joining them gives an underground niche whose core action is already proven with young players.

**Core loop (understood within 10 s):**
1. Spawn next to a big mud-covered dig site and pick up a brush.
2. Clicking or holding scrubs the mud off, and the counter goes up. Mud turns into Coins.
3. Cleared spots reveal fossil bones and **fossil eggs**. The first egg appears within about 60 s.
4. Hatch the egg and a baby dino follows you. It brushes too and adds a cleaning multiplier.
5. Spend Coins on bigger brushes, then a hose, then a power-washer, then unlock the next site: Swamp, Ice Cave, Volcano, then Moon.
6. Display completed skeletons and rare dinos in **your museum plot**. Visitors (NPCs and friends) earn idle Coins, and friends can tour your museum.

**Reasons to come back and bring friends:** daily free spin, daily login chest, a new dig site and egg each update, museum tours, co-op cleaning of a giant "boss fossil" (a T-Rex skull) that is faster with friends, and later, trading dinos.

**Micro-transactions, all fair and compliant:**

| Type | Example | Rule (vault) |
|---|---|---|
| Soft currency | Coins from cleaning | Free and plentiful |
| Premium currency | Gems sold as developer products (repeat buys) | Show the price in Robux. Gems are only ever spent on visible items |
| Eggs | Each site has a Coin egg and a Gem egg (premium) | **Show every outcome's odds, adding up to 100%, before purchase.** Gate Gem eggs with `PolicyService` `ArePaidRandomItemsRestricted` and fail closed. The Coin egg path always works |
| Spin wheel | Free spin every hour (8 slices, all odds shown). Extra spins sold as a developer product | Paid spins are paid random items, so odds are shown and the same gate applies |
| Boosts | 2x Coins and 2x Luck, 15 min (developer products) | A luck boost changes the odds, so the boosted odds must be shown |
| Skins | Brush, hose and dino skins sold **directly** (not random) | No odds needed |
| Game passes (permanent) | Auto-Clean, Triple Hatch, Auto Hatch, +Pet slots, VIP museum wing | One-time purchases |
| Hero shop item | Starter Pack (Gems + Rare Egg + Brush skin), offered **once, after the first hatch**, never when the player joins | Cooldown on offers |

Sources: `11 LihFolk V2/49 Roblox Platform Features/Policy and Age Rules 2026.md`, `.../Regional Compliance - Paid Random Items and Country Rules.md`, `11 LihFolk V2/57 API and Concept Atlas/Paid Random Items.md`. The spin-wheel pattern is from Retention and Return Hooks §5. The receipt rule is in CLAUDE.md: grant and save the purchase before returning `PurchaseGranted`.

**Rules for young players:**
- The game must have a Minimal maturity label.
- Nothing may depend on chat.
- The UI uses icons first, with very little text.
- No fake timers and no pressure pop-ups.
- To appear in Roblox Kids, the owner needs ID verification and 2-step verification, plus either Plus/Premium or the per-game fee.

**Minimum playable version (to test before any full build):** one dig site, brush and hose, a Coin egg with 5 dinos and odds shown, a follower dino that boosts cleaning, a museum plot with 3 displays, and a free spin. The test is a new player hatching within 60 s and asking to play again. Paid items come only after the loop is proven fun.

## Confidence and risks

**Confidence: 8/10** that this is the best-positioned concept the data supports. Nobody can honestly say 9/10 or higher about a game's success. The remaining doubts are about fun and execution, and only a prototype answers them; more GitHub research would not.

- **Risk: copy speed.** Formula games get copied within weeks. Counter: ship small and fast, then update weekly with new sites and eggs.
- **Risk: Ballpit fades.** Cleaning could cool off. Counter: the dino, egg and museum layer stands on its own (Melt Ice for Dinos and Dig For Eggs show players respond to it).
- **Risk: thin dig data.** The dig and museum numbers are small samples. The CCU of the top games is observed data; whether the niche grows is an inference.
- **Risk: the mix is unproven.** No one has shipped this exact combination. That is the opportunity and also the risk.

**Status: withdrawn, see the correction at the top. No development has started.**

## Update 2026-12-04: supply check in Roblox search

The same check that withdrew Dino Dig (lesson M-002 in [[Agent Mistakes and Lessons]]) was run on every concept. Source: Roblox omni-search API, 4-5 keyword variants per concept, keeping only games whose names fit the theme. Player counts are live on 2026-12-04. Search returns about 40 results per query and favours bigger games, so game counts are lower limits and success rates are, if anything, too high.

| Theme | Games found | Players | Games with 500+ players | Games with <20 | Leader |
|---|---|---|---|---|---|
| Cleaning (any) | 82 | 45.7K | **17 (21%)** | 30 | Clean The Ballpit! 15.6K (34%) |
| Bakery / cooking | 41 | 47.7K | 6 (15%) | 24 | Build a Bakery 27.2K (57%) |
| Tiny / shrink | 50 | 10.6K | 7 (14%) | 29 | Tiny Snipers 2.8K |
| Melt / frozen | 56 | 29.5K | 6 (11%) | 37 | Melt & Steal an Egg 14.6K |
| Dinosaur / fossil | 59 | 14.4K | 5 (8%) | 34 | Melt Ice for Dinos 6.6K |
| **Cleaning + pets/eggs in the name** | 11 | 0.3K | **0** | 9 | Clean Carpets Tycoon 246 |

Read:
- **None of the remaining concepts is an empty niche.** Every combination already has copies, and the combos (cleaning with pets, dinosaur digging) show the "many tries, no players" pattern.
- **Cleaning is the only theme where many different games succeed** (17 games above 500 players, and the leader holds only a third). That makes it a working genre rather than one hit with followers. Bakery is mostly one game (57%).
- **A truly empty niche cannot be proven with data:** demand only shows up once someone has shipped a game. The data-backed choice is a working genre (cleaning) plus a setting nobody has done yet, with the egg, pet and spin stack built in from the start. A theme that is empty by itself is the riskier bet.
- **None of the concepts above is recommended as written.** The next step is to find unused cleaning settings and confirm with the user before any prototype.

## Update 2026-12-04: which cleaning settings are untouched

Source: Roblox omni-search on 2026-12-04, 14 queries for cleaning words (clean, wash, vacuum, mop, sweep, scrub, tidy), then one "clean the X" query for each of 24 candidate settings. Pass prices and descriptions come from the tracker DB.

**Supply:** at least **182 cleaning games** exist, with about 56.8K players combined. 119 of them have fewer than 30 players.

**Settings already used.** Winners have 500+ players:

| Status | Settings |
|---|---|
| Winners | Ballpit 15.6K, museum 6.0K, bugs 5.2K, moon 3.7K (also about 10 copies), stadium 2.4K, leaves 1.7K, superstore 1.4K, car wash, library, farm, painting, pool, popcorn, zombies, squishies |
| Copied with few players | ship, aquarium, backrooms, house, supermarket, carpets, kitchen, ark, junkyard, keyboard, plane, desert, glitter, zoo, reef, skyscraper, snow, mall, beach, school, slime, toy store, candy shop, dragon, ghosts, giant |

**Settings with no cleaning game found:** playground, bouncy castle, water park, theme park (only as one Ballpit map), birthday party, cereal, donut, volcano, castle, dog park, Christmas presents, chocolate, bricks.

**What winners share** (from their descriptions):
- Thousands of small, colourful physical objects to pick up.
- A tool, bag and sell loop with tool upgrades.
- Co-op in small servers (6-20 players).
- A finite "100% clean" goal, sometimes with a secret or story.
- A new map with each update.

**What winners lack:** an egg and pet loop. Ballpit has 3 passes (39, 99 and 240 R$), Stadium has 3, Bugs and Moon have 8 each, and none of their descriptions mentions eggs or pets. Since 100% clean is a finite goal, a collection loop is both the missing retention and the missing micro-transaction layer.

**Caution:** candy shop, slime, toy store, school and beach cleaning games all exist with 0-24 players. The setting alone does not carry a game; how satisfying it feels and how often it updates matter more. Settings with no attempts are untested, not proven.

### Recommended (needs approval): Clean the Party! (working title)

- **Premise:** a giant birthday party just ended, and confetti, sprinkles, candy, popped balloons and cake cover everything. Clean it to 100% before the next party starts.
- **Why this setting:**
  - No cleaning game uses it.
  - Kids everywhere recognise it.
  - It naturally produces thousands of colourful pieces, the trait every winner shares.
  - It contains the other untouched settings as future update maps: bouncy castle, playground, water park, theme park, and a Christmas party for the season.
- **The gap it fills:** cleaning reveals **Surprise Presents (eggs)** that hatch **Party Pets** (balloon dog, cake cat and so on). Pets follow the player, clean automatically and add multipliers. This gives the finite cleaning loop endless progression, plus Gems, a free hourly spin, tool and pet skins sold directly, and passes. The monetization rules are the same as in the Dino Dig section: odds shown before purchase, a `PolicyService` gate, a free coin path, and grant-and-save before `PurchaseGranted`.
- **Kid-safe:** Minimal maturity label, not a hangout, nothing depends on chat.
- **Confidence: 8/10 on the pick**:
  - Verified: the genre has many winners.
  - Verified: the setting has no cleaning game.
  - Observed from passes and descriptions: the monetization gap.
  - Unproven: whether this game will be satisfying and well made. A prototype must show it before any full build.
- **Risks:**
  - Performance: thousands of physical pieces. Handle pickups on each player's client and have the server check counts.
  - Copy speed: a new map every week is the defence.
  - Precedent: Clean the Candy Shop flopped. Execution is what decides it.
