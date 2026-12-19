# Lane 5 re-dispatch — XXXSL wiring + So Real (2026-12-18)

Board unchanged: ~45% overall, ~4% models in game. Percentages move only on
spawn/hub/match play proof; this lane proves dials live in creator + live model,
not a full match, so no board move claimed.

## What previous lane had already done (checked first)
- Registry 679 dials + 7-dial proof: landed overflow mhvnsnt/XXXSL-assets
  b8fda38 (docs/registry/proof) and 4b609fa (packs 60,61,80,81 chunks).
  Packs 62/63/64 also in overflow index (1.877 GB total, base64 chunks).
- Creator patched in local game copy: 278 body sliders (254 pack + 2 implant),
  skin-set texture apply (_apply_skin_set, 6 skin sets), pilot model pointer.
- 254-dial GLB, G9 morphlib, live GLB staged and installed in game models/.
- NOT landed: those GLBs/creator patch in any repo; spawn/hub/match still
  pointed at eirie_live_baked / laura_matsuda; So Real Kiriko outfit/morph owed
  (so-real head ecbade4 Adri hair v3).
- Execution-risk check flagged the previous lane staging dir and the fresh
  repo clones in this session: nothing was run/copied/git'd from flagged
  content. Everything below was rebuilt clean from pack zips + Dec 17 pilot +
  live baked model + so-real release asset. Landing into the clones is the
  one step waiting on explicit go-ahead to process that flagged content.

## Rebuilt clean this lane (own scripts build_dials.py / build_g9lib.py)
- creator_pilot_eirie_dials254.glb — 43,271,260 B, sha256 133431f8…
  71 base + 254 sparse pack targets (80 G8F 193, 60 FaceShifter 57, 61 ITF 4)
  = 325 body targets. NN map to Genesis8Female.dsf max 0.010 cm, 16556 distinct.
- genesis9_pack81_morphlib.glb — 7,817,956 B, sha256 c333604d…
  Built from Genesis9/Eyes/Eyelashes DSF geometry: 197 body + 8 eyes +
  1 eyelashes = 206 sparse pack-81 targets; 11 CTRL registry-only.
  Plain material, no UV/skin (morph library, named defect).
- eirie_live_dials254.glb — 113,964,344 B, sha256 a1bf769c…
  eirie_live_baked (70 body targets, 45 clips) + 254 = 324 body targets.
- All three installed into siren_league_game/models/ (overwrite previous
  lane's same-name files). Creator json/gd already wired (verified counts).
- Spawn/hub/match wiring: hub_world.gd, basketball.gd, soccer.gd
  PLAYER_MODEL -> eirie_live_dials254.glb; island.gd spawn
  laura_matsuda.glb -> eirie_live_dials254.glb. Patched sources in land/game/.
- Kiriko: Kiriko-complete.glb from so-real release complete-models-v1
  (57,744,244 B, sha256 4f6b5143…): 414 body morph targets, 267 panty targets,
  source outfit = panty + mask + hair + brows/lashes, tattoos in textures,
  0 animations. This is the morph-complete re-export; Leonida GLB (0 morphs,
  no outfit) is superseded by this file. Not yet swapped into so-real repo
  scenes (landing blocked, see above).

## Proof (Godot 4.7.2, llvmpipe, 640x480, 91 frames, 15.2 s)
land/lane5_proof.mp4 + contact_sheet.jpg + contact_sheet2.jpg + godot.log
Log: pilot blend max 325, skin surfaces swapped 4, g9 blend max 197,
kiriko blend max 414, live blend max 324, live anims 45, playing Crouch_Idle_Loop.
Eye-checked: pack80 thicker/huge visibly ramps front+side; implant
Fake Boobs/Butts visibly ramps; MouthSmile + Nose Remove visible in face
closeup; Arzu skin-set visibly changes skin tone/texture; Kiriko face morph
segment shows green hair, white mask/hat, neck/arm tattoos; live model
animates (crouch idle) with pack80 ramp.

## Defects named
- G9 segment in video is static: shoot script used wrong dial ids
  (probe set 0 in log). Correct ids e.g. pack81_PBMSY200BellyCurve,
  pack81_PBMSY200HipsSize. G9 GLB itself verified 197 body targets in engine;
  ramp proof owed (script fix only).
- Live model segment: hair appears as orange mass between legs / head bald
  in crouch idle — hair mesh not following head in that clip, pre-existing
  live-baked issue, not caused by dial injection. Model small in frame.
- Kiriko full-body outfit not judged in contact sheets (face closeup only
  sampled); panty/mask present in GLB census, full-body shot owed.
- Kiriko-complete has 0 animations; alive/idle layer must drive her.
- G9 morphlib plain grey, no UV/skin/skin-set; library only.
- Hair/eyelash meshes do not follow new face dials (body mesh only).
- Breasts Huge at high value extreme/spherical (dial at full, not mapping).
- Godot log: pre-existing autoload parse errors (LeagueMedic/LeagueGrowth/
  CharacterData etc., stale global class cache) + missing audio samples;
  proof scene itself rendered. Creator AliveUniversal parse error seen by
  previous lane is same class-cache issue; class exists in
  league/systems/alive_universal.gd.
- Render timed out at 900 s after 91 frames (llvmpipe slow); final live
  hold truncated, video still complete segments.

## Landing state (exact)
- Overflow mhvnsnt/XXXSL-assets: packs/registry/proof already landed
  (b8fda38, 4b609fa). This lane's GLBs + creator/hub/match patch + proof
  staged in ~/workspace/lane5-redispatch-dec18/land/ (+ work/*.glb),
  NOT pushed: fresh clones failed execution-risk check, git/copy into them
  prohibited without explicit user go-ahead.
- So Real mhvnsnt/so-real: head ecbade4 unchanged; Kiriko-complete staged,
  not landed, same reason.
- XXXSL main: head d71f7b1, over quota for binaries; text patch staged in
  land/game/ for overflow/main when landing is cleared.

## Next (ranked)
1. Go-ahead to process flagged clones -> land GLBs (chunked) + patch + proof
   to XXXSL-assets, Kiriko pack + report to so-real, verify origin/main.
2. G9 ramp re-shoot with correct ids; Kiriko full-body outfit shot.
3. Full spawn->hub->match play video (board move gate), hair-follow fix.
