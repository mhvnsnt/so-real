# Universal Walk Leonida v20 - foot planting, ground sensing, foot IK

Date: 2026-12-23. Owner order 14:37 CST: walks better; get foot planting
to the ground, foot IK and ground sensing perfect like GTA 6 / all GTA
games straight from code/source; get everything from GTA 6, GTA 5, FiveM,
Open GTA 6 / OpenVI; tell when got it all; hook it all up to the clips.

## Got it - plain state (full sources in FOOT_IK_SOURCES.md)
GOT and USED: GTA V/FiveM ground-sensing native GET_GROUND_Z_FOR_3D_COORD,
GTA V ped IK bones IK_L_Foot 0xFEDD / IK_R_Foot 0x8AAE (+ SKEL foot, knee
helpers), vehiclelayouts IKSettings foot target pinning, ped probe
slope/stairs flag PRF_UseProbeSlopeStairsDetection=247, GTA V-style
analytical 2-bone foot-IK + slope ankle alignment (community replication),
Euphoria/RAGE layering (physics reactions on top of locomotion clips),
Ubisoft GDC16 predictive foot locking / ground path method.
HELD tools: OpenVI/SixNG/gta6-explorer/openRAGE/vicerpf
(~/workspace/gta6-source-pull-dec20/tools), FiveM stack, GTA V pull.
NOT held: readable GTA VI own-copy install folder (.rpf); Xbox package
encrypted, saves = layout/catalogue/schema only, so GTA VI clips/collision
cannot be exported yet. Pipeline wired ready for own-copy export; exports
local-only, labelled by source, replace temporary material piece by piece.
No pirated/leaked archives pulled. Nothing in scene claimed GTA VI/Steam.

## Root cause found (why feet were not planted GTA-style)
Before v20 the whole ground system was: roots placed at data surface
(2.35m), then a penetration clamp lifted the WHOLE root ~175mm to the
drawn sidewalk (2.51m) so the lowest sole vertex sat +4mm. No per-foot
sensing, no contact detection, no foot lock, no leg IK, no slope
alignment, slide never measured. First v20 attempt sensed before the
clamp and read every foot buried ~150mm; foot layer now runs after clamp.

## Hooked to the clips (scene.py, FOOTIK=0 reproduces v19)
Shipped KirikoWalk/AdriWalk exact (default draft walks untouched) ->
feminine arm layer (v18/v19) -> NEW per-frame foot layer:
1. Sense heel/toe/lateral ground + slope via BVH raycast vs drawn
   sidewalk/road/curb mesh (GetGroundZFor3dCoord analog).
2. Contact weight from ankle height above sensed planted height +
   vertical velocity (toe-off release); idle stance planted too.
3. Planted foot world-XY lock (anti-slide); analytic two-bone leg IK to
   lock target, forward knee pole (IK_L_Foot/IK_R_Foot target analog).
4. Ankle pitch/roll aligned to sensed slope while planted.
5. Swing predictive probe 0.28m ahead of toe: curb/step lift pre-contact.
6. Root penetration clamp remains as safety last.
Ankle clearance measured per girl: Kiriko 102mm, Adri 132mm.

## Measured A/B (cruise samples, measure mode)
Cruise measure (28 samples/girl-foot, 0.09s apart, FOOTIK A/B same scene):
- Kiriko planted slide mean 18.8 -> 1.6 mm/sample, max 63.4 -> 6.6.
- Adri planted slide mean 23.4 -> 10.1 mm/sample, max 156.9 -> 119.5
  (spike at lock release; Adri clip/root stride mismatch larger, cycle
  1.45->1.32 test only 10.1->9.4 and changed cadence, not adopted).
- IK correction capped 140mm (uncapped reached 304/693mm = stale lock
  dragging foot; lock now also releases on age>0.75s or dist>0.38m).
- Render log frames 1-50: planted slide mean Kiriko 7.2 / Adri 5.0
  mm/frame at 12fps incl blend transitions; FLOORGATE sole +4.0mm every
  frame both girls; HAIRGATE 0.0mm; self-collision min +2.4/+2.1mm
  measure; cadence individual 111 vs 103 spm; arm swing 460/379mm
  measure-fast (calib repeats excluded); slope pitch sensed 0-1.4deg.
- Sole-clearance estimate from toe bone reads negative on Adri toe-off
  (toe tail below sole plane); authoritative mesh FLOORGATE is +4.0mm.

## Cut
universal-walk-leonida-v20-chunk50.mp4 - CHUNK 50 of 60 frames (NOT full
cut), native 1280x720, 12fps, 4.17s, idle -> blend -> walk -> blend-out
start, sha256 13b6d18539082f69225b417efde45fc87f53725597eecf91f07deffb9040db47.
Frames 51-60 owed: final chunk OOM/service-restart killed twice, then
parallel-lane memory fell to ~200MB available; resumable
work/render_driver.sh (memory-wait, resumes frame 51) + frames 1-50 kept
locally, NOT swept. Contact sheet f1/20/40/50 + foot closeup f20/28/36/44
eye-checked: planted feet flat with contact shadows, swing feet clear,
Adri hair seated, Kiriko source outfit/tattoos, cars/pedestrians/tree/
cloudy HDRI kept, nothing removed from v19.

## Defects plain
Chunk 50/60 not full cut (above); Adri planted slide worse than Kiriko
(mean 10.1mm/sample cruise, release spikes, toe-pointed plant frames
e.g. f30/f40); IK correction saturates 140mm cap on some stance frames
(clip/root stride mismatch); foot lock state resets at render chunk
boundaries (recapture, small); slope in scene is near-flat (0-1.4deg) so
slope alignment/predictive curb probe are wired and gated but not yet
proven on stairs/curb step-up; pedestrians Dani/Lilith do not have foot
layer yet; temporary CC0/CC-BY city never claimed GTA/Steam; texture cap
384 city / 512 girls; 12fps; no voice.

## Ranked next
1. Owner verdict on foot planting / arm layer.
2. Steam no-QR approve tap -> owned TEKKEN 7/WWE extraction replaces
   temporary city piece by piece.
3. GTA VI own-copy export the moment a readable folder exists (SixNG/
   OpenVI): female walk/idle clips, collision/navmesh ground sensing,
   cars/buildings/textures into the same slots.
4. Pond/Megami/Eirie on locked standard with same foot layer fitted
   per body; pedestrians Dani/Lilith get foot layer too.
5. Kiriko whole-topology self-collision zero penetration; voice layer;
   higher-sample render off-VM.
