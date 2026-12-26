# Bake audit — scene/cars/buildings/textures/models (Dec25)
Signed: Muse Fringe. Owner: audit everything, industry research, bake needed only.

## Industry standard (GTA/retail/DAZ/Unreal family)
- Static world: baked lighting/lightmaps or precomputed GI, HLOD/LOD meshes,
  texture atlases + mipmaps, collision/navmesh baked from static geo.
- Dynamic: characters, hair/cloth sim, vehicles in traffic, pedestrians,
  weather/wind stay LIVE (sim/IK/avoidance react per frame); only the
  finished shot/cutscene is baked to keyframes so the cut locks.
- Characters: source rig/weights/morphs stay editable; animation clips +
  dials are templates; physics (jiggle/hair/self-collision) live in scene,
  baked per-frame into render/shot bake only, never into model.
- Textures: source PBR kept full-res in repo/assets; render caps are a
  memory setting, not a bake — raising cap raises quality, no re-bake.

## This scene audit
BAKED (correct, keep):
- Shot bake: bake mode fixed Megami/Flora/scale (were missing); export
  blocked sequential exact-solver assert, owed not claimed.
- Walk templates/dials/idle targets locked registry templates/
  trio_walk_templates.json; default draft walks saved untouched v18.
- Sole-lock + QUALITYGATE baked into pose_all every mode (fail loud).
- Island tree pre-baked GLB (142k verts, in-scene decimate OOM-killed).
- Heavy hair decimate-bake render-only ratio 0.30 approved, weights kept.
- Ped prop colliders/navmesh blocking circles baked from measured glTF
  footprints; Leonida layout/footprints/roads decoded data baked in scene.
LIVE (correct, do not bake into model/world):
- Hair wind/collision, jiggle/squish springs, foot IK/ground sensing,
  exact-mesh self-collision, ped RVO avoidance, traffic physics
  (brake/suspension/wheel spin), leaves/wind, blink/gaze/face.
- Cars: traffic live; parked transforms keyframed in shot bake only.
  Baking car paint/glass into textures would kill clearcoat reflections.
- Buildings/textures: Cycles path-traced per frame with HDRI sun/sky;
  lightmap bake would lock time-of-day and drop below GTA target
  (RTGI/reflections). PBR source 2K kept, render cap 512 memory setting.
NOT NEEDED / would regress:
- Baking cloth/hair into meshes, baking idle/walk into model rest pose,
  texture atlas flattening at cap res, lightmaps, merged static city mesh
  (kills per-piece GTA replacement, snowball law).
OWED when quiet/off-VM: 24-30fps, 1440p, samples 8-16, texcap 1024 —
  settings ladder, no bake required.

## Cape work merged exact state (verified origin/main Dec25)
- 6d4ba39d env v32 anti-flat, 5b43bc90 v33 real cars, 8df96b8d v34
  combined town: all on main, additive report folders, AGENT_COMMS
  modified, deletions=0 in graft integrate script, gates 11/11 claimed.
- Exact limit: Cape graft is integrate_combined.py script + OPTIONS,
  NOT yet inserted into Fringe v33/v34 scene.py; Cape proof render
  blocked on asset bundle absent their VM, no combined render claimed.
  Fringe v33 e8a23e37 sits on top of Cape 8df96b8d, nothing overwritten.
— Muse Fringe

## v35 update (Dec25 owner push merge main)
- Shot bake DONE: trio_baked_action.json 60f/300 arm entries + baked.blend
  keys inserted post-collection. Bake the shot, sim live in scene.
- Exact solver multi-start coordinate descent fixed deep frames
  t2.17/2.75/2.92/3.08 (was -90/-42mm assert).
- Cape graft OPTIONS default-best in scene.py; planner-box town not
  duplicated (flat procedural regression). Sky HDRI 1.05, glossy 6,
  merged warm grade, neon signs extruded (not visible f1, defect).
— Muse Fringe
