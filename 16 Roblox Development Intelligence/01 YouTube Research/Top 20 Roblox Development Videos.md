---
title: Top 20 Roblox Development Videos
date: 2026-12-06
tags: [dev-intelligence, youtube, ranking, moc]
status: researched
---

The ranked list of the most valuable Roblox development videos found on 2026-12-06, scored on value rather than views.

- **18 videos** were analyzed from full transcripts and scored on eight criteria.
- **2 slots are pending**, because YouTube rate-limited their captions (HTTP 429) and the limit was not bypassed.
- The top of the list is official RDC talks with real incident data. The most-viewed video (768K) ranks 13th, and a 179K-view beginner video ranks last.

## How the videos were found

1. **Search:** yt-dlp metadata searches (no media downloads) for Roblox development topics, plus the upload lists of the official Roblox and Roblox Creators channels, filtered by title. The tools are in `C:\Users\Hayde\Roblox-Dev-Research\tools\`: `yt_search.py`, `yt_channel.py` and `yt_meta.py`.
2. **Shortlist:** 50 candidates, with metadata saved (date, views, length, chapters, description).
3. **Transcripts:** English captions only (`tx_fetch.py`), turned into compact timestamped text.
  - They are stored **outside the vault** in `Roblox-Dev-Research\transcripts\` because the text is copyrighted.
  - Notes paraphrase and use at most one short quote per source.
4. **Scoring:** each video was scored 1–5 on the brief's eight criteria after reading the whole transcript. Ties are broken by Applicable, then Credibility, then Modern.

| Criterion | What earns a 5 |
|---|---|
| Technical | Correct, specific engine detail (APIs, settings, numbers) |
| Practical | Can be acted on this week |
| Depth | Explains why, not just what |
| Credibility | Speakers shipped hits or built the engine; claims can be checked |
| Modern | Matches the platform in 2026 |
| Demonstrated results | Before-and-after numbers or shipped outcomes |
| Unique | Not available in the docs or other videos |
| Applicable | Fits our projects (Clean the Party!, future games) |

## Ranking

| # | Video | Channel | Published | Topic | Score |
|---|---|---|---|---|---|
| 1 | [[YT - How Top Studios Use Analytics and Experimentation (RDC 2025)]] | Roblox | 2025-09 | Analytics, A/B tests | 38 |
| 2 | [[YT - Top Game Performance Tales (RDC 2025)]] | Roblox | 2025-09 | Memory, physics, crashes | 38 |
| 3 | [[YT - What Drives Discovery (RDC 2026)]] | Roblox | 2026-10 | Discovery algorithm | 36 |
| 4 | [[YT - Your Roblox Game Lags and How to Fix It (Crusherfire)]] | Crusherfire | 2025-07 | Optimization how-to | 35 |
| 5 | [[YT - Tracking Funnel and Economy Events (Roblox Creators)]] | Roblox Creators | 2024-07 | Funnels, economy events | 34 |
| 6 | [[YT - They Built 99 Nights in 3 Months (Made on Roblox)]] | Roblox Creators | 2026-09 | Hit postmortem, testing | 34 |
| 7 | [[YT - Sell Developer Products with ProfileStore (Rileybytes)]] | Rileybytes | 2025-01 | Secure receipts | 33 |
| 8 | [[YT - The Retention Playbook (RDC 2025)]] | Roblox | 2025-09 | Retention | 32 |
| 9 | [[YT - Using UI Frameworks to Conquer Code Complexity (RDC 2024)]] | Roblox | 2024-09 | UI architecture | 32 |
| 10 | [[YT - Mobile UI UX for Roblox (Roblox Creators)]] | Roblox Creators | 2023-02 | Mobile UI/UX | 31 |
| 11 | [[YT - The Power of Social (RDC 2024)]] | Roblox | 2024-09 | Social features | 30 |
| 12 | [[YT - Onboarding Essentials (Roblox Creators)]] | Roblox Creators | 2023-08 | First session | 29 |
| 13 | [[YT - How Big Studios Develop on Roblox (Leif)]] | Leif | 2025-05 | Pro toolchain | 29 |
| 14 | [[YT - Finding Your Art Direction (RDC 2024)]] | Roblox | 2024-09 | Art, lighting, color | 27 |
| 15 | [[YT - How Modern Roblox UI Actually Works (Leif)]] | Leif | 2026-01 | React Luau | 27 |
| 16 | [[YT - How to Actually Use VFX in Roblox (Develuper)]] | Develuper | 2026-03 | VFX | 26 |
| 17 | [[YT - How I Made 9000 Assets (HollyHollers)]] | HollyHollers | 2025-11 | Asset pipeline | 26 |
| 18 | [[YT - Making Good UI is Easy (ByteBlox)]] | ByteBlox | 2024-07 | UI basics | 22 |
| — | Mastering Monetization: Lessons from Top Creators (RDC 2026) | Roblox | 2026-10 | Monetization | pending |
| — | My Roblox Game Makes $119,300/mo (Tizzy RBLX) | Tizzy RBLX | 2026-07 | Revenue breakdown | pending |

### The two pending slots

Their captions returned HTTP 429 twice on 2026-12-06. Using other player clients to get around the limit was refused and is not to be tried. They are **not analyzed and not scored**; only the metadata below is known.

- [Mastering Monetization: Lessons from Top Creators | RDC 2026](https://www.youtube.com/watch?v=hoMbv_R8AMU):
  - 30 min, 9,058 views.
  - Chapters: monetization framework, new commerce tools, ads and rewarded video, ads performance data, creator panel, Q&A.
- [My Roblox Game Makes $119,300/mo (38K CCU, here's how)](https://www.youtube.com/watch?v=LZOohZHsJus):
  - 23 min, 440,992 views.
  - Chapters: game producer role, talent, execution, optimization and UX, core design, data-driven development, mindset.
  - The revenue figure in the title is **self-reported and unverified**.
- **Next step:** one plain retry of `tx_fetch.py` on a later day. If it still fails, put the reserve [Mastering Monetization: Turning Creativity into Revenue | RDC 2025](https://www.youtube.com/watch?v=MJ-zYfL10Ew) in the monetization slot.

## Creators

| Creator | Strength | Watch out for |
|---|---|---|
| Roblox (RDC talks) | Engine-level data, real incidents from top games, new APIs | Low views; features announced "by end of year" may have slipped |
| Roblox Creators (Level Up) | Official checklists, roundtables with shipped developers | 2023 episodes predate AnalyticsService funnels and newer APIs |
| Leif | Huge reach; modern pro tooling explained simply | Claims of past results are not shown |
| Crusherfire | Measured optimization with numbers from the MicroProfiler | Community budgets presented as rules |
| Rileybytes | Edge cases in data and receipts | Depends on earlier parts of the series |
| Develuper, HollyHollers | Recent VFX and asset pipelines | Networking advice (VFX); outdated limits (assets) |
| ByteBlox | Beginner entry point | A factual slip; mouse-only feedback |

## Considered and not selected

These 30 were judged from **metadata only** (title, chapters, length, date, views), not from transcripts.

- **Superseded by a newer talk on the same topic:**
  - The Science of Game Discovery (RDC 2025): by the RDC 2026 discovery talk.
  - Using Roblox Tools to Improve Performance (RDC 2024): by Performance Tales (RDC 2025).
  - Monetizing a Roblox Experience (2023, 66 min) and Mastering Monetization (RDC 2025): by the pending RDC 2026 talk.
- **Strong reserves for the next batch:**
  - Finding Success with your LiveOps Strategy (RDC 2024).
  - Mastering Server Authority to Build Competitive Multiplayer Games (RDC 2026).
  - Reach Every Player: Optimizing for Cross-Platform (RDC 2025).
  - Deep Systems, Deep Engagement (RDC 2026; RPG-specific).
- **Older Level Up episodes:**
  - Designing Player Progression (2021) and Designing Quests, Achievements and Dailies (2021): dated.
  - UI/UX Essentials (2023): overlaps the mobile roundtable.
- **Narrow or overlapping tutorials:**
  - SmoothDamp for UX.
  - Your GUI is Boring (ByteBlox).
  - Tweening Is Holding You Back and Spring Module realism (springs, covered by Ripple).
  - Exploiters Can Hack Your Dev Products (8 min; covered by the receipts note).
  - Underrated Modules (covered by the GitHub research).
  - GnomeCode funnel analytics (covered by the official funnel video).
  - Suphi project structure (2021).
  - Roblox Game Monetization Explained Like You're 5 (overlaps the pending Tizzy video).
- **Not Roblox-specific, kept as cross-engine references:** How Video Game Economies are Designed (Game Maker's Toolkit) and Juice it or lose it (2012).
- **AI workflow:** Stop Making AI SLOP in Roblox and The Rojo + Claude Setup Pros Use (62 min). Both are relevant to how we work but were outside the brief's topic list.
- **Asset and animation basics:**
  - 4 Essential Blender Tips, and How to Import Mesh from Blender with Textures (overlap the 9000 Assets note).
  - Roblox Animation in Blender: Full Beginner Guide (2026) and Make Your Roblox Animations Feel REAL (2026): **gap candidates**, see below.
- **Other:**
  - How to Make High CTR Thumbnails (covered by [[Thumbnails Icons and Titles]]).
  - These Weird Optimizations Made Our Game Run 10x FASTER (547K views; a reserve for performance).

## Patterns

- **Views did not predict value.** The top five average 37K views, and the bottom five average 147K.
- **Official talks carry the data:** every incident number and platform metric came from RDC. Independent creators win on step-by-step implementation (Crusherfire, Rileybytes).
- **Recency matters most for discovery, analytics and monetization**, where the platform changes yearly. UI and art fundamentals age slowly.

## Gaps

- **Audio and animation:** no audio-design or animation video made the list. Candidates for the next batch are the two 2026 animation videos above. Until then, the master guides rely on the vault's [[What Makes a Sound Satisfying]] and [[Animation Principles for Roblox]].
- **Live ops and combat feel:** not covered by any analyzed video.
- **Limitations:**
  - All but two transcripts are auto-generated.
  - Slides and on-screen code were not seen.
  - Speakers' numbers are their own claims.

## References

- Per-video sources are listed in each linked note.
- Comparisons between sources: [[YouTube Tutorial Comparisons]]

Links: [[Roblox Development Intelligence - Master Index]] · [[00 Home]]
