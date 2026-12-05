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

## History

| Date | Milestone | Overall | What changed |
|---|---|---|---|
| 2026-12-05 | First scoring with the Quality Standard | 5 | Baseline |

## References

- Project files: `CLEAN_THE_PARTY_MISTAKE_LOG.md` (CTP-053, CTP-054, CTP-056, CTP-060 to CTP-062), `screenshots/2026-12-05/score_*.jpg`, `SOUNDS.md`, `EXPANSION_PLAN.md`, `assets/promo/`.
- [[Roblox Quality Standard]] — rubric, caps and gate · used here
- [[Hit vs Average Roblox Games]] — discovery signals · why the icon and thumbnail matter
- [[Clean the Party - Model Integration and Asset Library]] — soft restyle status
- [[Clean the Party - Art Direction and UI References]] — the style sheet the visuals are judged against

Links: [[Project Scoreboard]] · [[Development Intelligence System]] · [[00 Home]]
