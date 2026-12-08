---
title: Capability Self-Assessment
date: 2026-12-05
tags: [reference-workflows, quality, self-assessment, adapt-or-die]
status: researched
---

Claude's honest score, out of 10, for building a professional Roblox game, in 15 categories. Each score comes with the evidence behind it, the limits, and how to make up for them. Re-score after every major milestone and add a row to the history table, so the trend shows whether the skills are actually improving. Scores follow the anchors in [[Roblox Quality Standard]]. Evidence IDs point to [[Agent Mistakes and Lessons]] (M-, P-) and the Clean the Party! project log (CTP-). Hub: [[Development Intelligence System]].

## Baseline (2026-12-05, after the Clean the Party! passes)

| # | Category | Score | Evidence | Missing or limited | How to compensate |
|---|---|---|---|---|---|
| 1 | Roblox Studio development | 6 | Drives Studio through MCP: scripts, playtests, captures, place saves. Studio has 39 placed models and audits pass. | Clicks from screenshot coordinates failed 4 times (M-004, CTP-022/026/038/060). Captures hide BillboardGuis (CTP-016). A captured camera stays Scriptable (CTP-047). Hand placement is impossible. | Click at GUI `AbsolutePosition` centres. Place things with scripts, then run audit scripts. Keep a list of capture-tool traps. |
| 2 | Luau scripting and architecture | 8 | Server-authoritative services, `ProcessReceipt` that grants and saves first, a DataStore fallback in Studio, remotes checked on the server. | Hit the 200-local limit (CTP-060). Patch tooling had off-by-one errors (CTP-028/029/050). No unit tests in the project. | Smaller modules, the `rbx-unit-test` skill, a syntax check before syncing. |
| 3 | Gameplay mechanics and loops | 6 | Knows the loop patterns well ([[Core Gameplay Loops]]). | Rooms refilled faster than one player could clean them, and rounds were too short (CTP-052/053); both were caught only in playtest. Claude cannot feel fun. | Simulate the time and economy numbers in a script before building. Use real players for "fun". |
| 4 | 3D modeling and asset integration | 4 | Integration is now solid: a pivot fix, an upright audit, a triangle budget (CTP-045/046/056). | The user rejected the first model pass ("just NOT it"). Models are built from code and only seen in renders. 2 of 12 restyled models are in game. | The user picks references first, approves a sample before rollout (worked for the sofa), and renders are compared side by side with references. |
| 5 | Environment design and world-building | 5 | Rooms are themed and dressed, with keep-clear zones. Since 2026-12-07, a placement and colour audit (float, wall, clash, sunk, blend, path) finds what captures miss: 9 faults in one pass. It reads 0 in all 10 rooms, and the bare halves of Rooms 3–6 now hold themed set pieces (M-031, M-032). | Props were sized against real life, not the avatar (M-013). Trash spawned inside props (CTP-041). No composition, landmarks or environmental storytelling were checked. | Block out at avatar scale. Take screenshots from player eye height. Use the boards in `09 Visual References`. |
| 6 | UI/UX design | 5 | Working HUD, shop, wheel and pet inventory. The redesign from the user's sketch worked (CTP-054). | Needed the user's references to look right. Copy that said nothing (M-012). Emoji that render as boxes (M-009). Overlaps. UI sized for a mouse failed on phones twice (M-034). | Pick a reference for each screen ([[Roblox UI Patterns from the Top 30]]). Use the emoji lint, Device Simulator checks with the touch audit's scroll scan (P-019) and a reading-level check. Size phone UI from the overall scale. |
| 7 | Animation and visual effects | 4 | Code tweens, a broom tool, reward effects. | A Motor6D animated on the client did not replicate (CTP-019). First-person showed no tool (CTP-020). No keyframe authoring; animation generation is untested. | Copy timing from reference clips. Use `11 LihFolk V2/08 Animation/03 Authoring/Animation Quality Standard.md` for checks. Try Studio animation generation on one clip first. |
| 8 | Sound design | 3 | Sounds wired to actions. | Claude cannot hear. Mute tests and pitch variation are checklist items, not judgements. | The user picks from listening pages. Measure loudness with numbers. The user does the final listen. |
| 9 | Game progression and economy | 6 | Upgrades, rebirth, quests and a daily wheel, all checked on the server. | No time-to-goal simulation. Pacing was tuned only by feel in playtests. | An economy script that prints time to each tier, compared with a benchmark's pacing. |
| 10 | Monetization design | 6 | Knows the fair rules ([[Monetization Patterns]]), receipt-safe code, no pop-up on join. | Every product id is still 0, so the purchase flow was never seen end to end. No price data for developer products. | Create products only with the user's consent. Test purchases in Studio. Track the shop funnel after publish. |
| 11 | Player retention and replayability | 4 | The systems exist (daily, wheel, quests, rebirth, pets). | Zero real retention data. D1/D7 are unknown. | Analytics funnels are already in. Read the D1/D7 numbers after publish. Hold small human playtests ([[Playtest Record]]). |
| 12 | Performance optimization | 6 | Triangle budgets with a check, room culling with measured part counts (P-008), CastShadow and collision rules. | Never tested on a real low-end phone. No MicroProfiler session. | The `rbx-perf-profiling` and `rbx-scene-analysis` skills, plus the Device Simulator. |
| 13 | Multiplayer architecture | 5 | Server authority throughout. | Never tested with 2 or more clients in this project. Latency never simulated. | The `rbx-network-simulator` skill and a multi-client Studio test ([[Device and Multiplayer Test Plan]]). |
| 14 | Quality assurance and debugging | 5 | Mechanical audits (upright, mess, emoji lint, triangle budget). Evidence labels. | About 60 logged mistakes in two days, 5 of them repeats. Once called something verified before checking it (CTP-018). | "Done means seen". Every repeated mistake gets a mechanical check. Verify the symptom the user described (M-011). |
| 15 | Market research and competitive analysis | 6 | 27 game profiles, a market snapshot, an analysis of 30 games, a UI study of the top 50. | No benchmark was actually played; the research comes from store pages and marketing images ([[Top Games Analysis 2026-12]] says so). | Played teardowns from clips the user records. Extract frames and time the first session. Label evidence. |

**Average: 5.3 / 10** (79/15 on 2026-12-07; 5.2 at the baseline). Strongest area: systems code. Weakest: sound, art, environments, animation and retention. Claude can build a complete, working game fast. It cannot yet make one that looks and feels like a top hit without a human eye and real-player data.

## Five biggest weaknesses and how each will be fixed

1. **Visual quality (3D art, environment, composition: 4, 4).**
   - Cause: visuals are built blind, from code to a render, and judged without a reference.
   - Fix: a style sheet the user approves before building. Every visual is reviewed side by side with a named benchmark screenshot at the same framing. Lighting and post-processing come first, as they are the cheapest fidelity lever ([[Lighting and Atmosphere]]). Blockouts at avatar scale. One approved sample before any rollout.
2. **Game feel (animation, VFX, sound: 4, 4, 3).**
   - Cause: Claude cannot feel input or hear audio.
   - Fix: a feedback checklist for every player action (sound, visual, motion, number), plus a script that flags actions with no client feedback. The user picks sounds on listening pages. Motion timing is copied from reference clips ([[UI Animation and Juice]]).
3. **No real-player evidence (retention 4, "fun" unmeasured).**
   - Cause: no published data and no outside playtesters.
   - Fix: funnel analytics are already in. Run the human playtest protocol. No design is called "good" without data; it stays a hypothesis.
4. **Verification blind spots and repeat mistakes (QA 5, Studio 6, multiplayer 5).**
   - Cause: tool traps, and rules that were not checked at the moment of action (M-008).
   - Fix: a mechanical check for every repeat, evidence labels on every claim, multi-client and device tests before calling a feature done.
5. **Second-hand research (market 6).**
   - Cause: Claude cannot join live Roblox games.
   - Fix: at least 3 benchmarks per project (gameplay, visual, retention), with teardowns from clips the user records. Facts are labelled Observed, Source-backed or Hypothesis ([[Evidence and Quality Review]]).

## History (add a row at each milestone)

| Date | Milestone | Average | Changes and evidence |
|---|---|---|---|
| 2026-12-05 | Baseline after the Clean the Party! passes | 5.2 | First assessment |
| 2026-12-07 | Clean the Party whole-game playtest | 5.3 | Environment 4→5: a placement and colour audit, with all 10 rooms at 0 (M-031, M-032). QA stays 5: 19 new log entries, among them repeats of the on-screen overlap (M-021, third and fourth cases) and of colour blending (four cases). Mechanical checks now exist for both, each spot-checked on a known case. Monetization stays 6: the offers are built and seen in play, but the real purchase dialogs are untested. Retention stays 4: there is still no real-player data. |
| 2026-12-08 | Clean the Party phone passes (CTP-112, CTP-113) | 5.3 | No score moves. UI/UX design stays 5: UI sized for a mouse failed on phones twice (M-034, then the older screens), so the gain is in finding faults, not in avoiding them. New: a scroll scan for the touch audit, per-device click calibration (P-019), and a phone layout for the pet inventory at full scale. All of it is checked in the Device Simulator only. |
| 2026-12-08 (night) | Clean the Party models, no climbing, STATS tab (CTP-115 to CTP-118) | 5.3 | No score moves. 3D modeling stays 4: 56 pet recipes, 8 unique tools and 8 back items are built and seen in captures, but there is no side-by-side with hit games' models and the user has not judged them yet. Environment stays 5: no-climb columns, lids and a server bounds guard, checked static (0 of 5,639 parts standable) and live. QA stays 5: three repeats (M-021 twice, M-035, a test input that never reached the game), each caught before it shipped; M-035 now has an exact compiler probe instead of a rule of thumb. |

## References

- [[Agent Mistakes and Lessons]] — cross-project mistake and pattern log · evidence for the scores
- [[Top Games Analysis 2026-12]] — states that no benchmark was played · market research score
- [[Roblox Quality Standard]] — score anchors

Links: [[Reference Workflows MOC]] · [[Development Intelligence System]] · [[00 Home]]
