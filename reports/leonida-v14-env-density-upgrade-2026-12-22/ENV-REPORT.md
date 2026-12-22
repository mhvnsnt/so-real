# Universal walk Leonida v14 — environment density + full-length env cut (2026-12-21)

## Lanes
1. Full-length cut: v14 environment cut is 60 frames, 5.0s, 12fps, native
   1280x720 (ffprobe nb_read_frames=60), matching v12 full standard.
   Character full cut BLOCKED, evidence below — not claimed done.
2. v13 verification: contact sheet eye-checked (1280x720): characters
   walk facing camera, feet planted, hair seated; defects confirmed —
   flat pale ground (PBR detail not reading), covered cars only,
   NO visible traffic (matches v13 report), sparse buildings, flat
   horizon. Blend code in v12 scene.py verified present: quintic
   smootherstep crossfade, quaternion hemisphere shortest-path,
   finger delta cap 28deg/frame, FLOORGATE/HAIRGATE/SELFCOLL/BLENDGATE
   prints. Character gates cannot re-run without assets (below).
3. Environment density pass DONE in-engine (Blender 4.2.9, env_scene.py,
   standalone procedural, no external assets): 20 buildings with
   storefront glass + window grids + roofs, 34 procedural palms
   (fixes v13 OOM tree defect), lamps, benches, planters/shrubs,
   barriers, crosswalk, lane paint, grass/asphalt/concrete procedural
   noise+bump materials, 2 covered + 4 uncovered parked cars, and
   3 moving traffic cars IN FRAME with suspension bob (fixes v13
   traffic-invisible defect).

## Gates (gates.py on rendered frames)
FRAMECOUNT_60 PASS; NATIVE_HD_1280x720 PASS; MOTION_EVERY_FRAME PASS
(min frame diff 13.194); TRAFFIC_VISIBLE PASS (red traffic px max 2010).
Encode: hqdn3d + libx264 CRF27, 8.2MB,
sha256 6ceccef4e998dbc027cdb78c93a6a00c7050f16ac8f4a4d0a216956f1653674d.
Contact sheet frames 1/20/40/60 eye-checked: density, palms, traffic
visible in motion, no burn-in labels.

## Blocker plain (character lanes)
v13 folder in repo has NO scene.py; v12 scene.py depends on assets not
in repo and not on this VM / Drive (searched): leonida.npz, lines.json,
Kiriko/Adri GLBs, kiriko_action.json, adri_action.json, Poly Haven
texture sets (paths ~/workspace/so-real-leonida/work,
~/workspace/universal-walk-leonida-v12/work, ~/workspace/3d-show-casting
all absent). Large .b64 encodes exceed connector read limit and raw
download 404s unauthenticated. Eevee/Workbench headless fail (libEGL
missing, measured); Cycles CPU 1 sample used for env proof — grain is
a named defect, OIDN/higher samples owed on free GPU (Colab/Oracle)
once character assets are restored to repo. Next: land character
assets + v13 scene.py into repo (push-everything law), then re-render
frames 31-60 character cut at v13 settings and re-run character gates.
