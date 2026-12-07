---
title: YT - Making Good UI is Easy (ByteBlox)
date: 2026-12-06
tags: [dev-intelligence, youtube, ui, ufx]
status: researched
---

A 17-minute beginner tutorial on making UI that "doesn't suck": scale-based sizing, a color palette where each color has one job, UI modifiers, custom image buttons, a tweened open animation and hover feedback. It is basic and wrong on one detail, but it covers the cheapest fixes for the most common amateur UI problems, which is why it reached 179K views.

## Source

| Field | Value |
|---|---|
| Video | [Making Good UI is EASY, People Are Just Lazy](https://www.youtube.com/watch?v=ZTzUHfMeYKA) |
| Channel | ByteBlox (141K subscribers) |
| Published | 2024-07-06 |
| Views | 179,167 (2026-12-06) |
| Length | 17 min, 7 chapters |
| Transcript | Full auto-generated English captions read (4,187 words) |

## Why it was selected

It was the highest-reach practical UI-basics video in the search. It walks through the amateur failures that [[UI Design Principles for Roblox]] warns about. It is here as the beginner baseline and ranks low on depth.

## Main techniques (timestamps)

- **01:23 Scale, not Offset:** size frames with Scale so they follow the screen size.
  - Correction: Scale 0.1 is 10% of the parent, not "0.1%" as he says.
  - Pair it with UIAspectRatioConstraint so shapes don't stretch. The video does not cover this.
- **01:25–05:54 Palette by role:**
  - Choose colors that match the game's mood (a gore shooter should not have bubbly pink menus).
  - Give every color one job: base, outline, text and button outline.
  - He stores them as Color3Values in a Configuration.
  - Consistent roles matter more than the exact colors.
- **06:12 Know the modifiers:** UIGradient on titles, UICorner, and UIStroke with `ApplyStrokeMode = Border` on buttons.
- **06:45 Custom images:**
  - Draw your own buttons and icons (shine, non-rectangular shapes) instead of default frames.
  - Export a transparent PNG, upload it and use it in an ImageButton with `BackgroundTransparency = 1`.
- **10:05 Open animation:**
  - Start the frame off-screen (Y scale 1.2).
  - Tween it to its resting position in 0.1–0.2 s with `EasingStyle.Back`, which overshoots and settles.
  - Optionally add a blur behind the menu.
- **14:51 Hover feedback:** a small grow or shrink tween on MouseEnter, so the UI "responds to everything I do".
- **16:05 No clutter:** a new player must understand every section at a glance.

## Key takeaways

1. The cheapest quality jump comes from scale sizing, a palette where each color has a job, custom icons, and motion on open and hover.
2. Consistency (each color has one job) beats a "perfect" palette.
3. Every interaction should respond visibly.

## Practical applications (Roblox)

- Keep the palette as named roles (Surface, Outline, Text, Accent, Danger) in a ModuleScript theme rather than loose Color3Values, so code and design share one source ([[Color Typography and Iconography]], `11 LihFolk V2/05 UI and UX/UI Design Systems.md`).
- Cancel the running tween before starting a new one, so spam-clicking can never leave a menu half-open (untested snippet):

```lua
--!strict
local TweenService = game:GetService("TweenService")
local OPEN = TweenInfo.new(0.18, Enum.EasingStyle.Back, Enum.EasingDirection.Out)
local running: { [GuiObject]: Tween } = {}

local function openMenu(frame: GuiObject, restPos: UDim2)
	local old = running[frame]
	if old then
		old:Cancel()
	end
	frame.Position = restPos + UDim2.fromScale(0, 0.6) -- start below the rest position
	frame.Visible = true
	local tween = TweenService:Create(frame, OPEN, { Position = restPos })
	running[frame] = tween
	tween:Play()
end
```

- Hover only works with a mouse. Give touch and gamepad players an equivalent: a press-down scale on input began, and a `SelectionImageObject` for gamepad focus ([[Mobile Console and Responsive UI]]).

## Weaknesses or outdated information

- He gets the meaning of Scale wrong (10%, not 0.1%).
- It skips what makes scale-based UI work on phones: AnchorPoint, UIAspectRatioConstraint, UIPadding, layouts, safe areas and text scaling.
- MouseEnter never fires on touch, so phone players get no hover feedback.
- The upload path he shows (background removal site, then a decal upload) is from 2024. The current Creator Hub or Asset Manager flow may differ (unverified).
- It ends with an ad for a paid course, and there is no evidence from a shipped game.

## How it improves our games

Clean the Party!'s `src/client/UI.luau` already uses TweenService and `Activated` throughout (repo grep, 2026-12-06). Use the video as a three-point audit:

1. Spam-click every menu button and check that no tween leaves a menu stuck.
2. Check that every hover effect has a touch and gamepad equivalent.
3. Check that the colors come from one theme table with named roles.

Confidence: the current state is **Observed** from the code; the improvements are a **Hypothesis** until playtested.

## Scores (1–5)

Technical 2 · Practical 4 · Depth 2 · Credibility 3 · Modern 3 · Demonstrated results 1 · Unique 2 · Applicable 5 · **Total 22/40**

## References

- [Making Good UI is EASY, People Are Just Lazy](https://www.youtube.com/watch?v=ZTzUHfMeYKA) — YouTube tutorial · beginner UI checklist
- Related vault notes: [[UI Design Principles for Roblox]] · [[Color Typography and Iconography]] · [[UI Animation and Juice]] · [[Mobile Console and Responsive UI]]

Links: [[Top 20 Roblox Development Videos]] · [[Roblox Development Intelligence - Master Index]] · [[00 Home]]
