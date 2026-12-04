---
title: Market Intel Infrastructure
date: 2026-12-04
tags: [market-research, tools, data-sources]
status: verified
---

# Market Intel Infrastructure

Phase 0 of the market research project: which Roblox analytics tools exist, which ones work, and the setup now used. The toolkit lives **outside** the vault and OneDrive at `C:\Users\Hayde\Roblox-Market-Intel` (data is ~300 MB). Its README has the full command list. Hub: [[Roblox - Market Intelligence Hub]].

## Repositories investigated (checked 2026-12-03/04, code read, not README claims)

| Repo | Stars · license · last push | What it really does | Verdict |
|---|---|---|---|
| [Sirrseals03/roblox-trend-tracker](https://github.com/Sirrseals03/roblox-trend-tracker) | 0 · **no license** · 2026-12-03 | GitHub Actions collector. ~7.5K games, daily rollups since 2026-10-06, keyword tags (genre/mechanic/theme/niche/formula), passes, badges, thumbnail stats, discovery sorts. Builds a local SQLite db | **Primary history source.** Only candidate with real, fresh history. Read-only use; do not redistribute |
| [IvanKuria/bloxscout](https://github.com/IvanKuria/bloxscout) (+ bloxscout-data) | 3 · MIT · 2026-07-06 | MCP server + hosted dataset for AI agents | Best MCP design, but hosted data stale since July and needs Node. Optional later |
| [erastushs/bloxatlas](https://github.com/erastushs/bloxatlas) | 18 · Apache-2.0 · 2026-06-06 | Web dashboard + API | Hosted API returned HTTP 500; self-hosting needs Supabase + Redis. Rejected |
| [jackzhouqd/roblox-game-stats](https://github.com/jackzhouqd/roblox-game-stats) | 0 · MIT · 2026-09-13 | Small Python live-stats fetcher | Lightweight backup reference; our own `rmi.py` covers it |
| Single-game trackers, unverified parsers, proxy-reliant scripts | — | — | Rejected: narrow or unreliable |
| SEO-spam "Roblox analytics/stats" HTML repos (~70 stars, no code) | — | Download lures | **Never run.** Likely malware |

Paid/closed sites (RoMonitor, Rotrends, RoWatcher) have no public API: usable by hand in a browser only. Zing and SpawnRadar were on the request list and are **not yet checked**.

## Comparison

| Tool | Discovery | Live stats | History | Niche analysis | Screenshots | AI integration | Maintenance |
|---|---|---|---|---|---|---|---|
| Trend tracker | ✅ sorts | ✅ (1–2.5×/day) | ✅ 58 days | ✅ tags | ✅ thumb metrics (images skipped in clone) | via our CLI | ✅ active |
| rmi.py (ours) | ✅ all 26 Charts sorts | ✅ on demand | ✅ from 2026-12-04 | ✅ over tracker | ✅ icons + gallery | CLI for agents | ours |
| BloxScout | ✅ | ⚠️ stale | ⚠️ stale | partial | ❌ | ✅ MCP | ⚠️ |
| BloxAtlas | ✅ | ❌ (500) | ? | partial | ✅ | ❌ | ⚠️ |
| roblox-game-stats | ❌ | ✅ | ❌ | ❌ | ❌ | ❌ | low |

Best overall + best historical + best emerging-discovery: **trend tracker** (through `rmi.py`). Best visual: **rmi.py thumbs**. Best AI/MCP: **BloxScout** (design only; data stale). Best lightweight backup: **rmi.py** own snapshots.

## Architecture

1. `vendor/roblox-trend-tracker`: sparse partial clone (thumbnail images excluded), `git pull` + `python -m tracker build-db` → `tracker.db`.
2. `rmi.py` (stdlib only): one CLI that reads the tracker db and calls Roblox's public endpoints itself (`games.roblox.com/v1/games`, `/games/votes`, `apis.roblox.com/explore-api/v1/get-sorts`, `thumbnails.roblox.com`), storing its own snapshots in `data/rmi.db` and `data/snapshots/*.json`. It throttles to 1 request/s with exponential back-off on 429.
3. `collect.cmd`: own snapshot + tracker refresh. Not yet scheduled (needs the user to run the `schtasks` line in the README).

Why: free, open, minimal dependencies (Python only), two independent sources so each can check the other, and no hosted service to go down.

## Tested (2026-12-03/04)

| Test | Result |
|---|---|
| Discovery (Charts sorts) | ✅ 26 sorts, 918 games in one snapshot |
| Live stats + votes | ✅ batches of 50, matched the Roblox site |
| History | ✅ 58 days, 7,563 games |
| Genre filter (`top --genre`) | ✅ |
| Emerging games (`risers`, `overrep`) | ✅ |
| Thumbnails (`thumbs`) | ✅ real images opened and checked |
| Report (`report`) | ✅ dated markdown brief |
| No fabrication (`verify`) | ✅ tracker readings vs live; visits monotonic |
| Tracker's own tests | 2 errors, both a Windows text-encoding issue in the test code (fixed by `PYTHONUTF8=1`) |

## Validation rules (Phase 9)

1. Every statistic carries its date and source. CCU is a moment-in-time reading; compare averages over 7+ days.
2. Revenue is **not public**. Pass prices are real; developer product prices, sales and DevEx are not. Any earnings figure is a third-party estimate and is labelled so.
3. Growth is measured on the same games across two equal windows, and compared with the whole market's change over the same windows (the market baseline).
4. One viral game is not a trend. A niche is "Growing" only when several unrelated games succeed in it.
5. Tags are keyword-derived: niche sizes are approximate.
6. Sampling fell from ~2.5 to 1 reading/day on 2026-12-01/02: daily averages carry time-of-day bias.
7. Gallery images are the creators' marketing art, not proof of gameplay. Research reference only (see [[Media Attribution and Reuse]]).
8. Respect Roblox terms and rate limits: small, read-only, personal-research collection.

## Run a session

```powershell
cd C:\Users\Hayde\Roblox-Market-Intel
python rmi.py update; python rmi.py snapshot; python rmi.py report
python rmi.py risers --days 7 --max-age 90 --min-ccu 1000
python rmi.py niches --type all --sort growth --min-games 3
python rmi.py game <id or URL> --days 30 --desc
```

## References

- [Sirrseals03/roblox-trend-tracker](https://github.com/Sirrseals03/roblox-trend-tracker) — GitHub repo · primary history
- [IvanKuria/bloxscout](https://github.com/IvanKuria/bloxscout) — GitHub repo · MCP design reference
- [erastushs/bloxatlas](https://github.com/erastushs/bloxatlas) — GitHub repo · rejected
- [jackzhouqd/roblox-game-stats](https://github.com/jackzhouqd/roblox-game-stats) — GitHub repo · backup reference
- [Roblox games API](https://games.roblox.com/v1/games?universeIds=10766972131) — official endpoint · live stats
- [Roblox explore-api get-sorts](https://apis.roblox.com/explore-api/v1/get-sorts) — official endpoint · Charts sorts

Links: [[Roblox - Market Intelligence Hub]] · [[00 Home]]
