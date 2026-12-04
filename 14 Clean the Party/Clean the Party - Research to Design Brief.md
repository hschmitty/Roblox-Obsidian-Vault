---
title: Clean the Party - Research to Design Brief
date: 2026-12-04
tags: [clean-the-party, design, research]
status: researched
---

This brief turns the MomentumCash and market research into design decisions for Clean the Party! (cleaning simulator: clean, bag, sell at the trash truck, upgrade, unlock rooms, open presents for pets, rebirth). Each decision has five parts: what was observed, why it works, how it applies here, whether it's worth doing, and how to test it. Status: "researched" means the decision is made but not yet proven in a playtest.

## Details

### 1. Feedback on every action
- **Observed:** the polish videos keep giving the same advice: every input should answer with sound, motion and a number ([[MomentumCash - Game Feel Audio and Visual Polish]]). Checklist §7 lists what that means for each event ([[Clean the Party - Design Checklist 2026-12]]).
- **Why it works:** an action that gets an instant reply feels like it caused something. Cleaning is the action players repeat most, so it needs the most juice.
- **How it applies:**
  - Done: a cleaned piece hops, spins and shrinks into the player, and the bag bar bumps; the +N popup already existed.
  - Done (playtested 2026-12-04):
    - A pitched pop sound on every clean.
    - On a sale, coins fly to the counter and it ticks up.
  - Not done yet: a confetti cannon when a room hits 100%.
- **Worth doing:** yes, it's the core loop.
- **How to test:** play muted and check you can still tell each action happened. Then play with sound and check that repeating sounds don't get annoying (pitch varies 0.92–1.08, rate-limited).

### 2. Goal within 10 seconds, first reward fast
- **Observed:** the onboarding notes say a new player should know what to do within 10 s, and the first reward should come in the first minute ([[MomentumCash - Onboarding Retention and Social Design]]).
- **Why it works:** players decide early whether to stay. A goal they can see plus a fast win keeps them.
- **How it applies:**
  - Tutorial steps 0–4: clean, then sell (a beam points to the truck), then upgrade, then open a present.
  - The banner now hides while a panel is open (it used to cover the panel title).
- **Worth doing:** yes.
- **How to test:** play as a new player. Time how long until the first clean, the first sale and the first upgrade. Targets: under 10 s, 60 s and 120 s.
- **Result 2026-12-04:** at first nothing was within reach of the spawn (nearest piece 7.2 studs, Broom reach 6). Fixed: the spawn now always has 3 pieces within reach, so the first clean is under 2 s from spawn.

### 3. Readable world, no clutter
- **Observed:** use a living map, Pixar-style colour to direct attention, and a screenshot test (would a thumbnail of this read at a glance?).
- **How it applies:**
  - Room-name and gate signs now face into the room; before, their text was on the side facing the wall.
  - Stand labels now show only within 70 studs, so labels from the next room don't stack up.
  - Unicode 13+ emoji (🪙, 🪶, 🛝, 🦭) are replaced, because they don't render in Roblox.
  - Currency pills use icons drawn from GUI shapes.
- **How to test:** take a screenshot of each room from the doorway. Each should have one clear focal point and no unreadable text.

### 4. Frequent small wins, show what's next, end on unfinished business
- **Observed:** retention notes recommend small, frequent rewards; a visible next goal; and sessions that end mid-goal so players come back.
- **How it applies:**
  - Already there: day cycle with Party Time ×2, daily reward, spin, locked rooms showing their price, presents and pets.
  - Planned: a level/XP bar, checked on the server, so every clean moves a bar.
- **How to test:** in a 15-minute playtest, count the "wins" (popups, unlocks, level-ups). Aim for at least one every 30 seconds.

### 5. Monetization that doesn't scare players off
- **Observed:** the vault rules say:
  - Developer products are part of the loop.
  - No shop pop-up on join.
  - Offers come at the right moment, with a cooldown.
- **How it applies:**
  - Offers are already gated: no offer in the first 180 s and at most one per 300 s.
  - ProcessReceipt grants and saves before returning PurchaseGranted, and rolls back if the save fails.
  - Product ids are still 0; they're set up at publish time.
- **How to test:** make test purchases in Studio. Check that a receipt is never granted twice and that a failed save is retried.

### 6. Persona checks
Walk through the game as four players:
- A new player.
- A 10-year-old: are the words short, and do icons do the explaining?
- A skeptical teen: is there a goal worth having within 2 minutes?
- Two friends: does helping each other pay? Rooms at 100% give gems to everyone present.

## Open questions
- Is a level/XP system or a quest bar the better "always a bar moving" feature? A simple level is planned first.
- ~~Sound ids~~ Resolved: 11 sounds from Roblox's Pro Sound Effects library (licensed for any experience). Search pattern: `Word (SFX)`. All play through one "SFX" SoundGroup.

## References
- [[Clean the Party - Design Checklist 2026-12]]
- [[MomentumCash - Game Feel Audio and Visual Polish]]
- [[MomentumCash - Onboarding Retention and Social Design]]
- [[New Niche Concepts 2026-12]]
- Project files: `mistakes_and_lessons.md`, `CLEAN_THE_PARTY_MISTAKE_LOG.md`, `CLEAN_THE_PARTY_LESSONS_LEARNED.md` (in the game folder).
