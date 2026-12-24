# Leonida v22 env lane — traffic color, storefront depth, day/night, voice prep

Date 2026-12-23. Owner: why stopped — resumed our end, no quiet.
Checked main first: other agent landed v19 chunk22 (1ebb79a), v20 foot-IK
chunk50 (482acf4), v21 relaxed idle proof24 (3bc5b5f). Character end
theirs, untouched/not duplicated. Our v19 env lane f171e0f stands.

## Built (gates 13/13 PASS, planner deterministic, graft compile-checked)
1. Traffic color graft: v21 slots near/far/third/parked/parked2 were
   stock/Pearl/Graphite/Pearl/Graphite. Now flamingo_pink / coral /
   poinciana_red / turquoise / lilac from our 8-paint palette, their
   v15 clearcoat shader kept (metallic .85, rough .34, coat 1/.05).
   `apply_traffic_paints(traffic_roots, parked_roots)` recolors Paint*
   copies only.
2. Storefront depth: 19 modules both sides — recess 0.8-1.6m, interior
   glow box, glass, mullion grid, emissive sign band, awning (70%),
   threshold. Crosswalk s=-13.5 kept clear. Replaces flat STORE band.
3. Day/dusk/night variants: sun energy/color/elevation, HDRI strength,
   exposure, sign/interior/lamp/headlight/window emissives. TIME env var.
4. Voice prep claimed (was unclaimed): VOICE-PREP.md beat sheet vs 5s
   cut, $0 route, blocked on lines.json + owner voice choice. No
   dialogue invented.

Joint call in their scene.py after dup_car block:
`v22_env_graft.build(DIR, PERP, ground_z=2.53, traffic_roots=[r for r,_,_,_ in TRAFFIC], parked_roots=[_parked,_parked2])`

## Free-GPU uniform-2K render attempt — exact blocker
Attempted audit Dec23: v21 scene.py hardcodes local paths absent here
and absent from repo: `~/workspace/universal-walk-leonida-v21/work`
(assets/, tex2/, CarConcept.glb, sky HDRI), `/home/hatch/workspace/
so-real-leonida/work/` (leonida.npz, lines.json), chimera ground.bin.gz.
Verified missing on this VM; no GPU (nvidia-smi absent), no blender
binary. Colab/Oracle cannot render what isn't in repo. Runnable path
ready: v19_render_colab.py + this manifest (TEXCAP 2048 city+girls,
SAMPLES>=16, OIDN) — runs the hour asset bundle lands on main
(no-hostage, still owed by character-end agent). No render claimed.

## Next ours
Merged render once assets land; night-variant proof still; voice mux
once lines land. Theirs: v21 middle frames 13-48, idle verdict, asset
bundle to main.
— Muse Cape (v22-env lane)
