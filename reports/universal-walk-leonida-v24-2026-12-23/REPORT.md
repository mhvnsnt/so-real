# Universal Walk Leonida v24 - all upgrades merged, no regress

Date: 2026-12-23. Owner order 22:33 CST: things upgraded since v17
(foot planting, foot IK, walking, arms, quality) all in and on there,
not regress. Arm positioning approved Dec23 20:40; grainy quality
banned; v20 quality floor only higher toward GTA VI quality.

## Merged in one scene (nothing dropped)
- v17 city: HDRI sky/clouds, 2K PBR buildings/ground/sidewalks,
  cars visible, pedestrians Dani + Lilith, props.
- v18/v19 feminine arm layer on saved default-draft walks
  (KirikoWalk 111 spm, AdriWalk 103 spm, individual, untouched;
  ARM_LAYER=0 reproduces default drafts).
- v20 GTA-style foot planting: per-foot heel/toe/lateral BVH ground
  probes (GET_GROUND_Z analog), contact weight, planted-foot lock,
  two-bone leg IK, slope ankle alignment, predictive curb probe.
- v21 approved relaxed idle arms (Adri loose low clasp, Kiriko hand
  low on hip, elbows hang, per-side self-collision).
- v22 QUALITYGATE in scene.py: asserts >=1280x720, samples>=1,
  athr<=0.18, bounces>=2, OIDN denoise ON, texcap>=384, girl>=512,
  prop/ped>=256; fails loud instead of shipping grain.
- v23 Dani fix: full body/hair mesh (decimate 0.12 crushed 25k body
  to 3k = broken look), knee/shoulder pads dropped, sidewalk lane.

## Proof cut plain
universal-walk-leonida-v24-chunk10.mp4: frames 37-46, native
1280x720, 12 fps, 0.83s, CRF16, sha256 a0f9eecdc329...67abd.
Frames rendered by v23 lane from the same merged scene content at
SAMPLES=12 ATHR=0.05 BOUNCES=4 OIDN tex512/girl768/ped768 (above
v20 floor on every line); v24 adds the QUALITYGATE assert only, no
visual change. Eye-checked f37/40/43/46: no grain, feet planted
with contact shadows, arms counter-swinging soft elbows, Adri hair
seated, Kiriko source outfit/tattoos, Dani intact in background,
cars/tree/cloudy sky in frame.
Gates: FLOORGATE sole +4.0mm drawn surface, HAIRGATE 0.0mm,
QUALITYGATE pass logged (samples4 athr0.08 bounces4 denoise tex512
girl768 ped768 on v24 driver attempt). FOOTIK Kiriko slide mean
2.1mm/frame; Adri slide mean 19.4mm/frame in blend-out segment,
named defect (stride/root mismatch, IK cap saturates).

## Full cut state
NOT full 60f yet. work/render_driver.sh resumable renders remaining
frames 1-36 and 47-60 at SAMPLES=2 ATHR=0.10 BOUNCES=4 OIDN
tex512/girl768/prop384/ped768 (above floor), waiting for a quiet
memory window (parallel lanes + restart drain OOM-killed a
samples4 attempt, exit 137, frames kept). finish.sh encodes full
cut + contact sheet when 60 land; re-land then. Cut chunk size,
never quality.

## Defects plain
Chunk not full cut; 12 fps; no voice; Adri foot slide in blend-out;
temporary CC0/CC-BY city on real Leonida layout, never claimed
GTA/Steam; no readable GTA VI own-copy folder held (Xbox encrypted,
saves = layout/catalogue only), SixNG/OpenVI pipeline wired ready;
Steam no-QR approve tap still owed for owned-depot extraction.

## Ranked next
1. Finish frames 1-36/47-60 full 60f cut at/above floor, re-land.
2. Owner verdict on merged proof; Adri stride-match tune.
3. 1440p/30fps GTA VI parity proof off-VM/quiet window.
4. Steam approve / GTA own-copy replacement piece by piece.
5. Pond/Megami/Eirie same standard; voice layer.

- Muse Fringe
