---
title: Clean the Party - Design Checklist 2026-12
date: 2026-12-04
tags: [market-research, concepts, design, kids, monetization, checklist]
status: researched
---

# Clean the Party - Design Checklist 2026-12

This note collects everything the vault says a game like **Clean the Party!** needs, mapped onto this concept. It comes from [[New Niche Concepts 2026-12]] and is linked from [[Roblox - Market Intelligence Hub]]. It is a design checklist, not a build: **the concept is still waiting for approval.**

The source for each section is given as a backtick path. `LF/` means `11 LihFolk V2/`, which is read-only and so not linked. Notes outside it are linked directly.

## 1. Core loop (simulator anatomy)
Source: `LF/10 Game Design and Genres/Genre Playbook - Simulators.md` §2-3.

| Simulator part | Clean the Party! |
|---|---|
| Core action | Hold to vacuum or sweep confetti, sprinkles, candy and balloon scraps (thousands of small colourful pieces) |
| Capacity | Party Bag. It fills up, so the player walks to the Trash Truck to sell |
| Sell point | Trash Truck pad in every room. Keep walking under about a quarter of each run |
| Tool upgrades | Broom → Vacuum → Leaf Blower → Confetti Cannon-Vac → Robot Butler. Prices rise steeply |
| Capacity upgrades | Bag → Backpack → Trash Can → Dumpster |
| Zones (rooms) | Living Room → Kitchen and Cake → Backyard → Bouncy Castle → Playground → Water Park → Theme Park, one per update |
| Pets | **Surprise Presents** (eggs) in every room hatch **Party Pets** (balloon dog, cake cat, piñata llama). They follow the player, clean automatically and add multipliers |
| Rebirth | "Next Party": reset the room for a permanent cleaning multiplier and a new party theme colour |
| Boosts | 2x Coins, 2x Luck, Server Party Boost (everyone in the server benefits) |
| Return hooks | Daily gift, free hourly spin, quests, codes |

- **100% clean goal for each room** (every winning cleaning game has one). At 100%: confetti-cannon celebration, a badge, and the next room unlocks.
- **Story hook:** each room hides a secret, a "who threw this party?" thread (like Popcorn's secret ending).

## 2. First 5 minutes (tutorial)
Sources: [[Onboarding and First Session]] checklist, plus `LF/10 Game Design and Genres/Onboarding by Genre - The First Five Minutes.md`.

| Time | What happens | Vault rule |
|---|---|---|
| 0-5 s | Spawn holding a broom, facing a pile of glowing confetti. A big hand icon taps the pile | First action within 5 s |
| 5-20 s | Coins fly into the counter with a pop and a sound | First reward within 20 s |
| 20-60 s | The bag is full. An arrow shows the Trash Truck. Sell, then buy the Vacuum | Tutorial under 60 s, no text walls |
| 1-2 min | A Surprise Present appears in the mess, hatches (free, guaranteed common), and the pet starts cleaning | Celebration plus a visible next goal |
| 2-5 min | "Room 23% clean" bar, and the next-goal tracker says "Reach 50% to open the Kitchen" | Contextual hints. One timed hint if stuck |

- **No purchase prompts during onboarding.** Block game-triggered pop-ups for the first 180 s (`LF/10 .../Ethical Design and Player Trust.md` §6).
- Track a funnel: Joined → Loaded → FirstClean → FirstSell → FirstHatch → Room50% → Minute10 (`LF/11 .../Analytics and Funnels.md` §5).
- Minute 10 is the Creator Rewards daily engagement bar (`LF/57 API and Concept Atlas/Creator Rewards.md`).

## 3. Simple enough for young kids
Sources: `LF/49 Roblox Platform Features/Age Checks and Safety Features.md` §7 and §9, `.../Policy and Age Rules 2026.md` §2, and [[Adopt Me]] lessons.

- **Icons first.** Text is a single word at most, with big buttons. Hold or tap to clean (on mobile, a big clean button).
- **No failure state.** Nothing can be lost, the mess doesn't come back while playing, and there's no timer pressure (Adopt Me's low-stress, care-taking style of loop).
- **Every system is understood by looking:** a bag fill bar, a room % bar, and a glowing arrow to the next goal.
- **Fully playable without chat.** Quick-phrase wheel ("Thanks!", "Help!", "Nice!") and emotes. The server builds the messages from a fixed table.
- **Minimal maturity label.** No hangout or free-drawing features, so the game stays eligible for Roblox Kids (5-8) and Select (9-15). The owner needs ID verification, 2-step verification, and Plus/Premium or the per-game fee.
- **No external links or handles in the game.** Any player-written text, such as pet names, is filtered on the server.

## 4. Easy to play with friends
Sources: [[Social Features and Multiplayer Hooks]] checklist and server-size section, plus `LF/10 .../Social Design and Multiplayer Play.md`.

- **Co-op cleaning by default.** Everyone in the server cleans the same party, so friends make it faster (every winning cleaning game is 1-4+ co-op). Server size is **6-12** (Ballpit runs 6). Smaller servers feel safer for kids and are lighter on phones.
- **Invite and join friends in under 3 taps.** An Invite button on the HUD, plus a "Join friend" option.
- **A reason to interact every session:**
  - The **Giant Cake boss mess** needs 3+ players, or a pet team.
  - **Server Party Boost**: one purchase helps everyone, and the buyer is thanked in a server feed.
  - **Gifting** common pets to new players (the Grow a Garden pattern).
- **Global announcement** when someone hatches a Secret or Mythic pet. The server composes the message.
- **Weekly leaderboard** for most mess cleaned, reset every week.
- **Affordable private server** so friend groups can play together.
- **Trading comes later, not at launch.** It needs a dupe-safe build (`LF/04 Data and Persistence/Trading Systems Without Duplication.md`), a `PolicyService` check, and a trade window with no free-text notes.

## 5. Engagement and coming back
Sources: `LF/10 .../Retention and Return Hooks.md` §2 (hook families), [[Retention and Progression Systems]] checklist, and `LF/57 .../Daily Rewards.md`.

The game combines **4 hook families** so a returning player always finds something ready, without facing a wall of claim buttons:

| Family | Feature |
|---|---|
| Calendar | 7-day party gift calendar, with a forgiving streak (one missed day is allowed) |
| Timer | Free spin every hour (8 slices, all odds shown). Free gifts for time played |
| Goal | 3 daily quests that teach the loop, plus a next-goal chain with goals for the session, the week and the month |
| Collection | **Pet Index** for each room, a set bonus for completing a room's pets, and a party-hat badge per set |

Also on the list:
- **Rebirth** with a permanent perk.
- **Offline earnings** (pets keep cleaning), capped and previewed.
- **Codes.**
- **An 8-week update calendar.**

Timers use server time and save immediately, and the clock can be swapped out in tests (`Daily Rewards` key facts).

## 6. Micro-transactions (fair, repeatable, compliant)
Sources: `LF/11 Monetization Publishing and Live Ops/Pricing and Store Design.md` §3 and checklist, `LF/10 .../Ethical Design and Player Trust.md` §9, `LF/49 .../Regional Compliance - Paid Random Items and Country Rules.md`, and [[New Niche Concepts 2026-12]].

**Each category is a price ladder, with value per Robux rising at each step:**
- **Impulse buys under 100 R$:** Auto-Sell pass, Server Party Boost.
- **Core buys of 200-600 R$:** VIP, Triple Hatch, Auto Hatch, +Pet slots.
- **Premium buys of 800-1,500 R$:** an exclusive pet sold directly, and a big bundle.

**Things players can buy again (developer products):**
- **Gems** in 4 pack sizes.
- **Gem presents**, i.e. paid eggs. Odds are shown summing to 100%, and a `PolicyService` gate fails closed; the Coin presents always work.
- **Extra spins.** These are paid random items, so odds are shown and the gate applies.
- **2x Coins and 2x Luck for 15 minutes.** The boosted odds are shown.
- **Skip-the-wait.**

**Permanent purchases (game passes):**
- Auto-Clean.
- Auto-Sell.
- Triple Hatch.
- VIP.
- Bigger Bag.
- +Pet slots.

**Skins are sold directly, never at random:** vacuums, brooms, pet party hats and confetti trail colours.

**Starter Pack:** shown once per player, after the first 100% room (a win), and hidden once owned.

**Pop-up discipline:**
- Every offer the game triggers goes through one gate: none during onboarding or over another panel, at least 300 s between offers, and never on a fail screen (the game has none).
- The shop states are BUY, OWNED, ACTIVE, COMING SOON and UNAVAILABLE.
- Every price comes from `GetProductInfoAsync`.

**Receipts:** grant and save before returning `PurchaseGranted`, and never grant twice.

**The parent test:** every feature has to pass the ethical review checklist, which ends with "Would you explain it, as designed, to a parent?". No fake countdowns, no shaming button text, and no status that comes from spending alone.

## 7. Game feel ("juice")
Source: `LF/07 Lighting VFX and Audio/Game Feel and Juice.md` checklist.

- **Every pickup:** a tiny pop, a soft sound with slight pitch variation (rate-limited so mass pickups don't get loud), and the bag bar bumps.
- **Every sale:** coins fly into the counter and the number ticks up.
- **Hatch:** the present shakes, then bursts with confetti, then the reveal. Rarity is shown by colour and sound.
- **100% room:** a confetti cannon, a party horn and a short celebration, then the next goal appears.
- **Settings:** reduced motion and reduced flashing. Sounds and particles come from pools.
- **Mute test:** the game must still read clearly with the sound off.

## 8. Performance (thousands of pieces)
Source: `LF/12 Performance Testing and Debugging/Performance Fundamentals.md` §8.

- **Pieces are client-side visuals**, not server parts. The server keeps only a count for each room cell and checks pickup rate against tool and bag stats (the server validates everything).
- **One loop runs all pieces.** Pieces are pooled, not created and destroyed. Use `BulkMoveTo` for anchored pieces, and lower detail with distance.
- **Simple collisions, no shadows on small parts,** and streaming turned on (CLAUDE.md performance rules).
- **Load-test** with 12 players on low-end phones before launch (`LF/12 .../Load and Soak Testing Servers...`).

## 9. Updates (live ops)
Sources: [[Live Ops and Update Cadence]] checklist, plus `LF/11 .../Live Ops Events and Updates.md`.

- **8-week calendar:** a new room every week or two (Bouncy Castle, Playground, Water Park, Theme Park), each with a new present and pets, and one major update.
- **Friday or Saturday release slot,** with a countdown and Notify Me.
- **Seasonal party now:** a Christmas Party room with its own event currency (Snowflakes) and a limited pet.
- **Before every event:** a rollback plan and data backups. After every event: a metrics review.

## 10. Icon, thumbnail and title
Source: `LF/32 Case Studies of Top Roblox Games/Cross-Game Patterns - Thumbnails Icons and Titles That Get Clicks.md` checklist.

- **Title:** a fixed brand plus one slot that changes, e.g. `[🎂 NEW ROOM] Clean the Party!`, with a dated change log.
- **Icon:** a face (a shocked kid, or a Party Pet buried in confetti), readable at 50 px.
- **Thumbnails:** 2-5 from one template. The art matches the real first session. Seasonal art carries an expiry date.
- **Judge on QPTR and session time,** not impressions. Change one thing at a time, then measure.

## Open questions before the prototype
1. Sell trip or straight to currency? The vault says choose deliberately. The **recommendation is a sell trip**: it creates the rhythm and the natural Auto-Sell pass.
2. Should the mess come back over time so rooms can be replayed, or should rooms rely on rebirth only?
3. Will the Christmas room make launch, or launch as the first update?

**Prototype success test:** a new player cleans within 5 s, hatches within 2 min, reaches a 100% room within about 10 min, and wants another go. Real playtests with kids decide the rest.

## Polish review 2026-12-04 (5 / 10 / 15-year-old pass)
The review checked §2, §3, §7 and the mute test against a Studio playtest. Each finding was fixed and checked again in a playtest.

| Viewer | Finding | Fix | Verified |
|---|---|---|---|
| 5-year-old | The first action was explained only in text | A drawn gold chevron and a pulsing ring over the nearest confetti, then over the truck and the present (an emoji hand doesn't render in FredokaOne) | Exists and enabled in play; the capture tools don't show BillboardGuis |
| 5-year-old | "Follow the arrow" pointed to a beam that was nearly invisible (sparkle texture) | Solid gold-to-orange ribbon, widening toward the goal | Screenshot |
| 10-year-old | Hatch had no build-up (§7 says shake, then burst, then reveal) | "?" card shakes, flips, then the rarity card bounces in, with sparkles; cannon confetti for Legendary and above | Video |
| 10-year-old | Coins flew from the wrong place (UI scale) | Positions divided by the root UIScale | Code fix; seen in video |
| Teen | "+2 coins!!!!" read as spam | Combo shows "xN" from a streak of 3, and the popup grows and shifts colour | Code |
| Teen | Big banner text overlapped the tutorial banner; the stroke stayed behind after fade | Moved; the fade covers the strokes | Video |
| All | Mute test | Every sound has a matching popup, coin fly, confetti, toast or big text | Code review |

**Rating (developer, not a playtest): about 7.5 to 8 out of 10 for the first 10 s.** A player cleans within about 3 s, gets coins at once, fills the bag in about 4 s, and is guided to the truck.

Still open:
- Real playtests with kids.
- Audio listened to in context.
- ~~An 8-button left menu is busy for a 5-year-old~~ Fixed 2026-12-04: progressive menu. Only Store + ⚙️ show at first; Upgrades unlocks at step 2, Pets at 3, the rest at 4, each with a bounce and toast. Verified in a Studio playtest.
- ~~Red notification dots pull attention during the tutorial~~ Fixed: hidden until the tutorial is done. Verified.
- The time label overlaps the world room sign.
