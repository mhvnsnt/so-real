# Adri hair-attach fix + colorful outfit + dials (2026-12-17)

## Deliverable
- sha256 `7e63814c576f68ef38e4a4be103a43e9e6a736fc15acfbd580463b6a1170965d`, 764,409 B, 96 frames.
- `adri-hair-fix.mp4` — 12.0s, 512x341, native 8fps, every frame really
  rendered in Blender 4.0.2 Workbench texture shading. No interpolation, no upscale, no HUD.
- Beats: both idle hands-on-hips on a Vice street (pastel buildings,
  road, palms, detailed car passes behind) -> Adri talks with finger
  curl, viseme lip width, brow asymmetry -> Kiriko talks, Adri reacts ->
  camera push-in close-up: Adri head turns left/right, nods, talks,
  smiles, double-blinks — hair stays attached to her head throughout.
- Adri wears the colorful rainbow top+pants outfit (as shipped) the
  whole clip, per owner screenshot direction. Kiriko beside her, unique
  cast, no clones.

## Hair root cause + industry fix
Hair lived on a separate Hair Rig posed with its own amplified head
rotation, never receiving hip shift/bounce; body head posed through
neck+head bones. Two head transforms = ghost wig floating off skull.
Fix: single body rig (outfit rebound to body rig, duplicate rigs
deleted); hair rig bone-parented to deform head bone DEF-spine.007 with
matrix_parent_inverse solved for identical rest position (evaluated
hair bbox z 1.175-1.839 at rest, on the scalp); hair chain roots keep
small lag only; PIN_scalp pin group (472 head-weighted verts) created
per cloth-pinning technique. Hairline fitted forward 25mm/down 18mm;
hair2 (fuller, darker) used.
Measured during render: HAIRMEASURE lines in timing.log (hair top vs
head bone each second).

## Expanded life dials
Viseme cycle (jaw + lip width), brow asymmetry, gaze saccades, blink/
wink/double-blink, smile, finger curl per finger/segment both hands,
breathing, sway/counter-sway, breast jiggle, head tilt. Registry:
DIALS_AND_CLOTH_TECHNIQUE.md. Voice/interactive plan:
VOICE_AND_INTERACTIVE.md (Kokoro presets now, Qwen3-TTS cloning
commercial-safe; F5/XTTS weights non-commercial, excluded).

## Plain limits / defects
- No GTA VI car/NPC/world meshes are held (Save Garage contains none);
  street/car are authored detailed stand-ins on real Leonida layout
  data from the v4 lane, labelled as such. Pedestrians here are the
  unique repo cast (Kiriko + Adri), no clones.
- Kiriko still base-body default (no outfit in her GLB); morph keys
  (Kiriko 707, Adri 1,464 in source blends) still not in GLBs — face
  dials are bone-driven until re-export.
- Adri hairline still reads high (shipped hair style); fitted closer
  but forehead shows. Fingers curl but do not grip fabric/hip.
- 8fps native chosen so every frame is real under shared-CPU load;
  TAA1 aliasing visible.
