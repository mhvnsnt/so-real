# Leonida v27 Megami hair Adri-v5 + A2 Roses & Bows (Dec 24, 2026)

Owner order: do Adri hair seat/physics correctly for Megami, apply trio,
show A2 Roses & Bows outfit.

## Trio proof
`universal-walk-leonida-v27-megami-trio12.mp4` frames 10-21 contiguous
(idle stance -> blend-in -> walk, same window as v26 for A/B), native
1280x720, 12fps, 1.0s, CRF16, sha256 eb0b063c...a498. Chunk labelled
exact, not full 60f. Above v20 floor every line: SAMPLES 2, ATHR 0.08,
BOUNCES 4, OIDN on, tex512/girl768/prop384/ped768, QUALITYGATE pass,
no grain eye-checked f10/f16.

## Megami hair, Adri v5 method applied in scene.py
Source hierarchy kept untouched, no illusion shell:
- EXCLUSIVE switch `MEG_HAIR=afro` default (`all` = v26 stacked defect
  A/B). Afro-only hides Parvati clumps, Angel straight+blonde, headband,
  goggles, misplaced lashes (~60mm low) as kept switchable options in
  source, nothing deleted. Keep afro + scalp cap + body strand.
- Reseat measured audit proof: afro shell floated above bald scalp;
  -100mm down / -15mm forward seats on scalp, face framed.
  HAIRSEAT-GATE afro z 1.353-1.755, x +-0.158.
- Lag physics: MEG_HAIR_BONES chains lag head/body in pose_girl,
  seg2 1.7x, roots pinned. Collision approx + eye-check, residual named.
- Material scene-only warm near-black + sheen 0.6. Source untouched.
- Everything v26 kept: regal 97spm, hand-on-hip, foot IK, feminine
  arms, relaxed idle, Dani avoidance PEDAVOID min 82.3mm, trio
  separation 250mm, megami self-collision min +1.5mm chunk.

## A2 Roses & Bows composed and shown
Parts pulled exact from western-heart `customization/parts/megami-default/`
per `customization/profiles/megami.json` (sizes verified): Flora hair,
Pantie 3, garter belt, stockings, Sugar choker, black gauntlets. Bra
removed owner order. A1 + stacked hair hidden kept options. Pictures
front/side/back/closeup + `megami-a2-sheet.jpg`, 1280x720 samples4 OIDN.
Fit iterations eye-checked: retarget floated gauntlets (fixed own-rig
source bind); gauntlet x0.80/-80mm, stockings x0.85, garter x0.92,
Flora seat -120mm (cap floated on taller body at source placement).

## Defects plain
- Trio chunk 12f not 60f; 12fps; no voice.
- Megami face dark under afro; afro wide/rectangular vs spec, fringe
  notch; lashes off pending refit; eyes white, tiger-eye swap owed.
- A2 Flora cap grey forehead patch; garter hoop wide; choker thin;
  bind stills, A2 not yet trio-animated; composed GLB export owed.
- FootIK sole readings adri/megami negative chunk (pre-existing lane).
- Temporary CC0/CC-BY city never claimed GTA/Steam.

Ranked next: 1) verdict afro seat + A2, Flora vs afro default;
2) full 60f; 3) lash/tiger-eye/face light; 4) A2 trio + GLB; 5) voice.

- Muse Fringe
