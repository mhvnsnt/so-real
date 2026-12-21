# Animation blending standard (2026-12-20, owner order)

Owner defect: snappy/glitchy pose in first and last frames and between
idle and walk. No hand-tooled animation; shipped own-rig clips
(KirikoWalk/AdriWalk) stay the walk source, feminine idle stance is the
blend base, industry crossfade/inertialization method joins them.

## Root cause measured in v10 scene.py
`apply_kiriko_clip` / `apply_adri_clip` slerped every clip bone from
identity quaternion (`Quaternion().slerp(q, WALK_ENV)`) — i.e. from rest/
A-pose, not from the feminine idle pose just authored. As blend weight
rose, arms/legs first snapped toward rest pose, then into the walk.
Hip location likewise blended from origin. Procedural stride/knee/arm
swing in the idle base double-blended against the clip gait. Blend
curve (cubic smoothstep, 0.55 s) and root-velocity ramp were on
different timelines, so feet and body speed disagreed at transitions.

## Fix (v11, permanent standard)
1. Crossfade FROM the idle pose: capture each bone's idle
   `matrix_basis` quaternion + hip location, slerp/lerp idle -> clip.
   Never blend from identity/rest.
2. Quintic smootherstep blend weight (zero 1st/2nd derivative at both
   ends), 0.9 s transitions: idle 0-0.9 s, blend-in 0.9-1.8 s, walk,
   blend-out 3.1-4.0 s, idle to end. Frame 1 already in stance.
3. Root velocity uses the exact same curve/timeline as blend weight
   (velocity-matched transition, industry locomotion method).
4. Clip owns gait and arm swing; idle base is pure stance (no
   procedural stride double-blend).
5. Phase is distance-driven and continuous through transitions; no
   phase reset at blend boundaries.
6. BLENDGATE: max per-frame joint angular delta recorded every frame
   for both girls and printed in the render log; a snap shows as a
   spike and fails eye/gate review before showing.

## Sources
Walk clips: shipped own-rig KirikoWalk/AdriWalk exact (locked v6
standard, owner approved). GTA VI female walk/idle clips slot into the
same crossfade when a readable own-copy install exists (SixNG/OpenVI
pipeline wired, exports local-only); Genesis/mocap clips retarget by
bone-name mapping into the same base. Method is the retail/modding
standard (UE/Unity locomotion crossfade + inertialization family);
no animation is hand-authored from scratch in this lane.
