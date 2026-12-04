# Code Audit
Read 2026-12-01: combat, data and player lifecycle, viewmodel, weapons, zombies, mobile and party, plus parts of matchmaking and config. Not run. Other files not fully read.

## Must fix before real players
- [x] Combat trusts which body part the client says it hit. The part is not checked against the hit point or line of sight, so a cheater could hit anyone (Phase 1, untested)
- [x] The server does not track ammo or reloads (Phase 1, untested)
- [x] No zone check between shooter and target (Phase 1, untested)
- [x] If loading fails, default data can be saved over real data (Phase 1, untested)
- [x] Saves use SetAsync with no session lock; shutdown saves run one by one (Phase 1, untested)
- [x] No ProcessReceipt, so repeatable items cannot be sold (Phase 1, untested)
- [x] A failed pass check is remembered as "not owned" (Phase 1, untested)
- [x] Party creation and the leaderboard have no rate limit (Phase 1, untested)

## Hurts the game now
- [ ] All 16 gun sounds and all 4 impact sounds are empty
- [ ] No animations were found; guns are blocks
- [ ] Earned coins have nothing to spend them on
- [ ] The collection is saved but nothing uses it
- [x] Switching guns refills the magazine (Phase 1, untested)
- [ ] Zombies move in a straight line with no pathfinding or wall check, and can spawn near players
- [ ] Zombies join and wave flow: newcomers can arrive mid-wave
- [ ] FIRE and RUN sit in the mobile corners where Roblox puts jump and the thumbstick; letting go outside a button may leave it stuck
- [ ] Every shot builds new parts and particles

See also [[Known Problems]]
