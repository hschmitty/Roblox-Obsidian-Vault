---
title: OddBlock Studios - Analytics Pricing and Platform Rules
date: 2026-12-04
tags: [creator-research, oddblockstudios, analytics, monetization, platform-rules]
status: researched
---

# OddBlock Studios - Analytics Pricing and Platform Rules

Seven videos about running a live game: reading the funnel, pricing, cutting unused features, and three pieces of Roblox news. The news was checked independently (see [[OddBlock Studios - Claims and Verification]]). Two items were confirmed and one was partly confirmed.

## Creator's methods

- **Drop-Off Method** ([[OB 2026-11-20 Drop-Off Method]]): have Claude open Creator Hub analytics, find the step where players leave, then play that exact moment in Studio and suggest fixes. His first game lost 34% of players before the opening cutscene ended (his own funnel, unverified), so they removed it.
- **Price in Minutes of Play** ([[OB 2026-11-13 Price in Minutes of Play]]): convert every price into minutes of play, and reprice so a player can afford something before the typical quit time.
- **Ghost Feature Test** ([[OB 2026-11-21 Ghost Feature Test]]): list every button nobody clicks, item nobody buys and area nobody visits, and remove them.
- **Chrome Takeover for Busywork** ([[OB 2026-11-21 Chrome Takeover for Busywork]]): Claude drives the browser to check analytics, read reviews, rewrite the description and post the update log, then sends one summary.

## Platform news (checked)

| News | Status | What we found |
|---|---|---|
| Free trials for game passes ([[OB 2026-11-20 Free Trials for Game Passes]]) | ✅ | Opt-in from Nov 18, live for players Dec 2, 2026. One trial per pass per player, for one session of at least an hour, through a Try button in the shop. Off by default; set in Creator Hub under Monetization > Shop > Free Trials. Roblox asks creators to make sure pass code does not grant permanent items during a trial. Whether a trial survives teleports was not answered |
| Highly engaged player requirement lowered to 100 ([[OB 2026-11-19 Highly Engaged Player Requirement Lowered]]) | ◑ | 500 → 250 (Aug 2026) → 100 (announced at RDC 2026 for November), from secondary write-ups. His Creator Hub screen shows a "Reach 100 highly engaged players" step. "Updates hourly" is unverified |
| Senate bill and hearing ([[OB 2026-11-18 Roblox Is Not Getting Banned]]) | ✅ | Hawley and Durbin introduced S. 5723 on Nov 16, 2026, about forced arbitration in child exploitation cases. A Judiciary subcommittee hearing on Roblox took place Nov 17; the CEO declined to attend. No vote yet. Nothing changes for developers today |

## Apply to your coding and Roblox development

1. **Instrument the first session before launch.** Log one funnel event per onboarding step and per shop step, then fix the step with the biggest drop first. One change, then measure again. See *Analytics and Funnels* (LihFolk V2) and [[Onboarding and First Session]].
2. **Price developer products by time saved.** If a typical session is 20 minutes, the cheapest useful product should save a meaningful part of that. Repeatable products (currency, boosts, revives, rolls) earn more than one-time passes; see [[Monetization Patterns]].
3. **Make passes trial-safe before opting in.** During a trial, give only session effects (speed, faster gun). Never grant permanent items, currency or saves from pass ownership alone. Check the current Roblox docs for how a trial shows up in code before relying on it. See *Game Passes* (LihFolk V2).
4. **Choose trial passes that pay off in one session.** A speed boost sells in an hour; a pass that pays off over a week does not.
5. **Reach the highly engaged player bar early.** Until a game reaches it, under-16 players may not see it. Plan the first-week marketing push around this. See *Publishing an Experience* (LihFolk V2).
6. **Build for child safety by default.** Chat filtering, no off-platform links, and honest marketing. The legal pressure in the news makes this more important, not less: *Marketing to Kids and Teens - Age Rules and Paid-Promo Disclosure* (LihFolk V2).
7. **Remove ghost features.** Fewer buttons make the first 10 seconds clearer.

## References

- [Roblox DevForum: Introducing pass free trials](https://devforum.roblox.com/t/introducing-pass-free-trials/4995943) — official announcement
- [Roblox: Passes](https://create.roblox.com/docs/production/monetization/passes) — official docs
- [Senate Judiciary: Durbin release on S. 5723](https://www.judiciary.senate.gov/) — official site · bill and hearing
- [[OddBlock Studios - Claims and Verification]] — all checks with sources

Links: [[OddBlock Studios - Creator Knowledge Hub]] · [[OddBlock Studios - Video Index]] · [[00 Home]]
