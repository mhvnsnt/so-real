# Exporter / hair / clothes clipping audit (Dec 24, 2026) - Muse Fringe

Owner: audit exporter source hair/clothes clipping top industry vs hand
tooled, plain fix; permanently ban broken exporter, lock unused, top
level only.

## Plain answer
The exporter is not one broken tool; three different things were mixed:
1. GOOD source data: A2/Flora parts carry the same Parvati skeleton as
   Megami's body (454/471 bone names; Flora 20/20 weighted groups on
   body bones, pantie 6/6, garter 8/8, stockings 11/11, gauntlets
   46/46, choker 7/7 after rename remap). Top-industry method (DAZ
   Genesis conforming, retail game skinned parts): ONE skeleton drives
   body + hair + clothes, source weights untouched, no offsets.
2. HAND-TOOLED (banned): v27 A2 stills kept each part on its own
   older-base armature at bind pose and guessed fits (Flora -120mm,
   gauntlets x0.80/-80mm, stockings x0.85, garter x0.92). That is why
   Flora floated: part bind body is shorter than the taller combine
   body, and a guessed offset cannot conform. Same failure as Adri
   hair v1-v4 (deleted rig, re-parented, guessed forward/pitch/scale).
   Adri v5 fix, owner approved perfect: stop touching it, source
   hierarchy exact, hair follows head by exact rest delta.
3. EXPORTER DEFECTS (locked unused): (a) bone rename drift -
   clavicle.L/R in part exports vs LeftShoulder/RightShoulder in body
   export; fixed by name remap only, weights untouched, asserted.
   (b) Stacked hair systems in final-combine export (afro + clumps +
   straight + headband + goggles + strand all visible) - exclusive
   switch, hidden layers kept as swappable options, never stacked.
   (c) Afro hollow shell floating over bald scalp in source combine -
   reseat kept only for saved afro option; Flora is trio default now.
   (d) Lashes bind ~60mm below eyes, goggles low - hidden, refit owed,
   never presented as fitted.

## Lock (permanent)
- Broken routes LOCKED UNUSED: per-part own-armature bind + guessed
  offset/scale fit; stacked hair; illusion scalp shell; penetration-
  only floor clamp as sole grounding.
- Top level only: single-skeleton conforming bind, weighted-group
  assert (render fails if any weighted group is off-skeleton),
  exclusive hair/outfit switches with saved options, sole-contact
  lock gate every frame (clearance +4mm, fail outside 1-7mm),
  QUALITYGATE above v20 floor, eye-check before showing.
- Clipping: hair/clothes follow body bones by source weights; lag
  physics on source hair bone chains roots pinned; self-collision
  solver collision-only. Residual approx-collider limits named in
  REPORT, never called fixed without eye-check.

- Muse Fringe
