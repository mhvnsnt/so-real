# Pond bikini real cloth physics — 2026-12-16

Owner ask: grab bikini bottom pull to side stretch snap back; pull cups
down straps stay connected on back; tear/untie mechanics; back G-string
movable grab pull out; pull top up stretch deeper; butt jiggle deform,
collision, cloth, squish/jiggle top physics, all wired. Bob default hair.

## Video
`pond-cloth-physics.mp4` — 18.9s, 480x854, 15fps, captions per beat.
sha256 9f8dd2db9ad673a69035aaaa3380b79d75a0ac4aee760599292fef9fbb22affe
Contact sheet eye-checked at every beat peak.

Beats:
1. 1.0-3.55s grab front panel pull to side (+0.50 x, out), stretch,
   release snap back to rest (panel centre x 0.42 -> 0.000).
2. 5.0-7.55s pull cups down (cup centre z 2.899 -> 2.532), halter/side/
   underband straps stretch and stay connected, release snap up,
   breast jiggle impulse on snap.
3. 8.2-10.35s pull top up deeper (cup centre z -> 3.277), underband
   stretch, release snap, breast jiggle.
4. 11.4-13.95s camera orbits back (bob clears view), grab G-string back
   strip pull out (centre y 0.144 -> 0.445), release snap back into
   place (0.150), butt jiggle impulse on snap.
5. 14.2-15.2s butt poke squish + jiggle deform both cheeks.
6. 16.0s untie halter: back tie pins release, halter straps fall, cups
   drop and hang by underband/side straps.
7. 17.0-18.9s tear: hard panel pull, panel<->right hip strap stitches
   break strain-based 7/7 at t=17.4-17.47, panel flaps held by rest.

## Method (real cloth, not keyframed shapes)
Custom XPBD/PBD cloth solver (game-cloth standard) in Blender Python:
- 9,474 particles, 18,561 structural edge constraints, all 13 bikini
  pieces (cups, panel, hip V straps, thong back/under strips, halter,
  side straps, underband string, underbust band).
- Inter-piece stitch constraints (nearest-vert pairs): panel-hip straps,
  panel-under strip, under-back strip, cups-halter, cups-underband/band.
- Elastic tether constraints to worn rest shape (garment tension +
  friction, GTA/2K worn-cloth method); tether drops on untie/tear.
- Body collision: signed-distance field grid (2cm) built from body mesh
  BVH, trilinear sample + gradient push-out, 7mm clearance; floor clamp.
- Gravity, velocity damping, grab springs at ring indicator, pins at
  back ties/strap ends (released for untie).
- Soft-body jiggle: underdamped spring oscillators (3.2Hz) on butt and
  breast regions, gaussian falloff along body normals, impulses on
  snap-back/poke; squish indent during cup pull and butt poke.
- Bob default hairstyle throughout (owner default 2026-12-16).
- Native Blender cloth hook/pin route was tested first and exploded
  (pinned-vert movement instability); XPBD solver replaced it.

## Defects plain
- T-pose bind pose, grab shown by ring indicator not a hand.
- Render grainy/low-res (240x427 Cycles, interpolated to 15fps,
  upscaled 480x854) — shared-CPU limit; sim itself full rate.
- Side straps not stitch-connected to cups (gap >22mm in source build);
  held by pins + tether, visually connected.
- Jiggle is oscillator deform layer, not full FEM soft body; cloth
  self-collision off (body collision on).
- Untie cups hang mostly by underband; drop is modest.
