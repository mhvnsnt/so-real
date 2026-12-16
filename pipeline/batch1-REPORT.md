# So Real batch 1 complete re-export — 2026-12-15

Workdir: `~/workspace/so-real-pipeline/batch1/` — `glb/` (15 complete GLBs, 3.18 GB),
`manifests/` (per-model source+GLB JSON + `batch1-manifest.json` with sha256),
`captures/` (Godot front + QA sets), `scripts/` (inspect_export.py, parse_glb.py,
fetch_parallel.py, run_batch5.sh). No repo push (parent lands). Sources swept from
disk after export (all in owner releases). No paid material, no black blocks.

Sources: 14 blends from `mhvnsnt/physics-playground-pwa` release
`model-intake-20261108` (+ DesertGobbo_1.0.rar textures, Vielra.zip textures).
Daldri: original blend not in pwa/western-heart releases; used
`daldri_likeness.blend` (116,872,909 B) from `mhvnsnt/clouddog-storage` release
`ppw-work-likeness-pilot1-20261115`, derived from Daldri_Final_2.02.

Export: Blender 5.3.1, export_apply=False, all morphs (muted keys unmuted),
all actions, full rigs (def_bones=False), packed images unpacked + UDIM names
cleaned, indirect/multi-image Base Color rewired to primary BaseColor map,
shader-group-wrapper materials rebuilt clean Principled+maps, rig widgets
(cs_/WGT) + cameras/lights removed, hidden objects unhidden (all outfit layers
present stacked — layer selection is a show-side step).

## Per-model (source -> GLB)
| model | MB | meshes src->glb | keys unique | key entries | images src->glb | noBaseColor mats | joints |
|---|---|---|---|---|---|---|---|
| MaeOkyra | 323 | 25->21 | 353->353 | 668->611 | 32->31 | 4/11 | 1506 |
| Daree | 444 | 47->53 | 36->36 | 37->37 | 86->88 | 29/39 | 1400 |
| Daldri | 74 | 81->115 | 49->46 | 84->80 | 32->32 | 31/43 | 1047 |
| Qhala | 98 | 8->8 | 88->86 | 130->128 | 14->14 | 4/8 | 1463 |
| Essi | 437 | 20->16 | 111->111 | 260->260 | 20->20 | 2/8 | 501 |
| Poppy | 176 | 25->22 | 123->123 | 295->295 | 27->25 | 2/10 | 425 |
| Orn | 87 | 19->19 | 24->24 | 73->73 | 50->54 | 10/17 | 460 |
| Vielra | 401 | 10->10 | 219->219 | 438->438 | 39->35 | 8/16 | 920 |
| DesertGobbo | 105 | 41->23 | 2->2 | 2->2 | 16->15 | 3/5 | 1061 |
| Grussy | 48 | 27->27 | 2->2 | 2->2 | 10->10 | 8/8 | 536 |
| Lizzy | 89 | 38->13 | 47->47 | 55->55 | 26->29 | 6/14 | 686 |
| Hara | 168 | 36->7 | 321->321 | 563->563 | 44->42 | 16/23 | 402 |
| MataraKan | 284 | 27->20 | 25->21 | 25->21 | 52->51 | 27/41 | 1131 |
| JuniperActias | 270 | 47->40 | 47->43 | 95->89 | 82->81 | 42/61 | 1476 |
| Reptilian | 27 | 3->3 | 0->0 | 0->0 | 10->8 | 1/2 | 706 |

Mesh count drops are duplicate mesh-data objects across scenes/collections
deduped by exporter (unique keys preserved where shown); mesh rises are
curve/font objects converted. Served-GLB comparison: Mae 341->353 keys,
8->31 images; Qhala 71 (complete served) ->86 keys, 9->14 images;
Daldri 28->46 keys, 31->115 meshes, 13->32 images; Da'ree 23->36 keys,
28->88 images.

## Eye-check captures (Godot, captures/*-front.png + *-qa/)
- Mae: PASS — white hair/skin, pink outfit/stockings, black jacket/horns,
  face/eyes visible, full body. Pale character (QA white-fraction flag is her look).
- Qhala: PASS — purple/magenta body, neon glow trim, hood, eyes, full body.
- Da'ree: textured (dress fabric, pedestal emblem) but skin/hair read
  white/grey, face mask-pale, outfit layers + pedestal stacked in frame.
- Daldri: purple skin, skirt/shirt/shoes present, but white hair (gradient
  ramp lost), white shirt, grey leg + black patches, backdrop wallpaper
  plane + stray sphere included, layers stacked. Daldri-fix lane's patched
  served GLB has the correct look; this complete export has the parts/keys.
- Reptilian (Blender): grey speckled skin, blue eyes, full body.
- DesertGobbo capture is stale (pre-texture, magenta/tiny) — recapture owed.

## Defects / owed
- Daldri source is likeness-derived (49 keys) not original 106-key blend;
  original not in owner releases searched. Gradient-ramp materials
  (hair/iris/stockings) export flat — see daldri-fix REPORT for look fix.
- Morph unique loss: Juniper 47->43, Matara 25->21, Qhala 88->86
  (Basis Old/base basis keys), Daldri 49->46. Mae entries 668->611
  (unique exact).
- Materials without baseColorTexture remain many (hair gradients, transp,
  eye/gloss, metal) — images are embedded in GLB even when unlinked.
- Missing source images: Da'ree 3, DesertGobbo 7 (metal/wood/HDRI set
  props; body/cloth maps present), Reptilian 1 (QR placeholder).
- Animations: only armature actions export (Da'ree rigAction of 4,
  Poppy 1/9, Juniper 0/9, Grussy 1/3, Gobbo 2/3); pose actions on
  non-armature objects do not export as clips.
- All outfit layers visible stacked; backdrop/pedestal/set pieces included
  (Daldri wallpaper, Da'ree pedestal, Gobbo ground). Show-side layer
  selection + set-piece exclusion owed.
- GLBs are large (27-444 MB, full-res textures + all morphs). Parent
  landing should chunk >95 MB files; sha256 in manifests/batch1-manifest.json.
