---
title: OddBlock Studios - Creator Knowledge Hub
date: 2026-12-04
tags: [creator-research, oddblockstudios, hub, ai-agents, claude-code, roblox]
status: researched
---

# OddBlock Studios - Creator Knowledge Hub

@oddblockstudios is a two-person Roblox studio run by brothers. The older brother says he is an AI engineer (self-reported, unverified). The account began in early November 2026. Almost every video is a short "tell your Claude agent to…" prompt, labelled as a named **method** or **test**. This hub covers the 60 most recent videos (2026-11-12 to 2026-11-30). Every one has a record in [[OddBlock Studios - Video Index]].

This creator is more useful than most for AI-assisted Roblox work. The prompts are short and reusable, they target Claude Code subagents directly, and many of them are QA passes we can run on any game. Treat the results as the creator's claims: the videos show title cards and the spoken prompt, almost never the output.

## Topic notes

| Topic | Videos | Best for |
|---|---|---|
| [[OddBlock Studios - Subagent Prompt Patterns]] | 9 | QA tests run by Sonnet subagents: rage quit, fake player, roast, mute, lag hunt, mobile GUI |
| [[OddBlock Studios - Reference-Driven 3D Model Pipeline]] | 12 | Getting usable weapons and props from Claude, Blender MCP and image models |
| [[OddBlock Studios - Sound Design Workflows]] | 9 | Layered and audited sound effects, free Creator Store audio, NPC voices |
| [[OddBlock Studios - Agent Memory and Self-Improvement]] | 5 | Lessons logs, knowledge graphs, and turning videos into skills |
| [[OddBlock Studios - Thumbnails Icons and Store Presence]] | 4 | Thumbnails and icons that stay consistent and match the game |
| [[OddBlock Studios - Analytics Pricing and Platform Rules]] | 7 | Drop-off analysis, pass pricing, free trials, highly engaged player rules |
| [[OddBlock Studios - Shipping Fast Case Study]] | 6 | What the studio shipped, how fast, and the mistakes it admits |
| This hub (community and Q&A videos) | 7 | Context only; low technical value |

Total: 60 videos. Fact checks are in [[OddBlock Studios - Claims and Verification]].

## The most useful techniques

1. **Rage Quit Test** ([[OB 2026-11-28 Rage Quit Test]], 119k views, his most-viewed video). Have agents leave the game at the worst moments (mid-purchase, mid-crate-roll, a second after a reward), then rejoin and fix anything lost. This is the single best test for developer-product safety. See [[OddBlock Studios - Subagent Prompt Patterns]].
2. **Fake Player Test** ([[OB 2026-11-19 Fake Player Test]], 113k). Subagents play as distinct new players, such as a confused kid or an impatient teen, and report where each one quits.
3. **Spec before build** ([[OB 2026-11-17 Spec Before Build]], [[OB 2026-11-13 Exploded Diagram Method]], [[OB 2026-11-16 Silhouette Method]]). Never prompt "make a sword". Give the agent an exploded diagram, a silhouette or a written part list first, then build part by part.
4. **Sound Sandwich and Spectrogram Audit** ([[OB 2026-11-17 Sound Sandwich Method]], [[OB 2026-11-17 Spectrogram Sound Audit]]). Layer a transient, a body and a tail. Then have an agent check the layers for clashing frequencies and loudness spikes.
5. **Drop-Off Method** ([[OB 2026-11-20 Drop-Off Method]]). Log every onboarding step, find the step where players leave, and fix that step first.
6. **Price in minutes of play** ([[OB 2026-11-13 Price in Minutes of Play]]). Price products by how much play time they save, not by guesswork.
7. **Self-Improvement Loop** ([[OB 2026-11-19 Self-Improvement Loop Method]], [[OB 2026-11-18 Weekly Lessons From Logs]]). The agent writes lessons after each task and reads them before the next one. This vault already does this in [[Agent Mistakes and Lessons]].

## What the creator shipped

- **Spear The Fish** — their first game, about four months of unfocused work, by their own account. A slideshow cover circles "40k active" (unverified). Their lessons from it are in [[OB 2026-11-17 Five Mistakes From Our First Game]].
- **Rob a Ragdoll Boss** — released 2026-11-30 after about three days with Opus 5.5 (self-reported). The loop: slingshot into a tower, smash the window, bonk the boss, steal its weapon, skydive home, cash in, repeat. See [[OddBlock Studios - Shipping Fast Case Study]].

## Compared with MomentumCash

| | [[MomentumCash - Creator Knowledge Hub]] | OddBlock Studios |
|---|---|---|
| Format | Longer explanations of a workflow | 10–20 s prompt to paste, plus a named method or test |
| Strongest area | Agent workflow, research and ideation, polish | QA tests, reference-driven models, sound layering |
| Evidence shown | Some screen recordings | Mostly title cards; results rarely shown |
| Overlap | Self-improving memory, specialist agents, mute test, thumbnail testing | The same ideas, phrased as subagent prompts |

The overlap matters: both creators independently push **specialist subagents**, **a lessons file the agent reads**, **reference images before modelling**, and **testing as a real player**. Those four are the strongest signals across 120 videos.

## How this research was done

- The 60 most recent public posts were downloaded with yt-dlp (no login). Audio was transcribed with faster-whisper, and frames were sampled with ffmpeg. Five posts were photo slideshows, where only the audio and cover image are public. Their records are marked "needs review".
- Each video was read and summarised by hand into [[OddBlock Studios - Video Index]]. Prompts are paraphrased and quotes are kept under 15 words.
- Factual claims about Roblox, prices and the law were checked against official docs and news. See [[OddBlock Studios - Claims and Verification]].
- On-screen prompt text in the method videos was not readable in our frames, so it is not reproduced.

## Related vault notes

Notes marked *(LihFolk V2)* are in the read-only imported library; open one with `kb.py note "<title>"`.

- QA and data safety: *Developer Products and ProcessReceipt* (LihFolk V2) · *Session Locking and Profile Libraries* (LihFolk V2) · [[Onboarding and First Session]] · [[Mobile Console and Responsive UI]] · [[Performance Budgets and Optimization]]
- Models: [[Modeling for Roblox]] · *Style Bibles for Consistent Models* (LihFolk V2) · *Blender MCP* (LihFolk V2) · *Exporting and Validating Models for Roblox* (LihFolk V2)
- Audio: *Sound Fundamentals* (LihFolk V2) · [[What Makes a Sound Satisfying]] · [[Sound Sources and Libraries]] · *AI Audio - Voice Music and SFX* (LihFolk V2)
- Business: [[Monetization Patterns]] · *Game Passes* (LihFolk V2) · *Analytics and Funnels* (LihFolk V2) · [[Thumbnails Icons and Titles]] · *Publishing an Experience* (LihFolk V2)
- Cross-creator checklist: [[AI Roblox Dev Playbook - MomentumCash and OddBlock]]
- Agents: *Roblox Studio MCP Server* (LihFolk V2) · *Roblox Studio Assistant* (LihFolk V2) · [[Agent Mistakes and Lessons]] · [[MomentumCash - AI Agent Workflows]]

## References

- [@oddblockstudios on TikTok](https://www.tiktok.com/@oddblockstudios) — creator profile · source of all 60 records
- [[OddBlock Studios - Claims and Verification]] — official-doc and news checks

Links: [[OddBlock Studios - Video Index]] · [[MomentumCash - Creator Knowledge Hub]] · [[00 Home]]
