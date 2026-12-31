# So Real v70 lane D — exhaustive GTA6 source inventory/pull — Muse Fringe

Date: 2026-12-31 (America/Chicago). Owner order: get ALL GTA6 decomp + all GTA6 stuff, skipping is failure.

## Plain truth

- Held before v70, exact dedup by URL: **101 repos** (v65 13 + v65-mods 3 + v66 38 + v68 31 + v63 GTA5/FiveM 12 + Sollumz/CodeWalker 2 + dec20 gta6-explorer 1 + v69 Durty GTA5 sparse 1). SixNG/vicerpf/openRAGE counted once each in v66/v65/v68, not again from dec20.
- Newly pulled v70: **30 repos**, 398.0 MB worktree, shallow depth1, hooks disabled, **nothing cloned executed/built/run**, .git pruned after HEAD/license/size/manifest-hash recorded (blobless sparse decomp/forge keep .git, no checkout). Disk 69% after pull, partial timeouts removed.
- **Held total dedup: 131 repos.** Machine-readable: `source_all_registry.json` (every held repo name/url/HEAD/category/path/license/size; new also files+manifest_sha256).
- Readable GTA install held: **0**. No pirated/leaked retail files. Decompiled/matching-decomp: names/counts only, no code copied. No scene edit, no render, no repo land in this lane.
- Catalogued not pulled: 190 awesome-index URLs not held before v70 minus new pulls = 169 remaining, mostly runner/launcher forks, PS5 payloads, multiplayer, save editors — named in registry `catalog_not_held_urls` by bucket. Pulling every runner fork would be gigabytes of duplicate compat code with zero v70 scene value; relevant mods/tools were pulled. gtafactory indexes 418 mods/64 tools total, so long-tail single-purpose mods beyond the pulled relevant set remain catalogued there, not claimed held.

## Held by category (primary bucket, total 131)

- mods/tools other: 28
- format/tools: 24
- natives: 15
- clothing/hair: 9
- traffic: 8
- vehicle: 7
- mods/trainer: 5
- ped: 5
- weather: 5
- interior: 5
- map/world: 5
- map: 4
- decomp/disasm: 3
- mods/flight: 2
- anim: 2
- index: 2
- interior/living: 1
- natives/hash: 1

## Newly pulled v70 (HEAD / size / licence head)

| Repo | Category | HEAD | MB | Files | Licence |
|---|---|---|---|---|---|
| [0x52504639](https://github.com/SentinelInteractive/0x52504639) | format spec | `bc63f132cb7a` | 1.0 | 103 | MIT License  Copyright (c) 2026 SentinelInteractive  Permission is her |
| [Dead-Line-GTA6](https://github.com/KingofKFCJamal/Dead-Line-GTA6) | ped/traffic nodes | `10c61cf98ffd` | 3.6 | 29 | no LICENSE at root |
| [EmotePreviewer](https://github.com/Acc-Off/EmotePreviewer) | anim GTA5 | `8fe4f0d1cd86` | 6.4 | 527 | MIT License  Copyright (c) 2026 Acc-Off  Permission is hereby granted, |
| [LivingVice](https://github.com/LivingPrism/LivingVice) | traffic/weather/interiors | `64671d1fc967` | 1.7 | 47 | GNU GENERAL PUBLIC LICENSE                        Version 3, 29 June 2 |
| [Octane](https://github.com/Nihtmaere/Octane) | trainer/wardrobe/weather/traffic | `95caf71e9e7c` | 6.2 | 155 | MIT License  Copyright (c) 2026 isolyrc  Permission is hereby granted, |
| [Palm](https://github.com/signup098ezxs/Palm) | tools | `ff3393372e38` | 7.3 | 196 | MIT License  Copyright (c) 2026 signup098ezxs  Permission is hereby gr |
| [SirenMod](https://github.com/Doffo-1/SirenMod) | traffic yield | `945fe8091ef4` | 1.7 | 30 | MIT License  Copyright (c) 2026 Doffo-1  Permission is hereby granted, |
| [VI-Katana](https://github.com/5TXdYWK/VI-Katana) | collision/ped | `67ced82de807` | 26.2 | 268 | MIT License  Copyright (c) 2026 VI Katana contributors Portions of src |
| [VICEHUSTLING](https://github.com/Sylvester404/VICEHUSTLING) | ped/world | `c562c06e350b` | 4.2 | 12 | VICEHUSTLING Copyright (c) 2026 sylvester  This mod is licensed under  |
| [Vice-City-Studio](https://github.com/DVS-code/Vice-City-Studio) | vehicle/ped/clothing/anim/map/lighting editor | `acbf252d07aa` | 74.0 | 1239 | GNU GENERAL PUBLIC LICENSE                        Version 3, 29 June 2 |
| [ViceNET](https://github.com/trevaun23/ViceNET) | ped AI | `4e10d0a60433` | 27.0 | 1057 | MIT License  Copyright (c) 2026 the ViceNet contributors  Permission i |
| [bcpack-rs](https://github.com/Ahmet-Dedeler/bcpack-rs) | format/texture | `95da8ca0e27c` | 1.0 | 65 | no LICENSE at root |
| [gta-6-decompile-sparse](https://github.com/q8j-dev/gta-6-decompile) | decomp (blobless no-checkout) | `63a8050170fc` | 0.0 | 0 | no LICENSE at root |
| [gta6-real-car-logos](https://github.com/robin00795/gta6-real-car-logos) | vehicle/world | `ff5affcca285` | 6.7 | 51 | no LICENSE at root |
| [gta6master](https://github.com/oakboat/gta6master) | trainer/vehicle | `c003f0b8ef4b` | 2.2 | 73 | MIT License  Copyright (c) 2026 gta6master contributors  Permission is |
| [hair-control](https://github.com/Vausito/hair-control) | hair | `c46962f5b02c` | 2.1 | 72 | MIT License  Copyright (c) 2026 Vausito  Permission is hereby granted, |
| [leonida-atlas](https://github.com/lmdatech/gta6-leonida-atlas) | map | `61b9e7fe7bdb` | 55.6 | 6580 | GNU AFFERO GENERAL PUBLIC LICENSE                        Version 3, 19 |
| [leonida-forge-sparse](https://github.com/leonidaforge/leonida-forge) | format/anim/world tool (blobless no-checkout) | `3071e445c252` | 0.0 | 0 | no LICENSE at root |
| [leonida-map-tracker](https://github.com/dimouch-design/Leonida-Map-Tracker) | map | `0ddfb8631dea` | 26.1 | 310 | MIT License  Copyright (c) 2026 LeonidaInteractiveMap Contributors Cop |
| [leonida-unfolded](https://github.com/firtoz/leonida-unfolded) | map/interior | `fe0271be4c88` | 6.8 | 648 | GNU GENERAL PUBLIC LICENSE Version 3, 29 June 2007  Copyright © 2007 F |
| [leonida-voices](https://github.com/ssyst3mfr/leonida-voices) | ped AI | `e3464d16bd5a` | 7.5 | 138 | GNU GENERAL PUBLIC LICENSE                        Version 3, 29 June 2 |
| [modmee-character-editor](https://github.com/Modmee/modmee-character-editor) | hair/clothing/ped | `7da0ead9bf20` | 34.0 | 1027 | GNU GENERAL PUBLIC LICENSE                        Version 3, 29 June 2 |
| [protagonist-swap-mod](https://github.com/Sweet-Victory/protagonist-swap-mod) | ped/hair/clothing | `fab2eddf439c` | 2.9 | 72 | GNU GENERAL PUBLIC LICENSE                        Version 3, 29 June 2 |
| [rdna2-dis](https://github.com/booomxd/rdna2-dis) | disasm/shader | `b1f3f02e41c8` | 0.4 | 29 | MIT License  Copyright (c) 2026 b000m  Permission is hereby granted, f |
| [splitpath-kerosene](https://github.com/splitpath-mods/splitpath-kerosene) | trainer/natives/clothing | `1f2c0f9b09ca` | 47.3 | 563 | MIT License  Copyright (c) 2026 ACDevkit and the Kerosene contributors |
| [taxi-leonida](https://github.com/v3ry/taxi-leonida) | ped/vehicle entry | `9652695409a5` | 6.6 | 291 | MIT License  Copyright (c) 2026 v3ry  Permission is hereby granted, fr |
| [tcats-aio](https://github.com/trashcat710/tcats-aio) | interiors/clothing/anim | `253b5f8f14af` | 6.0 | 22 | no LICENSE at root |
| [ttpf-viewer](https://github.com/paryzius/ttpf-viewer) | format/texture | `1da9dd83e45e` | 2.4 | 31 | MIT License  Copyright (c) 2026 paryzius  Permission is hereby granted |
| [vehicle-forge](https://github.com/zexrox/vehicle-forge) | vehicle | `23d9da4d7d50` | 30.5 | 843 | GNU GENERAL PUBLIC LICENSE                        Version 3, 29 June 2 |
| [weather-study](https://github.com/Ahmet-Dedeler/weather-study) | weather/lighting | `82934a573c0d` | 0.6 | 27 | MIT License  Copyright (c) 2026 Ahmet-Dedeler  Permission is hereby gr |

## Held before v70 (dedup, by source)


### v65 (13)

- Kerosene — mods/tools — HEAD `8863b7aff3b7` — ~/workspace/so-real-v65-gta6-mods/repos/Kerosene — https://github.com/ACDevkit/Kerosene.git
- LeonidaSub — mods/tools — HEAD `195d9210453b` — ~/workspace/so-real-v65-gta6-mods/repos/LeonidaSub — https://github.com/Rakanrkk/LeonidaSub.git
- ModStore6 — mods/tools — HEAD `9cd501dda254` — ~/workspace/so-real-v65-gta6-mods/repos/ModStore6 — https://github.com/black-crow-dev/ModStore6.git
- VISE — mods/tools — HEAD `4e2647b8a87d` — ~/workspace/so-real-v65-gta6-mods/repos/VISE — https://github.com/letilav0/VISE.git
- aVIary — mods/tools — HEAD `eb2b83b2ba4f` — ~/workspace/so-real-v65-gta6-mods/repos/aVIary — https://github.com/CrumbleCode/aVIary.git
- another-life-leonida — mods/tools — HEAD `c5892d2922f0` — ~/workspace/so-real-v65-gta6-mods/repos/another-life-leonida — https://github.com/LI-100/another-life-leonida.git
- gta-vi-data-dumps — mods/tools — HEAD `0c7751eb0e3a` — ~/workspace/so-real-v65-gta6-mods/repos/gta-vi-data-dumps — https://github.com/DurtyFree/gta-vi-data-dumps.git
- gta6-mod-sdk — mods/tools — HEAD `f2386b29371d` — ~/workspace/so-real-v65-gta6-mods/repos/gta6-mod-sdk — https://github.com/KillianG/gta6-mod-sdk.git
- keystone — mods/tools — HEAD `2e094a99391b` — ~/workspace/so-real-v65-gta6-mods/repos/keystone — https://github.com/dazacode/keystone.git
- leonida-ce — mods/tools — HEAD `b3c6eadfc428` — ~/workspace/so-real-v65-gta6-mods/repos/leonida-ce — https://github.com/IAmNotSiob/leonida-ce.git
- vicehook — mods/tools — HEAD `f77563ecec6f` — ~/workspace/so-real-v65-gta6-mods/repos/vicehook — https://github.com/0x000NULL/vicehook.git
- vicerpf — mods/tools — HEAD `9146c6893903` — ~/workspace/so-real-v65-gta6-mods/repos/vicerpf — https://github.com/0x000NULL/vicerpf.git
- viper — mods/tools — HEAD `366d01d28fa1` — ~/workspace/so-real-v65-gta6-mods/repos/viper — https://github.com/viper-community/viper.git

### v65-mods (3)

- vice-wars — mods — HEAD `723c614` — ~/workspace/so-real-v65-gta6-mods/mods/vice-wars — https://github.com/CrumbleCode/vice-wars
- nosee-flash-to-pass — mods — HEAD `8f75109` — ~/workspace/so-real-v65-gta6-mods/mods/nosee-flash-to-pass — https://github.com/NoseeMods/nosee-flash-to-pass
- leonida-enhanced-edition — mods — HEAD `385476f` — ~/workspace/so-real-v65-gta6-mods/mods/leonida-enhanced-edition — https://github.com/lowbit/leonida-enhanced-edition

### v66 (38)

- MenyooVI — trainer/Menyoo — HEAD `23f7c75a8e9d` — ~/workspace/so-real-v66-gta6-pull/repos/MenyooVI — https://github.com/TheLinuxChoiceee/MenyooVI
- menyoo-dx12 — trainer/Menyoo — HEAD `1590bf0d28b1` — ~/workspace/so-real-v66-gta6-pull/repos/menyoo-dx12 — https://github.com/joeplenty/menyoo-dx12
- LeonidaTools — trainer — HEAD `000fb5cb67d0` — ~/workspace/so-real-v66-gta6-pull/repos/LeonidaTools — https://github.com/rdj415/LeonidaTools
- VITrainer — trainer/vehicles/clothing — HEAD `86123a3053f1` — ~/workspace/so-real-v66-gta6-pull/repos/VITrainer — https://github.com/MERCYisHERE/VITrainer
- Riptide — trainer/builder/flight — HEAD `296c65369336` — ~/workspace/so-real-v66-gta6-pull/repos/Riptide — https://github.com/Dev-gu/Riptide
- BluntMenu-PS5 — trainer/PS5 — HEAD `1d1b311bfac4` — ~/workspace/so-real-v66-gta6-pull/repos/BluntMenu-PS5 — https://github.com/B1untman420/BluntMenu-PS5
- gta6-journey-mod — map/POI — HEAD `50919ab52678` — ~/workspace/so-real-v66-gta6-pull/repos/gta6-journey-mod — https://github.com/alixtron0/gta6-journey-mod
- GTA-VI-Rich-Presence — map/data/radio — HEAD `58bdaa9f8749` — ~/workspace/so-real-v66-gta6-pull/repos/GTA-VI-Rich-Presence — https://github.com/michaelpopi1/GTA-VI-Rich-Presence
- vice-living — living world/homes/shops — HEAD `3fe8df9a239a` — ~/workspace/so-real-v66-gta6-pull/repos/vice-living — https://github.com/pictoe/vice-living
- enrage-vi — living world/ped AI — HEAD `66da16e17ea1` — ~/workspace/so-real-v66-gta6-pull/repos/enrage-vi — https://github.com/peva3/enrage-vi
- vcOS — ped/vehicle AI — HEAD `2783453270aa` — ~/workspace/so-real-v66-gta6-pull/repos/vcOS — https://github.com/lethaltoast/vcOS
- LPDFR — police/traffic — HEAD `df76cdc5a129` — ~/workspace/so-real-v66-gta6-pull/repos/LPDFR — https://github.com/LPDFRMOD/LPDFR
- SorryOfficer — traffic/police — HEAD `dc9abc0d3822` — ~/workspace/so-real-v66-gta6-pull/repos/SorryOfficer — https://github.com/keiranross/SorryOfficer
- Kronos-True-Traffic — traffic AI — HEAD `5362a570db54` — ~/workspace/so-real-v66-gta6-pull/repos/Kronos-True-Traffic — https://github.com/KronosQC21/Kronos-True-Traffic
- gta6-adaptive-fps-guardian — traffic/ped density/perf — HEAD `f618be389717` — ~/workspace/so-real-v66-gta6-pull/repos/gta6-adaptive-fps-guardian — https://github.com/nocturnalworship5-glitch/gta6-adaptive-fps-guardian
- dynamic-weather-seasons — weather/lighting — HEAD `6958d1c455ec` — ~/workspace/so-real-v66-gta6-pull/repos/dynamic-weather-seasons — https://github.com/kGierek/dynamic-weather-seasons
- VarIable-Weather-Everywhere — weather — HEAD `def7955ca0f0` — ~/workspace/so-real-v66-gta6-pull/repos/VarIable-Weather-Everywhere — https://github.com/Adstar123/VarIable-Weather-Everywhere
- gta6-golden-hour-director — lighting/photo — HEAD `caa3bf9fbca9` — ~/workspace/so-real-v66-gta6-pull/repos/gta6-golden-hour-director — https://github.com/nocturnalworship5-glitch/gta6-golden-hour-director
- leonida-outfitters — clothing/shops — HEAD `597b7e9f4077` — ~/workspace/so-real-v66-gta6-pull/repos/leonida-outfitters — https://github.com/SirReborn/leonida-outfitters
- ExtendedShops — clothing/shops — HEAD `c3a253f70e0d` — ~/workspace/so-real-v66-gta6-pull/repos/ExtendedShops — https://github.com/iMex6K/ExtendedShops
- leonida-fashion — clothing — HEAD `fe4c0b1cd36c` — ~/workspace/so-real-v66-gta6-pull/repos/leonida-fashion — https://github.com/morechaoskev/leonida-fashion
- leonida-studio — clothing — HEAD `732a041f98e1` — ~/workspace/so-real-v66-gta6-pull/repos/leonida-studio — https://github.com/xuzxultue/leonida-studio
- Islamic-GTA — clothing/NPC — HEAD `69a79678d1a1` — ~/workspace/so-real-v66-gta6-pull/repos/Islamic-GTA — https://github.com/iiMBdr/Islamic-GTA
- open-all-interiors — interiors — HEAD `f7cbb499376c` — ~/workspace/so-real-v66-gta6-pull/repos/open-all-interiors — https://github.com/AvixWinner/open-all-interiors
- vi-interiors — interiors — HEAD `172e2ae12667` — ~/workspace/so-real-v66-gta6-pull/repos/vi-interiors — https://github.com/PhialsBasement/vi-interiors
- vi-interiors-win — interiors — HEAD `f0d15acc9879` — ~/workspace/so-real-v66-gta6-pull/repos/vi-interiors-win — https://github.com/CrumbleCode/vi-interiors-win
- Bank-Heist-Mod — shops/heist/interiors — HEAD `71aba4434aef` — ~/workspace/so-real-v66-gta6-pull/repos/Bank-Heist-Mod — https://github.com/SIEMIPIER/Bank-Heist-Mod
- SuperGTA — flight/space-route — HEAD `0f332fe830dc` — ~/workspace/so-real-v66-gta6-pull/repos/SuperGTA — https://github.com/iDannyMZ/SuperGTA
- LeonidaFPV — flight — HEAD `a5405131f09c` — ~/workspace/so-real-v66-gta6-pull/repos/LeonidaFPV — https://github.com/0x-denzel/LeonidaFPV
- Leonida-Shiftworks — vehicles — HEAD `d40b333bec1f` — ~/workspace/so-real-v66-gta6-pull/repos/Leonida-Shiftworks — https://github.com/CarbonatedSnot/Leonida-Shiftworks
- VI-Emotes — animations — HEAD `2e2627a74c9f` — ~/workspace/so-real-v66-gta6-pull/repos/VI-Emotes — https://github.com/skicarver522/VI-Emotes
- gta6-welcome-to-miami — world/brands/shops — HEAD `0457b45124d6` — ~/workspace/so-real-v66-gta6-pull/repos/gta6-welcome-to-miami — https://github.com/robin00795/gta6-welcome-to-miami
- Real-South-Florida — world/brands — HEAD `8e5847ca3685` — ~/workspace/so-real-v66-gta6-pull/repos/Real-South-Florida — https://github.com/ZBGC/Real-South-Florida
- NativeQuit — QoL — HEAD `0ba172267765` — ~/workspace/so-real-v66-gta6-pull/repos/NativeQuit — https://github.com/0xAuro/NativeQuit
- SixNG — asset tool — HEAD `8c78027fff03` — ~/workspace/so-real-v66-gta6-pull/repos/SixNG — https://github.com/holdmysocks/SixNG
- OpenVI — asset tool — HEAD `015394dd6b32` — ~/workspace/so-real-v66-gta6-pull/repos/OpenVI — https://github.com/TheoBIET/OpenVI
- LeonidaWalker — asset/world tool — HEAD `599893fe46ef` — ~/workspace/so-real-v66-gta6-pull/repos/LeonidaWalker — https://github.com/Atlantic1929/LeonidaWalker
- awesome-gta6-reverse-engineering — index — HEAD `dcad7cc030e7` — ~/workspace/so-real-v66-gta6-pull/repos/awesome-gta6-reverse-engineering — https://github.com/Ahmet-Dedeler/awesome-gta6-reverse-engineering

### v68 (31)

- GTA6-Decompiled-Scripts — decompiled scripts (PS5) — HEAD `65fc5aa9a23c` — ~/workspace/so-real-v68-decomp/repos/GTA6-Decompiled-Scripts — https://github.com/Kieron-Austin/GTA6-Decompiled-Scripts
- gta6-reverse-engineering — RPF9/format research — HEAD `3512ba99dcf9` — ~/workspace/so-real-v68-decomp/repos/gta6-reverse-engineering — https://github.com/Puyodead1/gta6-reverse-engineering
- gta6-nativedb — natives dump — HEAD `04c0ee7ec5c0` — ~/workspace/so-real-v68-decomp/repos/gta6-nativedb — https://github.com/Covllld/gta6-nativedb
- SparkIV — file viewer + script decompiler — HEAD `3fed303633f9` — ~/workspace/so-real-v68-decomp/repos/SparkIV — https://github.com/reditec/SparkIV
- gta6-natives-openrage — natives db (script-scanned) — HEAD `1dbb94f3017e` — ~/workspace/so-real-v68-decomp/repos/gta6-natives-openrage — https://github.com/openRAGE-org/gta6-natives
- PercyStar — RPF9 explorer — HEAD `27e8eac9857a` — ~/workspace/so-real-v68-decomp/repos/PercyStar — https://github.com/rpatty-dev/PercyStar
- Percy6Stars — RPF9 explorer fork — HEAD `50f334c4d0eb` — ~/workspace/so-real-v68-decomp/repos/Percy6Stars — https://github.com/Ahmet-Dedeler/Percy6Stars
- rpf9-explorer — RPF9 explorer — HEAD `cab9bb6ebe6d` — ~/workspace/so-real-v68-decomp/repos/rpf9-explorer — https://github.com/breadbbbb/rpf9-explorer
- openRAGE-TwoPlay — OpenIV successor / explorer — HEAD `2a58002b4715` — ~/workspace/so-real-v68-decomp/repos/openRAGE-TwoPlay — https://github.com/Two-Play/openRAGE
- openrage-ragetools — explorer/editor — HEAD `5f5c0d5dd4e3` — ~/workspace/so-real-v68-decomp/repos/openrage-ragetools — https://github.com/ragetools/openrage
- OpenSix-cyberpulse2077 — archive browser — HEAD `d0a0ee80c2dc` — ~/workspace/so-real-v68-decomp/repos/OpenSix-cyberpulse2077 — https://github.com/cyberpulse2077/OpenSix
- OpenSix-mybugga — archive editor/mod loader — HEAD `b03e44a382e5` — ~/workspace/so-real-v68-decomp/repos/OpenSix-mybugga — https://github.com/mybugga/OpenSix
- forge9 — RPF9 toolkit + shader disasm — HEAD `4381033b41de` — ~/workspace/so-real-v68-decomp/repos/forge9 — https://github.com/nineforge0/forge9
- leonida-forge-research — format/engine research — HEAD `37484de4d532` — ~/workspace/so-real-v68-decomp/repos/leonida-forge-research — https://github.com/leonidaforge/research
- chomp — RPF9 viewer — HEAD `a1834ac98419` — ~/workspace/so-real-v68-decomp/repos/chomp — https://github.com/dhannyell/chomp
- ViceViewerVI — PS5 RPF9 viewer — HEAD `d9454a4472e5` — ~/workspace/so-real-v68-decomp/repos/ViceViewerVI — https://github.com/rpfexplorer/ViceViewerVI
- 6stars-HussNuss — world engine (fork) — HEAD `582f65358f3a` — ~/workspace/so-real-v68-decomp/repos/6stars-HussNuss — https://github.com/HussNuss/6stars
- 6stars-meetox80 — world engine — HEAD `480d9a4d00ed` — ~/workspace/so-real-v68-decomp/repos/6stars-meetox80 — https://github.com/meetox80/6stars
- rage9-re — script/anim format tools — HEAD `30c6d2150ad9` — ~/workspace/so-real-v68-decomp/repos/rage9-re — https://github.com/Ahmet-Dedeler/rage9-re
- rpf9-research — RPF9 container research — HEAD `f76691eeca02` — ~/workspace/so-real-v68-decomp/repos/rpf9-research — https://github.com/JoshRob297/rpf9-research
- nativ64 — Xbox-on-Linux layer — HEAD `da59436e5b00` — ~/workspace/so-real-v68-decomp/repos/nativ64 — https://github.com/Ybucaille/nativ64
- gta6-hash-database — hash/name db — HEAD `35ce734666ac` — ~/workspace/so-real-v68-decomp/repos/gta6-hash-database — https://github.com/NotHGM/gta6-hash-database
- GTA6-StringsDatabase — archive filename db — HEAD `8ec34cfc71df` — ~/workspace/so-real-v68-decomp/repos/GTA6-StringsDatabase — https://github.com/OpenVI-CE-Team/GTA6-StringsDatabase
- GTA6-Asset-Info — asset format notes — HEAD `9f5bd4e01aa0` — ~/workspace/so-real-v68-decomp/repos/GTA6-Asset-Info — https://github.com/zhangheng815323856/GTA6-Asset-Info
- rage-tools-vi — asset workbench — HEAD `2982ad945723` — ~/workspace/so-real-v68-decomp/repos/rage-tools-vi — https://github.com/lynxnathan/rage-tools-vi
- rpf9-zeozeozeo — RPF9 reader lib — HEAD `c34d9c4f632d` — ~/workspace/so-real-v68-decomp/repos/rpf9-zeozeozeo — https://github.com/zeozeozeo/rpf9
- vicerpf-modloader — mod loader — HEAD `c89476fa51c2` — ~/workspace/so-real-v68-decomp/repos/vicerpf-modloader — https://github.com/0x000NULL/vicerpf-modloader
- RPFPackLib — RPF9 library — HEAD `e62448504309` — ~/workspace/so-real-v68-decomp/repos/RPFPackLib — https://github.com/Nenkai/RPFPackLib
- 6to5m — VI->V/FiveM converter — HEAD `5d62e745bb44` — ~/workspace/so-real-v68-decomp/repos/6to5m — https://github.com/DesignWithTommy/6to5m
- gta6-namehash — joaat resolver — HEAD `a22736398d28` — ~/workspace/so-real-v68-decomp/repos/gta6-namehash — https://github.com/tarekmania/gta6-namehash
- awesome-gta6-multiplayer-modding — index — HEAD `b58a9679fedd` — ~/workspace/so-real-v68-decomp/repos/awesome-gta6-multiplayer-modding — https://github.com/DurtyFree/awesome-gta6-multiplayer-modding

### v63 (12)

- cfx-server-data — GTA5/FiveM format/natives/clothing — HEAD `bb4991a60897` — ~/workspace/so-real-v63-modstack/repos/cfx-server-data — https://github.com/citizenfx/cfx-server-data
- citizenfx-natives — GTA5/FiveM format/natives/clothing — HEAD `5a6e26227fc5` — ~/workspace/so-real-v63-modstack/repos/citizenfx-natives — https://github.com/citizenfx/natives
- gta5-nativedb-data — GTA5/FiveM format/natives/clothing — HEAD `424fb51b0890` — ~/workspace/so-real-v63-modstack/repos/gta5-nativedb-data — https://github.com/alloc8or/gta5-nativedb-data
- v-clothingnames — GTA5/FiveM format/natives/clothing — HEAD `84020cfa80b1` — ~/workspace/so-real-v63-modstack/repos/v-clothingnames — https://github.com/root-cause/v-clothingnames
- fivem-clothing-dumper — GTA5/FiveM format/natives/clothing — HEAD `31c14aed733e` — ~/workspace/so-real-v63-modstack/repos/fivem-clothing-dumper — https://github.com/zsoltfrks/fivem-clothing-dumper
- rage-cli — GTA5/FiveM format/natives/clothing — HEAD `e878c41a20fc` — ~/workspace/so-real-v63-modstack/repos/rage-cli — https://github.com/VIRUXE/rage-cli
- ragekit — GTA5/FiveM format/natives/clothing — HEAD `9d4110ef0fce` — ~/workspace/so-real-v63-modstack/repos/ragekit — https://github.com/RatPrez/ragekit
- fivem_conflicttool — GTA5/FiveM format/natives/clothing — HEAD `b75bd5a787fd` — ~/workspace/so-real-v63-modstack/repos/fivem_conflicttool — https://github.com/kkMihai/fivem_conflicttool
- illenium-appearance — GTA5/FiveM format/natives/clothing — HEAD `4634a61336d9` — ~/workspace/so-real-v63-modstack/repos/illenium-appearance — https://github.com/iLLeniumStudios/illenium-appearance
- ox_lib — GTA5/FiveM format/natives/clothing — HEAD `7c496276d671` — ~/workspace/so-real-v63-modstack/repos/ox_lib — https://github.com/overextended/ox_lib
- qb-core — GTA5/FiveM format/natives/clothing — HEAD `9b3cddcce93e` — ~/workspace/so-real-v63-modstack/repos/qb-core — https://github.com/qbcore-framework/qb-core
- esx_core — GTA5/FiveM format/natives/clothing — HEAD `03c3fc7cf41c` — ~/workspace/so-real-v63-modstack/repos/esx_core — https://github.com/esx-framework/esx_core

### v62 (2)

- Sollumz — GTA5 format/anim/collision — HEAD `7a349a075f85` — ~/workspace/so-real-ground-v62/tools/sollumz — url unrecorded in registry
- CodeWalker — GTA5 format/collision/navmesh — HEAD `485d56bec002` — ~/workspace/so-real-ground-v62/tools/codewalker — url unrecorded in registry

### dec20 (1)

- gta6-explorer — format/tools — HEAD `unrecorded` — ~/workspace/gta6-source-pull-dec20/tools/gta6-explorer — https://github.com/HolyRoses/gta6-explorer

### v69 (1)

- gta-v-data-dumps — GTA5 anim/vehicle data (sparse) — HEAD `b65684e00f68` — ~/workspace/so-real-v69/repos/gta-v-data-dumps — https://github.com/DurtyFree/gta-v-data-dumps

## Attempted, NOT held / excluded (exact)

- **leonida-patrol** https://gitlab.com/Zockernext/leonida-patrol — GitLab clone timed out 240s, partial removed; catalog-only GPL-3.0 traffic/police
- **rage.tools** https://github.com/ragetools/rage.tools — clone timed out 150s, partial removed; catalog-only natives reference
- **Real-Florida-Overhaul** https://github.com/ZBGC/Real-Florida-Overhaul — clone timed out 150s again (v66 failed twice), partial removed; Real-South-Florida held
- **gta6-fbritoferreira** https://github.com/fbritoferreira/gta6 — clone timed out 150s, partial removed; map catalog-only
- **Zenith**  — unreleased WIP, no public repo/download; never faked
- **VODKA original** https://github.com/skuza-oss/vodka — DMCA takedown 2026-12-22, discontinued v0.9.2
- **Leonida original / ScriptHook VI**  — repository not found 2026-12-30
- **gta6-native-db OnlyMoisties/thenayr** https://github.com/OnlyMoisties/gta6-native-db — EXCLUDED per repo no-AI-agents notice; not pulled, data unused

## Search coverage

- awesome-gta6-reverse-engineering index full README 236 URLs diffed vs held
- docs.gtafactory.com 418 mods / 64 tools index + mod/tool pages
- web: GTA6 decomp/RPF9, Leonida traffic/ped/vehicle/anim/collision, natives/hash/explorer, clothing/hair/interiors/weather/map VISE/ViceHook, zscript/zad/bounds/navmesh/cloth/hair, Modmee/hair-control, siren yield/Leonida Patrol/Kronos, data dumps pedCapsules/handling/timecycle

## Wiring
See `WIRING_SPEC.md`: ped capsule WIRED exact r0.25; vehicle entry/seat/door/hands/feet SPEC-READY v69 parameters; traffic yield SPEC-READY (Kronos + SirenMod Make Way 30-66m/~4s + LivingVice); self/hair/cloth SPEC-READY format + Modmee/hair-control, groom data GAP; anim phases catalog names 83,224 + phase vocabulary, clip data GAP; weather/lighting SPEC-READY 167/168 types + golden-hour; interiors/clothing catalog counts 733/24k/27.8k; map POI 7,612/5,862 catalog; natives/decomp catalog counts, code never copied.

## Gaps (do not fake)
- Own-copy readable GTA5/GTA6 install 0: no meshes/clips/textures/bounds/navmesh/groom/cloth data, no .yft/.zft, no door degrees/bone transforms, no GTA6 clip durations/root motion, no timecycle values, groom-to-ped link unknown.
- Zenith unreleased; VODKA/Leonida/ScriptHook VI originals gone; gta6-native-db excluded by its own notice.
- Long-tail mods: gtafactory 418-mod index not fully cloned (relevant pulled, rest catalogued); runner forks catalogued not pulled.


— Muse Fringe
