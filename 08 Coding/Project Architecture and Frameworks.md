---
title: Project Architecture and Frameworks
date: 2026-12-06
tags: [coding, architecture, frameworks]
status: researched
---

# Project Architecture and Frameworks

How to structure a Roblox codebase in 2026:

- **Files and sync:** files on disk, synced by Rojo, packages from Wally.
- **Server:** a thin loader that starts plain service modules. The server decides everything.
- **Client:** renders state, with one source of truth per kind of data.
- **UI:** a framework only where the UI is large.

This replaces the older "framework first" advice: Knit and Matter are archived.

## Layout (Rojo)

```text
src/
  server/            -> ServerScriptService
    Main.server.luau     loader: requires every Services/* module, calls Init then Start
    Services/            one module per system (Data, Shop, Economy, Rounds...)
  client/            -> StarterPlayerScripts
    Main.client.luau     loader for Controllers/*
    Controllers/         input, camera, UI, effects
  shared/            -> ReplicatedStorage.Shared
    Config.luau          tunable numbers in one place
    Types.luau           shared Luau types
    Net.luau             remotes (or generated Blink/Zap code)
Packages/            -> ReplicatedStorage.Packages (Wally, ignored by git)
ServerPackages/      -> ServerScriptService.ServerPackages
```

- File suffixes decide the script type: `.server.luau` is a Script, `.client.luau` a LocalScript, and `.luau` a ModuleScript ([[YT - How Big Studios Develop on Roblox (Leif)]]).
- Only code that clients need goes under ReplicatedStorage. Anything else stays server-side, which saves client memory and join time ([[YT - Your Roblox Game Lags and How to Fix It (Crusherfire)]]).

## Principles

1. **The server decides, clients render.**
  - Remotes carry requests, which the server checks for type, range, rate and ownership.
  - Visual motion (tweens, animations, VFX) runs on clients, synced by server time ([[YouTube Tutorial Comparisons]]).
2. **One source of truth per kind of data:**
  - Saved data lives in the profile (ProfileStore or a custom session-locked store).
  - Live UI state lives in a client store such as Charm, or in attributes, and widgets subscribe to it.
  - Never keep server-only data in tags or attributes on many parts. It replicates and costs client memory ([[YT - Top Game Performance Tales (RDC 2025)]]).
3. **Plain modules with explicit Init and Start**, not a framework: easier to read, test and hand to AI agents.
4. **Tunables in Config** so balance changes need no code edits, and can be moved to live config later.
5. **Every connection has an owner** (a Trove or Maid) that cleans up on despawn or close. Set `Workspace.PlayerCharacterDestroyBehavior = Enabled`.

## Choosing a framework

| Situation | Choice |
|---|---|
| Small or medium UI, few screens | Instances plus TweenService, with a theme table |
| Many menus, an inventory, a team of more than one | React Luau with Charm and UI Labs ([[YT - Using UI Frameworks to Conquer Code Complexity (RDC 2024)]]) |
| Animation-heavy micro-interactions | Fusion or Vide |
| Thousands of similar entities (NPCs, projectiles) | jecs ECS |
| Team writes TypeScript | roblox-ts |

## Loader (untested sketch)

```lua
--!strict
-- Main.server.luau: start every service in two phases
local services = {}
for _, module in script.Parent.Services:GetChildren() do
	if module:IsA("ModuleScript") then
		services[module.Name] = require(module) :: any
	end
end
for _, service in services do
	if service.Init then
		service.Init(services) -- wire references, no yielding
	end
end
for _, service in services do
	if service.Start then
		task.spawn(service.Start) -- may yield (DataStores, loops)
	end
end
```

## Mentioned in

- [[Audio Implementation in Luau]]
- [[UI Implementation in Luau]]
- [[UI Tools Plugins and Kits]]

## References

- [[Roblox GitHub Repository Evaluations]] (library scores) · [[YT - How Big Studios Develop on Roblox (Leif)]] (toolchain)
- `11 LihFolk V2/01 Studio and Workflow/External Tooling - Rojo Wally Selene StyLua.md` · `11 LihFolk V2/03 Architecture and Networking/Frameworks - Knit Matter and Others.md` · `11 LihFolk V2/03 Architecture and Networking/Server Authority and Validation.md`

Links: [[Coding MOC]] · [[00 Home]]
