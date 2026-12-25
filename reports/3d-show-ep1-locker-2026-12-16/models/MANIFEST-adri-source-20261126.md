# Adri source — adri_bare.blend — release manifest

**Release:** `adri-source-20261126` (mhvnsnt/physics-playground-pwa)
**Model:** ADRI — Physics Playground favorite; source model recovered 2026-11-26
**Recovery:** ADRI SOURCE RECOVERY program (coordinator session 2da1e633-616c-4675-817c-880f97eb99d9); program checkpoint `~/workspace/_adri-recovery-20261126/CHECKPOINT.md`
**Source-files rule:** every model comes over with ALL its source data, wired into the repo + game from the start.

## What is here

| File | Size | sha256 | What it is |
|---|---|---|---|
| `adri_bare.blend` | 355,690,613 | `b84e5690431723b6fc1825171e21236c54d919143ad8542b795d2b069da24ebc` | Source blend, SINGLE asset (355 MB fits — release assets accept up to 2 GB; not split, not in the git tree) |
| `SHA256SUMS-adri-source-20261126.txt` | — | — | Full hashes for every asset on this release |
| `MANIFEST-adri-source-20261126.md` | — | — | This file |

**Provenance of the file:** recovered from clouddog-storage release `ppw-work-bare-base-work-20261115` (`adri_bare.blend`, same size + sha256, verified on download). The Nov 5 audit's "557 keys" = 556 named shape keys + Basis — proven across all 5 full-size release candidates (adri_walk, v454-adri-v2, v301-adri, adri_work, adri_motion), which all carry the same 556-named set; none beats adri_bare. The original `Adrii_v5.2.blend` (355,696,902 B) was never found byte-identical anywhere (git history: zero commits ever touched that path; deletion Nov 5–8 unlogged). What matters — the morphs — is fully present here.

## Census — counted from the blend itself (Blender 5.2.4 LTS; the blend is a 5.2.x file)

- **Armature `rig` ("Adri Rig"): 727 bones** (Nov 5 audit expectation met exactly).
- **Shape keys: 556 named on Adri Mesh (557 key blocks incl. Basis).** All 146 face keys from `work/adri-face-keys/keys.json` present, 0 missing (brows, eyes, cheeks, nose, jaw, mouth/lips, tongue incl. ZTongue + facs_bs_Tongue*, expressions, head pose). **234 `facs_` keys. TOTAL 1,458 named keys across meshes:** Adri Mesh 556, Pastie 556, Dress 150, Bottom 70, Eyelashes 66, Necklace 60. Full name list: `adri_bare.blend.keys.txt` (1,458 lines, recovery workdir).
- **Objects: 181** (161 meshes — incl. ~100 GZM/WGT widget meshes — + 3 armatures + lights/camera/empties). Hair 1 (63,720 verts, own 89-bone rig) + Hair 2 (86,237 verts, own 57-bone rig), 0 shape keys each.
- **Meshes with keys + visibility:** Adri Mesh 556 (visible, collection 'Adri'); Eyelashes 66 (visible, 'Adri'); Necklace 60 (visible, 'Wearables 1'); Bottom 70, Dress 150, Pastie 556 (all hide_render=True — wardrobe pieces, NOT part of the bare served build).
- **Images: 106 (104 packed + 2 external).** Adri Mesh's materials use 26 of them (incl. Blue_* 4K body/face/arms/legs sets, Bimbofication face set, Eyes02, Mouth_*, MicroDetail_Main).
- **Materials: 44.**
- **Actions: NONE** (no animation in the blend; the served Adri's 3 clips — AdriIdle, AdriWalk, AUTHORED_idle_60 — live in the served `Adri.glb` and are merged from there at export time; nothing fabricated).
- **Served build for contrast:** the shipped `examples/adri/Adri.glb` (4,199,500 B) carries Adri Mesh only, 0 morphs, 727-joint rig, 20 images, 3 anims. The wiring lane (W-1) re-exports from this source with the 556 morphs baked in; the morphs for the other 5 keyed meshes stay in this source release (wardrobe/visible extras not in the bare served build — owner's call if they are ever wired in).

## Licence

**UNRECORDED** — Adri's licence was never recorded in repo records. Do not assume one. Licence never gates (owner law); logged honestly here.

## Pull-back

```sh
gh release download adri-source-20261126 --repo mhvnsnt/physics-playground-pwa --pattern 'adri_bare.blend' --dir <dir>
sha256sum -c SHA256SUMS-adri-source-20261126.txt
# verify sha256 == b84e5690431723b6fc1825171e21236c54d919143ad8542b795d2b069da24ebc
```
