# Universal walk Leonida v15 — environment textured, car shaders/reflection/physics (2026-12-22)

Owner Dec 22 09:54 CST: environment still flat/untextured, cars need
material shaders/reflection/physics from GTA/top-level, everything
improved quality/upgraded. v15 on locked v14 standard (shipped
KirikoWalk/AdriWalk exact, idle->blend->walk->blend->idle, hair/floor/
self-collision gates). Temporary lawful city labelled temporary, never
claimed GTA/Steam; replaced piece by piece on own-copy export.

## Root causes of flat look (measured in v14 scene)
1. Render starved reflections: glossy_bounces=1, blur_glossy=1.2,
   sample_clamp_indirect=2.5 — car paint/glass had almost nothing to
   reflect and what existed was smeared.
2. Car paint Graphite/Pearl shipped Coat Weight 0 (dull), glass shipped
   white opaque (alpha 1, base white) — windows read flat white/grey.
3. Footprint buildings: vertex tint 0.74+0.26c washed pastel, plaster/
   brick PBR but NO windows — flat slabs filling background.
4. Sidewalk brushed concrete diffuse-read flat; asphalt tint/roughness
   washed pale; sky/sun/exposure washed colour (AgX desaturation, no
   compositor grade).
5. Traffic physics was constant speed + 6mm bob only; wheels did not
   spin, no brake/accel, no body pitch/roll, brake lights static.
6. No trees in frame (held tree bin swept; earlier attempts OOM).

## Upgrades v15
- Lighting/reflection: sun elevation 52->38deg warm (1,.92,.82) energy
  4.8 angle 0.9deg sharp shadows; sky strength 0.62->0.85 reflection/GI
  source; exposure -0.55->-1.15; glossy bounces 1->4, diffuse 3, max 4,
  blur_glossy 1.2->0.15, clamp_indirect 2.5->10; compositor grade
  (Blender 5.3 compositing node group) saturation 1.28 + warm gain.
- Car shaders (Khronos CarConcept CC BY): paint metallic 0.85 rough
  0.34 + clearcoat 1.0/coat-rough 0.05 all colours; glass dark tinted
  (0.008,0.016,0.028) rough 0.06 coat 1 specular 1 reflective; mirror
  rough 0.03; Rim2 chrome rough 0.12, Rim1 dark metallic; tyres matte
  rough 0.93; trim rough 0.5; headlight emission 6.
- Vehicle physics: speed profile cruise -> brake to 68% (t2.2-3.2) ->
  accel back (3.8-4.8), distance integrated from velocity; wheel spin
  angle = distance/0.36m on all 4 wheel empties per moving car;
  suspension two-frequency bob + pitch from acceleration (brake dive/
  accel squat, clamped 0.02 rad) + roll; per-car brake-light material
  copies flare emission 2->11 under braking. CARPHYS gate printed
  vel/acc/brake/wheel_deg every frame.
- Buildings: saturated tint 0.40+0.52c; window-grid shader on plaster/
  brick footprint facades (2.8m bay x 3.0m floor UV cells, dark
  reflective glass rough 0.07 in cells, centre mullion, ~12% warm lit
  windows by cell hash); storefront band dark reflective glass coat 1
  rough-scale 0.20; extra across-street facade-kit span (root5 s=-13
  perp -11) continuing background street wall with real door/window
  geometry.
- Ground: sidewalk paving-slab full 2K PBR (diffuse+normal+rough+AO)
  tint 0.52 normal 1.35 — slab joints read; asphalt tint 0.24
  rough-scale 0.52 specular 0.85 coat 0.4 wet-look sheen; grass/roof/
  curb darkened; lane paint roughness 0.6.
- Trees: Poly Haven island_tree_01 1k CC0 pulled fresh via API
  (gltf+bin+9 textures), x4 sidewalk/across-street, 1.3M-vert scan
  decimated ratio 0.03 and baked evaluated mesh (modifier re-eval per
  frame was the OOM cause).
- Render: native 1280x720, Cycles samples 4 adaptive athr 0.08 OIDN,
  TEXCAP 1024 (v14: samples 3 athr 0.10 texcap 768).

## Gates
- FLOORGATE sole +4.0mm drawn surface, HAIRGATE 0.0mm, SELFCOLL min
  positive both, facing==velocity, camera front hemisphere.
- CARWHEELS 4 wheel empties + brake material registered per moving car.

## Defects plain
- Temporary CC0/CC-BY city, never GTA/Steam material; window grid is a
  shader on footprint slabs (facade-kit spans are real geometry);
  road wet sheen reads light grey under sky reflection; sky pale at
  horizon; left foreground footprint wall close/flat; 12fps; no voice;
  texture cap 1024 below 2K source (render memory).

## Landed chunk + full cut owed
- First landed cut is a 23-frame native HD chunk (1280x720, 12fps,
  1.92s, sha256 4d8c6f95...) eye-checked f1/f19, landed under shared-CPU
  load (~115s/frame at load 10.9). Full 60-frame cut owed, resumable
  work/render_driver.sh, supersedes chunk in same report path.
- Superseding chunk: 36-frame native HD (1280x720, 12fps, 3.0s,
  sha256 d1da87cc...) eye-checked f1/f19/f34, brake physics verified
  CARPHYS lane1 vel 5.6->3.91 brake 0.94 at t3.0, wheel spin advancing.
  VM restart killed first driver at frame 34; resumed 35-60.
  Full 60-frame cut still owed under load 10-13, resumable driver,
  frames kept in work/frames (in-progress, not swept).
- FULL CUT DONE: 60 frames native 1280x720 12fps 5.0s sha256
  39f11366..., eye-checked f1/f19/f40/f60 idle->walk->idle, feet
  planted, hair seated, car reflections, brake/accel profile complete
  (vel back to 5.6 cruise t4.92). Frames 45-60 rendered reduced-memory
  settings (threads1 texcap512 samples3) after OOM kills/VM restarts;
  slight texture-cap drop in final segment named. Supersedes chunks.
