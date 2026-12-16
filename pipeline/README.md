# So Real / physics playground / XXXSL — preserving model pipeline

One rule: **the master GLB is exported from the source .blend with
everything in it, and a validator proves nothing dropped. Any reduced
phone/Pages/capture copy is a separate derived file that must pass the
same validator against the master (capture copies may drop morphs only
by explicit flag).** Root causes and evidence: `ROOT_CAUSE.md`.

## Export a master GLB from a source blend

```sh
BLENDER=~/workspace/tools/blender-5.3.1-linux-x64/blender
$BLENDER -b source.blend --factory-startup \
  --python export_preserve.py -- --out model.glb
# writes model.glb + model.census.json, exits non-zero if anything dropped
```

Options: `--capture-copy` (explicit morph strip, writes
`model_capture.glb`), `--exclude-regex REGEX` (extra reported exclusions;
Rigify `WGT-`/`cs_` widgets and collision proxies are excluded by
default and listed in the manifest), `--animations nla|actions|none` (default nla; actions exports every action and is slow on big rigs),
`--census-only` (source census + defect list, no export).

The exporter never saves the .blend. It un-hides/un-excludes every
collection (hair/outfits/eyes/tattoos/anatomy), rewires single-image
indirect Base Color graphs direct in memory, embeds textures at original
resolution, keeps all bones (`export_def_bones=False`,
`export_leaf_bone=False`), and always exports with
`export_apply=False` + `export_morph=True` (applying modifiers is the
switch that zeroed Adri/Kiriko/Build-A-Bod morphs).

## Validate any derived copy against the master/source

```sh
python3 validate_glb.py census model.glb
python3 validate_glb.py compare --source-manifest model.census.json derived.glb
python3 validate_glb.py compare --source-glb model.glb derived.glb
python3 validate_glb.py compare --capture-copy --source-glb model.glb shot_capture.glb
```

Fails (exit 1) on: dropped morph names, dropped meshes, dropped images,
a material losing its base-colour texture, dropped skin joints, height
ratio outside 0.98–1.02 (scale/squash), or new non-uniform-scale nodes.
Allowances must be explicit flags (`--allow-missing-mesh`,
`--allow-missing-morph`, `--allow-image-drop`) and show in the command.

## Reduction (phone/Pages) copies

Meshopt/quantize/WebP-resize are **not** part of the master export.
Evidence in `ROOT_CAUSE.md`: meshopt files that kept morphs exist
(Megami 474, Mae 341, BioFemale 410), so compression itself is not the
stripper — but every reduced copy must still pass
`validate_glb.py compare --source-glb master.glb reduced.glb` before it
ships. No validator pass, no ship. Counting morphs by primitive-summed
targets is banned (it hid Qhala 136→71 and Daldri 106→28 behind
"143/117 preserved"); unique named morphs is the count.

## Tests

`tests/synthetic_mechanisms.py` (Blender) proves each stripping switch;
results in `test-output/synthetic/results.json`. Real-blend test runs and
before/after counts: `test-output/TEST_REPORT.md`.

## Full pipeline (export + validate + Godot + visual QA)

`PIPELINE.md` is the permanent-pipeline doc. One command:

```sh
python3 run_pipeline.py --blend source.blend --out work/Model
python3 run_pipeline.py --glb model.glb --out work/Model --expect-morphs
```

Adds over the exporter/validator above: muted shape keys unmuted at
zero value, Wearables/category census + category-presence gate,
white/untextured + proportions + hair-seated gates
(`validate_glb.py gate` standalone), Godot scaffold with capsule
collision + physics template + verified headless import
(`godot_import.py`), and in-engine visual QA frames with numeric
frame checks (`visual_qa.py`). Test evidence:
`test-output/TEST_REPORT.md`.
