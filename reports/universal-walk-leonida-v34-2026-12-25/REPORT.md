# Universal Walk Leonida v34 — Megami relaxed idle + trio walk templates + bake audit FULL 60
Signed: Muse Fringe. Date: 2026-12-25.
Owner Dec25 12:08: v33 good save Megami walk template + all trio current
walks; Megami start/stop arm pose natural like Adri/Kiriko; bake what
should bake models/repo/show, leave rest unbaked, industry, no shortcuts.
Follow-ups: bake audit scene/cars/buildings/textures everything; verify
Cape work merged cleanly exact state.

## Deliverable
- universal-walk-leonida-v34-megami-relaxed-idle-full60.mp4 60f 5.0s
  native 1280x720 12fps CRF16 sha256 04cfd6d1...f9a95. Above v20 floor
  SAMPLES2 ATHR0.08 BOUNCES4 OIDN tex512/girl768/prop384/ped768
  QUALITYGATE pass, no grain eye-checked f1/31/60 + contact sheet.
- templates/trio_walk_templates.json: Kiriko 111spm/1.35m, Adri
  103/1.45, Megami 97/1.55 approved walks, idle targets, arm layers,
  dials, physics, shared blend/foot/quality/collision systems locked.
- BAKE_AUDIT.md. Shot-bake export attempted: bake mode fixed Megami/Flora/scale, sequential exact-solver assert f33-35 (-34..-90mm signed-distance flip at hand-on-hip contact) blocks trio_baked_action.json; named owed, not claimed. Rendered full60 passed in resumed chunks.
## Megami idle fix
Was fixed high hand targets + high L pole held exact = stiff start/stop.
Now v21 Adri/Kiriko standard her character: L hand rests low hip
(0.288,-0.098,1.032) elbow dropped pole (0.52,0.30,0.90), R hangs
relaxed front thigh (-0.272,-0.192,0.968), sway-lag/breathing
micro-motion, clavicle drop, wrist lag, fingers soft idle. Walk env=1
targets/poles/finger firm IDENTICAL approved v33; quintic crossfade
idle->walk->idle no snap. Flora+A2 locked.
## Solver fix found rendering
Exact self-collision Jacobian pushed pinky through hip f35 (-82mm).
Keep-best snapshot/revert + push cap; f35 -4.1mm contact pass.
## Bake vs live
Baked: templates/
dials locked; sole-lock+quality gates in pose_all; tree pre-baked;
hair decimate render-only; prop colliders from measured footprints.
Live unbaked: hair wind/collision, jiggle/squish, foot IK/ground
sensing, self-collision, ped RVO, traffic, face. Cars traffic live,
parked shot-bake only. Buildings/textures path-traced HDRI, no lightmap
(would lock time-of-day, below GTA RTGI target); PBR 2K source kept,
cap is memory setting. Full audit BAKE_AUDIT.md.
## Cape exact state
6d4ba39d/5b43bc90/8df96b8d on origin/main additive, deletions=0 graft,
gates 11/11 claimed. Limit: graft script+OPTIONS not yet inserted into
Fringe scene.py, Cape combined render blocked asset bundle, none claimed.
Fringe v33 e8a23e37 on top, nothing overwritten.
## Defects
Gauntlets wing-like, face shadowed Flora, lashes/tiger eyes owed,
12fps, temporary CC0 city never GTA/Steam, no voice, exact clearance
contact-band not every-vertex zero.
Next: owner verdict Megami idle; Cape graft insert+combined render;
lash/tiger/gauntlet; 24-30fps/1440p ladder.
— Muse Fringe
