# Scenes and Lighting
Official unless marked. Sources: [[Study Sources]]

## Building a map
- Blockout with plain parts first; playtest; polish last
- Three lanes plus cross lanes; middle sees the most fighting
- Grid: 5 studs and 90 degrees. Doors and halls at least 10 studs wide, walls at least 10 tall
- Spawn rooms with two exits; combat pockets with about three entrances at most
- Landmarks for orientation; break long sightlines; fit the map to the guns (community)
- Compact maps so players meet often (community)

## Look
- Pick one mood and a small palette, about 3-5 colors (community)
- Sky, then ambient color, then light color correction; do not overdo bloom, saturation or blur (community)
- Official lighting docs list LightingStyle (Realistic or Soft). Our LIGHTING.md says Technology = Future, so check it in Studio
- Atmosphere hides far distance; Glare and Decay need Haze above 0

## Performance
- Example target: under about 1,000 draw calls and 1,000,000 triangles on weak devices
- Reuse the same asset; anchor static parts; turn off CastShadow on small parts; keep transparency at 0 or 1
- Built-in materials are cheapest. Streaming is on by default in new places
