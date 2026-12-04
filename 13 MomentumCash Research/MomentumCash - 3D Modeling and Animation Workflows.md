---
title: MomentumCash - 3D Modeling and Animation Workflows
date: 2026-12-03
tags: [creator-research, momentumcash, 3d, animation, blender]
status: researched
---

# MomentumCash - 3D Modeling and Animation Workflows

@momentumcash's modeling and animation advice follows one idea: **get the structure right before the surface, and let a separate critic judge it against a reference.** These are the creator's most-viewed technical videos. The animation critic loop and the trailer each passed 160k views. The breakdowns are paraphrased. The "Apply" lines are our Roblox adaptations, linked to [[Modeling for Roblox]] and [[Blender and Other Animation Tools]].

## Modeling pipeline (combined from four videos)

1. **Blueprint first** ([[MC 2026-11-18 3D Model Blueprint]]):
   - Make three reference images: a hero shot, an exploded view and a 360 turnaround.
   - Write a spec. The frame shows a sheet with size in studs, triangle count, exact part counts, hex colors, glowing parts and moving parts.
2. **Reference image** ([[MC 2026-12-02 Clay Model First]]): generated with ChatGPT.
3. **Clay pass**: shape only, no textures. Critic agents compare the silhouette with the reference and fix proportions.
4. **Surface pass**: textures, materials, lighting.
5. **Quality sweep** ([[MC 2026-11-17 Model Quality Critic]]): later, find weak models (bad proportions, low-res textures, off-style), regenerate references, and loop with a critic until they pass.

**Apply to Roblox:**
- Add a triangle budget and a CollisionFidelity choice to every spec sheet. Budgets are in [[Performance Budgets and Optimization]].
- Keep a palette of 5–7 hex colors per asset family so models stay in one style. Inconsistent style is the "AI giveaway" flagged in [[MC 2026-11-17 Skeptical Teen AI Test]].
- Test the silhouette by rendering the model as solid black against white. If you can't tell what it is, fix the shape before texturing.

## Animation pipeline

1. **Study real footage** ([[MC 2026-11-22 Animate From Real Footage]]): extract keyframes, timing and poses.
2. **Build in Blender, then critique** ([[MC 2026-11-18 Blender Animation Critic Loop]]):
   - A Fable 5.2 critic reviews frame by frame for stiffness, poses, timing and transitions.
   - Fix the keyframes and curves, then repeat.
3. **Import to Studio**.
4. **Trailer** ([[MC 2026-11-18 30 Second Cinematic Trailer]]): custom animations, a scripted camera, and a soundtrack generated through the browser.

**Apply to Roblox:**
- Before keying, write a timing table in frames at 30 fps (contact, down, passing, up). Give it to the critic as the spec.
- Play animations through the Humanoid's `Animator` (see [[Animation Implementation in Luau]]).
- For trailers, script the camera with `TweenService` on a `Scriptable` camera (see [[Cutscenes and Camera Work]]).

## Limitations

- No video shows a finished model or animation next to the critic's feedback, so how much the critic loop improves quality is **claimed, not demonstrated**.
- The creator's free modeling skill ([[MC 2026-11-18 Free 3D Modeling Skill]]) is in their Discord. It was not inspected.

## References

- [[Modeling for Roblox]] — vault note · Roblox-side modeling constraints
- Video sources: the linked MC records (TikTok, @momentumcash)

Links: [[MomentumCash - Creator Knowledge Hub]] · [[00 Home]]
