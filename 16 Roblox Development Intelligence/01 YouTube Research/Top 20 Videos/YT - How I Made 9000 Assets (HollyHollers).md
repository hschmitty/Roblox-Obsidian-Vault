---
title: YT - How I Made 9000 Assets (HollyHollers)
date: 2026-12-06
tags: [dev-intelligence, youtube, 3d-assets, blender]
status: researched
---

A showcase artist explains where her library of more than 9,000 assets came from: about 80% optimized 3D scans of museum artifacts, 15% made from scratch and 5% from the Toolbox. She then shows the pipeline from a 500K-triangle scan to a Roblox MeshPart with a SurfaceAppearance (decimate, smart UV, bake normal and color maps, import). It is the clearest **high-poly to Roblox** walkthrough found. Its triangle limit is out of date and it is written for showcases, not games.

## Source

| Field | Value |
|---|---|
| Video | [How I made 9000 Assets \| Roblox Developer](https://www.youtube.com/watch?v=2_IXDBk3uRg) |
| Channel | HollyHollers (22.6K subscribers) |
| Published | 2025-11-07 |
| Views | 86,051 (2026-12-06) |
| Length | 13 min, 14 chapters |
| Transcript | Auto-generated English captions read (2,826 words); the manual track was empty |

## Why it was selected

It is the only source in the search that combines asset sourcing, licensing and a complete optimization pipeline into Roblox, from a creator whose builds show the result.

## Main techniques (timestamps)

- **00:37 Where the assets come from:** about 15% from scratch, 5% Toolbox and 80% 3D scans.
- **01:34 Reuse is normal:** royalty-free assets are standard industry practice to save time.
- **02:10 Museum scans:** scans of antiques have odd textures and messy topology. Every museum is credited on an in-game credits board.
- **03:15 Making your own scans:**
  - Phone scanning apps.
  - An image-to-3D AI service (its name is garbled in the captions) that she says costs about $0.20 per model.
- **04:17 Sketchfab museum uploads:** many museums publish scans that allow commercial use with credit. Check each license.
- **05:43 Download** the original format (OBJ). The example has about 500K triangles.
- **06:29 Decimate in Blender:**
  - Duplicate the mesh into a high-poly and a low-poly copy.
  - Add a Decimate modifier and lower it until the shape starts to break (500K down to 760 triangles in the example), then shade smooth.
- **08:16 UVs:** Smart UV Project is "fine when you do it 9,000 times".
- **09:00 Bake (Cycles, Selected to Active):**
  - Bake the normal map first. Raise the extrusion until the colored artifacts disappear (0.1 failed, 5 worked at that scale).
  - Then bake a diffuse color map with direct and indirect lighting off.
- **10:18 Export and import:** export the selected object as FBX and import it into a MeshPart.
- **10:54 SurfaceAppearance:**
  - Upload the maps and set ColorMap and NormalMap.
  - A black RoughnessMap makes a varnished pot glossy.
  - Tint with the SurfaceAppearance Color.

## Key takeaways

1. **Decimate plus bake** turns any high-poly source into a cheap mesh that still looks detailed.
2. **Track licenses per asset** and credit them in game.
3. A from-scratch, Toolbox and scan mix is a valid production choice when the art direction allows it.

## Practical applications (Roblox)

- A pipeline for any high-poly source, including sculpts and AI-generated meshes: decimate to the lowest count before the silhouette breaks, then bake normal and color maps. This fits [[Blender Headless Model Pipeline for Roblox]].
- Keep a license ledger (asset, source, license, credit line) for every outside asset ([[Free and Paid Asset Sources]]).
- For game props, set `CollisionFidelity = Box` or Hull and `RenderFidelity = Automatic` ([[Performance Budgets and Optimization]]).

## Weaknesses or outdated information

- **Triangle limit:** she says 10,000 triangles per mesh. The current limit is **20,000** (Roblox modeling specs as recorded in the vault, October 2026).
- **Texture memory:** a unique texture set per object costs memory, which is acceptable in a showcase but heavy in a game. Games need texture reuse and trim sheets.
- **Topology:** decimated topology and smart UVs are fine for static props, but bad for anything that deforms or animates.
- **Licenses vary:** some scans are non-commercial. "The authors are dead" does not make a scan free to use; the scan's own license decides.
- **Not covered:** collision fidelity, LOD and streaming.

## How it improves our games

Clean the Party! chose a **soft and chunky** stylized art direction (vault, Clean the Party notes). Photoscanned antiques would clash with it, so do not copy the sourcing. Do reuse the **decimate and bake** step for any sculpted or generated hero prop, and the license ledger for any outside asset.

Confidence: **Source-backed** pipeline; it fits our style only as a technique, not as a source of assets.

## Scores (1–5)

Technical 3 · Practical 4 · Depth 3 · Credibility 3 · Modern 4 · Demonstrated results 3 · Unique 4 · Applicable 2 · **Total 26/40**

## References

- [How I made 9000 Assets | Roblox Developer](https://www.youtube.com/watch?v=2_IXDBk3uRg) — YouTube walkthrough · scan sourcing and decimate-bake pipeline
- Related vault notes: [[Modeling for Roblox]] · [[Materials Textures and PBR]] · [[Free and Paid Asset Sources]] · [[Performance Budgets and Optimization]]

Links: [[Top 20 Roblox Development Videos]] · [[Roblox Development Intelligence - Master Index]] · [[00 Home]]
