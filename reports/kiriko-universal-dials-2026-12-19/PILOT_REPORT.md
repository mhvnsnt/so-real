# Universal dial system wave B — pilot injection + visual proof (Dec 19, 2026)

Board unchanged (~45% / ~4% models in game). NOT landed in any repo — parent lands.
Work dir: ~/workspace/universal-dials-dec19-pilot/ (out/, proof/, scripts/; src swept after hash verify).

## Fetched + hash-verified (raw.githubusercontent at pinned commits)
- Kiriko-complete.glb 57,744,244 B sha256 4f6b5143…e2525 (so-real @8b80a7a, 3 chunks) = manifest.
- creator_pilot_eirie_dials254.glb 43,271,260 B sha256 133431f8…cae4 (XXXSL-assets @9e7d851) = manifest.
- genesis9_pack81_morphlib.glb 7,817,956 B sha256 c333604d…6d8 (XXXSL-assets @9e7d851) = manifest.
- pack60/61/80/81 zips = packs MANIFEST sha256 (027d5225, 43ac8105, 716a5230, a2273d12).
- pack62 Spirited Girl zip 656,089,317 B sha256 93333c54…b765 (27 chunks fetched) = MANIFEST.
- No third diverse G8F roster GLB exists in overflow models/ tree (only Eirie/Kiriko/G9lib);
  diverse set used = Eirie (G8F) + Kiriko (G8F baked Kimiko) + Spirited Girl (G9 character).

## Outputs
1. out/Kiriko-universal-dials.glb — 84,594,132 B, sha256
   7ca8e2f84bf0b41b1b32239f2dffbfac805eefedb2ee262ef698b44a41f2b7a8
   - body 414 → 865 targets (254 pack dials 80:193/60:57/61:4 + 197 cross-gen xgen81_*)
   - panty 267 → 521, brows 11 → 265, lashes 11 → 265, mask 0 → 254 (all follow the 254)
   - hair 0 (excluded, 217k verts — named defect)
   - preserved: 878 nodes, 2 skins, 14 images, 31 materials (same as source)
   - method: closest-triangle barycentric transfer from neutral G8F surface (Eirie pilot
     body, exact Genesis8Female.dsf vertex mapping, NN max 0.010 cm) because Kiriko's
     Kimiko shape is baked (NN to base median 1.34 cm — direct topology impossible).
     Transfer distance: body median 1.26 cm / p95 16.7 (interior graft verts), brows 0.23,
     lashes 0.15, panty 4.68 (offset from skin), mask 2.11 (full head-bone-chain transform).
2. out/SpiritedGirl-G9-universal-dials.glb — 9,611,476 B, sha256
   57da390cebfec07a827e5b183b58c8262530aec2af91330da2576854ec0195e5
   - Real G9 character body (pack62 Spirited Girl morph baked onto Genesis9 base,
     height 155.7 cm, skin textures head/body/arms/legs via Multi-UDIM UVs, 1024px)
   - body 197 + eyes 8 + eyelashes 1 = 206 pack81 targets (direct topology)
   - no skeleton/animations, no hair/outfit (body-only), eyes/lashes plain material
3. Manifests: out/kiriko_universal_manifest.json, out/g9_character_manifest.json
   (every dial id/label/min/max + transfer stats).

## Cross-generation (G9 dials onto G8F Kiriko)
Attempted with both base DSFs held: G9 neutral surface → G8F base correspondence
(height-scaled 180.03/170, distance median 1.20 cm / p95 8.85 / max 11.02), then same
Kiriko transfer. Shipped as separate xgen81_* targets (197) so they can be judged/struck
independently. Proof: xgen Breasts + Hips visibly work on Kiriko (sheet). Arms/hands
correspondence is the weakest zone (p95 distances) — not proof-rendered, treat as pilot.

## Proof (eye-checked contact sheets + ramp video)
Renderer: scripts/soft_render.py (software raster; Blender glTF import of 865 shape keys
exceeded 4 min/0 frames on this VM, Godot not used). Flat vertex-colour texture sampling —
proof of shape/dial movement, not final shading.
- proof/kiriko_sheet.jpg — base, BodyThicker 0.5/1.0 ramp, BreastsHuge 1.0, HipsSize 1.0,
  face base vs MouthSmile+JawOpen, xgen81 Breasts/Hips, combo 0.7. All dials visibly move;
  panty+brows+lashes+mask follow.
- proof/eirie_sheet.jpg — same dials on Eirie pilot (base = neutral G8F, tpl weights 0).
- proof/g9_sheet.jpg — Spirited Girl base/face, BreastsBigger 1.0, HipsSize 1.0,
  JawWidth 1.0, combo. (pack81 has no BodyThicker/MouthSmile/JawOpen equivalents.)
- proof/kiriko_ramp_body.mp4 (9 frames, Thicker+Breasts+Hips 0→1),
  proof/kiriko_ramp_face.mp4 (5 frames, Smile+JawOpen 0→1). Frames in proof/kiriko_ramp/.

## Defects (named, exact)
- Kiriko hair does not follow any dial (0 targets; face/body dials will separate from hairline at extremes).
- Kiriko MouthSmile+JawOpen: mouth opens but teeth/tongue distort (transfer imprecision on
  baked face; same dials clean on Eirie). FaceShifter dials on Kiriko are pilot-grade.
- BreastsHuge at 1.0 extreme/spherical on both G8F models (dial design at full, not mapping).
- Body transfer p95 16.7 cm = interior anatomy/mouth verts far from neutral surface;
  their dial deltas are nearest-surface approximations.
- G9 Spirited Girl: bald, no outfit/hair/skeleton; eyes plain brown (no eye texture/UV wired);
  eyelashes node offset -0.1545 m to baked eye height (neutral DSF lashes sit above her head).
- xgen81 arms/hands unproven; correspondence p95 8.85 cm.
- Eirie proof base is neutral shape (creator tpl morphs at 0), not her creator look.

## Scripts
scripts/inject_kiriko.py, fix_mask.py, build_g9_character.py, soft_render.py,
render_proof.py (Blender, unused — too slow here), contact_sheet.py, fetch62.sh.
Source copies swept after hash verification (1.7 GB freed; manifests kept in src/).
