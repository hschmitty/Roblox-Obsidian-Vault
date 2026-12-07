---
title: YT - Tracking Funnel and Economy Events (Roblox Creators)
date: 2026-12-06
tags: [dev-intelligence, youtube, analytics, economy, funnels]
status: researched
---

Roblox's Creator Analytics team shows how to instrument **economy events** (currency sources and sinks) and **funnel events** (onboarding, shop and upgrade flows) with `AnalyticsService`, and how to read the resulting charts. It is the practical bridge between "measure your onboarding" advice and code, and it shows a real dungeon game's onboarding funnel.

## Source

| Field | Value |
|---|---|
| Video | [Tracking funnel and economy events on Roblox](https://www.youtube.com/watch?v=NFLP-FVv834) |
| Channel | Roblox Creators (official) |
| Published | 2024-07-24 |
| Views | 7,113 (2026-12-06) |
| Length | 21 min, 7 chapters |
| Transcript | Full auto-captions read (3,228 words); code typed on screen was followed through the narration only |

## Why it was selected

Turning Tables' launch playbook ([[YT - What Drives Discovery (RDC 2026)]]) says to track funnels and economy events from day one, and the vault rule "log onboarding and shop funnels" needs a concrete method. This is the official one.

## Main techniques (timestamps)

- **00:05 Why:** funnels show where new players drop (example: a big drop at "plant seed"). Fixing that step raises D1 and session time, which feed discovery. Data can be segmented by age, gender, platform, OS and 3 custom fields, free of charge.
- **02:31 Economy model:** each currency (gold, gems, even XP) has **sources** (grants) and **sinks** (spends), tagged with transaction types (gameplay reward, timed reward, shop, and others). Use Roblox's suggested types where they fit, so its analysis can use them.
- **04:06 Three economy charts:**
  - *Sources vs sinks by category* should hover near zero. Steady growth means not enough sinks.
  - *Average wallet balance* should be stable. Spikes mean too few sinks; sitting at zero means too stingy.
  - *All sources and sinks table* works as a sales chart; filter by shop or item.
- **05:33 Logging an economy event:** `AnalyticsService:LogEconomyEvent(player, flowType, currency, amount, endingBalance, transactionType, itemSku?, customFields?)`. Pass the transaction-type enum's **`.Name`** (the field is a string), add custom fields such as the level or shop name, and **log only after the transaction is saved**.
- **11:47 Two kinds of funnel:** one-time (onboarding, progression) and recurring (shop checkout, item upgrades). Recurring funnels need a **funnel session id** so each run is counted separately.
- **14:23 Funnel rules:**
  - Step 1 is not tracked automatically on join; send it yourself.
  - Repeated steps collapse into one.
  - Skipping from step 1 to step 5 counts steps 2–4 as done.
  - Filters use the custom fields sent on the **first** step only.
- **15:59 Protect the data:** validate on the server before logging anything a client triggered, or exploiters can fill charts with fake events.
- **16:46 No tutorial yet?** Instrument the core-loop steps anyway; the drop-off shows where a tutorial is needed.
- **17:11 Real funnel (Fabled Legacy, dungeon crawler):** a 21% drop at room 2, where difficulty ramps. Players 12 and under drop slightly more (23%) than 13+, a hint that younger players need more visual guidance.
- **19:16 Limits:** standard rate limits; the top 100 item SKUs are listed and the rest are grouped as "other".

## Key takeaways

1. Instrument the FTUE and the shop as funnels before launch; the biggest drop is the next task.
2. Keep the economy flat: sources ≈ sinks, wallets stable.
3. Log after saving, from the server, with consistent names and custom fields.

## Practical applications (Roblox)

A minimal server-side pattern (check names against the current `AnalyticsService` docs before shipping; untested here):

```lua
--!strict
local AnalyticsService = game:GetService("AnalyticsService")

-- call only after the purchase is saved to the player's profile
local function logShopPurchase(player: Player, item: string, price: number, coinsAfter: number)
	AnalyticsService:LogEconomyEvent(player, Enum.AnalyticsEconomyFlowType.Sink, "Coins", price, coinsAfter,
		Enum.AnalyticsEconomyTransactionType.Shop.Name, item)
end
```

The full guide with funnel examples is in [[Roblox Engineering Guide]].

## Weaknesses or outdated information

- 2024 walkthrough; API names may have changed since (verify in the docs). Experiments and configs launched later ([[YT - How Top Studios Use Analytics and Experimentation (RDC 2025)]]).
- Only one real funnel shown; no before/after result of a fix.

## How it improves our games

Clean the Party! should log tutorial steps as a one-time funnel, the R$ Store and the coin shop as recurring funnels, and coins as an economy (sources: cleaning, wheel, quests; sinks: tool upgrades, rooms). That would have exposed CTP-077 (the wheel overpaying) as a wallet spike. Confidence: **Source-backed** (official docs team); the CTP-077 claim is **Hypothesis**.

## Scores (1–5)

Technical 4 · Practical 5 · Depth 4 · Credibility 5 · Modern 4 · Demonstrated results 3 · Unique 4 · Applicable 5 · **Total 34/40**

## References

- [Tracking funnel and economy events on Roblox](https://www.youtube.com/watch?v=NFLP-FVv834) — official Roblox Creators video · AnalyticsService economy and funnel events
- Related vault notes: [[Roblox Discovery Algorithm and Metrics]] · [[Onboarding and First Session]] · [[Monetization Patterns]]

Links: [[Top 20 Roblox Development Videos]] · [[Roblox Development Intelligence - Master Index]] · [[00 Home]]
