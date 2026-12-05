---
title: Clean the Party - Model Integration and Asset Library
date: 2026-12-04
tags: [clean-the-party]
status: tested
---

How hand-made Blender models get into Clean the Party! without tipping over, intersecting or becoming collectible, and how the future asset library keeps the same art style. Tested in Studio playtests on 2026-12-04: upright audit 39/0 bad, mess audit with 0 overlaps and 0 pieces inside props, 679 decor parts all anchored with CanTouch off. Multiplayer and mobile were not tested.

## Details

- **One palette, one helper set.** `tools/blender/hero_models.py` holds `PAL` (rgb, roughness, emission, Roblox material) and the bevelled-primitive helpers. `library_models.py` imports it (its build is guarded by `__main__`) and only adds theme colours. New models match the game without restyling. See [[Keeping a Mixed Asset Library Consistent]].
- **Export bundle per model:** `.blend` with modifiers live, a triangulated FBX with one mesh per palette colour, an `Origin` cube at the pivot, a 2×2 Workbench contact sheet, and a manifest entry (theme, intended room, pivot, triangles, size in studs, materials). Review all the contact sheets in one montage image.
- **Import pitfall:** the FBX importer gives `Origin` a 90° PivotOffset, which tips models onto their sides. Reset it, then check with world part extents (`GetBoundingBox` follows the PrimaryPart frame and hides a tipped model). Mechanical check: `tools/audit_upright.luau`.
- **Decor is never collectible:** the dressing service sets Anchored and CanTouch off on every part (Blender imports arrive with CanTouch on). Only mess pieces have prompts.
- **Test-tool traps:** `screen_capture` with a camera position leaves the camera Scriptable, which hides ProximityPrompts. StreamingEnabled hides far rooms, so teleport before capturing. Rule these out before calling a feature broken.
- **Library (not in game):** 17 models in `assets/library/` across DJ_Nightclub, Birthday_Party, Pool_Party, Arcade, Luxury_Party and Shared_Assets, 320–2,936 triangles each. They need a manual 3D Importer import.

## References

- Project files: `ASSET_LIBRARY.md`, `CLEAN_THE_PARTY_MISTAKE_LOG.md` (CTP-045 to CTP-048).
- [[Clean the Party - Art Direction and UI References]]
