# So Real v39 — TopologyAI character/garment research + GTA scale-math handoff

**Lane:** Fringe owns TopologyAI character/garment retopo / rig / weights / clothing fit.
Cape owns converge quality graft + continent build + animation inventory — no duplicate here.
This file gives Cape the scale numbers only; it does not build the continent.
**Date:** 2026-12-30 CST. Research only, no render, no downloads of pirated/leaked material.
**Owner link not retried:** https://www.reddit.com/r/TopologyAI/s/e2KzzNWTHs (Reddit fetch blocked; not retried via any tool, per instruction).

— Muse Fringe

---

## 0. Headline findings

1. **No standalone product literally named "TopologyAI" surfaced in web search** as a
   character retopo/rig tool. The name appears to be the subreddit/community label.
   The usable, current methods under that umbrella are: **template-wrap retopo
   (AutoQuad-style), QuadriFlow, Instant Meshes, Meshy Remesh, Tripo Smart Topology,
   Spellcast3D (props), and auto-riggers (Meshy / Tripo / Mixamo / AccuRIG / UniRig)**.
   Do not wire a repo dependency called "TopologyAI" until a real tool URL is in hand.
2. **For So Real hero characters, template-wrap beats free-form quad remesh.**
   A ready-made humanoid body template stretched over an A/T-pose character gives
   consistent loops, consistent UVs, and — critically — the *same topology across
   Kiriko / Megami / cast*, so weights, garments and morph dials transfer 1:1.
   QuadriFlow/Instant Meshes give a different mesh every run; garments fitted to one
   will not transfer cleanly to the next.
3. **Garments are a weights + clearance problem, not a retopo problem.**
   Fit = shrinkwrap/surface-deform to target body with 0.5–2 cm clearance, then
   transfer body weights (nearest-face interpolated), limit 4 influences, normalize,
   then gate in extreme poses for zero penetration. Auto-rigging a garment separately
   from its body is the failure mode — it will clip.
4. **Scale handoff for Cape:** real LA→Miami is 3,764 km straight / 4,398 km by road.
   GTA V land ≈ 49.7 km², Leonida land ≈ 83–89 km². Placing both at real relative
   position *and* GTA density is impossible in one playable map; a compressed
   continent at **1:200 (18.8 km LA–Miami, ~10.5 min drive at 30 m/s)** or
   **1:250 (15.1 km, ~8.4 min)** is the playable band. Full math in §5.

---

## 1. Retopology methods — what each actually does

Retopology = rebuild a dense/messy mesh (AI generators emit "hundreds of thousands
of messy triangles") into clean, even quads at a chosen polycount, keeping the shape.
Clean topology deforms, unwraps and renders better; it fixes topology, not shape.

| Method | How it works | Closed mesh? | Best for So Real | Cost / limits |
|---|---|---|---|---|
| **Template wrap (AutoQuad)** | Ready-made male/female body mesh stretched over character in A- or T-pose, using anatomy points | Yes, template layout | **Hero cast — first choice.** Same loops/UVs every character; garment + weight transfer becomes trivial | ToPoly: 0 credits. Needs A/T-pose input |
| **QuadriFlow** | Curvature-aware quad remesh (Blender built-in; ToPoly server) | Yes, watertight/manifold | Creatures, non-template bodies, anything to rig/print later | Free. Slower; loops not animator-placed (eyes/mouth) |
| **Instant Meshes** | Field-aligned (4-RoSy/4-PoSy) quad meshing, 2015 research, open source | No — may leave holes; repair after | Props, fast previews, Spellcast3D stage | Free (BSD-3 in Spellcast3D). Helical spirals/poles on limbs possible |
| **Meshy Remesh** | Quad-dominant or triangle output, Fixed/Adaptive, presets 3K/10K/30K/100K, API 100–300,000 polys; texture follows new topology | Yes | Quick cleanup of generated cast/props, ~1 min/model | 0 credits in workspace; upload ≤100 MB; exports GLB/FBX/OBJ/USDZ/STL/BLEND/3MF/DXF |
| **Tripo Smart Topology** | Quad/triangle at generation time; budgets cited 5K–15K mobile, 25K–50K desktop, 100K+ cinematic | Yes | If generating fresh cast in Tripo, pick quad at birth | Credits; free plan public/non-commercial per comparisons |
| **Spellcast3D** | Batch pipeline: Images → 3D (Pixal3D) → Omni-Texture → Retopo (TriFlow / LATO.2 / Instant Meshes) → Projection bake → GLB/FBX/OBJ + PBR, one folder/asset | Low-poly + auto UVs | **Props in bulk, not characters** — rigging stage "coming later" | Free/open-source (AGPL-3.0 app) but needs NVIDIA ≥8 GB VRAM, 16 GB RAM, ~92–103 GB disk, 30–90 min first download. **TriFlow non-commercial only** — use LATO.2 (MIT) or Instant Meshes (BSD-3) for anything sold |
| **Manual / QuadRemesher / ZRemesher** | Artist-guided loops; global curvature, poles pushed to low-strain zones | Yes | Facial close-up hero fix-up after auto pass | Paid; hours per head manual |

Sources: ToPoly retopo + guide, Meshy Remesh, Spellcast3D site/GitHub/review,
Instant Meshes vs QuadRemesher comparison, AI-retopo explainers (URLs in §7).

**Honest limit (multiple sources agree):** no automatic method places eye/mouth/
shoulder loops like a manual artist. For So Real close-ups, plan a manual cleanup
pass on face/hands/shoulders after the auto pass — budget it, don't discover it
at render. QuadLoom-style agentic edge-flow research reports closed eye/mouth/nose
loops where Instant Meshes/QuadriFlow strips don't close (loop score 43.0 vs 3.0
for Instant Meshes on RetopoBench) — watch it, not yet a production dependency.

### Polycount budgets to wire as defaults (desktop hero, real-time)

- Hero character body (template wrap): **25K–50K tris** desktop band; keep face/hands
  density protected during reduction (adaptive / detail-around-joints options exist
  in current tools, e.g. TRELLIS Studio retopo).
- Secondary cast / NPC: 10K–30K. Background: 3K–10K.
- Garment piece: budget by coverage, not a fixed number; seams/collars/cuffs keep
  loops, flat panels decimate hard. Triangle output is fine for static props;
  **quad-dominant for anything that deforms**.
- LODs: curvature-aware simplification per piece (ToPoly/Meshy), same UVs, baked
  normal/AO from high-poly master. Keep the high-poly master — never delete it;
  it is the bake source and the approved look.

---

## 2. Rig + skin weights — the part that breaks characters

Order of operations is fixed: **clean topology → neutral pose → skeleton at real
joint positions → automatic weights → repair shoulders/hips/elbows/fingers in
extreme poses → animate.** Weight-painting a mesh you later retopologize is wasted
work. Without loops at elbows/knees/shoulders, any weighting collapses or
candy-wrapper twists — there is no geometry to carry the fold.

### Auto-rigger options

| Tool | Rigs | Output | Notes for So Real |
|---|---|---|---|
| Meshy Auto-Rig | Humanoid, quadruped dog, Smart Rig beta | FBX/GLB/USDZ, 600+ preset clips | <30 s claimed; rigging 0 credits in web app per comparisons; free-plan licence CC BY 4.0 — check before commercial use |
| Tripo Auto-Rig | Biped + (API) quadruped/hexapod/octopod/avian/serpentine/aquatic; Mixamo/Unity/Unreal/VRM bone naming | GLB/FBX, ~90–100 presets | Broadest taxonomy; free plan public/non-commercial |
| Mixamo (Adobe) | Humanoid, marker-placed | FBX + large clip library | Free; **no joint/weight editing after rig, no GLB input** — a dead end for fixing armpits/crotch |
| AccuRIG 2 (Reallusion) | Humanoid, careful joint + finger fit | FBX | Free Windows app; weight editing in paid Character Creator |
| UniRig | Humans/animals/objects, research model | FBX/GLB | Free, MIT code+weights; predicts bones+weights, keeps placement/scale; verify deformation manually |
| ToPoly rig | Humanoid from AI generators | GLB/FBX | Correctable joints (drag, X-symmetry), weight brush (Add/Replace/Smooth/Erase), "Scalpel" cuts skin webs between legs/arms/fingers, pre-export collapse check; ≤4 bones/vertex |

### Weight rules to enforce in the So Real pipeline

- **Max 4 bone influences per vertex** (engine expectation), weights normalized to 1.0,
  zero-weight groups removed.
- **Twist bones** on upper arm / forearm / thigh / calf, or volume-preserving
  deformation (dual-quaternion) where the engine supports it; plain linear blend
  skinning loses volume on twist.
- **A-pose or T-pose, limbs separated, fingers apart, no pedestal/base** in the
  source mesh — auto-riggers read limb gaps; capes/long skirts follow the nearest
  bone and deform oddly if baked into the body mesh (keep them as garments, §3).
- Repair list is always the same: **shoulders/armpits, hips/crotch, elbows, knees,
  fingers, neck/chin**. Gate with extreme poses + actual walk/dance clips, zoomed,
  before calling a rig fixed. Automatic topology + successful rig checks do **not**
  guarantee good deformation (TRELLIS Studio says this explicitly).
- Standard bone names (Mixamo/Unity/Unreal/VRM convention) so Cape's animation
  inventory retargets without per-character remapping. Fringe delivers rigged,
  named, weighted bodies+garments; clip inventory/blending is Cape's lane.

---

## 3. Clothing / garment fit — So Real method

This is the Kiriko/Megami secondary-outfit problem (top/bra pieces, swappable
outfits, perfect-fit, zero hand/hip penetration). Method, in order:

1. **Separate garment from body.** Garment = its own mesh, own material, same
   skeleton. Never bake clothing into the body topology — swappable outfits and
   the 12-slot creator need pieces.
2. **Deform source → target.** If a garment was authored on another body: shrinkwrap
   a copy of the source body onto the target body (nearest surface point; project
   along normals for torso), surface-deform-bind the garment to the original source
   body, then let it ride the deformation to target shape. Cage/wrap fitting
   (reference cage vs body cage difference applied through garment cage) is the
   same idea productized; RBF warp from ~1,500 body points is the Unreal-editor
   variant (AutoFit Mesh) and preserves folds/hard edges.
3. **Clearance.** Shrinkwrap garment to target skin, Outside Surface mode,
   **offset 0.5–2 cm** (near-zero for tight pieces like bra/top, thicker for
   jackets). This clearance is the anti-clip budget during animation — too little
   clips, too much floats. Hole/tear fills follow the approved hole-fill standard:
   same shell, same lift, same pattern scale as surrounding garment.
4. **Transfer weights from the body, don't auto-rig the garment.** Data Transfer,
   vertex groups by bone name, **nearest-face interpolated** mapping. Automatic
   weights only as last resort (poor on layered clothing).
5. **Weight consistency:** inner/outer thickness edge vertex pairs must carry
   **identical weights (tolerance ≤0.1)** or the rim shears. Chest-area garment
   weights must match the body exactly where spring/bounce dynamics exist, or
   skin pokes through. Collars, hoods, lapels, cords, buttons, sleeveless/
   one-shoulder edges = manual refinement areas.
6. **Clean:** limit total 4 influences, normalize all, remove zero groups.
7. **Gate:** extreme-pose + walk/dance/sit/eat clips, side/back views, zoomed
   eye-check, **zero penetration on the actual deformed mesh every frame**
   (owner standing rule) — hands vs hips/thighs included, collision only,
   never lift/change the pose to hide it. A perfect fit on one body does not
   guarantee fit on another; re-gate per cast member and per morph-dial extreme
   (718-dial creator means garments must survive dial extremes, or morphs must
   be copied onto garments: tight parts follow skin exactly, loose parts follow
   smoothly).

Layered outfits stack in order (under → over), each layer fitted against the
stack beneath it, with crush/compression behaviour per layer — fit the full
stack, not each piece alone against bare skin.

---

## 4. What to pull / wire into the So Real repo (Fringe lane)

Free-first, ready-before-credits, no new paid dependency without owner word:

1. **Registry entry (non-secret):** template-wrap retopo (ToPoly, 0 credits) as
   hero default; QuadriFlow (Blender built-in) fallback; Meshy Remesh (0 credits)
   for generated-mesh cleanup; Spellcast3D noted as props-only + GPU-gated
   (8 GB NVIDIA — not this VM, not owner's Android/Xbox; route is Kaggle/Oracle
   free GPU if ever used, LATO.2/Instant Meshes only for commercial safety).
2. **Character sheet → mesh intake checklist:** A/T-pose, limbs/fingers separated,
   no base/pedestal, no baked cape/skirt, real-world scale (1 unit = 1 m),
   facing convention recorded, high-poly master preserved untouched.
3. **Retopo preset file:** hero 25K–50K tris quad-dominant, face/hands/joints
   detail-protected, template topology ID recorded per character so garments and
   weights are known-transferable. Same template across cast = one garment fits all.
4. **Rig preset:** standard bone naming, twist bones, ≤4 influences, normalize,
   repair checklist (shoulders/hips/elbows/knees/fingers/neck), extreme-pose gate.
5. **Garment fit preset:** clearance table by garment type (tight 0–0.5 cm,
   regular 0.5–1 cm, jacket/outer 1–2 cm), weight-transfer settings
   (nearest-face interpolated, by name), thickness-pair weight check ≤0.1,
   chest-weight match check, zero-penetration frame gate.
6. **Validation script (light CPU, no render):** manifold check, non-manifold/
   interior/floating-fragment report, quad share %, pole count near joints,
   weight audit (influences/vertex, normalization, zero groups), garment-body
   min-distance histogram vs clearance target. Numbers first, then zoomed visual.
7. **Licence log per asset:** generator + plan + retopo tool + rigger, commercial
   use yes/no (Meshy free CC BY, Tripo free non-commercial, TriFlow
   non-commercial). No asset ships on an unlogged licence.

Not Fringe lane (Cape): continent/world build, streaming implementation,
animation clip inventory/blending, converge quality graft.

---

## 5. Scale math handoff for Cape (numbers only)

### 5.1 Real-world anchors

- Los Angeles 34.0522° N, 118.2437° W; Miami 25.7617° N, 80.1918° W.
  Δlon = 38.05°, Δlat = 8.29° (Miami is ~14° below due-east from LA).
- **LA → Miami straight line: 2,339 mi / 3,764 km.** By road: **2,733 mi /
  4,398 km** (≈48 h, mostly I-10; road = 1.17× straight).
- California land 403,466 km² (155,779 sq mi), length ~1,224 km (761 mi).
  Florida land 138,887 km² (53,625 sq mi), length ~758 km (471 mi).
  CA land ≈ 2.9× FL land.

### 5.2 GTA anchors (community measurements; Rockstar publishes ratios, not areas)

- **GTA V (Los Santos + Blaine County):** land ≈ **48–50 km²** (49.6–49.7 km²
  traced), total incl. water ≈ 75.8–81 km². Playable extent in world metres
  (1 unit = 1 m, origin near Los Santos): X ≈ −3,700…+4,300, Y ≈ −4,000…+8,000;
  mainland box ≈ 7.75 × 11.45 km; Mount Chiliad summit ≈ 800 m in coordinates.
- **GTA VI (Leonida):** Rockstar ratio ≈ **2× GTA V overall, 3× RDR2**, built-up
  area ≈ 11× GTA V. Measured: total incl. water **175 km²**, bounding
  **16 km N–S × 10.9 km E–W**; land **83–89 km²** traced (≈1.7× GTA V land).
  Treat any single Leonida km² without land/water basis as unusable.
- Implied compression: CA real land / GTA V land ≈ 403,466 / 49.7 ≈ **8,118× area,
  ≈90× linear**. FL real land / Leonida land ≈ 138,887 / 86 ≈ **1,615× area,
  ≈40× linear**. GTA cities are dense dioramas, not scaled states — do not
  derive continent scale from state area.

### 5.3 Compressed connected-US options (CA + FL at real relative placement)

Uniform scale applied to real geography; cities keep GTA-density detail inside
their footprints, the *gap* between them is what compresses:

| Scale | LA–Miami straight in game | Road equivalent | CA length in game | FL length in game | Drive LA→Miami at 30 m/s (108 km/h) |
|---|---|---|---|---|---|
| 1:50 | 75.3 km | 88.0 km | 24.5 km | 15.2 km | ~49 min |
| 1:100 | 37.6 km | 44.0 km | 12.2 km | 7.6 km | ~24 min |
| **1:200** | **18.8 km** | **22.0 km** | **6.1 km** | **3.8 km** | **~12 min** |
| **1:250** | **15.1 km** | **17.6 km** | **4.9 km** | **3.0 km** | **~10 min** |
| 1:376 | 10.0 km | 11.7 km | 3.3 km | 2.0 km | ~6.5 min |

Reading: at 1:200 the whole continent sheet is roughly 22 × 8 km of traversable
space — about 2.3× Leonida's bounding box length, streamable with cells/HLOD.
At 1:100 it is a 44 km drive and a much heavier streaming/content burden for
empty middle. **Recommendation to Cape: 1:200–1:250, real bearing preserved
(Miami ESE of LA, ~14° south of east), middle states as compressed
highway/desert/plains/gulf corridor, density spent on the two coasts.**
Non-uniform option if coasts need more room: keep each coast at GTA V/Leonida
footprint (≈8×11 km and ≈11×16 km boxes) and compress only the corridor
between them to 8–16 km — equivalent to 1:470–1:235 on the gap alone; state
shapes then read as dioramas, not geography. Owner picks; numbers above either way.

### 5.4 Streaming/precision reference (for Cape's build, not Fringe's)

- Cell streaming: 64 m dense urban / 128 m general / 256 m sparse cells;
  loading range ≥2× cell size (3–4× for vehicles/flying); hysteresis so border
  cells don't thrash; HLOD merged proxies beyond load range (10–20% tris far).
- Float32 precision: ~1 mm step at 8 km from origin, ~1–2 mm at 16 km,
  ~1 cm at 100 km → jitter. Fixes: floating origin/rebasing (shift by whole
  cells, double-precision world position, camera-relative rendering) or
  double-precision build (Godot `precision=double`; shaders stay 32-bit).
  A 1:200 continent (22 km) **needs** one of these; GTA V's ~12 km sheet is
  why Rockstar's origin sits mid-map.
- Navmesh/traffic/ped paths tile by cell with the same partition; a cell is
  loaded (drawn) before it is active (simulated).

### 5.5 Lawful own-copy GTA routes (reference only, no pirated/leaked downloads)

- Single-player mods on your own PC copy: tolerated, free, never GTA Online.
  Multiplayer modding only on Rockstar's licensed Creator Platform (FiveM/RedM).
  No cross-title asset combining (no GTA VI/IV/RDR assets into GTA V or vice
  versa), no uploading Rockstar models/textures/.rpf, no leaked material.
- Tools: **CodeWalker** (world viewer, .ymap/.ytyp editing, XML, Legacy↔Enhanced
  conversion), **Sollumz** (Blender import/export .ydr/.ydd/.yft/.ybn/.ytd/
  .ytyp/.ymap/.ycd, 1 unit = 1 m, no axis flip), **OpenIV** (Legacy RPF +
  `mods/` folder; not officially Enhanced). Work on copies in `mods/`, never
  original archives. Owner currently has no PC — this route is reference until
  hardware/route exists; nothing here requires it for So Real's own engine build.
- Animation interface note only (Cape owns inventory): GTA V clips live in
  **.ycd clip dictionaries**, played by dictionary+clip name with blend in/out
  speeds and flags (loop / freeze / upper-body / secondary-task). So Real
  equivalent: named clip library + blend flags on standard bone names (§2).

---

## 6. Ranked next steps (Fringe lane)

1. **Pilot template-wrap on one approved cast member** (Kiriko source outfit
   default stays untouched; work on a copy), 25K–50K tris, then rig + extreme-pose
   gate. Proof = zoomed deformation video, not a still. Free route first.
2. **Garment pilot:** one secondary piece (Kiriko top) through §3 end-to-end —
   clearance, weight transfer, thickness-pair check, zero-penetration gate in
   walk/dance. This unlocks every swappable outfit after it.
3. **Wire presets + validation script into repo** (§4 items 2–6) so the next
   character is a run, not a research project.
4. **Licence log** started before any generated cast asset is treated as shippable.
5. Hand §5 numbers to Cape; continent scale pick (1:200 vs 1:250 vs diorama-gap)
   is owner/Cape call — Fringe does not build it.

---

## 7. Sources

Retopology / rig / garment:
- https://topoly.studio/ai-retopology
- https://topoly.studio/guides/retopology-ai-models
- https://topoly.studio/guides/rig-ai-character
- https://www.meshy.ai/features/ai-retopology
- https://www.meshy.ai/tutorials/character-auto-rigging-workflow
- https://www.meshy.ai/compare/meshy-vs-tripo
- https://spellcast3d.com/?ref=makercrown
- https://github.com/igoraherne/spellcast3d?ref=toolcenter
- https://bestai3dmodeler.com/spellcast3d-review.html
- https://docs.mint.gg/guides/instant-meshes-and-quadremesher-automatic-quad-retopology-for-sculpts-guide
- https://supavoxel.com/guides/retopology
- https://thelatestinai.com/papers/2612.09587
- https://www.skillveris.com/blog/rigging-ai-generated-3d-characters
- https://github.com/yoslo59/TRELLIS-Studio/releases/tag/v3.23.0
- https://vibegamer.io/blog/ai-auto-rigging-3d-characters
- https://whiteoakstables.net/share/blender-clothing-skill.txt
- https://wiki.reallusion.com/Content_Dev:CC_Clothing_Rigging_Guidelines
- https://docs.primrose.games/docs/avatar/layered-clothing
- https://www.fab.com/listings/48230f16-4d3a-4446-a90c-ccc99607c7a5
- https://assethub.io/blog/ai-retopology

GTA scale / coordinates / lawful modding / animation format:
- https://leonidacomplete.com/gta-6-map-size-comparison
- https://gtasnaps.com/how-big-is-the-gta-6-map/
- https://gta6communitywiki.com/map/map-size
- https://gta6gameplay.org/guides/gta-5-map-guide/
- https://gamemapsize.com/
- https://fam-tools.com/guides/gta-5-map-coordinates
- https://gtamap.io/gta-5-interactive-map/
- https://www.zachsimms.com/3d/export/gta-v/
- https://5mcustoms.com/en/blog/fivem-modding-tools-openiv-codewalker-sollumz/
- https://risefps.com/en/blog/mods-do-gta-5-pc-e-fivem
- https://nolimit.host/blog/fivem/fivem-cross-title-asset-rules
- https://gtavillage.com/gta-5/tutorials/9354-animation-dictionary-ycd-files-guide-2026

Real geography / streaming / precision:
- https://allmaptools.com/distance/los-angeles-to-miami/
- https://www.travelmath.com/distance/from/Los+Angeles,+CA/to/Miami,+FL
- https://www.census.gov/geographies/reference-files/2010/geo/state-area.html
- https://brilliantmaps.com/size-comparison/california-vs-florida/
- https://coolconversion.com/latitude-longitude/
- https://www.strayspark.studio/blog/ue5-world-partition-deep-dive-streaming-hlod
- https://docs.godotengine.org/en/4.5/tutorials/physics/large_world_coordinates.html
- https://cartwheel.games/docs/api/stream

Signed: **Muse Fringe**
