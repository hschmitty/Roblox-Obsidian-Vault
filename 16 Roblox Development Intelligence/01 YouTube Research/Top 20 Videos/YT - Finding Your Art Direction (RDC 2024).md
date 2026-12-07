---
title: YT - Finding Your Art Direction (RDC 2024)
date: 2026-12-06
tags: [dev-intelligence, youtube, art-direction, lighting, world-design]
status: researched
---

Sawhorse Interactive's art director, who came from film and spent five years in Disney animation and VFX, walks through the studio's process in four parts:

- **Concept art:** motifs and sketches.
- **World building:** graybox, landmarks, the player's point of view.
- **Lighting:** mood per location, cinematic settings, faked bounce light.
- **Color:** skybox tint, palette size, color as a gameplay signal.

It is the most useful source found on **visual direction and world layout**. Its best lesson is a playtest failure: players avoided a red area because they read it as lava.

## Source

| Field | Value |
|---|---|
| Video | [Finding Your Art Direction](https://www.youtube.com/watch?v=vWx8UTxsi0A) |
| Channel | Roblox (official, RDC 2024) |
| Published | 2024-09-23 |
| Views | 11,808 (2026-12-06) |
| Length | 37 min |
| Transcript | Full auto-generated English captions read (6,302 words). The slides are described aloud but were not seen. |

## Why it was selected

Art direction is where most Roblox games look like slop. This talk gives a repeatable process from a professional who has shipped many large branded experiences (*Kung Fu Panda*, *Beetlejuice*, *Stranger Things*, Fenty and Sol de Janeiro worlds).

## Main techniques (timestamps)

- **04:41 Visual concept:**
  - Pick a **motif**, a repeating shape that reinforces the story.
  - Examples: cubes for a Walmart world, and the product's silhouette hidden in Rio's architecture for a skincare brand.
- **06:16 Sketch first:**
  - Sketches let the team agree on details (an awning curl, a sign angle) before any assets exist.
  - Drawing your own reference beats hunting for imperfect images, which send artists in the wrong direction.
- **07:06 Approve gameplay on an overhead map.** Redrawing a map costs far less than rebuilding a city.
- **10:08 Four stages:** concept art, then graybox, then art build, then finished map.
  - Teams skip the first two. Sawhorse did more of both as its projects grew, and it "helped out immensely".
- **10:57 Graybox:** play the world in gray boxes to test layout and flow, then replace each box during the art build.
- **11:46 Scale:**
  - Name your **landmarks** (main gameplay areas) and time how long it takes to walk between them.
  - Too far and players lose interest or get lost.
- **12:34 Build from the player's point of view:**
  - Compose the scene from spawn and from each landmark, the way a stop-motion set is built for the camera.
  - From each spot, the next goal should be prominent.
  - The same composed views give you free thumbnail shots.
- **14:10 Add a piece of you:** a personal style motif (the speaker's is organic concrete forms) makes work stand out.
- **15:14 Lighting tells the story:**
  - Treat each location as a scene in a film, with a mood that changes from spawn to finale.
  - Light sets the time of day, tone and drama, and directs attention.
  - Demo: the same scene with every light off, then on.
- **18:34 Cinematic settings:**
  - Atmosphere for depth and separating background from foreground.
  - Depth of field.
  - SunRays for a soft gradient.
  - Practice by matching a favorite film still side by side in Studio.
- **20:12 Fake bounce light:**
  - Add one or two lights where sunlight hits the floor and wall, to imitate global illumination.
  - Don't multiply lights everywhere; that costs performance and can crash.
- **21:48 Crowded interiors:** turn off shadows on overhead or blocking objects instead of adding more lights.
  - A plugin for dragging the sun and moon with the mouse speeds up the work.
- **22:53 Color:**
  - The skybox tints every color in the scene, so counterbalance where colors must stay exact.
  - Two or three colors feel calm; one dominant color feels dramatic.
- **26:48 Color is a gameplay signal:**
  - On *Kingship Islands*, testers avoided a red-lit area because they read it as lava, and ran into green bushes instead.
  - Players bring color meanings from other games.
- **30:54 Lights Q&A:**
  - There is no fixed light count. Use a lighting-editor plugin to list every light, avoid overlapping light ranges, and remove what isn't needed.
- **33:20 Team communication:** a kickoff meeting to build excitement, a Milanote board for references, and Jira when it gets busy.

## Key takeaways

1. **Graybox and an overhead map** come before the art build, so a layout problem costs an eraser rather than a rebuild.
2. **Compose from the player's point of view** at spawn and at every landmark. The next goal must be visible, and those views make the thumbnails.
3. **Light per location, with intent.** Fake bounce light with a few placed lights, not by flooding the scene.
4. **Color carries meaning.** Red reads as danger, so test what players think colors mean.

## Practical applications (Roblox)

- A **graybox pass** for every new room or map: blocks only, a playtest for flow and landmark walk times, then the art build ([[Environment and Map Design]]).
- For every landmark, a **first-view check**: from where the player stands, is the next goal on screen? Save that camera position for thumbnails ([[Thumbnails Icons and Titles]]).
- **Lighting presets per area**, plus one or two bounce lights at key spots. Turn shadows off on overhead clutter ([[Lighting and Atmosphere]]).
- A **color meaning table** for the game (danger, reward, interactable, locked). Check new art against it in playtests.

## Weaknesses or outdated information

- It is aimed at branded experiences, where looks matter more than systems. There is little about gameplay loops.
- There are no performance numbers for lights, Atmosphere or Future lighting on phones.
- The plugin names are garbled in the captions. They are not linked here because their pages were not seen.

## How it improves our games

Clean the Party! has a **soft and chunky** style and many rooms.

1. **Mess colors:** check that the colors marking dirt and mess do not read as danger. Red tints could make kids avoid the very spots they should clean.
2. **Graybox:** block out each new room first.
3. **Spawn view:** compose the spawn view so the first mess and the next room are both on screen.
4. **Lighting:** give each room a mood with a two- or three-color palette.

Confidence: **Source-backed** (the playtest anecdote); for our game this is a **Hypothesis** to check in one playtest.

## Scores (1–5)

Technical 2 · Practical 4 · Depth 3 · Credibility 4 · Modern 3 · Demonstrated results 3 · Unique 4 · Applicable 4 · **Total 27/40**

## References

- [Finding Your Art Direction | RDC 2024](https://www.youtube.com/watch?v=vWx8UTxsi0A) — official RDC talk · concept, graybox, lighting and color process
- Related vault notes: [[Art Styles of Top Games]] · [[Environment and Map Design]] · [[Lighting and Atmosphere]] · [[Thumbnails Icons and Titles]]

Links: [[Top 20 Roblox Development Videos]] · [[Roblox Development Intelligence - Master Index]] · [[00 Home]]
