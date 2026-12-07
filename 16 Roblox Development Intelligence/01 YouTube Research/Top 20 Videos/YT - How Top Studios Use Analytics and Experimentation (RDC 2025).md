---
title: YT - How Top Studios Use Analytics and Experimentation (RDC 2025)
date: 2026-12-06
tags: [dev-intelligence, youtube, analytics, experiments, monetization]
status: researched
---

Roblox's analytics team introduces runtime configs (feature flags) and A/B experiments, then Brookhaven, Adopt Me and Tower Defense Simulator share **real experiment results with numbers**: an avatar editor, an anti-scam trade delay, a matchmaking change, contextual upsells, a starter pack and thumbnails. It is the most evidence-dense video in this set and the best guide to changing a live game safely.

## Source

| Field | Value |
|---|---|
| Video | [How Top Studios Use Analytics and Experimentation to Grow · RDC 2025](https://www.youtube.com/watch?v=j6OPA95-1O0) |
| Channel | Roblox (official) |
| Published | 2025-09-26 |
| Views | 7,636 (2026-12-06) |
| Length | 37 min, 11 chapters |
| Transcript | Full auto-captions read (7,275 words) |

## Why it was selected

The user's process rule is "change one thing, then measure again". This talk shows how top studios do exactly that, including tests that **failed** or traded one metric for another. It is published evidence, not opinion.

## Main techniques and results (timestamps)

- **01:31 Feature flags:** a remotely controlled `if` around a new feature, to switch it off in seconds without editing in Studio or restarting servers.
- **03:28 Why A/B tests:** before/after comparisons are confounded by weekends, holidays and streamers. Random split plus statistical significance answers "would this repeat?". Bigger samples shrink the confidence interval.
- **07:52 How to run one:** 50/50 split, one goal metric (such as D1), about **14 days**. A longer, larger test detects smaller lifts (around 1% instead of 5%). **Don't decide on day-one swings** (novelty effect).
- **10:01 Brookhaven avatar editor** (used by 70%+ of daily players):
  - Process: told players experiments exist (Discord, update log); two public playtests with a feedback form; rollout 10% → 50% → 100% over 28 testing days.
  - Results: +14% new-user playtime and +8.5% D0–D7 retention; ARPDAU fell, accepted as a trade-off.
- **16:07 Adopt Me anti-scam trade delay** (new accounts can't trade for a few hours): scam reports −5.5%, playtime +1%, revenue about +2%. An odd early graph turned out to be bots and alt accounts in the control group: **segment the data** (new vs veteran, traders vs collectors vs builders) before trusting it.
- **21:01 Tower Defense Simulator matchmaking** (difficulty moved from the queue ticket to an in-game vote): +14% playtime and +4% D1, but **+40% disconnects**, and players quit when the vote went against them. They **kept the control**. A guardrail metric outweighed the headline gains.
- **23:31 Brookhaven contextual upsell** (tapping a pass-locked item now opens a purchase prompt): **+10% ARPDAU and +18% payer conversion, with no change in playtime or retention**. They tested even this "obvious" change, because neither the size of the gain nor its side effects were known.
- **26:27 Adopt Me starter pack:**
  - Variables to test: product type, price, presentation, prompt timing (on join, after the tutorial, after a good moment) and offer duration (10-minute pressure vs a week).
  - Swapping a "cracked egg" for a royal egg labelled "guaranteed uncommon or better" gave new-user revenue per user +6%, new-user conversion +6% and D7 +2%.
  - New-user spenders are a tiny segment, so significance took **over a month**.
- **30:20 Thumbnails:**
  - Tower Defense Simulator: a cleaner hand-drawn thumbnail with fewer characters beat a busy 3D render at 2× play-through rate; later variants gave 1.2×, 1.5× and 2×.
  - Adopt Me keeps 3–5 thumbnails running. An action shot of a new minigame lost by 5% to a dog-walking image; the best thumbnail, a pet collection, runs about 1.7× the average. Home traffic is **new players**, so show what the game *is*, not this week's event. Clickbait raises clicks and hurts every later signal.

## Key takeaways

1. Ship risky features behind a flag; roll out 10% → 50% → 100%.
2. Pick one goal metric plus guardrails (disconnects, retention, playtime) before starting; wait for significance (2+ weeks, longer for spend metrics).
3. Contextual upsells (prompt at the moment of intent) were a measured win with no retention cost.
4. Starter-pack value has to be readable to a new player ("guaranteed uncommon or better").
5. Thumbnails for home traffic sell the core fantasy, not the update.

## Practical applications (Roblox)

- Wrap new systems in a config flag (ConfigService/runtime configs; see the `rbx-configs-experimentation` Studio skill) and keep a kill switch.
- When a locked item is tapped, open the pass's purchase prompt through the server-validated purchase path ([[Monetization Master Guide]]).
- Test starter-pack timing: after the tutorial or a good moment, not on join (matches the vault rule "no shop pop-ups on join").

## Weaknesses or outdated information

- The experimentation product was pre-release at recording time; check how it works today.
- Results are self-reported by studios with very large audiences. A small game will need far longer to reach significance, or may never reach it.
- "FOMO" offer duration is presented as a variable to test. Our standard bans fake urgency ([[Roblox Quality Standard]]).

## How it improves our games

Clean the Party! can add a contextual upsell (tap a pass-locked tool → pass prompt) and an honest starter offer shown after the tutorial reward. At our player counts, use these as staged rollouts with funnel checks rather than expecting significant A/B results. Confidence: **Source-backed** (published results); transfer to a small game is **Hypothesis**.

## Scores (1–5)

Technical 3 · Practical 5 · Depth 5 · Credibility 5 · Modern 5 · Demonstrated results 5 · Unique 5 · Applicable 5 · **Total 38/40**

## References

- [How Top Studios Use Analytics and Experimentation to Grow · RDC 2025](https://www.youtube.com/watch?v=j6OPA95-1O0) — official RDC talk · A/B test method and real results from Brookhaven, Adopt Me, Tower Defense Simulator
- Related vault notes: [[Adopt Me]] · [[Brookhaven RP]] · [[Tower Defense Simulator]] · [[Thumbnails Icons and Titles]] · [[Shop and Monetization UI]]

Links: [[Top 20 Roblox Development Videos]] · [[Roblox Development Intelligence - Master Index]] · [[00 Home]]
