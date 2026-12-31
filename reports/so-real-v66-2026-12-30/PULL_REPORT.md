# So Real v66 lane A — NEW actual GTA6 community mods pulled beyond v65

Date checked: 2026-12-30 (America/Chicago)  
Signed: Muse Fringe

## Plain truth first

- Shallow clones (`--depth 1 --no-tags`) only. **Nothing cloned was executed, built, installed, or run.** Text/JSON/license heads read only. Not landed to GitHub — parent lands registry/report only; clones stay local in `repos/` (hash/HEAD registry, same as v65).
- These are mods/tools for unofficial community PC runners of GTA VI build **1.0.2.1** (VISE/ViceHook etc. already held in v65). No Rockstar game files claimed. A runner + own game copy is required in-game; So Real wiring = data/catalogs/systems/design reference reskinned under So Real direction, respecting each license.
- **Zenith spacewalk: still unreleased WIP, no download, no GitHub** (rechecked 2026-12-30, gtavi-mods.net guide updated Dec 30). Never faked, no parity substitute labelled as Zenith. SuperGTA/LeonidaFPV flight below are separate actual mods, not Zenith.
- **38 new repos held**, 1627.0 MB on disk incl. `.git`. Machine-readable: `registry.json`.

## Held (HEAD verified at clone via ls-remote + .git ref read)

| Repo | Category | HEAD | Size | License | What it wires into So Real |
|---|---|---|---|---|---|
| [MenyooVI](https://github.com/TheLinuxChoiceee/MenyooVI) | trainer/Menyoo | `23f7c75a8e9d` | 26.9 MB | no LICENSE file at root (check README; do not reuse code without permission) | Wardrobe/ped/vehicle spawner, 1,400+ teleports incl interiors, traffic/ped density; spooner-style scene staging reference |
| [menyoo-dx12](https://github.com/joeplenty/menyoo-dx12) | trainer/Menyoo | `1590bf0d28b1` | 27.9 MB | MIT | DX12 overlay trainer, 6-DOF object spooner, 27,400 mod-shop parts, weather/time, co-op; scene-placement + vehicle-customs wiring |
| [LeonidaTools](https://github.com/rdj415/LeonidaTools) | trainer | `000fb5cb67d0` | 16.6 MB | MIT | 1,414 landmarks, 329 vehicles, 289 weapons, wardrobe catalog, 1,424 scenario animations, NPC director, weather/traffic |
| [VITrainer](https://github.com/MERCYisHERE/VITrainer) | trainer/vehicles/clothing | `86123a3053f1` | 261.9 MB | GPL-3.0 (see file for or-later) | Vehicle handling/customs, character/wardrobe, camera/graphics, integrated emotes/trunk wardrobe/manual transmission |
| [Riptide](https://github.com/Dev-gu/Riptide) | trainer/builder/flight | `296c65369336` | 133.4 MB | MIT | Builder Mode free-cam map builder, spawner previews, superhuman flight, 1,400+ teleports, world effects (built on Kerosene) |
| [BluntMenu-PS5](https://github.com/B1untman420/BluntMenu-PS5) | trainer/PS5 | `1d1b311bfac4` | 6.4 MB | MIT | PS5 story menu: superhero powers, vehicle mods, crew/bodyguards, model changer; reference only for So Real (jailbroken PS5 route) |
| [gta6-journey-mod](https://github.com/alixtron0/gta6-journey-mod) | map/POI | `50919ab52678` | 2.9 MB | MIT | 7,612 POIs, interactive map/minimap, guided journeys, AI auto-drive to road nodes, safe teleport; POI dataset wiring |
| [GTA-VI-Rich-Presence](https://github.com/michaelpopi1/GTA-VI-Rich-Presence) | map/data/radio | `58bdaa9f8749` | 34.7 MB | GPL-3.0 (see file for or-later) | 160 polygon map regions, 2,051 places, 323 exact vehicle names/hashes, 25 radio stations, 167 weather types; data catalogs |
| [vice-living](https://github.com/pictoe/vice-living) | living world/homes/shops | `3fe8df9a239a` | 41.4 MB | no LICENSE file at root (check README; do not reuse code without permission) | 125 homes, 140 garages, 613 businesses, 4,133 furniture, 361 vehicles, 7,900+ clothes, pets, Character Creator; eat/sleep/shop/live loop |
| [enrage-vi](https://github.com/peva3/enrage-vi) | living world/ped AI | `66da16e17ea1` | 1.4 MB | MIT | Nemesis system: named NPCs, grudges, crews/gangs/hideouts, phone app; ped memory/AI wiring (alpha) |
| [vcOS](https://github.com/lethaltoast/vcOS) | ped/vehicle AI | `2783453270aa` | 152.8 MB | no LICENSE file at root (check README; do not reuse code without permission) | WAiNK ped profiler + vehicle hacks, RC drive with native steering, eject/spin; ped/vehicle interaction wiring |
| [LPDFR](https://github.com/LPDFRMOD/LPDFR) | police/traffic | `df76cdc5a129` | 15.6 MB | GPL-3.0 (see file for or-later) | LSPDFR-style police: agencies/uniforms/patrol cars, 35 call types, traffic stops, MDT; police/traffic AI wiring |
| [SorryOfficer](https://github.com/keiranross/SorryOfficer) | traffic/police | `dc9abc0d3822` | 0.3 MB | GPL-3.0 (see file for or-later) | Police pull-overs for speeding/red lights, tickets, extra patrols; traffic-law AI |
| [Kronos-True-Traffic](https://github.com/KronosQC21/Kronos-True-Traffic) | traffic AI | `5362a570db54` | 4.2 MB | MIT | Smarter drivers: yield to sirens, signal lane changes, crash/weather/night reactions, personalities, density/speed controls |
| [gta6-adaptive-fps-guardian](https://github.com/nocturnalworship5-glitch/gta6-adaptive-fps-guardian) | traffic/ped density/perf | `f618be389717` | 1.8 MB | MIT | Tiered traffic/ped density shedding by frame time; keeps streets populated at target FPS |
| [dynamic-weather-seasons](https://github.com/kGierek/dynamic-weather-seasons) | weather/lighting | `6958d1c455ec` | 10.0 MB | GPL-3.0 (see file for or-later) | Dynamic weather + seasons (Florida overhaul), 168 weather types, native snow, rain fix; weather system wiring |
| [VarIable-Weather-Everywhere](https://github.com/Adstar123/VarIable-Weather-Everywhere) | weather | `def7955ca0f0` | 0.6 MB | GPL-3.0 (see file for or-later) | Weather spells: clouds/fog/rain/thunder/tropical storm/hurricane timed on game clock + story season |
| [gta6-golden-hour-director](https://github.com/nocturnalworship5-glitch/gta6-golden-hour-director) | lighting/photo | `caa3bf9fbca9` | 2.9 MB | MIT | 8 curated looks, golden-hour/neon wet-street RT reflections boost, daylight pacing, 6-DoF photo studio; restore-exact look reference |
| [leonida-outfitters](https://github.com/SirReborn/leonida-outfitters) | clothing/shops | `597b7e9f4077` | 60.4 MB | Source-available, all rights reserved (SirReborn) | 24,000+ NPC clothes, 2,300 outfits, 2,100 salon, 1,500 tattoos; Wardrobe Studio + Immersive stores/Ocean Beach shop |
| [ExtendedShops](https://github.com/iMex6K/ExtendedShops) | clothing/shops | `c3a253f70e0d` | 98.9 MB | PolyForm Strict 1.0.0 (noncommercial/no-distribution style; check terms) | 5,000+ NPC styles, 27,800+ clothing pieces in game's own barber/tattoo/nail/clothing shops, play as 100+ story characters |
| [leonida-fashion](https://github.com/morechaoskev/leonida-fashion) | clothing | `fe4c0b1cd36c` | 9.9 MB | GPL-3.0 (see file for or-later) | F3 wardrobe: clothes/hair/tattoos/jewelry/hats, outfit save, body shape, become 2,432 peds/261 animals |
| [leonida-studio](https://github.com/xuzxultue/leonida-studio) | clothing | `732a041f98e1` | 53.9 MB | no LICENSE file at root (check README; do not reuse code without permission) | Print/logo editor for Jason/Lucia clothes live in game via VISE; custom clothing graphics |
| [Islamic-GTA](https://github.com/iiMBdr/Islamic-GTA) | clothing/NPC | `69a79678d1a1` | 6.7 MB | MIT | Location-aware NPC outfit replacement at spawn range (beach/club/city/rural contexts); NPC wardrobe-context wiring |
| [open-all-interiors](https://github.com/AvixWinner/open-all-interiors) | interiors | `f7cbb499376c` | 0.3 MB | GPL-3.0 (see file for or-later) | Unlocks 733 story interiors, auto door unlock, weapons indoors, interior teleport menu (VISE Luau) |
| [vi-interiors](https://github.com/PhialsBasement/vi-interiors) | interiors | `172e2ae12667` | 2.3 MB | GPL-3.0 (see file for or-later) | Community-made enterable interiors, one JSON each, real doors no loading (PengVIn); interior definition format |
| [vi-interiors-win](https://github.com/CrumbleCode/vi-interiors-win) | interiors | `f0d15acc9879` | 123.0 MB | GPL-3.0 (see file for or-later) | Windows vi-interiors: homes/hotel/church/motel interiors with residents/furniture, addon-pack loader; enterable-building wiring |
| [Bank-Heist-Mod](https://github.com/SIEMIPIER/Bank-Heist-Mod) | shops/heist/interiors | `71aba4434aef` | 52.3 MB | Custom Bank Heist Mod License (credit required) | 8 bank vaults + Sinfrontera National Bank heist: alarm/CCTV/drill/guards; interior mission wiring |
| [SuperGTA](https://github.com/iDannyMZ/SuperGTA) | flight/space-route | `0f332fe830dc` | 5.1 MB | no LICENSE file at root (check README; do not reuse code without permission) | Superhero flight to 1,200 mph, levitate/launch, grab/throw, heat vision; flight movement reference (NOT Zenith) |
| [LeonidaFPV](https://github.com/0x-denzel/LeonidaFPV) | flight | `a5405131f09c` | 202.5 MB | GPL-3.0 (see file for or-later) | FPV quadcopter/fixed-wing flight sim in GTA VI, Betaflight/INAV physics, OSD, replay |
| [Leonida-Shiftworks](https://github.com/CarbonatedSnot/Leonida-Shiftworks) | vehicles | `d40b333bec1f` | 8.8 MB | MIT | Real manual transmission/clutch/stalling/rev-matching per-vehicle gearboxes inside game's gearbox update |
| [VI-Emotes](https://github.com/skicarver522/VI-Emotes) | animations | `2e2627a74c9f` | 4.8 MB | MIT | Emote wheel + custom skeletal pose engine, sync up to 500 NPCs party mode; animation/pose wiring |
| [gta6-welcome-to-miami](https://github.com/robin00795/gta6-welcome-to-miami) | world/brands/shops | `0457b45124d6` | 6.8 MB | no LICENSE file at root (check README; do not reuse code without permission) | Real Miami/Florida brands: restaurants, malls/stores, billboards, Nike store interior/exterior, clothing brands |
| [Real-South-Florida](https://github.com/ZBGC/Real-South-Florida) | world/brands | `8e5847ca3685` | 57.3 MB | MIT | Real South Florida places/signs/brands pack (part of Real Florida line) |
| [NativeQuit](https://github.com/0xAuro/NativeQuit) | QoL | `0ba172267765` | 5.1 MB | GPL-3.0 (see file for or-later) | Clean pause-menu quit to desktop |
| [SixNG](https://github.com/holdmysocks/SixNG) | asset tool | `8c78027fff03` | 19.7 MB | GPL-3.0 (see file for or-later) | RPF9 explorer: streams map 3D, exports models/textures/rigged characters/animations GLB, hair Alembic, outfit builder, cloth/hair physics preview |
| [OpenVI](https://github.com/TheoBIET/OpenVI) | asset tool | `015394dd6b32` | 23.2 MB | GPL-3.0 (see file for or-later) | OpenIV-style RPF9 explorer, CodeWalker-like 3D world viewer (water/weather/shadows), outfit editor 2,900 peds |
| [LeonidaWalker](https://github.com/Atlantic1929/LeonidaWalker) | asset/world tool | `599893fe46ef` | 141.8 MB | MIT | Streams Xbox map 3D: LODs/interiors/volumetric clouds/weather/water/RT shadows, clothes/hair browser, OBJ/GLB/PNG export |
| [awesome-gta6-reverse-engineering](https://github.com/Ahmet-Dedeler/awesome-gta6-reverse-engineering) | index | `dcad7cc030e7` | 2.5 MB | CC0-1.0 | Curated index of GTA VI RE tools/mods/multiplayer; discovery source for this pull |

## Attempted, NOT held (exact failures)

- **Zenith**  — unreleased WIP, no public download/GitHub as of 2026-12-30; never faked
- **leonida-patrol** https://github.com/Zockernext/leonida-patrol — Repository not found on GitHub clone/ls-remote 2026-12-30 (project moved to GitLab per guides; GitLab URL not verified in this lane)
- **Real-Florida-Overhaul** https://github.com/ZBGC/Real-Florida-Overhaul — HEAD verified via ls-remote; shallow clone failed twice: fetch-pack unexpected disconnect, then retry incomplete/no checkout. Not held. Real-South-Florida (same author) IS held.

## Ranked wiring into So Real (restore-exact, no floating panels, no fake)

1. **Interiors/living world first:** open-all-interiors (733) + vi-interiors/vi-interiors-win (enterable JSON interiors, homes/hotel) + vice-living (homes/businesses/furniture/shops) + Bank-Heist — real enterable mass behind facades, the direct fix class for v65 floating panels: interiors anchored to building volumes, never facade spans floating.
2. **Clothing/shops:** leonida-outfitters + ExtendedShops + leonida-fashion + leonida-studio — NPC clothing/salon/tattoo catalogs and shop stocking for So Real cast outfits (license-gated: Outfitters source-available, ExtendedShops PolyForm Strict — catalog reference, no code reuse without terms).
3. **Map/POI/data:** gta6-journey-mod 7,612 POIs + Rich-Presence regions/places/vehicles/radio/weather catalogs + LeonidaTools landmarks/animations.
4. **Traffic/ped/police AI:** Kronos-True-Traffic + SorryOfficer + LPDFR + enRAGE VI nemesis + vcOS profiler + FPS Guardian density tiers.
5. **Weather/lighting look:** dynamic-weather-seasons + VarIable Weather + Golden Hour Director (wet reflective streets, neon, golden hour — matches restore-exact district look; reference values, not a substitute plate).
6. **Vehicles/flight/animations:** Shiftworks manual gearbox, VI-Emotes pose engine, SuperGTA flight + LeonidaFPV (flight reference only; Zenith remains unreleased).
7. **Asset pipeline:** SixNG (GLB rigged/animations/hair export), OpenVI (world viewer/outfit editor), LeonidaWalker (map/interiors/weather streaming) — top-level decoded-material route for So Real district/cast, own game copy required.
8. **Trainers/spooners:** Menyoo DX12 + MenyooVI + VITrainer + Riptide builder — scene staging/placement reference; pick one loader stack (VISE xor ViceHook per v65), never stack all.

## License warnings

- GPL-3.0 repos: copyleft if code reused. MIT/CC0: attribution. Source-available/PolyForm/custom (leonida-outfitters, ExtendedShops, Bank-Heist): read terms before any reuse; catalog/data reference only in this lane.
- No-license-root repos (see table): do not reuse code without author permission.

— Muse Fringe
