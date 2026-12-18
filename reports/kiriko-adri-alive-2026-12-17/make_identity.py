#!/usr/bin/env python3
import json, os
W=os.path.expanduser('~/workspace/3d-show-casting/kiriko-adri-alive')
c=json.load(open(f'{W}/work/census-raw.json'))
def slim(x):
    return {k:x[k] for k in ('path','bytes','sha256','generator','nodes','skins','joints_per_skin',
      'unique_joint_bones','meshes','morph_target_count_max','morph_names','animations','materials')}
kir_src=open(os.path.expanduser('~/workspace/3d-show-casting/physics-inventory/batchB/kiriko.md')).read()
adri_src=open(os.path.expanduser('~/workspace/3d-show-casting/physics-inventory/batchB/adri.md')).read()

kiriko={
 "character":"Kiriko","date":"2026-12-17","identity_version":1,
 "source_glbs":{"kiriko-tattooed.glb":slim(c['kiriko-tattooed.glb']),
                "kimiko-fixed.glb (fix2, same rig/meshes, pre-tattoo)":slim(c['kimiko-fixed.glb'])},
 "census":{"unique_joint_bones":c['kiriko-tattooed.glb']['unique_joint_bones'],
   "face_bones_125":c['kiriko-tattooed.glb']['face_bones'],
   "all_joint_bones":c['kiriko-tattooed.glb']['joint_bones'],
   "morph_targets_in_glb":0,
   "morph_note":"In-hand GLBs carry 0 morph targets. Original blend (batchB kiriko.md): 707 shape keys (410 body correctives, 250 anatomy, 16 face) + panty/mask clothes, Rigify 624 + Genesis 246. Re-export with keys still owed; face performance here is driven from her own 125 shipped face bones (jaw, lip corners, brows, eyelids, eyes).",
   "animations_in_glb":c['kiriko-tattooed.glb']['animations'],
   "outfits_in_glb":"none - body+hair+brows+lashes only (Genesis8Female, Kiriko FInal Hair 217796 verts, Eyebrowns, Eyelashes); tattooed variant is the one staged here",
   "physics_bones":["lBreast","rBreast","lEar","rEar"]},
 "personality":{
   "archetype":"sultry, slow, confident; the older-sister tease",
   "home_pose":"hands on hips, weight shifted, chin slightly up, slow hip sway",
   "movement_signature":"slow sway 0.9 rad/s, small hip shift 18mm, shoulders counter-sway, breathing chest, subtle breast jiggle oscillator 2.6 rad/s, long head tilts held",
   "gaze":"slow look-around, turns to Adri while Adri talks, down-look beat, locks camera for final line; blink ~every 3.4s, one wink at the end",
   "facial_defaults":"soft smile (lip corners up/out), brows raised when she talks, jaw talk 4.0-7.0s and 13.0-14.2s",
   "interaction_style":"talks first with one-hand gesture, waves at camera during Adri's turn, wink sign-off",
   "voice_direction":"low, unhurried, amused (owner records voice; generated voice removed per standing rule)"},
 "face_driven_this_clip":{"bones":["lowerJaw (talk)","lLipCorner/rLipCorner (smile)","lBrowInner/Mid/Outer + r* (raise)","lEyelidUpper/rEyelidUpper (blink/wink)","lEye/rEye (gaze)","LipLowerMiddle"],"morphs":"none available in GLB - see morph_note"},
 "animation_choreography_16s_12fps":[
   {"t":"0.0-4.0","beat":"sexy idle hands on hips, slow sway, look around, blink, smile"},
   {"t":"4.0-7.0","beat":"talks (jaw+lip+brow), right-hand gesture 4.6-6.4, Adri looks at her"},
   {"t":"7.0-10.0","beat":"listens, head/gaze turned to Adri, idle sway, smile"},
   {"t":"10.4-12.4","beat":"waves at camera while Adri turns + outfit swaps"},
   {"t":"12.5-16.0","beat":"both to camera, final talk line 13.0-14.2, bigger smile, wink 14.6-15.6"}],
 "render":"native 12fps, 192 frames rendered individually, 768x512, Eevee TAA4, no interpolation, no denoise, no upscale",
 "rig":"her own shipped Genesis rig (246 joints); CCD two-bone arms to hand targets; procedural sway/face layer on top; KirikoIdle/KirikoWalk clips present in GLB but not used in this clip"}
adri={
 "character":"Adri","date":"2026-12-17","identity_version":1,
 "source_glbs":{"Adri-served.glb (body, 3d-show-ep1/models)":slim(c['Adri-served.glb']),
   "adri-dress-set.glb":slim(c['adri-dress-set.glb']),"adri-top-pants.glb":slim(c['adri-top-pants.glb']),
   "adri-bra-pantie.glb":slim(c['adri-bra-pantie.glb']),"adri-hair1.glb":slim(c['adri-hair1.glb']),
   "adri-hair2.glb":slim(c['adri-hair2.glb'])},
 "census":{"body_unique_joint_bones":c['Adri-served.glb']['unique_joint_bones'],
   "outfit_glb_joint_bones":822,"hair1_joint_bones":815,"hair2_joint_bones":783,
   "face_bones_137":c['Adri-served.glb']['face_bones'],
   "all_body_joint_bones":c['Adri-served.glb']['joint_bones'],
   "morph_targets_in_glb":0,
   "morph_note":"All in-hand GLBs carry 0 morph targets. Original Adrii_v5.2.blend (batchB adri.md): 1,464 keys (557 on body incl. full FACS), Dress/Bottom/Bra/Top/Pantie/Pastie/Necklace separate, hair rigs 89+57. Re-export with keys still owed; face performance here is driven from her own 137 shipped face bones.",
   "animations_in_glb":c['Adri-served.glb']['animations'],
   "outfits":{"dress-set":["Bottom","Dress","Necklace","PAstie"],"top-pants":["Bottom.001","Top"],
     "bra-pantie":["Bra","Pantie"],"hair1":"Hair 1 (82070 verts, worn in this clip)",
     "hair2":"dForce Romantic Curly Hair (109076 verts, option, not in this clip)"},
   "physics_bones":["lBreast","rBreast","ear.L","ear.R"]},
 "personality":{
   "archetype":"bright, bouncy, eager show-off; the younger energy",
   "home_pose":"hands on hips, bigger weight shifts, small bounce in the idle",
   "movement_signature":"faster sway 1.7 rad/s, hip shift 28mm, bounce on the beat, breast jiggle oscillator 4.2 rad/s, head tilts quicker and opposite phase to Kiriko",
   "gaze":"quick look-around, watches Kiriko talk, eyes up during her turn, double-blink at the end; blink ~every 2.7s",
   "facial_defaults":"big smile, brows up high when talking, jaw talk 7.0-10.0s and 13.2-14.6s",
   "interaction_style":"both-hands talking gestures, full 360 turn with outfit change dress -> top+pants mid-turn, arms out presenting the new outfit",
   "voice_direction":"bright, fast, giggly (owner records voice; generated voice removed per standing rule)"},
 "face_driven_this_clip":{"bones":["lowerJaw (talk)","lipCorner.L/R (smile)","browInner/Mid/Outer.L/R (raise)","eyelidUpper.L/R (blink)","eye.L/R (gaze)","lipLowerMiddle"],"morphs":"none available in GLB - see morph_note"},
 "animation_choreography_16s_12fps":[
   {"t":"0.0-4.0","beat":"bouncy idle hands on hips in dress+hair1, look around, blink, grin"},
   {"t":"4.0-7.0","beat":"listens, gaze/head turned to Kiriko, idle bounce"},
   {"t":"7.0-10.0","beat":"talks (jaw+lip+brow), both-hands gestures 7.4-9.6"},
   {"t":"10.3-12.6","beat":"360 turn, arms out; outfit swaps dress -> top+pants at back-facing 11.45s"},
   {"t":"12.5-16.0","beat":"both to camera in new outfit, final talk line 13.2-14.6, double blink 14.9"}],
 "render":"native 12fps, 192 frames rendered individually, 768x512, Eevee TAA4, no interpolation, no denoise, no upscale",
 "rig":"her own shipped Rigify DEF rig (727 body joints, 822 in outfit GLBs); CCD arms; .001 segment bones copy rotation; outfit/hair armature copies posed identically; AdriIdle/AdriWalk/AUTHORED_idle_60 in GLB, not used in this clip"}
json.dump(kiriko,open(f'{W}/KIRIKO_IDENTITY.json','w'),indent=1)
json.dump(adri,open(f'{W}/ADRI_IDENTITY.json','w'),indent=1)
print('written')
