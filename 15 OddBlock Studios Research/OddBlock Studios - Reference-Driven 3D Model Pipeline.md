---
title: OddBlock Studios - Reference-Driven 3D Model Pipeline
date: 2026-12-04
tags: [creator-research, oddblockstudios, 3d-modeling, blender-mcp, ai-agents]
status: researched
---

# OddBlock Studios - Reference-Driven 3D Model Pipeline

Twelve videos, the largest topic. They all make one argument: **a language model builds bad 3D models from words alone, and good ones from a picture plus numbers.** The creator gets weapons and props out of Claude driving Blender (through the Blender MCP) by giving it references first: an exploded diagram, a silhouette, a turnaround, or his own sketch. Results are shown only as short before/after clips, so quality claims are his.

## The pipeline, as he describes it

1. **Make references.** An image model (Gemini, or any model through OpenRouter) draws a hero shot, a turnaround and an **exploded diagram** that shows every part separated ([[OB 2026-11-13 Exploded Diagram Method]], [[OB 2026-11-24 Google Draws, Claude Builds]]). Or start from your own labelled sketch to keep creative control ([[OB 2026-11-19 Sketch to Gun Method]]).
2. **Write a numeric spec.** A vision model turns the images into sizes, part counts, hex colors, what glows and what moves. Claude then builds from the **spec**, not the picture ([[OB 2026-11-17 Spec Before Build]], [[OB 2026-11-17 Design Spec Method]]).
3. **Build part by part.** Split the object into named parts (stock, barrel, grip, magazine). One agent builds each, then they are assembled ([[OB 2026-11-29 Photo to Weapon by Parts]]).
4. **Check against the reference in a loop.** Compare silhouettes ([[OB 2026-11-16 Silhouette Method]]) or run three checkers for color, shape and size ([[OB 2026-11-29 Model Check Test]]). Fix and repeat.
5. **Scale with cheap agents.** For 90 weapons, each Sonnet agent got a brief, one approved example, a shared Blender kit and a checker. He says a cheaper model works because it only assembles; the picture carries the design ([[OB 2026-11-29 90 Weapons With Sonnet Agents]]).

Setup and comparisons: [[OB 2026-11-24 Connect Claude to Blender MCP]] · [[OB 2026-11-17 Claude Design vs Blender MCP]] · [[OB 2026-11-16 Opus 5.5 at 3D Models]] · [[OB 2026-11-28 Reference Photos Are Powerful]].

## Checked against the docs

| Claim | Status | Note |
|---|---|---|
| Claude can read images but not generate them | ✅ | True for Claude itself; image generation comes from other models or tools |
| Blender MCP lets Claude drive Blender | ✅ | See *Blender MCP* (LihFolk V2); it is a community project, so review what it runs |
| About 94% silhouette accuracy | ❓ | The metric is not explained; not checked |
| 90 weapons, one shot each | ❓ | Not checked |
| "Gemini understands images better" | — | His opinion |
| Setup took about five minutes | ❓ | Not checked. Letting an agent install software with browser and computer control is a security decision; read what it runs first |

## Apply to your coding and Roblox development

1. **Never prompt a model from a name alone.** Always give a reference image and a written spec with numbers in studs. This is the same lesson as [[MomentumCash - 3D Modeling and Animation Workflows]] and *Style Bibles for Consistent Models* (LihFolk V2).
2. **Keep a style bible plus one approved example** for each asset family. The "one weapon he already liked" in every brief is what keeps 90 weapons looking like one game.
3. **Automate the check, not just the build.** A silhouette or color comparison gives the agent something to measure. Stop after a fixed number of passes so the loop cannot run forever.
4. **Validate for Roblox before import:** triangle count, scale, pivot, collision fidelity and texture size. See *Exporting and Validating Models for Roblox* (LihFolk V2) and [[Modeling for Roblox]].
5. **Run the lag pass on everything that came out of the pipeline.** Batch-generated models are where triangle counts and part counts creep up. See [[OB 2026-11-17 3D Model Lag Fix]] and [[Performance Budgets and Optimization]].
6. **Keep a human in the design loop.** His sketch-first method keeps the art direction his. AI builds the baseline; a person decides what is good.

## References

- [[OB 2026-11-13 Exploded Diagram Method]] · [[OB 2026-11-17 Spec Before Build]] · [[OB 2026-11-29 90 Weapons With Sonnet Agents]] — creator videos, primary sources
- *Blender MCP* (LihFolk V2) · *Roblox Studio MCP Server* (LihFolk V2) — LihFolk notes on the tools
- [Roblox: Mesh requirements](https://create.roblox.com/docs/art/modeling/specifications) — official docs · import limits
- [[OddBlock Studios - Claims and Verification]] — our checks

Links: [[OddBlock Studios - Creator Knowledge Hub]] · [[OddBlock Studios - Video Index]] · [[00 Home]]
