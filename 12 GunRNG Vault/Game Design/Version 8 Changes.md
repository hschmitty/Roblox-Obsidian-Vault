# Version 8 Changes (2026-12-01)
Links: [[Home]] · [[Version 7 Changes]]
- All 48 guns: damage rebuilt from a full magazine plus reload. Aim test run on all 48: 0 problems. Carbine now has a working scope; round scope lens.
- Solo Zombies: fewer zombies, weaker growth, half boss health, healing after 4 s, full heal each wave, 2 lives, swarm hit limit. Simulation standing still with starter damage reached wave 5.
- Rock safe spots tested: zombies hit a player on 5-stud and 12-stud blocks.
- "Run coins" is now "Scrap". Menu tab "Guns" is now "Loadout" with slots on top; "Collection" is now "Rewards".
- Combo meter, kill pops, banners, roll rays, new UI colors, adaptive optimizer.
- Decision: excitement celebrates play. No design aimed at hooking children or pressuring spending; no strobing.
- Not checked: real fights by a person, PvP balance, weak PC or phone frame rate, magazine reload animation.

## Version 9 (2026-12-01)
- Hotbar: one slot per class (Sidearm, SMG, Rifle, Shotgun, Sniper, Heavy), keys 1-6 fixed. A roll replaces its slot only if stronger (rarity x mutation power); otherwise "Kept your X". Collection still keeps every gun. Tested with 40 rolls.

## Version 10 (2026-12-01)
- Bug: rolled gun replacing the held one could leave you empty-handed (client still saw the old tool). Server now equips directly; client re-checks every 0.4 s; viewmodel rebuilds if parts arrive late. Tested: 2 of 2 held swaps landed.
- Brute and Warden: new sculpted hulk body scaled as a whole figure (old one was a dark blocky stand-in).
- Lobby rebuilt as a forward base (containers, blast walls, floodlights, tents, steel gate portals). Gallery stands are steel and concrete.
- Messages: notification cards slide in on the right; objective card top-left; banners slide in at an angle in italic.
- Still not right: Rooftops skyline is blocky, the training ground is plain, and the Brute's knees don't bend (its legs are one piece).

## Version 11 (2026-12-01)
- Rooftops: 22 sculpted city towers (3 designs, varied size and angle) and a steel water tank.
- Training range: wood/steel benches, painted lines, dirt berm with target backstops, floodlights; range targets use the soldier body (they were blocky because they were built before bodies loaded; NPCs now wait for their body).
- PvP: tested a real King of the Hill match with 5 bots (bots fight and score). Scoreboard and status bar restyled and smaller; the center "Press E" tip removed; results show a VICTORY / DEFEAT banner.
- Bug fixed: entering another mode while queued kept the PvP scoreboard on screen; now you leave the queue.
- Zombies to the boss: wave 5 Warden spawns at ~77 s with high damage; boss body checked.
- Not possible with the mesh generator: separate thigh/shin pieces (it returns pairs of legs), so zombie knees stay stiff.

## Version 12 (2026-12-01)
- Performance: Workspace streaming on (radius 160-420). Client loads 2,691 parts instead of 8,747, and 115 lights instead of 194. Teleports pre-load the landing spot; NPCs arrive whole. Starter yards 6 → 4. No frame-rate number yet from a weak PC or phone.
- Reloads: every gun has measured points (photographed on a grid: grip, magazine well, handguard, bolt or slide, breech). Gun models shifted so the right hand sits on the real grip. 6 reload styles: magazine, pistol, energy cell, revolver, breech (shells or rocket), pump, bolt. Spare magazine, shell, cell and rocket appear in the hand; sounds play at the matching moments.
- Studio-only check tools: DebugReloadT and DebugSide attributes on the player.
- Still rough: the pistol's spare magazine is small and hard to see; the revolver cylinder doesn't swing out.

## Version 13 (2026-12-02)
- Loading screen (ReplicatedFirst/Loading): stays up until every gun, prop and body mesh and texture, every configured sound, the character and the ground under them have downloaded. Rotating tips, progress bar, at least 2 seconds. Sets the player's "Loaded" attribute.
- Skins: every skin has a rarity (Common to Mythic). 16 new signature skins that fit only one gun, with patterned finishes (lava, ice, marble, camo rock, metal gold, hologram shell), particles and glow. They show in first person too.
- Signature Crate: 5 earned keys, 14 signature skins, odds shown down to 0.08%. Keys still can't be bought.
- Outfits: 9 sculpted bodies worn over the avatar (Operator, Desert, Jungle, Night Ops, Undead, Frost, Juggernaut, Inferno, Golden). Hit boxes are the real limbs underneath, so no outfit is harder to hit. 3 for coins, 6 for Robux.
- Daily shop: 4 signature skins a day, same on every server. Robux items use 4 price-tier products (99/249/499/999). The server remembers the pick; an unmatched purchase becomes coins, never lost. Create ShopTier1-4 products and paste the IDs into RNGConfig.ShopTiers.
- Sounds: recorded gun shots, echo tails and reload handling from Roblox's licensed Audioscape library, 4 takes each. They can't load in an unpublished copy, so the game falls back to the built-in sounds until they load. Not yet heard in a published copy.
- City skylines around the lobby, training ground, bunker and starter yards.
- Party button moved to the top right (it covered the coins card).
- Studio-only: the "DebugHub" player attribute opens a menu tab, for screenshots.
- Tour verdict: Zombies town and the warehouse look strong; lobby and training ground are plain but no longer empty; bunker is sparse. Starter zombies are cartoon-styled next to realistic guns.
- Publishing note: Studio re-uploads sculpted textures each time a fresh copy opens and can hit a rate limit; publish from a copy that opened without that warning.

## Version 15 (2026-12-02)
File: `RNGGunGame-v15.rbxlx`. Screenshots: `v15 screenshots/`.

- **Squads and queue.** Walking into the Zombies or PvP portal (or Menu > Play) opens a full-screen deploy screen. Make a squad, set it OPEN (anyone in the server can join) or PRIVATE (invite only), invite friends (Roblox invite prompt), ready up, and the leader starts.
  - Zombies squads get their own private server together (works only once published). QUICK JOIN plays solo.
  - PvP squads queue together and land on the same team. Searching screen with timer, then MATCH FOUND, then a big map vote.
- **Training:** every gun now hangs on a GUN WALL with name and odds plates; the yard has containers, a scaffold deck, sandbags, barriers, wrecks and crates.
- **PvP maps** are 20% bigger (`RNGConfig.MapScale`).
- **Lobby:** THE ARMORY cabinet with the 10 rarest guns, guards on patrol posts, radar, beacons, string lights, flags, steam, dust and distant smoke. Dev portal removed.
- **Fix:** the v14 lobby screens script had a broken string and didn't run; fixed here.
- Still needed: ShopTier and VIP product IDs, and a publish to test squad teleports and sounds.
