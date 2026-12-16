# Root cause: incomplete model files (So Real / physics playground / XXXSL)

Dec 15, 2026. Evidence: `~/workspace/3d-show-casting/physics-inventory/`
(MASTER_INDEX + batch A/B/C, 51 characters), pwa repo records in
`~/workspace/3d-show-casting/landing/pwa/` (AGENTS.md, docs/STUDIO-STACK.md,
docs/blender-original-first-pipeline.md, models.json notes in sheets), and a
synthetic mechanism proof this lane (`tests/synthetic_mechanisms.py`,
`test-output/synthetic/results.json`, Blender 5.3.1). Fix:
`export_preserve.py` + `validate_glb.py` (README.md).

Headline: **no single stripper — at least seven mechanisms each removed a
different layer, and no export was ever validated against its source, so
every loss shipped silently.** Permanent fix = exporter that cannot strip
by default + validator that fails the export if counts drop anyway.

## 1. Apply-modifiers export zeroes ALL shape keys (big morph loss)

Blender glTF `export_apply=True` (UI default "Apply Modifiers") applies the
modifier stack; shape keys cannot survive it, morphs export as **zero**.
Synthetic proof: `export_apply=False` → 3 morphs, `True` → **0**.
pwa AGENTS.md recorded the wall after the fact ("glTF export always with
`export_apply=False` (apply strips shape keys to zero)"); served files
predate/ignore it:

| Model | Source keys | Served morphs | Evidence |
|---|---:|---:|---|
| Adri | 1,464 | **0** | 1 merged mesh, no hair/clothes, glTF-Transform gen, no meshopt — stripped before compression |
| Kiriko | 707 | **0** | body+hair+brows+lashes, no clothes, meshopt+quantize |
| Build-A-Bod | 277 | **0** | generator = Blender I/O, no extensions — stripped at Blender export |
| Conduit/Melanie/Kasumi/Chun-li/Reptilian | recorded | **0** | repo: "source shape keys not baked; 100% version still owed" |
| Madelyn | 153 claimed | **0** | original blend missing |

Partial losses (Essi 271→253 entries, Poppy 308→235, BioFemale 423→410,
KirillVolkov 10→2, Baigo 18→11) = keys on hidden/excluded/merged/
modifier-applied meshes (mechanisms 3/5) + duplicate names collapsing.

Fix: `export_apply=False` hard-coded, no flag; un-applied modifiers listed
as named manifest defects.

## 2. Morphs stripped "for size"; capture/reduced copy shipped as master

STUDIO-STACK.md §7: "Shipped GLBs carry no morph targets (stripped for size
— meshopt re-exports keep them)." Synthetic: `export_morph=False` → 0
morphs, all else intact = Adri/Kiriko/Bod signature exactly.
Fix: stripping only behind `--capture-copy`, output renamed `*_capture.glb`,
manifest records it. Capture copy can never pass as master again.

## 3. Hidden / collection-excluded parts never export (hair/outfits/eyes/tattoos/anatomy)

Variants live in viewport-hidden objects / excluded collections; Blender
export omits them silently, excluded objects cannot even be selected
(synthetic `SELECT-FAIL OutfitTop`). Synthetic naive/visible = 2 meshes /
3 morphs / 1 image; preserving = **3 / 4 / 2**. Real: Adri served 1 body
mesh, no Dress/Bottom/Bra/Top/Pantie/Pastie/Necklace, no hair rigs;
Kiriko no panty/mask; Rahkasa/Reptilian no attire/hair; Kasumi/Juniper
opposite failure (all layers visible, no hidden flags). Leaked-widget
opposite: Mae 3 `cs_` meshes, Hara backdrop, Desert Gobbo set planes.
Fix: un-exclude all collections, un-hide all mesh/curve/armature, export by
explicit selection; only reported denylist (Rigify `WGT-`/`cs_`, collision)
left out, manifest lists exact selected set.

## 4. Colour maps lost in material-graph conversion (Mae/Ryusan/Kiriko/Reptilian/Astra)

Exporter only converts Principled BSDF with Base Color fed **directly** by
an image. Daz/SmutBase graphs route colour through Mix/Ramp/HSV/layers,
UDIM, non-Principled — export factor-only, no error.
- Mae: morphs kept (341) but 8 images; MaeOkyraSkinBase/Hair/Outfit_Part.3
  **no baseColor texture**; survivors named `*.1001` (UDIM; glTF has none).
- Ryusan served: 0 images/textures, materials `body`,`eyes` (models.json
  flags it). Source blend census this lane: 13 meshes, 71 morphs, 10 images.
- Kiriko: source textured (74 images), derived GLB 0 textures — "export
  drops the Daz material texture links" (repo record).
- Reptilian: 2/7 packed textures survived, rest factor-only.
- Astra/Lae'zel/Menajerii/Yeah!-Chan: 0 images served.
- Missing-file variant: image neither packed nor on disk exports as nothing
  (synthetic proof; census now flags by name pre-export).
Fix: material audit (direct/indirect/none + upstream images named);
single-image indirect chains rewired direct in memory (synthetic 1→2
images); multi-image layered graphs (tattoo/decal) = named defect needing
bake; missing/UDIM = named defects; validator fails material losing colour.

## 5. Counting method hid partial loss (Qhala/Daldri)

"All morphs preserved" claims used **primitive-summed targets** (Qhala
"143", Daldri "117") while unique morphs dropped **Qhala 136→71, Daldri
106→28**. Same inflation: Astra 1,449/Vielra 1,965/Hara 4,403 summed vs
242/219/321 unique. Fix: unique named morphs is the only gated count.

## 6. Meshopt/quantize/WebP: not the stripper, but unvalidated

Served GLBs: glTF-Transform v4.5.1, meshopt+quantization+WebP 1024px
"Pages-fit". Compression does not remove morphs (meshopt files intact:
Megami 474, Mae 341, BioFemale 410); Adri stripped file has no meshopt;
Bod stripped by plain Blender. Real damage: applied to already-stripped
files labelled "preserved"; 1024px WebP ceiling on only copy; dedup dropped
a skin (Qhala, disclosed); no post-reduction validation.
Fix: master = uncompressed, original textures; reduced copy must pass
`validate_glb.py compare --source-glb master.glb reduced.glb`.

## 7. Scale/squash (Megami) + rig thinning

Megami served 54-joint skins ×24 vs 469-bone source (final-combine-v2: 470
joints) — thinned re-rig, proportions squashed; Qhala 2,237 bones→1,463
joints; Daldri 0 animations. Non-uniform/parent scale or double Y-up
squashes while counts pass; Mae has 5 non-unit-scale nodes; nothing was
height-checked. Fix: never apply transforms/rescale; census unit/object/
non-uniform scale + world height; validator fails height ratio outside
0.98–1.02 and new non-uniform nodes; `export_def_bones=False` +
`export_leaf_bone=False` (never strip bones); expected joints = vertex
groups ∩ bones, so joint loss is measurable.

## Not causes

Paid gates: none — free source blends held in releases/locally. Downloads:
originals load complete; conversion broke them (repo record). Meshopt alone:
mechanism 6.

## Permanent pipeline

1. `export_preserve.py`: census → defects → un-hide/un-exclude → base-colour
   repair → export (apply off, morphs on, all bones, original textures) →
   validate → manifest; non-zero exit on any drop. Never saves the blend.
2. `validate_glb.py`: stdlib census+compare; fails dropped morphs/meshes/
   images/colour/joints, height/squash. Gates masters and derived copies.
3. `tests/synthetic_mechanisms.py`: rerunnable mechanism proof.
4. `test-output/TEST_REPORT.md`: real-blend before/after counts.

Per-model re-export/bake/fetch work stays with owning lanes; this is the
gate they export through: Adri/Kiriko/Bod/Conduit/Melanie/Kasumi/Chun-li
re-export, Mae/Ryusan/Kiriko colour bake, Madelyn/Lae'zel/Jessy/Astra
originals fetch, Megami full-rig/scale re-export.
