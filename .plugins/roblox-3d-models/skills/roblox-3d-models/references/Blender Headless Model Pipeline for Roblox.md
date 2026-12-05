---
title: Blender Headless Model Pipeline for Roblox
date: 2026-12-04
tags: [blender, pipeline, fbx, roblox]
status: untested
---

A Python script run with `blender --background --factory-startup --python make_models.py` builds every low-poly
model for a game (props, vehicle, pets, small pickups) and exports one FBX per model, with a triangle report and
optional preview renders. Used for Clean the Party! (49 FBX files, about 50k triangles in total). Exports work and
the previews and promo renders look right; **the Roblox import (scale, colours) is not yet verified in Studio.**

## Details

- **Coordinates:** write positions in Roblox studs and map them with `R(x, y, z) -> (x, -z, y)`; export FBX with
  `axis_forward='-Z'`, `axis_up='Y'`, `apply_scale_options='FBX_SCALE_ALL'`. Roblox front (-Z) is Blender +Y.
- **One mesh per material colour:** join all parts that share a material, then triangulate and remove doubles.
  Few MeshParts per model means few draw calls.
- **Pivot marker:** a tiny cube named `Origin` at (0,0,0). Game code makes it the PrimaryPart and hides it, so
  models line up with code-defined positions without guessing the importer's pivot.
- **Material cache:** key it by name and colour (and other properties), never by name alone, or the second pet
  reuses the first pet's colour. Do not purge orphan materials between models while the cache holds references.
- **Rename after join:** joined objects keep a `.001` suffix; strip it so MeshPart names match what code looks up.
- **Check before trusting:** add a Workbench preview per model (`MODELS_PREVIEW=1`) and look at a contact sheet.
  It caught nothing broken here, but the promo renders caught two placement mistakes (below).
- **Promo art from the same models:** `make_promo.py` imports the FBX files, adds ground, confetti, sun and sky,
  and renders the icon (512) and thumbnail (1920×1080) in Eevee. Original art, no outside assets.
  - After FBX import, the root object carries an axis rotation: transform it in world space
    (`obj.matrix_world = T @ Rz @ S @ obj.matrix_world`), not by adding to `rotation_euler.z`.
  - A pet whose pivot is mid-body sinks half into the ground: lift it by the pivot height.
  - The "Standard" view transform with a moderate sun (≈2.5) and world (≈0.45) gave brighter, more saturated
    toy colours than AgX for this style.

- **Hero-quality pass (Clean the Party, 2026-12-04):** see `hero_models.py`.
  - Bevel modifier (2–3 segments, angle limit 30°, harden normals, miter arc) on all-smooth faces: big faces
    stay flat and every edge catches light. This alone removes most of the "primitive" look.
  - Put boolean modifiers first in the stack so the cut edges are bevelled too.
  - Organic parts (frosting, cushions): smooth by angle in bmesh, sharp edges above the limit.
  - Export with `mesh_smooth_type='OFF'` so the custom normals survive, triangulate (BEAUTY) before joining.
  - Save the .blend with modifiers still live, then apply and export, so the source stays editable.
  - Workbench sheets render whites and beiges grey: check colour in Studio or Eevee, not Workbench.
  - Open Cloud FBX upload needs the folder approved by the user in Assistant Settings → MCP Permissions.
    Ask at the start of the task. Do not copy files elsewhere to get round it.

## References

- Project files: `tools/blender/make_models.py`, `tools/blender/make_promo.py` in the Clean the Party! project.
- [[Modeling for Roblox]] · [[Performance Budgets and Optimization]] · [[Characters Pets and Creatures]]

Links: [[3D Assets MOC]] · [[00 Home]]
