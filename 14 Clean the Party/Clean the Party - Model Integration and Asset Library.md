---
title: Clean the Party - Model Integration and Asset Library
date: 2026-12-04
tags: [clean-the-party]
status: verified
---

How hand-made Blender models get into Clean the Party! without tipping over, intersecting or becoming collectible, and how the future asset library keeps the same art style. Tested in Studio playtests on 2026-12-04: upright audit 39/0 bad, mess audit with 0 overlaps and 0 pieces inside props, 679 decor parts all anchored with CanTouch off. Multiplayer and mobile were not tested.

## Details

- **One palette, one helper set.** `tools/blender/hero_models.py` holds `PAL` (rgb, roughness, emission, Roblox material) and the primitive helpers. Since 2026-12-05 the style is "soft & chunky": `soft_models.py` swaps the bevelled primitives for rounded ones and bakes greyscale vertex-colour AO, which Roblox multiplies with the part Color. `SET=hero|lib|sofa` picks the set. Soft TrashTruck and TieredCake are in the game (playtest 2026-12-05: upright audit 39 models, 0 bad). The other 10 (Sofa, Kitchen, Cupcake, 7 Mess pieces) are built but not imported. After a manual import, count what arrived against the list before going on: one batch brought 2 of 12.
- **Low-end budget = triangles x copies on screen.** A mesh cloned dozens of times per room (floor trash) needs a lean build: Mess pieces <= 400 triangles, Cupcake (12 per tower) <= 800, truck 6.5k, cake 8k, kitchen 10k, one-off furniture <= 5k. The first soft pass ignored copies and pushed trash up to 2.5x heavier and the truck to 9.8k. Quality levels (full, mid, lean) plus a `[budget]` check printed on every build fixed it. Small models get CastShadow off; every MeshPart gets CollisionFidelity Box (set it in Edit mode: it cannot be changed at runtime).
- **Export bundle per model:** `.blend` with modifiers live, a triangulated FBX with one mesh per palette colour, an `Origin` cube at the pivot, a 2×2 Workbench contact sheet, and a manifest entry (theme, intended room, pivot, triangles, size in studs, materials). Review all the contact sheets in one montage image.
- **Import pitfall:** the FBX importer gives `Origin` a 90° PivotOffset, which tips models onto their sides. Reset it, then check with world part extents (`GetBoundingBox` follows the PrimaryPart frame and hides a tipped model). Mechanical check: `tools/audit_upright.luau`.
- **Decor is never collectible:** the dressing service sets Anchored and CanTouch off on every part (Blender imports arrive with CanTouch on). Only mess pieces have prompts.
- **Test-tool traps:** `screen_capture` with a camera position leaves the camera Scriptable, which hides ProximityPrompts. StreamingEnabled hides far rooms, so teleport before capturing. Rule these out before calling a feature broken.
- **Library (not in game):** 17 models in `assets/library/` across DJ_Nightclub, Birthday_Party, Pool_Party, Arcade, Luxury_Party and Shared_Assets, 304–3,872 triangles each in the soft style. They need a manual 3D Importer import.

## References

- Project files: `ASSET_LIBRARY.md`, `CLEAN_THE_PARTY_MISTAKE_LOG.md` (CTP-045 to CTP-048, CTP-056 to CTP-059).
- [[Clean the Party - Art Direction and UI References]]
