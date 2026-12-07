---
title: Modeling and Asset Pipeline Master Guide
date: 2026-12-06
tags: [modeling, assets, pipeline, art-direction, master-guide, roblox-dev-intel]
status: researched
---

# Modeling and Asset Pipeline Master Guide

From art direction to an in-game asset that looks right and stays within budget: direction → graybox → model → optimize → import → set properties → light → verify. Every asset passes the asset-quality checklist (§3) before it ships.

This guide synthesizes:

- [[YT - Finding Your Art Direction (RDC 2024)]]
- [[YT - How I Made 9000 Assets (HollyHollers)]]
- [[YT - Top Game Performance Tales (RDC 2025)]]
- [[YT - Your Roblox Game Lags and How to Fix It (Crusherfire)]]

Depth is in:

- [[Modeling for Roblox]]
- [[Performance Budgets and Optimization]]
- [[Fidelity Tiers Low to High]]
- [[When to Use Which Fidelity]]
- [[Materials Textures and PBR]]
- [[Lighting and Atmosphere]]
- [[Environment and Map Design]]
- [[Art Styles of Top Games]]
- [[Blender Headless Model Pipeline for Roblox]]
- [[Free and Paid Asset Sources]]
- [[Third Party Asset Intake Review]]
- [[Style and Environment Brief]]

Evidence labels:

| Label | Meaning |
|---|---|
| **Official** | Roblox docs, through the linked notes |
| **Source** | A named video, with a vault note |
| *Analysis* | Our reading of the evidence |
| *Hypothesis* | Not yet tested |

## 1. Pipeline

1. **Art direction.** Choose a style from references ([[Art Styles of Top Games]]) and write a style brief ([[Style and Environment Brief]]) covering:
   - a palette where each color has a meaning;
   - shape language;
   - a material set;
   - a fidelity tier ([[Fidelity Tiers Low to High]]).
2. **Graybox and an overhead map before any art,** so a layout problem costs an eraser rather than a rebuild (Source: Art Direction).
3. **Compose from the player's view** at spawn and at every landmark. The next goal must be visible, and these views become the thumbnails (Source: Art Direction).
4. **Model** in Blender ([[Modeling for Roblox]], Official):
   - at most 20,000 triangles per mesh;
   - one material per mesh;
   - UVs inside 0–1.
5. **Optimize.**
   - Decimate a high-poly source and bake its detail into textures (Source: HollyHollers).
   - Reuse one mesh many times: parts that share MeshId, TextureId, Material and Transparency batch into fewer draw calls ([[Performance Budgets and Optimization]]).
6. **Import** with the Studio 3D Importer. Check scale in studs, pivots and orientation.
7. **Set properties** (Source: Crusherfire; the performance rules in the user's CLAUDE.md):
   - CollisionFidelity Box or Hull for decoration;
   - RenderFidelity Automatic;
   - CastShadow off on small parts;
   - Anchored on;
   - CanTouch and CanQuery off when unused.
8. **Light each location with intent.** Fake bounce light with a few placed lights instead of flooding the scene (Source: Art Direction).
9. **Verify:**
   - draw calls and triangles in the most crowded view;
   - memory on a low-end phone;
   - the triangle count of anything placed many times. One bad asset can sink a scene (Source: Performance Tales).
10. **Record the source and license of every asset,** and credit as required (Source: HollyHollers; [[Third Party Asset Intake Review]]).

## 2. Budgets (summary; full table in [[Performance Budgets and Optimization]])

| Budget | Value | Evidence |
|---|---|---|
| Triangles per mesh | 20,000 maximum. The 10,000 quoted in some videos is outdated | Official ([[Modeling for Roblox]]) |
| Decoration mesh | Under about 500 triangles where possible | Vault rule of thumb |
| Scene in view | About 500K triangles and 500 draw calls (community rule). The official example is 1M and 1,000 | Community plus Official example |
| Texture size | 256 px per 5 studs, 512 per 10, 1024 per 20 | Vault rule ([[Performance Budgets and Optimization]]) |
| Client content memory | About 600 MB on low-end phones (crash risk near 1.4 GB) | Source: Performance Tales (Roblox staff) |
| Cost per part | About 1 KB, reduced since | Source: Performance Tales |

## 3. Asset-quality checklist

**Visual**

- [ ] Matches the style brief: palette, shape language, material set.
- [ ] The silhouette reads at gameplay distance on a phone.
- [ ] Colors mean the right thing to players. Test it: red reads as danger (Source: Art Direction).
- [ ] Scale fits the character, and the pivot and facing are correct.
- [ ] Seen at spawn view and in the most crowded view, side by side with its reference (Clean the Party lesson 10).

**Technical**

- [ ] At most 20,000 triangles; decoration about 500 or fewer where possible.
- [ ] One material per mesh, with UVs inside 0–1.
- [ ] Texture size matches the on-screen size.
- [ ] CollisionFidelity is Box or Hull unless precise collision is needed. CanCollide, CanTouch and CanQuery are off when unused.
- [ ] RenderFidelity is Automatic, and CastShadow is off on small parts.
- [ ] Reuses an existing MeshId or texture where possible, with no duplicate uploads.
- [ ] Anchored unless it needs physics.
- [ ] Placed at its worst-case count, with render stats and memory checked.

**Legal and safety**

- [ ] Source and license recorded, and credit given if required.
- [ ] Nothing copied from another game (original work only).
- [ ] Toolbox and third-party models inspected for scripts before use ([[Third Party Asset Intake Review]]).

## 4. Choosing an asset source

A mix of from-scratch, Toolbox and scanned assets is a valid production choice when the art direction allows it (Source: HollyHollers). Rules:

- Keep hero assets (characters, pets, the thing on the thumbnail) original and on-style.
- Fill with reused kits, re-textured or recolored to the palette.
- Never ship an asset whose license you can't name ([[Free and Paid Asset Sources]]).

## 5. Apply to Clean the Party

Observed on 2026-12-06:

- Models are generated by `tools/blender/make_models.py`: about 50K triangles across 49 files, with counts in `report.json` (project `README.md`).
- `WorldBuilder.luau` sets fidelity presets in edit mode, and small parts have CastShadow off.
- The art direction is written in `ART_DIRECTION.md` and [[Clean the Party - Art Direction and UI References]].

| Step | Why | Evidence |
|---|---|---|
| Check the triangle count of each repeated prop × its worst-case count (mess pieces, presents) | One repeated asset can sink a scene | Source: Performance Tales |
| Test what players think the mess colors mean; red can read as "danger" rather than "clean me" | Colors carry meaning | Source: Art Direction; *Hypothesis* for this game |
| Graybox any new room and walk it before modeling | Cheap layout fixes | Source: Art Direction |
| From spawn, the first mess and the trash truck should be visible | The next goal is visible | Source: Art Direction |
| Light each room with intent (a few placed lights per room) | Mood and readability | Source: Art Direction |

Status: these are recommendations, none applied. Collected in [[Clean the Party - Research-Backed Improvements]].

## References

- [Finding Your Art Direction (RDC 2024)](https://www.youtube.com/watch?v=vWx8UTxsi0A)
- [How I Made 9000 Assets (HollyHollers)](https://www.youtube.com/watch?v=2_IXDBk3uRg)
- [Top Game Performance Tales (RDC 2025)](https://www.youtube.com/watch?v=rwLEnBtXr30)
- [Your Roblox Game Lags and How to Fix It (Crusherfire)](https://www.youtube.com/watch?v=YWyJHwynM1M)

Links: [[Roblox Development Intelligence - Master Index]] · [[3D Assets MOC]] · [[Roblox Engineering Guide]] · [[00 Home]]
