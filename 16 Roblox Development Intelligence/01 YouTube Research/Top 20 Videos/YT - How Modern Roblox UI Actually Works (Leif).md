---
title: YT - How Modern Roblox UI Actually Works (Leif)
date: 2026-12-06
tags: [dev-intelligence, youtube, ui, react-luau]
status: researched
---

A 15-minute tutorial from 2026 that builds a menu in React Luau (Roblox's port of React), covering mounting, state, effects, refs, bindings and external state. It is the clearest modern beginner explanation of **declarative UI** on Roblox. It also names the toolchain that pro UI uses: React and ReactRoblox through Wally, UI Labs stories, Ripple for motion and Charm for game state.

## Source

| Field | Value |
|---|---|
| Video | [How Modern Roblox UI Actually Works](https://www.youtube.com/watch?v=Ezk3vEOvv8o) |
| Channel | Leif (34.2K subscribers) |
| Published | 2026-01-03 |
| Views | 190,729 (2026-12-06) |
| Length | 15 min, 14 chapters |
| Transcript | Full auto-generated English captions read (2,405 words). The code is shown on screen and was not read; this analysis covers the narration only. |

## Why it was selected

It is the highest-reach modern explanation of declarative UI: views are about 5.6 times the channel's subscriber count. It explains in beginner terms the architecture the RDC 2024 panel recommends ([[YT - Using UI Frameworks to Conquer Code Complexity (RDC 2024)]]). It also adds a build order to the vault's `11 LihFolk V2/05 UI and UX/Declarative UI - React-Lua and Fusion.md`.

## Main techniques (timestamps)

- **00:00 Declarative UI:** when state changes, the UI updates itself. Components are reusable, so one menu component makes two different menus from different props.
- **00:57 Mounting:**
  - Create a ScreenGui container.
  - Call `ReactRoblox.createRoot(container)`, then `root:render(app)` from a client script.
  - Packages come from Wally: `jsdotlua/react@17.2.1` and `jsdotlua/react-roblox@17.2.1`.
- **02:40 Elements are not instances.** An element is a lightweight description: `createElement(type, props, children)`, where the type is an instance class name or your own component. Alias it as `e` to keep the code readable.
- **03:43 A menu component:** a Frame with UICorner, UIStroke and TextLabel children. Unset properties keep their defaults.
- **05:04 Props:** give the component a Luau props type and read every visual value from it instead of hard-coding it.
- **05:59 UI Labs storybook:**
  - A story is a function that mounts the UI into the target it receives and returns a cleanup function that unmounts it.
  - Components update live in Studio without pressing Play.
- **07:21 Lists:** return several elements inside a `React.Fragment`, not a bare table.
- **07:52 useState:** returns the value and a setter. Calling the setter re-renders the component (counter example).
- **09:53 useEffect:**
  - Use it for side effects such as connections, timers and listening to game state.
  - Return a cleanup function.
  - Pass the state the effect reads as dependencies. An empty table runs it once. With no array it runs on every render, which is usually a bug.
- **10:58 Conditional rendering:** an effect connects UserInputService (F key) to toggle a `shown` state, disconnects in cleanup, and the menu renders only when `shown` is true.
- **11:58 useRef:**
  - Stores values outside the render cycle.
  - The `ref` prop gives the real instance, for example to call `TextBox:CaptureFocus()`.
- **12:44 Bindings for animation:** `useBinding` updates subscribed properties without re-rendering, so per-frame motion stays cheap. For tweens and springs he recommends Ripple.
- **13:51 External state:**
  - UI-only state (menu open, selected tab, highlighted item) lives in React.
  - Game data (coins, inventory, settings) lives in an external reactive store (he uses Charm) that components subscribe to.

## Key takeaways

1. UI is a function of state. UI-only state stays in components, and game data lives in one external store that components subscribe to.
2. Never set state every frame. Per-frame values go through bindings or a spring library, which update properties without re-rendering.
3. Every effect returns its cleanup, and its dependency list must be correct.
4. A storybook (UI Labs) lets you build and tweak components without a playtest, which is the biggest iteration-speed gain.

## Practical applications (Roblox)

- **New projects with many menus:** React + ReactRoblox (Wally), Charm for the store, Ripple for motion and UI Labs for stories. This needs Rojo and Wally (`11 LihFolk V2/01 Studio and Workflow/External Tooling - Rojo Wally Selene StyLua.md`). The repositories are scored in [[Roblox GitHub Repository Evaluations]].
- **Without React**, the two rules still apply: one source of truth for game state, and per-frame animation done outside state updates.
- Per-frame motion with a binding (untested snippet; React Luau API as narrated):

```lua
--!strict
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local React = require(ReplicatedStorage.Packages.React)
local e = React.createElement

local function Spinner(props: { image: string })
	local rotation, setRotation = React.useBinding(0)
	React.useEffect(function()
		local conn = RunService.RenderStepped:Connect(function(dt)
			setRotation((rotation:getValue() + dt * 90) % 360)
		end)
		return function()
			conn:Disconnect() -- cleanup on unmount
		end
	end, {}) -- empty dependency list: run once
	return e("ImageLabel", {
		Image = props.image,
		Rotation = rotation, -- binding: updates without a re-render
		BackgroundTransparency = 1,
		Size = UDim2.fromScale(0.1, 0.1),
	})
end

return Spinner
```

## Weaknesses or outdated information

- It skips the Rojo and Wally setup and points to an earlier video, so a beginner cannot follow it end to end from this video alone.
- It does not cover theming or design tokens, gamepad selection, mobile scaling, performance numbers, or how to migrate an existing instance-based UI.
- React Luau is pinned at 17.2.1 in the description. Check for a newer release before adopting it (not checked here).
- There is no evidence from a shipped game in the video itself.

## How it improves our games

Clean the Party! builds its UI imperatively in `src/client/UI.luau` with TweenService and no framework (repo grep, 2026-12-06).

- **Do not migrate mid-project.** The UI pass is almost done and a rewrite adds risk for no player-facing gain.
- **Adopt the principles:** check that the coin and inventory displays read from one client-side source rather than each widget polling on its own.
- **Next project:** start with React Luau, UI Labs and a store from day one.

Confidence: **Source-backed**, since it matches the RDC 2024 panel. The benefit for our games is a **Hypothesis**.

## Scores (1–5)

Technical 4 · Practical 4 · Depth 3 · Credibility 3 · Modern 5 · Demonstrated results 2 · Unique 3 · Applicable 3 · **Total 27/40**

## References

- [How Modern Roblox UI Actually Works](https://www.youtube.com/watch?v=Ezk3vEOvv8o) — YouTube tutorial · React Luau build order
- [React Luau API reference](https://react.luau.page/api-reference/react/) — library docs linked in the video description · hooks and elements
- [Ripple](https://github.com/littensy/ripple) — GitHub repo linked in the description · springs and tweens
- [Charm](https://github.com/littensy/charm) — GitHub repo linked in the description · atom-based state store
- Related vault notes: `11 LihFolk V2/05 UI and UX/Declarative UI - React-Lua and Fusion.md` · [[UI Tools Plugins and Kits]] · [[UI Implementation in Luau]]

Links: [[Top 20 Roblox Development Videos]] · [[Roblox Development Intelligence - Master Index]] · [[00 Home]]
