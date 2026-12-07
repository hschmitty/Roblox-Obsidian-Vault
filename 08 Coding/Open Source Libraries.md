---
title: Open Source Libraries
date: 2026-12-06
tags: [coding, libraries, open-source]
status: researched
---

# Open Source Libraries

A curated list of community libraries for Roblox, with licenses, and rules for vetting any library or free model before it goes into a game. Scores, evidence and the install recipe are in [[Roblox GitHub Repository Evaluations]], which has 32 repositories scored out of 100 on 2026-12-06.

## Picks by need

| Need | Library | License | Score | Notes |
|---|---|---|---|---|
| Player data with session lock | [ProfileStore](https://github.com/MadStudioRoblox/ProfileStore) | Apache-2.0 | 90 | Inspected; has a documented receipt pattern (`11 LihFolk V2/04 Data and Persistence/Purchase Data and Receipts.md`) |
| Signals and cleanup | [RbxUtil](https://github.com/Sleitnick/RbxUtil) (Signal, Trove) | MIT | 91 | Install through Wally, not raw folders |
| UI state | [Charm](https://github.com/littensy/charm) | MIT | 87 | Use react-charm's `useSignalState` and `useSignalBinding` |
| UI motion | [Ripple](https://github.com/littensy/ripple) | MIT | 82 | `createSpring`, `createTween`, `createMotion` |
| Declarative UI | [React Luau](https://github.com/jsdotlua/react-lua), [Fusion](https://github.com/dphfox/Fusion), [Vide](https://github.com/centau/vide) | MIT | 81–84 | See `11 LihFolk V2/05 UI and UX/Declarative UI - React-Lua and Fusion.md` |
| UI storybook | [UI Labs](https://github.com/PepeElToro41/ui-labs) | GPL-3.0 | 84 | A dev-time plugin; don't ship its code |
| Buffer networking | [Blink](https://github.com/1Axen/blink), [Zap](https://github.com/red-blox/zap) | MIT | 86 / 82 | Only for high-frequency traffic |
| Promises | [roblox-lua-promise](https://github.com/evaera/roblox-lua-promise) | MIT | 74 | Stable but rarely updated |
| ECS | [jecs](https://github.com/Ukendio/jecs) | MIT | 82 | Only for simulation-heavy games |
| Unit tests | [Jest-Lua](https://github.com/jsdotlua/jest-lua) | MIT | 71 | Recommended by the RDC 2024 UI panel |

**Archived, do not start new work on:** Knit, Matter, TestEZ, Remodel (use Lune) and Roact.

## Vetting rules (any library, plugin or free model)

1. **Source:** a public repository with a license file. A model with no repository counts as untrusted.
2. **Scan before use:**
  - Search for `require(` with a number (asset backdoors), `loadstring`, `getfenv`/`setfenv`, and HTTP calls to unknown hosts.
  - Delete every Script inside a free model unless you have read it.
3. **Install through a package manager** (Wally or pesde), pinned in a committed lockfile, so updates are deliberate.
4. **Read the license** before shipping. GPL code inside a game is a problem; a GPL dev tool is fine.
5. **Check maintenance:** prefer projects pushed in the last 6 months. Archived means migrate.

## Mentioned in

- (none yet)

## References

- Repository pages linked above · metadata via the GitHub REST API (2026-12-06) · source inspection of five cloned repositories
- [[Roblox GitHub Repository Evaluations]] · `11 LihFolk V2/01 Studio and Workflow/External Tooling - Rojo Wally Selene StyLua.md`

Links: [[Coding MOC]] · [[00 Home]]
