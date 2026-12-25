# Universal Walk Leonida v33 — Megami physics/smooth FULL 60

Signed: Muse Fringe. Date: 2026-12-25.

Owner order Dec25 10:04 CST: Megami collision, foot tracking, self-collision,
all jiggle physics, all squishy effects, everything in repo, foot IK and
ground sensing; arms a little stiff, get her like Adri/Kiriko; hands-on-hips
arm stance liked, cleaner/less stiff/more natural; feminine leg walk character
liked, smoother/cleaner/more natural. Follow-up: ankles adapt sole contact,
ground heel walk angle, leg angle, smoother cleaner actual step contact.

## Deliverable
- `universal-walk-leonida-v33-megami-physics-full60.mp4` — 60 frames, 5.0s,
  native 1280x720, 12fps, CRF16, sha256
  325e0d2c629f16e4a582e9dc952669d5c7f12b42972610bcd7464a99b1fa6194.
- Megami centre, Flora hair + A2 Roses & Bows locked, Kiriko/Adri sides.
- Above v20 floor: SAMPLES2 ATHR0.08 BOUNCES4 OIDN on tex512/girl768/
  prop384/ped768 CRF16, QUALITYGATE asserted. No grain eye-checked
  f1/11/21/31/41/51/60.

## What changed for Megami
- Smoother legs/arms: cubic Catmull-Rom periodic sampling of retargeted
  KirikoWalk G8 clip (linear key interp = velocity kinks). Leg retarget
  amplitude 0.80 stride-matched: foot swing 1021mm (measure) -> 848mm,
  slide mean 8.7 -> 4.8mm/frame, max 34 -> 16mm/frame. Feminine narrow
  step width 33mm and 97spm cadence character kept.
- Arms: Megami feminine arm layer (Kiriko/Adri v18 standard, her values):
  L hand-on-hips small swing 0.028 slide, R counter-swing 0.078, clavicle
  protraction, soft elbow base+pulse lagged, wrist lag, relaxed fingers.
  DAZ arms_up_down 0.28 -> 0.22. Capsule self-collision solver was
  saturating 0.90rad every cruise frame forcing stiff arms; cap now 0.38,
  exact-mesh solver is authority.
- Exact-mesh self-collision: hand/forearm/finger points vs evaluated body
  mesh BVH (51,302 collider polys, arm-weighted excluded), signed distance,
  Jacobian solver rotates shoulder/forearm about axis moving worst point
  along surface normal out of body, finger extension for fingertip contact.
  Cruise clearance approx -4..+2mm (hands-on-hips contact, not penetration).
  Earlier tangential solver failed f20-24 (-26..-45mm) and was replaced.
- Jiggle/squish (repo so-real-physics + xxxsl-collision-physics systems):
  spring-damper breast/pectoral response driven by heel-strike 2x gait +
  lateral sway lag, volume-preserving squish scale pulse on breast bones,
  thigh tweak-bone soft-tissue lag. Amp 0.062rad cruise, squish 0.048.
- Foot tracking/IK/ground sensing kept v20: heel/toe/lateral BVH probes on
  drawn mesh, contact weight, world foot lock, two-bone IK, slope alignment,
  predictive curb probe, sole-lock +4.0mm gate last.
- Ankle adaptation (follow-up): heel-strike dorsiflex toe-up 11.5deg ->
  flat sole mid-stance -> heel-rise/toe-off plantarflex -16.6deg, swing
  dorsiflex clearance, roll compensation for leg lateral angle (up to
  -6.8deg) so sole stays flat, earlier actual step-contact capture
  (low + settling foot). ANKLEADAPT logged per foot per frame.
- Collision kept: trio separation + prop capsule gate, pedestrian RVO
  avoidance (Dani hydrant), hair wind/collision, foot sole-lock.

## Honest defects
- Exact clearance is contact-band (-4mm), not zero-penetration proof for
  every vertex; gauntlet mesh not in exact point set. Capsule approx still
  reads -104mm (fat collider, named, not authority).
- Megami planted_samples 15/74 in foot report (contact threshold strict),
  slide max 16mm/frame at lock release. Hip bob measure 169mm includes
  sole-lock root shifts.
- Gauntlets wing-like, face shadowed under Flora, lashes/tiger eyes owed.
- 12fps, temporary CC0 city never claimed GTA/Steam, no voice.
- Frames 1-23 rendered before Jacobian solver; exact clearance there was
  contact-band after tangential solver except f20-23 re-rendered/passed
  assert -25mm. Full 60 contiguous, no chunk.

## Next ranked
1. Owner verdict Megami arms/legs/ankles in full cut.
2. Lash refit, tiger eyes, gauntlet scale, face light.
3. 24-30fps / 1440p ladder quiet or off-VM.
4. Pond/Eirie same physics standard + voice.

— Muse Fringe
