---
title: YT - What Drives Discovery (RDC 2026)
date: 2026-12-06
tags: [dev-intelligence, youtube, discovery, analytics, retention]
status: researched
---

Roblox's discovery engineers explain what the home recommendation algorithm rewards after its 2026 changes, followed by two operators: Turning Tables Games (70–80 launched games) and Voldex (Brookhaven, Driving Empire). The single most useful video in this set for **deciding what to measure and fix first**. It replaces older 7-day thinking with a 28-day view of retention and spend.

## Source

| Field | Value |
|---|---|
| Video | [What Drives Discovery: Understanding the Algorithm · RDC 2026](https://www.youtube.com/watch?v=bkRZeTZAvLw) |
| Channel | Roblox (official) |
| Published | 2026-10-12 |
| Views | 25,007 (2026-12-06) |
| Length | 33 min, no chapters |
| Transcript | Full auto-captions read (5,780 words). Captions misspell Voldex ("Voltrax"); the speaker names Brookhaven and Driving Empire as its games. |

## Why it was selected

It comes from the people who run the algorithm, it is the newest talk in the set (October 2026), and it states which signals count. Every growth decision in [[Roblox Discovery Algorithm and Metrics]] should be checked against it.

## Main techniques and facts (timestamps)

- **00:49 What discovery optimises for:** "long-term community value", meaning long-term retention plus long-term monetization. Casual games are welcome if players come back.
- **04:49 The 2026 changes** (stated by the discovery PM):
  1. The window grew from 7-day signals to **28 days, split into day 1, days 2–7 and days 8–28**.
  2. "Did they click and play?" (play-through rate) is now separate from "did they stay or leave at once?"
  3. Signal importance is published. There are 20+ signals.
- **06:27 Retention × monetization matrix:** low/low gets few home impressions, one high gets moderate, both high get the most. Both only count if recommended players click, play through and stay.
- **08:04 New games break through:** about 25% of the top 100 recommended games were published in the previous 90 days (stated, not independently checked).
- **08:52 The core signals:** play days, play time, intentional co-play days, Robux spend and spend days. They appear in Creator Analytics → Acquisition → Home Recommendations, benchmarked against similar games. **Fix your weakest signal first.** Retention matters most, then monetization.
- **10:32 Turning Tables launch playbook:** design to last (meaningful progression, built-in reasons to return that unlock content, social by design such as a hard co-op dungeon instead of an "invite for +10% coins" pop-up, live ops planned before building, monetization built in). Packaging (icon, title, thumbnail) gates every other signal. Ship an MVP, track funnels, economy and custom events, run launch ads partly **to collect funnel data at scale**, and fix problems within days (example: only 40% finish onboarding). A/B test onboarding with Experiments.
- **16:56 Graduate from the algorithm:** many top-50 games get most players from search, friends and community, not home recommendations.
- **18:33 Voldex on durability:** metrics fall as reach grows (featuring brings less-targeted players), so impressions grow only for games whose metrics **hold at higher volume**. Brookhaven takes in about 1.4M new players a day and stays above the 90th percentile on playtime, engagement and co-play.
- **23:22 Brookhaven's weak monetization:** below the 50th percentile on day 8–28 spend days and Robux spent, no RNG, and lifetime spend capped under about $70. Yet it is a top-10 earner, because only about 10% of revenue comes from players in their first 30 days. Deep monetization comes from deep retention.
- **31:22 Q&A:** Turning Tables sometimes name-tests with several copies of a game that teleport ad traffic into the main game (reported tactic; check Roblox's rules on duplicate experiences before trying it, unverified). Signals are the same for 2D and 3D games.

## Key takeaways

1. Optimise D1, D2–7 and D8–28 retention plus spend days, not session spikes.
2. The click gates everything: icon, title and thumbnail are part of the product.
3. Use the benchmark tab and attack the weakest signal first.
4. Retained players fund the game; early monetization pressure that costs retention is a bad trade for discovery.

## Practical applications (Roblox)

- Add AnalyticsService funnels for onboarding and the shop before launch ([[YT - Tracking Funnel and Economy Events (Roblox Creators)]]).
- Treat a launch ad campaign as a data-collection budget; judge it by funnel and D1 data, not visits.
- Design a co-op reason to play together (co-play days is a named signal).
- Re-check icons and thumbnails with Experiments whenever play-through rate is the weakest signal ([[Thumbnails Icons and Titles]]).

## Weaknesses or outdated information

- No exact weights. "Retention first, then monetization" is the only ordering given.
- Industry statistics (72% of console/PC playtime and 59% of mobile revenue from games 6+ years old) were shown without sources on screen.
- Brookhaven is an outlier; its low-spend model may not work at small scale.

## How it improves our games

For Clean the Party!: track D1, D7 and D8–28 rather than first-day visits, and instrument onboarding and shop funnels before spending on ads. Its co-play signal argues for a real reason to clean together, such as shared party goals. Confidence: **Source-backed** (official Roblox statement, October 2026). Percentile claims are as stated by the speakers.

## Scores (1–5)

Technical 3 · Practical 5 · Depth 4 · Credibility 5 · Modern 5 · Demonstrated results 4 · Unique 5 · Applicable 5 · **Total 36/40**

## References

- [What Drives Discovery: Understanding the Algorithm · RDC 2026](https://www.youtube.com/watch?v=bkRZeTZAvLw) — official RDC talk · discovery signals, 28-day window, operator playbooks
- Related vault notes: [[Roblox Discovery Algorithm and Metrics]] · [[Thumbnails Icons and Titles]] · [[Live Ops and Update Cadence]] · [[Brookhaven RP]]

Links: [[Top 20 Roblox Development Videos]] · [[Roblox Development Intelligence - Master Index]] · [[00 Home]]
