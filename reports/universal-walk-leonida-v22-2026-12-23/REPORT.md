# Universal Walk Leonida v22 - quality floor, GTA VI target, no grain

Date: 2026-12-23. Owner order 20:35 CST: keep v20 quality and only go
higher so we get GTA 6 quality; what quality is GTA 6?

## Answer: what GTA VI quality is (full doc GTA6_QUALITY_TARGET.md)
30 fps target every console, no 60/40 mode. ~1440p internal render
(2560x1440; Trailer 2 letterbox count 2560x1152) reconstructed/upscaled
to 4K output on PS5/PS5 Pro/Xbox Series X (Series S ~720p to 1080p).
Ray-traced global illumination + ray-traced reflections are the base
picture on every console; PS5 Pro adds ray-traced shadows. HDR, dense
simulation. Sources: Digital Foundry Trailer 2 breakdown + console
comparison, Rockstar 30 fps statement Nov 2026.
Plain: GTA 6 quality = 1440p-class image to 4K at locked 30 fps,
ray-traced bounce light/reflections everywhere, high-res PBR, dense
living world, no grain. Our Cycles render is the same ray-traced
family; gap is samples/denoise, resolution, texture caps, fps, density.

## Quality floor law (v20 = floor, never below again)
v20 floor measured: native 1280x720, 12 fps, SAMPLES=1, ATHR=0.18,
BOUNCES=2, OIDN denoise ON, texcap city 384 / girls 512 / props+peds
256, CRF 18.
Why v21 grainy: dropped below floor on five lines at once (DENOISE=0,
ATHR 0.25, BOUNCES 1, city texcap 256, props/peds 192). One sample,
no denoiser = raw noise = grain.
New QUALITYGATE in scene.py asserts every floor line and fails loud
before render. Rule: cut chunk size, never quality.

## v22 render (above floor, no grain)
Settings: 1280x720 native, SAMPLES=2, ATHR=0.10, BOUNCES=4, OIDN
denoise ON, texcap 384/512/256/256 (= floor), CRF 16 encode, no
ffmpeg denoise smear. Above v20 on samples (1->2), adaptive threshold
(0.18->0.10), bounces (2->4), encode (CRF18->16); resolution/texcaps
hold floor. Relaxed idle (v21), foot IK (v20), feminine arms, default
draft walks untouched.
Attempts named plainly: 1920x1080 OOM-killed twice; raised texcaps
(512/768/384) OOM-killed; samples4/athr0.05 OOM on frame 2 under
parallel-lane memory pressure (v23 lane rendering same VM). Final
settings are the highest that survived; ladder in GTA6_QUALITY_TARGET.md.
Eye-checked f1/f7: no grain, relaxed arms hang close, Adri hair
seated, Kiriko source outfit/tattoos, feet planted contact shadows,
cars/tree/HDRI sky kept. QUALITYGATE pass logged, FLOORGATE sole
+4.0mm, HAIRGATE 0.0mm.

## Cut state plain
Chunk proof only: universal-walk-leonida-v22-chunk11.mp4, 11 frames,
native 1280x720, 12 fps, 0.92s, CRF16, sha256 a6179d9b...600e5.
NOT full 60-frame cut. Driver resumable
(work/render_driver.sh, memory-wait 3.2GB, 6-frame chunks) continues
frames toward full 60; frames kept local, not swept, until full cut
lands verified. Temporary CC0/CC-BY city never claimed GTA/Steam.
12 fps, no voice. Resolution/texcaps at floor, not yet 1440p/30fps
GTA VI parity (needs quiet VM or off-VM render, named in ladder).

## Ranked next
1. Finish v22 frames to full 60f cut at/above floor, re-land.
2. 1600x900 then 2560x1440 native in quiet window / off-VM, samples
   8-16, texcap 1024, 24 then 30 fps (GTA VI parity proof).
3. Steam no-QR approve / GTA own-copy export replaces temporary city.
4. Pond/Megami/Eirie relaxed idle + foot layer; voice.

- Muse Fringe
