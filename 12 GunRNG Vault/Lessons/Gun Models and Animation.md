# Gun Models and Animation
Sources: [[Study Sources]]

## Models
- Each mesh at most 20,000 triangles, watertight; some old tutorials still say 10,000
- Separate moving parts: slide or bolt, magazine, trigger, bullet (two animation tutorials agree)
- One part named Handle; weld the rest; nothing anchored while held
- Make each gun readable by silhouette, and rare guns bright (Claude's judgment)

## First-person rig
- Arms and gun in one viewmodel, cloned from ReplicatedStorage into the camera
- Motor6Ds to a root part, with an AnimationController and Animator
- Per-gun offsets for hip and aim

## Animations needed for each gun type
Equip, idle, fire, reload, empty reload, inspect, sprint
- Slide moves right after the shot, fast but visible, and returns (tutorial)
- Magazine changes smooth, with parts of it hidden by the angle (tutorial)
- Use markers for "mag out", "mag in" and "bolt", so sounds and ammo match the motion (docs: GetMarkerReachedSignal)
- Looping clips need the first frame copied to the end
- Animations must be published, under the group if the game is group-owned
