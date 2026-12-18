# Genesis-style dials + cloth/hair technique, wired (2026-12-17)

## Hair attach (no ghost wig, no floating, no clipping)
Root cause: Adri hair lived on a separate Hair Rig that got its own
amplified head rotation and never received hip shift/bounce/turn, while
the body head was posed through neck+head bones. Two different head
transforms = wig floating off the skull.
Industry fix applied in scene.py:
1. Single body rig: colorful outfit meshes rebound (Armature modifier)
   to the body rig; duplicate rig copies deleted.
2. Hair rig bone-parented to the deform head bone (DEF-spine.007) with
   matrix_parent_inverse solved so rest position is byte-identical;
   scalp follows head exactly through sway, bounce, talk, head turns.
3. Hair chain roots (Hair_*_0) keep only small lag/overshoot relative
   to the scalp — secondary motion, never detachment.
4. PIN_scalp vertex group created from head-weighted hair verts
   (cloth pinning technique below).

## Cloth technique (Blender/YouTube standard workflow, wired as data)
- Pin attachment vertices in a vertex group (weight = pin strength);
  pinned verts follow the armature, free verts follow cloth.
- Cloth modifier below Armature modifier in the stack; body mesh is
  the Collision object; simplified body duplicate as collider for speed.
- Quality steps up, self-collision on, start from bind pose and ease
  into first pose over several frames (no teleport pops).
- Our solver lane (XPBD, strain limits, seam tear points, SDF+CCD body
  collision) consumes the same pin groups; bone colliders (capsules on
  thigh/shin/arm/head bones) are the runtime equivalent in Godot.
- Skin/clothing vertex rule: cloth shell offset along normals with
  thickness, barrier collision every substep — no phasing either way
  unless a seam tear point releases.

## Genesis-style dial registry (per girl, identity JSON driven)
Face: jaw open, lip corner smile/width (viseme), lip lower, brow raise,
brow asymmetry, eyelid blink/wink, eye gaze yaw/pitch + saccades,
head tilt/yaw/pitch, neck split.
Body: hip sway/shift, spine counter-sway, chest breathing, shoulder
shrug, breast jiggle oscillator, weight-shift leg soften.
Hands/feet: finger curl per finger/segment (index..pinky + thumb),
grip/pinch/open styles; toe flex/point where rig carries toe bones.
Hair/clothes: chain lag amplitude, cloth material preset (swim knit
default for bikini; denim/latex/etc in materials library), pin groups.
Tongue/lips: tongue bones where shipped in source blends; GLBs in hand
carry 0 morphs, so dials are bone-driven until morph re-export lands
(Kiriko 707 keys, Adri 1,464 keys in source blends — re-export owed).

## Repos this applies to
So Real (show), XXXSL (game), physics-playground / blend-physics-
playground (lab): same single-rig + bone-parent hair + pin-group +
dial-registry standard; landed as report in So Real + XXXSL main.
