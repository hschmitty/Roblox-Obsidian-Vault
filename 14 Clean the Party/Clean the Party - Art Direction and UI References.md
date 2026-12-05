---
title: Clean the Party - Art Direction and UI References
date: 2026-12-04
tags: [clean-the-party]
status: untested
---

Art direction for the five hero models (sofa, trash truck, kitchen, tiered cake, cupcake) and notes from the user's Spin Wheel and Game Shop UI references. Models are built but not yet tested in game; the UI notes are for study only, not a redesign.

## Details
## 3D art direction (hero models, 2026-12-04)
- Style: chunky toy low-poly. Clean silhouettes first, then a few deliberate details. Flat faces with bevelled
  edges (2–3 segments, harden normals), so the shapes read as soft plastic instead of raw boxes.
- Colour: one flat colour per material group (no textures), saturated but not neon. Neon only for lights.
  Roblox material per part: Marble for counters, Fabric for sofa cloth, SmoothPlastic for the rest.
- Proportions are pushed for readability: thicker arms on the sofa, bigger wheels on the truck,
  oversized drips and cherries on the cake.
- Budget: props under 2k tris, set pieces under 10k tris. One mesh per colour = few draw calls.
- Source: `tools/blender/hero_models.py` (run headless; `ONLY=Sofa,Cake` builds a subset).
  Outputs: `assets/models/hero/*.fbx` + `manifest.json` (colour, material, tris),
  `assets/models/source/*.blend` (editable, modifiers live), `assets/models/previews/hero/*.png` (4-view sheets).

| Model | Tris | Parts | Notes |
|---|---|---|---|
| Sofa | 1536 | 4 | 13×5.6 studs, front +Y in Blender (−Z Roblox) |
| TrashTruck | 6332 | 10 | ~17.3 long, front +X, boolean wheel wells |
| Kitchen | 9394 | 7 | back run + sink, corner return, pantry, glass uppers, island; origin at back-wall centre |
| TieredCake | 9448 | 5 | 3 plum tiers, drip bands, dots, cherries |
| Cupcake | 642 | 4 | one mesh, recolour frosting for variants |

## UI references (study only — no redesign yet)
Spin Wheel screenshot:
- Dark navy wheel face; alternating gold and purple segments with big readable prize icons.
- Chunky buttons with vertical gradients and a dark outline; green SPIN button is the largest element.
- Red square X close button, top-right, outlined. The wheel is the focus; very little text.

Game Shop screenshot:
- Lavender and purple rounded panels; bubbly title font with a thick white outline.
- Card sections: Boosts, Bundles, Premium Eggs, Game Passes. Each card: icon, short name, price button.
- Colourful "LIMITED OFFER" badges set at an angle on the cards that matter most.

What this could mean for our UI later:
- Thicker outlines (UIStroke 3–4 px) and gradient buttons on primary actions (Sell, Claim, Spin).
- One hero card at the top of the shop with a badge; group the rest into labelled sections.
- Keep icons big and the text short. Same palette family across shop, wheel and daily rewards.
- More screenshots are coming from the user; update this list before any UI work.

## UI restyle applied (2026-12-04)
- Shared `gloss()` UIGradient (white to grey, 90 degrees) on buttons, title bar, panel and rows; thicker strokes; lavender panel with a dark purple edge.
- `badge()` pill for honest labels only: "ONE TIME ONLY" (one-time Starter Pack), "MOST GEMS" (largest pack). No "BEST VALUE" or "LIMITED" claim without data.
- A UIGradient also tints its parent's text; keep the dark end light enough that white text stays readable.
- Seven mess models built (cup, cake slice, streamer, candy, token, disco, glitter), 80 to 572 tris each, one recolourable mesh per kind.

## References
- Project file: `ART_DIRECTION.md` and `tools/blender/hero_models.py` in the Clean the Party! project.
- [[Blender Headless Model Pipeline for Roblox]] · [[Clean the Party - Research to Design Brief]]

## Style change: soft & chunky (direction A, 2026-12-05)
The user rejected the toy-primitive look ("just NOT it"). From three references (soft and chunky, hand-painted, clean low-poly) they picked **soft and chunky**. Sample: the sofa, waiting for approval and not yet in the game.
- Why the old models failed: they were stacked primitives with no lead shape, everything was ruler-straight, the bevels were too small (the edges read as boxes), and each flat colour had no value shading.
- New rules: a few big rounded masses with a corner radius of 15–35 % of the part's smallest size, smooth shading, and soft parts that puff, sag, lean or flare and overlap the frame. Use one accent prop in a contrasting colour, and a darker base so the cushions read separately.
- Shading without textures: Cycles AO is baked into a greyscale vertex-colour layer (remapped 0.45–1, times a 10 % height gradient). Roblox multiplies vertex colours with `Color`, so the shading survives recolouring. **Unconfirmed in Studio**: the import has not been tested yet.
- Budget: the sofa is 4,560 tris (the old one was 1,536). Soft shapes need more vertices, so keep furniture at or under 5k and small props at or under 2k.
- Source: `tools/blender/soft_models.py` (the `soft_box` rounded-box generator, `bake_shading`, a Cycles `beauty` render). Outputs go to `assets/models/soft/`. It keeps the old footprint, pivot and facing.
- Preview pitfall: AgX desaturates and Standard overexposes at high light levels. For previews, use Standard with world strength 0.5 and sun 2.2.
