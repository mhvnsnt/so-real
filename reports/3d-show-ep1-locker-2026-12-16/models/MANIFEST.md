# Megami final combine v2 — model staged in 100MB pieces

Staged 2026-11-26 per owner order: everything into the repo and the game so it loads from the repo; files bigger than 100MB go in as split pieces. (The Adri loss: the source blend was never staged. This release is the cause-fix for Megami.)

This is an ADDITIONAL staged copy. It does not delete or replace the existing single-asset release `megami-final-combine-20261120` (which still holds the whole 143,584,388 B GLB as one asset).

## Contents

### The model — split (the v2 GLB is 143,584,388 B, over the 100MB piece size)

| File | Size (B) | sha256 |
|---|---|---|
| `megami-final-combine-v2.glb` (whole, reassembled) | 143,584,388 | `f464e6d7b7298f5603a79b78ae3ccd7b42647c8412dc570efc2be24ca9a6ba9d` |
| `megami-final-combine-v2.glb.part_00` | 100,000,000 | `318cea2b1cd091c7954b8660f35c35f8251972c000cc145fc1fd477f3a3b99eb` |
| `megami-final-combine-v2.glb.part_01` | 43,584,388 | `c3c027e0fa1e34d47fdfe640abbaacf969f19cb24f0b95ac679d24d693931105` |

### Source parts — whole (each under 100MB, so the model is rebuildable from this release)

| File | Size (B) | sha256 | What it is |
|---|---|---|---|
| `megami-angel-graft-v25.glb` | 62,221,612 | `86e0f54726ab2dccd98de29a8b5b689f7e28c37d321eaf6d374a072b33482ef7` | V25 graft — face + neck + body base (PR #187, physics-playground-pwa, merged 2026-11-16) |
| `megami-hair-angel-afro-REFIT-FINAL.glb` | 81,362,832 | `b671d07e6f4b88a5459c1c9e2db54d12ab26ba4c9d7aa0afad726c0829279789` | Afro v4 refit-final hair (newer than the 81,320,784 B repo part) |

## Reassembly

```sh
cat megami-final-combine-v2.glb.part_00 megami-final-combine-v2.glb.part_01 > megami-final-combine-v2.glb
```

## Verification (must pass before use)

```sh
sha256sum megami-final-combine-v2.glb
# must equal f464e6d7b7298f5603a79b78ae3ccd7b42647c8412dc570efc2be24ca9a6ba9d
sha256sum megami-final-combine-v2.glb.part_00 megami-final-combine-v2.glb.part_01
# must equal 318cea2b… / c3c027e0… (see table above)
sha256sum megami-angel-graft-v25.glb megami-hair-angel-afro-REFIT-FINAL.glb
# must equal 86e0f547… / b671d07e… (see table above)
```

Local reassembly check before upload passed: `cat part_00 part_01` re-hashed to `f464e6d7…` exactly. Pull-back verification after upload: every asset downloaded back from this release, pieces reassembled, hash re-checked — see the staging checkpoint `~/workspace/_megami-model-pieces-20261126/CHECKPOINT.md`.

## What the model is

Megami final combine v2 (built 2026-11-20, deterministic rebuild verified byte-identical 2026-11-23, structural verify 26/26 PASS): V25 head only, v25 neck, v5 body, afro v4 default hair, Flora separate-part switch, lashes v8 default, straight hair NOT a switch, 14 tattoos. 510 nodes, 13 meshes, 2 skins, 42 materials, 3,174 accessors, 5,798 bufferViews, 34 images. Rebuild script: `lane-combine-v2/work/combine_build_v2.py` in `~/workspace/_megami-final-combine-20261120/`.

## Not staged here (owner's call)

The 539,837,700 B proof `.blend` (Blender render source for the v2 proof renders, shape keys cleared) is still unstaged. It would need 6 × 100MB pieces. Flagged for the owner's call — not staged unasked.
