# Universal Walk Leonida v17 - sky, clouds, buildings, ground, sidewalks, cars stay, pedestrians

Date: 2026-12-22 (render finished 2026-12-23 UTC)
Cut: universal-walk-leonida-v17.mp4, FULL 60 frames, native 1280x720, 12fps, 5.0s, idle to walk to idle.
sha256 c58e17a2f1a4594261d3207dde9ca569e4905c9130d71cc4c656ab5cee5c9fbf
Contact sheet frames 1/20/40/60 eye-checked: feminine idle, walk, walk, idle; cars visible in every checked frame; pedestrians behind the girls; clouds in sky; feet planted; Adri hair seated; Kiriko source outfit and tattoos on.

## What got upgraded on top of v16 (nothing removed)
- Sky and clouds: real Poly Haven CC0 partly-cloudy HDRI (kloofendal_48d_partly_cloudy_puresky 2k) wired as world environment, visible clouds plus sky reflections on car paint and glass. Exposure corrected after first still was too dark.
- Buildings: fresh Poly Haven CC0 2K full-PBR facade sets concrete_wall_008 and plastered_wall_04 added to blue plaster and brick, four real facade PBR sets across footprint buildings, weathering/grime variation so facades stop reading flat and procedural.
- Ground and sidewalks: fresh Poly Haven CC0 concrete_pavement_02 2K full PBR slab sidewalk; asphalt and concrete patchy grime/wear variation; storm-drain grates with slots in both gutters; red/white painted curb segments; yellow tactile warning strips at crosswalk; dark reflective oil stains in parking lanes. On top of v16 segmented curbs, wet gutters, expansion joints, worn crosswalk, asphalt patches, manholes, hydrant, trash cans, utility boxes, shutters, AC units.
- Cars stay in frame: traffic slowed and staggered, three moving CarConcept cars plus two parked, so upgraded cars never disappear from the cut. Clearcoat paint, dark reflective glass, chrome, matte tyres, wheel spin, suspension bob/pitch/roll, brake profile and brake-light flare kept.
- Pedestrians added, distinct repo cast, no clones: Dani in held swimsuit/knee-pad/shoulder-pad gear walking same-side sidewalk, Lilith dark winged walking same-side behind. Their own shipped walk/jog clips sampled from their own rigs, root movement at walking speed, facing equals velocity, feet on drawn sidewalk.
- Extra pulled props: Poly Haven CC0 potted plants, wooden crates, cardboard box. Barrel, traffic cone, dumpster, garbage bags, street sign pulls 404 and are not in scene. Island tree pre-baked to a light GLB after source decimation OOM-killed renders; three linked duplicates.

## Walks and gates
- Locked shipped KirikoWalk/AdriWalk exact on own rigs, v11 crossfade blending, frame 1 already in feminine stance.
- Floor sole clearance +4.0mm both girls on drawn surface. Hair gate root offset error 0.0mm. Self-collision positive at measured points (Kiriko +5.2mm, Adri +3.9mm final frames; +3.7/+7.8mm at t=2.5). Facing equals velocity, camera front hemisphere.
- Blend gate max joint delta 2.6deg Kiriko, 5.0deg Adri per frame at end, no snap.

## Honest material state
- Temporary city is Poly Haven CC0 plus Khronos CarConcept on real Leonida layout data. It is never claimed as GTA VI or Steam material.
- GTA VI readable own-copy folder is still not held; Xbox package is encrypted, saves hold layout/catalogue/schema only, no meshes/textures/clips. SixNG/OpenVI/vicerpf/gta6-explorer/openRAGE pipeline stays wired ready and replaces temporary pieces one by one when readable own-copy export exists. No pirated or leaked archive pulled.
- Steam owned-depot no-QR approve route landed earlier (so-real dfc18642); authenticated extraction of owned TEKKEN 7 / WWE 2K19/20/22 still owed through parent/live-browser saved-login route.

## Defects named plainly
- Render texture cap was trimmed under parallel-lane memory pressure (mixed 512/384/320 caps across frame ranges), so some textures read softer than their 2K sources and cap inconsistency may show across the cut.
- Lilith pedestrian body decimated hard under memory pressure; background/dark/winged, but low detail.
- Dani pedestrian source file was swept mid-render by another lane; restored from another held copy whose clip is Jog_Fwd_Loop, so late frames she jogs rather than walks.
- Background footprint buildings still slab forms with window-grid shader at distance; road smoother than GTA; 12fps; no voice.
- Render repeatedly OOM-killed and runtime-restarted; driver resumed from first missing frame each time, no chunk presented as full cut.

## Ranked next
1. Steam no-QR approve tap, extract owned TEKKEN 7/WWE environments, animations, textures into So Real slots.
2. More unique pedestrians and traffic variety, interiors/storefront depth, weather and day-night lighting.
3. Feminine idle/walk variants from pulled real animation targeted per body type into v11 crossfade.
4. Kiriko whole-topology self-collision zero penetration every frame, collision only, no lift.
5. GTA VI own-copy export the moment a readable folder exists, piece-by-piece replacement.
