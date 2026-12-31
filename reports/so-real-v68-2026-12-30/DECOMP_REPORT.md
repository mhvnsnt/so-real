# So Real v68 lane A — NEW GTA6 decomp / RE pull beyond v65/v66

Date checked: 2026-12-30 (America/Chicago)  
Signed: Muse Fringe

## Plain truth first

- Shallow clones (`--depth 1 --no-tags --single-branch`) only. **Nothing cloned was executed, built, installed, or run.** Own-python text/JSON parsing only. Not landed to GitHub — parent lands registry/report/wiring only; clones stay local in `repos/`.
- **Decompiled-script repo is Rockstar/Take-Two copyright, no licence: catalog/counts/native names research reference only. No decompiled script code copied into So Real repo/scene/report.** Same for matching-decomp if/when held.
- Readable GTA install held: **0** (Xbox encrypted). No game files claimed. No floating panels, nothing hand-built called GTA.
- **31 new repos held**, 1262.4 MB on disk incl. `.git`. Machine-readable: `registry.json`, parsed wiring: `decomp_wiring.json`.
- Already held, not re-pulled: awesome-gta6-reverse-engineering + SixNG/OpenVI/LeonidaWalker (v66), vicerpf (v65), v65/v66 lists checked before cloning.

## Held (HEAD read from .git ref, plain text)

| Repo | Category | HEAD | Size | License | What decomp/RE it is / wires into So Real |
|---|---|---|---|---|---|
| [GTA6-Decompiled-Scripts](https://github.com/Kieron-Austin/GTA6-Decompiled-Scripts) | decompiled scripts (PS5) | `65fc5aa9a23c` | 138.7 MB | no LICENSE file at root (do not reuse code without permission) | 18 PS5 scripts decompiled to C-ish, new VM research; Rockstar copyright, no licence — VM/native-call behaviour reference only (counts/names); NO code copied into So Real |
| [gta6-reverse-engineering](https://github.com/Puyodead1/gta6-reverse-engineering) | RPF9/format research | `3512ba99dcf9` | 139.8 MB | GPL-3.0 (LICENSE) | RPF9 archive/resource/metadata/texture/model/anim/audio/script format notes, hash lists, python decoders incl zscript disassembler, bounds/navmesh/hair tools — Format specs for anim/bounds/navmesh/hair/script wiring; own-copy extraction route |
| [gta6-nativedb](https://github.com/Covllld/gta6-nativedb) | natives dump | `04c0ee7ec5c0` | 5.3 MB | no LICENSE file at root (do not reuse code without permission) | 6,820 Xbox 1.0.2.1 native hashes/thunk+impl RVAs/arg hints JSON+hpp, unnamed — Native ABI/counts/arg-shape wiring; names come from SparkIV/hash-db |
| [SparkIV](https://github.com/reditec/SparkIV) | file viewer + script decompiler | `3fed303633f9` | 61.1 MB | GPL-3.0 (LICENSE) | RPF9 browser, .zscript/.pscript decompiler (745 story scripts), shader .fxdb list/export, native+script name data — Native names/categories + decompiler/VM facts + shader-db route; GPL code not copied |
| [gta6-natives-openrage](https://github.com/openRAGE-org/gta6-natives) | natives db (script-scanned) | `1dbb94f3017e` | 7.0 MB | no LICENSE file at root (do not reuse code without permission) | Per-native address/args/returns/call counts from scripts, opcodes.json; names mostly null in this snapshot — Call-frequency/arg-shape/opcode wiring |
| [PercyStar](https://github.com/rpatty-dev/PercyStar) | RPF9 explorer | `27e8eac9857a` | 35.6 MB | custom/other (LICENSE: PercyStar Non-Commercial Attribution & Copyleft License (v1.2)) | Rust explorer: meshlet viewer, PSIN XML, shader effect browser, streaming world, terrain/SLOD GLB assembler — World streaming/shader-effect/placement reference |
| [Percy6Stars](https://github.com/Ahmet-Dedeler/Percy6Stars) | RPF9 explorer fork | `50f334c4d0eb` | 34.7 MB | custom/other (LICENSE: PercyStar Non-Commercial Attribution & Copyleft License (v1.2)) | PercyStar fork + mac/linux, BK2/AWC, model browsing, ttp f gallery — Same as PercyStar, cross-platform |
| [rpf9-explorer](https://github.com/breadbbbb/rpf9-explorer) | RPF9 explorer | `cab9bb6ebe6d` | 4.1 MB | no LICENSE file at root (do not reuse code without permission) | C# archive browser, model/vehicle/texture/audio/video preview+export, BCPack BC1/3/4/5 — Asset preview/export route |
| [openRAGE-TwoPlay](https://github.com/Two-Play/openRAGE) | OpenIV successor / explorer | `2a58002b4715` | 27.8 MB | GPL-3.0 (LICENSE) | GTA VI read-only: nested RPF9, streamed 3D map, script decompiler, model/collision/navmesh/anim previews, cloth+hair physics preview in local branch notes — Collision/navmesh/cloth/hair/anim preview + script decompiler reference |
| [openrage-ragetools](https://github.com/ragetools/openrage) | explorer/editor | `5f5c0d5dd4e3` | 138.8 MB | MIT (LICENSE) | Browse/edit models/animations/effects/maps/sounds in 3D viewport, save without touching game files — Asset editing/viewport reference (unrelated to Two-Play) |
| [OpenSix-cyberpulse2077](https://github.com/cyberpulse2077/OpenSix) | archive browser | `d0a0ee80c2dc` | 6.6 MB | GPL-3.0 (LICENSE) | Windows RPF9 hierarchy search/preview/extract in place — Extraction route |
| [OpenSix-mybugga](https://github.com/mybugga/OpenSix) | archive editor/mod loader | `b03e44a382e5` | 50.6 MB | GPL-3.0 (LICENSE) | Browse/view/extract/edit VI/V/IV/RDR2/MP3, bring GTA V assets into VI, mod loader+console — Cross-game asset port + mod-loader reference |
| [forge9](https://github.com/nineforge0/forge9) | RPF9 toolkit + shader disasm | `4381033b41de` | 6.3 MB | MIT (LICENSE) | Decrypt/inspect/modify/re-encrypt RPF9 byte-identical, PSIN decoder, RDNA2 shader disassembler, schema harvester, mod packs — Shader decomp route + repack/mod-pack wiring |
| [leonida-forge-research](https://github.com/leonidaforge/research) | format/engine research | `37484de4d532` | 4.5 MB | GPL-3.0 (LICENSE.md) | 123 md docs: formats, cryptography, engine internals, evidence-graded — Format spec cross-check |
| [chomp](https://github.com/dhannyell/chomp) | RPF9 viewer | `a1834ac98419` | 35.0 MB | Apache-2.0 (LICENSE-APACHE) | Rust viewer, 3D model/asset preview, GLB/DDS/PNG/WAV/Opus/MP4 export, world map — Export route |
| [ViceViewerVI](https://github.com/rpfexplorer/ViceViewerVI) | PS5 RPF9 viewer | `d9454a4472e5` | 11.0 MB | MIT (LICENSE) | PS5 archives in place / .zar, read-only — PS5-side extraction reference |
| [6stars-HussNuss](https://github.com/HussNuss/6stars) | world engine (fork) | `582f65358f3a` | 8.1 MB | no LICENSE file at root (do not reuse code without permission) | From-scratch engine streaming RPF9 world: LOD, vegetation, timecycle/weather, sky/ocean, minimap — World streaming/lighting/weather/ocean reference for district |
| [6stars-meetox80](https://github.com/meetox80/6stars) | world engine | `480d9a4d00ed` | 7.7 MB | no LICENSE file at root (do not reuse code without permission) | Native macOS Swift/Metal RPF9 world streamer, same systems — World streaming reference |
| [rage9-re](https://github.com/Ahmet-Dedeler/rage9-re) | script/anim format tools | `30c6d2150ad9` | 0.3 MB | Apache-2.0 (LICENSE-APACHE) | script.rpf + anim.rpf inspectors, glTF exporter for decoded clips, SCRIPT_FORMAT doc — Anim clip decode/export + script format |
| [rpf9-research](https://github.com/JoshRob297/rpf9-research) | RPF9 container research | `f76691eeca02` | 102.8 MB | GPL-3.0 (LICENSE) | Measured header/TOC/name-recovery research, no game files/names/decompiled code — Container format cross-check |
| [nativ64](https://github.com/Ybucaille/nativ64) | Xbox-on-Linux layer | `da59436e5b00` | 13.2 MB | Apache-2.0 (LICENSE-APACHE) | Xbox Series games on Linux function-by-function, no Wine/Proton — Runner/compat reference only |
| [gta6-hash-database](https://github.com/NotHGM/gta6-hash-database) | hash/name db | `35ce734666ac` | 128.8 MB | MIT (LICENSE) | joaat hash->name lookup, merged community hashes, natives.tsv with namespaces/confidence, save tables — Native names/categories + item/vehicle/mission name wiring |
| [GTA6-StringsDatabase](https://github.com/OpenVI-CE-Team/GTA6-StringsDatabase) | archive filename db | `8ec34cfc71df` | 71.1 MB | custom/other (LICENSE: Copyright (c) 2026 OpenVI-CE. All rights reserved.) | 1,001,889 known filenames, 98.25% of archive files, Xbox+PS5 — Archive path/name resolution for extraction |
| [GTA6-Asset-Info](https://github.com/zhangheng815323856/GTA6-Asset-Info) | asset format notes | `9f5bd4e01aa0` | 1.2 MB | GPL-3.0 (LICENSE) | 37 md: archives/textures/models/map layout, known vs unknown — Format spec cross-check |
| [rage-tools-vi](https://github.com/lynxnathan/rage-tools-vi) | asset workbench | `2982ad945723` | 159.5 MB | MIT (LICENSE) | Models/textures/tint palettes/skeletons/animations view+edit, rdna2-spirv shader work — Skeleton/anim/tint/shader reference |
| [rpf9-zeozeozeo](https://github.com/zeozeozeo/rpf9) | RPF9 reader lib | `c34d9c4f632d` | 0.5 MB | custom/other (LICENSE: This is free and unencumbered software released into the public domain.) | Rust RPF9 reader library — Archive reader reference |
| [vicerpf-modloader](https://github.com/0x000NULL/vicerpf-modloader) | mod loader | `c89476fa51c2` | 0.5 MB | MIT (LICENSE) | Rebuilt archives opened in place of game's own, no install change (vicerpf itself already held v65) — Mod loading route |
| [RPFPackLib](https://github.com/Nenkai/RPFPackLib) | RPF9 library | `e62448504309` | 33.2 MB | MIT (LICENSE) | C# RPF9 handler/extractor, static-analysis research — Archive library reference |
| [6to5m](https://github.com/DesignWithTommy/6to5m) | VI->V/FiveM converter | `5d62e745bb44` | 3.1 MB | GPL-3.0 (LICENSE) | RPF9 extract + map/model/collision/navmesh/interior convert to ydr/ytd/ybn/ymap, ped/vehicle/weapon conversion — Collision/navmesh/interior/ped conversion reference |
| [gta6-namehash](https://github.com/tarekmania/gta6-namehash) | joaat resolver | `a22736398d28` | 23.2 MB | MIT (LICENSE) | confirmed/exe/dictionary namehash JSON + resolver — Field/struct/enum name resolution |
| [awesome-gta6-multiplayer-modding](https://github.com/DurtyFree/awesome-gta6-multiplayer-modding) | index | `b58a9679fedd` | 2.3 MB | CC0 (LICENSE) | Tracker of multiplayer/co-op/script hooks/native dbs/tools with status — Discovery index (awesome RE index already held v66) |

## Attempted, NOT held / excluded (exact failures)

- **gta-6-decompile** https://github.com/q8j-dev/gta-6-decompile — status: catalogued_then_removed_over_300mb — HEAD 63a8050170fc, 589.8 MB file sum (>300MB rule, clone removed after cataloguing README/PROGRESS counts only): 441,667/441,667 functions covered, 168,684 exact, 75.08% avg similarity, 181,199 src files counted; matching decomp, no code copied
- **leonida-forge** https://github.com/leonidaforge/leonida-forge — status: removed_over_300mb_952mb
- **gta6-native-db** https://github.com/OnlyMoisties/gta6-native-db — status: excluded_removed_repo_notice_no_ai_agents — repo notice forbids AI-agent reading/handling; clone removed, data not used in wiring

## Parsed wiring facts (names/counts only, validated)

- SparkIV natives.json: 4721 entries, 61 namespaces, 4691 distinct named, confidence {'guess': 4600, 'likely': 89, 'confirmed': 32}. Top categories: [('PED', 666), ('VEHICLE', 510), ('TASK', 401), ('MISC', 388), ('ENTITY', 294), ('PLAYER', 259), ('SCRIPT', 216), ('AUDIO', 210), ('GRAPHICS', 168), ('WEAPON', 146)]
- Hash-db natives.tsv: 6831 rows, 67 namespaces, 4722 named rows.
- Covllld dump: 6820 natives, 6697 mutex / 123 lockless, unnamed (hash/RVA/arg hints only).
- OpenRAGE natives: 6740 natives, 0 named in snapshot, 1309395 total call sites; opcodes.json 545 entries vs 530 opcodes in PS5 decomp README (different counting: baked-operand variants).
- Decompiled scripts: 18 files, README function total 219,427, prog5 shared lib 94,934, 5,678,918 lines counted, 2765 distinct named native calls seen, 69.9% clean per README.
- StringsDatabase: 22 txt files, 1,176,062 lines counted (README claim 1,001,889 names / 98.25%). Namehash: {'confirmed.json': 7823, 'dictionary.json': 497914, 'exe.json': 4129}. Hash-db: {'tsv_files': 43, 'rows_counted': 1836208}.
- Format specs held: script (.zscript), anim/clip/IK/motion-matching, .zad, secondary-motion cloth/hair (.zsm, rsc_hair), bounds/collision, navmesh, shader SGD5 + RDNA2 disasm (forge9) + .fxdb DXIL/AGC (SparkIV), map .zmap/.ztyp, drawable/fragment, ttdb/.ttpf. Full doc lists in decomp_wiring.json.
- Action-relevant native names (ped task / vehicle / clothing / interior / weather / ground probe / anim / camera) mapped to So Real actions in decomp_wiring.json `so_real_action_wiring` — names only.

## Ranked wiring into So Real

1. **Native names/categories (SparkIV + hash-db) + ABI/counts (Covllld + OpenRAGE call sites):** the action vocabulary for So Real ped/vehicle/clothing/interior/weather/ground-probe systems, confidence-graded, no code copied.
2. **Format specs (Puyodead + Asset-Info + leonida-forge-research):** anim/IK/motion-matching, cloth/hair secondary motion, bounds, navmesh — exact-mesh collision/self-collision and walk/grounding reference.
3. **Shader route (forge9 RDNA2 disasm + SparkIV .fxdb + Puyodead SGD5):** wet reflective ground/sky/water/glass look reference, restore-exact.
4. **Explorers/exporters (Two-Play OpenRAGE, PercyStar/Percy6Stars, chomp, OpenSix x2, rpf9-explorer, ViceViewerVI, rage-tools-vi, 6to5m):** own-copy extraction/preview/export routes incl collision/navmesh/cloth/hair previews; pick per task, never run untrusted builds blindly — parent/owner call.
5. **World streamer reference (6stars x2):** LOD/vegetation/timecycle/weather/sky/ocean/minimap streaming design for district.
6. **Name resolution (StringsDatabase + namehash + hash-db):** archive paths + joaat field/struct names for every future pull.

## License warnings

- GPL repos: copyleft if code reused. MIT/Apache: attribution. No-license-root: do not reuse code without permission. Decompiled scripts: Rockstar copyright, no rights granted, research reference only. gta6-native-db excluded per its own no-AI-agents notice, clone removed, data unused.

— Muse Fringe
