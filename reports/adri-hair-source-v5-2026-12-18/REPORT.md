# Adri hair source v5 — exact source placement, auto (2026-12-18)

Same video/angles/beats/captions as v4, only hair placement + hair physics changed.
12.0s, 512x340, native 8fps, 96 frames. sha256
`bcdce9341cf39bd345ee01723fc7c2ca53db554859fef46f7c631773d452e5fa`.

## Root cause of 10-turn hair fight
`adri-hair1.glb` already contains the full Adri Rig with Hair 1 Rig
bone-parented under its `head` bone, seated exactly as the source blend /
first-shown Godot picture (adri-04-top-pants-hair1.png). Prior versions
deleted that duplicate rig, re-parented hair to DEF-spine.007 and guessed
forward/pitch/scale offsets — every guess moved it off the source seat.

## Fix: no manual offset at all
- Source hierarchy kept untouched (Hair 1 Rig -> Adri Rig copy, BONE parent
  `head`). No HAIR_FWD/PITCH/SCALE, no shell, no illusion layer.
- Hair follows animated body head by exact matrix delta from rest:
  `hair_world(t) = head_world(t) @ head_rest^-1 @ hair_rest_world`,
  computed from source transforms (auto centering/forward from the file).
- Hair physics: velocity lag + wind gust composed on top of source chain
  pose, amplitude growing down each chain, roots pinned at scalp
  (PIN_scalp 472 verts). Genesis-style face dials retained (jaw/viseme/
  brows/lids/eyes/fingers from her own bones; morph keys still not in GLB).
- Gate (source-rest, measured): center_dx -3.1mm, front hair y -0.108 vs
  forehead -0.117, hair bbox z 1.155-1.849 (source volume, not scaled).
  Eye-checked wide + close-up stills and contact sheet: hair centered on
  scalp like source picture, follows head turns, no bald dome, no floating
  behind, no shell band.

## Defects plain
- Workbench flat shading, 8fps aliasing; Kiriko base-body default (no outfit
  in her GLB); morph keys not in GLBs so dials are bone-driven.
- Street/car/buildings are authored stand-ins with Leonida facade texture:
  no GTA VI car/NPC/world meshes are held in Save Garage (plain limit,
  labelled — not claimed as GTA assets). XXXSL not landed (repo over quota).
