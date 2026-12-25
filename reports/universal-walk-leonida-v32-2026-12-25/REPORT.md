# Universal Walk Leonida v32 — FULL 60-frame trio, Megami Flora + A2 Roses & Bows

Signed: Muse Fringe. Date: 2026-12-25.

## Why the videos kept getting shorter (owner question, 2026-12-24 20:42 CST)
Plain answer: parallel lanes saturated the VM's RAM/CPU. Blender was repeatedly
OOM-killed during scene build/render (RSS ~3.0-3.8 GB; available memory fell to
175-600 MB while other lanes ran). Instead of waiting for a quiet window and
finishing 60 frames, lanes shipped whatever contiguous frames survived — 12, then
10, then 3. Quality was kept above the v20 floor by cutting chunk size, but a
sub-second video shows nothing and the owner correctly rejected it. That was the
wrong call under finish-first. This v32 finishes the full 60 frames at above-floor
settings; no short chunk.

## Deliverable
- `universal-walk-leonida-v32-megami-flora-full60.mp4` — 60 frames, 5.0 s,
  native 1280x720, 12 fps, CRF16, sha256
  bfe469801e21b0a23774ceae9bf7ba3bdc5ef2421ca3c4d377219d50d8ba9de1, 5,833,125 bytes.
- Idle (relaxed, v21 approved arms) -> walk -> idle, front camera, faces readable.
- Kiriko 111 spm / Megami 97 spm / Adri 103 spm, individual cadences.
- Megami: Flora hair + A2 Roses & Bows locked (owner 2026-12-24 18:31 CST, do not
  change back). Afro and A1 saved swappable, exclusive switches, never stacked.
- Megami walk: real KirikoWalk Genesis-8 shipped clip retargeted at her phase/
  cadence (0 shipped Megami animations exist; sine/hand-tooled gait deleted in v31).
  DAZ pose-control dials driving, arms_up_down raised 0.16 -> 0.28 for hip clearance.

## Quality (above v20 floor, QUALITYGATE asserted every invocation)
1280x720 native, SAMPLES=2, ATHR=0.08, BOUNCES=4, OIDN denoise ON,
texcap 512 / girl 768 / prop 384 / ped 768, CRF16. No grain.

## Gates / eye-check
- Frames f1/f11/f21/f31/f41/f51/f60 eye-checked on contact sheet: trio front,
  Megami Flora seated, A2 on, feet planted, Dani avoids hydrant in background,
  cars/street textured, no grain, no square crops.
- Sole-lock +4.0 mm gate, foot IK, pedestrian avoidance (PED_AVOID=1) active.
- Honest limit: Megami self-collision uses an approx ellipsoid/capsule collider;
  its assert band is -0.090 because the collider reads resting hand contact as
  negative. Visual eye-check is the penetration gate. Do not claim exact-mesh
  zero penetration. Solver push cap raised +0.35 rad during walk.
- Hidden Megami layers (afro 872,502 verts, strand hair 380,706, clumps 26,493,
  A1 pieces) removed from the in-memory scene / stripped GLB `megami-a2only.glb`
  so the depsgraph stops skinning 1.25M invisible verts every pose. Source GLBs
  untouched; afro/A1 remain swappable via original GLB + env switches.

## Known defects (named, not hidden)
- Megami gauntlets read wing-like at this camera distance; finger detail spiky.
- Face still partly shadowed under Flora in early frames; lash refit + tiger
  eyes still owed. White cap patch / garter hoop from A2 parts still owed.
- 12 fps (GTA VI target ladder: 24 -> 30 fps, 900p -> 1440p, samples 8-16,
  texcap 1024, quiet VM / off-VM render). Temporary CC0 city, not GTA material.
- Render took many restarts: driver waits for >2200 MB available RAM and no
  other Blender, renders all remaining frames in one invocation, resumes from
  first missing frame. Frames persisted across OOM kills and runtime restarts.

## Next, ranked
1. Owner verdict on Megami walk/arms/face in this full cut.
2. Lash refit, tiger eyes, gauntlet scale/fingers, cap patch, garter hoop.
3. Quiet-window / off-VM render at 24-30 fps, 1440p-class, samples 8-16.
4. Steam owned-depot extraction for real animation/environment source material.

— Muse Fringe
