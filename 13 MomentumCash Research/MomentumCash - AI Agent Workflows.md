---
title: MomentumCash - AI Agent Workflows
date: 2026-12-03
tags: [creator-research, momentumcash, ai-agents, claude-code, coding]
status: researched
---

# MomentumCash - AI Agent Workflows

These techniques from @momentumcash are about running Claude as a development agent rather than about any one game system. They cover memory that gets better over time, specialist agents that check each other, choosing a model, and learning from video. They are the parts most directly about improving coding skill. Each point is marked as either the creator's method or our own check of it. Official-doc checks are collected in [[MomentumCash - Claims and Verification]].

## Techniques

### 1. A self-improving memory file
**Creator's method** ([[MC 2026-11-18 Self-Improving Claude Method]]): every week, the agent reads its own run logs. Each mistake or correction becomes a one-line rule in CLAUDE.md.

**Verified against the docs:**
- CLAUDE.md loads at the start of every session.
- Project, user and local scopes exist.
- The docs recommend keeping each file under about 200 lines, with concrete, checkable rules.
- CLAUDE.md is context, not enforcement. Rules that must always run belong in hooks.

**Apply:**
- Write rules as one line, starting with a verb and ending with a check. Example: "Use `task.wait`, not `wait`; grep for `\bwait(` before committing."
- Move rules for specific folders (such as `src/server/`) into `.claude/rules/`.
- Prune duplicates once a month. A long, contradictory file is worse than a short one.

### 2. Research, build and review agents
**Creator's method** ([[MC 2026-11-08 Research Build Review Agents]]): three specialist agents check each other, and the team keeps a running mistakes file.

**Verified against the docs:**
- Claude Code subagents live in `.claude/agents/*.md`.
- Each one has its own context window, system prompt, `tools` allowlist and `model`.
- A read-only code reviewer is a documented example.

**Apply:**
- Give the reviewer only Read, Grep and Glob. A reviewer that cannot edit cannot quietly "fix" its way past a problem.
- Give the researcher a cheaper model, and keep the strongest model for the builder or the reviewer.
- Have the reviewer append confirmed mistakes to the same rules file used in technique 1. Together, the two techniques make a learning loop.

### 3. Critic loops for creative output
**Creator's method:**
- 3D: [[MC 2026-12-02 Clay Model First]], [[MC 2026-11-17 Model Quality Critic]].
- Animation: [[MC 2026-11-18 Blender Animation Critic Loop]].

A separate critic compares the output with a reference and loops until it passes.

**Apply:** the critic needs a rubric, or "passes" means nothing. Give it the reference, the output (screenshots or a contact sheet), and 4–6 pass/fail criteria. Have it return specific fixes, such as frame numbers or part names. Stop after N rounds to avoid endless polishing.

### 4. Choosing a model
**Creator's method** ([[MC 2026-11-09 Fable 5.2 Release]]): use Opus 5.5 by default and Fable 5.2 for the hardest reasoning and for reviews.

**Verified against the docs:**
- Fable 5.2 API pricing is $8 / $40 per million input/output tokens; Opus 5.5 is $4 / $20.
- The official models overview says to start with Opus 5.5 and move up when it falls short.
- Fable is not on the Free plan.

**Apply:** run routine Luau edits on Opus. Use Fable for architecture decisions, hard bugs, or final review of a large change.

### 5. Learning from video at scale
**Creator's method** ([[MC 2026-11-20 Learn From My Videos Prompt]], [[MC 2026-11-08 Study Top 20 YouTube Videos]]): download videos with yt-dlp, transcribe them, extract the tips, then apply the ones that fit your game.

**Apply:** this folder is the output of that workflow. The pipeline is described in [[MomentumCash - Creator Knowledge Hub]]. It is reusable for other creators.

### 6. Thinking tools and report formats
- **Mental models** ([[MC 2026-11-17 Mental Models]]):
  - Ask the agent to name one second-order effect and one failure mode (inversion) before any design change.
  - This is cheap to add as a planning rule.
- **Reports as audio** ([[MC 2026-11-11 Reports As Podcast]]):
  - Long reports are turned into a NotebookLM audio overview.
  - Useful for playtest summaries. How the creator gathered the data was not shown.
- **Packaging workflows as skills** ([[MC 2026-11-18 Free 3D Modeling Skill]], [[MC 2026-11-08 Game Design Repos To Skill]]):
  - Turn a repeated workflow into a Claude skill so it runs the same way every time.
  - This vault's `.plugins/` folder already does this for notes.

## Example: a read-only reviewer subagent (our own, untested)

```markdown
---
name: luau-reviewer
description: Reviews Luau changes after edits. Use proactively after code changes.
tools: Read, Grep, Glob
model: inherit
---
Review the changed Luau files for: missing --!strict, deprecated wait/spawn/delay,
RemoteEvent handlers that trust client input, and memory leaks from unremoved
connections. Report file:line and a one-line fix for each problem. Do not edit files.
```

## References

- [Manage Claude's memory](https://code.claude.com/docs/en/memory) — official docs · CLAUDE.md scopes, loading, size guidance
- [Subagents](https://code.claude.com/docs/en/sub-agents) — official docs · subagent context, tools and model fields, reviewer example
- [Models overview](https://platform.claude.com/docs/en/about-claude/models/overview) — official docs · Fable 5.2 and Opus 5.5 pricing and positioning
- [Claude pricing](https://claude.com/pricing) — official pricing · which plans include Fable
- Video sources: the linked MC records (TikTok, @momentumcash)

Links: [[MomentumCash - Creator Knowledge Hub]] · [[00 Home]]
