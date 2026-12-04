---
title: OddBlock Studios - Sound Design Workflows
date: 2026-12-04
tags: [creator-research, oddblockstudios, audio, sound-design, game-feel]
status: researched
---

# OddBlock Studios - Sound Design Workflows

Nine videos about sound. The core idea: **one sound effect is never enough.** Build each important sound from layers, check that the layers fit together, and make sure every sound can actually play. Most steps can be run by an agent, but the final judgement is listening in game.

## Creator's methods

| Method | What it does | Record |
|---|---|---|
| Sound Sandwich | Stack real recordings from the free Creator Store library: three layers for the shot (snap, pop, sub thump), four for the hit, one of them on theme | [[OB 2026-11-17 Sound Sandwich Method]] |
| Layered Gun Sounds | Four to six layers per shot (click, punch, sub, thump, rattle, tail) plus a theme layer; vary pitch so the 100th shot sounds fresh | [[OB 2026-11-17 Layered Gun Sounds]] |
| Spectrogram Sound Audit | An agent makes a spectrogram of every sound, flags harsh, loud or mismatched ones, and retunes volume, pitch and EQ | [[OB 2026-11-17 Spectrogram Sound Audit]] |
| Sound Audit Method | Find every sound that cannot play (permissions or broken ids), list its name and location, replace it | [[OB 2026-11-20 Sound Audit Method]] |
| Free Sounds From the Creator Store | One subagent per category (guns, hits, UI, music) returns three free picks each | [[OB 2026-11-21 Free Sounds From the Creator Store]] |
| Gun Weight Pass | Camera kick, aim time and loudness scaled to each weapon | [[OB 2026-11-19 Gun Weight Pass]] |
| Sound Design With OpenRouter | AI audio models through one OpenRouter key for event SFX | [[OB 2026-11-15 Sound Design With OpenRouter]] |
| NPC voice and music | ElevenLabs voice line for a key moment; calm, non-repetitive background music | [[OB 2026-11-28 ElevenLabs NPC Voice]] · [[OB 2026-11-29 Background Music Check]] |

## Checked against the docs

| Claim | Status | Note |
|---|---|---|
| A free, professional sound library on the Creator Store | ◑ | No product named "Pro Sound Effects library" found. Roblox docs say the Creator Store has 100,000+ professionally produced SFX and music tracks, free to use |
| Audio upload limits | ✅ | 2,000 free audio uploads per 30 days for ID-verified accounts, 100 for unverified |
| Sounds can fail to play because of permissions | ✅ | Audio privacy and permissions apply; an asset the experience cannot use plays silently |
| "This is how Call of Duty does it" | — | Common description of layered gun sound; not checked |
| Will Roblox approve AI voice audio? | ❓ | Not answered in the video. Uploaded audio goes through moderation; see *Music Licensing and Audio Upload Rules for 2026* (LihFolk V2) |

## Apply to your coding and Roblox development

1. **Layer the sounds that matter most** (main weapon, hit, reward, purchase). Use a transient, a body and a tail, plus one layer that fits the theme. Play the layers together from one module so they stay in sync.
2. **Vary pitch slightly on every repeated sound.** About ±5% is a common starting point; this matches our own polish checklist. Theory: [[What Makes a Sound Satisfying]] · *Sound Fundamentals* (LihFolk V2).
3. **Run the Sound Audit before every release.** Have an agent list every `Sound` and `SoundId` in the place, then check in a test server that each one loads. A missing sound is a silent bug players notice as "the game feels broken".
4. **Prefer Creator Store audio before uploading.** It avoids upload limits and licensing risk. See [[Sound Sources and Libraries]]. AI-made audio still needs moderation and a licence check: *AI Audio - Voice Music and SFX* (LihFolk V2).
5. **Scale feedback to weight.** Light weapons get small kick, short tails and quieter shots; heavy ones get screen shake, a sub layer and longer tails.
6. **Pair the sound with the Mute Test** ([[OB 2026-11-19 Mute Test]]). Every important sound also needs a visual cue.

## References

- [[OB 2026-11-17 Sound Sandwich Method]] · [[OB 2026-11-17 Spectrogram Sound Audit]] — creator videos, primary sources
- [Roblox: Audio assets](https://create.roblox.com/docs/audio/assets) — official docs · Creator Store audio and upload limits
- [[OddBlock Studios - Claims and Verification]] — our checks

Links: [[OddBlock Studios - Creator Knowledge Hub]] · [[MomentumCash - Game Feel Audio and Visual Polish]] · [[00 Home]]
