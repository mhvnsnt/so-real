# Megami + Kimiko landing, 2026-12-15

Owner go-ahead Dec 15 11:30 CST to process physics-playground-pwa files.

## Sources / decode
- Megami: mhvnsnt/physics-playground-pwa examples/megami/Megami.glb (18,653,568 B)
- Kimiko/Kiriko: examples/kiriko/Kiriko_full.glb (5,286,424 B), anims KirikoIdle/KirikoWalk
- Both required EXT_meshopt_compression + KHR_mesh_quantization + EXT_texture_webp,
  unsupported by Godot. Decoded with glTF-Transform 4.5.1 (copy = meshopt decode,
  dequantize), WebP textures converted to PNG in-GLB. Godot load err=0 both.

## Outfit source (no hand-tooled clothes)
- Megami: own pack outfit in GLB (Top/Bottom/Bra/Stocking/Gloves/Goggles/Heels/Choker/Belt).
- Kimiko: no own outfit in any Kiriko GLB. Actual WWE 2K26 Thea Hail parts
  (brassiere/tights/wrist/shoes) fitted per body with Sports League tight-fit
  script fit26_v2.py adapted (kimiko_2k26_thea_fitted.glb), pose copied from
  body skeleton to attire skeleton in capture script.

## Captures (Godot in-engine, eye-checked)
pictures/: megami/kimiko fullbody-front, fullbody-threequarter, face,
megami-movement.mp4 (39 frames turntable, no embedded anim in Megami.glb),
kimiko-movement.mp4 (60 frames, KirikoIdle + turn).

## Defects, NOT clean
- Megami: most outfit/hair textures render white/grey in Godot (face/skin
  textured); eyes white/rolled; floating slightly above floor plane in frame;
  strand hair white. Texture/material rewire owed.
- Kimiko: 2K attire too small for her body, brassiere/tights clip and expose
  body, fishnet tights torn-looking, eyes white, feet clip shoes/floor.
  Refit with correct body profile/clearance owed before presentation-clean.
- Neither counts clean in-engine yet. Board unchanged ~45% / models ~4%.
