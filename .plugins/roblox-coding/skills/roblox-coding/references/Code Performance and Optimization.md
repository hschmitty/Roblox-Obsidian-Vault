---
title: Code Performance and Optimization
date: 2026-12-06
tags: [coding, performance, optimization]
status: researched
---

# Code Performance and Optimization

Measure first, then fix the biggest category. Most Roblox performance problems fall into three types:

- Client out-of-memory crashes.
- Low client frame rate.
- Server CPU overload.

Each has a tool and a short list of known causes. Sources: [[YT - Top Game Performance Tales (RDC 2025)]] (Roblox staff, real incidents) and [[YT - Your Roblox Game Lags and How to Fix It (Crusherfire)]] (measured fixes).

## Order of work

1. Make it work.
2. Smoke-test it on a **real low-end phone**.
3. Frame rate low? Check the render stats (Ctrl+Shift+F2) for draw calls and triangles.
4. Not the scene? Use the MicroProfiler. On a live server, pull HTML dumps from the server.
5. Crashes? Check Developer Console memory **on the device**, plus the crash-rate charts in Creator Analytics, filtered by version.

## Budgets (rules of thumb)

| Budget | Value | Source |
|---|---|---|
| Low-end client memory | Crash risk rises past about 1.4 GB; about 600 MB of content | RDC 2025 |
| Cost per part | about 1 KB of memory | RDC 2025 (reduced since) |
| Scene draw calls | about 500 | Community, via Crusherfire |
| Scene triangles | about 500K | Community, via Crusherfire |
| Incoming network | under about 50 KB/s | Crusherfire; RDC 2025 |

## Known causes and fixes

| Symptom | Cause | Fix |
|---|---|---|
| Memory spike after an update | A loop adds tags or attributes to many parts (they replicate) | Keep server data in Luau tables |
| High PhysicsParts memory | Default or Precise collision fidelity | Box for non-collidable parts, Hull for round shapes; set at edit time, since scripts cannot write it |
| High sound memory | Hundreds of Sound instances parked in SoundService | Create rare sounds when needed; preload frequent ones |
| High texture memory | Unique 1024² textures | 512², atlases, trim sheets |
| Leaking server memory | Old characters never destroyed | `Workspace.PlayerCharacterDestroyBehavior = Enabled`; clean up every connection |
| Too many draw calls | Same mesh imported with different MeshIds; emitters and beams left on | Reuse one MeshId; cull distant effects on the client |
| A heavy repeated prop | One 12,000-triangle model placed hundreds of times | Swap in a low-poly asset; check triangles of repeated props |
| Server CPU from NPCs | Server-side animation poses physics parts | Anchor out-of-range NPCs and disable their Animators; `EvaluateStateMachine = false` on static ones |
| Physics never sleeps | Items placed intersecting other parts | Anchor items no player can reach |
| Replication storm | Resizing welded server parts; server tweens or animations | Make it a client-only visual; tween on clients |
| Many CFrame writes per frame | Setting each part's CFrame one by one | `Workspace:BulkMoveTo(parts, cframes, Enum.BulkMoveMode.FireCFrameChanged)`, about half the cost |
| High update-rate loops | Simulation at 30 Hz or more | Throttle (the *Grow a Garden* fix); use events instead of polling |
| High network | Many unanchored assemblies; chatty remotes | Fewer physics assemblies; Blink or Zap buffers; client interpolation |

## Workspace settings worth setting

- `ClientAnimatorThrottling = Enabled`
- `PhysicsSteppingMethod = Adaptive`
- `PlayerCharacterDestroyBehavior = Enabled`
- `StreamingEnabled` for large maps (`11 LihFolk V2/12 Performance Testing and Debugging/StreamingEnabled QA - Forcing Stream-Out to Catch Nil Bugs.md`)

## Make the worst case testable

- Build a debug command that spawns the maximum state: full rooms, all items, a full server.
- Run it on the cheapest device before every release. *Grow a Garden* found its 45% crash spike this way.

## Mentioned in

- [[Animation Implementation in Luau]]
- [[Audio Implementation in Luau]]
- [[Performance Budgets and Optimization]]
- [[Social Features and Multiplayer Hooks]]
- [[VFX Fundamentals]]
- [[What Every Roblox Game Needs]]

## References

- [[YT - Top Game Performance Tales (RDC 2025)]] · [[YT - Your Roblox Game Lags and How to Fix It (Crusherfire)]]
- `11 LihFolk V2/12 Performance Testing and Debugging/MicroProfiler Guide.md` · `11 LihFolk V2/12 Performance Testing and Debugging/Memory Budgets and Leaks.md` · `11 LihFolk V2/12 Performance Testing and Debugging/Rendering Performance.md` · `11 LihFolk V2/12 Performance Testing and Debugging/Physics Performance.md` · `11 LihFolk V2/02 Luau Scripting/Parallel Luau and Actors.md`

Links: [[Coding MOC]] · [[00 Home]]
