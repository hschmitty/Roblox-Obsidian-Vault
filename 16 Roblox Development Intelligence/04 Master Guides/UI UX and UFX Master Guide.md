---
title: UI UX and UFX Master Guide
date: 2026-12-06
tags: [ui, ux, ufx, juice, master-guide, roblox-dev-intel]
status: researched
---

# UI UX and UFX Master Guide

How to build Roblox UI that a new player understands in 10 seconds on a phone, that stays fast, and that answers every action. Three terms:

- **UX** is what the player understands and does.
- **UI** is the screens and controls.
- **UFX** is the feedback layer that confirms each action: motion, sound and particles, also called juice.

This guide sets the order of work and the rules. Depth is in the linked notes:

- [[UI Design Principles for Roblox]]
- [[Mobile Console and Responsive UI]]
- [[UI Animation and Juice]]
- [[UI Implementation in Luau]]
- [[HUD and Currency Displays]]
- [[Notifications Popups and Rewards]]
- [[Color Typography and Iconography]]
- [[Shop and Monetization UI]]
- [[UI Sounds]]
- [[Reward and Rarity VFX]]

Evidence labels:

| Label | Meaning |
|---|---|
| **Official** | Roblox docs or Roblox staff |
| **Source** | A named video, with a vault note |
| *Analysis* | Our reading of the evidence |
| *Hypothesis* | Not yet tested |

## 1. Order of work

1. **Write the 10-second read.** Decide what a new player must see and press first on a phone, then design for that (the standard in the user's CLAUDE.md).
2. **Wireframe for the phone first.** Use one scaling UI with thumb-zone placement, not separate PC and mobile UIs (Source: [[YT - Mobile UI UX for Roblox (Roblox Creators)]]).
3. **Build a small component kit before the screens.** Button, card, panel, currency pill and toast share one theme table, and pages are assembled from the kit. Most of a framework's benefit comes from this kit plus a storybook (Source: [[YT - Using UI Frameworks to Conquer Code Complexity (RDC 2024)]]).
4. **Wire up state.** UI is a function of state. Game data lives in one store that components subscribe to, and values that change every frame go through bindings or springs (Source: [[YT - How Modern Roblox UI Actually Works (Leif)]]).
5. **Add UFX to every interaction (§4).**
6. **Test on your three most common aspect ratios plus a small phone, and count clicks per button (§5).**

## 2. UX rules

- **Every permanent HUD element costs attention.** Keep the core action, the currency and the shop. Move the rest into the world, but keep it discoverable (Source: Mobile UI UX).
- **Respect thumb zones and Roblox's own buttons.** Put main actions within thumb reach. Nothing important goes under the Roblox top bar, the jump button or the thumbstick, so check those spots on a real phone layout (Source: Mobile UI UX; Clean the Party lessons 13–14).
- **Measure discoverability.** Log what players actually click; it drives both feature use and sales (Source: Mobile UI UX, [[YT - Tracking Funnel and Economy Events (Roblox Creators)]]).
- **Give each color one job.** Consistency beats a "perfect" palette. For example, green means confirm, red means close or danger, and gold means currency (Source: [[YT - Making Good UI is Easy (ByteBlox)]]).
- **Make responsive UI a unit system.** Base sizes on screen size and check them against the top three aspect ratios in your own analytics (Source: RDC 2024 UI Frameworks).
- **Confirm and celebrate every purchase,** then show where the item went (Source: Mobile UI UX; [[Monetization Master Guide]] §5).
- **Every interaction responds visibly** (Source: ByteBlox).
- **Accessibility.** Offer reduced motion and a larger-text option. Roblox exposes the player's own settings through `GuiService`; check the current API reference for the exact property names before use (*Analysis*).
- **Gamepad.** Every button must be reachable with selection and show a visible focus state (*Analysis*).

## 3. UI engineering rules

- **Choosing a framework.** React (react-lua), Fusion and Vide are all production-proven. Choose by team familiarity and how much animation you need, not by benchmarks (Source: RDC 2024). Scores and licenses are in [[Roblox GitHub Repository Evaluations]] (Vide 84, Fusion 82, react-lua 81).
- **Never set state every frame.** Per-frame values go through bindings or a spring library such as Ripple `createSpring`, which update properties without re-rendering (Source: Leif).
- **Every effect returns its cleanup,** with a correct dependency list. In imperative UI, a Trove does the same job (Source: Leif).
- **Use a storybook** (UI Labs) to build and tweak components without pressing Play (Source: Leif, RDC 2024). UI Labs runs as a Studio plugin. Its GPL-3.0 license matters only if you copy its code into your game.
- **Tween hygiene.** Cancel the running tween on a property before starting a new one, then spam-click every button to test it (Source: ByteBlox).
- **Styling.** `StyleSheet` and `StyleRule` have shipped, and `StyleQuery` is still in beta (per `11 LihFolk V2/49 Roblox Platform Features/Engine and API Changes 2025-2026.md`). A plain theme table works today; consider StyleSheets for a new UI.
- **Test UI logic, not pixels** (Source: RDC 2024).

## 4. UFX: the feedback layer

| Event | Motion | Sound | Particles or other |
|---|---|---|---|
| Press | Scale to about 0.95 and back, about 0.1 s | Soft click with slight pitch variation | — |
| Hover (PC) or focus (gamepad) | Slight scale-up or outline | None, or a very quiet tick | — |
| Panel open or close | 0.15–0.25 s ease-out scale and fade; close faster than open | Optional whoosh | — |
| Reward | Number rolls up; icon flies to its counter | Chime, pitch rising on combos | Burst at the counter |
| Rare reward | A held beat, colored by rarity | Bigger sting | Rarity burst ([[Reward and Rarity VFX]]) |
| Denied or error | Short horizontal shake | Low "bonk" | Red flash on the field |
| Purchase | Celebration, then a pointer to where the item went | Fanfare | Confetti |

- The timings are common practice, not measured (*Analysis*).
- **Use bursts, not always-on emitters.** Call `Emit` at the frame an animation event marks, at the real hit point (Source: [[YT - How to Actually Use VFX in Roblox (Develuper)]]).
- **Mute test.** The game must still read with the sound off, and pitch variation stays slight (the polish rules in the user's CLAUDE.md).
- **Check the screen first.** A new on-screen moment must account for what is already showing, in time and in space (Clean the Party lesson 16).

## 5. Checklist before a screen is done

- [ ] A new player knows the next action within 10 seconds on a phone.
- [ ] It works at the top three aspect ratios and on a small phone, and nothing sits under the Roblox buttons.
- [ ] Every button has press feedback, a sound and gamepad focus.
- [ ] Spam-click test: no stuck tweens and no double opens.
- [ ] Each color has one job, icons are consistent, and text reads on a phone.
- [ ] Mute test passes.
- [ ] Emoji are Unicode 12 or older only (newer ones render as boxes; the rule promoted in the user's CLAUDE.md).
- [ ] Restyling a screen adds and never replaces: every existing tile and button keeps working (user correction, 2026-12-06).
- [ ] Clicks are logged per important button.
- [ ] Done means seen: a screenshot or video shows it working on a phone layout.

## 6. Apply to Clean the Party

Observed on 2026-12-06. The UI is imperative Luau in `src/client/UI.luau` (over 4,500 lines, with a `COLORS` table). It already has:

- a physical shop showroom;
- bigger touch targets (`growTap`);
- a phone touch audit (`tools/audit_touch.luau`);
- a reduced-motion flag;
- an Analytics service with onboarding, funnel and economy events.

| Step | Why | Evidence |
|---|---|---|
| No framework rewrite now. Extract kit pieces (button, card, pill) when a screen is next touched | Lowest risk during the UI-first phase | *Analysis* |
| Check that each `COLORS` entry has one job | Consistency | Source: ByteBlox |
| Add click counts for HUD buttons through the existing Analytics service | Discoverability is measured, not assumed | Source: Mobile UI UX |
| Spam-click audit of tweens on every panel | Stuck or double animations | Source: ByteBlox |
| Purchase celebration plus "where it went" for every product | Confirms value | Source: Mobile UI UX |
| Gamepad focus states on all buttons | Console players | *Analysis* |
| Add a larger-text option (none found in `src`); reduced motion already exists | Young players and accessibility | *Hypothesis* |

Status: these are recommendations, none applied. Collected in [[Clean the Party - Research-Backed Improvements]].

## References

- [How Modern Roblox UI Actually Works (Leif)](https://www.youtube.com/watch?v=Ezk3vEOvv8o): state, bindings, storybook.
- [Making Good UI is Easy (ByteBlox)](https://www.youtube.com/watch?v=ZTzUHfMeYKA): palette, icons, motion, tween cancelling.
- [Using UI Frameworks to Conquer Code Complexity (RDC 2024)](https://www.youtube.com/watch?v=OHqMLEL5QnY): component kit, storybook, responsive units.
- [Mobile UI UX for Roblox (Roblox Creators)](https://www.youtube.com/watch?v=BsyU-SJ9L-c): HUD budget, thumb zones, discoverability.
- [How to Actually Use VFX in Roblox (Develuper)](https://www.youtube.com/watch?v=TkNZETIu0CM): bursts on animation events.
- Clean the Party lessons: `mistakes_and_lessons.md` in the project folder (rules 13, 14 and 16).

Links: [[Roblox Development Intelligence - Master Index]] · [[UI MOC]] · [[Top 20 Roblox Development Videos]] · [[00 Home]]
