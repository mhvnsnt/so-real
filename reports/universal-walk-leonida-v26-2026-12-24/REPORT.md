# Universal Walk Leonida v26 - Megami (Madame) joins the trio

Date: 2026-12-24. Owner order 02:02 CST: Megami joins next scene, same
standard as Kiriko/Adri, plus her own individual personality
stance/animations/physics. Base v25 (landed so-real main ed2c9654)
copied to v26, nothing regressed: v17 city/HDRI/PBR/cars/peds, saved
default-draft walks untouched, feminine arm layer, v20 foot
planting/IK, v21 relaxed idle, v22 QUALITYGATE, v23 Dani full-mesh,
v25 ped prop avoidance all kept and re-gated in the render log.

## Megami model + walk source plain
Newest afro/tattoos/taller repaired served build
model-final-combine-v2-cdn.glb sha256 bbb1ad54...af8 (Western Dec24
skin/facing fix), NOT old megami-test. 493-bone Parvati rig, afro
872,502 verts full mesh no decimate, tattoos/clothing/goggles/lashes
kept, body whole. Unskinned goggles/lashes/straight clumps
bone-parented to Head, Full strand to Hips, bind world preserved
exactly. Morph targets stripped for import RAM only
(work/strip_megami_morphs.py; AngelFace/AngelBody already baked into
base in served build, scene strips shape keys at 0 anyway); base
shape identical.
NO shipped walk/idle clip in any held Megami GLB (0 animations):
walk is an authored regal gait layer on the idle base in pose_girl,
labelled honest, never claimed shipped/GTA/retargeted.

## Her own personality (megami_personality.json)
Regal/confident Madame vs Kiriko sultry contrapposto / Adri bright
bouncy: tall posture, chin level, slight down gaze, signature head
tilt -0.055rad, composed smile 0.38, slow blink 3.8s, talk span
1.2-2.2s, left hand on hip idle AND walk (elbow out), right arm
fuller counter-swing (asymmetry signature), even-weight stance feet
turned out, slow breathing. Walk: 1.55m cycle = 97spm deliberate
(Kiriko 111, Adri 103), own phase 4.1rad, Fourier-triangle thigh
gait (linear stance foot travel, anti-slide), knee flex swing
phase, toe-off plantarflex/heel-strike dorsiflex, hip roll 0.085 /
yaw 0.10 / lateral sway 34mm / bob 20mm, chest counter-yaw -0.085,
head stabilised. Feminine arm layer additive over CCD base
(reachable targets measured against her 0.403m arm; first targets
beyond reach stretched elbow straight, fixed): right shoulder
swing 0.52rad, soft elbow deepening forward, wrist lag, left
shoulder 0.11rad small swing near hip, composed finger curl
(L firmer on hip). Physics: breast jiggle own lBreast/rBreast
0.038rad @3.1rad/s gait-phased; afro lag on hairBack/Front/Left/
Right/Top 1-2 bone chains, roots pinned under Head, seg2 lags x1.7
(approx collider = small amps + eye-check, residual named below);
v20 foot IK same system (heel/toe/lateral probes, contact, lock,
two-bone IK, slope ankle, ankle_clear 0.118m measured);
self-collision capsule vs hip ellipsoid/thigh/torso, collision
only, no pose lift.

## Trio spacing / collision
Lanes widened for three: Kiriko +0.85, Megami centre 0.0, Adri
-0.85 (duo was +-0.58; centre at duo spacing = ~40mm capsule
clearance, afro/arm overlap risk). Camera dist 5.3 -> 5.65, all
three faces readable front hemisphere, facing == velocity.
TRIOGATE asserted every rendered frame: sep_clear 250mm,
prop_clear >= 2806mm. PEDAVOID-GATE unchanged: min_clear 82.3mm
(Lilith vs street lamp), Dani steering perp 9.6 -> 9.27 at t0.75
prop_clear 278mm, hydrant route kept from v25.

## Proof cut plain
universal-walk-leonida-v26-megami-trio12.mp4: frames 10-21
contiguous (idle stance -> smootherstep blend-in -> walk), native
1280x720, 12fps, 1.0s, CRF16, sha256 0341c3dc...2a0f.
Eye-checked frames f10/f12/f14/f16/f19 + contact sheet + closeup:
trio readable no overlap, Megami centre afro seated source-exact,
goggles on, hand near hip, counter-swing right arm, feet planted
with contact shadows, Kiriko/Adri unchanged, cars/tree/cloudy sky
kept, no grain, no prop clip. Chunk labelled exact, not full 60f.

## Gates measured
- QUALITYGATE pass above v20 floor: 1280x720, SAMPLES 2, ATHR
  0.08, BOUNCES 4, OIDN denoise on, tex512 / girl768 / prop384 /
  ped768, CRF16. Cut chunk size under parallel-lane OOM, never
  quality (3-frame resumable chunks, memory-wait driver).
- FLOORGATE megami sole_clear +4.0mm every rendered frame (drawn
  surface), same as Kiriko/Adri.
- HAIRGATE (Adri) root_offset_err 0.0mm; Megami afro seated
  eye-checked, hair bones under Head.
- SELFCOLL megami rendered frames: min_clear -10.4mm idle hand-on-
  hip contact (approx collider + 28mm margin, resting contact not
  penetration, eye-checked no clip) rising to +3.5mm in walk,
  push <= 0.22rad collision-only. Measure-mode cruise min -8.0mm.
- FOOTIK megami rendered chunk slide max 4.5mm/frame mean 3.7
  (lock-capture frames in cruise measure spike higher, named
  below); sole formula reads -33mm planted because her toe bone
  tail sits 95mm below ankle (formula calibrated Kiriko/Adri);
  real sole is FLOORGATE +4.0mm on evaluated shoe mesh.
- GAITMEASURE cruise (measure mode, pre final arm/thigh tune):
  megami 97spm, foot_swing 845mm, step_width 248mm, hip_sway
  70mm, hip_bob 77mm, arm_swing 162mm avg (L 117 / R 208) before
  shoulder swing raise 0.36 -> 0.52rad; final dials in
  megami_personality.json. Kiriko 111spm arm 459mm, Adri 103spm
  arm 380mm unchanged.
- BLENDGATE megami max joint delta 41.3deg/frame = eyelid blink
  (same as Adri), no gait snap.

## Defects plain
Chunk 12f not full 60f; 12fps; no voice. Megami face reads dark/
shadowed under afro+goggles at this sun angle (source materials,
face present, not black-clay artifact); closeup still small.
Authored gait, not mocap: cruise foot-lock capture slide spikes
in measure mode (mean 22mm/frame at 0.09s sampling before thigh/
ankle tune; rendered chunk 3.7 mean), arm swing smaller than
Kiriko/Adri by design (hand-on-hip asymmetry + shorter arms).
Afro-vs-face/shoulders collision is approx (small lag amps +
eye-check), no strand solver. Dani mostly hidden behind
Kiriko/tree in this chunk (steering proven by PEDGATE numbers,
hydrant pass is v25 chunk). Temporary CC0/CC-BY city never claimed
GTA/Steam; no readable GTA own-copy folder held (Xbox encrypted,
saves layout/catalogue), SixNG/OpenVI pipeline wired.

## Ranked next
1. Finish full 60f trio at/above floor (idle->walk->idle), owner
   verdict on Megami Madame stance/walk.
2. Megami face light/material pass so face reads under afro at
   scene sun (source texture kept, lighting only).
3. Cruise gait re-measure with final dials; foot-lock capture
   slide tune if owner wants longer stride.
4. Pond/Eirie same standard; voice layer.
5. Steam approve / GTA own-copy replacement piece by piece.

- Muse Fringe
