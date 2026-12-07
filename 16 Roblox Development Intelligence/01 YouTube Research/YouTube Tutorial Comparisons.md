---
title: YouTube Tutorial Comparisons
date: 2026-12-06
tags: [dev-intelligence, youtube, comparison]
status: researched
---

Where the Top 20 sources disagree or leave things incomplete, and which advice wins. Each row names the sources, the resolution, and the evidence behind it. Use this before copying any tutorial pattern into a game.

## Disagreements and resolutions

| Topic | Source A says | Source B says | Resolution | Evidence |
|---|---|---|---|---|
| Where VFX run | Play VFX on the server so everyone sees them ([[YT - How to Actually Use VFX in Roblox (Develuper)]]) | Never tween, animate or CFrame visual objects on the server ([[YT - Your Roblox Game Lags and How to Fix It (Crusherfire)]]); the *Dead Rails* droplets became client-only ([[YT - Top Game Performance Tales (RDC 2025)]]) | **The server validates and decides; every client renders** (`FireAllClients` with the position) | Source-backed (RDC incident plus measured bandwidth) |
| Scaling UI | Scale the whole ScreenGui with UIScale (common practice) | Don't; use a unit system driven by screen size plus Flex layouts ([[YT - Using UI Frameworks to Conquer Code Complexity (RDC 2024)]]) | Use scale sizing, aspect constraints and layouts; UIScale only on single components | Source-backed (shipped *Lua Learning*) |
| PC vs mobile UI | Separate UIs per device (common in older games) | One universal scaling UI, with small per-input changes ([[YT - Mobile UI UX for Roblox (Roblox Creators)]]) | **One UI**: design for mobile first, then scale up | Source-backed (two shipped studios) |
| `wally.lock` | Add it to `.gitignore` ([[YT - How Big Studios Develop on Roblox (Leif)]]) | Lockfiles are normally committed for reproducible installs (general practice) | Commit it in game repos | Hypothesis (Wally's own docs not checked) |
| Hover feedback | MouseEnter tweens ([[YT - Making Good UI is Easy (ByteBlox)]]) | Touch has no hover; one developer estimates 70–80% of players are on mobile ([[YT - Mobile UI UX for Roblox (Roblox Creators)]]) | Press-down feedback plus gamepad selection; hover is a bonus | Source-backed |
| Sounds in memory | Create sounds on demand and destroy them after (Crusherfire) | — | On demand for rare sounds; **preload** frequent ones (clicks, pickups) so the first play doesn't stall | Hypothesis (needs a timing test) |
| Product ID from the client | Never let the client choose the product ([[YT - Sell Developer Products with ProfileStore (Rileybytes)]]) | A client can prompt any product itself | Server-gated prompts are defense in depth. **The security boundary is ProcessReceipt** plus context checks at grant time | Source-backed (receipt docs per the video) |
| Toolbox assets | "Don't be afraid to use the Toolbox" (Develuper); 5% of a 9,000-asset library (HollyHollers) | Free models can hide scripts (vault security notes) | Use after inspection: delete every script inside before use, and check licenses | Source-backed |
| React or Fusion | Benchmarks show Fusion about 2x slower (audience) | Fusion is fine in real apps, and naive React is slow too (panel) | Choose by team familiarity and animation needs; benchmark your own code | Source-backed (RDC panel) |
| Mesh triangle limit | 10,000 per mesh ([[YT - How I Made 9000 Assets (HollyHollers)]]) | 20,000 per mesh (Roblox modeling specs recorded in the vault) | **20,000** is current | Source-backed |

## Budgets quoted, side by side

| Budget | Value | Source | Status |
|---|---|---|---|
| Client memory before crash risk | about 1.4 GB on low-end devices; about 600 MB of content | RDC 2025 Performance Tales | Roblox staff rule of thumb |
| Cost per part | about 1 KB | RDC 2025 Performance Tales | Reduced since (same talk) |
| Scene draw calls | about 500 | Crusherfire, citing a community expert | Community rule |
| Scene triangles | about 500K | Crusherfire, citing a community expert | Community rule |
| Incoming network | under about 50 KB/s | Crusherfire; RDC 2025 (40–50 KB/s for big events) | Two sources agree |
| First-session milestone | within a few minutes | [[YT - Onboarding Essentials (Roblox Creators)]] | Official guidance |

## Gaps every tutorial shares

- No source tests on **gamepad**.
- None measures **accessibility** apart from the *Lua Learning* example.
- None covers **automated tests** beyond a mention of Jest-Lua.
- No independent tutorial links its advice to **analytics**; only official talks do.

## References

- Every row cites the video note that holds its source and timestamp.

Links: [[Top 20 Roblox Development Videos]] · [[Roblox Development Intelligence - Master Index]] · [[00 Home]]
