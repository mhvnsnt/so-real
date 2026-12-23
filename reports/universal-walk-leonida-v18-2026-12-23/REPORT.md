# Universal Walk Leonida v18 - feminine arm dials on default-draft walks

Date: 2026-12-23. Owner order Dec 23 01:00 CST: save current walks as
default drafts, pull poses/stances/feminine walk mocap/dials, build authored
feminine walks ON TOP of current walks, arms move better / more feminine /
sexy / convincing real woman, individual not same, wire in and push to repo.
Cut: universal-walk-leonida-v18.mp4, FULL 60 frames, native 1280x720,
12fps, 5.0s, idle to walk to idle, sha256
04c10e5bbe1a6875ebbf5b717cf06b885148d5211c51526d5b70dcc7c1cd19ed.
Contact sheet frames 1/20/40/60 eye-checked: feminine idle, walk with arms
counter-swinging opposite legs and soft bent elbows, walk, idle with hair
touch; feet planted contact shadows; Adri hair seated; Kiriko source outfit
and tattoos; cars visible, pedestrians behind, tree, cloudy sky.

## Default draft walks saved (never edited)
default-draft-walks/: kiriko_default_draft_walk.json sha256
69859db8d9c522a178dd67e2e08f025bcc775535b8c3a6d178585b5a00f65a8e
(KirikoWalk shipped own-rig 32f@24, 111spm, 1.35m cycle);
adri_default_draft_walk.json sha256
a3807b115cce3116b2c028385422afb8c49fa8d762b77c8b89d1a160db9389f6
(AdriWalk shipped own-rig 32f@24, 103spm, 1.45m cycle);
stance_walk_dials_v17_defaults.json; README with v17 video sha
c58e17a2...fbf. ARM_LAYER=0 reproduces v17 walk exactly, default always
gettable back.

## Pulled / studied
- CMU Graphics Lab mocap subject 137 stylized motions: 137_38 Sexy Lady
  Walk, 137_24 Graceful Lady Walk, 137_37/23 waits (mocap.cs.cmu.edu,
  free for all uses). Direct server gave empty reply Dec 23; a BVH mirror
  clone failed the execution-risk check and its content was NOT used.
  Held CMU lady walks 137_04/16/29 remain retarget-proven from Dec 13-14.
- DAZ Genesis 8 pose-control dials: Quick Step (Feet Twist outside 15%,
  Legs Out 2% casual; Arms Up Down fits arms to hips per body), Hand on
  Hip (Right Hand Grasp + Arms Up Down per body shape).
- DAZ aniBlock/partial pattern: Walk Feminine G8 (7 arm / 6 hand / 12 face
  / 3 breast layers), Everyday Walking G9+G8 partials+mirrors, PTF Idle
  States G9. Paid packs pattern reference only, none bought/presented.
- Biomechanics: women greater pelvic obliquity, transverse pelvis+torso
  rotation and greater arm swing; shoulder swing largely passive from
  torso counter-rotation, elbows softly bent, arms opposite legs
  (PLOS One 2020 e0237449; Bruijn preferred-speed gait).
- Poly Haven CC0 street props re-pulled fresh (hydrant, trash can, utility
  box, manhole, shutters, AC, potted plant, crate, cardboard, island tree)
  after v17 assets were swept post-landing.

## Measured defect and fix (FK from shipped action json)
Shipped arms: hand fore-aft swing Kiriko 336/345mm, Adri ~300mm, but elbow
interior angle 138-156deg mean 143-147 = near-straight stiff arms, little
elbow variation. That is the "arms not moving well enough" defect.
Feminine arm layer (additive dials over default draft, scaled by walk
envelope, idle untouched, phased opposite same-side leg, phase0 -1.77 from
handL fore-aft max clip frame 17/32): swing_add, elbow_base+pulse (soft
elbow deepens as hand comes forward, phase-lagged), carry_out (DAZ Arms Up
Down fit, hands clear wide hips), wrist_soft lag, clavicle protraction,
asymmetry, relaxed finger curl. Individual: Kiriko sultry (swing .08,
elbow .18/.12, carry .06, wrist .09, asym .20, lag .38); Adri bright
(swing .10, elbow .13/.15, carry .08, wrist .12, asym .12, lag .55).
FK after: Kiriko hand swing 484/470mm, elbow 124-145 mean 134-136;
Adri FK 461/452mm, elbow 135-146 mean 141.
In-scene GAITMEASURE cruise: Kiriko arm_swing 464mm, cadence 111, foot
swing 715mm, step width 191mm, hip sway 75mm; Adri arm_swing 344mm,
cadence 103, foot swing 564mm, step width 271mm, hip sway 67mm.
Adri in-scene swing below FK prediction is a named defect to tune next
(.001 segment chain / self-collision push interaction).

## Gates
Floor sole +4.0mm drawn surface both girls every logged frame; hair gate
0.0mm; self-collision min Kiriko +2.6mm / Adri +2.0mm over final 30-frame
chunk, positive, no pose lift; facing==velocity; camera front hemisphere.
Blend gate max 40.3deg Kiriko rShin t2.6 / 43.7deg Adri eyelid t2.9
(existing clip joints, not arm layer). Render repeatedly OOM-killed under
parallel-lane memory pressure; driver resumed from first missing frame,
no chunk presented as full cut. Final chunk frames 31-60 one process.

## Honest material state / defects
Temporary city Poly Haven CC0 + Khronos CarConcept on real Leonida layout,
never claimed GTA/Steam. No readable GTA VI own-copy folder held; SixNG/
OpenVI pipeline wired ready. Steam no-QR route still needs approve tap.
Defects: texture cap 320px under OOM pressure, softer than 2K sources;
12fps; no voice; Dani pedestrian jogs late frames (Jog_Fwd_Loop held
copy); Lilith pedestrian low detail; background buildings slab+window
shader at distance; Adri arm swing in-scene 344mm below FK target;
CMU 137_38/24 files not yet in hand (server empty, mirror not used).

## Ranked next
1. Owner verdict on arm layer; tune Adri swing up / Kiriko sultry dials.
2. CMU 137_38/24 via legitimate route, retarget arm/upper partials per girl.
3. Partial-pose library (upper/lower/arm/head + mirrors), Kemela G9 map.
4. Steam no-QR approve + owned extraction; GTA own-copy export when readable.
5. Pond/Megami/Eirie on locked standard with same dials fitted per body.
