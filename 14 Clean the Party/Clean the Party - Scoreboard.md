---
title: Clean the Party - Scoreboard
date: 2026-12-05
tags: [clean-the-party, scoreboard]
status: untested
---

First scoring of Clean the Party! with the [[Roblox Quality Standard]], on 2026-12-05. Result: **overall 5/10; the no-slop gate fails.** No category reaches 6, and Audio is pending because the sounds were never heard in context.

Evidence used:
- a fresh Studio playtest: first view, Store and Room 8 screenshots in the project's `screenshots/2026-12-05/score_*.jpg`, plus the server console;
- earlier playtest records in the project log `CLEAN_THE_PARTY_MISTAKE_LOG.md`;
- a side-by-side of the game's icon and thumbnail against the Grow a Garden and Pet Simulator 99 thumbnails in `13 Market Research/Screenshots/`.

The benchmark images are marketing art, not gameplay. They support comparing marketing art only, so no in-game category could go above 7.

## Project scoreboard

| Category | Previous | Current | Evidence label | Evidence | Benchmark compared |
|---|---|---|---|---|---|
| Gameplay | — | 5 | Tested (pacing) · Hypothesis (fun) | Bot run CTP-053: one bag cycle (clean, walk, sell) takes 10–14 s and moves the room about 9%; a solo Room 1 clear takes about 115 s. The collect, sell, upgrade loop is standard. Fun is capped at 6 without real players | None side by side |
| Visuals | — | 5 | Tested | `score_first_view.jpg`: varied trash, a cake and a truck, but big blank cream walls, no ceiling, and an all-black avatar with a grey faceless head. `score_room8_neon_disco.jpg`: a stronger identity (neon bar, light-up floor) but large dark empty areas. Soft models (truck, cake) and bevelled ones (sofa, kitchen, cupcakes, trash) are still mixed | Grow a Garden thumbnail (marketing art): every surface dressed, one hero object |
| UI/UX | — | 5 | Tested | `score_first_view.jpg`: one clear tutorial step with an arrow and a beam, a readable HUD, a 2-button menu, no shop pop-up on join. `score_store.jpg`: the bottom buttons of all three item cards are cut off at the panel edge; the Broom card text wraps; the panel is small on a wide screen | None side by side |
| Audio | — | pending | Pending | 14 library sounds load (`SOUNDS.md`), and each has a visual counterpart. Never listened to in context; no mute test | — |
| Progression | — | 5 | Observed · Tested (parts) | 10 rooms with rising unlock costs (the Room 8 sign reads "next Arcade 150M"), tools, backpack, pets, spin wheel, daily reward, quests. Tested earlier: Store, pet inventory, wheel and daily reward (CTP-054, CTP-060). Pacing after Room 1 was not measured. Retention is capped at 6 and there is no data | None |
| Performance | — | 5 | Observed | 3,306 workspace parts; 760–1,860 parts drawn per room with culling (P-008); triangle budgets with a build-time `[budget]` check (CTP-056); StreamingEnabled is on. 240 FPS, but on the dev PC only. No phone, Device Simulator or MicroProfiler run | — |
| Technical quality | — | 5 | Tested (audits) · Pending (save, multiplayer) | The server validates every action. Upright audit: 39 models, 0 bad. Mess audit: 0 overlaps (both earlier on 2026-12-05). Saving was never verified: Studio API access is off, so the game falls back to an in-memory store. Never tested with 2+ players. Products and passes have id 0, so ProcessReceipt is untested. Console at spawn: `rbxassetid://203785492` asset type mismatch, 3 times | — |
| Originality | — | 5 | Hypothesis | A party-cleaning theme with 10 themed rooms and a trash-truck sell point, on the standard simulator loop. Existing cleaning games were not checked | None |
| Overall polish | — | 5 | Tested | Visible defects in the first 30 s: blank walls, cut-off Store buttons, the black avatar. The store-page art scores 3–4 (below) | Grow a Garden and Pet Simulator 99 thumbnails |

The overall 5 is not an average: the weakest categories set it, and Audio is still pending.

## Feature scores (7-category rubric)

Columns: Functionality, Visual quality, User experience, Performance, Reliability, Consistency, Professional presentation. "p" means pending (no evidence).

| Feature | Func | Visual | UX | Perf | Rel | Cons | Pres | Evidence |
|---|---|---|---|---|---|---|---|---|
| Tutorial, first 10 s | 6 | 6 | 6 | n/a | p | 6 | 6 | Step 1 of 5 seen today. Steps 2–5 not re-run. No real new player |
| Clean, bag, sell loop | 6 | 5 | 5 | 6 | p | 6 | p | CTP-053 bot run. Sounds unheard. Two players competing for the same trash untested |
| Store and upgrades | 6 | 5 | 4 | n/a | p | 6 | 4 | `score_store.jpg`: opens, with a hero card and tabs. Buttons cut off, text wraps. Buying not re-run today |
| Rooms (1 and 8 seen) | 6 | 5 | 5 | 5 | p | 5 | 5 | Rooms 2–7, 9 and 10 not seen in this pass |
| Pets, wheel, daily reward | 6 | 6 | 6 | p | p | 6 | 6 | Tested earlier on 2026-12-05 (CTP-054, CTP-060). Phone layout untested |
| Store-page icon | n/a | 4 | n/a | n/a | n/a | 4 | 4 | Side by side: one large subject (good), but a washed-out background and flat lighting |
| Store-page thumbnail | n/a | 3 | n/a | n/a | n/a | 3 | 3 | Side by side: no action, no big number or title, a flat sand background, and the old bevelled truck |
| Robux products and passes | 1 | p | p | n/a | p | p | p | Every id is 0, so the Gems and Deals tabs are hidden |
| Hatch: the present opens (2026-12-06) | 6 | 6 | 6 | p | p | 6 | 6 | Tested: recordings of a single Rare, a triple gem with a Legendary ball pet, and an A06 triple with a Secret; HUD hidden during it and restored after. A tap 0.27 s into the opening skipped to the cards; a tap 1.2 s after the cards closed them (in-game sampler log). Real purchases (stand prompt, Open 1): coins 1000→850 and the pet saved and equipped, with Reduced Motion on (no drop or shake, card at 0.77 s) and off (cards at 2.1 s); a step-1 player now gets the Pets button after the reveal (CTP-089). Not tested: phone frame rate. Sound beats wired, unheard |
| Studs on every block (2026-12-06) | 6 | 6 | n/a | p | p | 6 | 6 | Tested: 16,021 textures; no plain part 0.3 studs or wider except neon, glass and see-through by design; captures of Rooms 1–2. Not tested: low-end phone cost, streaming back in |

No feature is "done": every category needs evidence and a 6 or higher.

## No-slop gate (whole game): FAIL

| # | Question | Answer | Evidence |
|---|---|---|---|
| 1 | Clear purpose in the core loop | Yes | Clean, sell, upgrade, unlock the next party |
| 2 | Feedback on every action | Unverified | Visuals and numbers seen; sounds never heard in context |
| 3 | Belongs to the style | No | Soft and bevelled models are mixed; the avatar is all black; the promo art shows the old truck |
| 4 | Understood in 10 s | Unverified | The tutorial card and arrow read clearly to me, but no real new player has tried it |
| 5 | Low-end phone within budget | Unverified | Budgets exist; no device run |
| 6 | Fair | Yes | No shop pop-up on join (offers wait until 180 s / 300 s); no paid random items live |
| 7 | Playtested with evidence | Yes | `score_*.jpg`, console log |
| 8 | A benchmark fan would call it well made | No | Next to Grow a Garden's fully dressed scenes, the blank walls, open-box rooms, cut-off buttons and plain thumbnail read as unfinished |

## Status

- **Completed and verified:**
  - core loop (bot pacing, Room 1);
  - tutorial step 1;
  - Store opening and hero card;
  - pet inventory, spin wheel and daily reward on desktop;
  - upright and mess audits;
  - the soft truck and cake are in the game.
- **Completed but untested:**
  - saving (Studio API access is off);
  - multiplayer (never with 2+ clients);
  - phone layout;
  - sounds in context;
  - tutorial steps 2–5 (in this pass);
  - pacing in rooms 2–10.
- **Partially implemented:**
  - soft restyle: 2 of 12 models are in the game; the other 10 wait for a manual import;
  - Robux products and passes: every id is 0;
  - store-page art: old Workbench renders.
- **Known bugs:**
  - Store item-card buttons cut off at the panel edge (Confirmed, CTP-061);
  - Broom card text wraps (Confirmed);
  - `rbxassetid://203785492` "Asset type does not match" 3 times at spawn (Probable: the tester's own avatar items re-applied by `ApplyDescription`; the id is not in src);
  - the avatar renders all black with a grey faceless head (Observed; cause unconfirmed, possibly the tester's outfit).
- **Next priorities (one change at a time, then measure):**
  1. Fix the Store card clipping, and add a client probe that flags any GUI element outside its clipping parent.
  2. A new thumbnail and icon: show the action and one big number on a saturated background, with the soft truck. Then compare side by side again (CTP-062).
  3. Room 1 first impression: dress the blank walls and close the open box (a ceiling or a light rig), then re-capture the first view.
  4. Import the 10 soft models (a user step) so one style holds.
  5. Close the evidence gaps: a 2-client test, a save test with API access on, a Device Simulator phone pass, listening to the sounds in context, one real new player.

## Re-score: monetization and phone pass (2026-12-05, evening)

Scored by the session that owns the server, the Robux store and the Shop Room. The UI, world, pets and audio session re-scores Visuals, UI/UX on desktop and Audio after its voxel pass. Those rows are unchanged here. **Overall: still 5/10, and the gate still fails.** The weakest categories set the score, no category has a side-by-side gameplay benchmark (cap 7), and fun and retention have no real players (cap 6).

| Category | Previous | Current | Evidence label | Evidence |
|---|---|---|---|---|
| Technical quality | 5 | 6 | Tested · Pending (real save, multiplayer) | Real `ProcessReceipt` run on made-up receipts through a Studio-only hook: all 10 products grant once, a repeated PurchaseId grants nothing, all 7 passes apply. Every save now checks that the data is storable by a DataStore: a granted receipt saved with 0 warnings. Console: only the engine's avatar-rule lines and `203785492`. Real DataStore (Studio API access off) and 2+ players still untested |
| UI/UX | 5 | 5 | Tested (Device Simulator, iPhone 17 Pro 750x381 and Galaxy A06 705x338) | Fixed and seen: the Shop Room's Back button sat under Roblox's top bar on every device. It now sits below it; arrows flank the item card; screenshots on both phones and desktop. Open, all measured in Play: Roblox's jump button covers CLEAN and SELL on both phones (jump 655,233 70x70 over CLEAN 658,196 82x82). The Store panel is cut off by 17 px on the A06. Store hero text is 8 px on the iPhone. The gem + button is 20x20 px. Sent to the UI session |
| Performance | 5 | 5 | Observed | Device Simulator checks layout, not speed. No MicroProfiler or real-phone run |
| Progression | 5 | 5 | Simulated (model calibrated on one bot run) | `tools/pacing_sim.py`, solo, no pets, rebirths or boosts. Saving for rooms first reaches room 2 at 4 min, room 4 at 23 min, room 6 at 81 min, room 8 at 4.6 h and room 10 at 19 h. Buying the cheapest upgrade first doubles the early times (room 2 at 9 min), because in the model every room's mess runs out each party: tools and bags past the first ones add no coins solo. Not measured with players |
| Gameplay, Progression, Originality, Visuals, Audio, Overall polish | — | unchanged | — | No new evidence in this pass |

| Feature | Func | Visual | UX | Perf | Rel | Cons | Pres | Evidence |
|---|---|---|---|---|---|---|---|---|
| Robux products and passes (was 1) | 6 | 6 | 5 | n/a | 6 | 6 | 5 | 10 products and 7 passes live with icons (`ROBUX_PRODUCTS.md`). Grants tested through the real handler, not the real purchase dialog. Live prices read per player, so the strike and "-50%" stay true. Phone: Store hero text too small |
| Shop Room (camera space) | 6 | 6 | 6 | p | p | 6 | 6 | Desktop, iPhone and A06 screenshots after the layout fix. Gems & Perks opens the Store and returns the camera to the player |

Gate changes: Q5 (low-end phone) goes from Unverified to **Partial**: layouts checked on two simulated phones, and one high issue (the jump button over CLEAN) is open. Q6 (fair) stays **Yes**: the starter price window runs 24 h from first sight and is saved, the struck price is the real regular price, offers wait 180 s/300 s with a cooldown, and paid random items are hidden for players whose policy restricts them.

**Phone re-check (later the same evening).**

The UI session fixed the four phone issues. This session re-checked them independently with `tools/audit_touch.luau` on the HUD and the Store, on the iPhone 17 Pro and the Galaxy A06, both in Play. Screenshots: Recheck_iPhone_HUD, Recheck_iPhone_Store, Recheck_A06_HUD, Recheck_A06_Store.

Results:
- Roblox's top-bar buttons: 0 overlaps.
- Jump button: 0 overlaps. CLEAN and SELL now sit left of it.
- Off-screen: 0. The Store spans 92 to 332 px on the A06's 338 px screen.
- Text under 10 px: 0.

UI/UX on phones goes **5 → 6** (Tested in the simulator). What remains: the Store tabs are 20 px tall, the gem Buy buttons 24 px, the Store close button 33 px and SELL 30 px, all under Roblox's suggested ~44 px. A real phone in hand is untested.

Gate Q5 stays **Partial**. Its high issue is closed, but no real low-end phone was run and the frame rate was not measured. Overall stays **5**: the other weak categories (Gameplay, Retention, Originality and Performance) have no new evidence.

**Tap targets re-checked (second re-check, A06, in Play).**

The UI session added TapArea children to the small buttons. On the HUD and the Store, audit_touch now reports 0 for top bar, jump, screen and small; the HUD also reports 0 tiny. The Store tabs are now 64x38 px and Close is 50x50. Next to each other, the tabs' tap areas touch edge to edge with at most 1 px of overlap, so no tab takes another tab's tap. Screenshot: Recheck2_A06_Store. Console: no script errors, only the known lines (Studio API access off, the avatar rules, `203785492`).

Performance note, from the same run: 309 parts under 4 studs still cast shadows. Most are cake tiers (101), the kitchen (23) and the trucks (15 in each room). Sent to the world session.

What would move the overall score: one save test with Studio API access on; a 2-player test; the first real players' day-1 retention and session length after publishing; the sounds heard in context. Studio alone cannot reach 8, because the caps need real players and gameplay benchmarks.

## Re-score: voxel pass, world, UI and audio (2026-12-05, late evening)

Scored by the session that owns the UI, world, pets and audio. **Overall: still 5/10** (the other weak categories set it). No category can pass 7 without a side-by-side gameplay benchmark of a named hit at the same framing, and the vault has none yet (the market screenshots are marketing art).

| Category | Previous | Current | Evidence label | Evidence |
|---|---|---|---|---|
| Visuals | 5 | 7 | Tested (screenshots in Play) | Voxel style everywhere: Map round parts 0 and sphere meshes 0 (Play probe); pets voxelized at a 0.2-stud grid, with golden pets in two-tone gold. All 10 rooms walked with a pinned camera. The gaps found were fixed and seen again: Room 4 had only its four towers, and now has the bouncy castle body (walk-through, MoveTo crossed it in 3.6 s); Rooms 5–7 had an empty half by the next door, and now have small themed sets; the corridor walls were plain white, and now use the next room's colour and bricks. Side by side against the user's reference screenshots earlier the same day. Not 8: no named-hit benchmark at the same framing |
| UI/UX | 6 (phones) | 7 | Tested (Device Simulator, iPhone 17 Pro and Galaxy A06, Play) | All of the phone session's issues are closed: jump-button overlap 0, the Store fits, the hero text is readable, the menu moves clear of the thumbstick circle. Every small target has a TapArea: tabs 64x38, grid Buy 104x45, hero Buy 102x48, Close 50x51, + and SKIP 46x46. A tap just above a tab switches tabs (seen). Independent re-check by the other session: 0 issues. Open: the tutorial card slightly overlaps the multiplier text on the A06; no real phone in hand |
| Audio | 5 | 6 | Observed (probes; not heard) | Background music added: 4 APM tracks (Roblox-licensed), shuffled, at volume 0.18 in a Music group, with 2 s fades and a dip under the big stingers. Probe: a track loaded, 131 s, playing at 0.18; mute via the Setting remote → 0.000 (still playing) → back to 0.18 on unmute. All 4 ids fetch successfully. Mute test: every SFX has a visual counterpart. Stays at 6 until someone listens in context |
| Performance | 5 | 5 | Tested (one probe) | Small parts under 4 studs no longer cast shadows: 3,082 small map parts, 0 with shadows (Play probe; was 309). No MicroProfiler or real-phone frame rate yet, so the score is unchanged |

Gate: Q2 (feedback on every action) gains music ducking and click and bounce feedback on every TapArea; Q3 (looks like it belongs) is **Yes** for the world, with the voxel rules now in `ART_DIRECTION.md`.

## Re-score: full playthrough, fixes and ages 5/10/16 (2026-12-06)

A full playthrough as a new player with no passes (tutorial, clean, sell, buy, rooms, hatch, equip, wheel, daily, quests, level tasks, rebirth, buy then leave then rejoin, exploit fuzz), then again with every pass. Thirteen findings were fixed and checked in play, one more was improved, and one regression of my own was caught and fixed: project log CTP-076 to CTP-084. The two serious ones: one tap on "Next Party!" wiped 1.3M coins (now a confirm card with a tap guard), and the first free spin paid 20-40 bags to a player who had earned 83 coins (now three bags at the current room and bag size). Phone recheck on the Galaxy A06 with `audit_touch.luau`: topbar 0, jump 0, screen 0, cover 0, stick 0, tiny 0; 35/35 scripts in Studio match the local files.

| Category | Before fixes (with today's findings) | Current | Evidence label | Evidence |
|---|---|---|---|---|
| Gameplay | 5 | 6 | Tested (full loop) · Hypothesis (fun, capped at 6) | Every system played end to end without a blocker after the fixes; better pets now swap in when slots are full (Dump probes) |
| Progression | 4 | 5 | Tested (systems) · Simulated (pacing) | Wheel prize priced against upgrades (72/360/144 coins in Room 1); rebirth confirm tested; still no real pacing data past Room 1 |
| UI/UX | 6 | 7 | Tested (desktop, A06) | Panels open at the top and Daily scrolls to what is claimable; "0% clean" replaced by your own count; tutorial title, wheel note and dot icons fixed. Open: AUTO switch 14 px tall; Starter Pack card text about 10 px on the A06 |
| Overall polish | 5 | 6 | Tested | Captures fix_01 to fix_05 and a06_* (project `CLEAN_THE_PARTY_MISTAKE_LOG.md`); no game-code console errors |
| Visuals, Audio, Performance, Technical quality, Originality | 7, 6, 5, 6, 5 | unchanged | — | No new evidence; real DataStore saving, 2+ players and real-phone frame rate still untested |

Category average: 5.4 before the fixes, 5.8 now (not rounded up). Overall stays **5**: three categories are at 5, and the gate still has Q4 (understood in 10 s by a real new player), Q5 (low-end phone speed) and Q8 (a benchmark fan's view) unverified.

Ages (my walkthroughs, not real players; fun capped at 6): age 5 **6** (bright, simple, pets and the wheel; can't read the quest and level panels; the one-tap rebirth wipe was the big danger and is fixed), age 10 **5** (the familiar simulator loop works, but there is no trading, codes or leaderboard and the long room grind is solo), age 16 **4** (honest prices and no pop-ups, but a standard clean-and-sell loop with no skill or competition).

## Re-score: purchase safety (2026-12-07)

The P1 items of [[Clean the Party - Research-Backed Improvements]] were applied (project commit 294d171, project log CTP-091). All tests ran through the real handler in Studio play, on the in-memory store, because Studio API access is off:

- A purchase still being saved is locked, so an overlapping call answered "retry" at 0.0 s.
- A failed save no longer rolls the whole save back: coins earned during the save stayed at 4242, and the grant was kept and confirmed once on Roblox's next call.
- Server Party effects run once (600 s, not 1200).
- A grant survives a rejoin, and a purchase arriving during the leave save was granted once in the next session.
- An unknown product and an absent player both answered "retry".
- Prices come from `GetProductInfoAsync`: 27 / 117 / 225 / 450 R$, and the Starter 144 → 72 R$.
- A real Studio test-purchase dialog granted once.

| Category | Previous | Current | Evidence label | Evidence |
|---|---|---|---|---|
| Technical quality | 6 | 6 | Tested (purchase paths, in-memory store) · Pending (real save, multiplayer) | Purchase concurrency and failure paths are now tested, but the reasons it was held at 6 remain: no real DataStore save and no 2+ player test |
| Robux products and passes (feature row) | Reliability 6 | Reliability 6 | Tested · Pending (real DataStore) | It reaches 7 only once a real save confirms a grant and its receipt. Monetization stays capped at 6 without real players |

No category moves; the overall stays **5**, and the 100-point total stays 57.5.

## Re-score: whole-game playtest, timed offers and ages 5/10/16 (2026-12-07, evening)

The user asked for a playtest of the whole game: every area polished with nothing oddly placed, a tested Auto Clean pass, well-timed pass pop-ups, and answers as a 5-, 10- and 16-year-old. The fixes are in project log CTP-093 to CTP-111, and the full results are in the project's `PLAYTEST_2026-12-07.md`.

- **World:** a new placement audit (`tools/audit_props.luau`) ended at float, wall, sunk, blend and path 0 in all 10 rooms (3,386 parts), with one clash that is by design. It fixed:
  - ropes into open sky, with a ceiling beam in every room;
  - the voxel cubes that had been a pinata, a beach ball and mirror balls;
  - floating racing sims;
  - the bare south halves of Rooms 3–6;
  - the orange broom on its orange stand;
  - 7 more floaters;
  - sand in the floor's colour;
  - white stands on the white kitchen floor.
- **Offers:**
  - an AUTO button with its price beside CLEAN;
  - an Auto Clean offer at a sale after 120 pieces cleaned by hand;
  - "♾️ Never full again!" on the bag-full card, whose price now loads;
  - picture-first offer cards with the real price and a "Get it" button.
- **Return reasons:** codes (checked by the server, one use each), a party MVP, a best party and a 🏆 Best Party leaderstat. The party bonus now pays at least 1 coin a piece.
- **UI:**
  - task text in plain words, and NEEDS badges in Rooms;
  - toasts that stay visible with the inventory open;
  - an offer card that no longer covers the room line. A new overlap probe checks this.

| Category | Previous | Current | Evidence label | Evidence |
|---|---|---|---|---|
| Gameplay | 6 | 6 | Tested · Hypothesis (fun, capped at 6) | The loop ran end to end again. With the Auto Clean pass, walking alone filled a bag in 8.2 s. Fun stays capped without real players |
| Progression | 5 | 5 | Tested (systems) · Simulated | The party-bonus floor, codes and the best-party record were tested in play. There is still no real pacing data past Room 1 |
| UI/UX | 7 | 7 | Tested (desktop only in this pass) | The 2026-12-06 open item "AUTO switch 14 px tall" is closed by the AUTO button, and the overlap probe gives 0 on the offer card. Capped at 7 without a side-by-side. Phones were not re-run |
| Visuals | 7 | 7 | Tested (audit and captures) | The placement and colour audits are at 0 in every room. Capped at 7 until a side-by-side benchmark |
| Overall polish | 6 | 6 | Tested (desktop) · Pending (phones) | 17 of the 19 logged findings were fixed and seen in captures. CTP-100 was my own test camera, and CTP-110 lists the persona answers still open. It reaches 7 ("no visible defects") once the phone pass is re-run and the open items are closed (the Room 9 close-up, a possible toast clip) |
| Audio, Performance, Technical quality, Originality | 6, 5, 6, 5 | unchanged | — | No new evidence. Props were added with no new performance measurement. The codes and MVP run on the server, but the MVP path needs 2 or more players |

| Feature | Func | Visual | UX | Perf | Rel | Cons | Pres | Evidence |
|---|---|---|---|---|---|---|---|---|
| Rooms (all 10 audited; was "1 and 8 seen") | 6 | 6 | 6 | p | p | 6 | 6 | Audit at 0 in every room, with captures of each fix. The Room 9 sims are checked by the audit only |
| Timed pass offers (bag-full, Auto Clean) | 6 | 6 | 6 | n/a | p | 6 | 6 | The bag-full card showed on a real fill. The Auto Clean offer showed after 120 hand-cleaned pieces and a sale, with the session aged by a debug hook. The real purchase dialogs are untested |
| Codes, party MVP and best party | 6 | 5 | 6 | n/a | p | 6 | 5 | PARTY, typed with real keys, was redeemed once and refused the second time. The NEW BEST PARTY toast and leaderstat were seen. The MVP needs 2 or more players, and codes are not yet saved to a real DataStore |

**Gate: still FAIL, and no answer changes.**
- Q3 (style) stays No: the all-black avatar and the old promo art remain.
- Q8 (a benchmark fan's view) stays No: there is no side-by-side yet.
- Q2, Q4 and Q5 stay Unverified.
- Q6 (fair) is still Yes, and stronger: offers wait 180 s, come 5 minutes apart and once a session, and every card shows the real price and says "Get it".

**Ages** (my walkthroughs, not real players; capped at 6):
- Age 5: **6**. They follow the arrows, the glowing stand and the badges, but the written goals are lost on them.
- Age 10: **6**, up from 5. Codes, the wheel, pets, the daily reward and a best to beat; the offers come at the right moment.
- Age 16: **4**. Nothing carries across servers, and every pass is convenience.

The open "no" answers are logged as CTP-110. The category average stays 5.8 (53/9, not rounded up), and the overall stays **5**.

## Re-score: phone check of the evening's UI (2026-12-07, night)

The evening's new UI was checked in the Device Simulator: Galaxy A06 (705x280 px under the top bar) and iPhone 17 Pro (750x323), both at UI scale 0.55, plus the desktop window. It failed in 10 ways, and all 10 were fixed and seen (project CTP-112):
- tap targets of 22 to 30 px;
- 8 to 9 px text;
- the offer card over the bag bar, which also happens on a 16:9 desktop;
- toasts over the ✖ of an open window, and a toast whose text overflowed its box;
- Settings on the iPhone's thumbstick.

| Category | Previous | Current | Evidence label | Evidence |
|---|---|---|---|---|
| UI/UX | 7 | 7 | Tested (Device Simulator, both phones, Play) | HUD audit at 0 for topbar, jump, screen, cover and stick on both phones. Offer and bag-full cards have 0 overlaps and tap areas of at least 36 px. Toasts are 6 to 7 px clear of every window's ✖. Capped at 7 without a side-by-side |
| Overall polish | 6 | 6 | Tested (phones in the simulator) | The phone pass is done, but visible small defects remain, so it is not 7 yet: the Auto switch is 57x14 px, some lines are 8 to 9 px, the Party Wheel runs 17 px off the A06 screen, and three toasts over a window reach the top of CLEAN for a few seconds |

No category moves; the overall stays **5**. Real phones, a 1080p desktop and a tap through a toast are untested.

## Re-score: phone pass 2 (2026-12-08)

Everything the phone check left open was fixed and seen in the Device Simulator, on a Galaxy A06, an iPhone 17 Pro and a 1080p desktop (project CTP-113):
- The pet inventory has its own phone layout at full scale. Shrunk to fit, its buttons had been 11 to 21 px.
- Lines of 8 to 9 px in rows, badges, the wheel and the shop room were fixed, and so were seven buttons under 36 px, the Auto switch's 17 px tap box among them.
- The Party Wheel now fits the A06. Toasts no longer cover FREE SPIN and CLEAN, the offer card goes when the player walks, and the room line no longer sits mid-screen.
- On a 1080p desktop, the inventory no longer covers FREE SPIN or the menu's tiles. On phones the menu steps aside under any window: an A06 panel had covered most of the compact menu's Settings tile.
- The empty inventory's line, a new player's first view, drew at 9 px on the A06; it is now two rows at 16 px.
- "Prompt billboards over the menu" was the audit's own mistake.

| Category | Previous | Current | Evidence label | Evidence |
|---|---|---|---|---|
| UI/UX | 7 | 7 | Tested (Device Simulator: A06, iPhone 17 Pro, 1080p; Play) | Touch audit at 0 on every screen run, scrolled lists included (the table in the project's `PLAYTEST_2026-12-07.md`). At 1080p no HUD button lies under the open inventory. Capped at 7 without a side-by-side |
| Overall polish | 6 | 7 | Tested (Device Simulator) | All four defects that held it at 6 are fixed and seen: the Auto switch's tap box is 36 px on both phones, every line on the screens run is 10 px or more, the wheel fits the A06, and no toast covers CLEAN. On the A06's last build, the bare HUD, the empty inventory, Rooms, Settings, the shop room and the wheel are all at 0. Gaps: the iPhone was not re-run after the last two changes, and no real phone was used. At its cap of 7 without a side-by-side |

| Feature | Func | Visual | UX | Perf | Rel | Cons | Pres | Evidence |
|---|---|---|---|---|---|---|---|---|
| Pet inventory on phones (new layout) | 6 | 6 | 6 | p | p | 6 | 6 | A06 and iPhone audits at 0 with the window at full scale (a06_inventory_final, iphone_inventory_final). The golden views and the empty view (a06_inventory_empty) were checked on the A06. Touch controls, the menu and the side HUD step aside while it is open. Real phones untested |

The category average rises to 6.0 (54/9). The overall stays **5**: the gate still fails on Q3 and Q8, and Progression, Performance and Originality are at 5. Still untested: real phones, 16:9 phones (36 px by calculation), and whether prompts draw over the menu on a real screen.

## Re-score: store-page icon and thumbnails (2026-12-08)

The project has a new 512 icon and three 1920x1080 thumbnails, all real Play-mode renders of the voxel game (project CTP-114):
- the icon: a sweep of confetti with the golden duck;
- T1: Room 1 being cleaned;
- T2: a real sale at the Neon Disco truck;
- T3: a line-up of six pets.

Every effect in them is the game's own, frozen mid-flight. The one number is the real sold banner of a real sale. No text was added.

The old `icon.png` and `thumbnail.png` stay in `assets/promo/` beside the new files. Nothing is uploaded: that waits for the user's OK.

| Feature | Func | Visual | UX | Perf | Rel | Cons | Pres | Evidence |
|---|---|---|---|---|---|---|---|---|
| Store-page icon (was 4/4/4) | n/a | 5 | n/a | n/a | n/a | 7 | 5 | Tested side by side: `promo_icon_vs_squishy_pet_sim`, `promo_icon_vs_grow_a_garden`, and four hits at 150 px on rounded tiles (`promo_icon_150px_row`). Bright and in the game's own style, and it reads at 150 px. Busier, with a smaller subject, than the hits' one custom-rendered subject on a plain saturated ground |
| Store-page thumbnails (was 3/3/3) | n/a | 6 | n/a | n/a | n/a | 7 | 6 | Tested side by side: `promo_thumb1_vs_grow_a_garden`, `promo_thumb2_vs_steal_a_brainrot`, `promo_thumb3_vs_squishy_pet_sim`. Each shows action and the voxel world, with one short line of text in all three. Weaker than the hits: T1 has more clutter and no single focal point, T2 is a night scene, and T3's pets are small next to a giant custom render |

The side-by-sides are in the project's `screenshots/2026-12-08/promo_*.png`, with old against new for the icon and the thumbnail.

| # | Question | Previous | Now | Evidence label | Evidence |
|---|---|---|---|---|---|
| 3 | Belongs to the style | No (the all-black avatar and the old promo art) | Unverified (one clause left) | Tested (store art); Probable (avatar) | The store-art clause is fixed: all four new pieces are renders of the voxel game, and the old ones were not (`promo_icon_old_vs_new`, `promo_thumb_old_vs_new`). The world was already Yes (2026-12-05). A classic HumanoidDescription renders in full colour in this game, so the all-black avatar is probably the tester's own outfit. Not checked with a second account |
| 8 | A benchmark fan would call it well made | No | No | Tested (store art side by side) | The store art is honest but less bold than the hits: busier scenes and smaller subjects than their custom renders. No side-by-side of gameplay yet |

No category moves. Visuals and Overall polish are already at their cap of 7, and the store art was one of several things behind them. The overall stays **5** (average 6.0): the gate still fails on Q8, Q3 is not a full Yes, and Progression, Performance and Originality are at 5.

Not tested:
- the upload;
- click-through, since Roblox's thumbnail test needs the live page;
- the rounded icon tile on the real site, seen only in a 150 px mock;
- whether a real player can tell what the game is from these images.

## Re-score: every item a voxel model, no climbing, STATS tab (2026-12-08, night)

The user asked for a polished pixel model for every item, no prop a player can stand on, no way out of the map, and the party stats moved from Room 1's TV to a tab at the top right (project log CTP-115 to CTP-118).

| Feature | Func | Visual | UX | Perf | Rel | Cons | Pres | Evidence |
|---|---|---|---|---|---|---|---|---|
| Pets, tools and back items as voxel models | 6 | 6 | n/a | p | p | 6 | 6 | Tested (captures): all 56 pets on five pages, all 8 tools in hand, bags 1–8, the presents and the Shop Room. 40 pets had been one recoloured body and 16 had none. Pets cost 45–148 parts and 2–8 ms each, cached. No side-by-side with hit games' pets; phone frame time untested |
| No climbing, no way out | 6 | n/a | 6 | p | 6 | 6 | n/a | Tested (Play): 0 of 5,639 room parts can be stood on outside the blockers; real jumps at the trucks of three rooms end on the floor; a player put 70 studs outside is back in 0.36 s. Not checked on a phone or against exploit clients |
| STATS tab and Party Stats page | 6 | 6 | 6 | n/a | p | 6 | 6 | Tested (Device Simulator): the pill sits in Roblox's top bar with 0 overlaps on the A06, the iPhone 17 Pro and 1080p; a tap opens the page; scans at 0. The party banner now waits while it would cover a window (phones) and stays at 1080p |

No category moves. Visuals and Overall polish are at their cap of 7 without a side-by-side benchmark, and the new models have none yet. Technical quality stays 6: the server now returns anyone outside the map, but saving and multiplayer are still untested. The overall stays **5** (average 6.0): the gate still fails on Q8.

Not tested: pets and back items on a real phone; a second player; the countdown sound while a window hides the banner.

## Re-score: store art re-rendered with the new models (2026-12-08, late night)

The models pass (CTP-115) changed every pet, tool and back item hours after the store art was made, so all four pieces showed models the game no longer has. They were re-rendered in Play mode as `_v2` files beside the first set (project CTP-119):
- the icon: the avatar vacuuming real clean ghosts with the Confetti Vac, in front of Room 1's PARTY TIME TV;
- T1: the same moment, wider, with the truck;
- T2: a real sale at Room 8's truck in daylight, with no passes and 0 rebirths ("+1.4B coins"), and the game's own bag throw rebuilt at 0.6 s;
- T3: three of the new pets, the Confetti Bunny large in front, with the avatar and the two presents.

| Feature | Func | Visual | UX | Perf | Rel | Cons | Pres | Evidence |
|---|---|---|---|---|---|---|---|---|
| Store-page icon (v2; was 5/7/5) | n/a | 5 | n/a | n/a | n/a | 7 | 5 | Tested side by side: `promo_v2_icon_vs_grow_a_garden`, `promo_v2_icon_vs_squishy_pet_sim`, and ten hits at 150 px (`promo_v2_icon_150px_10hits`). A bigger subject than the first icon, and it reads at 150 px. Still a busy in-game scene next to the hits' one custom-rendered subject |
| Store-page thumbnails (v2; was 6/7/6) | n/a | 6 | n/a | n/a | n/a | 7 | 6 | Tested side by side: `promo_v2_thumb1_vs_grow_a_garden`, `promo_v2_thumb2_vs_steal_a_brainrot`, `promo_v2_thumb3_vs_squishy_pet_sim`, and `promo_v2_vs_v1`. T1 now has one focal point, T2 is daylight and shows the bags flying into the truck, and T3's hero pet fills a third of the frame. Still in-engine captures beside custom key art, and the new pets' white Neon eyes glare at close range |

| # | Question | Previous | Now | Evidence label | Evidence |
|---|---|---|---|---|---|
| 3 | Belongs to the style | Unverified (one clause left) | Unverified (one clause left) | Tested (store art); Probable (avatar) | The store-art clause went stale with the models pass and is fixed again: all four v2 pieces show the current models (`promo_v2_vs_v1`). The avatar clause is unchanged; not checked with a second account |
| 8 | A benchmark fan would call it well made | No | No | Tested (store art side by side) | Clearer than the first set, and T2's number now comes from a sale with no passes. Still in-engine captures next to custom key art, and the pets' glaring eyes would not pass a pet-sim fan. No side-by-side of gameplay yet |

No category moves, and the store-art scores stay where the first set put them. The overall stays **5** (average 6.0): the gate still fails on Q8.

Not tested: the upload; click-through; the icon tile on the real site; whether a real player can tell the game from these images. If the pets' eyes change, T3 needs another render.

## Re-score: houses, room codes, real pet icons, tutorial card (2026-12-08, overnight)

The user asked for each party room to become a house with hallways and a door to the next one, ceilings, windows onto a different scene per room, a different size per room, a code or easter egg in each room, pet icons that match the pets, and a playtest and rating (project log CTP-122 to CTP-126; CTP-122 is the UI session's tutorial card, tested in this pass).

| Feature | Func | Visual | UX | Perf | Rel | Cons | Pres | Evidence |
|---|---|---|---|---|---|---|---|---|
| Houses: hallway, back rooms, windows, ceilings, a door to the next house | 6 | 6 | 6 | p | p | 6 | 6 | Tested (Play captures and probes): the hallway's light leak fixed, brick around the windows, the band seam checked with PIL, no prop through any of the 10 ceilings, Rooms 3, 4 and 7 raised for the tree, the castle and the wheel. Perf: the client holds 12,550 parts and 31,117 stud textures at spawn, 4.2 ms a frame on the dev PC only |
| A secret code in each house | 6 | 6 | p | n/a | 6 | 6 | 6 | Tested (the real remote): paid once (+150 coins, +5 gems), refused the second time, locked houses named, unknown codes refused; all 10 notes are in the world. Whether players find the notes is untested |
| Pet icons are the real models | 6 | 6 | 6 | p | p | 6 | 6 | Tested (Device Simulator, A06, iPhone 17 Pro, 1080p): odds rows, hatch card, inventory; audits 0. The orb colour was fixed after the pets vanished into it on the iPhone. 75 pets: 5.0 ms against 4.2 ms on the dev PC; phone untested |
| Tutorial card (UI session, CTP-122) | 6 | 6 | 6 | n/a | p | 6 | 6 | Tested: audit and overlap 0 on 3 screens at step 1; steps 3 to 5 on the A06; step 5 and its new arrow on all 3; SKIP on all 3. Step 2 not seen. Later found: from the spawn camera the card hid the 3D guides on the A06, because this check had moved the camera (fixed in CTP-127, next re-score) |
| Solid props you could walk into (CTP-124) | 6 | n/a | n/a | n/a | 6 | n/a | n/a | Tested: three walks into Room 1's TV stand stop at its face |

- Visuals, UI/UX and Overall polish stay at 7, their cap without a side-by-side. The phone pass found two defects and fixed both (the pets hidden in their orbs; 33 px Open buttons on the A06).
- Performance stays 5 (Observed) with a new risk: the client holds 31,117 stud textures (16,021 before the houses), and a full inventory draws 76 pet viewports. Neither has been measured on a phone.
- Progression stays 5: the codes add a small reward for exploring, but there is still no pacing data past Room 1.
- Gameplay 6, Audio 6, Technical quality 6 and Originality 5: no new evidence moves them.

No gate answer changes. Q5 (a low-end phone within budget) stays Unverified and now carries the texture count above. The overall stays **5** (average 6.0): the gate still fails on Q8.

Not tested: a real phone; the houses with a second player; whether a new player finds a code note; step 2 of the tutorial card.

## Re-score: the tutorial card clears the 3D guides on phones (2026-12-08, late)

The UI session found that from the spawn camera on the Galaxy A06 the CTP-122 card hid the 3D guide arrow at step 4, part of it at steps 1 and 2, and the top of the character's head. The overnight re-score's step-4 check had moved the camera first (agent lesson M-042). Fixed in project CTP-127.

| Feature | Func | Visual | UX | Perf | Rel | Cons | Pres | Evidence |
|---|---|---|---|---|---|---|---|---|
| Tutorial card and its guides (CTP-122, CTP-127) | 6 | 6 | 6 | p | p | 6 | 6 | Tested by the UI session (Device Simulator, spawn camera, no camera moves): steps 0 to 5 on the A06 and at 1080p, steps 1 to 5 on the iPhone 17 Pro. The probe's new GUIDES section finds no guide covered (smallest gaps: arrow 9 px, ribbon 7, head 19); touch audit 0, overlap 0; phone text 11 to 14 px. Studio's 38 scripts hash the same as the commit (checked by this session). Untested: the card's slide after the player turns the camera, Reduced Motion, its cost on a phone |

- Phones get a short card (520 x 84 units) that slides sideways out of the guides' way; 16:9 screens keep the big card.
- Found, not fixed: at 1080p step 2, when the nearest confetti lies straight past the player, the arrow's outline draws through the head. The fix would change which piece the tutorial points at.
- No category moves and no gate answer changes. The overall stays **5** (average 6.0).

## Re-score: windows, ceiling lights, pool-yard fence, whole-game playtest (2026-12-09)

The user asked that no window show the next house while windows stay see-through, for better lighting, for the Backyard Pool Party's white wall to become an invisible barrier, and for a playtest with every category rated in a spreadsheet (project log CTP-137). The ratings are also in a private Claude Sheet, "Clean the Party! Quality Ratings (2026-12-09)".

| Feature | Func | Visual | UX | Perf | Rel | Cons | Pres | Evidence |
|---|---|---|---|---|---|---|---|---|
| Windows: scenery, never the next house | 6 | 6 | n/a | p | p | 6 | 6 | Tested: ray probe (`tools/probe_windows.luau`) out of every pane in all 10 rooms, 0 rays into the void, 23 of about 10,000 reaching a hallway, a door frame or the next house down the hallway; captures at night. Side windows face a garden 14 studs away. The first garden, a tall flat hedge, passed the probe and still read as a green wall from inside (project rule 6). 1,272 garden parts, phone untested |
| Ceiling lights and softer ambient | 6 | 6 | n/a | p | p | 6 | 6 | Tested: 602 SurfaceLights, the nearest 18 on; Rooms 1 and 2 lit by day and at night. Dev PC 5.29 ms CPU, 1.45 ms GPU; phone untested |
| Pool yard: invisible barrier | 6 | 6 | 6 | n/a | 6 | 6 | 6 | Tested: three Humanoid walks stop 1.5 to 2 studs short of the back and side lines. Risk: no cue where the yard ends |
| Tutorial from a fresh join, steps 1 to 5 | 6 | 6 | 6 | n/a | p | 6 | 6 | Tested with real key presses, desktop: every step advanced, the first sale paid +22 coins, the Mop bought with two taps; funnel logged through FirstUpgrade. Step 2 seen for the first time since CTP-122 |

- No category moves: Visuals, UI/UX and Overall polish stay at their cap of 7 without a side-by-side. Performance stays 5, with a new unmeasured risk on phones (shadowed lights and the garden parts).
- Technical quality stays 6: all 44 Studio scripts hash-match the commit, and the user's save, backed up and written back, survived a Play restart. Multiplayer is still untested.
- No gate answer changes. The overall stays **5** (average 6.0): Q8 is still No.

## History

| Date | Milestone | Overall | What changed |
|---|---|---|---|
| 2026-12-05 | First scoring with the Quality Standard | 5 | Baseline |
| 2026-12-05 (evening) | Monetization live and phone pass | 5 | Technical quality 5→6; Robux row 1→6; Shop Room fixed for phones; 4 phone UI issues found and handed over |
| 2026-12-05 (late evening) | Phone fixes re-checked | 5 | UI/UX on phones 5→6: no overlaps, no off-screen buttons and no tiny text on 2 simulated phones; small tap targets in the Store remain |
| 2026-12-05 (late evening) | Voxel world, tap targets, music | 5 | Visuals 5→7, UI/UX 6→7, Audio 5→6: rooms 4–7 dressed, corridors themed, every small target enlarged, background music with mute; small-part shadows off |
| 2026-12-06 | Full playthrough, 13 fixes, ages 5/10/16 | 5 (average 5.8) | Gameplay 5→6, Overall polish 5→6; a one-tap rebirth wipe and an overpaying wheel fixed; phone audit gains a thumbstick check |
| 2026-12-06 (night) | Hatch animation and studs on every surface | 5 (average 5.8) | Two feature rows added (6s, phone cost pending). No category moves: Visuals stays at its cap of 7 until a side-by-side benchmark. Lessons CTP-085 to CTP-087 |
| 2026-12-06 (late night) | Reduced Motion switch, real present purchases | 5 (average 5.8) | Reduced Motion can now be turned on (Settings, or Roblox's own setting); both hatch paths bought for real; Pets button for mid-tutorial hatches. No category moves. Lessons CTP-088 to CTP-090 |
| 2026-12-07 | P1 purchase safety | 5 (average 5.8) | In-flight receipt guard, no whole-save rollback, effects once, `GetProductInfoAsync`, project under git; edge cases tested on the in-memory store. No category moves (real save and multiplayer pending). Lesson CTP-091 |
| 2026-12-07 (evening) | Whole-game playtest, timed offers, ages 5/10/16 | 5 (average 5.8) | 17 findings fixed and seen (CTP-093 to CTP-111; CTP-110 open). Placement and colour audits at 0 in all 10 rooms. Auto Clean offer, AUTO button, picture-first offer cards, codes, party MVP and best party. Three feature rows added. No category moves: phones were not re-run, and the gate still fails on Q3 and Q8 |
| 2026-12-07 (night) | Phone check of the evening's UI | 5 (average 5.8) | 10 layout problems found on the Galaxy A06 and iPhone 17 Pro, all fixed and seen (CTP-112). Phone audits at 0 on both. No category moves: UI/UX is capped at 7, and small visible defects keep Overall polish at 6 |
| 2026-12-08 | Phone pass 2: older screens, phone inventory, 1080p | 5 (average 6.0) | Overall polish 6→7: the four defects that held it are fixed and seen (CTP-113). The pet inventory gets a phone layout at full scale; every audited screen is at 0 on the A06 and the iPhone 17 Pro, empty inventory included; the menu steps aside under windows (any window on phones, the inventory at 1080p). Real phones untested |
| 2026-12-08 | Store-page icon and thumbnails from the voxel game | 5 (average 6.0) | Icon 4→5 and thumbnails 3→6 (Visual): real in-game renders, compared side by side with four hits (CTP-114). On Q3, the store-art clause is fixed and the avatar clause is Unverified. Q8 is still No. Nothing uploaded |
| 2026-12-08 (night) | Every item a voxel model, no climbing, STATS tab | 5 (average 6.0) | Three feature rows added (6s): 56 pet recipes, 8 unique tools and 8 polished back items, seen in captures; per-prop columns, wall tops, lids and a server bounds guard, checked static and live; the party stats moved to a top-bar STATS tab. No category moves: no side-by-side for the models, Q8 still No (CTP-115 to CTP-118) |
| 2026-12-08 (late night) | Store art re-rendered with the new models | 5 (average 6.0) | The icon and three thumbnails re-rendered as `_v2` beside the first set, which showed the old pets, broom and bags (CTP-119). T2 is now a daylight sale with no passes (+1.4B coins), with the bag throw rebuilt from the game's code; T3 shows the new pets. No score moves; Q8 still No. Finding for the models: the pets' white Neon eye highlights glare at close range. Nothing uploaded |
| 2026-12-08 (overnight) | Houses, room codes, real pet icons, tutorial card | 5 (average 6.0) | Every party room is a house with a hallway, back rooms, windows, ceilings and a door to the next (CTP-123); a code in each house; pet icons are the real models (CTP-126); the UI session's tutorial card checked on 3 screens (CTP-122). The phone pass found and fixed two defects. No category moves; the performance risk grows (31,117 textures, 76 pet viewports), unmeasured on phones |
| 2026-12-08 (late) | Tutorial card clears the 3D guides on phones | 5 (average 6.0) | The UI session found that the CTP-122 card hid step 4's guide arrow and the head on the A06 from the spawn view; the overnight check had moved the camera (M-042). CTP-127 gives phones a short card that slides clear of the guides, and the overlap probe a GUIDES section. No category moves |
| 2026-12-09 | Windows, ceiling lights, pool-yard fence, whole-game playtest | 5 (average 6.0) | Gardens between the houses so no window shows the next house; warm ceiling lights; the Room 3 yard fence made invisible but solid; a fresh player ran the tutorial end to end with real keys (CTP-137). No category moves; phone cost of the lights and gardens unmeasured |

## References

- Project files: `CLEAN_THE_PARTY_MISTAKE_LOG.md` (CTP-053, CTP-054, CTP-056, CTP-060 to CTP-062), `screenshots/2026-12-05/score_*.jpg`, `SOUNDS.md`, `EXPANSION_PLAN.md`, `assets/promo/`.
- [[Roblox Quality Standard]] — rubric, caps and gate · used here
- [[Hit vs Average Roblox Games]] — discovery signals · why the icon and thumbnail matter
- [[Clean the Party - Model Integration and Asset Library]] — soft restyle status
- [[Clean the Party - Art Direction and UI References]] — the style sheet the visuals are judged against

Links: [[Project Scoreboard]] · [[Development Intelligence System]] · [[Clean the Party - Research-Backed Improvements]] · [[00 Home]]
