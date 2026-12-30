# So Real — Cape quality-graft audit / handoff inventory (v39)

Signed: Muse Fringe. Date: 2026-12-30. Audit only, light CPU, no render.

## Lane split (owner update, applied)

- **Cape owns:** converge quality graft + continent/district + animation.
- **Fringe owns:** TopologyAI character/garment. No duplicate.
- This file is an inventory/handoff for Cape. Fringe does **not** rebuild
  Cape's continent, district, or animation from it.

## Exact state inventoried

Commits as given in lane context / reports (no local `mhvnsnt/so-real`
clone found among `~/workspace/so-real*` / `universal-walk-leonida-*`
top-level dirs, so `git log origin/main` was not locally verifiable;
do not treat the list below as a fresh origin check):

| Piece | Commit / state | Local evidence |
|---|---|---|
| Cape graft commits | `6d4ba39d` / `5b43bc90` / `8df96b8d`, already origin/main additive (per v35 report) | `~/workspace/universal-walk-leonida-v35/REPORT.md` |
| v35 Cape graft + shot-bake FULL60 | OPTIONS 7 categories, HDRI 1.05, glossy 6 | `~/workspace/universal-walk-leonida-v35/{REPORT.md,cape/,work/scene.py,work/render35.sh}` |
| v36 render pipeline | `7563d7c6` | `~/workspace/so-real-render-pipeline-v36/{REPORT.md,pipeline/,offvm/}` |
| v37 Kaggle/neon/lash/tiger/gauntlet/face FULL60 | `81ece75f` | `~/workspace/universal-walk-leonida-v37/{REPORT.md,work/scene.py,kaggle/kernel.py}` |
| v38 wardrobe/world pack | `0d39184d`; **no new render** — `board.jpg` is from the v37 contact sheet, so "last pictures" are v37-quality pictures | `~/workspace/so-real-world-wardrobe-v38/REPORT.md` |

Cape graft pack on disk (`~/workspace/universal-walk-leonida-v35/cape/`):
`OPTIONS.json`, `REPORT.md`, `TOWN-SCOPE.md`, `combined_graft.py`,
`integrate_combined.py`, `gates.py`, `v23_env_graft.py`,
`v24_env_graft.py`, `v33_env_overlay.py`.
OPTIONS defaults: buildings `merged_facade_plus_skyline`, cars
`fringe_carconcept_clearcoat`, characters `fringe_v31`, grade
`merged_warm_saturation`, sky_reflections `ours_v33_hdri_glossy`,
streets `ours_v32_v24_pbr`, trees `pulled_island_tree_cc0`
(selectable via `SO_REAL_OPT_<CAT>`).

## Why the last pictures lack the district's upgraded quality

Ranked, measured in code — not taste:

### 1. The Cape district graft is mostly not executed in v35/v37

`combined_graft.build()` (which calls `v24_env_graft.build` +
`v33_env_overlay.build`: 81-tower skyline/crowns/fins, 858 detail parts,
82 props, 19 storefronts, drains/puddles/neon, 120 shrubs) is **never
called** from v35/v37 `work/scene.py`. Grep finds no
`combined_graft`/`v24_env`/`v33_env` reference in either scene. What
actually landed inline is only: HDRI strength 1.0→1.05, glossy
bounces 4→6, warm grade gain, and 3 extruded neon signs
(CAFE SOL / HOTEL MAR / BAR AZUL). The OPTIONS dict is printed and
only `buildings != fringe_facade_only` gates the neon signs;
streets/skyline/trees/cars/characters options change nothing.
So the pictures show the Fringe hero street at v17 materials, not
Cape's upgraded district. This is the main gap.

### 2. Wet-ground reflection was dialled down in v17 and never restored

Asphalt (`ASPH`, same line in v17/v35/v37 `work/scene.py:196`):

| Param | v15 (wet sheen) | v17→v37 (current) |
|---|---|---|
| tint | 0.24 | 0.16 |
| rough_scale | **0.52** | **0.85** (much rougher = reflection killed) |
| specular | 0.85 | 0.45 |
| coat / coat_rough | 0.40 / 0.22 | 0.12 / 0.30 |
| normal_strength | 1.3 | 1.6 |

The comment still says "v15 wet-look sheen" — the values are not v15.
Kept good (v16/v17, still in v37): wet gutter tint 0.10 /
rough_scale 0.38 / specular 0.9 / coat 0.6 / coat_rough 0.12;
puddle colour (0.015,0.02,0.028) rough 0.24 coat 0.35; oil stain
rough 0.25 coat 0.5; storefront rough_scale 0.20 specular 1.0
coat 1.0/0.06; window glass rough 0.07; car paint metallic 0.85
rough 0.34 coat 1.0/0.05, glass rough 0.06 coat 1.0/0.03,
mirror 0.03, Rim2 chrome 0.12. Cars/storefront are not the problem;
the road surface is.

### 3. The HDRI reflection source is downscaled to 512×512

v35/v37: `CITY_IMGS` is snapshotted at `scene.py:930` — after the
HDRI (`sky/kloofendal_48d_partly_cloudy_puresky_2k.hdr`, 2K) loads at
line 36-43 — and the texcap loop scales **every** city image,
HDRI included, with `_img.scale(_cap, _cap)` at TEXCAP=512.
Reflections on paint/glass/ground are therefore sourced from a
512×512 squashed HDRI, not the 2K sky. The square scale also
distorts any non-square texture. v15 claimed TEXCAP 1024; v17 mixed
512/384/320 caps across frame ranges (named in its report).

### 4. Render settings in the drivers are far below district proof

Scene defaults are SAMPLES=24 / ATHR=0.04, but every driver overrides:

| Cut | SAMPLES | ATHR | BOUNCES (max/glossy) | TEXCAP city/girl/prop/ped | Notes |
|---|---|---|---|---|---|
| v15 report claim | 4 | 0.08 | 4 / 4 | 1024 / – / – / – | driver on disk now 3/0.10/3/512; frames 45-60 at samples 3, texcap 512 |
| v17 driver | 1 | 0.18 | 2 / 4 | 384 / – / – / – | mixed caps in final cut |
| v35 `render35.sh` | 2 | 0.08 | 6 / 6 | 512 / 768 / 384 / 768 | THREADS=1 TILE=32 |
| v37 local + Kaggle kernel | 2 | 0.08 | 6 / 6 | 512 / 768 / 384 / 768 | same floor as v35 |
| Cape v24 district proof | **32** | 0.10 | 4 / – | **2048** city | `cape/v24_env_graft.py` QUALITY_FLOOR |
| v35 BAKE_AUDIT owed ladder | 8-16 | – | – | 1024, 1440p, 24-30fps | not yet applied anywhere |

OIDN denoise on everywhere; AgX + Medium High Contrast everywhere.
Exposure: v15 −1.15 (Nishita sky 0.85, sun 4.8) → v17/v35/v37 −0.30
(HDRI 1.0→1.05, sun 5.4, angle 0.9°, colour (1.0,0.92,0.82)).
Grade: saturation 1.28 all versions; lift (0.98,0.99,1.03);
gain v15/v17 (1.06,1.02,0.96) → v35/v37 (1.08,1.00,0.94). Note this
matches neither OPTIONS evidence ("green fix 0.94/1.04") nor Cape
v33 `GRADE` (sat 1.22, green 0.94, red 1.04, blue 0.98, exp −0.22) —
the "merged" grade is a third, unlabelled set of values.

### 5. Quality gates pass the regression

- Scene QUALITYGATE (v35/v37) still asserts the **v20 floor**:
  samples ≥1, ATHR ≤0.18, bounces ≥2, texcap ≥384, girl ≥512,
  prop/ped ≥256 — while reports say "above v20 floor".
- v36 `pipeline/preflight.py` floor = v35 values (samples ≥2,
  ATHR ≤0.08, bounces ≥6, texcap ≥512, girl ≥768, prop ≥384,
  ped ≥768). It locks in the low settings; nothing checks glossy
  bounces, HDRI size, asphalt params, or late-import caps.
- Late imports bypass TEXCAP with hardcoded caps after the gate:
  facade kit `cap=512`, cars `cap=512`, props `PROP_CAP=384`.

### 6. Comment-swallowed settings (silent no-ops)

- v15→v37: `cy.blur_glossy=0.15; # … cy.caustics_reflective=False;
  cy.caustics_refractive=False` — caustics lines are inside the
  comment, never executed. (blur_glossy 0.15 and
  sample_clamp_indirect 10.0 do execute; v14 was blur 1.2/clamp 2.5.)
- v35/v37: `cy.glossy_bounces=6; # … cy.transparent_max_bounces=4`
  — transparent bounces never set (Blender default applies).
- v37: `cy.device=os.environ.get('CYCLES_DEVICE','CPU') # …
  sc.render.use_persistent_data=…` — PERSIST is inside the comment,
  ignored in v37 (v36 `scene_patch.py` sets persistent data itself,
  but only when that patch path is used).
- `use_simplify=True, simplify_subdivision_render=0` in v35/v37.

## Convergence checklist for Cape (exact values, apply everywhere)

Floor = never below; target = district-quality convergence, eye-check
side-by-side before locking. Cape applies; Fringe does not duplicate.

**Graft execution**
- [ ] Actually call `combined_graft.build()` (v24 + v33) from the
  converged scene, or inline its exact equivalent; every
  `SO_REAL_OPT_<CAT>` must change behaviour, validated per option.
  Files: `cape/combined_graft.py`, `cape/v24_env_graft.py`,
  `cape/v33_env_overlay.py`, `cape/OPTIONS.json`.
- [ ] District in frame: skyline rings, crowns/fins, storefronts,
  props, drains/puddles/neon — proof still before full60.

**Ground / reflections (restore v15 wet road + keep v17 detail)**
- [ ] ASPH: tint 0.24, rough_scale 0.52, specular 0.85, coat 0.40,
  coat_rough 0.22, normal_strength 1.3 (or Cape `ours_v32_v24_pbr`
  streets proven better side-by-side — not the v17 0.85/0.45/0.12 set).
- [ ] Keep gutter (0.10/0.38/0.9/coat 0.6/0.12), puddle
  ((0.015,0.02,0.028), rough 0.24, coat 0.35), oil (0.25, coat 0.5),
  CONC concrete_pavement_02 tint 0.52 rough_scale 0.78 specular 0.65
  normal 1.35, STORE rough_scale 0.20 specular 1.0 coat 1.0/0.06.
- [ ] Cars unchanged: paint metallic 0.85 rough 0.34 coat 1.0/0.05;
  glass (0.008,0.016,0.028) rough 0.06 coat 1.0/0.03 specular 1.0;
  mirror 0.03; Rim2 0.12; tyres 0.93.

**Sky / light / grade (one labelled set)**
- [ ] HDRI `kloofendal_48d_partly_cloudy_puresky_2k.hdr` strength
  1.05, **exempt from texcap**, native 2K, aspect preserved.
- [ ] Sun energy 5.4, angle 0.9°, colour (1.0,0.92,0.82),
  elevation/rotation as v17+; face fill 460 (v37) where used.
- [ ] AgX, Medium High Contrast, exposure −0.30; saturation 1.28,
  lift (0.98,0.99,1.03), gain (1.08,1.00,0.94) — or Cape v33 GRADE
  exact (1.22 / green 0.94 / red 1.04 / blue 0.98 / exp −0.22);
  pick one, label it, delete the third unlabelled variant.

**Render (raise the floor to the district, GPU/off-VM per v36)**
- [ ] Proof stills: SAMPLES=32 (Cape v24 proof), ATHR ≤0.08,
  BOUNCES=6, diffuse 3, glossy 6, transparent 4 (actually set),
  blur_glossy 0.15, sample_clamp_indirect 10.0, caustics off
  (actually set), OIDN on, ≥1280×720.
- [ ] Full60 target: SAMPLES 8-16 (BAKE_AUDIT ladder), ATHR ≤0.08,
  same bounces; floor never below SAMPLES=4 / ATHR 0.08 (v15 claim).
- [ ] TEXCAP city ≥1024 (2048 for proof), GIRL_CAP ≥768,
  PROP_CAP ≥512, PED_CAP ≥768; facade/car late imports use the
  same caps, no hardcoded 512/384; texcap scaling preserves aspect.
- [ ] Fix the three comment-swallowed lines (caustics, transparent
  bounces, v37 persistent data). Keep v36 speed settings:
  threads AUTO, tile 512, persistent data, light tree, spatial
  splits, curves BVH (`so-real-render-pipeline-v36/pipeline/`).
- [ ] Raise gates to match: scene QUALITYGATE + v36 `preflight.py`
  assert the values above plus glossy ≥6 and HDRI native size;
  fail loud before rendering.

## Files for Cape

- `~/workspace/universal-walk-leonida-v35/cape/` — OPTIONS + graft pack
- `~/workspace/universal-walk-leonida-v35/work/scene.py` lines 36-54
  (sky/sun), 194-197 (STORE/ASPH/CONC), 849-897 (gutter/puddle/oil),
  1546-1594 (render/grade/gate), 1744-1770 (OPTIONS/neon)
- `~/workspace/universal-walk-leonida-v37/work/scene.py` — same blocks
  +1614-1662 render, face fill 460 at line 54
- `~/workspace/universal-walk-leonida-v15/REPORT.md` +
  `work/scene.py:156` — v15 wet-asphalt/reflective reference values
- `~/workspace/universal-walk-leonida-v17/REPORT.md` — HDRI/ground detail
- `~/workspace/so-real-render-pipeline-v36/pipeline/{preflight.py,scene_patch.py,render_fast.sh}`
- `~/workspace/so-real-world-wardrobe-v38/REPORT.md` — v38, no render

— Muse Fringe
