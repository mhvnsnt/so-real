# Kiriko + Adri alive/identity — So Real (2026-12-17)

## Deliverable
- `kiriko-adri-alive.mp4` — 16.0s, 640x426, native 12fps, 192 frames each rendered
  individually in Blender 4.0.2 Eevee (TAA1, AgX). NO interpolation, no denoise, no upscale.
  sha256 `55fbac1044eec184d394b8371184255af84192e73ab4d1c4fbdffff79c16dbc0`
- `contact-sheet.jpg` sha256 `aec92a44b0dabd14fd2f6e21e44aae9970fcfd86529524de4ff79989bdf29e18`
- `KIRIKO_IDENTITY.json` / `ADRI_IDENTITY.json` — census + personality + choreography,
  Pond identity format. Code: `work/scene.py` (+ census.py, make_identity.py, encode.sh).

## Census (actual GLBs, parsed directly)
- Kiriko `kiriko-tattooed.glb` (28,691,468 B) and `fix2/kimiko-fixed.glb`: 246 unique joint
  bones, 125 face bones, **0 morph targets**, meshes body/hair(217,796 v)/brows/lashes,
  animations KirikoIdle 2.5s + KirikoWalk 1.333s. No outfit in either GLB.
- Adri body `Adri-served.glb`: 727 joint bones, 137 face bones, 0 morphs,
  AdriIdle/AdriWalk/AUTHORED_idle_60. Outfit GLBs (822 joints, 0 morphs, no anims):
  dress-set (Bottom/Dress/Necklace/PAstie), top-pants (Bottom.001/Top),
  bra-pantie (Bra/Pantie), hair1 (82,070 v), hair2 (109,076 v).
- Original blends are far richer (Kiriko 707 keys, Adri 1,464 keys incl. FACS — batchB
  inventory); none of those keys are in the GLBs. Re-export with keys still owed.
  Face performance here is driven from each girl's own shipped face bones
  (jaw, lip corners, brows, eyelids, eyes), not morphs — there are none to drive.

## Personalities (distinct, in identity JSONs)
- Kiriko: sultry/slow — 0.9 rad/s sway, held head tilts, talks first with one-hand
  gesture, waves during Adri's turn, wink sign-off, blink ~3.4s.
- Adri: bright/bouncy — 1.7 rad/s sway + bounce, both-hands talking gestures,
  360 turn with outfit swap dress -> rainbow top+pants mid-turn, double-blink, blink ~2.7s.
- Beats: 0-4 idle hands-on-hips/look around; 4-7 Kiriko talks, Adri watches her;
  7-10 Adri talks both hands, Kiriko watches; 10.3-12.6 Adri turn+swap, Kiriko waves;
  12.5-16 both to camera, final lines, smile, wink/double-blink.

## Defects, plain
- Kiriko has no outfit in her GLB, so she is in base-body default the whole clip;
  the outfit beat is Adri's only. Her teal topknot hair is as shipped.
- Adri hair1 sits back/high — forehead reads bald at this size. Hair2 not used.
- Faces are small in frame; jaw/blink/smile are bone-driven and present but subtle
  at 640 wide. No morph-based expression exists in these GLBs (see census).
- Hands land on hips (bone-verified) but fingers are not posed gripping the hip;
  hands rest at the hip line. Elbows flare, upper-arm flesh follows twist bones
  less than the bend bones.
- Adri dress-set Bottom mesh hidden (poked through dress front); pasties/necklace kept.
  Top+pants rainbow fishnet is the outfit as shipped, not a texture error.
- No cloth physics, no hair dynamics beyond head-follow lag on hair rig roots,
  feet stay planted (no step), breast jiggle is a small bone oscillator.
- Render is Eevee software GL (llvmpipe via locally extracted libEGL — system has no
  libEGL; Blender 4.0.2 re-downloaded to ~/workspace/tools/blender402). TAA1 aliasing visible.

## Fixes made this session (previous worker's scene.py reused)
- Exposure was blown white (900W key + Standard): lights cut, AgX, -0.35 exposure.
- Imported glTF idle/walk actions were overriding every pose at render: cleared
  animation data on all objects after import. This was why arms hung and no wave/turn showed.
- CCD replaced with analytic two-bone IK with pole (elbows out/back); Adri .001 segment
  rotation-copy removed (it double-rotated her arms off target).
- Posing hides meshes from depsgraph (CCD updates were deforming 300k hair verts per
  iteration); each Adri rig copy posed itself (copying body-rig basis quaternions to
  outfit rigs broke the dress — different rest orientations).
- Dress Bottom hidden; hand targets moved in/up onto the hip line.

## Landing
Staged (no push, parent lands): `landing/reports/kiriko-adri-alive-2026-12-17/`
with base64 video/contact, identity JSONs, code, MANIFEST.json with sha256.
Frames swept after encode.
