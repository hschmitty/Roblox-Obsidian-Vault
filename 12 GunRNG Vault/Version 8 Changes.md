
## Version 14 (2026-12-02)
File: RNGGunGame-v14.rbxlx. Commit d01a24c. Screenshots in "v14 screenshots".

**Phones and tablets**
- Touch screens get a 30% bigger interface; big panels (menu, crate spinner, shop stall, training card) are capped to always fit the screen.
- Health moves to the top centre on touch (the thumbstick owns the bottom left), Menu goes top-left, ammo goes top-right, coins card shows only in the lobby, empty hotbar slots are hidden.
- Lower graphics on touch: shorter light/particle range, fewer particles, no shadows on the background city, which disappears entirely on the lowest level.
- Studio test switch: workspace attribute `DebugTouch = true` (set in Edit before Play) fakes a touch screen.

**Rerolls**
- PvP: still 1 roll per kill. Zombies: a roll takes 5 kills, then 6, 7 ... up to 12 per roll in one run (80 kills ≈ 9 rolls, not 80). The roll bar shows "Next roll 3 / 6 kills". Bonus Roll drops are unchanged.

**Menus (styled after the reference screenshots, with our own art and words)**
- New Play page (opens first): slanted section headers with a yellow rule, big mode cards with "GO >", a yellow START GAME button. Cards: Quick Battle (PvP), Zombies, Training; in a game it offers Back to Lobby. Works the same as walking into a portal (Travel remote, server-checked).
- Big START GAME button at the top of the screen in the lobby.
- Rewards page: Daily login card plus 6 playtime gifts (3, 8, 15, 25, 40, 60 min of one visit: coins, and a key at 40 min). Live countdowns. A red dot on the Menu button when a free reward is waiting.

**Lobby stations**
- Left wall: three lit leaderboards (Most Kills, Most Wins, Rarest Pull), top 10 with headshots, from OrderedDataStores plus live players. A 1-2-3 podium shows the top three killers' avatars.
- Right wall: FREE REWARDS screen with a spinning gift stand (opens Rewards), TODAY'S SIGNATURE SKINS screen with today's 4 skins floating over a stand (opens Store), and a VIP pad (offers the VIP pass once its ID is set, otherwise opens Store).
- Not done on purpose: a "Like the game for a reward" stand. Roblox doesn't allow rewards for likes or favourites.

**Damage feel**
- Removed the full-screen red flash. Hits now darken the screen edges briefly, and an arrow around the crosshair points at whoever hit you. Below 40% health colour drains and the edges pulse like a heartbeat; under 15% the view blurs slightly. The server records where each hit came from (HitFrom).

**Looks**
- Zombies: darker, desaturated tint and smaller heads (the bright orange skull look is gone; still the same sculpts).
- Starter yard: containers, guard booth with a raised barrier, floodlights, crates, barrels, wet patches.
- Training ground: worn slabs, stains, puddles and floor joints. Bunker map: container, burnt truck, camo-net gun pit, ground variety.
- Loading screen now downloads sounds as audio (fewer warnings).

**Still open**
- Recorded gun sounds: the IDs are real Audioscape audio; unpublished copies can't play them. Check after publishing.
- 4 ShopTier dev products and the VIP pass ID still need creating (Creator Dashboard).
- Real phone FPS not measured; zombies are better but would need new sculpts to be truly realistic.
