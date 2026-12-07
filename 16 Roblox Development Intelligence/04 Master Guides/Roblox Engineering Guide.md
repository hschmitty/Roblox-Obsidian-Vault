---
title: Roblox Engineering Guide
date: 2026-12-06
tags: [coding, architecture, performance, tooling, master-guide, roblox-dev-intel]
status: researched
---

# Roblox Engineering Guide

How to set up, structure, secure, test and speed up Roblox code. It covers:

- a Rojo project with a linter, a formatter and packages;
- server authority and safe data;
- visuals on the client;
- performance budgets and the measured order of fixes.

It synthesizes these videos and the repo research:

- [[YT - How Big Studios Develop on Roblox (Leif)]]
- [[YT - Using UI Frameworks to Conquer Code Complexity (RDC 2024)]]
- [[YT - Sell Developer Products with ProfileStore (Rileybytes)]]
- [[YT - How to Actually Use VFX in Roblox (Develuper)]]
- [[YT - Top Game Performance Tales (RDC 2025)]]
- [[YT - Your Roblox Game Lags and How to Fix It (Crusherfire)]]
- [[Roblox GitHub Repository Evaluations]]

Depth is in:

- [[Project Architecture and Frameworks]]
- [[Open Source Libraries]]
- [[Code Performance and Optimization]]
- [[Networking and Remotes]]
- [[Security and Anti-Exploit]]
- [[Data Saving and Player Profiles]]
- [[Roblox Development Principles]]

Evidence labels:

| Label | Meaning |
|---|---|
| **Official** | Roblox docs or Roblox staff |
| **Source** | A named video, with a vault note |
| **Tested** | Checked this session |
| *Analysis* | Our reading of the evidence |
| *Hypothesis* | Not yet tested |

## 1. Tooling baseline

| Tool | Job | Score in [[Roblox GitHub Repository Evaluations]] |
|---|---|---|
| git | Version control: not optional, even solo (Source: Leif) | — |
| Rojo 7.6 | Syncs files with Studio (Tested: built a 31-module test place) | 98 |
| Rokit | Pins tool versions per project | 91 |
| Wally (or pesde) | Packages | 90 (pesde 81) |
| Selene | Linter | 94 |
| StyLua | Formatter | 92 |
| luau-lsp | Types, autocomplete, analysis | 94 |

The install recipe and a `wally.toml` example are in [[Roblox GitHub Repository Evaluations]]. A linter and a formatter catch whole classes of mistakes automatically, so they don't depend on memory (Source: Leif).

## 2. Architecture rules

- **Services and controllers.** Services run on the server and controllers on the client. One loader runs every module's `Init`, then every `Start` ([[Project Architecture and Frameworks]]).
- **Server authority.** The client sends intent; the server validates everything and owns all state. Validation means type checks, per-player rate limits, range clamps, and ownership or distance checks (the user's CLAUDE.md; the snippet in the Develuper note).
- **One state store for UI.** UI is a function of state, with game data in one store, for example Charm atoms (Source: Leif).
- **Networking.** Send state, not frames. For high-volume traffic, use typed, buffer-packed remotes (Blink or Zap) ([[Networking and Remotes]]; Source: Crusherfire).
- **Keep server-only data off instances.** Everything on an instance replicates and costs memory, so server-only data belongs in Luau tables, never in attributes or tags on thousands of parts (Source: Performance Tales).
- **Data.** Use session-locked profiles (ProfileStore). Grant purchases only after saving, deduplicated by PurchaseId, with an in-flight guard ([[Monetization Master Guide]] §6; Source: Rileybytes).
- **Visual motion runs on the client,** timed by `Workspace:GetServerTimeNow()`. `BulkMoveTo` moves many parts in one call (Source: Crusherfire; snippet in that note).
- **Effects are validated by the server and rendered by clients:**
  - build them as templates plus attachments;
  - call `Emit` bursts on animation markers;
  - place them at the real raycast hit point (Source: Develuper).
- **Ship risky features behind a flag,** rolled out 10% → 50% → 100% (Source: [[YT - How Top Studios Use Analytics and Experimentation (RDC 2025)]]). Roblox's ConfigService gives live config values; the Studio MCP skill `rbx-configs-experimentation` covers it.

## 3. Security checklist

- [ ] Every remote handler: type-check each argument, rate-limit per player, clamp ranges, check ownership or distance, and ignore impossible states.
- [ ] Never trust a client's prices, damage, positions or "I finished" claims for rewards.
- [ ] Purchases are granted only by `ProcessReceipt` and pass checks ([[Monetization Master Guide]]).
- [ ] Policy checks (paid random items) fail closed.
- [ ] Toolbox models are checked for scripts before use ([[Third Party Asset Intake Review]]).

More in [[Security and Anti-Exploit]].

## 4. Performance: measure, then fix in this order

1. **Measure** with the Developer Console memory categories, the render stats (Ctrl+Shift+F2: draw calls, triangles) and the MicroProfiler (Source: Crusherfire).
2. **Cheap wins** (Source: Crusherfire):
   - Box or Hull collision;
   - shared MeshIds;
   - RenderFidelity Automatic;
   - sounds created only when needed;
   - the Workspace settings `PlayerCharacterDestroyBehavior`, `ClientAnimatorThrottling` and `PhysicsSteppingMethod = Adaptive`.
3. **Memory.** Budget about 600 MB of content for low-end phones and test on a real device (Source: Performance Tales, Roblox staff).
4. **Physics.** Sleep or anchor anything no player can touch, and never resize welded server parts every frame (Source: Performance Tales).
5. **Network.** Keep incoming traffic under about 50 KB/s (Source: Crusherfire, with RDC 2025 agreeing at 40–50 KB/s for big events).
6. **Worst-case tool.** Build a worst-case spawn tool before launch so a stress test takes one click (Source: Performance Tales).
7. **Streaming.** Keep `StreamingEnabled` on and QA it by forcing stream-out (see the streaming QA note linked from [[Code Performance and Optimization]]).

## 5. Testing

- **Unit tests** for pure modules (economy formulas, validators). The Studio MCP skill `rbx-unit-test` covers this. Test UI logic, not pixels (Source: RDC 2024).
- **Multi-client play tests** in Studio, then the Device Simulator, then a real phone ([[Device and Multiplayer Test Plan]]).
- **Studio MCP limit.** `require` inside `execute_luau` returns a separate module copy with no live state, so probe instances or fire the real remotes instead (rule promoted in the user's CLAUDE.md).
- **Done means seen:** a screenshot, video or remote probe for every ticked item.

## 6. Apply to Clean the Party

Observed on 2026-12-06 in the project folder. Already good:

- a Rojo project with `StreamingEnabled` on;
- server services and client modules;
- custom lint tools (`lint_emoji.py`, `lint_forward_refs.py`, `lint_strings.py`);
- hash-verified Studio sync;
- a `CTPDebug` test hook;
- `PolicyService` failing closed;
- receipts saved before `PurchaseGranted`.

| Step | Why | Evidence |
|---|---|---|
| Put the project under git (the folder is not a repository) and commit before the next big change | Every change is undoable; diffs show what changed | Source: Leif |
| Add Selene with the `roblox` standard library. Its undefined-variable rule should catch the same bug class as `lint_forward_refs.py` (a `local function` called above its definition reads an undefined global), plus more | One general linter instead of growing one-off scripts | *Hypothesis*: confirm on the codebase |
| Add StyLua and format once in its own commit | Consistent diffs | Source: Leif |
| Set the three Workspace settings in `default.project.json` (only `StreamingEnabled` is set now), then measure | Cheap performance wins | Source: Crusherfire; *Hypothesis* for this game |
| Audit the 57 `SetAttribute`/`AddTag`/`CollectionService` uses in 13 files for server-only data placed on many instances | Replication and memory cost | Source: Performance Tales |
| Add the in-flight guard to `PlayerData.GrantReceipt`, and replace the rollback with save-retry | Receipt race and coin loss on a failed save | [[Monetization Master Guide]] §8; *Hypothesis* |
| Switch `GetProductInfo` to `GetProductInfoAsync` (`UI.luau:1208`, `ShopShowroom.luau:724`) | The old call is deprecated | LihFolk `Game Passes.md` |
| Before launch, run a worst-case mess spawn plus a phone memory test | Crash risk is memory on phones | Source: Performance Tales |
| Split `UI.luau` (over 4,500 lines) by screen when a screen is next changed | Smaller files, fewer edit collisions | *Analysis* |

Status: these are recommendations, none applied. Collected in [[Clean the Party - Research-Backed Improvements]].

## References

- [How Big Studios Develop on Roblox (Leif)](https://www.youtube.com/watch?v=IJDg6tRJmHo)
- [Using UI Frameworks to Conquer Code Complexity (RDC 2024)](https://www.youtube.com/watch?v=OHqMLEL5QnY)
- [Sell Developer Products with ProfileStore (Rileybytes)](https://www.youtube.com/watch?v=8FIj3gmP5Ls)
- [How to Actually Use VFX in Roblox (Develuper)](https://www.youtube.com/watch?v=TkNZETIu0CM)
- [Top Game Performance Tales (RDC 2025)](https://www.youtube.com/watch?v=rwLEnBtXr30)
- [Your Roblox Game Lags and How to Fix It (Crusherfire)](https://www.youtube.com/watch?v=YWyJHwynM1M)
- [ProfileStore (MadStudioRoblox)](https://github.com/MadStudioRoblox/ProfileStore)

Links: [[Roblox Development Intelligence - Master Index]] · [[Coding MOC]] · [[Modeling and Asset Pipeline Master Guide]] · [[00 Home]]
