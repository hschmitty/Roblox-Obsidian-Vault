---
title: MomentumCash - Claims and Verification
date: 2026-12-03
tags: [creator-research, momentumcash, verification, evidence]
status: researched
---

# MomentumCash - Claims and Verification

This note keeps two things apart: **what @momentumcash said or showed**, and **what was checked independently** against official documentation on 2026-12-03. Independent findings are ours, not the creator's teaching. Most videos are spoken prompts over a title card. They show the method but almost never the result, so effectiveness claims ("10/10 method") are opinions.

## Checked claims

| Claim (video) | Independent finding | Status |
|---|---|---|
| Fable 5.2 is on paid plans, costs more than Opus 5.5, and is best for the hardest work ([[MC 2026-11-09 Fable 5.2 Release]]) | API pricing is $8/$40 per million input/output tokens for Fable 5.2 and $4/$20 for Opus 5.5. Fable is not on the Free plan. Official guidance: start with Opus 5.5 and use Fable for demanding reasoning and long-horizon agentic work. | ✅ Confirmed. "Beats every other model" is marketing wording |
| Turn mistakes into CLAUDE.md rules ([[MC 2026-11-18 Self-Improving Claude Method]]) | CLAUDE.md loads every session. Keep it under about 200 lines with concrete rules. It is context, not enforcement. | ✅ Mechanism confirmed. The "self-improving" outcome is not measured |
| Specialized research, build and review agents ([[MC 2026-11-08 Research Build Review Agents]]) | Subagents have their own context, tools and model. A read-only reviewer is a documented pattern. | ✅ Confirmed |
| Roblox funnel analytics finds drop-offs ([[MC 2026-11-15 Funnel Analytics Setup]]) | Onboarding, progression and shop funnels; the AnalyticsService logging API; the Creator Hub Funnel page; published games only. | ✅ Confirmed |
| Simplify collisions, remove shadows, LOD ([[MC 2026-11-22 Find Slow Models]]) | All recommended by Roblox's optimization page. LOD there means instance streaming plus SLIM. | ✅ Confirmed |
| Combine static parts ([[MC 2026-11-22 Find Slow Models]]) | The official page recommends instancing (reusing mesh IDs), not merging parts. | ⚠️ Conflicts with the docs. Prefer instancing |
| Randomize pitch 0.92–1.08 ([[MC 2026-11-19 Pitch Shuffle Method]]) | `Sound.PlaybackSpeed` is a playback-rate property. The docs page does not explicitly say it changes pitch. `PitchShiftSoundEffect` exists. The range itself is a rule of thumb. | ◑ Plausible, not stated in the docs |
| Build with the ForgeGUI MCP ([[MC 2026-11-10 Valorant In Roblox]]) | ForgeGUI is an AI game-asset tool with a Studio plugin. An MCP is mentioned only in a third-party guide snippet. Roblox has its own official Studio MCP server. | ◑ The tool exists; the MCP is unverified |
| Download videos with yt-dlp and transcribe them ([[MC 2026-11-20 Learn From My Videos Prompt]]) | Reproduced in this research. yt-dlp lists and downloads public TikTok videos without login, and Whisper transcribes them. | ✅ Reproduced |

## Not checked (opinions or no evidence shown)

- Effectiveness of critic-agent loops for 3D and animation quality (no before/after shown).
- The 10-second goal and 10-second first-reward targets (no data shown).
- The reach of the hidden-name marketing tactic.
- GTA 6 clipping payouts and content-farm view counts.
- The other developer in [[MC 2026-11-05 3D Interactive UI]].
- Free Discord resources (UI pack, modeling skill, memory kit). Not inspected.
- License terms of Suno and ElevenLabs output used in games. Check these before publishing.

## How the evidence was gathered

- **Captions and transcripts:** TikTok's own eng-US captions, plus a local Whisper large-v3-turbo transcription. A vocabulary hint was added because Whisper misheard "Claude" as "cloud" without it.
- **Frames:** title card, scene changes, and samples every 5 s for videos over 30 s.
- **On-screen text:** read from frames, e.g. the prompt in [[MC 2026-11-20 Learn From My Videos Prompt]] and the spec sheet in [[MC 2026-11-18 3D Model Blueprint]].
- **No access controls were bypassed.** Only public videos were used, with no login.

## References

- [Models overview](https://platform.claude.com/docs/en/about-claude/models/overview) — official docs · model pricing and positioning
- [Claude pricing](https://claude.com/pricing) — official pricing · plan availability
- [Manage Claude's memory](https://code.claude.com/docs/en/memory) — official docs · CLAUDE.md
- [Subagents](https://code.claude.com/docs/en/sub-agents) — official docs · subagents
- [Funnel events](https://create.roblox.com/docs/production/analytics/funnel-events) — Roblox Creator Docs · funnel analytics
- [Improve performance](https://create.roblox.com/docs/performance-optimization/improve) — Roblox Creator Docs · optimization guidance
- [Instance streaming](https://create.roblox.com/docs/workspace/streaming) — Roblox Creator Docs · streaming and LOD
- [Sound](https://create.roblox.com/docs/reference/engine/classes/Sound) — Roblox Engine API · PlaybackSpeed
- [ForgeGUI](https://www.forgegui.com/) — product site (seen in search results) · tool existence
- [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) — GitHub repo · retrieval tool used

Links: [[MomentumCash - Creator Knowledge Hub]] · [[00 Home]]
