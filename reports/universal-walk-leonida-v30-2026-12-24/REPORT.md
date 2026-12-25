# Leonida v30 Megami walk/arms/personality + hair wind/collision (Dec 24, 2026)

Owner: Megami own individual walk, arms natural, personality movements,
Kiriko/Adri standard; hair collision + wind physics industry/GTA class,
seated, bake where appropriate, say bake vs live.

## Proof
universal-walk-leonida-v30-megami-trio12.mp4 frames 10-21 contiguous
(idle stance -> blend-in -> cruise), native 1280x720 12fps 1.0s CRF16
sha256 53ab7b69...6636f8. Above v20 floor: SAMPLES2 ATHR0.08 BOUNCES4
OIDN tex512/girl768/prop384/ped768 QUALITYGATE pass, no grain
eye-checked contact sheet. Chunk exact, not full 60f. Render chunks
interrupted/resumed same settings under parallel load, quality never cut.

## Megami walk/arms/personality (Kiriko/Adri standard, her values)
Regal Madame: 97spm/1.55m cycle (Kiriko 111/1.35, Adri 103/1.45),
own phase, hip roll/yaw/sway, chest counter-yaw, head stabilised,
signature tilt, slow blink, composed smile. Arms now full feminine
dial set like Kiriko/Adri: clavicle protraction counter pelvis
(R 0.055/L 0.030), carry-out clear hips, elbow base+pulse lagged
0.55 phase, wrist lag 0.95, asymmetry: R full counter-swing 0.50rad
opposite left leg, L slides on hip 0.13rad (signature, not frozen),
soft fingers. Foot planting/IK + sole-lock gate kept (+4.0mm).

## Hair physics + bake vs live
Industry bone-chain model (GTA cloth/hair, DAZ dForce, Unreal groom,
Kawaii/MagicaCloth parameter family): roots pinned to seated source
rig, spring stiffness (tip looser), phase lag down chain, wind gust
field (HAIRPHYS log wind 0.068-0.105rad gusting), walk/head inertial
drive, collision clamp caps per chain (front/bangs small vs face,
sides vs neck/shoulder capsule). Same code path Flora own bones when
Flora parts present. BAKE VS LIVE: keep sim LIVE in scene (deterministic
analytic spring from t, no state drift, reacts to wind/walk changes);
BAKE only the finished shot (render frames / bake-mode keyframes) so
episode cut is locked and never regresses. Do not bake into model.

## Defects plain
A2/Flora parts swept off disk after v29 landing; western-heart sparse
clone of megami-default failed execution-risk check, files NOT used -
needs owner go-ahead to use repo parts, so proof is A1 + afro swappable
option, Flora physics code wired same path unproven this chunk.
Megami back to camera (pre-existing facing), face dark, lashes/tiger
eyes owed, chunk 12f not 60f, 12fps, no voice, authored gait (0 shipped
Megami clips, labelled honest), temporary CC0/CC-BY city never GTA.

Ranked next: 1) owner go-ahead repo A2/Flora parts, rerun Flora proof;
2) Megami facing front + face light; 3) full 60f; 4) lash/tiger eyes;
5) Pond/Eirie + voice.

- Muse Fringe

## Rerun Flora proof (owner go-ahead repo parts, Dec 24)
A2/Flora parts used from western-heart repo parts
(wh-src/customization/parts/megami-default/: flora-hair, pantie, garter,
stockings, sugar-choker, gauntlets-black), scene paths repointed there,
MEG_OUTFIT=a2 MEG_HAIR=flora. Proof
universal-walk-leonida-v30-megami-flora-trio12.mp4 frames 10-21,
1280x720 12fps 1.0s CRF16 sha256 987798ae...ab6f5a, above v20 floor
SAMPLES2 ATHR0.08 BOUNCES4 OIDN tex512/girl768 QUALITYGATE pass.
HAIRSEAT-GATE clearance 73.5mm seated; HAIRPHYS wind 0.068-0.107rad
gusting on Flora own bones roots pinned collision-clamped; sole-lock
+4.0mm all trio. Eye-checked contact-sheet-flora.jpg f10/14/18/21 +
megami-flora-closeup.jpg: Flora seated long hair moving, A2 stockings/
garter/pantie on, no grain, feet planted. Defects: Megami back to
camera face not readable, chunk 12f not 60f, 12fps, no voice, gauntlets
read wing-like at distance, lashes/tiger eyes owed.
- Muse Fringe
