# Adri hair attach v2 — same video, only hair fixed (2026-12-18)

## Deliverable
- `adri-hair-attach-v2.mp4` — 12.0s, 512x340, native 8fps, 96 frames really
  rendered, Blender 4.0.2 Workbench. sha256
  `e7d368245c0a988803c524f498ed5d26479f33c2e7504dc003a0532ed3e59378`.
- Exact same scene/angles/beats/captions as adri-hair-fix (Kiriko beside her,
  Vice street, car pass, Adri talks, close-up head turns). Only hair changed.

## What was wrong / fixed
Owner verdict on v1: bald dome, hair floating behind head like a wig.
Root causes measured:
1. Wrong hair: v1 used Hair 2 (silver curly). Owner screenshot hair is
   Hair 1 (brown wavy, source `adri-hair1.glb`). Now Hair 1.
2. Blender glTF import seats the hair ~10cm behind the scalp vs Godot/source
   (rest-pose stills front/side proved bald dome at zero offset, and pose
   reset made it worse). Industry fit: hair rig bone-parented to deform head
   bone DEF-spine.007 (single body rig, outfit rebound, PIN_scalp 472 verts)
   with scalp fit forward 125mm / down 35mm, verified by stills at
   100/20mm then 125/35mm — hairline on forehead, mass on scalp.
3. v1 decimated hair to 30% destroying scalp cards; decimate removed.

Eye-checked contact sheet + close-up stills: hair attached to scalp front
and side profile, follows head turns, no bald dome, no floating behind.
HAIRMEASURE gap_top_head 0.220-0.227m all beats, hair_cx tracks head_x.

## Defects plain
- Hairline still reads slightly high on her left forehead in close-up
  (source hair style parting).
- Workbench shading flat/dark vs Eevee; 8fps native, TAA aliasing.
- Kiriko still base-body default (no outfit in her GLB); morph keys still
  not in GLBs, face dials bone-driven.
- Street/car authored stand-ins (no GTA VI meshes held), labelled.
