---
title: MomentumCash - Onboarding Retention and Social Design
date: 2026-12-03
tags: [creator-research, momentumcash, onboarding, retention, social, game-design]
status: researched
---

# MomentumCash - Onboarding Retention and Social Design

The creator's player-experience advice relies on **simulated players**: ask the agent to act as a particular player and report where that player gets confused, bored or put off. Across 8 videos the same rules keep coming back:
- the goal is clear within 10 seconds;
- the first reward comes fast;
- tutorials are something you play, not read;
- the game is designed for friend groups.

These overlap with [[Onboarding and First Session]], [[Retention and Progression Systems]] and [[Social Features and Multiplayer Hooks]].

## Simulated-player tests

| Persona | Source | Finds |
|---|---|---|
| Brand-new player, 10 seconds | [[MC 2026-11-15 10 Second Test]] | Whether the goal is understood without reading |
| New player counting steps | [[MC 2026-11-19 Steps To First Reward]] | Steps before the first reward. Target: a reward within 10 s and a progress bar to the first unlock |
| Two friends joining together | [[MC 2026-11-21 Two Friends Join Test]] | Dead moments with nothing to do together |
| A skeptical 16-year-old | [[MC 2026-11-17 Skeptical Teen AI Test]] | AI giveaways: generic UI, inconsistent style |
| A 10-year-old | [[MC 2026-11-06 Five Game Design Tips]] | Anything too complex for a young player |

## Design rules (creator's checklists)

- **Retention** ([[MC 2026-11-05 Five Retention Tips]]):
  - give a goal immediately;
  - show what's next;
  - give frequent small wins;
  - introduce systems gradually;
  - end sessions on unfinished business.
- **Improvements** ([[MC 2026-11-05 Five Improvement Tips]]):
  - make the first 30 seconds clear;
  - make progression rewarding;
  - remove downtime;
  - add more social play;
  - add satisfying feedback.
- **Tutorials** ([[MC 2026-11-09 NPC Guide Tutorials]]): use reactive, skippable NPC guides instead of text.

## Apply to your coding and Roblox development

- **Put persona tests in a prompt file.** Save each persona as a reusable prompt or skill, and give the agent the place file or recorded playtest notes. Ask for timestamps or steps, not opinions.
- **Measure, don't guess.** Every step in the steps-to-reward count should become a funnel step (see [[MomentumCash - Marketing Thumbnails and Analytics]]). The persona test predicts drop-offs; the funnel confirms them.
- **Real two-client tests.** Use Studio's Clients and Servers test with 2 players to check the friends test for real.
- **Skippable tutorials.** Save a `TutorialDone` flag in the player profile (see [[Data Saving and Player Profiles]]) so returning players never see the tutorial again.
- **Unfinished business.** Show a nearly-complete progress bar or a timer finishing "next session" at logout.

## Limitations

The 10-second and first-reward targets are the creator's rules of thumb. No data was shown (unverified). Simulated players are a fast first pass, not a replacement for real playtests.

## References

- Video sources: the linked MC records (TikTok, @momentumcash)

Links: [[MomentumCash - Creator Knowledge Hub]] · [[00 Home]]
