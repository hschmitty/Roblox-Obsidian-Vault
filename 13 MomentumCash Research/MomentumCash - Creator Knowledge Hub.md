---
title: MomentumCash - Creator Knowledge Hub
date: 2026-12-03
tags: [creator-research, momentumcash, moc, hub]
status: researched
---

# MomentumCash - Creator Knowledge Hub

This is the start page for research on **@momentumcash**, a TikTok creator who posts short "tell your Claude agent to…" prompts for Roblox development. It covers the **60 most recent videos (2026-11-05 to 2026-12-02)**. Each video was transcribed, its frames were sampled and reviewed, and it got its own record. The tips are grouped into seven topic notes. Every topic note separates what the creator said from our Roblox and coding adaptations. Claims were checked against official docs in [[MomentumCash - Claims and Verification]].

## Topic notes

| Topic | Videos | Best for |
|---|---|---|
| [[MomentumCash - AI Agent Workflows]] | 6 | Coding with Claude: CLAUDE.md memory, research/build/review agents, critic loops, model choice |
| [[MomentumCash - Game Feel Audio and Visual Polish]] | 12 | Audits: feedback, mute test, pitch shuffle, weapon weight, weather, color |
| [[MomentumCash - Onboarding Retention and Social Design]] | 8 | Simulated-player tests: 10-second test, first reward, friends joining |
| [[MomentumCash - Marketing Thumbnails and Analytics]] | 10 | Thumbnail and ad tests, shop design, funnel analytics |
| [[MomentumCash - 3D Modeling and Animation Workflows]] | 7 | Blueprint → clay → critic → texture. Footage → Blender → critic |
| [[MomentumCash - Research and Game Ideation]] | 7 | Competitor and developer research, trend hijacking, ideas from real jobs |
| [[MomentumCash - Performance Optimization Prompts]] | 3 | Heavy-model audits and low-end phone checks (checked against the docs) |

The remaining 7 videos are opinion, promotion or not about Roblox (GTA 6 clipping, free packs, a silent clip). They are listed in [[MomentumCash - Video Index]] with low value.

## The most useful techniques

1. **Simulated-player audits.** Have the agent act as a specific player (new, 10-year-old, skeptical teen, two friends) and report where that player gets stuck.
2. **Critic loops with a reference.** Shape before surface. A separate critic checks the work against the reference and loops until it passes. Give it a rubric.
3. **Self-improving memory.** Turn every correction into a one-line CLAUDE.md rule, and keep the file short.
4. **Specialized agents.** Researcher, builder and a read-only reviewer that check each other.
5. **Measure, change one thing, measure.** Funnel analytics, thumbnail and ad A/B tests, before/after performance logs.
6. **Polish checklists.** Feedback on every action, the mute test, pitch variation, weight-scaled weapon feel.

## Content summary

- Almost all videos are 8–44 s. The creator talks to camera over a title card with Claude, Roblox and topic logos.
- Many have a "(10/10 method)" subtitle.
- The creator promotes a Discord in the descriptions.
- The top videos:
  - [[MC 2026-11-08 Study Top 20 YouTube Videos]] (~748k views);
  - [[MC 2026-11-17 Skeptical Teen AI Test]] (~190k);
  - [[MC 2026-11-18 Blender Animation Critic Loop]] (~167k);
  - [[MC 2026-11-18 30 Second Cinematic Trailer]] (~164k).
- Older videos (2025, 280 of the 340 found) were discovered but **not analyzed**, by choice.

## Method

- **Retrieval:** public videos only, no login. yt-dlp lists the profile and downloads each video with its TikTok captions.
- **Transcription:** local faster-whisper large-v3-turbo with a vocabulary hint, reconciled with the captions.
- **Frames:** ffmpeg samples the title card, scene changes and fixed intervals. Frames were reviewed visually for on-screen prompts and diagrams.
- **Records:** one per video, generated from the pipeline's data plus a written analysis. Prompts are paraphrased. No prompt text was invented, and transcripts are not copied into the vault.
- **Pipeline:** creator-agnostic and resumable. A creator is one config file. Statuses are discovered, queued, processing, completed, partial, failed and needs_review.

## Related vault notes

[[Onboarding and First Session]] · [[Retention and Progression Systems]] · [[Thumbnails Icons and Titles]] · [[Performance Budgets and Optimization]] · [[What Makes a Sound Satisfying]] · [[Modeling for Roblox]] · [[Blender and Other Animation Tools]] · [[Evidence and Quality Review]]

## References

- [@momentumcash on TikTok](https://www.tiktok.com/@momentumcash) — creator profile · primary source for all records
- Official documentation used for checks is listed in [[MomentumCash - Claims and Verification]].

Links: [[MomentumCash - Video Index]] · [[00 Home]]
