# Source-exact first-turn method (owner-approved 2026-12-18, Adri hair v5)

## What worked in one turn, and why the 10 turns before failed
The source file already knew where the hair sits. `adri-hair1.glb` contains
the full Adri Rig with Hair 1 Rig bone-parented under its `head` bone,
seated exactly as the source blend / first-shown picture. Every failed
version deleted that hierarchy, re-parented hair to a different bone
(DEF-spine.007), then guessed forward/pitch/scale offsets — each guess
moved it off the source seat (too far back, off-center, bald dome).
One version covered the bald dome with a hair-coloured shell: an illusion
shortcut, banned. Never cover a defect; fix placement at the source.

## The method (apply to hair, clothes, props, every attachment)
1. **Inspect the source hierarchy first.** Print parent chain, parent_type,
   parent_bone, rest world transforms. The file's own parenting IS the
   placement data. Do not delete duplicate rigs until you know which rig
   carries the authored seat.
2. **Keep source hierarchy untouched.** No manual offset/pitch/scale
   numbers. No shell/backdrop/illusion layers, ever.
3. **Follow animation by exact matrix delta from rest:**
   `child_world(t) = parent_world(t) @ parent_rest^-1 @ child_rest_world`
   computed from the file's own transforms — auto-centered/forward because
   the source tells it where to sit.
4. **Physics composes ON TOP of source pose, never replaces it.** Capture
   source chain pose quaternions first; lag/wind/collision deltas multiply
   on top, amplitude growing down the chain, roots pinned at scalp.
5. **Gate with numbers + eyes before showing:** center_dx vs scalp
   (target <10mm), front hair vs forehead line, bbox volume vs source
   (unscaled), contact sheet + close-up eye-check. Adri v5 gate:
   center_dx -3.1mm, front hair in front of forehead, source volume.
6. **If it looks wrong, measure which transform broke** (parent chain,
   rest pose retained from import, action clearing without pose reset,
   decimate destroying cards) — never guess an offset to compensate.

## Standing rules derived
- Source placement is the gate; manual offsets are a defect smell.
- Illusion shells/backdrops to hide misplacement are banned (owner
  2026-12-18). Place the actual thing correctly.
- Same video/angles when owner asks for a fix-only change; change only
  what was asked.
- This applies in So Real, XXXSL, physics lab/playground, all repos.
