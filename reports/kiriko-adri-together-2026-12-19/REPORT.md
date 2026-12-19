# Kiriko next to Adri — together video (2026-12-19)

Owner approval 2026-12-19 04:41 CST: land XXXSL-assets registry note +
render Kiriko-Adri together video. Registry landed XXXSL-assets
reports/kiriko-default-outfit-2026-12-19/REGISTRY.md (46f2ef7, README
9a451cd, AGENT_COMMS 6247487, verified origin).

## Video
kiriko-adri-together.mp4 — 3.0s, 512x320, 12fps, 36 frames, 104,722 B,
sha256 cf11bb8d32f7995357e3e78a7b99509bb8c8db9fefd98ff6ed3de0bcb48fa914.
Kiriko assembled in her DEFAULT textured source outfit (red fox-ear
visor mask/horn hat + bow + red bikini bottoms, so-real cc55775
wardrobe default_outfit: source-textured; Kiriko-textured.glb sha256
61350ac1...ffd48 verified before render), tattoos on skin under/around
clothing. Adri assembled next to her, source-exact hair v5 placement
(adri-hair1.glb hierarchy untouched, no offset/shell), dress set worn.
Both sway/bob/turn toward each other, camera push-in. Eye-checked
frames 0/12/24/35 contact sheet: hair centered on scalp, mask/bow/
panty seated, no clipping/explosion, no square-crop window.

Render: Blender Workbench texture shading, heavy meshes decimated 0.3
for render only (source GLBs untouched), shape keys stripped at 0 for
RAM. scene_fast.py reproduces.

## Defects named
- Kiriko A-pose arms; root sway only, no cloth/hair dynamics, mask
  follow by root only.
- Adri dress has authored breast/belly cutouts (source dress design);
  colorful top+pants alternate has sleeve pose mismatch, not used.
- Workbench flat shading, 512x320/12fps proof grade, not final show
  lighting.
