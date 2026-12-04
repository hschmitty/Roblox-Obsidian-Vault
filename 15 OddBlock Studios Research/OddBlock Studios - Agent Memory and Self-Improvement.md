---
title: OddBlock Studios - Agent Memory and Self-Improvement
date: 2026-12-04
tags: [creator-research, oddblockstudios, ai-agents, claude-code, memory, obsidian]
status: researched
---

# OddBlock Studios - Agent Memory and Self-Improvement

Five videos on making an agent get better between sessions. They describe the same system this vault already uses: a lessons log the agent reads before work, an Obsidian vault with a graph so it loads only the relevant notes, and skills made from videos. His numbers are his own and unverified, but the method matches what [[MomentumCash - AI Agent Workflows]] describes.

## Creator's methods

- **Self-Improvement Loop** ([[OB 2026-11-19 Self-Improvement Loop Method]]): after each job, the agent reads its own session log, finds where it went wrong and writes a rule. He says one fix (stop re-reading huge files) cut a run from about 650,000 to 353,000 tokens (unverified).
- **Weekly Lessons From Logs** ([[OB 2026-11-18 Weekly Lessons From Logs]]): once a week, read every run's log for failures, wasted time and user corrections, and save each as a short rule.
- **Knowledge Graph Method** ([[OB 2026-11-19 Knowledge Graph Method]]): one folder per part of the game, plus a rules file: read the hub first, log every change, write why each bug happened. A graph lets a question pull only linked notes. He says this cut about 32,000 tokens to about 1,300 (unverified).
- **Video to Skill** ([[OB 2026-11-20 Video to Skill Method]]): give Claude a YouTube link. It reads the transcript, grabs frames when important text is on screen, and saves the steps as a reusable skill. This is the same pipeline used to build this research.
- **Bypass Permissions joke** ([[OB 2026-11-13 Bypass Permissions Joke]]): a fake permission prompt asking to email your SSN to a scammer, answered "Yes, don't ask again". A useful reminder of why permission prompts exist.

## How this vault already does it

| His method | This vault |
|---|---|
| Lessons log read before work | [[Agent Mistakes and Lessons]] and per-project `mistakes_and_lessons.md` |
| Rules file: read the hub first | `AGENTS.md` and the global CLAUDE.md rules |
| Graph so only linked notes load | `kb.py search` / `kb.py brief`, plus Graphify |
| Log why each bug happened | Log entries need a root cause and a prevention rule |
| Video to skill | `creator-research/` pipeline and the `.plugins/` skill builds |

## Checked against the docs

| Claim | Status | Note |
|---|---|---|
| Claude Code keeps session logs an agent can read | ✅ | Sessions are saved as JSONL transcripts on disk |
| Skills load only when relevant | ✅ | Skill descriptions are loaded up front; the body loads when used |
| Token savings (32k → 1.3k; 650k → 353k) | ❓ | His measurements; not checked |
| He worked with top tech companies on measuring agents | ❓ | Self-reported |

## Apply to your coding and Roblox development

1. **Keep the weekly review.** Once a week, ask the agent to read recent session logs and add only rules that have evidence behind them. Prune duplicates. A short, true rule list beats a long one.
2. **Write why, not just what.** Every bug fix gets one line on its root cause. That is what turns a log into a rule.
3. **Search before reading.** Use `kb.py brief` to load a few notes instead of whole folders. This is the main lesson of his token numbers, whatever the exact figures are.
4. **Turn a good tutorial into a skill once.** Then call the skill instead of re-explaining it in every chat.
5. **Never auto-approve risky actions.** Keep permission prompts on for anything that sends data, deletes or publishes.

## References

- [[OB 2026-11-19 Self-Improvement Loop Method]] · [[OB 2026-11-19 Knowledge Graph Method]] — creator videos, primary sources
- [Claude Code memory](https://docs.claude.com/en/docs/claude-code/memory) — official docs · CLAUDE.md scopes
- [[MomentumCash - AI Agent Workflows]] — the same ideas from another creator

Links: [[OddBlock Studios - Creator Knowledge Hub]] · [[Agent Mistakes and Lessons]] · [[00 Home]]
