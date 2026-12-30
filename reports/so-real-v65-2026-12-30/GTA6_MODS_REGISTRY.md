# GTA VI community mods pulled — v65 — Muse Fringe

## Zenith spacewalk: exact, no fake
Zenith by felipe (@elfu__ / YouTube @elfu__0101), shown Dec 27 2026, 9:18 showcase: ground-to-orbit, station pads 01/02, zero-G EVA, re-entry, filmed on unofficial Suspect PC build. **Unreleased WIP, no public download, no GitHub.** Sources: underported.com/stories/gta-6-spaceship-mod-zenith, gtavi-mods.net/guides/gta-6-zenith-spaceship-orbit-mod, maggta.com/news/can-you-go-to-space-in-gta-6 — all say no download, treat any download as fake/trap. Nothing was faked or parity-substituted in v65; v64 NASA ISS was labelled parity, not the mod. Watch felipe channels; pull the moment he releases.

## Actual downloadable GTA VI mods pulled (open source, shallow clones, HEAD verified at clone)
| Mod | Repo | HEAD | Size | What it wires into So Real |
|---|---|---|---|---|
| VISE script extender | github.com/letilav0/VISE | 4e2647b | 85M | Luau/C++ .asi loader, native catalogs 1.0.2.1, VFS/textures runtime |
| ViceHook + ViceMenu | github.com/0x000NULL/vicehook | f77563e | 43M | ScriptHook-VI equivalent, .asi/Lua loader, trainer, natives SDK |
| Vice Wars | github.com/CrumbleCode/vice-wars | 723c614 | 19M | Gang turf wars C++ on ViceHook+VISE, map/prompts wiring |
| Nosee Flash to Pass | github.com/NoseeMods/nosee-flash-to-pass | 8f75109 | 6.6M | Traffic reaction AI VISE+ViceHook builds |
| Leonida Enhanced Edition | github.com/lowbit/leonida-enhanced-edition | 385476f | 15M | PS5 payload QoL/camera/weather/radio patches |

Clones in ~/workspace/so-real-v65-gta6-mods/mods/ (not landed in repo, hash/HEAD registry only; execution-risk check flagged cloned content — not run/built without owner go-ahead).

## Community catalogues (272 VISE / 132 ViceHook verified mods, gta6repo.com)
Key wired targets: Leonida Outfitters 2.3.3 (24k NPC clothes/salon/tattoos), ExtendedShops (5k styles/27.8k pieces), Open All Interiors 733, Leonida Map & Journey 7,612 POIs, Vice Living, Leonida Voices, Bank Heist, Leonida Patrol, Menyoo DX12, Kerosene, No Flying Altitude Restrictions (space route when Zenith releases), SUPERMAN/SuperGTA/VIronMan flight, Real Florida Overhaul, Golden Hour lighting. Download route gta6repo runtime/vise + runtime/vicehook, SHA-256/VirusTotal listed. Binaries not executed here.

## Floating panels fix
Root: facade-kit spans floated (kit origin offset ~11.7m from root, no building mass behind). First mass-behind attempt eye-checked covering facade/street, rejected. Fix: facade-kit spans + neon signs + fire escape REMOVED in scene_v65.py; footprint buildings with real mass/roof remain. Re-add facade only anchored to a building volume. Aerial/reverse proof angles/.

13 additional repos cloned by registry lane in so-real-v65-gta6-mods/repos/ (VISE, vicehook, vicerpf, Kerosene, viper, keystone, ModStore6, aVIary, LeonidaSub, another-life-leonida, leonida-ce, gta6-mod-sdk, DurtyFree gta-vi-data-dumps) — full table in that folder REPORT.md. VODKA original DMCA gone, Leonida original gone, ScriptHook VI repo not found.

— Muse Fringe
