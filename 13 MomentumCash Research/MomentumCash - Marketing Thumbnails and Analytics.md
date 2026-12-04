---
title: MomentumCash - Marketing Thumbnails and Analytics
date: 2026-12-03
tags: [creator-research, momentumcash, marketing, thumbnails, analytics, monetization]
status: untested
---

# MomentumCash - Marketing Thumbnails and Analytics

Ten videos cover getting players in and keeping them paying: thumbnails, ad tests, organic short-video marketing, shop design, and daily analytics routines. The useful core is a **measure → change one thing → measure** loop. Funnel analytics is the one tip here that was verified against official docs. The Luau below is ours and has not been tested. Related notes: [[Thumbnails Icons and Titles]], [[Monetization Patterns]], [[Shop and Monetization UI]], [[Roblox Discovery Algorithm and Metrics]].

## Thumbnails and ads

- [[MC 2026-11-08 MrBeast Thumbnail Psychology]] (~126k views):
  - study the 20 most-viewed thumbnails of a top YouTuber;
  - compare them with your genre's top thumbnails;
  - rank 5 concepts and generate the top 3.
- [[MC 2026-11-07 Genre Thumbnail Study]]: analyze your genre's top 20 thumbnails, then generate 3.
- [[MC 2026-11-10 Three Ad Thumbnail Test]]:
  - make three very different concepts (gameplay, reward, crazy moment);
  - test each on a small budget;
  - scale the one with the lowest cost per play.

**Apply:** change one variable per test round. Keep each round's results in a dated note so you learn across rounds.

## Organic marketing

[[MC 2026-11-18 Hidden Name Marketing]]:
- hide the game name so viewers comment "what game is this?";
- feature one recognizable character;
- test hooks and track comments per view.

The creator gave no figures for reach (unverified).

## Shop design

- [[MC 2026-11-19 Contextual Shop Offers]]: no shop pop-ups on join. Offer items at relevant moments (full inventory, a lost fight).
- [[MC 2026-11-17 Fast Food Menu Shop]]: use fast-food menu hierarchy, with a hero item, clear placement and few choices.
- [[MC 2026-11-06 Mobile Store Layout]]: use the layout principles of successful mobile game stores.

**Apply:** trigger offers from game events with a per-player cooldown, never from `PlayerAdded`. Log the shop as a funnel (opened → viewed item → prompted → purchased) to see which change helped.

## Analytics routines

- [[MC 2026-11-15 Funnel Analytics Setup]]: track step completion and find the drop-offs.
- [[MC 2026-11-18 8am Analytics Report]]: a scheduled 8:00 report covering players, earnings and playtime, with the top 3 fixes.
- [[MC 2026-11-18 Daily Ads Check]]: a daily ad check that writes a desktop note (pause, keep or redesign).

**Verified against the docs:**
- **Onboarding** funnels log a step with `AnalyticsService:LogOnboardingFunnelStepEvent(player, step, stepName)`.
- **Recurring** funnels such as the shop use `LogFunnelStepEvent(player, funnelName, funnelSessionId, step, stepName)`.
- Both calls are server-only and only record in published experiences.
- Drop-offs appear on the Creator Hub Analytics **Funnel** page.

```lua
--!strict
-- Server Script. Our example; untested.
local AnalyticsService = game:GetService("AnalyticsService")
local HttpService = game:GetService("HttpService")

local Funnel = {}

function Funnel.onboarding(player: Player, step: number, name: string)
	AnalyticsService:LogOnboardingFunnelStepEvent(player, step, name)
end

-- one session id per shop visit, so steps group per visit
function Funnel.shopVisit(player: Player)
	local sessionId = HttpService:GenerateGUID(false)
	return function(step: number, name: string)
		AnalyticsService:LogFunnelStepEvent(player, "Shop", sessionId, step, name)
	end
end

return Funnel
```

**Apply:**
- Use the same steps the persona tests flag (see [[MomentumCash - Onboarding Retention and Social Design]]). The tests predict where players drop off; the funnel confirms it.
- For scheduled reports, have the agent read exported numbers and write a fixed-format note. It does not need ad-account logins.

## References

- [Funnel events](https://create.roblox.com/docs/production/analytics/funnel-events) — Roblox Creator Docs · funnel types, logging API, Funnel dashboard
- Video sources: the linked MC records (TikTok, @momentumcash)

Links: [[MomentumCash - Creator Knowledge Hub]] · [[00 Home]]
