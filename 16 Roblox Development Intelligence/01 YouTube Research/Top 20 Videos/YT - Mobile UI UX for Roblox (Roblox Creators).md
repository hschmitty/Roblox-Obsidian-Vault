---
title: YT - Mobile UI UX for Roblox (Roblox Creators)
date: 2026-12-06
tags: [dev-intelligence, youtube, ui, ux, mobile]
status: researched
---

An official Level Up roundtable from 2023 with Cindering (Cinder Studio: *Roblox High School 2*, *Super Striker League*) and UndoneBuilder (Simple Games: *War Simulator*, 20 games released). It covers universal scaling UI, thumb zones, discoverability and friction. Its most useful content is the practical rules from shipped mobile games, plus one striking anecdote: the visibility of the shop button made a large difference to monetization.

## Source

| Field | Value |
|---|---|
| Video | [Mobile UI/UX for Roblox with Cindering and UndoneBuilder](https://www.youtube.com/watch?v=BsyU-SJ9L-c) |
| Channel | Roblox Creators (official) |
| Published | 2023-02-23 |
| Views | 1,652 (2026-12-06) |
| Length | 45 min, 18 chapters |
| Transcript | Full manual English subtitles read (7,470 words) |

## Why it was selected

Low views but high value. Both developers ship mobile-heavy hits, and the talk is about decisions (what to show, where, and why) rather than setup. Few sources cover thumb zones and discoverability with examples from real games.

## Main techniques (timestamps)

- **06:40 Less is more:**
  - *War Simulator* shows only two UI elements: money and the shop.
  - Shops, travel and quests live in the physical world.
  - Treat every permanent element as a claim that "this is important enough to stay on your screen".
- **08:21 One universal UI:**
  - Build one UI that scales on every device; don't keep separate PC and mobile versions. Some developers maintain seven.
  - Platform differences stay small. For example, a crafting tooltip appears on hover on PC and on tap on mobile.
- **11:07 Scale vs Offset:** Scale (a share of the parent) handles large screens, and Offset (pixels) keeps things legible on small ones.
- **12:34 UIAspectRatioConstraint** keeps shapes the same on every screen.
- **14:07 Device emulator:** check two things on a phone view: is the text legible, and are the buttons easy to press?
- **15:30 Layouts:** UIGridLayout, UIListLayout, UIScale and UISizeConstraint automate sizing and placement.
- **16:50 Mobile players:** shorter sessions and possibly younger players, so cut complexity and friction.
- **19:28 Controls:** few on-screen controls, context-sensitive (only the ones needed right now), with the main actions in the thumb zones at the lower corners.
- **31:35 Screen real estate:**
  - The left side belongs to the movement thumbstick, so pressing a button there stops the player moving.
  - The upper left is covered by chat in a live server.
  - In practice, the right side is all you have.
- **21:20 Iterate:**
  - Vehicle controls were redesigned six or seven times.
  - *RH2*'s house editor went through three versions (2014, 2018, 2021), each simpler, with the most important actions made the biggest and most colorful.
  - Copy proven solutions from other games.
- **25:13 Color must mean something.** A rainbow of buttons is noise.
- **26:20 Mobile first:** mobile is the lowest spec, so design for it and scale up. Collapse dense sidebars into pop-outs on phones.
- **33:50 Discoverability:**
  - UndoneBuilder says making the shop easy to find "literally quadruples my monetization". A cluttered game of his earns about a quarter of what two-button *War Simulator* earns.
  - Fewer than 10% of players ever clicked a purple home button. He measured this by awarding a badge on click.
- **35:37 Text:**
  - Use as little as possible and prefer icons. His estimate is that fewer than half of players are fluent in English.
  - Players read only the first words.
  - Leave room for localized text, which runs longer (German).
- **38:07 Friction** is how hard it is to do what you came to do. Use fewer windows and make the path clear.
- **39:35 Consistency:** buttons should always look like buttons, and the same convention should hold in every menu.
- **40:29 Moments of joy, including after a purchase:**
  - Coins raining down with a reward sound after a purchase "changes quite a bit".
  - A purchase with no confirmation feels like a scam and leads to complaints.
- **41:50 Test with someone who never plays mobile games.** Watch silently and note where they get stuck. After launch, watch videos of players.

## Key takeaways

1. Every permanent HUD element costs attention. Keep the core action, the currency and the shop, and move the rest into the world, as long as it stays discoverable.
2. One scaling UI with thumb-zone placement beats separate PC and mobile UIs.
3. Discoverability drives both monetization and feature use, so measure what players actually click.
4. Confirm and celebrate every purchase.

## Practical applications (Roblox)

- Replace the badge trick with AnalyticsService custom events: one event per HUD button, comparing the share of players who click with the share who see it ([[YT - Tracking Funnel and Economy Events (Roblox Creators)]]).
- **Thumb-zone audit:** no action buttons in the bottom left (thumbstick) or top left (chat), and the main action at the bottom right.
- **Purchase feedback:** a celebration plus a confirmation that says where the item went, fired only after the server has saved the grant ([[Shop and Monetization UI]]).
- **Text budget:** at most a few words per button, icons first, and a check in a long language before shipping.

## Weaknesses or outdated information

- It is from 2023. Badge-based analytics are superseded by AnalyticsService custom and funnel events.
- "70–80% of players on mobile", "quadruples monetization" and "fewer than half know English" are one developer's estimates from his own games. The monetization comparison is between different games, so it does not show cause.
- There is no console or gamepad guidance and no code.

## How it improves our games

Clean the Party! already puts its shop in the world (`src/client/ShopShowroom.luau`), which matches the "physical world" advice. Next steps:

1. Audit the HUD for buttons on the left side and under the chat.
2. Log per-button click events to find features nobody discovers.
3. Check that every purchase gets a celebration plus a "where it went" message.
4. Run one silent playtest with a non-gamer.

Confidence: the shop placement is **Observed** in the code; the other items are a **Hypothesis** until measured.

## Scores (1–5)

Technical 3 · Practical 5 · Depth 4 · Credibility 4 · Modern 3 · Demonstrated results 3 · Unique 4 · Applicable 5 · **Total 31/40**

## References

- [Mobile UI/UX for Roblox with Cindering and UndoneBuilder](https://www.youtube.com/watch?v=BsyU-SJ9L-c) — official Level Up roundtable · thumb zones, discoverability and friction
- Related vault notes: [[Mobile Console and Responsive UI]] · [[HUD and Currency Displays]] · [[Shop and Monetization UI]] · [[UI Design Principles for Roblox]]

Links: [[Top 20 Roblox Development Videos]] · [[Roblox Development Intelligence - Master Index]] · [[00 Home]]
