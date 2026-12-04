---
title: OddBlock Studios - Thumbnails Icons and Store Presence
date: 2026-12-04
tags: [creator-research, oddblockstudios, marketing, thumbnails, icons]
status: researched
---

# OddBlock Studios - Thumbnails Icons and Store Presence

Four videos on how the game looks on the discovery page. The shared lesson: **image models drift.** Keep thumbnails and icons honest and consistent by starting from the real game assets and checking every output against fixed rules.

## Creator's methods

- **AI Thumbnails From Real Assets** ([[OB 2026-11-30 AI Thumbnails From Real Assets]]): the agent imports the game's real assets into Blender and composes the whole scene. An image model then adds only light and effects, so every object in the thumbnail exists in the game.
- **Consistent AI Icons With a Judge** ([[OB 2026-11-17 Consistent AI Icons With a Judge]]): a judge model turns your best icons into written style rules (such as "transparent background"). Every new icon is graded and redone until it passes. He says 30 of 44 icons were redone (unverified).
- **Thumbnail CTR Prompt** ([[OB 2026-11-16 Thumbnail CTR Prompt]]): rank your thumbnails by click-through rate, compare them with the top 20 games in your genre, and make five new ones in that format.
- **Same Prompt Test** ([[OB 2026-11-24 Same Prompt Test]]): run one image prompt on several models before paying for the most expensive one. A cheaper model was good enough for concept art. His prices (about 14 cents per image) were not checked and change often.

His own lesson from the first game: thumbnails were weak, and they should have made them themselves and used AI only for effects ([[OB 2026-11-17 Five Mistakes From Our First Game]]).

## Checked against the docs

| Claim | Status | Note |
|---|---|---|
| Roblox offers thumbnail A/B testing with CTR results | ✅ | See *Thumbnail and Icon A-B Testing - Method, Sample Size and Reading Results* (LihFolk V2) |
| Image models are bad at keeping assets consistent | — | Widely observed; not tested here |
| Prices per image | ❓ | Not checked; they change often |

## Apply to your coding and Roblox development

1. **Build the thumbnail from in-game renders.** It is more honest and avoids misleading-thumbnail problems; AI adds only light and effects. Rules on what thumbnails may show: [[Thumbnails Icons and Titles]] and *Marketing to Kids and Teens - Age Rules and Paid-Promo Disclosure* (LihFolk V2).
2. **Write the icon style rules once** (background, outline, angle, palette, lighting) and make a judge check each new icon against them. This is a style bible for 2D: *Style Bibles for Consistent Models* (LihFolk V2).
3. **Test thumbnails one change at a time** with Roblox's A/B testing, with enough impressions before you decide. See *Thumbnail and Icon A-B Testing - Method, Sample Size and Reading Results* (LihFolk V2).
4. **Try a cheap model first for drafts.** Pay for the best model only for the final image.

## References

- [[OB 2026-11-30 AI Thumbnails From Real Assets]] · [[OB 2026-11-17 Consistent AI Icons With a Judge]] — creator videos, primary sources
- [[MomentumCash - Marketing Thumbnails and Analytics]] — related methods from another creator

Links: [[OddBlock Studios - Creator Knowledge Hub]] · [[OddBlock Studios - Video Index]] · [[00 Home]]
