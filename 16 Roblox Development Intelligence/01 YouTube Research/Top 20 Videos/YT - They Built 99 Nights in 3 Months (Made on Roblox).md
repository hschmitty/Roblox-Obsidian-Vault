---
title: YT - They Built 99 Nights in 3 Months (Made on Roblox)
date: 2026-12-06
tags: [dev-intelligence, youtube, postmortem, live-ops, playtesting]
status: researched
---

The first episode of Roblox's "Made on Roblox" show: a long interview with Grandma's Favourite Games (Matt, Cameron/Viridial, Alec/Cracky4), makers of [[99 Nights in the Forest]], plus a playthrough with a first-time player. It is the best **postmortem** in this set because it covers failures (Parkour Tower, a scrapped crafting system), how they tested, their soft launch to about 1 million concurrent players, weekly-update burnout, and what happened when they stopped updating for six weeks.

## Source

| Field | Value |
|---|---|
| Video | [They built 99 Nights in 3 months… it blew up overnight · Made on Roblox #1](https://www.youtube.com/watch?v=hohwBQGQO7c) |
| Channel | Roblox Creators (official) |
| Published | 2026-09-30 |
| Views | 32,082 (2026-12-06) |
| Length | 52 min, 19 chapters |
| Transcript | Full manual subtitles read (13,367 words) |

## Why it was selected

99 Nights in the Forest was the platform's biggest new hit of 2025. The interview gives first-hand detail on design decisions, testing method and live ops, which complements the vault's game profile (built from observation only).

## Main techniques and facts (timestamps)

- **05:18 Lobbies: keep them small.** Little clutter between joining and playing, or players drop before the game starts. Their lobby averages about 1.5 minutes, and other games copied its template.
- **07:00 Failure, Parkour Tower:** the right category, but they altered default Roblox movement (portals instead of ladders). Players wanted **unmodified Roblox controls**.
- **09:20 Success, Mall Tycoon:** in a tycoon wave where everyone builds the same jigsaw, letting players customise their tycoon was enough difference to reach the top 10 (65k peak in 2021).
- **15:20 Design details seen in play:**
  - The map is **procedurally generated every run**, so counts (trees, rocks) can be fine-tuned for weeks.
  - Day one is the most polished part.
  - A random event (frogs and others) arrives around day 3.
  - Every craftable item is meant to be useful ("no junk").
  - A trader works as a **catch-up mechanic**.
  - Some programmer art was kept because it reads clearly: blue wood means wet.
- **20:16 Visibility has limits:** they moved a quest NPC closer and gave it a big exclamation mark; the first-time player still barely looked at it.
- **25:49 Solo vs group:** early solo testers disliked the game while groups "had a blast", so they had to make it enjoyable alone.
- **26:35 Feedback bias:**
  - Developers judge from one angle; fans flatter or over-criticise.
  - **The most honest data comes from watching players who don't know they are watched.** Their script hides the developer from the leaderboard as an invisible ghost in live servers, to see where players get stuck or leave.
- **28:10 A big swing that failed:** a roguelike crafting bench (pick 1 of 3 recipes). They scrapped it after about 50 confused players. Ignore "other games don't do it this way" only until many real players stumble.
- **29:45 Familiar plus new:** the sack mechanic was transplanted from Dead Rails, so players knew the genre at once; third-person physics dragging was new.
- **32:08 Soft launch:** no hype, some ads and a trickle of players. A week later it doubled daily, reaching about 1M concurrent players while the team was on holiday.
- **34:00 Weekly updates at a cost:** releases timed for US players (3–5 am New Zealand time), all-nighters, sloppy updates and some data-loss incidents ("testing with our two million testers").
- **36:01 The six-week break:** burnout led to a hiatus, and **the game trended up during it**. A strong core loop sustains itself, and stepping back exposed bloat. Updates now come every two weeks, tie loose ends together, and go through good testers first.
- **38:28 Backlog-driven updates:** a list of about 50 wanted features; each cycle takes what fits. Community requests (pet taming, making rescued kids useful) sit beside their own vision. Plan each update early in the cycle, not two days before release.
- **47:01 Advice:** many projects fail; scope small; find the fun in weeks, since Roblox is trend-driven and a long build can miss the moment. Three months already counts as long on Roblox; growth comes from years of updates afterwards.

## Key takeaways

1. A familiar genre core plus a few new mechanics is their formula: copy what players already understand, innovate elsewhere.
2. Test with groups *and* solo players; trust observed behaviour over stated opinions.
3. Soft-launch with ads, then scale updates; a strong core loop survives a break better than sloppy weekly updates.
4. Procedural layouts make tuning cheap.

## Practical applications (Roblox)

- Build a Studio-only or admin-only **ghost observer**: hidden from the leaderboard, invisible, can follow players in live servers. Log where new players stop.
- Keep default Roblox movement unless the twist *is* the game.
- Put generated content counts in a config table so tuning needs no rebuild ([[YT - How Top Studios Use Analytics and Experimentation (RDC 2025)]] runtime configs).
- Keep a live-ops backlog and a fixed release slot timed for the main audience's evening (e.g. US).

## Weaknesses or outdated information

- Hindsight story from a team that hit an exceptional outcome; luck and timing are acknowledged but can't be separated out.
- No numbers on retention or monetization.
- Hiding from the leaderboard to observe players raises privacy expectations; keep it to watching gameplay, never chat logging. *Our note, not the speakers'.*

## How it improves our games

Clean the Party! should playtest both solo and with a group, and add a hidden observer mode for live servers. A procedurally varied mess layout (already partly random via P-007) can be tuned from a config table. A soft launch with a small ad budget fits the funnel-data plan. Confidence: **Source-backed** (developer testimony); transfer is **Hypothesis**.

## Scores (1–5)

Technical 2 · Practical 4 · Depth 4 · Credibility 5 · Modern 5 · Demonstrated results 5 · Unique 5 · Applicable 4 · **Total 34/40**

## References

- [They built 99 Nights in 3 months… it blew up overnight · Made on Roblox #1](https://www.youtube.com/watch?v=hohwBQGQO7c) — official Roblox Creators interview · postmortem of 99 Nights in the Forest
- Related vault notes: [[99 Nights in the Forest]] · `11 LihFolk V2/32 Case Studies of Top Roblox Games/Case Study - 99 Nights in the Forest.md` · [[Live Ops and Update Cadence]] · [[Core Gameplay Loops]]

Links: [[Top 20 Roblox Development Videos]] · [[Roblox Development Intelligence - Master Index]] · [[00 Home]]
