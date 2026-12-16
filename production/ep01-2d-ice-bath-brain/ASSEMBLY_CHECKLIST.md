# Assembly checklist — from pack to finished episode

Order matters: each step finishes something watchable. Do not skip ahead to
polish. Check boxes in order; update `shot_manifest.json` status per shot
(`not_started → stills_done → draft_done → picked → final_done → in_edit`).

## Gate 1 — 2D character sheets (today, $0, needs his OK)

- [ ] Draw/generate one 2D sheet per girl from restored source versions:
      Kiriko (tattoos exactly, own hair), Adri (own hair + own dress),
      Megami (afro silhouette, tattoos, Western Heart outfit). Front +
      3/4 + face close-up each, flat cel shading, same line style.
      Do NOT use `~/workspace/3d-show-repo-staging/pictures/` (outdated base
      defaults: Kiriko no tattoos, Adri no hair/dress).
- [ ] Show sheets to him. **His OK locks identity.** No generation before this.
- [ ] Lock set sheet: locker-room bathroom layout (tub centre, bench, bags,
      drain, phone spot) so every shot's background matches.

## Gate 2 — Start/end stills (today, $0 prep)

- [ ] Make 20 stills (start+end × 10 shots) from SHOT_LIST.md prompts,
      on-model from locked sheets, vertical 9:16, faces centre-safe.
      Grease Pencil / drawing cleanup where a still drifts — real 2D way.
- [ ] Eye-check all 20 side by side: same faces, afro volume, tattoo
      placement, Adri dress/hair, Megami outfit. Fix stills now; Kling
      cannot fix a drifting start frame.
- [ ] Name: `stills/S01_start.png`, `S01_end.png`, … These are the only
      frames ever uploaded (disposable). Source packs never upload.

## Gate 3 — Edit skeleton (today, $0)

- [ ] Timeline at 112s: 10 placeholder clips (start still, slow pan) at shot
      durations, scratch voice (TTS or read-in) on script lines, captions
      burned-in style, one line at a time, big (script spec).
- [ ] End card built in edit: title, Kiriko/Adri/Megami names, "new episode"
      tag. Never AI-generated text.
- [ ] Export skeleton, watch it. Timing/joke check before spending a credit:
      if long, script-approved first cut = Megami "modern religion" line (S04).

## Gate 4 — Draft generation (waits on his $19 word; hand-run higgsfield.ai)

- [ ] Re-check live pricing/plan card first (Wan free count, free-1080p
      upscale rule, promo end). Screenshot rates into pack folder.
- [ ] Spend free draft gens on S02 + S03 (14s each). Draft remaining 8 at
      480p. Paste full prompt from SHOT_LIST.md, attach start+end stills.
- [ ] Optional consistency pre-pass: free Happy Wan gen as References test
      (S02+S03+S04 combined 42s, or S08) before Kling drafts.
- [ ] Download every draft immediately, name `drafts/S01_draft_v1.mp4` etc.
      Nothing sits in downloads/temp — file into pack folder same session.

## Gate 5 — Pick + rough cut (the first finish line)

- [ ] QC each draft (gates below). Re-roll failures at draft price only;
      use per-shot fallbacks in SHOT_LIST.md before third re-roll
      (split shot / Wan References / still+pan).
- [ ] Voice check S01–S03: same voice per girl across shots? If native
      voices drift, decision: keep native (lip-sync) vs mute + TTS/recorded
      dub in edit (voice consistency, anime flap). Decide once, apply to all.
- [ ] Assemble picked drafts into skeleton timeline, captions timed to
      actual dialogue, SFX pass (ice, buzz, plug silence, flood).
- [ ] Export rough cut, **show him the video**. This is finished v0.

## Gate 6 — 1080p finals

- [ ] Free 1080p gen on longest/hero shot (S02 or S04). Remaining finals in
      priority order until credits run out (COSTS.md plan): S01, S10, S09,
      S05, then rest. Shots left at 480p get edit upscale for v1.
- [ ] Same prompt + same stills as picked draft. QC vs draft side by side.
- [ ] Swap finals into same timeline. No re-edit.

## Gate 7 — Audio, captions, export

- [ ] Mix: dialogue front, ice/water/buzz/plug-silence/flood SFX, drips over
      end card. No music unless he asks (script: none).
- [ ] Captions burned in, big, one line at a time, checked against script
      verbatim. No other on-screen text except end card.
- [ ] Export master: vertical 1080×1920, H.264 MP4, 24fps, AAC stereo.
      (Kling "1080p" may arrive ~1072×1888 — pad/scale to 1080×1920 in edit,
      do not stretch.) Horizontal 1920×1080 crop version second, centre-safe.
- [ ] File naming: `so-real-ep1-2d_ICE-BATH-BRAIN_v1_1080x1920.mp4`,
      rough cut `..._roughcut_v0_1080x1920.mp4`, shots `finals/S01_final_v1.mp4`.
- [ ] Watch full export start to finish before calling it done. Then land
      pack + episode in repo same session (coordinator lands; hashes noted).

## QC gates (every shot, by eye, zoomed — file PASS is not enough)

- [ ] **Identity drift:** face/hair/skin/body match locked sheet first→last frame.
- [ ] **Tattoos:** Kiriko + Megami placement/design unchanged, none invented/missing.
- [ ] **Afro:** Megami silhouette/volume constant, no shrink/morph/white pieces.
- [ ] **Adri:** own hair + own dress intact, towel/timer consistent.
- [ ] **Hands/props:** fingers, phone shape, timer, plug chain — no melts.
      Fail → fallback framing (hands out of shot) before re-roll spend.
- [ ] **2D look:** line art + cel shading throughout; any 3D-render drift
      (esp. S08/S09 water) fails the 2D law — regenerate graphic/flat.
- [ ] **Dialogue:** exact script words, right speaker, lip-sync plausible,
      voice consistent per girl.
- [ ] **No** extra characters, no generated text/captions/watermark in frame.
