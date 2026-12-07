---
title: YT - Your Roblox Game Lags and How to Fix It (Crusherfire)
date: 2026-12-06
tags: [dev-intelligence, youtube, performance, optimization]
status: researched
---

A 39-minute optimization walkthrough on a real project, organized by what you see in the Developer Console and the render stats:

- **Memory:** physics, sounds, storage location, textures.
- **Frame rate:** draw calls, culling, batching, LOD, humanoids, BulkMoveTo.
- **Network:** assemblies, buffers, no server tweens or animations.

It includes before and after numbers measured in the MicroProfiler and quotes the Roblox docs. It is the best **practical companion** to [[YT - Top Game Performance Tales (RDC 2025)]].

## Source

| Field | Value |
|---|---|
| Video | [Your Roblox Game LAGS (and how to fix it)](https://www.youtube.com/watch?v=YWyJHwynM1M) |
| Channel | Crusherfire (15K subscribers) |
| Published | 2025-07-25 |
| Views | 76,019 (2026-12-06) |
| Length | 39 min (sponsor segment 00:13–01:42), 21 chapters |
| Transcript | Full auto-generated English captions read (7,503 words) |

## Why it was selected

Each fix comes with the setting to change, how to find offenders, and a measured result. That is rare among Roblox optimization videos, most of which only list tips.

## Main techniques (timestamps)

- **01:42 Physics memory:**
  - Open the Developer Console (F9), then Memory, then the place's PhysicsParts.
  - CollisionFidelity Default and PreciseConvexDecomposition cost the most memory; Box and Hull the least.
  - Find offenders with Studio's collision-fidelity visualization or by filtering the Explorer on the property.
  - Use Box for anything players cannot collide with, and Hull for round shapes. For complex shapes, make the mesh non-collidable and build collision from simple parts.
  - His project shows 420 MB here; worry as it nears 1 GB.
  - The description adds that PreciseConvexDecomposition can end up with fewer hulls than Default once computed.
- **09:03 Sound memory:**
  - Hundreds of Sound instances parked in SoundService all load into memory.
  - Keep sound IDs in code instead: create the sound, play it, destroy it. His sound memory is 58 MB.
- **11:39 Storage:** anything clients don't need yet (for example maps loaded later) goes in ServerStorage, not ReplicatedStorage. That saves client memory and join time.
- **12:33 `Workspace.PlayerCharacterDestroyBehavior = Enabled`:** characters and players are actually destroyed when removed, so their connections stop leaking memory.
- **13:41 Texture memory:**
  - A 1024² texture costs 4x the memory of a 512².
  - Use atlases and trim sheets.
  - Compressing before upload saves no memory, because Roblox transcodes images (quoted from the docs).
- **16:05 Draw calls:**
  - Read Ctrl+Shift+F2 for the scene draw count.
  - A community budget of about **500 draw calls and 500K triangles**. Thousands of draw calls means trouble.
- **17:15 Occlusion culling misses** NPC characters, grass, particle emitters, beams and trails. Every emitter and every beam costs its own draw call, even with a shared texture.
- **18:55 Manual culling:**
  - A client service turns off distant particles, beams and lights.
  - A low-fidelity mode turns shadows off (ShadowMap with GlobalShadows off means zero shadow draw calls).
  - Overlapping transparent decals cause overdraw.
- **21:31 Batching:**
  - Meshes with the same MeshId are drawn together.
  - Identical meshes imported separately get different IDs and break batching.
  - Reusing one door mesh mirrored cut his container draw calls by 50%. Truck tyres had the same problem.
- **24:07 RenderFidelity Automatic** gives distance LOD (full detail under 250 studs, medium to 500, low beyond). Performance mode is cheaper but may look worse. Avoid Precise except on characters.
- **26:38 Humanoids:**
  - Static NPCs: `EvaluateStateMachine = false`.
  - Moving NPCs: disable the states they never use.
- **27:50 BulkMoveTo:**
  - Client-side spinners are synced by a server start time.
  - Setting each CFrame took 0.49 ms. BulkMoveTo was about 0.36 ms, and with `Enum.BulkMoveMode.FireCFrameChanged` it was 0.255 ms, about half the per-part cost.
- **32:00 Workspace settings:** `ClientAnimatorThrottling = Enabled` (distant animators update less often) and `PhysicsSteppingMethod = Adaptive`.
- **33:07 Network:**
  - Keep overall incoming data **under about 50 KB/s**.
  - Unanchored assemblies drive replication, so avoid physics where it isn't needed.
  - Custom NPC replication with buffers and client interpolation cut one game from about 310 KB/s to about 5 KB/s (DevForum case he cites).
  - Never tween, animate or CFrame-update visual objects on the server; let clients do it.

## Key takeaways

1. **Measure first:** use the Developer Console memory categories, Ctrl+Shift+F2 draw calls and triangles, and the MicroProfiler.
2. **The cheapest wins:**
  - Box or Hull collision.
  - Shared MeshIds.
  - RenderFidelity Automatic.
  - Sounds created when needed.
  - Three Workspace settings.
3. **Visual motion belongs on the client**, synced by a server timestamp. The server sends state, not frames.

## Practical applications (Roblox)

- A pre-release check with targets:
  - Scene draw calls under 500 and triangles under 500K on the busiest view.
  - Incoming network under 50 KB/s with a full server.
  - Physics-part memory trending well under 1 GB.
- A client spinner pattern with BulkMoveTo (untested snippet):

```lua
--!strict
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local spinners: { BasePart } = {} -- filled from tagged parts on the client
local baseCFrames: { [BasePart]: CFrame } = {}

RunService.Heartbeat:Connect(function()
	-- absolute server time: every client computes the same angle
	local t = Workspace:GetServerTimeNow() % 3600
	local parts, cframes = table.create(#spinners), table.create(#spinners)
	for _, part in spinners do
		table.insert(parts, part)
		table.insert(cframes, baseCFrames[part] * CFrame.Angles(0, t * math.pi, 0))
	end
	Workspace:BulkMoveTo(parts, cframes, Enum.BulkMoveMode.FireCFrameChanged)
end)
```

## Weaknesses or outdated information

- **Budgets:** the 500 draw call, 500K triangle and 50 KB/s figures are community rules of thumb, not official limits.
- **Sound memory:** create-on-demand sounds can stall on first play. Preload the few sounds that play often, such as UI clicks.
- **Gaps:** StreamingEnabled is only mentioned, and there is little on scripts or server CPU.
- **Sponsor:** the video opens with a sponsor segment.

## How it improves our games

Clean the Party!'s current state (repo, 2026-12-06):

- **Already done:**
  - `StreamingEnabled` is on.
  - Small parts have shadows off.
  - Collision and render fidelity are set once on `ServerStorage.Models` (Box or Automatic). A running script cannot write them (note in `WorldBuilder.luau`).
  - Showroom humanoids have `EvaluateStateMachine = false`.
- **Not set** in `default.project.json` or the place file:
  - `PlayerCharacterDestroyBehavior`
  - `ClientAnimatorThrottling`
  - `PhysicsSteppingMethod`
- **Recommendation:** set all three, and check that Rojo writes the enum values correctly.

Confidence: the current state is **Observed**; the gains are **Source-backed** and unmeasured for us.

## Scores (1–5)

Technical 5 · Practical 5 · Depth 4 · Credibility 4 · Modern 4 · Demonstrated results 4 · Unique 4 · Applicable 5 · **Total 35/40**

## References

- [Your Roblox Game LAGS (and how to fix it)](https://www.youtube.com/watch?v=YWyJHwynM1M) — YouTube walkthrough · measured memory, draw-call and network fixes
- Related vault notes: `11 LihFolk V2/12 Performance Testing and Debugging/Rendering Performance.md` · `11 LihFolk V2/12 Performance Testing and Debugging/Physics Performance.md` · `11 LihFolk V2/12 Performance Testing and Debugging/Network Bandwidth Budgets and Measuring Them.md` · `11 LihFolk V2/12 Performance Testing and Debugging/Memory Budgets and Leaks.md` · [[Code Performance and Optimization]]

Links: [[Top 20 Roblox Development Videos]] · [[Roblox Development Intelligence - Master Index]] · [[00 Home]]
