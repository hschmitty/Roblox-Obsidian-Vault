# Phase 1 Changes
Built 2026-12-01. **First Studio run 2026-12-01: scripts started, but MatchmakingService stopped at line 489 (an original bug, now fixed). Gameplay not yet confirmed.** Before that, checked only for matching blocks and brackets, and that Rojo builds it.

- Backup: New Project\Backups\RNGGunGame-2026-12-01-original (verified identical)
- History: git in the RNGGunGame folder, branch phase-1-foundation; the original is on main
- Test place: New Project\RNGGunGame-Phase1-TEST-v2.rbxlx (first version had a matchmaking crash in unpublished places)

## What changed
- **Shots:** the server checks data, fire rate, ammo, distance, walls, zone and that the hit point is on the target
- **Ammo:** counted by the server; switching guns no longer refills
- **Friendly fire:** players can no longer hurt each other in Zombies
- **Saving:** session lock, retries, a save about every 60s, safe shutdown; a failed load is never saved over
- **Purchases:** receipt handler ready, nothing sold yet; pass purchases confirmed with Roblox
- **Limits:** on most remotes, including rolls, shop, equip, claims, settings, leaderboard, parties, reload and shots (not map votes)
- **Tracking:** five first-session steps and coins earned; published games only
- Old saves should load, same store and key

## Known limits
- A cheater can still use an aimbot or claim headshots on a target they really hit
- If a server crashes, a player may be unsaved for up to about 2.5 minutes after rejoining, with a notice
- Settings for lag forgiveness: RNGConfig.CombatChecks

## Test checklist
- [ ] Opens and plays with no red errors in Output
- [ ] Zombies: shooting, reloading and switching guns work
- [ ] Half-empty a gun, switch away and back: it stays half empty
- [ ] Hits on moving zombies count (set CombatChecks.Debug = true if some do not)
- [ ] Shots do not go through walls
- [ ] PvP match against bots works from start to result
- [ ] Two-player test: both can hit each other, no hits lost
- [ ] Published private copy: earn XP, leave, rejoin, XP is still there
- [ ] Published private copy: enter Zombies (a server change) and progress is kept
