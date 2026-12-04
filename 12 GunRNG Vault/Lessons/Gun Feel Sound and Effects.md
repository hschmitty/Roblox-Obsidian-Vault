# Gun Feel, Sound and Effects
Sources: [[Study Sources]]

## Gun feel
- Every shot: kick, flash, sound, tracer, impact, then hit marker
- Use springs for gun kick and recovery, scaled by frame time; do not tie speed to FPS
- Hit markers about 50-100 ms; a different look and sound for headshots and kills (one unsourced guide)
- Enemies should visibly react to hits (opinion)
- Keep shake small, with a "reduce shake" setting
- "Fun is getting better": show players when they did well (creator opinion)

## Sound
- Roblox's docs conflict: the Sound guide still teaches Sound objects, while the audio objects page calls Sound discouraged. Put all sound behind one module so it can be switched
- Groups for guns, impacts, UI, music and ambience; own shots loudest, then danger
- Only use audio we may use: Creator Store or our own uploads. Uploads: under 20 MB, under 7 minutes
- Rising notes for combos and pickups (creator opinion)

## Effects
- Emit a few bright, short particles; avoid large see-through layers
- Phones get about 100 particles a second per emitter, against 400 on other devices
- Reuse effect parts instead of creating new ones every shot (Claude's judgment)
