# Version 3 Changes
Built 2026-12-01. **Not run in Studio yet.** Checked: blocks and brackets, undefined names, use before definition, missing remotes and settings, Rojo build. None of that proves it runs or looks right.

Branch: phase-visuals. Test place: New Project\RNGGunGame-v3.rbxlx

## Look and feel (Phases 3 and 4)
- 16 gun models with moving slides, pumps, magazines and barrels; spring recoil; equip, sprint and reload motion
- Shots, reloads, hits and rolls use sounds built into Roblox (placeholders; RNGConfig.WeaponSounds overrides guns)
- Pooled tracers, flashes, casings and sounds
- New lobby with gun gallery, training range, Zombies district, 3 mirrored PvP maps, starter yards
- A light mood for each place; jointed, animated zombies, bots and targets

## Core loop (Phase 2)
- First fight with a free non-duplicate roll; skip with P
- Permanent collection, mastery, milestones, Zombies loadout; fresh PvP rolls
- Odds screen uses the same maths as the roll
- **Mutations:** up to 1 in 10,000,000 combined; count-up reveal; server-wide announcements
- **Skin crates** with earned-only keys (see rules below)

## Zombies (Phase 5)
- Obstacle steering, ground cracks, Walker, Runner, Brute and boss, scaling by players, drops, downs and revives, armor bench, join shield

## PvP
- Damage limited to 72-105 per second, at most 125 a shot before headshots; late joining; spread spawns; King of the Hill fixed

## Interface (Phase 6)
- One style, scales with the screen, safe areas, phone buttons around jump, gamepad binds, shake setting
- Fixed: the old menu overwrote saved settings on join

## Store (Phase 7)
- Products and passes coded with ID 0 ("Coming soon"); grants once, saved first

## Design changes to know
- Coins were removed from the Starter Pack. Coins do not buy crates
- Crate keys are never sold, directly or in a pack, so crates stay free. Recheck the policy before release
- Old passes (Luck, MegaArmor, Permanent Starter) are no longer shown and do nothing in PvP

## Test checklist
- [ ] No red errors in Output
- [ ] First fight, skip, and arriving in the lobby
- [ ] Roll reveal, hotbar, reload, aiming down sights
- [ ] Zombies: waves, boss on wave 5, drops, stall (F), armor bench (F)
- [ ] PvP match to results; late join with 2 players
- [ ] Two players in Zombies: down and revive
- [ ] Menu (M): every tab; open a crate
- [ ] Phone emulator and gamepad
- [ ] Published private copy: save, rejoin, change server
