# So Real / physics complete-models batch 3 — audit/fix (2026-12-15)

Scope: BioFemale, Succubus, Studio Female, Wolf womens, Wolf werewolf, Yeah boy,
Yeah-Chan, Spooki, Jessy, Menajerii, Chatur, Lae'zel, MrSmith, KirillVolkov, Baigo,
Lestya + Qhala-complete / Kiriko-full duplicate checks. Inventory cross-check:
these 16 are exactly the physics-inventory models not in prior batches;
Pantera/Mariposa/Silvertongue excluded from XXXSL, Quaternius/KayKit excluded.
No repo push, nothing paid. Served GLBs re-downloaded fresh from
mhvnsnt/physics-playground-pwa and censused (manifests/served-census.json,
hashes match inventory sheets). Sources pulled free from owner releases,
re-exported headless Blender 5.3.1 (export_apply=False, muted keys unmuted+zeroed,
hidden collections enabled, hide-drivers removed, WGT/cs_/GZM widgets excluded).
Counts = meshes / morph unique(entries) / animations / max joints / images / materials.
Idle/Walk clips in served files are pwa-authored, not in sources (anim 0 in most
re-exports is expected, not a loss). "Black" materials listed in manifests are
near-black untextured material slots (nails/straps/eyes), no black-block meshes.

## Re-exported complete (out/, 11 GLBs, sha256 in manifests/manifest.json)

| Model | Served | Source (owner release) | Out complete | Verdict/defect |
|---|---|---|---|---|
| Menajerii | 28 / 0(0) / 2 / 52 / 0 / 69 | western-heart megami-menajerii-smutbase-20261023 menajerii-master-capped1024.glb (VixenCommission.blend parts also held) | 29 / 516(2509) / 0 / 451 / 80 / 69, 114,293,416 B | Biggest fix: morphs+textures restored. Textures capped 1024; full-res in menajerii-master-packed.glb 493 MB / vixen-full.glb 630 MB same release. Rig 451 vs served 52 retarget. |
| Chatur | 1 / 0(0) / 2 / 52 / 5 / 3 | western-heart smutbase6-fidelity-sources-20261106 chatur-rahkasa.blend (98 keys, 983+133 bones, 11 img/9 packed) | 2 / 98(98) / 0 / 983 / 7 / 4, 56,187,612 B | Morphs+hair restored (body+hair; Floor/godrays set meshes excluded). Same source body as Rahkasa. |
| Succubus | 26 / 170(318) / 2 / 557 / 58 / 40 | pwa model-intake-20261108 Succubus_rigify.blend (170U/318, 92 img/91 packed, G9+tail+wings) | 27 / 170(318) / 0 / 557 / 60 / 52, 210,175,724 B | Complete; served was morph-complete, out adds mesh/materials/images. Record "331 keys" = duplicated FACS entries. |
| BioFemale | 2 / 410(421) / 2 / 246 / 21 / 7 | pwa model-intake-20261108 SultryRenders_HalloweenBioFemale.rar (423 blocks/410U, 37 img external, 43 texture files) | 2 / 410(421) / 0 / 623 / 0 / 18, 41,461,664 B | Morph/rig complete (Rigify 623) BUT 0 images exported: DAZ node-group materials don't map to glTF; served GLB is better textured (21 img). Wiring job: rewire Principled basecolor/normal/rough from held textures/ folder. No hair/outfit in source either. |
| MrSmith | 17 / 138(139) / 2 / 609 / 25 / 27 | pwa model-intake-20261108 MrSmith_v1.1.blend.7z + MrSmith_textures.7z (138U/139, 47 img external) | 17 / 138(139) / 0 / 609 / 24 / 28, 150,565,500 B | Complete; served morph-complete. Record "142" overstated. |
| Baigo | 22 / 11(14) / 3 / 651 / 9 / 12 | pwa model-intake-20261108 Baigo.blend (11U/14, rigAction, 13 img packed) | 41 / 11(14) / 1 / 651 / 7 / 33, 42,019,132 B | Complete parts (Apron/Bottoms/etc named in source, mesh datablocks generic); cs_ widgets excluded. 6 source images not exported (unconnected). Record "18 keys" overstated. |
| KirillVolkov | 18 / 2(5) / 3 / 744 / 19 / 15 | pwa model-intake-20261108 KirillVolkov_v0.1.blend (2U Key1/Key2, rigAction, 22 img packed) | 19 / 2(5) / 1 / 743 / 19 / 16, 48,223,348 B | Source truly 2 morphs; record "10 keys stripped" is wrong. Served was complete. |
| Lestya | 14 / 2(2) / 8 / 779 / 9 / 9 | pwa model-intake-20261108 Lestya_v1.0.blend (2U, 6 actions, 20 img/19 packed) | 15 / 2(2) / 0 / 779 / 12 / 8, 103,028,196 B | Mesh/texture complete. Defect: 6 source actions (rig_anus/blink/fist/vag/shoes) are bone-constraint action strips, neither ACTIONS nor NLA_TRACKS export emits them; served GLB carries them + idle/walk. Bake job if needed. |
| Jessy | 8 / 45(105) / 6 / 526 / 7 / 9 | clouddog-storage ppw-work-bare-base-work-20261115 jessy_bare.blend (45U/105, 7 packed img; bare variant of Jessy_v2.blend) | 8 / 45(105) / 4 / 526 / 7 / 8, 15,697,212 B | Complete incl Bra/Pants/shirt/Tennis (hide-drivers removed). Served morph-complete; idle/walk pwa-authored. Original Jessy_v2.blend still local-only (fetch job below). |
| Spooki | 11 / 0(0) / 2 / 284 / 1 / 10 | clouddog-storage ppw-work-all-models-fix-20261115 spooki_work.blend (0 char morphs, 35 img none packed/missing) | 11 / 0(0) / 0 / 284 / 1 / 10, 2,718,068 B | Layers complete incl Shirt. Textures genuinely missing from blend (external Bake1_PBR set not held); spooki_fixed.glb 15 MB in same release may carry them — census owed. |
| Lae'zel | 2 / 0(0) / 1 / 418 / 0 / 7 | clouddog-storage ppw-work-lane2b-work-20261115 laezel_orig_test.glb | 8 / 0(0) / 3 / 418 / 0 / 12, 12,123,968 B | Underwear/footwear/pants/hair/accessories restored as separate meshes. Still 0 textures (101/119 missing per record). Source blends held: laezel_working_armfix.blend 654 MB same release, Lae.zel.FUTA.blend 804 MB ppw-work-laezel-futa-work-20261115. |

## Audit only — no source held, fetch jobs (exact source)

| Model | Served counts | Defect | Fetch job |
|---|---|---|---|
| Studio Female | 3 / 0 / 1 / 706 / 0 / 1 | Bare sculpt base only, no morphs/hair/clothes (by design in source too) | Blender Studio Human Base Meshes v1.4.1 CC0 bundle, blender.org demo files (17 base meshes). Browser/account-free download; earlier direct zip proxy-blocked. |
| Wolf womens | 24 / 0 / 1 dummy / 0 joints / 8 / 15 | NO skin — statue in served form, cannot pose/strip | Sketchfab CC BY "The Wolf + Rig blender (Women's version)" by Teva @TerrAxy, https://sketchfab.com/3d-models/the-wolf-rig-blender-womens-version-35c8a811537a4969860f2629357100f8 (rigged, 1.1M tris; needs Sketchfab account/browser route, free). |
| Wolf werewolf | 1 fused / 0 / 1 / 707 / 8 / 15 | Fused single mesh, nothing removable | Same Wolf family Sketchfab original; exact page unrecorded, 35,225,136 B local original referenced in repo records. Fetch: identify werewolf variant page via Teva @TerrAxy Sketchfab catalogue. |
| Yeah boy | 31 / 65(116) / 1 / 74 / 0 / 17 | Unnamed meshes, 0 textures, source/licence unrecorded | Source hunt owed: AnonRig rig, sibling of Yeah!-Chan (CC0 as reported). No asset in pwa/western-heart/clouddog/drive/box/wizard-gang release scans. |
| Yeah-Chan | 30 / 63(112) / 1 / 74 / 0 / 16 | 0 textures, source unrecorded (CC0 as reported) | Same source hunt as Yeah boy. Served morph/attire layers intact. |
| Jessy (original) | — | jessy_bare is derived bare variant | Jessy_v2.blend local-only per character-rig-status; recover from owner disk / re-upload to clouddog-storage. |
| Spooki (textures) | — | 35 external Bake1_PBR images missing | Census clouddog spooki_fixed.glb / spooki_fixed_idle.glb / spooki_idle.blend (ppw-work-all-models-fix-20261115) for packed textures. |
| Lae'zel (textures) | — | 0 images | laezel_working_armfix.blend (clouddog ppw-work-lane2b-work-20261115, 654 MB) inventory for packed textures; record says 101/119 missing, real textures blocked at SmutBase source (MuscleWomanEnjoyer CC BY-NC-ND). |

## Duplicate checks

- Qhala-complete: NOT a duplicate of Qhala.glb. Qhala.glb 4,931,052 B sha-verified,
  8 mesh / 86U(128) / 2 anim / 10 img. Qhala_complete.glb 3,393,316 B,
  8 / 71(71) / 3 authored-life anims / 9 img — texture-reduced, morph-poorer
  despite the name. Restored complete Qhala already landed in prior batch
  (128/86 from Qhala_Upgrade_Version_1.1.blend). Recommendation: retire/rename
  Qhala_complete entry, keep Qhala.glb as complete.
- Kiriko-full: DUPLICATE confirmed. Kiriko_full.glb 5,286,424 B sha256
  69cbf08ed48e0aae081f981817acca0c47f37a54d3b18e3459b5c246f5dcc52b, identical
  size/counts to Kiriko.glb (4 / 0 / 2 / 246 / 14 / 29). Distinct 39,333,284 B
  full-textured build still missing; Kiriko restored source landed prior batch
  (kiriko_bare.blend 707 blocks, clouddog ppw-work-bare-base-work-20261115).

## Notes
- Record corrections: KirillVolkov 10->2 keys, Baigo 18->11, MrSmith 142->138,
  BioFemale 423 blocks = 410 unique (served complete), Succubus 331 = 170 unique.
  Served stripping in this batch was real only for Menajerii, Chatur, Lae'zel
  (layers), Spooki/Jessy (named layers), Wolf womens (skin).
- Manifests: manifests/manifest.json (out+served counts/sha), per-model
  *-source-inventory.json, *-export.json, *-out-census.json, served-census.json.
- Sources swept from src/ after export (all held in owner releases above).
- Disk quota from parallel lanes truncated several downloads/exports mid-run;
  resumable curl (dl_resume*.sh) + re-export fixed each; final out census verified.
