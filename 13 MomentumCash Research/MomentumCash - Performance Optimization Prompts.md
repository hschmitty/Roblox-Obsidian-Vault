---
title: MomentumCash - Performance Optimization Prompts
date: 2026-12-03
tags: [creator-research, momentumcash, performance, optimization, mobile]
status: researched
---

# MomentumCash - Performance Optimization Prompts

Three videos ask the agent to find and fix what slows the game down. That means the heaviest models, and testing on low-end phones. The advice is mostly right, but one part conflicts with Roblox's official guidance (merging parts). Below, each tip is checked against the Creator Docs and turned into a concrete Studio step. Related notes: [[Performance Budgets and Optimization]], [[Code Performance and Optimization]], [[Mobile Console and Responsive UI]].

## Creator's prompts

- [[MC 2026-11-22 Find Slow Models]]:
  - find every model that slows the game;
  - simplify collisions, remove unneeded shadows, add LOD for distant objects and combine static parts;
  - log results before and after.
- [[MC 2026-11-06 Top 10 Heaviest Models]]: optimize the 10 heaviest models without changing how they look.
- [[MC 2026-11-17 Low-End Phone Checklist]]: a low-end phone checklist (FPS, memory, effects, UI).

## Checked against the docs

| Creator tip | Roblox docs say | Verdict |
|---|---|---|
| Simplify collisions | Use Box fidelity for small objects, Box or Hull for medium ones, and invisible simple parts for large complex objects. Turn off CanCollide, CanTouch and CanQuery where not needed. Precise is the most expensive. | ✅ Supported |
| Remove unnecessary shadows | Turn off CastShadow on small or distant parts. This may cause shadow artifacts. Limit shadows on moving objects and lights. | ✅ Supported |
| LOD for distant objects | Use instance streaming (StreamingEnabled) and set distant world models' LevelOfDetail to SLIM. | ✅ Supported (the Roblox mechanism is SLIM) |
| Combine static parts | The page recommends **instancing** (reusing the same mesh asset ID) and does not recommend merging parts. Too many parts in one Model can trigger more FastCluster rebuilds. | ⚠️ Partly. Prefer instancing; don't merge blindly |
| Before and after logs | Measure with the MicroProfiler and the Developer Console | ✅ Good practice |

## Apply to your coding and Roblox development

1. **Measure first.** Record frame time (MicroProfiler) and client memory (Developer Console) at 2–3 fixed spots in the map. Save the numbers in a file the agent can compare against.
2. **Audit with a script.** Have the agent write a Studio command-bar script that lists models by triangle and part count, and parts with `CollisionFidelity = PreciseConvexDecomposition` or `CastShadow = true` under a size threshold.
3. **Change the invisible things first.** Collision fidelity, CanTouch, CanQuery and shadows on tiny parts don't change the look, which matches the "without changing appearance" brief.
4. **Reuse meshes.** Duplicate MeshParts that share an asset ID instead of importing near-identical copies.
5. **Low-end check.** Use the Studio Device Emulator, plus at least one real low-end phone. Particles and transparent UI layers are the usual problems.

## References

- [Improve performance](https://create.roblox.com/docs/performance-optimization/improve) — Roblox Creator Docs · collision, shadows, instancing, SLIM
- [Instance streaming](https://create.roblox.com/docs/workspace/streaming) — Roblox Creator Docs · StreamingEnabled and level of detail
- [CollisionFidelity enum](https://create.roblox.com/docs/reference/engine/enums/CollisionFidelity) — Roblox Engine API · fidelity values
- Video sources: the linked MC records (TikTok, @momentumcash)

Links: [[MomentumCash - Creator Knowledge Hub]] · [[00 Home]]
