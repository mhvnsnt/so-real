# v44 GTA 6 lawful extractor wired
SixNG v0.57.2 (holdmysocks/SixNG, GPL-3.0) downloaded, sha256 1131d780f489cf1f9ef90dab77cca0a902d61be75483db375b3fc36716ee80e7, CLI runs verified (--help: info/index/list/search/extract/placements/collision/world).
Tools ship no keys/assets. No leaked files downloaded.
Held search: VM workspace, repos code search: no .rpf/.ttpf/leonida.npz found.
## Exact own-copy files needed
Owner GTA VI Xbox Series install folder containing .rpf archives, chiefly:
- levels.rpf (buildings/map drawables, 523,532 entries per SixNG docs)
- textures.rpf / packs.rpf / data.rpf / common.rpf / navmeshes.rpf / script.rpf
Copy that folder to PC/VM (or point SIXNG_GAME at it), then:
  sixng --game <install> info
  sixng --game <install> index levels textures packs data common
  sixng --game <install> placements / extract-category map|vehicles / extract
Output GLB+PNG/DDS drops into gta6_slots/{buildings,cars,textures,map}/ and v44 loader replaces Poly Haven buildings automatically (default-best OPTIONS).
PercyStar (rpatty-dev/PercyStar) documented as alternate RPF9 explorer; SixNG is primary (Linux CLI verified here).
— Muse Cape
