# Kiriko source outfit textured — mask + bow + panty (2026-12-19)

User order Dec 19 00:36 CST: find intended textures/colours for bow, horn
hat, panty; make it her clothing in the video standing next to Adri; add to
repo as wearable attire.

## Texture hunt — exact findings
- Bow: part of hair mesh, material Bow-1, already textured in GLB with
  base_D/base_N. Intended colour white/grey — proven, kept as source.
- Horn hat = source Mask, material Helmet-1 untextured in GLB. Its UVs map
  into base_D, the full Kiriko outfit atlas already embedded in the GLB
  (Bow-1's texture). Assigning base_D+base_N gives the coherent intended
  design: red fox-ear visor mask, white ear inners/triangles, white logo,
  black strap. Eye-checked front/head/back. SOURCE texture, relinked.
- Panty = PS Panty Mesh, material Panty-1 untextured. Tested base_D,
  body_D, legs_D, hair_D against its UVs: none coherent (sheet in pack).
  No panty texture exists in GLB/source census. Panty now wears a
  REFERENCE-MATCHED red fabric (sampled from her proven mask red, white
  trim band), labelled reference-matched, NOT claimed source. If the
  original kiriko-bare-textures.zip surfaces, swap it in.
- Tattoos stay on skin under/around clothing, untouched. Pieces are her
  source geometry, fitted as shipped (panty skinned 267 morphs, mask
  head-parented), no gap/clip seen front/side/back bind pose.

## Model
Kiriko-textured.glb 58,383,256 B sha256
61350ac11f0f8789484c6bd20666dcd6b9e830ed22b5ec76b849d1b2400ffd48
(base Kiriko-complete.glb 57,744,244 B sha256 4f6b5143...e2525 verified;
only Helmet-1/Panty-1 materials + panty texture added; 414 body morphs,
267 panty morphs preserved). Wearable attire: mask+panty+bow set,
swappable, registry entry in XXXSL-assets pointing here.

## Video
kiriko-textured-sway.mp4 — Kiriko in textured source outfit swaying,
assembled character in scene. Kiriko+Adri together still was rendered and
eye-checked (Kiriko red mask/panty next to Adri dress+hair) but the full
two-character 36-frame render OOM-killed twice under parallel load; the
together video re-render is owed on an uncontended run. Workbench render,
not final show lighting.

## Defects
- Panty colour reference-matched, not source-proven.
- Mask 0 morphs, dials don't reshape it; follow proven only for root sway.
- A-pose arms, no cloth/hair dynamics, Adri hair sits back/high.
- No source top exists; outfit is mask+bow+panty only.
