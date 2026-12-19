# Kiriko horn visor-cap + bikini bottoms — SOURCE, not hand-made (2026-12-19)

## Direct answer
Yes — that is a real outfit option on her, and **both pieces came with her
source model**. Neither was hand-made in XXXSL or any repo, and neither is a
refit. They were hidden inside her source file, which is why earlier served
builds did not show them; the Dec 15 complete-models re-export unhid every
character mesh, so they appeared for the first time.

- The "hat like a visor cap with horns" = source object **"Mask"**: a front
  visor plate with two pointed horns/ears and a strap band around the head
  (see `mask-isolated-front/side/threequarter.png` — side view shows the
  visor plate + strap clearly). 1,017 verts, 0 shape keys, material
  "Helmet-1", collection "Kiriko blacked", hide_render + hide_viewport in
  the source blend.
- The "panties like bikini bottoms" = source object **"PS Panty Mesh"**:
  bikini bottoms, thong back. 596 verts, 267 shape keys, material
  "Panty-1", collection "Underwear Blacked", hide_render + hide_viewport in
  the source blend.

These two are her **only** source clothing. No source top, dress, pants or
shoes exist — so option A is horn cap + bikini bottoms only, nothing on top.

## Evidence chain (verified this lane)
1. Source census `so-real-pipeline/batch2/manifests/Kiriko-source-census.json`
   (of kiriko_bare.blend, the bare-base variant of "Kiriko Blacked.blend",
   Kimiko v151 Genesis 8, SultryRenders): Mask 1,017v / Helmet-1 / hidden;
   PS Panty Mesh 596v / 267 keys / Panty-1 / hidden. Only other meshes are
   body (20,516v, 414 keys), hair (217,516v), brows, lashes, rig widgets.
2. Export script `so-real-pipeline/batch2/work/blend_export.py` lines 38-45:
   "unhide character meshes/armatures" — sets hide_render/hide_viewport False
   for all before export. It authors/fits/moves no geometry. That unhide is
   the whole reason the pieces showed up Dec 15.
3. Recovered the actual meshes: `Kiriko-complete.glb` 57,744,244 B
   re-decoded from the landed base64 chunks in so-real
   `reports/kiriko-complete-2026-12-18/models/Kiriko-complete/`
   (also so-real release `complete-models-v1` asset Kiriko-complete.glb).
   sha256 re-verified exact this lane:
   `4f6b5143566dbe906c38caf4fbdfb4bab362e1ab344be3c809111617d64e2525`.
   Blender census of that GLB: Mask 1,017 verts (exact source match),
   Helmet-1, 0 keys; PS Panty Mesh 946 GLB verts (UV-seam split of the 596),
   267 keys (exact match), Panty-1; body 414 keys; hair/brows/lashes.
   0 animations in this file.
4. Earlier served GLBs (`Kiriko.glb`, `kiriko-tattooed.glb`, 4 meshes each)
   simply dropped the hidden pieces — absence there was an export strip,
   not proof the pieces were made later.

## Outfit options (pictures, eye-checked)
Sheet: `kiriko-outfit-options-sheet.jpg` (every cell labelled SOURCE/REFIT).

- **A) SOURCE — Mask horn visor-cap + PS Panty bikini bottoms.**
  `kiriko-source-on-front/side/back/threequarter.png`,
  `kiriko-source-head-front/side.png`, isolated piece shots.
  Tattoos stay on her skin and visible around/under the pieces (thigh
  tribal, thigh band, breast spades ring, neck/arm/back tattoos all read);
  teal hair + white bow kept; cap strap sits over the hair, horns at the
  front plate. Panty is a proper fitted bikini bottom front, thong back,
  waistband sits at the hip line with no clipping seen front/side/back in
  bind pose.
- **B) REFIT — WWE 2K26 Thea Hail outfit shell-fitted onto her**
  (blue/black/gold top + bottoms, fishnets, boots, wristbands),
  `thea-hail-refit-front/side/back.png` (existing shellfit stills,
  eye-checked). NOT hers, not source. Tattoos read through the fishnets.
- **C) None.** No other real fitted outfit for Kiriko is in hand; nothing
  hand-made/procedural is presented as an option.

## Defects / honest limits
- **Flat white/grey colour is an export defect, not her design:** Helmet-1
  and Panty-1 have no texture/base colour in the GLB (textures were not
  relinked in the Dec 15 export), so both pieces render plain white/grey.
  Their intended source colours/patterns are NOT proven from files in hand.
  Recovery route: relink Helmet-1/Panty-1 textures from the source blend /
  kiriko-bare-textures.zip and re-export — do not recolour by guess.
- Mask has 0 shape keys and is bone-parented to the head, so face/body
  dials do not reshape it; follow in animation is unproven (this GLB has
  0 animations — the alive/idle layer must drive her, cap follow to prove
  in motion).
- Panty carries 267 morphs matching the body, good for dials. Isolated
  back view shows a slight twist/fold in the thong strap at the crotch
  seam in bind pose; on her back it sits clean.
- Option A has no top: if he wants the horn cap + bottoms as the outfit,
  that is the whole source set; a top would be a labelled refit/fitted
  library piece on top, never claimed as hers.
- Refit B defects (from shellfit stills, eye-checked): boots open/patchy
  at the back heel, top sits under-bust, bind-pose stills only — movement
  proof for B is the shellfit lane's, not claimed here.
- Renders are Workbench stills for identification, not final show lighting.

## Files
- `kiriko-outfit-options-sheet.jpg` — labelled A/B options sheet
- `kiriko-source-on-{front,side,back,threequarter}.png` — A on her
- `kiriko-source-head-{front,side}.png` — horn cap close on her
- `mask-isolated-{front,side,threequarter}.png` — SOURCE Mask alone
- `panty-isolated-{front,back,threequarter}.png` — SOURCE PS Panty alone
- `thea-hail-refit-{front,side,back}.png` — B refit (existing shellfit stills)
- `work/render.py` — render script (decoded GLB copy deleted after render;
  landed chunks + release asset are the durable copies)

Landed: mhvnsnt/so-real main `reports/kiriko-source-outfit-2026-12-19/`
(commit in MANIFEST.json / lane report). XXXSL is over GitHub quota —
nothing claimed landed there.
