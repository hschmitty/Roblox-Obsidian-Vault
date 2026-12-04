---
title: OddBlock Studios - Subagent Prompt Patterns
date: 2026-12-04
tags: [creator-research, oddblockstudios, ai-agents, claude-code, qa, testing]
status: researched
---

# OddBlock Studios - Subagent Prompt Patterns

Nine of @oddblockstudios's videos share one template: "Tell your Claude agent to deploy Sonnet subagents to…", followed by three to five **personas** or **areas**, each with one job, and an instruction to fix what they find. These are his most-viewed videos (the Rage Quit and Fake Player tests passed 110k views each). The prompts are short enough to reuse as written in your own words. The results are never shown, so treat them as test plans, not proof.

## The pattern

1. **One goal** ("find what makes players quit", "find what slows phones down").
2. **Three to five subagents, each with a narrow role.** The role is a persona ("a bored 10-year-old") or an area ("scripts", "effects").
3. **A concrete thing to report** (where they quit, the slowest item, a broken sound).
4. **A fix rule** ("fix the worst one first", "fix until all four would ship it").

This matches how Claude Code subagents are documented: each has its own context, a narrow prompt and its own tool allowlist. See [[MomentumCash - AI Agent Workflows]] for the setup details. A cheaper model is enough for reviewers and testers. Keep the strongest model for the agent that edits code.

## Creator's tests

| Test | Roles | Record |
|---|---|---|
| Rage Quit Test | Leave mid-purchase, mid-crate-roll, one second after a reward; rejoin and fix losses | [[OB 2026-11-28 Rage Quit Test]] |
| Fake Player Test | Speedrunner, shop hacker, button-mashing kid, player who quits when bored | [[OB 2026-11-19 Fake Player Test]] |
| Roast Test for Bosses | Picky 3D artist, bug tester, animator, bored 10-year-old | [[OB 2026-11-24 Roast Test for Bosses]] |
| Lag Hunt | Scripts, parts and models, effects, sounds and UI | [[OB 2026-11-20 Lag Hunt]] |
| Mobile GUI Emulator Pass | Every menu on every phone size in the device emulator | [[OB 2026-11-30 Mobile GUI Emulator Pass]] |
| Mute Test | Play with sound off; add a visual cue to every unclear moment | [[OB 2026-11-19 Mute Test]] |
| 3D Model Lag Fix | Collision fidelity, render fidelity, shadows, triangle budget, merging | [[OB 2026-11-17 3D Model Lag Fix]] |
| Tear Apart the Top 5 | Thumbnails, passes and prices, update logs, descriptions of the top five genre games | [[OB 2026-11-20 Tear Apart the Top 5]] |
| YouTube Genre Research Skill | Core loops, monetization, UI tricks, game-killing mistakes, merged into one skill | [[OB 2026-11-22 YouTube Genre Research Skill]] |

## Checked against the docs

| Claim or step | Status | Note |
|---|---|---|
| Subagents with their own roles and context | ✅ | Claude Code supports subagents in `.claude/agents/`, each with a prompt, tools and model |
| Box collisions, Automatic render fidelity, no shadows on tiny parts | ✅ | Matches Roblox performance guidance; see [[Performance Budgets and Optimization]] |
| "Keep models under 10K triangles" | ◑ | His own budget, not a Roblox rule. Sources disagree on the import limit, so check current mesh requirements |
| "Most kids play on mute" | ❓ | Not checked; no data found. The mute test is good practice anyway |
| An agent can drive the device emulator alone | ❓ | Depends on your tooling (Studio MCP, Studio Assistant playtest features) |

## Apply to your coding and Roblox development

1. **Run the Rage Quit Test before any game with developer products ships.** The agent cannot really "quit mid-purchase", so turn it into a code review plus a Studio test:
   - `ProcessReceipt` saves the grant **before** it returns `PurchaseGranted`. If the save fails, it returns `NotProcessedYet` so Roblox retries.
   - Each `PurchaseId` is recorded in the player's saved data, so a retry after a rejoin never grants twice.
   - Crate and roll results are decided and saved on the server **before** the animation plays. Quitting mid-animation then loses nothing and cannot be used to reroll.
   - Data saves on `PlayerRemoving` and in `game:BindToClose`, with session locking so a fast rejoin to another server does not load stale data.
   - Patterns: *Developer Products and ProcessReceipt* (LihFolk V2) · *Session Locking and Profile Libraries* (LihFolk V2).
2. **Run the Fake Player Test on onboarding.** Add one persona from our own checklist: "a new player who must know what to do within 10 seconds". Feed the results into [[Onboarding and First Session]]. The shop-hacker persona doubles as a server-trust review: every purchase, currency change and reward must be validated on the server.
3. **Use the Roast Test for any hero asset** (bosses, weapons, the lobby). The four roles cover art, bugs, motion and fun, which one reviewer usually mixes together.
4. **Run the Lag Hunt with a phone as the target.** Split it by area so each subagent reads less code. Fix the single worst item, then measure again (one change at a time). Budgets: [[Performance Budgets and Optimization]].
5. **Run the Mobile GUI pass on every new menu.** Check overlap, clipping and tap target size on the smallest phone preset. See [[Mobile Console and Responsive UI]].
6. **Write each test as a subagent file once, then reuse it.** For example, `.claude/agents/rage-quit-reviewer.md` with Read, Grep and Glob only. A reviewer that cannot edit reports problems instead of hiding them.
7. **Be honest about what agents cannot do.** Agents read code and run Studio tests; they do not play like humans (he jokes they "have aimbot"). Real playtests still win. See *Roblox Studio Assistant* (LihFolk V2) and *Roblox Studio MCP Server* (LihFolk V2) for what can be automated.

## References

- [[OB 2026-11-28 Rage Quit Test]] · [[OB 2026-11-19 Fake Player Test]] · [[OB 2026-11-24 Roast Test for Bosses]] — creator videos, primary sources
- [Claude Code subagents](https://docs.claude.com/en/docs/claude-code/sub-agents) — official docs · subagent files, tools and models
- [Roblox: Developer products](https://create.roblox.com/docs/production/monetization/developer-products) — official docs · ProcessReceipt rules
- [[OddBlock Studios - Claims and Verification]] — our checks

Links: [[OddBlock Studios - Creator Knowledge Hub]] · [[OddBlock Studios - Video Index]] · [[00 Home]]
