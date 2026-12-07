---
title: YT - How Big Studios Develop on Roblox (Leif)
date: 2026-12-06
tags: [dev-intelligence, youtube, tooling, workflow, rojo]
status: researched
---

A 16-minute setup guide to the professional Roblox toolchain: VS Code with Luau LSP, Rokit, Rojo live sync, Wally packages, Selene linting, StyLua formatting, and Git with GitHub. It has the most views of any video in this set (768K). That reach shows how much demand there is for leaving the Studio-only workflow. The steps are mechanical and current, and the exact commands are in the description.

## Source

| Field | Value |
|---|---|
| Video | [How Big Studios Develop on Roblox](https://www.youtube.com/watch?v=IJDg6tRJmHo) |
| Channel | Leif (34.2K subscribers) |
| Published | 2025-05-19 |
| Views | 768,125 (2026-12-06), 29.9K likes |
| Length | 16 min, 11 chapters |
| Transcript | Full auto-generated English captions read (1,855 words), plus the command list in the description |

## Why it was selected

Version control, packages and linting are the foundation that every other engineering practice in this research needs. This is the clearest current walkthrough, and the views (about 22 times the channel's subscriber count) show it is the one players and developers actually find.

## Main techniques (timestamps)

- **00:24 Why leave Studio-only:**
  - Undo does not survive a session.
  - Without version control there are no restore points.
  - Working with others means "don't touch that script" messages.
  - The editor is weak: little IntelliSense, refactoring or linting.
- **01:31 What each tool does:**
  - Rojo syncs files on disk with Studio.
  - Git makes restore points, and GitHub backs them up and enables collaboration.
  - Wally installs shared libraries (ProfileService, React, Fusion).
- **02:18 Install:** VS Code, plus Rokit, which manages the toolchain (Rojo, Wally and so on). Restart after installing.
- **03:24 Rojo:**
  - Run `rokit init`, `rokit add rojo`, `rojo init`.
  - Remove the Workspace entries from `default.project.json` unless Rojo should own those instances.
  - Naming: `.server.luau` is a Script, `.client.luau` is a LocalScript and plain `.luau` is a ModuleScript.
  - Install the Studio plugin from VS Code and connect.
- **05:43 Editor quality:**
  - The Selene linter (`selene.toml` with the Roblox standard library).
  - StyLua with format-on-save.
  - Luau LSP auto-imports, which write `require` paths and `GetService` calls for you.
- **07:56 Wally:**
  - Run `rokit add wally`, `rokit add wally-package-types`, `wally init`.
  - Add dependencies to `wally.toml`. Server-only packages such as ProfileService go under a separate server-dependencies section.
  - `wally install` creates `Packages` and `ServerPackages`. Map them in the project file (ReplicatedStorage and ServerScriptService).
  - Run `wally-package-types -s sourcemap.json Packages/` to get types.
- **11:13 Git:**
  - Initialize the repo and ignore the installed packages and generated files.
  - Commit from the Source Control tab and publish to GitHub.
- **13:18 Branches:** one feature branch per change, merged by pull request, then pull locally.

## Key takeaways

1. Version control is not optional, even when working solo.
2. A linter and a formatter catch whole classes of mistakes automatically, so they don't depend on memory.
3. Packages through Wally make libraries such as ProfileStore, React and Charm one line to add and update.

## Practical applications (Roblox)

- The starter `selene.toml` is one line (`std = "roblox"`). Run Selene before every sync, the same way the emoji lint runs today.
- Commit a `.gitignore` that excludes `Packages/`, `ServerPackages/` and `sourcemap.json`.
- Use the feature-branch workflow even solo: one branch per system, merged once it passes a playtest.

## Weaknesses or outdated information

- **`wally.lock`:** he adds it to `.gitignore`. Lockfiles are normally committed so every machine installs the same versions. Treat ignoring it as a choice, not a rule (Wally's own recommendation was not checked here).
- **Missing topics:** what Rojo does not sync back (instances built in Studio), working with Team Create, CI checks and testing.
- **Unverified claim:** "used across games with over 150 million plays".

## How it improves our games

- **Version control (highest-value fix):** the Clean the Party! project folder is **not a Git repository** (session environment, 2026-12-06). It already uses Rojo (`src/`, `build/`), so `git init` plus a private GitHub remote would give it restore points at almost no cost.
- **Lint and format:** Selene and StyLua are not installed on this machine. Adding them through Rokit turns several entries in `mistakes_and_lessons.md` into mechanical checks, which is the CLAUDE.md rule for repeated mistakes.

Confidence: the missing Git is **Observed**; the benefit is **Source-backed** (standard practice).

## Scores (1–5)

Technical 3 · Practical 5 · Depth 3 · Credibility 4 · Modern 4 · Demonstrated results 2 · Unique 3 · Applicable 5 · **Total 29/40**

## References

- [How Big Studios Develop on Roblox](https://www.youtube.com/watch?v=IJDg6tRJmHo) — YouTube tutorial · toolchain setup with commands
- [Rokit](https://github.com/rojo-rbx/rokit) — toolchain manager, linked in the description
- [Wally](https://wally.run/) — package registry, linked in the description
- [Selene](https://kampfkarren.github.io/selene/) — Luau linter docs, linked in the description
- Related vault notes: `11 LihFolk V2/01 Studio and Workflow/External Tooling - Rojo Wally Selene StyLua.md` · [[Project Architecture and Frameworks]] · [[Open Source Libraries]] · [[Roblox GitHub Repository Evaluations]]

Links: [[Top 20 Roblox Development Videos]] · [[Roblox Development Intelligence - Master Index]] · [[00 Home]]
