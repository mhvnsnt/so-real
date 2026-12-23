# Stance / feminine walk dials - options pack (Dec 23, 2026)

## Approval gate first
v17 is locked and unchanged. Video sha256
`c58e17a2f1a4594261d3207dde9ca569e4905c9130d71cc4c656ab5cee5c9fbf`
verified by `validate.py` at pack build. Nothing here is applied to any
scene. Variants are shown for approval only; a variant enters a scene
only after owner picks it on a proof.

## Direct answer: how we get more stance/walk dials
Three different things get called "dials". Keeping them separate is the
whole answer:

1. **Morph dials (Genesis 8/9 shape)** - held: 718-entry universal
   registry (G8F 278, G8M 200, G9 215, eyes/lashes/tints), Kiriko
   414 to 865 targets, Kemela G9 195 dials. These change body/face
   shape. They do not make a stance or a walk. Their job here: every
   stance/walk dial must re-fit per body shape (hand-on-hip point,
   arms clearing hips, feet planting), so shape dials feed the fit,
   not the motion.
2. **Pose-control dials (DAZ ERC)** - one slider drives many joint
   rotations. This is the authored stance-dial mechanism. DAZ walk
   products are built on it: Feet Twist, Legs Out, Arms Up Down,
   Hand Grasp adjust the walk per body. Quick Step notes give casual
   values: Feet Twist outside 15%, Legs Out 2%. Hand on Hip uses
   Right Hand Grasp + Arms Up Down per body size. Runway MK3 uses
   pose controls to add asymmetry because real walks are not
   symmetrical. Pose Architect pattern: dials account for centre of
   balance, leg dials keep foot contact, then extract to a standard
   pose. Our equivalent already exists in v17 code as hard numbers;
   this pack names them as dials with ranges and per-model defaults.
3. **aniBlocks + partial poses (authored library)** - timed clips and
   upper/lower/arm/head partials. Everyday Walking for G9 + G8
   females: 35 full + 140 partial + mirrored. Walk Feminine for
   Fashion Shows G8/8.1: flat/heel/long-toe walks plus 7 arm, 6 hand,
   12 face, 3 breast layers. Flat Foot / High Heel aniBlocks: spot
   and forward, 3 breast/glute strengths. PTF Idle States G9: 24
   female idle poses + mirrors (bored, fidget, leaning, looking
   around, shifting, pacing). Partials and mirrors are how variations
   multiply across models without authoring every combination.
   Generation Bridge (held) transfers poses/expressions/animation
   between generations via an 89-role bone table; it does not convert
   morph deltas. That bone-role table is the same idea as our
   Kiriko/Adri bone maps.

Paid DAZ packs above are pattern references only. None bought, none
presented as candidates, per free-only rule. The mechanism is copied,
not the files.

## What is already held free (use first)
- Shipped own-rig clips: KirikoWalk, AdriWalk (locked v6 standard,
  cadence 111 vs 103 steps/min, stride cycle 1.35m vs 1.45m).
- UAL1 46 clips / UAL2 43 clips: Walk, Walk_Formal, Walk_Carry,
  idles Talking, FoldArms, TalkingPhone, Lantern, No, Dance, Formal.
- CMU mocap lady walks 137_04/16/29 held and retarget-proven
  Dec 13-14; 137_38 Sexy Lady / 137_24 Graceful are fetch items.
- Universal morph registry + Kemela G9 preset for per-body fit.
- v11 crossfade blending: frame 1 in stance, smootherstep, root
  velocity on same curve, clip owns gait.

## Dial pack built (options only)
`stance_walk_dials.json`: 15 stance dials + 13 walk dials. Defaults
are the exact v17 numbers read from scene.py (validate.py checks
them against the file): Kiriko weight on left leg, hip cock 0.055,
sway 0.045 at 0.9 rad/s, soft knee 0.16, turnout 0.30, hands on
hips, hair touch; Adri sway 0.075 at 1.7 rad/s, bounce 0.010m,
toe tap 0.28 rad, hands clasped front 0.95. Walk dials layer over
the shipped clip as additive deltas (Feet Twist, Legs Out, Arms Up
Down, Hand Grasp, hip sway add, arm swing add, knee lift add,
asymmetry, bounce add), all default 0 in v17, so default = v17
exactly.

Per-model fit: same dial values, bone-role map per model (Kiriko G8
names, Adri DEF names with .001 segment sharing, Kemela G9 map to
build, Pond/Megami/Eirie measured per body). Hand targets are
measured per body shape, never copied numbers. Hair gate, floor
gate, self-collision gate, facing==velocity, no foot skate
(root speed = stride x cadence) apply to every variant proof.

## Variants for approval (none applied)
- A Sultry contrapposto+ - Kiriko direction pushed, hand-on-hip walk.
- B Bright bounce+ - Adri direction pushed, quicker cadence.
- C Runway / fashion - hip sway add, asymmetry, layered arm/hand/face.
- D Everyday casual - Feet Twist +0.15, Legs Out 0.02, relaxed stance.
- E Idle states - bored/fidget/lean/look-around/shift/pace, mirrored.
- F Held free clips per girl - UAL/CMU assignments already proven.

## Ranked next (after owner pick)
1. Proof video of picked variant(s) only, side by side with v17
   defaults, same camera, gates printed, name on panel.
2. Kemela G9 bone-role map + hand-target fit, same dials on G9.
3. Partial-pose library: split stance dials into upper/lower/arm/
   head partials with mirrors, Everyday Walking pattern.
4. Fetch CMU 137_38/24 free; assign distinct lady walks per girl.
5. G8<->G9 morph crosswalk validation on 95 shared SY dials so shape
   fit follows stance dials across generations.

Sources: DAZ product pages for Walk Cycle / Quick Step / Hand on Hip
/ Flat Foot / High Heel / Walk Feminine 86572 / Everyday Walking
G9+G8 / PTF Idle States 118308 (pattern reference, paid, not bought);
held reports universal-dials-dec19, xxxsl-real-walks,
xxxsl-walk-variety; v17 scene.py and REPORT.md.
