# Where GTA VI animations / meshes / textures actually come from (2026-12-20)

Owner order: stop CC0 facade/car/textures on Leonida layout, use real GTA 6
material from mods / decrypted-extracted / saves / Save Garage, research where
to get animations, meshes and textures online, pull legitimate, wire it.

## Answer in one paragraph
Every legitimate GTA VI modding tool found works the same way: it ships **no
game files, no keys, no extracted assets**, and exports animations / meshes /
textures **only from your own readable copy of the game** (Xbox Series build
1.0.2.1 folder holding `game_scarlett_master.exe` + the `.rpf` RPF9 archives,
~224 GB install). No legitimate site distributes extracted GTA VI meshes,
textures or animation clips to download: the tools explicitly say game data
never goes in git and exports must stay on your machine. A site offering the
archives/extracted assets themselves is offering a pirated copy of the game
(and several lookalike "OpenIV / PC port" repos are flagged as malware by the
real tool authors). The Save Garage / saves route holds layout, catalogue,
schema and save data only, no meshes/textures/animations, because saves never
contained them. So the legitimate pull is: **tools now (done), assets the
moment a readable own-copy install exists on a machine we can run them on.**

## Tools pulled this lane (source, shallow clone, 2026-12-20)
| Tool | Repo | Commit | What it exports from own copy |
|---|---|---|---|
| SixNG | https://github.com/holdmysocks/SixNG | cee1b17 | Models/vehicles/props/map to GLB with textures+skeleton, characters rigged GLB + outfits, character/animal animation clips to GLB (`outfit --anim-only --clip gameplay@...`), textures PNG/DDS all BC formats incl. BCPack, audio, map placements/collision/navmesh. Linux CLI+GUI. Latest release v0.53.2 (Dec 20). |
| vicerpf | https://github.com/0x000NULL/vicerpf | 8430ada | OpenIV-style RPF9 browse/extract/repack, nested archives, names; keys read at runtime from your own `game_scarlett_master.exe` (`--exe`), nothing from game in repo. Windows-first. |
| gta6-explorer (gta6x) | https://github.com/HolyRoses/gta6-explorer | bbe8d5b | Python CLI: archive index, textures DDS/PNG, animation clip listing/metadata, shaders, world resources; models/world GLB via SixNG backend. Needs local readable package. |
| openRAGE | https://github.com/Two-Play/openRAGE | e4515d1 | OpenIV successor, GTA VI read-only RPF9 preview: map 3D, models, textures, animations, collisions, navmeshes; no game files/keys, keys from own copy at runtime. |
| OpenVI | https://github.com/TheoBIET/OpenVI | already held Dec 20 | RPF9 explorer, 61,500 animation clip dictionaries played on character, ~2,900 character/clothing models, vehicle catalog 3D, whole map 3D, glTF/PNG export. Own install only, no decryption. |
| Index | https://github.com/Ahmet-Dedeler/awesome-gta6-reverse-engineering | - | Curated RPF9 explorers (PercyStar, rpf9-explorer, OpenSix, Chomp, SixNG, OpenVI, openRAGE), TTPF texture / ADAT-AWC audio decoders, format docs, Xbox/PS5 translation layers (VIctory/VODKA/Mandy/Leonida). |

Mod sites checked: gtavimods.org (OpenVI, SixNG, VicePeds listings; every one
states own-copy 1.0.2.1 required, no game files hosted), VicePeds
(FrosttysBots/VicePeds: play as ~1,400 game characters, importer gives new
female characters a woman's proportions and walk, needs own copy + VODKA +
ViceHook), VI Emotes (118 retargeted `.vian` clips, needs own copy + VISE).
None of these is a download of Rockstar meshes/textures/animations.

## What each asset type needs
- **Animations (feminine walks/idles):** `anim.rpf` clip dictionaries
  (61,500 in OpenVI) -> SixNG `outfit <ped> --anim-only --clip
  gameplay@...walk...` GLB, or OpenVI animation section export. Retarget to
  Kiriko/Adri by bone-name mapping; stripper/club ped walks are dictionary
  clips in the same archive. Until then locked shipped KirikoWalk/AdriWalk
  stay (owner-approved standard), idle layer hand-authored and labelled.
- **Meshes (cars/buildings/props):** `levels.rpf` (523,532 entries, 236,604
  named drawables/fragments/texture dictionaries in SixNG index),
  `vehicles` archives, `packs.rpf` clothing -> SixNG GLB 1 unit = 1 m, Y-up,
  UVs, tint palette COLOR_0. Map placements/collision/navmesh export puts
  real buildings at real Leonida positions, replacing footprint boxes.
- **Textures:** texture dictionaries + `.ttpf` stores -> PNG/DDS, BC1-BC7 +
  Xbox BCPack decode in SixNG; vicerpf/OpenSix extract DDS. Wire as PBR
  diffuse/normal/roughness on exported GLBs in Blender/Godot.
- **Lighting/physics:** RAGE shaders (`shaders.rpf`, 26,503 programs in
  Leonida recomp), weather/timecycle data, collision/navmesh exports.
  Runners (VIctory/VODKA/Mandy) run the real game on Windows from own copy;
  they ship no game files either.

## The one missing input, plainly
A readable own-copy install folder (`game_scarlett_master.exe` + `.rpf`
archives, v1.0.2.1). Owner owns the game on Xbox Series X; console installs
are not readable files on this VM, and no PC is available. Every project
above states the same requirement and none explains a legitimate download of
the game files, because there is not one. Routes that close it, ranked:
1. Any Windows/Linux machine with the owner's own readable copy -> run
   `pipeline/export_gta6.sh` (this pack), exports land local-only, wire into
   scene.py env slot (v9 leaves the slot empty rather than CC0).
2. Xbox external-drive / package transfer if a legitimate readable-copy
   method is verified in the modding community docs (research continues;
   nothing unverified claimed).
3. Official PC release if/when Rockstar ships one -> same pipeline unchanged.

## What changed in the scene (v9)
CC0 modular facade, covered cars, bench/planters and all Poly Haven PBR
textures removed. Environment is now only real Leonida layout data
(footprints/roof heights/road graph/sidewalks/ground grid from held Save
Garage data) with data colours, exposure/palette fixed, camera closer.
Defect named: without GTA textures/meshes the environment reads flat; that
is the honest state until route 1/2/3 supplies the export, and it is not
papered over with CC0 or authored stand-ins anymore.
