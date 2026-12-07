---
title: Roblox GitHub Repository Evaluations
date: 2026-12-06
tags: [dev-intelligence, github, tooling, libraries]
status: researched
---

32 open-source Roblox repositories, scored out of 100 on nine criteria, with a recommended stack and install recipe.

- **Metadata:** fetched from GitHub's public REST API without authentication on 2026-12-06.
- **Inspected:** five repositories were cloned (shallow, no scripts run) and scanned for red flags.
- **Built:** four of those were built into a test place with the installed Rojo 7.6.1.

**Verdict:**

- **Tooling:** Rokit, then Rojo, Wally, Selene, StyLua, luau-lsp and Lune.
- **Data:** ProfileStore.
- **Utilities:** RbxUtil's Signal and Trove.
- **High-frequency networking:** Blink or Zap.
- **UI in new projects:** React Luau with Charm, Ripple and UI Labs.
- **Avoid:** archived Knit, Matter, Remodel and TestEZ.

## Method and evidence levels

- **Fetch:** `Roblox-Dev-Research\tools\gh_meta.py`, one request per repository. GitHub's limit for unauthenticated requests stopped the run after 32 repositories.
- **Not fetched:** Iris, TopbarPlus, spr, creator-docs, Roblox-Client-Tracker and the Roblox Blender plugin. Fetch them in a later session.
- **Inspected:** ProfileStore, Charm (+ react-charm), Ripple, RbxUtil, Blink. Each was cloned with `--depth 1` into its own folder under `Roblox-Dev-Research\repos\`. They were grepped for `loadstring`, `getfenv`/`setfenv`, `require(<asset id>)` and HTTP calls, and their public APIs were read.
- **Built:** a test Rojo project mapping ProfileStore, Charm, Ripple, Signal and Trove built cleanly into a place with 31 ModuleScripts.
- **Not tested at runtime.** Running the libraries needs Lune or a Studio place, and neither was used. No downloaded binaries or install scripts were run.
- **Scoring:**

| Criterion | Max | Rule |
|---|---|---|
| Functionality | 15 | Does its job completely |
| Documentation | 10 | Docs site, examples |
| Maintenance | 15 | Last push: under 3 months 15, under 6 months 13, under 12 months 10, under 24 months 7, older 3, archived 0 |
| Compatibility | 10 | Current Rojo, Luau and Studio; available on Wally or pesde |
| Reliability | 10 | Production use, adoption |
| Security | 10 | Inspected and clean 9–10; metadata only 7; local binaries 8 |
| Licensing | 10 | MIT, Apache or MPL 10; GPL dev tool 7; no license detected 4 |
| Integration | 10 | Fits a Rojo and Luau stack |
| Usefulness | 10 | Value for our games |

## Scores

| Repo | Role | Stars | Last push | License | Fn | Doc | Mnt | Cmp | Rel | Sec | Lic | Int | Use | **Total** | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [rojo-rbx/rojo](https://github.com/rojo-rbx/rojo) | Files to Studio sync | 1,941 | 2026-10-31 | MPL-2.0 | 15 | 9 | 15 | 10 | 10 | 9 | 10 | 10 | 10 | **98** | Installed 7.6.1; test build passed |
| [Kampfkarren/selene](https://github.com/Kampfkarren/selene) | Linter | 859 | 2026-11-30 | MPL-2.0 | 13 | 9 | 15 | 10 | 9 | 8 | 10 | 10 | 10 | **94** | Metadata |
| [JohnnyMorganz/luau-lsp](https://github.com/JohnnyMorganz/luau-lsp) | Language server | 582 | 2026-12-05 | MIT | 14 | 8 | 15 | 10 | 9 | 8 | 10 | 10 | 10 | **94** | Metadata |
| [JohnnyMorganz/StyLua](https://github.com/JohnnyMorganz/StyLua) | Formatter | 2,368 | 2026-12-07 | MPL-2.0 | 13 | 8 | 15 | 10 | 10 | 8 | 10 | 10 | 8 | **92** | Metadata |
| [rojo-rbx/rokit](https://github.com/rojo-rbx/rokit) | Toolchain manager | 538 | 2026-09-27 | MIT | 13 | 8 | 15 | 10 | 8 | 8 | 10 | 10 | 9 | **91** | Metadata |
| [Sleitnick/RbxUtil](https://github.com/Sleitnick/RbxUtil) | Signal, Trove, Comm, Timer… | 481 | 2026-11-21 | MIT | 13 | 8 | 15 | 9 | 9 | 9 | 10 | 9 | 9 | **91** | Inspected, built |
| [UpliftGames/wally](https://github.com/UpliftGames/wally) | Package manager | 527 | 2026-10-12 | MPL-2.0 | 13 | 7 | 15 | 9 | 9 | 8 | 10 | 10 | 9 | **90** | Metadata |
| [lune-org/lune](https://github.com/lune-org/lune) | Standalone Luau runtime | 1,008 | 2026-11-30 | MPL-2.0 | 14 | 9 | 15 | 9 | 8 | 8 | 10 | 9 | 8 | **90** | Metadata |
| [luau-lang/luau](https://github.com/luau-lang/luau) | Language and CLI analyzer | 6,200 | 2026-12-04 | MIT | 14 | 9 | 15 | 10 | 10 | 8 | 10 | 7 | 7 | **90** | Metadata |
| [MadStudioRoblox/ProfileStore](https://github.com/MadStudioRoblox/ProfileStore) | Session-locked saving | 374 | 2025-07-31 | Apache-2.0 | 15 | 9 | 7 | 10 | 9 | 10 | 10 | 10 | 10 | **90** | Inspected, built |
| [littensy/charm](https://github.com/littensy/charm) | Atom state | 278 | 2026-11-27 | MIT | 13 | 7 | 15 | 9 | 7 | 9 | 10 | 9 | 8 | **87** | Inspected, built |
| [1Axen/blink](https://github.com/1Axen/blink) | Buffer networking IDL | 207 | 2026-11-19 | MIT | 13 | 8 | 15 | 9 | 7 | 9 | 10 | 8 | 7 | **86** | Inspected |
| [PepeElToro41/ui-labs](https://github.com/PepeElToro41/ui-labs) | Storybook plugin | 204 | 2026-10-14 | GPL-3.0 | 13 | 8 | 15 | 9 | 8 | 7 | 7 | 9 | 8 | **84** | Metadata |
| [centau/vide](https://github.com/centau/vide) | Reactive UI | 375 | 2026-10-26 | MIT | 13 | 8 | 15 | 9 | 7 | 7 | 10 | 9 | 6 | **84** | Metadata |
| [dphfox/Fusion](https://github.com/dphfox/Fusion) | Reactive UI | 833 | 2026-02-02 | MIT | 13 | 9 | 10 | 9 | 8 | 7 | 10 | 9 | 7 | **82** | Metadata and RDC 2024 |
| [littensy/ripple](https://github.com/littensy/ripple) | Springs and tweens | 144 | 2026-07-18 | MIT | 12 | 6 | 13 | 9 | 7 | 9 | 10 | 9 | 7 | **82** | Inspected, built |
| [red-blox/zap](https://github.com/red-blox/zap) | Buffer networking IDL | 192 | 2026-06-23 | MIT | 13 | 8 | 13 | 9 | 7 | 7 | 10 | 8 | 7 | **82** | Metadata |
| [roblox-ts/roblox-ts](https://github.com/roblox-ts/roblox-ts) | TypeScript to Luau | 1,350 | 2026-12-05 | MIT | 14 | 9 | 15 | 9 | 9 | 7 | 10 | 5 | 4 | **82** | Metadata |
| [Ukendio/jecs](https://github.com/Ukendio/jecs) | ECS | 489 | 2026-12-04 | MIT | 14 | 7 | 15 | 9 | 7 | 7 | 10 | 8 | 5 | **82** | Metadata |
| [jsdotlua/react-lua](https://github.com/jsdotlua/react-lua) | React port | 587 | 2025-05-23 | MIT | 14 | 7 | 7 | 9 | 10 | 7 | 10 | 9 | 8 | **81** | Metadata and RDC 2024 |
| [pesde-pkg/pesde](https://github.com/pesde-pkg/pesde) | Package manager | 137 | 2026-11-28 | MIT | 13 | 7 | 15 | 8 | 6 | 8 | 10 | 8 | 6 | **81** | Metadata |
| [rojo-rbx/rbx-dom](https://github.com/rojo-rbx/rbx-dom) | File formats (Rust) | 205 | 2026-11-18 | MIT | 13 | 6 | 15 | 9 | 9 | 7 | 10 | 4 | 3 | **76** | Metadata |
| [evaera/roblox-lua-promise](https://github.com/evaera/roblox-lua-promise) | Promises | 358 | 2024-08-06 | MIT | 13 | 8 | 3 | 9 | 9 | 7 | 10 | 9 | 6 | **74** | Metadata |
| [jsdotlua/jest-lua](https://github.com/jsdotlua/jest-lua) | Unit tests | 58 | 2024-12-23 | MIT | 12 | 7 | 7 | 7 | 7 | 7 | 10 | 7 | 7 | **71** | Metadata and RDC 2024 |
| [evaera/moonwave](https://github.com/evaera/moonwave) | Docs from comments | 251 | 2026-06-02 | MPL-2.0 | 11 | 8 | 10 | 8 | 7 | 7 | 10 | 6 | 4 | **71** | Metadata |
| [ffrostfall/ByteNet](https://github.com/ffrostfall/ByteNet) | Buffer networking | 188 | 2025-08-01 | MIT | 11 | 6 | 7 | 8 | 6 | 7 | 10 | 8 | 6 | **69** | Metadata |
| [Kampfkarren/hoarcekat](https://github.com/Kampfkarren/hoarcekat) | Storybook plugin | 150 | 2025-11-22 | none detected | 10 | 6 | 7 | 8 | 7 | 7 | 4 | 8 | 5 | **62** | Metadata |
| [Sleitnick/Knit](https://github.com/Sleitnick/Knit) | Framework (archived) | 631 | 2024-07-31 | MIT | 11 | 8 | 0 | 8 | 8 | 7 | 10 | 7 | 2 | **61** | Metadata |
| [evaera/matter](https://github.com/evaera/matter) | ECS (archived) | 141 | 2024-07-16 | MIT | 11 | 8 | 0 | 7 | 7 | 7 | 10 | 6 | 2 | **58** | Metadata |
| [Roblox/testez](https://github.com/Roblox/testez) | Tests (archived) | 210 | 2024-03-05 | Apache-2.0 | 9 | 6 | 0 | 6 | 6 | 7 | 10 | 6 | 3 | **53** | Metadata |
| [rojo-rbx/tarmac](https://github.com/rojo-rbx/tarmac) | Asset upload CLI | 35 | 2024-03-05 | MIT | 9 | 5 | 3 | 5 | 5 | 7 | 10 | 5 | 3 | **52** | Metadata |
| [rojo-rbx/remodel](https://github.com/rojo-rbx/remodel) | Place scripting (archived) | 175 | 2023-07-22 | MIT | 10 | 6 | 0 | 4 | 5 | 7 | 10 | 3 | 2 | **47** | Metadata |

## Inspection findings

- **ProfileStore 1.0.3:**
  - The public API was confirmed in source: `StartSessionAsync`, `IsActive`, `Reconcile`, `EndSession`, `AddUserId`, `Save`, `MessageHandler`, `LastSavedData`, `OnAfterSave` and `OnSessionEnd`.
  - The bundled `docs/devproducts` page gives two receipt patterns. The second, which caches purchase IDs and waits for `LastSavedData`, survives a DataStore outage before a crash; the author notes the simple pattern does not. This is the pattern in [[YT - Sell Developer Products with ProfileStore (Rileybytes)]].
  - Its only HTTP use is `GenerateGUID`.
- **Charm 0.11.1:**
  - Exports `atom`, `computed`, `effect`, `subscribe`, `observe`, `mapped` and `batch`.
  - The React bindings are `useSignalState` and `useSignalBinding` in react-charm 0.4.1. There is no `useAtom`, so don't write it.
- **Ripple 0.10.2:** exports `createSpring`, `createTween`, `createMotion`, `config` and `easing`.
- **RbxUtil:**
  - Runtime modules are clean.
  - `server-region/_codegen.luau` is a Studio-time script that downloads a public airports CSV from GitHub. It is not runtime code.
  - **Pitfall:** syncing raw module folders with Rojo pulls in `*.test` files, `package.json` and `wally.toml` as ModuleScripts. Install through Wally, or add `globIgnorePaths`.
- **Blink:**
  - An IDL compiler written in Luau. It validates client data on the receiving side.
  - Its own benchmark (2025-04-30, 1,000 fires per frame) shows Roblox remotes at about 16 FPS against 42 for Blink, 39 for Zap and 32 for ByteNet. Bandwidth dropped from hundreds of thousands of Kbps to about 42.
  - This is the **author's own stress test**, so judge it as such.

## Recommended stack

| Need | Use | Instead of |
|---|---|---|
| Toolchain | Rokit (`rokit.toml`) | Aftman, Foreman |
| Sync | Rojo 7 | Copy and paste between Studio and files |
| Packages | Wally (pesde as an alternative) | Vendored copies |
| Lint and format | Selene with StyLua, on save and in CI | — |
| Editor | VS Code with luau-lsp | Studio's editor for large code |
| Scripts and automation | Lune | Remodel (archived) |
| Player data | ProfileStore | Raw DataStore without a session lock |
| Utilities | RbxUtil Signal and Trove | Writing your own every project |
| Frequent network data | Blink or Zap | Many RemoteEvents per frame |
| UI (new projects) | React Luau with Charm, Ripple and UI Labs; Vide or Fusion for animation-heavy UI | Roact (archived) |
| Logic tests | Jest-Lua | TestEZ (archived) |
| Simulation-heavy games | jecs | Matter (archived) |
| Framework | Plain modules with a loader | Knit (archived) |

## Install recipe (new project, untested end to end here)

1. Install [Rokit](https://github.com/rojo-rbx/rokit) and run `rokit init`.
2. Add the tools: `rokit add rojo-rbx/rojo`, `UpliftGames/wally`, `Kampfkarren/selene`, `JohnnyMorganz/StyLua`, `lune-org/lune`. RbxUtil's own `rokit.toml` pins Rojo 7.6.0, Wally 0.3.2, Selene 0.32.0 and StyLua 2.6.0.
3. Run `wally init` and add dependencies. These are the versions on each repo's main branch on 2026-12-06; check the Wally index before pinning.

```toml
[dependencies]
Charm = "littensy/charm@0.11.1"
Ripple = "littensy/ripple@0.10.2"
Signal = "sleitnick/signal@2.0.3"
Trove = "sleitnick/trove@1.8.0"

[server-dependencies]
ProfileStore = "lm-loleris/profilestore@1.0.3"
```

4. Run `wally install`. Map `Packages` to ReplicatedStorage and `ServerPackages` to ServerScriptService in `default.project.json`.
5. Create `selene.toml` with `std = "roblox"`, and turn on format-on-save with StyLua.
6. Commit `rokit.toml`, `wally.toml`, `wally.lock` and `default.project.json`. Ignore `Packages/` and `ServerPackages/`.

## Limitations

- Most scores are based on metadata and public reputation, not use. Only the inspected rows have code evidence.
- Star counts and push dates change daily.
- Licenses were read from GitHub's detection. Check each repository's LICENSE file before shipping its code.

## References

- GitHub repository pages linked in the table · repository metadata via the public REST API (2026-12-06)
- Related vault notes: `11 LihFolk V2/01 Studio and Workflow/External Tooling - Rojo Wally Selene StyLua.md` · `11 LihFolk V2/05 UI and UX/Declarative UI - React-Lua and Fusion.md` · `11 LihFolk V2/03 Architecture and Networking/Frameworks - Knit Matter and Others.md` · [[Open Source Libraries]] · [[Project Architecture and Frameworks]]

Links: [[Roblox Development Intelligence - Master Index]] · [[00 Home]]
