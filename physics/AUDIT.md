# So Real — Physics Systems Audit (2026-12-15)

Scope searched: `~/workspace/xxxsl-cloth-physics`, `xxxsl-collision-physics`,
`xxxsl-hair-physics`, `xxxsl-physics-all`, `xxxsl-physics-inventory`,
`xxxsl-liquid-sim`, `xxxsl-liquid-sim-v2`, `xxxsl-self-collision`,
`m-endorphin*`, `endorphin`, `3d-show-*`, `goals/`, plus `~/memory/` and
`~/MEMORY.md` (text files: .md/.gd/.py/.json/.godot). Web check: Godot
SpringBoneSimulator3D, Jolt soft body, XPBD cloth, SPH fluid in Godot,
UniVRM spring bones, Wiggle 2. Four later web queries (Godot Jolt/SoftBody
limits, XPBD Godot addon, Molecular+/DAZ Importer, "Bone Physics / Gravity
Collider") failed on a local disk-quota tool error and were not retried;
those rows below rest on held records + the successful searches.

Plain verdict: **the show already holds a working Godot physics stack for
secondary motion, collision, cloth chains, hair, liquid-on-skin, ragdoll and
IK. What it does not hold is any Blender-side jiggle tool (Wiggle 2 / Bone
Physics / Gravity Collider / Molecular+), a true XPBD/SPH solver wired into
Godot, or a volumetric soft-body (squish) solver for skinned bodies.** The
missing pieces are all available as free open standards; none needs buying.

Note: `so-real-physics/godot-proof/shoot_physics.gd` already exists in this
folder (parallel lane, in progress at audit time: Jolt project, XPBD/verlet
cloth+hair+fluid captions, spring-damper secondary, two-bone IK). It is
noted here, not verified by this audit.

---

## 1. Named systems: held or missing

| System | Held? | Evidence / where |
|---|---|---|
| Wiggle 2 (Blender) | **NO** — zero hits in targeted dirs + memory | Web: original by shteeve3d; current free forks on Blender Extensions: "Wiggle Bones" (Blender 5.x refactor, GPL-3) and "Jiggle Physics" (verlet, squash/stretch). Mass-spring-damper per bone head/tail, mesh collision with friction/bounce/sticky, bakeable. Blender-side only — useful for pre-baking secondary motion into clips, not runtime. |
| Bone Physics / Gravity Collider | **NO** — zero hits under those names | No held addon, doc, or memory record. Closest held equivalents: Godot `SpringBoneSimulator3D` gravity + `SpringBoneCollisionSphere/Capsule/Plane3D` (see below), which cover the same job at runtime. |
| Molecular+ (Blender particles) | **NO** — zero hits | Not held, not in memory. Its job (particle-particle collision/viscosity) overlaps the liquid sim we already built; see Fluid row. |
| VRM spring bones / UniVRM | **PARTIAL — runtime equivalent held, format not held** | No UniVRM, no .vrm pipeline, no `VRMC_springBone` import/export in targeted dirs. But Godot's `SpringBoneSimulator3D` is itself a port of the VRM Consortium spring-bone logic (via V-Sekai godot-vrm), and our `physics_attach.gd` already drives shipped chains with it. Missing only: reading/writing the VRM 1.0 `VRMC_springBone` glTF extension (springs, per-joint stiffness/drag/gravity/radius, sphere/capsule colliders, collider groups) so presets travel inside the GLB instead of in code. |
| DAZ importer physics | **Importer held, physics NO** | Diffeomorphic DAZ Importer held as Blender bridge (memory 2026-12-10). It brings morphs/bones, not a physics solver. DAZ girls ship pectoral jiggle bones only; Genesis hair is head-weighted rigid (physics inventory, 51 GLBs surveyed). Physics must be attached in Godot — already the standing method. |
| Godot Jolt | **YES — proven live** | Jolt is the Godot project's physics engine, proven live 5/5 (commit cefdaef, memory 2026-12-08/09). `active_ragdoll` pilot on Jolt: 27 PASS / 0 FAIL, 15/15 physical bones, on Frieren/Katarin/Lucia Sk1p (3 of 13 load-verified girls). Only Roku ships a soft-body solver and it was deliberately not used (ND licence). |
| Liquid sim (ours) | **YES — built, staged, not spawn-wired** | `xxxsl-liquid-sim-v2`: substepped drops, gravity vs per-type viscous drag, surface-tension cohesion, volume-adding merges (19 in proof), wetness field + shader (52×24/leg), pooling/puddles, skinned stocking tear. Video proof exists. Gaps named in its report: pill-like drops in stills (no metaball surface), front-arc wetness only, not wired into hub/match. It is a surface/wetness sim, **not** SPH/PBF volumetric fluid. |
| M-Endorphin ragdoll / IK | **YES — deepest held system** | XPBD-style active-ragdoll solver (mass-weighted distance constraints, 4 substeps × 3 iterations @60 Hz), real kg segment masses (de Leva), momentum/KE/torque diagnostics, capsule contact with restitution + Coulomb friction (body–body e=0.15, µ=0.55; vs mat e=0.12, µ=0.85), gravity 9.81. Guide-IK: real WWE 2K26 guide data drives limbs (Spear 4, motion 938), hand IK into grab range is the named next step. Vendored: OpenDMS (MIT, wiring 9/20 end-to-end, 6 partial, 5 vendored-only), ReEndorphin (MIT), PhySim + PhoriaSandbox (GPL-3 — licence boundary if shipped). Rapier evaluated, not vendored (only a dependency declaration in OpenDMS). |

Also held and load-bearing, though not named in the ask:
`physics_attach.gd` (generic chain detector + one `SpringBoneSimulator3D`,
per-category presets, body collision spheres, branch-aware),
`collision_rig.gd` (CharacterBody capsule, per-bone Area3D capsules, poke
signals, ball contact), `self_collision.gd` (SkeletonModifier3D avoidance,
measured colliders, video-proven), `author_cloth_chains.py` (adds cloth bone
chains + blended weights to garments that ship none; Lilith gown pilot:
40 bones, hem displacement 0.13–0.18 units), Tekken/WWE hair chains on shelf
(Lili 76 swing joints, Xiaoyu 41, etc.), Endorphin Learning Edition +
ReEndorphin downloads in `~/workspace/endorphin/`.

Known broken/stale held code: `xxxsl-hair-physics/hair_spring.gd` and the
hair part of early `collision_rig.gd` use a non-existent
`SpringBoneSimulator3D.Setting` inner class and will not parse on Godot 4.7 —
`physics_attach.gd` supersedes them. Scaled `Skeleton3D` silently disables
spring sim: spawn at scale 1, normalize size in the GLB.

---

## 2. Per-system held / missing / wire-plan

### Jiggle (breast/glute/belly secondary)
- **Held:** shipped jiggle bones on most girls (pectoral/breast/glute/belly
  sets surveyed); SpringBone drive on pectorals in `collision_rig.gd`
  (stiffness 2.5, drag 0.45, gravity 0.35); poke → spring pulse.
  PhysicalBone3D cone-joint route tried and **rejected** for jiggle (bones
  fall, drag chest verts) — reserved for ragdoll/hit reaction.
- **Missing:** per-girl preset tuning by body mass/size; glute/belly chains
  driven everywhere (only pectorals wired in the pilot); Wiggle-2-style
  squash-and-stretch + mesh-collision friction/bounce if pre-baking in Blender.
- **Wire:** one `PhysicsAttach.attach()` call per skeleton at spawn with a
  per-girl preset table (mass-scaled stiffness/drag/gravity). Never
  double-drive a bone with both spring and PhysicalBone.

### Soft body (volumetric deformable)
- **Held:** Godot `SoftBody3D` available in-engine, used only as the named
  route for unskinned props (flags/banners). No skinned soft-body solver.
  Jolt itself has an XPBD soft-body system (edge/bend/volume/LRA/skinned
  constraints, per-vertex collision, friction/restitution) — but Godot's
  Jolt integration does not expose soft bodies to GDScript.
- **Missing:** true soft-body for flesh/props in Godot. Options, all free:
  (a) GDExtension wrapping Jolt soft bodies directly; (b) XPBD cloth/soft
  addon (see Cloth); (c) keep commercial-standard fake: morphs + springs
  (what WWE/UE actually ship for skinned bodies).
- **Wire:** props first (SoftBody3D flags/curtains/cushions in set), flesh
  stays morph+spring unless a hero close-up demands (a).

### Squish (contact deformation / indent)
- **Held:** morph-dial squish + spring jiggle on poke; belly morph proven in
  self-collision video; intentional contact disables avoidance and drives
  squish instead (commercial split).
- **Missing:** local indent morph per girl (current dial is global belly);
  contact-area-driven squish depth (penetration → morph weight curve).
- **Wire:** poke/grab signal already carries impulse; map impulse +
  penetration depth to local morph weight with attack/release smoothing,
  same pattern as `self_collision.gd`.

### Gravity / momentum
- **Held:** real gravity everywhere it counts: Jolt rigid bodies, CharacterBody
  floor snap, spring-bone per-joint gravity, liquid drop gravity vs drag,
  M-Endorphin full momentum/KE/angular-momentum/torque accounting in real units.
- **Missing:** a single shared "world forces" profile for the show (gravity
  scale, wind) feeding springs + cloth + liquid + rigid bodies together;
  momentum transfer from rigid props into spring chains (a thrown prop
  brushing hair/cloth currently does nothing).
- **Wire:** one forces resource read by PhysicsAttach presets, liquid sim and
  RigidBody gravity scale; prop-vs-chain via spring collision spheres parented
  to moving props.

### Cloth
- **Held:** bone-chain cloth (industry standard for skinned garments):
  shipped chains (Katarin skirt 22, Lilith veil/loincloth/wings/tail) +
  authored chains where missing (`author_cloth_chains.py`, Lilith gown).
  Tight garments correctly body-weighted, no sim.
- **Missing:** true XPBD vertex cloth (stretch/shear/bend constraints,
  self-collision, two-way coupling) for hero loose garments, capes, curtains,
  bedding. Jolt soft bodies do exactly this but aren't exposed in Godot;
  free Godot XPBD/GPU cloth addons exist at prototype maturity (e.g. cascade
  in light-system: XPBD cloth + SPH + fracture GDExtension, prototype status).
- **Wire:** keep bone-chain cloth as default for every girl (cheap, proven);
  XPBD only for set pieces and hero garments, pinned at waist/shoulder seam,
  skinned back-stop against body capsules.

### Hair
- **Held:** Tekken swing chains (9 files parsed, Lili 76 joints) + WWE 2K
  bone-chained hair; SpringBone wiring with head/torso collision; hair
  channel-detach bug found and fixed (`fix_duplicate_skeleton_channels.py`).
- **Missing:** Genesis/DAZ girls ship rigid head-weighted hair — no chains,
  no flow, until a chained hairstyle is fitted or hair bones authored at
  import (same script pattern as cloth). Per-hair-length preset tuning owed.
  Strand-level sim (guide curves + XPBD) not held and not needed at show scale.
- **Wire:** fit chained hair pieces per girl (own pack hair first, per
  standing rule), PhysicsAttach hair preset, floor plane collision so long
  hair rests instead of phasing.

### Fluid
- **Held:** liquid-on-skin sim v2 (drops, merges, wetness field/shader,
  pooling, tear) — better than the paid reference for its shot type.
- **Missing:** volumetric fluid (pouring, splashing, filling): no SPH/PBF
  solver held. Free routes found: Godot Asset Library "3D SPH Fluid
  Simulation" (MIT, Godot 4.6), godot-rapier-physics with Salva SPH
  (Fluid3D nodes, viscosity/surface tension — but swaps the physics engine
  away from Jolt), GPU PBF addon (paid, $29.99 — not needed). Molecular+
  would only serve Blender-side bakes.
- **Wire:** keep v2 for on-body liquid (its wetness field is the valuable
  part); add SPH only for pour/splash set pieces, feeding the same wetness
  field where particles land on skin.

### Collision
- **Held:** three layers, all proven: CharacterBody capsule (world/other
  characters, measured 0.651 m contact gap, no interpenetration), per-bone
  Area3D capsules (self/prop/poke sensing), spring-bone collision
  spheres/capsules/plane (chains rest on body and floor). Self-collision
  avoidance modifier (hands clear hips: +7.0 cm penetration → −1.0 cm clear).
- **Missing:** per-girl capsule tuning from fit profiles (pilot capsules sit
  inside wide hips); forearm/elbow correction axis for cross-body reaches;
  cloth-vs-cloth and hair-vs-hair collision (spring bones don't collide with
  each other); mesh-accurate collision (commercial games don't do this either).
- **Wire:** generate capsule set from each girl's measured flesh extents at
  import (fit-profile data already exists); modifier order at spawn:
  self-collision → reach IK → springs.

### Friction / restitution
- **Held:** real values in M-Endorphin contact (e=0.15/µ=0.55 body–body,
  e=0.12/µ=0.85 vs mat); Jolt PhysicsMaterial bounce/friction available for
  every RigidBody in Godot; liquid stick-slip per type.
- **Missing:** a show-wide material table (skin, fabric, mat, floor, prop)
  so every contact pair uses consistent µ/e instead of per-scene guesses;
  spring-bone collision has no friction/bounce at all (push-out only, per
  VRM spec) — chains slide frictionlessly over the body.
- **Wire:** material table as one resource; fake chain friction with higher
  drag + radius while in contact if sliding reads wrong on camera.

### Ragdoll
- **Held:** Jolt `active_ragdoll` on 3 girls (15/15 physical bones, 27/0);
  M-Endorphin active ragdoll with guide tracking, balance, reactions;
  OpenDMS/ReEndorphin vendored; Endorphin itself downloaded.
- **Missing:** ragdoll wired on the remaining load-verified girls and on the
  So Real cast specifically; get-up/recovery transitions; partial-ragdoll
  blend for hit reactions in show scenes (full ragdoll is for falls).
- **Wire:** PhysicalBoneSimulator3D per cast member with authored joint
  limits, influence ramped by impact impulse (UE physical-animation pattern);
  M-Endorphin solver stays the combat/wrestling authority, Jolt ragdoll is
  the show-scene one — do not merge the two solvers.

### IK
- **Held:** Godot TwoBoneIK/CCDIK used in proofs (hand-to-ball surface
  contact, hand-to-belly poke); M-Endorphin guide-IK from real 2K26 data
  (per-move IK identity is core law); look-at, eyelid/jaw alive layer in
  3d-show-alive.
- **Missing:** full-body IK (foot planting on uneven set, hand-on-prop
  constraints during dialogue), FABRIK/CCD chain IK for tails/wings/props,
  hand IK into grab range in OpenDMS wiring (named next step there).
- **Wire:** SkeletonModifier3D stack per character: self-collision → IK
  (feet, hands, look-at) → springs last, so secondary motion reacts to the
  final pose.

### Muscle / fat secondary motion
- **Held:** the bones (pectoral, belly jiggle, spine swing controls on
  Lucia), morph dials, spring drive. Eirie scope already orders
  mass-scaled soft-body work for her heavy body.
- **Missing:** mass/fat-parameterized presets (stiffness/drag/gravity scaled
  by per-region mass, so heavier bodies lag and overshoot more); muscle
  flex morphs driven by joint angle/load; fat-fold collision (belly/thigh
  contact creasing).
- **Wire:** per-girl, per-region mass table feeding the same preset system
  as Jiggle; flex morph weight = f(joint angle) curves authored per girl.

---

## 3. Missing top open standards, ranked by value to the show

1. **VRM 1.0 `VRMC_springBone` preset interchange** — free spec, Godot
   runtime already speaks the same math. Store each girl's chains/colliders/
   presets in her GLB; kills per-scene code presets. Highest value, lowest cost.
2. **XPBD cloth/soft-body in Godot** (Jolt soft bodies via GDExtension, or a
   maintained XPBD addon) — unlocks hero cloth, curtains, bedding, squishy
   props with real stretch/shear/bend + self-collision. Prototype-maturity
   addons exist; budget a proof lane before committing.
3. **SPH/PBF fluid addon (MIT Asset Library SPH)** — pour/splash/fill shots;
   keep our wetness field for on-skin. Avoid engine-swap routes (Rapier+Salva)
   unless Jolt is ever dropped show-wide.
4. **Wiggle Bones / Jiggle Physics (Blender Extensions, free)** — only if a
   shot needs baked secondary motion in Blender (close-up jiggle with mesh
   collision friction/bounce, squash/stretch). Runtime stays Godot springs.
5. **Molecular+** — skip unless Blender particle bakes are needed; our liquid
   sim + SPH route cover the show's fluid shots. Bone Physics / Gravity
   Collider: nothing held under those names and no gap they would fill that
   SpringBone gravity + colliders don't already cover.

## 4. Wire plan (one stack, every cast member, at spawn)

1. Normalize scale in GLB (never scale Skeleton3D — kills springs).
2. `PhysicsAttach.attach()` — all shipped/authored chains (hair, cloth,
   wings, tail, jiggle) with per-girl mass-scaled presets + body/floor
   collision. Author chains first where a garment/hair ships none.
3. `CollisionRig` — CharacterBody + per-bone capsules from fit profile.
4. Modifier order: self-collision avoidance → IK (feet/hands/look-at) →
   springs. Ragdoll (PhysicalBone) influence 0 until impact.
5. Liquid v2 wetness field bound per girl; SPH emitter only in fluid shots.
6. Shared forces + material (µ/e) tables read by all of the above.
7. Proof per girl is video, by eye: idle sway/settle, walk, poke, fall,
   hair/cloth floor rest — no stills for movement claims.

## Sources (web, checked 2026-12-15)

- Godot SpringBone collision docs: https://docs.godotengine.org/en/4.4/classes/class_springbonecollision3d.html
- SpringBoneSimulator3D origin (VRM port): https://github.com/godotengine/godot/pull/101409
- Jolt soft body (XPBD) overview: https://deepwiki.com/jrouwe/JoltPhysics/3.2-soft-body-system
- Godot SPH / Rapier+Salva fluids: https://deepwiki.com/appsinacup/godot-rapier-physics
- VRM spring bone spec: https://nanowater.github.io/vrm-specification-ko/en/specification/VRMC_springBone-1.0/
- Wiggle Bones (Blender Extensions): https://extensions.blender.org/add-ons/wiggle-bones/
- Jiggle Physics (Blender Extensions): https://extensions.blender.org/add-ons/jiggle-physics/
