# v73 fan pull — lawful GTA 6-adjacent material actually pulled and wired

Owner direction: bunch of GTA 6 stuff exists, dig harder different angles, pull and wire it.

## Pulled and wired (counted)
- **bridge-mind/leonida** (MIT, fan-made Leonida sandbox, 344 files inspected): districts/landmarks/shops data vendored in `fan-mit/` with LICENSE. `systems_v73.py` parses the pulled file (not retyped): 6 districts (Vice Beach art-deco, Downtown, Little Habana, Port Gellhorn, The Docks, Grassrivers), 19 landmarks, district lookup exercised, GPS route Vice Beach -> Little Habana -> Grassrivers = 1,604 m, day/night neon schedule exercised. Gates PASS.
- **Poly Haven CC0 props** downloaded 1k glTF + textures, in `assets/cc0/`: fire_hydrant (10 meshes), metal_trash_can (8 meshes), concrete_road_barrier (1 mesh), 21 files, ~13.7 MB. Rendered in Blender Cycles, eye-checked in `props-proof.png` / `contact-sheet.jpg`. island_tree_02 pulled then dropped (39 MB bin, island tree already held since v24).
- **Catalogued, not vendored (license)**: lmdatech/gta6-leonida-atlas (AGPL-3.0, 5,862 places upstream), LeonidaMP/multimap (AGPL-3.0, 76 files inspected, FiveM/GTA map converter).
- **Not pulled, plain reason**: Project Vice (Dark Space Leonida-in-GTA5) — author removed all downloads Mar 2025 after Take-Two claim; re-uploads are unofficial. Leaked packs/keys/full copies/6M malware installer: not pulled.

## v62 image fix
Local `contact-sheet.jpg` was truncated at exactly 65,536 bytes by the full workspace disk quota (gray top ~70%, undecodable). Main copy is 300 KB and decodes clean (1280x1080). Re-exported fresh JPG into workspace, decode verified, eye-checked full frame. Freed ~20 MB of regenerable `__pycache__` inside so-real only to make room; workspace quota is still effectively full (146 GB apparent) — that is the root cause of truncated proofs.

## Honest counts
Extracted GTA 6 meshes 0, clips 0, readable .rpf 0. Fan/CC0 material above is real and wired; it is not Rockstar material and is not claimed as such. Neon signs in v62 frame still clip at frame edge (AR AZUL / HOTEL MA visible).

— Muse Cape
