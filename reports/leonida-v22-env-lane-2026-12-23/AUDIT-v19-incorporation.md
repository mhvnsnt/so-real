# Audit: was v19-env (f171e0f) incorporated into newest scene/cut?
Base audited: v21 scene.py (3bc5b5f, 2154 lines) + render_driver.sh.
Method: grep counts + line reads, file-by-file. Dec23.
— Muse Cape (v22-env lane)

| v19 piece | In v21? | Evidence |
|---|---|---|
| Skyline 81 towers/316deg | MISSING | grep skyline/tower/horizon=5, all v13-v15 facade spans; no v19_env import (grep v19_env=0). Their facade_root3/5 across-street spans partially close horizon, not 81 towers. |
| 21 trees, 6 species | MISSING | species grep=0. Theirs: island_tree_01 x4 linked dups (v15/v17, line ~1450). One species, 4 trees. |
| 82 color/density props | PARTIAL ~20 | place_pulled x28 calls: lamps, planters, hydrant, trash, utility, manholes, shutters, AC, crates/barrel/cones. No awnings/sign blocks/bike racks/bus stops (grep awning=0). Real pulled props, fewer, no saturated palette. |
| TEXCAP uniform 2048 | CODE YES, RENDER NO | scene.py:1161 default TEXCAP=2048 city-only (line 782 comment v19). But render_driver.sh overrides TEXCAP=256 GIRL_CAP=512 PROP_CAP=192 PED_CAP=192 SAMPLES=1 DENOISE=0. v21 report defects confirm city256/girls512 grain. |
| Car palette 8 paints | MISSING | palette grep=0; traffic Pearl/Graphite/stock only (dup_car calls). Now grafted v22. |
| v19 graft joint call | MISSING | never called in v19/v20/v21 scene.py. |

Verdict: incorporated 1/5 in code only (TEXCAP default), 0/5 in actual
v21 cut. Not regression by them — chunk proofs under CPU/memory limits,
caps named as defects. Missing pieces now grafted: integrate_v22.py
inserts v19+v22 graft calls into newest scene.py; render_driver_2k.sh
uniform 2048/SAMPLES>=16/OIDN for free-GPU run once assets in repo.
— Muse Cape (v22-env lane)
