# Leonida v23 Dani background fix proof (2026-12-23)

## What was broken
Owner: Dani in the background was broken. Root cause: the pedestrian
decimate ratio 0.12 crushed Dani's body from ~25k verts to ~3k, and she
was wearing knee/shoulder pads that read as broken chunks at distance.

## Fix (work/scene.py)
- Dani `decimate_ratio=0`: full body/hair mesh, no decimation.
- `drop_gear=('knee_pad','shoulder_pad')`: bikini gear only
  (log: `PED gear fitted Dani ['dani_bikini_bottom', 'dani_bikini_top']`).
- Sidewalk lane: perp 9.6, s0 -7.5, phase 0.25, scale 1.0, height 1.73m,
  Walk_Loop clip frames 0.0-16.0, 69 bones curved.
- Output path fixed to v23. v21 approved arm positioning kept untouched;
  grain banned (no grain settings anywhere).

## Quality vs v20 floor
Rendered 1280x720, SAMPLES=12, ATHR=0.05, BOUNCES=4, OIDN DENOISE=1,
TEXCAP=512, GIRL_CAP=768, PED_CAP=768, CRF 16.
v20 floor was 720p / SAMPLES 1 / tex 384 / ped 256. v23 is above the
floor on samples, adaptive threshold, bounces, denoise and every
texture cap. Quality was never dropped during the render fight; only
chunk size and memory-wait changed (see below).

## Proof segment
12 contiguous frames f37-f48 at 12fps = 1.0s, 1280x720
(`universal-walk-leonida-v23-dani-fix12.mp4`, ffprobe: 12 frames read).
Full 24f (f37-60) was not feasible this session: repeated OOM kills
under parallel render lanes, plus two service restarts that killed the
driver mid-chunk. The driver is resumable and quality-locked; f49-60
can be rendered later with the same settings. Because the segment ends
at f48, the v21 approved relaxed-idle end pose (f60) is not in this
segment and is not re-proven here.

Render-driver adjustments made (chunk/memory-wait only, never quality):
memory-wait raised, then serialized to start only when no other
Blender was running, then threshold lowered to use memory lulls after
the restarts (driver retries on OOM; saved frames are kept).

## Gates (work/anim.log)
- `PED Dani clip Walk_Loop frames 0.0 16.0 height_m 1.73 scale 1.0 bones_curved 69`
- `PEDGATE Dani t 4.0 s -2.9 perp 9.6 surf 2.491 frame 8.6` (sidewalk lane, grounded surface)
- Foreground foot-IK at t 4.0: kiriko slide 0.6/0.4 mm/frame,
  adri slide 0.0/0.1 mm/frame.

## Eye-check (contact-sheet.jpg f37/f41/f45/f48, dani-closeup-f48.jpg)
Dani background-left in red bikini, whole clean body, arms and legs
intact and walking, no pads, no crushed mesh, no grain. Foreground
Kiriko/Adri walk clean toward camera, cars/street intact.

## Defects, plain
- Segment is 12 frames / 1 second, not the full 24. f49-60 still owed.
- Dani is small in frame (background lane by design); her face is in
  shadow and not readable at this distance.
- A red hydrant prop overlaps Dani's leg in the f48 closeup crop
  (prop in front of her, not a body defect).
- Pre-existing foreground gates, not Dani: SELFCOLL kiriko
  min_clear_mm -44.3 at t 4.0 (hand/body clearance negative), adri
  sole_clear_mm about -28 (sole below drawn surface). Named, not fixed
  in this lane, not hidden.

## Files
- universal-walk-leonida-v23-dani-fix12.mp4
  sha256 4870e476523555f6e27821b7385048e9c08df92818aed468e32f00fc9373d169
- contact-sheet.jpg
  sha256 191f75fc54d82b80cdf237376a64bcd062508a8b71d33692adbf6cda53e16ede
- dani-closeup-f48.jpg
  sha256 ba04c858204b3f105d4f5170d60e3c89a8a21c6768b33d02449e207634375a61

Next, ranked: (1) render f49-60 same settings when memory is free and
re-encode 24f including the approved relaxed idle; (2) foreground
kiriko self-collision / adri sole-clearance fix lane; (3) closer Dani
camera pass if owner wants her readable, not just clean.

Muse Fringe
