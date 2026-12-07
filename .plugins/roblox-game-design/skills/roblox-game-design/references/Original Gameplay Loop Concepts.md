---
title: Original Gameplay Loop Concepts
date: 2026-12-07
tags: [game-design, core-loop, concepts, replayability, roblox-dev-intel]
status: researched
---

# Original Gameplay Loop Concepts

A library of Roblox loop archetypes with every slot filled: core, session and meta loops, hook, replay source, social reason and monetization fit. It also indexes every concept already in the vault and adds five new original concepts built from these archetypes.

Archetypes are genre patterns. Building in a genre is fine; recreating a specific game is not. Each new concept needs its niche checked with `rmi.py niches` before it is chosen, so every concept here is a *Hypothesis* until then.

Use it with:

- [[Hooks Retention and Replayability Master Guide]] for the rules;
- [[Core Gameplay Loops]] for depth;
- [[Game Pass Market Analysis 2026-12]] for monetization data.

## 1. How to use

1. **Pick an archetype** (§2) that fits the audience and the build size you can manage.
2. **Fill every slot:** core loop (30 s), session goal, meta goal, 10-second hook, first reward within a minute, replay source, social reason, and products in the loop.
3. **Change one or two things:** theme, a new mechanic or a social twist. Keep the familiar core (Source: [[YT - They Built 99 Nights in 3 Months (Made on Roblox)]]).
4. **Check the niche** with `rmi.py niches` and `rmi.py compare` ([[Roblox - Market Intelligence Hub]]).
5. **Prototype in graybox** and run the silent playtest ([[Game Development Workflow Master Guide]]).

## 2. Archetypes

Example games are observed in [[Top Games Analysis 2026-12]]. The common pass types come from [[Game Pass Market Analysis 2026-12]].

| Archetype | Core (30 s) | Session goal | Meta | Hook | Replay source | Social reason | Monetization fit | Build size | Examples |
|---|---|---|---|---|---|---|---|---|---|
| Collect → sell → upgrade | Gather, fill capacity, cash in | Next tool or zone | Rebirths, pets, rooms | Numbers go up fast | Collection, prestige | Show-off, trading | Multipliers, storage, auto, currency packs, boosts | Small to medium | [[Pet Simulator 99]], Clean the Party |
| Steal and defend | Grab from others' bases, run home | Upgrade your base | Rarer items | Loss and revenge | Rivalry | Raids and alliances | Speed, gear, luck, admin-style powers. Watch fairness | Small to medium | [[Steal An Egg]], [[Steal a Brainrot]] |
| Survive the night (co-op) | Gather by day, defend by night | Survive one more night | Classes, camp upgrades | "How far can we get" | Escalation, random events | Co-op is required | Classes, revives, cosmetics | Medium | [[99 Nights in the Forest]] |
| Roll for rarity | Roll, reveal, equip | A rarer roll | Rarity ladder, crafting | "How rare can you go" | Pure chance plus collection | Show-off | Luck boosts (odds shown), auto-roll, storage | Small core | [[Sols RNG]] |
| Grow and restock | Plant, wait, harvest, sell | Rarer seeds | Garden expansion | Things grow while you're away | Timed restocks | Visiting gardens | Speed and growth boosts, restock skips, storage | Small | [[Grow a Garden]] |
| Round-based social | A 2–5 minute round with roles | Win a round | Cosmetics, ranks | Instant rounds with friends | Role variety | It is the game | Cosmetics, emotes, private servers | Small core | [[Murder Mystery 2]] |
| Waves and towers | Place units, survive the wave | Clear a map | Unit collection, worlds | Big waves, big power | Unit combinations | Co-op maps, trading | Summons (odds shown), speed, slots | Large | Anime Crusaders X |
| Course or obby | Run, jump, reach a checkpoint | Finish the stage | Stage count, times | Easy start, visible next goal | Mastery, times | Racing friends | Skips (gently priced), trails, gear | Small | Obby genre |
| Catch with variations | Cast, wait, catch, sell | A rarer catch | Huge variant collections | Every catch could be rare | Variants and mutations | Fishing together | Luck, storage, faster catching | Medium | [[Fish It]] |
| Duel arena | Short first-to-N fights | Win a match | Ranks, skins | Fast skill rounds | Mastery | Squads, ranked | Cosmetics only (never sell power) | Medium | [[Rivals]] |
| Roleplay sandbox | Free play in a shared world | Self-set | Houses, cars | No goal required | Endless | Roleplay is the game | Houses, vehicles, VIP, music | Large | [[Brookhaven RP]] |

## 3. Concepts already in the vault

Each concept is kept in its own note. This table only maps them to archetypes:

| Concept | Archetype | Note |
|---|---|---|
| Launch Lab | Physics, distance and collect (a collect variant) | [[Game Concepts and Opportunity Scores 2026-12]] |
| Stormchasers | Co-op adventure (close to survive the night) | same |
| Wobble Cup | Round-based social (ragdoll sports) | same |
| Topple Defense | Waves and towers (physics) | same |
| Crash Course Derby | Round-based arena plus building | same |
| Mine Mech | Collect → sell → upgrade | same |
| Kaiju Keeper | Raise, then destroy (collect variant) | same |
| Lighthouse Keepers | Survive the night (co-op) | same |
| Ragdoll Courier | Course or obby (physics delivery) | same |
| Odd One Out | Round-based social (quiz) | same |
| Tabletop Arcade | Hub of short matches | same |
| Escape Together | Co-op puzzle rooms | same |
| Dino Dig Clean-Up, Clean & Hatch, Tiny Cleaners, Frozen Pet Rescue | Collect → sell → upgrade (cleaning or rescue plus hatch) | [[New Niche Concepts 2026-12]] |
| Pet Bakery | Collect plus tycoon | same |
| Clean the Party | Collect → sell → upgrade (the cleaning incremental now in development) | [[Clean the Party - Research to Design Brief]] |

## 4. New original concepts

Each one is a *Hypothesis*: no niche check, no prototype.

### Tide Pool Keepers

- **Premise:** collect sea creatures from rock pools before the tide comes back, and show them in your aquarium.
- **Loops:**
  - Core: flip rocks, scoop creatures and bag them during a 3-minute low tide.
  - Session: fill aquarium tanks and complete sets.
  - Meta: rare night tides and a museum wall.
- **Hook:** the tide visibly rushes in, so every pool is a race.
- **First reward:** a crab in the first 20 seconds.
- **Replay:** tide timing and creature variants. **Social:** shared beaches and a "visit my aquarium" mode.
- **Monetization in the loop:**
  - Products: extra tide time, bait boosts (luck with odds shown).
  - Passes: bigger bucket, aquarium slots.
- **Build size:** medium.
- **Risk:** close to the catch archetype, so the tide timer has to feel different from fishing.

### Haunted Hotel Housekeeping

- **Premise:** a co-op night shift cleaning hotel rooms while a mischievous ghost undoes your work.
- **Loops:**
  - Core: clean a room before the ghost arrives, then hide or distract it.
  - Session: survive the shift and earn a star rating.
  - Meta: unlock floors, tools and staff perks.
- **Hook:** cozy cleaning that turns into a jump of tension when the lights flicker.
- **First reward:** the first clean room gives an instant star and coins.
- **Replay:** random room layouts and ghost behaviours (procedural layouts keep tuning cheap, per the 99 Nights note). **Social:** roles (cleaner, lookout, distractor).
- **Monetization in the loop:** products for revives and a flashlight battery; passes for cosmetic uniforms and a bigger cart.
- **Build size:** medium.
- **Risk:** horror for young players has to stay light. Check the content questionnaire. It also shares a theme with Clean the Party, so it could be a night event there instead of its own game.

### Gnome Heist

- **Premise:** sneak into other players' gardens to steal their gnomes, then defend your own with sprinklers and traps.
- **Loops:**
  - Core: sneak, grab, run home.
  - Session: upgrade your garden's defences.
  - Meta: rarer gnomes and garden themes.
- **Hook:** the first steal comes from a sleeping neighbour's garden.
- **First reward:** a free starter gnome that earns coins.
- **Replay:** rivalry and changing defences. **Social:** revenge raids and teaming up.
- **Monetization in the loop:** products for trap packs and speed boosts; passes for garden slots and a VIP gnome stand. No pay-to-win: traps also earnable.
- **Build size:** small to medium.
- **Risk:** steal loops are fading in [[Top Games Analysis 2026-12]] (Steal a Brainrot −68% over 21 days), so the kid-friendly garden theme has to carry it.

### Night Market Stalls

- **Premise:** run a food stall in a shared night market, cook orders for players and NPCs, then expand into a block of stalls.
- **Loops:**
  - Core: take an order, cook it in quick steps, serve.
  - Session: upgrade the stall and the menu.
  - Meta: neighbourhood rank and festival nights.
- **Hook:** the market is full of other players' stalls.
- **First reward:** the first served order and a tip.
- **Replay:** menus and festival events. **Social:** other players are both customers and rivals, and stall-block co-ops.
- **Monetization in the loop:** products for ingredient packs and a festival boost; passes for an extra stove and VIP decorations.
- **Build size:** medium.
- **Risk:** cooking-order games are common, so the shared-market social layer must be the difference.

### Cloud Shepherds

- **Premise:** herd fluffy cloud sheep across sky islands and shear their weather wool (rain, snow, sun) to craft weather for your island.
- **Loops:**
  - Core: whistle the herd through gates and shear.
  - Session: craft a weather and grow the island.
  - Meta: rare sheep breeds and new sky islands.
- **Hook:** the first whistle sends the flock bouncing after you.
- **First reward:** a sunny day that makes your island grow in front of you.
- **Replay:** herding mastery and rare breeds. **Social:** combine weathers with friends for rare effects.
- **Monetization in the loop:** products for wool boosts and a breed lure (odds shown); passes for an extra herd and a faster dog.
- **Build size:** medium.
- **Risk:** herding controls on a phone need early testing.

## 5. Slot checklist (copy into a concept)

- [ ] Core loop in one sentence, 30 seconds or less.
- [ ] Session goal and meta goal.
- [ ] Hook within 10 seconds; first reward within a minute.
- [ ] Replay source and social reason.
- [ ] Repeatable developer products in the loop, and passes for permanent perks.
- [ ] Niche checked with observed numbers.
- [ ] Original: no names, characters, art, levels or look taken from a specific game.

Links: [[Roblox Development Intelligence - Master Index]] · [[Hooks Retention and Replayability Master Guide]] · [[Game Design MOC]] · [[00 Home]]
