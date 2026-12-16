# So Real Episode 1 (2D) - ICE BATH BRAIN - shot list

**Script source (approved):** `~/workspace/proactivity/3d-show/ICE_BATH_BRAIN_pilot_script.md` - pilot script, approved by user Dec 15, 2026 as Episode 1. Dialogue below is that script's dialogue, verbatim. No drafted lines. Role mapping from the Ep1 tub/flood test report (`~/workspace/3d-show-ep1/REPORT.md`): **Kiriko = IMPULSE (in tub), Adri = GROUNDED (towel/timer), Megami = PROPHET (filming).**

**10 shots, 112 seconds total** (script target 100-130s, ~110s at natural pace; 314 dialogue words). Every shot is Kling 4.5-sized (3-45s allowed; these run 8-14s so a failed shot is cheap to re-roll and identity resets often). Vertical 9:16 master per script, faces centre-safe for horizontal crop.

**How consistency works here:** Kling 4.5 takes NO reference-to-video - Soul ID/Elements do not plug in. Consistency = same approved 2D character sheets -> consistent start/end frame stills -> identity block repeated verbatim in every prompt (it is included in each full prompt below). Happy Wan DOES take references (up to 50 images) - use it for consistency drafts/fallbacks.

**Before any generation:** approved 2D character sheets for Kiriko/Adri/Megami must exist and be OK'd by him (see ASSEMBLY_CHECKLIST gate 1). The staging pictures in `~/workspace/3d-show-repo-staging/pictures/` are outdated base defaults (Kiriko without tattoos, Adri without hair/dress) - do NOT generate from those. Kiriko's tattoos, Adri's own hair/dress, Megami's tattoos + afro + Western Heart outfit come from the restored source versions, drawn as 2D sheets.

**Upload rule:** disposable generated frames only. Never upload source character packs - Higgsfield terms may train on inputs/outputs below Enterprise.


---

## S01 - Cold open - the quiet (9s)

- **Action:** Steam and dripping tap. Kiriko chin-deep in ice water, eyes closed, serene. Ice cubes bob. Timer beeps off-screen. She speaks without opening her eyes.
- **Camera:** Locked medium close-up on Kiriko in tub, very slow push-in.
- **Start-frame prompt (make this still first, from approved sheets):** 2D anime still, vertical: Kiriko chin-deep in a tub of ice water in a tiled locker-room bathroom, eyes closed, serene, ice cubes around her chin, steam, phone resting on tub edge, flat cel shading, clean line art.
- **End-frame prompt:** Same framing closer: Kiriko eyes still closed, tiny satisfied smile, one ice cube bobbed against her chin, steam thicker.
- **Dialogue / voice:** KIRIKO (IMPULSE), flat/serene: "Do not touch me. Do not talk to me. The cold turned my thoughts off. This is the first quiet I have had since 2019."
- **Audio / SFX:** Native audio: dripping tap, ice clinks, distant timer beep at 1s, room tone. No music.
- **Fallback if generation fails:** If face/tattoos drift: regenerate from a tighter face crop start frame. If still failing: hold start still with slow pan/zoom + ice SFX and voice over (limited-animation hold is on-style).

**Full Kling 4.5 prompt (paste as-is, attach start+end stills):**

```
CAST IDENTITY (repeat verbatim every generation; match the approved 2D character-sheet stills exactly, do not redesign): KIRIKO as IMPULSE - same face, hair shape and colour, skin tone and body as her approved 2D sheet, her tattoos exactly as drawn on the sheet, same placement and design, chin-deep in the ice tub unless the shot says she stands. ADRI as GROUNDED - same face, her own source hair and her own source dress exactly as her approved 2D sheet, towel over one shoulder, holding a small timer. MEGAMI as PROPHET - same face and skin tone as her approved 2D sheet, large afro with the same silhouette and volume in every frame, her tattoos exactly as drawn on the sheet, her own Western Heart outfit exactly as the sheet, holding her phone up filming. STYLE: real 2D anime, clean ink line art, flat cel shading, hand-drawn limited-animation look, expressive faces, NOT 3D, NOT CGI render, NOT photoreal, no 3D-model shading, no flat-angle 3D. SET (same every shot): one locker-room bathroom, white tile, one big ice-bath tub centre, bench, towels, team gear bags, drain in the floor, phone on the tub edge. Vertical 9:16 composition, faces in the centre-safe band.
SHOT S01 'Cold open - the quiet', 9 seconds, vertical 9:16, real 2D anime. Camera: Locked medium close-up on Kiriko in tub, very slow push-in. Timed beats: [0-2s] Silent cold open: steam, dripping tap, ice cubes bobbing and clinking, Kiriko motionless chin-deep, eyes closed. [2-9s] Kiriko speaks flat and serene, eyes closed, lips barely moving, no shivering: dialogue line 1. Slow push-in whole shot. End on her tiny smile. Dialogue (native audio, exact words, lip-sync to speaker): KIRIKO (IMPULSE), flat/serene: "Do not touch me. Do not talk to me. The cold turned my thoughts off. This is the first quiet I have had since 2019." Audio: Native audio: dripping tap, ice clinks, distant timer beep at 1s, room tone. No music. Keep every character on-model from first frame to last; no extra characters; no text, no captions, no watermark in frame.
```

---

## S02 - Grounded enters - the group chat (14s)

- **Action:** Adri enters with towel over shoulder holding timer like evidence, delivers line. Cut/reverse to Kiriko answering about the thoughts, sinking slightly.
- **Camera:** Wide two-shot, then internal cut to Kiriko medium close-up (Kling multi-shot in one generation).
- **Start-frame prompt (make this still first, from approved sheets):** 2D anime still, vertical wide: locker-room bathroom, Kiriko chin-deep in ice tub centre, Adri entering frame left in her own dress with towel over shoulder holding a timer up like evidence, gear bags on bench, flat cel shading.
- **End-frame prompt:** Medium close-up: Kiriko sinking an inch deeper, ice at her chin, eyes half open, deadpan; Adri's timer hand blurred in foreground edge.
- **Dialogue / voice:** ADRI (GROUNDED), dry/tired: "You have been in there eleven minutes. Your lips are the team colors. Get out." KIRIKO: "If I get out, the thoughts come back. The thoughts have a group chat. The thoughts have notifications. One of the thoughts is just a song I hate, on loop, forever."
- **Audio / SFX:** Footsteps on tile, timer beep, ice clink on sink. No music.
- **Fallback if generation fails:** Two speakers in one gen is the drift risk: if Adri/Kiriko swap or merge, split into S02a (Adri, 5s) + S02b (Kiriko, 9s) - same total seconds, one extra generation. Wan References draft first to lock both faces.

**Full Kling 4.5 prompt (paste as-is, attach start+end stills):**

```
CAST IDENTITY (repeat verbatim every generation; match the approved 2D character-sheet stills exactly, do not redesign): KIRIKO as IMPULSE - same face, hair shape and colour, skin tone and body as her approved 2D sheet, her tattoos exactly as drawn on the sheet, same placement and design, chin-deep in the ice tub unless the shot says she stands. ADRI as GROUNDED - same face, her own source hair and her own source dress exactly as her approved 2D sheet, towel over one shoulder, holding a small timer. MEGAMI as PROPHET - same face and skin tone as her approved 2D sheet, large afro with the same silhouette and volume in every frame, her tattoos exactly as drawn on the sheet, her own Western Heart outfit exactly as the sheet, holding her phone up filming. STYLE: real 2D anime, clean ink line art, flat cel shading, hand-drawn limited-animation look, expressive faces, NOT 3D, NOT CGI render, NOT photoreal, no 3D-model shading, no flat-angle 3D. SET (same every shot): one locker-room bathroom, white tile, one big ice-bath tub centre, bench, towels, team gear bags, drain in the floor, phone on the tub edge. Vertical 9:16 composition, faces in the centre-safe band.
SHOT S02 'Grounded enters - the group chat', 14 seconds, vertical 9:16, real 2D anime. Camera: Wide two-shot, then internal cut to Kiriko medium close-up (Kling multi-shot in one generation). Timed beats: [0-5s] Adri walks in, stops, holds timer up, dry and tired: dialogue line 2. [5-14s] Hard internal cut to Kiriko close-up; she sinks an inch, ice clinks, deadpan list delivery, slight head shake on 'song I hate': dialogue line 3. Dialogue (native audio, exact words, lip-sync to speaker): ADRI (GROUNDED), dry/tired: "You have been in there eleven minutes. Your lips are the team colors. Get out." KIRIKO: "If I get out, the thoughts come back. The thoughts have a group chat. The thoughts have notifications. One of the thoughts is just a song I hate, on loop, forever." Audio: Footsteps on tile, timer beep, ice clink on sink. No music. Keep every character on-model from first frame to last; no extra characters; no text, no captions, no watermark in frame.
```

---

## S03 - Prophet narrates - popsicle (14s)

- **Action:** Megami already filming on phone, narrating like a nature documentary, calm sermon delivery. Adri reacts with popsicle line, gesturing at Kiriko.
- **Camera:** Megami medium shot over her phone, internal cut to Adri two-shot with tub.
- **Start-frame prompt (make this still first, from approved sheets):** 2D anime still, vertical: Megami in her own outfit, big afro silhouette, tattoos visible, holding phone up filming toward camera-left, calm prophet expression, tiled locker room behind, flat cel shading.
- **End-frame prompt:** Adri beside the tub gesturing at chin-deep Kiriko, exasperated; Megami's phone edge visible frame right still filming.
- **Dialogue / voice:** MEGAMI (PROPHET), calm/sermon: "She is not cold. She is negotiating with pain. Athletes are just people who learned to enjoy suffering and called it discipline so nobody would stage an intervention." ADRI: "We have a game tomorrow. She is going to be a popsicle with a jersey number."
- **Audio / SFX:** Phone recording beep at start, room tone, faint ice clinks.
- **Fallback if generation fails:** Afro shape is the QC item: if afro shrinks/morphs, regenerate with end frame = start frame afro silhouette and simpler head motion (nod only). Fallback: Megami voice over Kiriko tub shot, Megami only in start/end still pan.

**Full Kling 4.5 prompt (paste as-is, attach start+end stills):**

```
CAST IDENTITY (repeat verbatim every generation; match the approved 2D character-sheet stills exactly, do not redesign): KIRIKO as IMPULSE - same face, hair shape and colour, skin tone and body as her approved 2D sheet, her tattoos exactly as drawn on the sheet, same placement and design, chin-deep in the ice tub unless the shot says she stands. ADRI as GROUNDED - same face, her own source hair and her own source dress exactly as her approved 2D sheet, towel over one shoulder, holding a small timer. MEGAMI as PROPHET - same face and skin tone as her approved 2D sheet, large afro with the same silhouette and volume in every frame, her tattoos exactly as drawn on the sheet, her own Western Heart outfit exactly as the sheet, holding her phone up filming. STYLE: real 2D anime, clean ink line art, flat cel shading, hand-drawn limited-animation look, expressive faces, NOT 3D, NOT CGI render, NOT photoreal, no 3D-model shading, no flat-angle 3D. SET (same every shot): one locker-room bathroom, white tile, one big ice-bath tub centre, bench, towels, team gear bags, drain in the floor, phone on the tub edge. Vertical 9:16 composition, faces in the centre-safe band.
SHOT S03 'Prophet narrates - popsicle', 14 seconds, vertical 9:16, real 2D anime. Camera: Megami medium shot over her phone, internal cut to Adri two-shot with tub. Timed beats: [0-9s] Megami filming, calm scripture delivery, slight slow nod, phone steady: dialogue line 4. [9-14s] Internal cut to Adri, points at Kiriko then at an imaginary jersey number: dialogue line 5. Kiriko does not react. Dialogue (native audio, exact words, lip-sync to speaker): MEGAMI (PROPHET), calm/sermon: "She is not cold. She is negotiating with pain. Athletes are just people who learned to enjoy suffering and called it discipline so nobody would stage an intervention." ADRI: "We have a game tomorrow. She is going to be a popsicle with a jersey number." Audio: Phone recording beep at start, room tone, faint ice clinks. Keep every character on-model from first frame to last; no extra characters; no text, no captions, no watermark in frame.
```

---

## S04 - The water gets it - modern religion (14s)

- **Action:** Kiriko sinking deeper, serene, water line at chin, delivers water lines. Megami, still filming, delivers baptize/modern religion line. NOTE: script production notes say cut Megami's line first if episode runs long - keep in draft, cut in edit if needed (saves ~6s).
- **Camera:** Kiriko close-up slow push-in, internal cut to Megami medium.
- **Start-frame prompt (make this still first, from approved sheets):** 2D anime still, vertical close-up: Kiriko chin-deep, ice cubes framing her face, eyes closed then opening, waterline at chin, tattoos visible on shoulders above water, steam, flat cel shading.
- **End-frame prompt:** Megami filming, one eyebrow raised, phone tilted, delivering punchline to her own camera; tub edge and phone-on-tub visible low in frame.
- **Dialogue / voice:** KIRIKO: "The water gets it. The water does not ask me about my five-year plan. The water does not say 'per my last message.'" MEGAMI: "We baptize ourselves in ice to feel reborn, then check our phones in the tub. Modern religion. Suffering, but make it content."
- **Audio / SFX:** Water slosh, ice clinks louder on sink, dripping tap.
- **Fallback if generation fails:** If tattoo placement drifts on shoulders, crop tighter (face + waterline only, shoulders out). Megami half is the designated cut - dropping it is script-approved, not a failure.

**Full Kling 4.5 prompt (paste as-is, attach start+end stills):**

```
CAST IDENTITY (repeat verbatim every generation; match the approved 2D character-sheet stills exactly, do not redesign): KIRIKO as IMPULSE - same face, hair shape and colour, skin tone and body as her approved 2D sheet, her tattoos exactly as drawn on the sheet, same placement and design, chin-deep in the ice tub unless the shot says she stands. ADRI as GROUNDED - same face, her own source hair and her own source dress exactly as her approved 2D sheet, towel over one shoulder, holding a small timer. MEGAMI as PROPHET - same face and skin tone as her approved 2D sheet, large afro with the same silhouette and volume in every frame, her tattoos exactly as drawn on the sheet, her own Western Heart outfit exactly as the sheet, holding her phone up filming. STYLE: real 2D anime, clean ink line art, flat cel shading, hand-drawn limited-animation look, expressive faces, NOT 3D, NOT CGI render, NOT photoreal, no 3D-model shading, no flat-angle 3D. SET (same every shot): one locker-room bathroom, white tile, one big ice-bath tub centre, bench, towels, team gear bags, drain in the floor, phone on the tub edge. Vertical 9:16 composition, faces in the centre-safe band.
SHOT S04 'The water gets it - modern religion', 14 seconds, vertical 9:16, real 2D anime. Camera: Kiriko close-up slow push-in, internal cut to Megami medium. Timed beats: [0-8s] Kiriko sinks an inch deeper, ice clinking, eyes open halfway, serene: dialogue line 6. [8-14s] Internal cut Megami, calm, tiny shrug on 'make it content': dialogue line 7. Dialogue (native audio, exact words, lip-sync to speaker): KIRIKO: "The water gets it. The water does not ask me about my five-year plan. The water does not say 'per my last message.'" MEGAMI: "We baptize ourselves in ice to feel reborn, then check our phones in the tub. Modern religion. Suffering, but make it content." Audio: Water slosh, ice clinks louder on sink, dripping tap. Keep every character on-model from first frame to last; no extra characters; no text, no captions, no watermark in frame.
```

---

## S05 - The phone buzzes (9s)

- **Action:** Phone on tub edge buzzes and creeps a centimetre toward the water. All three stare at it. Kiriko, without moving, gives the died-disciplined line.
- **Camera:** Hard cut to phone close-up on tub edge, pull back to three-shot stare.
- **Start-frame prompt (make this still first, from approved sheets):** 2D anime still, vertical close-up: smartphone on wet tub edge vibrating, motion lines, water and ice below it, three blurred faces in background all staring at the phone, flat cel shading.
- **End-frame prompt:** Three-shot: Kiriko chin-deep staring at phone, Adri leaning in, Megami filming the phone instead of Kiriko; phone stopped near edge.
- **Dialogue / voice:** KIRIKO: "Do not read that. If it is Coach, I died in here. Tell her I died disciplined. Put it on the banner."
- **Audio / SFX:** Phone buzz loud and dry, room tone drops out under it, single ice clink at end.
- **Fallback if generation fails:** Phone creep is a small-motion shot - if model melts the phone, do it as still + 2-frame jitter in edit with buzz SFX (cheapest shot to fake in limited animation).

**Full Kling 4.5 prompt (paste as-is, attach start+end stills):**

```
CAST IDENTITY (repeat verbatim every generation; match the approved 2D character-sheet stills exactly, do not redesign): KIRIKO as IMPULSE - same face, hair shape and colour, skin tone and body as her approved 2D sheet, her tattoos exactly as drawn on the sheet, same placement and design, chin-deep in the ice tub unless the shot says she stands. ADRI as GROUNDED - same face, her own source hair and her own source dress exactly as her approved 2D sheet, towel over one shoulder, holding a small timer. MEGAMI as PROPHET - same face and skin tone as her approved 2D sheet, large afro with the same silhouette and volume in every frame, her tattoos exactly as drawn on the sheet, her own Western Heart outfit exactly as the sheet, holding her phone up filming. STYLE: real 2D anime, clean ink line art, flat cel shading, hand-drawn limited-animation look, expressive faces, NOT 3D, NOT CGI render, NOT photoreal, no 3D-model shading, no flat-angle 3D. SET (same every shot): one locker-room bathroom, white tile, one big ice-bath tub centre, bench, towels, team gear bags, drain in the floor, phone on the tub edge. Vertical 9:16 composition, faces in the centre-safe band.
SHOT S05 'The phone buzzes', 9 seconds, vertical 9:16, real 2D anime. Camera: Hard cut to phone close-up on tub edge, pull back to three-shot stare. Timed beats: [0-2s] Hard cut phone close-up: buzz, phone creeps toward water, all sound drops except buzz. [2-9s] Pull back three-shot, nobody moves except eyes; Kiriko deadpan: dialogue line 8. Megami slowly re-aims her filming phone at the tub phone. Dialogue (native audio, exact words, lip-sync to speaker): KIRIKO: "Do not read that. If it is Coach, I died in here. Tell her I died disciplined. Put it on the banner." Audio: Phone buzz loud and dry, room tone drops out under it, single ice clink at end. Keep every character on-model from first frame to last; no extra characters; no text, no captions, no watermark in frame.
```

---

## S06 - Coach knows (11s)

- **Action:** Adri reads the phone anyway, quotes Coach. Kiriko's eyes open fully, paranoid spiral: camera? content?
- **Camera:** Adri medium reading phone, internal cut Kiriko close-up eyes snapping open.
- **Start-frame prompt (make this still first, from approved sheets):** 2D anime still, vertical: Adri in her own dress holding the tub phone at arm's length reading it, towel on shoulder, Kiriko chin-deep blurred behind her, flat cel shading.
- **End-frame prompt:** Kiriko close-up eyes wide open for first time, staring up at ceiling corner like looking for a camera, ice at chin.
- **Dialogue / voice:** ADRI (reading): "It is Coach. She says, and I quote, 'whoever is still in the ice bath, get out, you are not proving anything.'" KIRIKO: "She knows. How does she always know. Is there a camera. Are we the content."
- **Audio / SFX:** Phone unlock click, room tone back, faint buzz echo.
- **Fallback if generation fails:** If reading-phone hands fail QC, Adri holds phone low out of frame and reads looking down - hands never shown. Kiriko half can be still + eye-open end frame crossfade in edit.

**Full Kling 4.5 prompt (paste as-is, attach start+end stills):**

```
CAST IDENTITY (repeat verbatim every generation; match the approved 2D character-sheet stills exactly, do not redesign): KIRIKO as IMPULSE - same face, hair shape and colour, skin tone and body as her approved 2D sheet, her tattoos exactly as drawn on the sheet, same placement and design, chin-deep in the ice tub unless the shot says she stands. ADRI as GROUNDED - same face, her own source hair and her own source dress exactly as her approved 2D sheet, towel over one shoulder, holding a small timer. MEGAMI as PROPHET - same face and skin tone as her approved 2D sheet, large afro with the same silhouette and volume in every frame, her tattoos exactly as drawn on the sheet, her own Western Heart outfit exactly as the sheet, holding her phone up filming. STYLE: real 2D anime, clean ink line art, flat cel shading, hand-drawn limited-animation look, expressive faces, NOT 3D, NOT CGI render, NOT photoreal, no 3D-model shading, no flat-angle 3D. SET (same every shot): one locker-room bathroom, white tile, one big ice-bath tub centre, bench, towels, team gear bags, drain in the floor, phone on the tub edge. Vertical 9:16 composition, faces in the centre-safe band.
SHOT S06 'Coach knows', 11 seconds, vertical 9:16, real 2D anime. Camera: Adri medium reading phone, internal cut Kiriko close-up eyes snapping open. Timed beats: [0-7s] Adri reads phone, flat quote voice for Coach's words: dialogue line 9. [7-11s] Internal cut Kiriko, eyes snap open, looks ceiling corner then at Megami's phone: dialogue line 10, faster, paranoid. Dialogue (native audio, exact words, lip-sync to speaker): ADRI (reading): "It is Coach. She says, and I quote, 'whoever is still in the ice bath, get out, you are not proving anything.'" KIRIKO: "She knows. How does she always know. Is there a camera. Are we the content." Audio: Phone unlock click, room tone back, faint buzz echo. Keep every character on-model from first frame to last; no extra characters; no text, no captions, no watermark in frame.
```

---

## S07 - We are the content - the plug (10s)

- **Action:** Megami zooms in, delivers content line. Adri has had enough: pulls drain plug. Nothing happens. Single drip. Silence.
- **Camera:** Megami phone-POV feel medium, internal cut wide: Adri pulls plug, all wait.
- **Start-frame prompt (make this still first, from approved sheets):** 2D anime still, vertical: Megami filming, zooming phone toward camera, calm smile, afro silhouette, tattoos, own outfit, locker room tile, flat cel shading.
- **End-frame prompt:** Wide: Adri bent over tub side holding pulled drain plug on its chain, Kiriko chin-deep unbothered, Megami filming, one drip falling, everyone frozen waiting.
- **Dialogue / voice:** MEGAMI: "We have always been the content. The tub is just honest about it. Cold water, warm audience." ADRI: "Enough. Plug. Now."
- **Audio / SFX:** Plug chain rattle, then silence, single drip at 9s. Silence is the joke - do not fill it.
- **Fallback if generation fails:** Plug/hands close-up is high-risk: keep wide shot, plug small in frame. If generation fills silence with music, mute native track in edit and lay drip SFX manually.

**Full Kling 4.5 prompt (paste as-is, attach start+end stills):**

```
CAST IDENTITY (repeat verbatim every generation; match the approved 2D character-sheet stills exactly, do not redesign): KIRIKO as IMPULSE - same face, hair shape and colour, skin tone and body as her approved 2D sheet, her tattoos exactly as drawn on the sheet, same placement and design, chin-deep in the ice tub unless the shot says she stands. ADRI as GROUNDED - same face, her own source hair and her own source dress exactly as her approved 2D sheet, towel over one shoulder, holding a small timer. MEGAMI as PROPHET - same face and skin tone as her approved 2D sheet, large afro with the same silhouette and volume in every frame, her tattoos exactly as drawn on the sheet, her own Western Heart outfit exactly as the sheet, holding her phone up filming. STYLE: real 2D anime, clean ink line art, flat cel shading, hand-drawn limited-animation look, expressive faces, NOT 3D, NOT CGI render, NOT photoreal, no 3D-model shading, no flat-angle 3D. SET (same every shot): one locker-room bathroom, white tile, one big ice-bath tub centre, bench, towels, team gear bags, drain in the floor, phone on the tub edge. Vertical 9:16 composition, faces in the centre-safe band.
SHOT S07 'We are the content - the plug', 10 seconds, vertical 9:16, real 2D anime. Camera: Megami phone-POV feel medium, internal cut wide: Adri pulls plug, all wait. Timed beats: [0-6s] Megami slow zoom-in feel, calm: dialogue line 11. [6-10s] Internal cut wide: Adri says line 12, pulls plug with a yank, chain rattles, NOTHING happens, single drip, 1.5s silence, all three stare at tub. Dialogue (native audio, exact words, lip-sync to speaker): MEGAMI: "We have always been the content. The tub is just honest about it. Cold water, warm audience." ADRI: "Enough. Plug. Now." Audio: Plug chain rattle, then silence, single drip at 9s. Silence is the joke - do not fill it. Keep every character on-model from first frame to last; no extra characters; no text, no captions, no watermark in frame.
```

---

## S08 - The blockage - flood trigger (8s)

- **Action:** Kiriko smug about drain respecting quiet. Adri: blockage, move. Kiriko shifts weight - water level drops all at once, wave starts over tub side.
- **Camera:** Two-shot Adri/Kiriko, then low angle as wave crests tub edge.
- **Start-frame prompt (make this still first, from approved sheets):** 2D anime still, vertical: Kiriko chin-deep smug tiny smile, Adri standing over tub holding plug chain, annoyed, Megami filming at frame edge, flat cel shading.
- **End-frame prompt:** Low angle: Kiriko shifted sideways in tub, water wave cresting over tub edge toward camera, ice cubes spilling, Adri stepping back, phone sliding on tub edge.
- **Dialogue / voice:** KIRIKO: "See. Even the drain respects the quiet." ADRI: "That is not respect, that is a blockage. Move."
- **Audio / SFX:** Drain glug, water surge, ice spill clatter, phone scrape.
- **Fallback if generation fails:** Water physics is the hardest gen: if wave melts characters, cut on crest (end frame) and let S09 carry flood aftermath; or Wan References attempt for this shot only. Still+pan of crest frame + surge SFX also works.

**Full Kling 4.5 prompt (paste as-is, attach start+end stills):**

```
CAST IDENTITY (repeat verbatim every generation; match the approved 2D character-sheet stills exactly, do not redesign): KIRIKO as IMPULSE - same face, hair shape and colour, skin tone and body as her approved 2D sheet, her tattoos exactly as drawn on the sheet, same placement and design, chin-deep in the ice tub unless the shot says she stands. ADRI as GROUNDED - same face, her own source hair and her own source dress exactly as her approved 2D sheet, towel over one shoulder, holding a small timer. MEGAMI as PROPHET - same face and skin tone as her approved 2D sheet, large afro with the same silhouette and volume in every frame, her tattoos exactly as drawn on the sheet, her own Western Heart outfit exactly as the sheet, holding her phone up filming. STYLE: real 2D anime, clean ink line art, flat cel shading, hand-drawn limited-animation look, expressive faces, NOT 3D, NOT CGI render, NOT photoreal, no 3D-model shading, no flat-angle 3D. SET (same every shot): one locker-room bathroom, white tile, one big ice-bath tub centre, bench, towels, team gear bags, drain in the floor, phone on the tub edge. Vertical 9:16 composition, faces in the centre-safe band.
SHOT S08 'The blockage - flood trigger', 8 seconds, vertical 9:16, real 2D anime. Camera: Two-shot Adri/Kiriko, then low angle as wave crests tub edge. Timed beats: [0-3s] Kiriko smug, eyes closed again: dialogue line 13. [3-6s] Adri flat: dialogue line 14, points. [6-8s] Kiriko shifts weight, deep glug, water level drops, wave crests over side toward camera, phone slides and stops at edge. Dialogue (native audio, exact words, lip-sync to speaker): KIRIKO: "See. Even the drain respects the quiet." ADRI: "That is not respect, that is a blockage. Move." Audio: Drain glug, water surge, ice spill clatter, phone scrape. Keep every character on-model from first frame to last; no extra characters; no text, no captions, no watermark in frame.
```

---

## S09 - Sitting on the drain (11s)

- **Action:** Flood spreads across floor tiles soaking Adri's shoes and gear bags. Megami delighted, still filming, delivers sitting-on-the-drain sermon over the flood.
- **Camera:** Low angle flood across tiles, tilt up to Megami filming, Adri wet shoes in foreground.
- **Start-frame prompt (make this still first, from approved sheets):** 2D anime still, vertical low angle: water flooding across locker-room floor tiles, ice cubes scattered, Adri's wet shoes and soaked gear bag foreground, tub behind, flat cel shading.
- **End-frame prompt:** Megami filming delighted, flood water around her shoes, Adri staring down at wet shoes, Kiriko still in tub background, phone safe at tub edge.
- **Dialogue / voice:** MEGAMI: "She was sitting on the drain the whole time. The blockage was never spiritual. It was just her. It is always just us, sitting on the thing we are waiting to clear."
- **Audio / SFX:** Flood splash, water spreading, ice skittering on tile, last phone buzz at 2s.
- **Fallback if generation fails:** If flood looks like 3D fluid render (breaks 2D law look), regenerate with 'flat anime water shapes, graphic wave silhouettes' added; fallback animated still: flood still with 2-frame waterline jitter + splash SFX.

**Full Kling 4.5 prompt (paste as-is, attach start+end stills):**

```
CAST IDENTITY (repeat verbatim every generation; match the approved 2D character-sheet stills exactly, do not redesign): KIRIKO as IMPULSE - same face, hair shape and colour, skin tone and body as her approved 2D sheet, her tattoos exactly as drawn on the sheet, same placement and design, chin-deep in the ice tub unless the shot says she stands. ADRI as GROUNDED - same face, her own source hair and her own source dress exactly as her approved 2D sheet, towel over one shoulder, holding a small timer. MEGAMI as PROPHET - same face and skin tone as her approved 2D sheet, large afro with the same silhouette and volume in every frame, her tattoos exactly as drawn on the sheet, her own Western Heart outfit exactly as the sheet, holding her phone up filming. STYLE: real 2D anime, clean ink line art, flat cel shading, hand-drawn limited-animation look, expressive faces, NOT 3D, NOT CGI render, NOT photoreal, no 3D-model shading, no flat-angle 3D. SET (same every shot): one locker-room bathroom, white tile, one big ice-bath tub centre, bench, towels, team gear bags, drain in the floor, phone on the tub edge. Vertical 9:16 composition, faces in the centre-safe band.
SHOT S09 'Sitting on the drain', 11 seconds, vertical 9:16, real 2D anime. Camera: Low angle flood across tiles, tilt up to Megami filming, Adri wet shoes in foreground. Timed beats: [0-3s] Low angle: flood sheet spreads across tiles, ice cubes sliding, soaks Adri's shoes and gear bags, splash sounds. [3-11s] Tilt up to Megami, delighted sermon delivery, gestures at tub then at all of them: dialogue line 15. Dialogue (native audio, exact words, lip-sync to speaker): MEGAMI: "She was sitting on the drain the whole time. The blockage was never spiritual. It was just her. It is always just us, sitting on the thing we are waiting to clear." Audio: Flood splash, water spreading, ice skittering on tile, last phone buzz at 2s. Keep every character on-model from first frame to last; no extra characters; no text, no captions, no watermark in frame.
```

---

## S10 - Still quiet - end card (12s)

- **Action:** Kiriko stands up in tub dripping, flooded bathroom, completely calm: still quiet. Adri stares at wet shoes. Megami to camera end-card line. End card: title, roster names, new episode tag, dripping over credits.
- **Camera:** Wide locked three-shot, then hard cut end card (made in edit, not generated).
- **Start-frame prompt (make this still first, from approved sheets):** 2D anime still, vertical wide: flooded locker room, Kiriko standing in tub dripping calm (recovery attire as approved sheet), Adri staring at wet shoes, Megami filming, ice cubes on floor, flat cel shading.
- **End-frame prompt:** Same wide, Megami turned to camera for final line, Kiriko serene, Adri defeated; hold for end-card cut.
- **Dialogue / voice:** KIRIKO: "Still quiet though." ADRI: "I am going to hear that sentence in my sleep." MEGAMI (to camera): "Episode one. Nobody got out clean. Nobody ever does. That is the whole show."
- **Audio / SFX:** Dripping water over everything, wet shoe squeak, room tone. End card: drips only.
- **Fallback if generation fails:** Standing-in-tub full body is identity-drift peak: if body/outfit drifts, Kiriko stays seated chin-deep for line 16 (joke survives), or crop waist-up. End card never generated - text in edit only.

**Full Kling 4.5 prompt (paste as-is, attach start+end stills):**

```
CAST IDENTITY (repeat verbatim every generation; match the approved 2D character-sheet stills exactly, do not redesign): KIRIKO as IMPULSE - same face, hair shape and colour, skin tone and body as her approved 2D sheet, her tattoos exactly as drawn on the sheet, same placement and design, chin-deep in the ice tub unless the shot says she stands. ADRI as GROUNDED - same face, her own source hair and her own source dress exactly as her approved 2D sheet, towel over one shoulder, holding a small timer. MEGAMI as PROPHET - same face and skin tone as her approved 2D sheet, large afro with the same silhouette and volume in every frame, her tattoos exactly as drawn on the sheet, her own Western Heart outfit exactly as the sheet, holding her phone up filming. STYLE: real 2D anime, clean ink line art, flat cel shading, hand-drawn limited-animation look, expressive faces, NOT 3D, NOT CGI render, NOT photoreal, no 3D-model shading, no flat-angle 3D. SET (same every shot): one locker-room bathroom, white tile, one big ice-bath tub centre, bench, towels, team gear bags, drain in the floor, phone on the tub edge. Vertical 9:16 composition, faces in the centre-safe band.
SHOT S10 'Still quiet - end card', 12 seconds, vertical 9:16, real 2D anime. Camera: Wide locked three-shot, then hard cut end card (made in edit, not generated). Timed beats: [0-3s] Kiriko stands in tub, water pouring off, calm: dialogue line 16. [3-7s] Adri looks at wet shoes, tired: dialogue line 17. [7-11s] Megami turns to camera: dialogue line 18. [11-12s] Hold wide, drip sounds, hard cut to end card in edit (generate only 11s of action; card is edit-made, but generation length stays 12s for hold - trim in edit). Dialogue (native audio, exact words, lip-sync to speaker): KIRIKO: "Still quiet though." ADRI: "I am going to hear that sentence in my sleep." MEGAMI (to camera): "Episode one. Nobody got out clean. Nobody ever does. That is the whole show." Audio: Dripping water over everything, wet shoe squeak, room tone. End card: drips only. Keep every character on-model from first frame to last; no extra characters; no text, no captions, no watermark in frame.
```
