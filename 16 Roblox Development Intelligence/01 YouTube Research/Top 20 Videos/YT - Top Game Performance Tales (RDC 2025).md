---
title: YT - Top Game Performance Tales (RDC 2025)
date: 2026-12-06
tags: [dev-intelligence, youtube, performance, memory, profiling]
status: researched
---

At RDC 2025, a Roblox performance engineer and a Studio product manager walk through how *Dead Rails* and *Grow a Garden* found and fixed real crashes and lag at more than a million concurrent players. The findings:

- Physics parts that never sleep.
- A server loop that put tags and attributes on every part, which sent the client crash rate from 3–4% to 45%.
- A 12,000-triangle coconut.

The talk ends with five tips and a list of new tools. It is the most concrete **performance** source found, because every lesson comes from a measured incident.

## Source

| Field | Value |
|---|---|
| Video | [Top Game Performance Tales](https://www.youtube.com/watch?v=rwLEnBtXr30) |
| Channel | Roblox (official, RDC 2025) |
| Published | 2025-09-26 |
| Views | 70,078 (2026-12-06) |
| Length | 39 min |
| Transcript | Full auto-generated English captions read (7,032 words) |

## Why it was selected

The evidence is first-hand: Roblox staff diagnosed live incidents in the two biggest games of 2025, with the teams' permission. Each lesson maps to a tool we can use today.

## Main techniques (timestamps)

- **03:49 The three common problems:**
  - Client out-of-memory crashes.
  - Low client frame rate.
  - Server CPU overload.
- **04:37 Memory:**
  - The crash rate climbs once a low-end device passes about **1.4 GB**, and "a big chunk" of players are still on 2 GB devices.
  - Measure on a **real device** with the Developer Console. PC readings differ from phones.
  - The Luau heap inspector finds unparented instances (leaks).
- **05:53 Frame rate:**
  - If the game is not CPU-bound, the cause is scene complexity, which shows in the render stats.
  - For CPU, the MicroProfiler can pull **HTML dumps from live servers**.
  - The usual hot spots are physics, animations running on the server, your own scripts, and occasionally engine regressions (report those on the DevForum).
- **07:45 *Dead Rails*: server CPU from NPCs.**
  - Server-side NPC animation also poses each NPC's physics parts.
  - Fix: anchor zombies outside combat range and disable their Animators, a radius cull that roughly halved server CPU.
- **10:09 *Dead Rails*: about 400 physics parts that never sleep.**
  - The cause was authoring errors, such as a gun placed slightly inside a table that never settles.
  - Fix: anchor any physics item no player can reach, instead of hand-fixing every placement.
  - Roblox added an API to query awake and asleep parts as a result.
- **12:59 *Dead Rails*: the liquid system.**
  - Resizing a server part that is welded to an assembly makes the **whole assembly recalculate and replicate again**.
  - Fix: the droplets became a client-only effect.
- **14:29 *Grow a Garden*: server CPU.** Plant growth updated 30 times a second. The team throttled it by skipping frames.
- **16:34 *Grow a Garden*: the crash cliff.**
  - Low-end devices have about **600 MB** to work with, and each part costs about **1 KB**. Mega gardens contain thousands of parts.
  - A build pushed 10 hours before a big surge raised the crash rate from the usual **3–4% to 45%**.
  - Cause: a server loop added tags and attributes to every part for data that belonged in Luau tables. They replicated, so clients stored it too.
  - It was found by spawning one to five gardens with debug tools on old real devices until it crashed.
- **18:26 The coconut of doom:** a fully modeled coconut of 12,000 triangles (a Roblox sphere is about 432), placed hundreds of times. It was replaced with a ball.
- **19:14 Five tips:**
  1. Make the worst case testable in Studio (spawn tools).
  2. Test early and often on real hardware.
  3. Read the client crash-rate charts in Creator Analytics.
  4. Learn the tools.
  5. Ask for help (post MicroProfiler dumps on the DevForum).
- **22:40 Tool changes:**
  - Parts, tags and attributes now use less memory, and physics parts get their own memory category.
  - MicroProfiler dumps are about 5x smaller and include network data. Two dumps can be diffed as flame graphs in the browser, and a new memory mode was added.
  - Analytics can be filtered by place version (promised for the end of 2025), with new crash-rate charts.
  - Studio overlays show heat maps of triangle density, draw calls and overdraw.
  - Planned: scene analysis tools, testing on real devices and remote debugging.
- **28:45 Q&A:**
  - The order of work: make it function, smoke-test on a real device, check frame rate, check the stats screen for scene complexity, then the MicroProfiler.
  - Merging part-built maps into a few meshes saves memory because each part has a background cost.
  - Events with hundreds of players should aim to fit replication into about 40–50 KB/s.

## Key takeaways

1. **Memory is the crash risk on phones.** Budget about 600 MB of content for low-end devices and measure on a real one.
2. **Everything you put on an instance replicates and costs memory.** Server-only data goes in Luau tables, never in tags or attributes on thousands of parts.
3. **Sleep or anchor** physics that no player can touch, and never resize welded server parts every frame.
4. **One bad asset can sink a scene.** Check the triangle count of anything placed many times.
5. **Build a worst-case spawn tool** before launch so a stress test takes one click.

## Practical applications (Roblox)

- **Debug command** (Studio only, or admin-gated): spawn the maximum state (every room at full mess, all players' items). Read the Developer Console memory on the cheapest phone available.
- **Performance checks before each release:**
  - Physics parts awake when no player is near.
  - Server animation on NPCs out of range.
  - Attributes or tags added in loops.
  - Triangle count of any prop placed more than 50 times ([[Performance Budgets and Optimization]]).
- After each release, compare the client crash rate by version in Creator Analytics.
- The scene analysis tooling now exists: SceneAnalysisService is listed among Roblox Studio's assistant skills (2026-12-06).

## Weaknesses or outdated information

- The numbers (1.4 GB, 600 MB, 1 KB per part) are rules of thumb from the talk. Memory costs dropped after these incidents.
- Several tools were promised for the end of 2025. Check which ones shipped before planning around them.
- No code is shown. The talk is diagnostic stories rather than a step-by-step method.

## How it improves our games

Clean the Party! scales with mess: many items per room, times rooms, times players. That is the *Grow a Garden* risk profile.

1. Add a worst-case mess spawn command and check memory on a phone.
2. Audit `MessService` and `WorldBuilder` for per-part attributes. There are 57 SetAttribute, AddTag and CollectionService uses across 13 files (repo grep, 2026-12-06); none has been checked against this rule yet.
3. Check the triangle counts of repeated mess props.

Confidence: **Source-backed**. Our own memory numbers are **Pending** until measured on a device.

## Scores (1–5)

Technical 5 · Practical 5 · Depth 4 · Credibility 5 · Modern 5 · Demonstrated results 5 · Unique 5 · Applicable 4 · **Total 38/40**

## References

- [Top Game Performance Tales | RDC 2025](https://www.youtube.com/watch?v=rwLEnBtXr30) — official RDC talk · incident case studies and tools
- Related vault notes: [[Code Performance and Optimization]] · `11 LihFolk V2/12 Performance Testing and Debugging/Developer Console and Stats.md` · `11 LihFolk V2/12 Performance Testing and Debugging/Client Zone Culling for Interiors and Cities.md` · `11 LihFolk V2/Skill - Roblox Performance Audit.md`

Links: [[Top 20 Roblox Development Videos]] · [[Roblox Development Intelligence - Master Index]] · [[00 Home]]
