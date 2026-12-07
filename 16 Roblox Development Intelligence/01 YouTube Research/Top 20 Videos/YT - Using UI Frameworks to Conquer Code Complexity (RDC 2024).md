---
title: YT - Using UI Frameworks to Conquer Code Complexity (RDC 2024)
date: 2026-12-06
tags: [dev-intelligence, youtube, ui, react-luau, fusion]
status: researched
---

An RDC 2024 panel about building large Roblox UIs with frameworks. The speakers are:

- Roblox's design-systems engineering manager.
- The author of the React Luau port (Clip It's UI lead).
- Kampfkarren (Selene, DataStore2, Hoarcekat; *My Movie*).
- Fusion's creator.
- boatbomber (*Lua Learning*).

React and Fusion get an honest comparison, with production numbers from three shipped projects. The Q&A covers testing, responsive layout, designer handoff and accessibility. It is the most credible source on **UI architecture** in this set.

## Source

| Field | Value |
|---|---|
| Video | [Using UI Frameworks to Conquer Code Complexity](https://www.youtube.com/watch?v=OHqMLEL5QnY) |
| Channel | Roblox (official, RDC 2024) |
| Published | 2024-09-23 |
| Views | 28,222 (2026-12-06) |
| Length | 39 min |
| Transcript | Full auto-generated English captions read (7,117 words) |

## Why it was selected

The speakers built the tools that most pro Roblox UI runs on, and they share results from real projects instead of opinions. It is the evidence behind the tutorial in [[YT - How Modern Roblox UI Actually Works (Leif)]].

## Main techniques (timestamps)

- **01:12 The problem:** with many separate components, consistency suffers, stale state causes bugs and large changes feel impossible. Frameworks build each component once, reuse it everywhere and make some classes of bug impossible.
- **02:31 React vs Fusion:**
  - React re-renders from state. Roblox's own app is written almost entirely in it, and web React resources mostly carry over.
  - Fusion connects reactive objects. It is lighter and makes micro-interaction animation easy.
- **04:01 Demo projects:**
  - The same inventory UI was built in both frameworks.
  - React developers work in a storybook plugin and "press play maybe once or twice a week".
  - The Fusion demo adds hover wiggles and shifting gradients cheaply.
- **05:41 Trade-offs:**
  - React has more documentation and a steeper learning curve, and it is not fast by default.
  - Fusion is more familiar to Roblox UI builders but wordier.
  - Both cost early velocity, and fewer developers know them, which narrows hiring.
- **08:11 Results from shipped projects:**
  - *My Movie*: one engineer, 50,000 lines of React UI and "only a couple of noticeable bugs". It shows 30 or more images and avatars at once and still performs well.
  - *Lua Learning*: rebuilt in Fusion. Adding a page went from weeks to minutes once a component library existed. It added text-size, motion-sickness and color-blindness options, and the author reports 1,800 FPS on a mid-range PC.
  - *Clip It* (9-person team): touch gestures (swipe, drag, pinch) are built once and reused everywhere.
- **16:00 Tools mentioned:**
  - Codify converts Studio-built UI into React or Fusion code.
  - Roblox StyleSheets were in beta at the time. They have since shipped, per `11 LihFolk V2/49 Roblox Platform Features/Engine and API Changes 2025-2026.md`.
  - Figma-to-Roblox tooling was in progress.
- **18:50 Fusion in production:** 0.3 is considered production-ready. It is not 1.0 because the API may still change.
- **20:24 Drag and drop:** there are no web events. Build it from instance events, or use the engine's UIDragDetector.
- **22:00 Testing:**
  - Jest-Lua (transpiled from Jest) runs in Studio, and React Testing Library mostly works.
  - In practice, teams test logic that does not depend on rendering, not visuals.
  - A React DevTools port, announced at the time, shows why each component re-rendered.
- **26:00 Performance debate:**
  - Benchmarks showed Fusion about 2x slower than React. Its creator answers that 0.3 put correctness before speed and that stress tests don't reflect production code.
  - The React side adds that naive React (no memoization, work inside render) is easy to write and hard to profile.
  - The shared advice: benchmark your own code.
- **32:30 Designer handoff:**
  - Publish the storybook in a public place so designers can check components without Studio.
  - Hide design tokens and Figma unit conversions behind shared functions.
- **35:00 Responsive layout:**
  - Design for the three aspect ratios your analytics show most often.
  - Define a custom unit system driven by screen size and a user density setting, which the panel called their best accessibility decision.
  - Do not scale the whole ScreenGui with UIScale.
  - Use the Flex layout features so items wrap on small screens.

## Key takeaways

1. The win from a framework comes mostly from **a component library plus a storybook**. Pages become kit-bashing, and teams rarely press Play.
2. React and Fusion are both production-proven. Choose by team familiarity and how much animation you need, not by benchmarks.
3. Responsive UI works best as a unit system based on screen size, checked against the top three aspect ratios from your own analytics.
4. Test UI logic, not pixels.

## Practical applications (Roblox)

- **Storybooks work without a framework.** A UI Labs or Hoarcekat story is a function that mounts into a target and returns a cleanup function. Any UI builder that accepts a parent can be previewed without pressing Play ([[UI Tools Plugins and Kits]]).
- **Accessibility:** a text-size option and a reduced-motion option are cheap once sizes and tweens come from shared helpers.
- **Responsive layout:** use UIListLayout with Flex items for wrapping rows (`11 LihFolk V2/05 UI and UX/UI Layout Objects - Lists Grids and Pages.md`, `11 LihFolk V2/05 UI and UX/Responsive UI for Phone Tablet Console and PC.md`).
- **Theme:** use StyleSheet tokens for colors so one change restyles every screen (`11 LihFolk V2/05 UI and UX/UI Design Systems.md`).

## Weaknesses or outdated information

- It is a panel, so examples are verbal. The demo code sits behind QR links that were not reviewed here.
- The 1,800 FPS and "two bugs in 50K lines" figures are the speakers' own claims and were not measured independently.
- Several items were future plans at the time (StyleSheets, React DevTools, vector rendering). Check their current status before relying on them.
- It is engineer-focused and gives little visual design guidance.

## How it improves our games

Clean the Party! builds its UI imperatively in `src/client/UI.luau`, and migrating now is not worth the risk.

- If the UI builders accept a parent, wrap them in UI Labs stories so screens can be tweaked without a playtest.
- Move colors into a StyleSheet or theme table.
- Add a text-size and a reduced-motion setting.
- Check the top aspect ratios in the Creator Dashboard device data and use them to set the device-emulator test list.
- Next project: start with a framework, a component library and a storybook.

Confidence: **Source-backed** (named shipped projects). The benefit for us is a **Hypothesis**.

## Scores (1–5)

Technical 4 · Practical 4 · Depth 4 · Credibility 5 · Modern 4 · Demonstrated results 4 · Unique 4 · Applicable 3 · **Total 32/40**

## References

- [Using UI Frameworks to Conquer Code Complexity | RDC 2024](https://www.youtube.com/watch?v=OHqMLEL5QnY) — official RDC panel · framework trade-offs, testing and responsive layout
- Related vault notes: `11 LihFolk V2/05 UI and UX/Declarative UI - React-Lua and Fusion.md` · [[UI Tools Plugins and Kits]] · `11 LihFolk V2/05 UI and UX/UI Design Systems.md` · `11 LihFolk V2/05 UI and UX/Responsive UI for Phone Tablet Console and PC.md`

Links: [[Top 20 Roblox Development Videos]] · [[Roblox Development Intelligence - Master Index]] · [[00 Home]]
