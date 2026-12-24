# GTA VI quality target + So Real quality floor (Dec 23, 2026)

Owner order Dec 23 20:35 CST: keep v20 quality, only go higher, so we
get GTA 6 quality. What quality is GTA 6?

## What GTA VI quality actually is (researched Dec 23, 2026)

Console target (Rockstar / Digital Foundry launch analysis):
- Frame rate: 30 fps target on every console (PS5, PS5 Pro, Xbox
  Series X|S). No 60 fps / 40 fps performance mode. Dips into the 20s
  in heavy scenes; PS5 Pro steadiest.
- Internal render resolution: ~1440p (2560x1440; Trailer 2 letterboxed
  pixel count 2560x1152) on PS5 / PS5 Pro / Xbox Series X, upscaled /
  reconstructed to 4K output (Rockstar TAA upscale; PSSR on PS5 Pro).
  Xbox Series S: ~720p internal, FSR upscale to 1080p.
- Ray tracing is the base picture, not an option: ray-traced global
  illumination (bounce light, colour bleeding, soft occlusion) and
  ray-traced reflections (car paint/glass, wet roads, storefronts,
  transparent glass) on every console. PS5 Pro adds ray-traced
  shadows. Shadows otherwise refined shadow maps, variable softness.
- HDR output, dense world simulation (crowds, traffic, physics, NPC
  routines) is why 30 fps: CPU simulation bound.
- Sources: Digital Foundry Trailer 2 tech breakdown
  (digitalfoundry.net), DF console comparison reporting Nov 2026,
  Rockstar 30 fps statement via press Nov 10, 2026.

Plain translation for So Real: GTA 6 quality is NOT a resolution
number alone. It is 1440p-class image reconstructed to 4K at a locked
30 fps, with ray-traced bounce light and reflections everywhere,
high-resolution PBR textures, dense living world, and no visible
grain/noise. Our Cycles path-traced render is the same family (full
ray-traced GI + reflections), so the gap is samples/denoise,
resolution, texture caps, frame rate, and world density, in that
order.

## Quality floor law (never below v20 again)

v20 measured floor (the cut owner said keep):
- Native 1280x720, 12 fps, CRF 18 encode
- Cycles SAMPLES=1, adaptive threshold 0.18, BOUNCES=2
- OIDN denoise ON (scene default; v20 driver did not disable it)
- Texture caps: city 384, girls 512, props/peds 256
- AgX, exposure -0.30, saturation grade 1.28

Why v21 got grainy (below floor, named defect): SAMPLES=1 with
DENOISE=0, adaptive threshold loosened 0.18 -> 0.25, BOUNCES 2 -> 1,
city texcap 384 -> 256, props/peds 256 -> 192. One sample with no
denoiser is raw Monte Carlo noise = grain. Never again: denoise is
part of the floor, not an optional speed lever.

FLOOR RULE: no future cut ships below ANY v20 line above. If memory
pressure forces a change, cut frames/chunk size, never samples,
denoise, resolution, or texture caps below floor. A labelled chunk
at floor quality beats a full cut below floor.

## Ladder to GTA VI quality (each step proof-gated)

1. v22 (this cut): 1280x720 native (= v20 floor resolution; 1920x1080
   attempted twice, OOM-killed both times under parallel-lane memory
   pressure, named plainly), SAMPLES=2, ATHR=0.10, BOUNCES=4, OIDN
   denoise ON, texcap city 384 / girls 512 / props+peds 256 (= floor;
   raised texcaps also OOM-killed), CRF 16. Above v20 on samples,
   adaptive threshold, bounces and encode; resolution/texcaps hold floor.
2. Next: 2560x1440 native (GTA VI internal resolution), SAMPLES 8-16,
   ATHR 0.02-0.03, texcap 1024/1024, 24 fps timeline.
3. GTA VI parity proof: 2560x1440 at 30 fps, SAMPLES 16-32 + OIDN
   (or temporal denoise), full 2K PBR uncapped, ray-traced GI +
   reflections (Cycles already), HDR grade, dense pedestrians/traffic.
   Needs off-VM render (Oracle/Kaggle) or quiet VM windows; VM CPU
   Cycles at 1440p30 is hours per 5s cut, named plainly.
4. 4K output master: render 1440p, upscale/reconstruct to 3840x2160
   for delivery exactly like console GTA VI (1440p internal -> 4K out).

- Muse Fringe
