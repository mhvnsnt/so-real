# Universal walk Leonida v11 — animation blending fix (2026-12-20)

Owner defect: snappy/glitchy pose first/last frames and between idle
and walk; industry/retail/modding blending, no hand-tooling; HD.

## Root cause (v10 scene.py)
Walk clips slerped from identity/rest pose, erasing feminine idle as
blend weight rose: snap toward A-pose then into walk. Hip location
blended from origin. Procedural stride/arm-swing double-blended
against clip gait. Blend curve and root velocity on different
timelines.

## Fix (ANIMATION_BLENDING_STANDARD.md)
Crossfade FROM idle pose (idle quaternion + hip loc -> shipped clip),
quintic smootherstep 0.9 s transitions (idle 0-0.9, in 0.9-1.8, walk,
out 3.1-4.0, idle to 5.0), root velocity same curve, clip owns gait,
phase continuous. Sources shipped own-rig KirikoWalk/AdriWalk exact;
GTA VI female clips slot into same crossfade on readable own-copy
export (SixNG/OpenVI wired).

## Gates 60/60
FLOORGATE sole +4.0 mm both; HAIRGATE 0.0 mm; SELFCOLL min +2.1 mm
both, no pose lift; GAIT Kiriko 111 spm/771 mm, Adri 103/571.
BLENDGATE Adri 45.2 deg eyelid blink; Kiriko 173.6 deg rPinky1 t3.6
finger-curl axis flip in metric, not visible in frames, named defect.
Body blend continuous eye-checked contact sheet.

## HD/environment
Official Blender 4.2.9 pulled, Cycles OIDN denoise on (grain largely
gone vs v10), 640x360 render + temporal denoise + lanczos to
1280x720, 12 fps, 5.0 s, sha256 f11d05ee... Temporary city stays
upgraded, labelled temporary, never claimed GTA.

## Defects
Native render 640x360 upscaled, not native HD (load 30-76, VM restart
lost first frames; native HD owed off-VM). 12 fps, washed pale,
background flat right, covered cars procedural-shaped, no
traffic/voice, pinky gate spike. XXXSL not landed (over quota).

Next: native 720p+ OIDN off-VM; finger smoothing + pulled feminine
variants same crossfade; GTA export on readable copy; Pond/Megami/
Eirie locked standard; voice.
