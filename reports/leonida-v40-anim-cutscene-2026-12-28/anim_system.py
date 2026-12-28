"""So Real animation/cutscene system lane — additive, Fringe character rigs untouched.
Sources/methods: FiveM TaskPlayAnim flags (dict+clip+blend+flag bitfield), GTA navmesh/RVO v25,
Blender NLA/smootherstep+quaternion hemisphere (v11), Godot BoneMap/SkeletonProfileHumanoid,
Rokoko/Mixamo retarget bone-map, Unreal Sequencer-style timeline shots, DAZ morph-follow v38.
No pirated/leaked clips; clip slots fill from own-copy/CC0/Mixamo-licensed sources."""
import math,json
FLAGS={"loop":1,"hold_last":2,"reposition":4,"not_interruptable":8,"upper_body":16,"secondary":32,"reorient":64,"abort_on_move":128,"additive":256,"tag_sync_in":16384,"tag_sync_out":32768}
def flag(*names): return sum(FLAGS[n] for n in names)
def smootherstep(t): t=max(0,min(1,t)); return t*t*t*(t*(t*6-15)+10)
def slerp(q1,q2,t):
    dot=sum(a*b for a,b in zip(q1,q2))
    if dot<0: q2=[-x for x in q2]; dot=-dot  # hemisphere shortest path v11
    if dot>0.9995: return [a+(b-a)*t for a,b in zip(q1,q2)]
    th=math.acos(dot); s=math.sin(th)
    return [(math.sin((1-t)*th)*a+math.sin(t*th)*b)/s for a,b in zip(q1,q2)]
BONE_MAP={f"mixamorig:{b}":b for b in ["Hips","Spine","Chest","Neck","Head","LeftArm","RightArm","LeftForeArm","RightForeArm","LeftHand","RightHand","LeftUpLeg","RightUpLeg","LeftLeg","RightLeg","LeftFoot","RightFoot"]}
CLIPS=[
 dict(id="trio_walk",source="Fringe v35 baked trio_walk_templates",layer="base",flag=flag("loop","tag_sync_in","tag_sync_out"),blend_in=8.0,blend_out=-8.0),
 dict(id="relaxed_idle",source="Fringe v21/v34",layer="base",flag=flag("loop"),blend_in=4.0,blend_out=-4.0),
 dict(id="upper_gesture",source="slot:Mixamo/CC0 upper-body",layer="upper",flag=flag("loop","upper_body","secondary"),blend_in=8.0,blend_out=-8.0),
 dict(id="club_dance",source="v38 world_actions slot",layer="base",flag=flag("loop","not_interruptable"),blend_in=6.0,blend_out=-6.0),
 dict(id="drive_enter",source="v38 world_actions slot",layer="base",flag=flag("reposition","reorient"),blend_in=8.0,blend_out=-8.0),
 dict(id="ped_avoid",source="Fringe v25 RVO/navmesh",layer="additive",flag=flag("additive","secondary"),blend_in=8.0,blend_out=-8.0),
]
TIMELINE=[ # cutscene shots, seconds, camera
 dict(shot=1,t0=0,t1=1.5,camera="wide_street",clip="trio_walk",fov=50),
 dict(shot=2,t0=1.5,t1=3.0,camera="tracking_side",clip="trio_walk",fov=42),
 dict(shot=3,t0=3.0,t1=4.0,camera="face_closeup",clip="upper_gesture",fov=35),
 dict(shot=4,t0=4.0,t1=5.0,camera="low_hero",clip="trio_walk",fov=45),
]
def simulate(fps=12,dur=5.0):
    frames=[]
    for f in range(int(fps*dur)):
        t=f/fps; shot=[s for s in TIMELINE if s["t0"]<=t<s["t1"]][0]
        w=smootherstep(min(1,(t-shot["t0"])/0.25)) if shot["shot"]>1 else 1.0
        frames.append(dict(frame=f,t=round(t,3),shot=shot["shot"],camera=shot["camera"],clip=shot["clip"],blend=round(w,3)))
    return frames
if __name__=="__main__":
    fr=simulate(); print(json.dumps({"frames":len(fr),"clips":len(CLIPS),"shots":len(TIMELINE),"upper_flag":flag("loop","upper_body","secondary")}))
# — Muse Cape (anim/cutscene lane)
