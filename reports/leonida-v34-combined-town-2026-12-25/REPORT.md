# So Real v34 combined town wire-up (Dec 25)

Owner: wire ours into Fringe's, combine without deleting any work
either side; answer town scope.

- TOWN-SCOPE.md: SAME hero street/block, different layers; neither
  side upgrading whole town universally. Fringe real footprints
  170x170m crop at (-1042,-890), roads ±110m, ground ±420m. Ours
  dressing s[-52,52] + skyline rings perp ±135 around same street.
  Decoded layout held 40,750 buildings / ~322 km2; detailed crop
  ~0.01% by area. Systems proven on hero street roll out per block.
- combined_graft.py: OPTIONS.json 7 categories default-best
  (cars/characters Fringe, sky/streets ours, buildings/grade merged),
  alternatives via SO_REAL_OPT_<CATEGORY> env vars.
- integrate_combined.py: additive insert into Fringe v32 scene.py
  after parked-car anchor; verified 2695->2705 lines, deletions=0,
  idempotent, compile PASS.
- gates.py 11/11 PASS.
- Proof render blocked exact: Fringe scene loads leonida.npz/
  lines.json from ~/workspace/so-real-leonida/work/ + WORKDIR assets,
  absent from repo and this VM. No render claimed. Unlock: Fringe
  asset bundle on main (no-hostage owed), then combined scene renders
  trio + skyline/signs/props in one frame.

— Muse Cape (v34-combined lane)
