"""Kiriko collision v2.
Root cause of tears/holes: source Thea materials are OPAQUE; v1 render forced
alpha CLIP 0.35 on every material, punching holes wherever texture alpha was
low (fishnet back/inner thigh, top, boots). Fix: garments/body OPAQUE, only
hair/brows/lashes clip.
Geometry: bind-pose push-out to authored clearance (cup 11mm, tights 6mm,
boot shaft 9mm + widen), Laplacian-smoothed displacement, weight blur over
mesh edges (boots height-banded foot/shin) to stop crumpling/phasing in walk.
Hand-body collision (generic, Eirie-wide-hips too): per frame, hand/finger
verts vs evaluated pelvis/thigh/glute/abdomen BVH; penetrating hands rotate
forearm about elbow along surface normal so hand slides/pushes off hip/thigh
instead of phasing (UE/RAGE-style bone-capsule + mesh detection, simplified).
"""
import bpy, os, math, json, time
import numpy as np
from mathutils import Vector, Matrix, Quaternion
from mathutils.bvhtree import BVHTree

ROOT=os.path.expanduser('~/workspace/3d-show-casting/kiriko-collision-v2')
WORK=os.path.join(ROOT,'work'); FR=os.path.join(WORK,'frames')
os.makedirs(FR,exist_ok=True)
T0=time.time()
def log(*a): print('[%6.1fs]'%(time.time()-T0),*a,flush=True)

sc=bpy.context.scene
arm=bpy.data.objects['Kiriko']; body=bpy.data.objects['Kiriko Mesh']
# bind pose
if arm.animation_data: arm.animation_data.action=None
for pb in arm.pose.bones:
    pb.rotation_quaternion=(1,0,0,0); pb.rotation_euler=(0,0,0); pb.location=(0,0,0); pb.scale=(1,1,1)
sc.frame_set(1); bpy.context.view_layer.update()

# --- material fix: opaque garments/body, clip only hair/brows/lashes ---
for m in bpy.data.materials:
    try:
        if any(k in m.name.lower() for k in ('hair','eyebrow','eyelash','lash','brow')):
            m.blend_method='CLIP'; m.alpha_threshold=0.35
        else:
            m.blend_method='OPAQUE'
    except Exception as e: log('mat',m.name,e)
log('materials opaque except hair/brows/lashes')

groups=[g.name for g in body.vertex_groups]
dom=[]
for v in body.data.vertices:
    dom.append(groups[max(v.groups,key=lambda e:e.weight).group] if v.groups else '')
bvs=[body.matrix_world@v.co for v in body.data.vertices]

REGION={'brassiere':('chest','abdomenupper','pectoral','breast','collar','shldrbend','necklower'),
 'tights':('hip','pelvis','abdomenlower','thigh','shin','glute'),
 'shoes':('shin','foot','toe','thightwist'),
 'l_wrist':('lforearm','lhand'),'r_wrist':('rforearm','rhand')}
CLEAR={'brassiere':0.011,'tights':0.006,'shoes':0.009,'l_wrist':0.004,'r_wrist':0.004}
def region_bvh(slot):
    keys=REGION[slot]; polys=[]
    for p in body.data.polygons:
        if all(any(k in dom[vi].lower() for k in keys) for vi in p.vertices):
            polys.append(tuple(p.vertices))
    return BVHTree.FromPolygons([tuple(p) for p in bvs],polys,all_triangles=False)

stats={}
for o in list(sc.objects):
    if not o.name.startswith('Kiriko_Thea_'): continue
    slot=o.name.replace('Kiriko_Thea_','')
    bvh=region_bvh(slot); cmin=CLEAR[slot]
    pts=[o.matrix_world@v.co for v in o.data.vertices]
    # boots: widen shaft outward from leg axis so inner calf is covered
    if slot=='shoes':
        pts=[Vector((p.x*1.06 if p.z>0.22 else p.x,p.y,p.z)) for p in pts]
    adj=[[] for _ in pts]
    for e in o.data.edges:
        a,b=e.vertices; adj[a].append(b); adj[b].append(a)
    def signed(p):
        loc,norm,idx,dist=bvh.find_nearest(p)
        if loc is None: return None,None,None
        return Vector(loc),Vector(norm),(p-Vector(loc)).dot(Vector(norm))
    for it in range(4):
        disp=[]
        for p in pts:
            loc,norm,sd=signed(p)
            if sd is None or sd>=cmin: disp.append(Vector((0,0,0)))
            elif slot=='shoes' and p.z<0.10 and sd>-0.002: disp.append(Vector((0,0,0)))  # sole
            else: disp.append(norm*(cmin-sd))
        for _ in range(3):  # smooth displacement: no crumple spikes
            disp=[d*0.5+(sum((disp[j] for j in adj[i]),Vector((0,0,0)))/len(adj[i]))*0.5 if adj[i] else d
                  for i,d in enumerate(disp)]
        pts=[p+d for p,d in zip(pts,disp)]
    # final exact floor for remaining penetrators (small, smoothed after)
    for i,p in enumerate(pts):
        loc,norm,sd=signed(p)
        if sd is not None and sd<0.001 and not (slot=='shoes' and p.z<0.10):
            pts[i]=loc+norm*max(cmin*0.7,0.003)
    inv=o.matrix_world.inverted()
    for v,p in zip(o.data.vertices,pts): v.co=inv@p
    o.data.update()
    clears=sorted(sd for sd in (signed(p)[2] for p in pts) if sd is not None)
    stats[slot]=dict(verts=len(pts),pen=sum(1 for c in clears if c<-0.0005),
        min_mm=round(clears[0]*1000,2),med_mm=round(clears[len(clears)//2]*1000,2))
    log('REPAIR',slot,stats[slot])
    # weight blur over edges -> no crumple at bone boundaries
    gnames=[g.name for g in o.vertex_groups]
    W=np.zeros((len(pts),len(gnames)),dtype=np.float32)
    for v in o.data.vertices:
        for e in v.groups: W[v.index,e.group]=e.weight
    if slot=='shoes':
        # height-band: foot/toe below ankle, shin above, narrow blend
        for i,p in enumerate(pts):
            t=max(0.0,min(1.0,(p.z-0.14)/0.10))
            for j,gn in enumerate(gnames):
                gl=gn.lower()
                if any(k in gl for k in ('foot','toe')): W[i,j]*=(1-t)
                elif 'shin' in gl: W[i,j]*=t
                elif 'thigh' in gl: W[i,j]*=0.15*t
    for _ in range(6):
        Wn=W.copy()
        for i in range(len(pts)):
            if adj[i]: Wn[i]=W[i]*0.55+W[adj[i]].mean(axis=0)*0.45
        W=Wn
    W/=np.maximum(W.sum(axis=1,keepdims=True),1e-6)
    for j,g in enumerate(o.vertex_groups):
        idx=[i for i in range(len(pts)) if W[i,j]>0.003]
        if idx:
            for i in idx: g.add([i],float(W[i,j]),'REPLACE')
    log(slot,'weights blurred, groups',len(gnames))

# --- hand-body collision solver (reusable) ---
HAND_KEYS=('hand','finger','thumb','index','middle','ring','pinky')
hand_idx={'l':[],'r':[]}
for i,d in enumerate(dom):
    dl=d.lower()
    if any(k in dl for k in HAND_KEYS):
        if dl.startswith('l'): hand_idx['l'].append(i)
        elif dl.startswith('r'): hand_idx['r'].append(i)
log('hand verts',{k:len(v) for k,v in hand_idx.items()})
BODY_KEYS=('hip','pelvis','abdomen','thigh','glute')
body_polys=[tuple(p.vertices) for p in body.data.polygons
            if all(any(k in dom[vi].lower() for k in BODY_KEYS) for vi in p.vertices)]
log('body collision polys',len(body_polys))

def evaluated_body():
    dg=bpy.context.evaluated_depsgraph_get()
    eb=body.evaluated_get(dg); em=eb.to_mesh()
    ev=[eb.matrix_world@v.co for v in em.vertices]; eb.to_mesh_clear()
    return ev

def hand_pen(ev):
    bvh=BVHTree.FromPolygons([tuple(p) for p in ev],body_polys,all_triangles=False)
    out={}
    for side,idxs in hand_idx.items():
        pen=[]
        for i in idxs[::3]:
            p=ev[i]; loc,norm,fi,dist=bvh.find_nearest(p)
            if loc is not None:
                sd=(p-Vector(loc)).dot(Vector(norm))
                if sd<-0.001: pen.append((sd,Vector(norm),p))
        out[side]=pen
    return out

# capsule colliders (UE Physics Asset style): segments from live bones
CAPS=[('lThighBend','lShin',0.125),('rThighBend','rShin',0.125),
      ('hip','abdomenLower',0.165),('lThighBend','hip',0.14),('rThighBend','hip',0.14)]
# bind hand offsets rigid to hand bone (cheap per-iter hand positions)
hand_off={}
for side,idxs in hand_idx.items():
    pb=arm.pose.bones.get(side+'Hand')
    Minv=(arm.matrix_world@pb.matrix).inverted() if pb else Matrix.Identity(4)
    hand_off[side]=[Minv@bvs[i] for i in idxs[::2]]
def capsule_pen():
    bpy.context.view_layer.update()
    segs=[]
    for a,b,r in CAPS:
        pa,pb_=arm.pose.bones.get(a),arm.pose.bones.get(b)
        if pa and pb_: segs.append((arm.matrix_world@pa.head,arm.matrix_world@pb_.head,r))
    out={}
    for side in ('l','r'):
        pb=arm.pose.bones.get(side+'Hand')
        M=arm.matrix_world@pb.matrix
        pen=[]
        for off in hand_off[side]:
            p=M@off
            for A,B,r in segs:
                AB=B-A; t=max(0.0,min(1.0,(p-A).dot(AB)/max(AB.length_squared,1e-9)))
                c=A+AB*t; d=p-c
                if d.length<r and d.length>1e-6:
                    pen.append((d.length-r,d.normalized(),p))
        out[side]=pen
    return out
def solve_hands(iters=8):
    ev=evaluated_body(); pens0=hand_pen(ev)
    total_before=sum(len(v) for v in pens0.values())
    worst_before=min([min(p[0] for p in v) for v in pens0.values() if v]+[0.0])
    for it in range(iters):
        pens=capsule_pen(); moved=False
        for side,pen in pens.items():
            if not pen: continue
            push=sum((n*(-sd) for sd,n,p in pen),Vector((0,0,0)))/len(pen)
            if push.length>0.05: push=push.normalized()*0.05
            if push.length<0.0005: continue
            for bname,share in ((side+'ForearmBend',0.7),(side+'ShldrBend',0.3)):
                pb=arm.pose.bones.get(bname)
                if not pb: continue
                bpy.context.view_layer.update()
                pivot=arm.matrix_world@pb.head
                hand_c=sum((p for sd,n,p in pen),Vector((0,0,0)))/len(pen)
                lever=hand_c-pivot
                if lever.length<0.05: continue
                axis=lever.cross(push)
                if axis.length<1e-6: continue
                axis.normalize()
                ang=min(0.12,(push.length*share)/lever.length)
                R=Matrix.Rotation(ang,4,axis)
                M=Matrix.Translation(pivot)@R@Matrix.Translation(-pivot)
                pb.matrix=arm.matrix_world.inverted()@M@arm.matrix_world@pb.matrix
                bpy.context.view_layer.update()
            moved=True
        if not moved: break
    ev=evaluated_body(); pens=hand_pen(ev)
    after=sum(len(v) for v in pens.values())
    worst_after=min([min(p[0] for p in v) for v in pens.values() if v]+[0.0])
    return dict(before=total_before,after=after,
                worst_before_mm=round(worst_before*1000,1),
                worst_after_mm=round(worst_after*1000,1))

# render setup (Workbench, opaque garments now)
sc.render.engine='BLENDER_WORKBENCH'
sh=sc.display.shading; sh.light='STUDIO'; sh.color_type='TEXTURE'; sh.show_cavity=False
try: sh.show_shadows=False
except Exception: pass
try: sc.display.render_aa='OFF'
except Exception: pass
sc.render.resolution_x,sc.render.resolution_y=360,450
for _im in bpy.data.images:
    _w,_h=_im.size
    if max(_w,_h)>1024:
        _f=1024/max(_w,_h)
        try: _im.scale(int(_w*_f),int(_h*_f))
        except Exception: pass
sc.render.resolution_percentage=100
# hair rigid to head (exact bind), as v1
for _name in ('Kiriko Hair Mesh','Kiriko Eyebrowns Mesh','Genesis 8 Female Eyelashes Mesh'):
    _o=bpy.data.objects.get(_name)
    if _o:
        for _m in list(_o.modifiers): _o.modifiers.remove(_m)
        _mw=_o.matrix_world.copy()
        _o.parent=arm; _o.parent_type='BONE'; _o.parent_bone='head'
        _o.matrix_parent_inverse=(arm.matrix_world@arm.pose.bones['head'].matrix).inverted()
        _o.matrix_basis=_mw
bpy.context.view_layer.update()
co=sc.camera; cam=co.data
def setcam(loc,target,lens=50):
    cam.lens=lens; co.location=loc
    co.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def orbit(az,r=3.25,h=1.12):
    a=math.radians(az); return (r*math.sin(a),-r*math.cos(a),h)

if not arm.animation_data: arm.animation_data_create()
idle=bpy.data.actions['KirikoIdle_Kiriko']; walk=bpy.data.actions['KirikoWalk_Kiriko']
FPS=12.0; N=72  # 6s
solve_log=[]
for f in range(1,N+1):
    t=(f-1)/FPS
    if t<2.0:
        arm.animation_data.action=idle; sc.frame_set(int(t*24)%60+1)
        setcam(orbit(-30+360*t/2.0),(0,0,0.92))
    elif t<3.5:
        arm.animation_data.action=walk; sc.frame_set(int((t-2.0)*24)%32+1)
        u=(t-2.0)/1.5; setcam(orbit(-35+150*u,3.0,1.02),(0,0,0.90))
    elif t<5.0:  # back inner-thigh + boots closeup (the named holes)
        arm.animation_data.action=walk; sc.frame_set(int((t-3.5)*24)%32+1)
        u=(t-3.5)/1.5
        setcam((0.55-0.9*u,1.35,0.85-0.45*u),(0,0,0.62-0.30*u),55)
    else:  # bust/top closeup
        arm.animation_data.action=idle; sc.frame_set(int(t*24)%60+1)
        u=(t-5.0)/1.0
        setcam((0.62-0.5*u,-1.18+0.12*u,1.42-0.08*u),(0,-0.04,1.24),55)
    bpy.context.view_layer.update()
    r=solve_hands()
    if r['before'] or r['after']: solve_log.append(dict(frame=f,**r))
    sc.render.filepath=os.path.join(FR,'f%04d.png'%f)
    bpy.ops.render.render(write_still=True)
    if f%12==0: log('FRAME',f,'solve',r)
log('solve frames with contact',len(solve_log),
    'max before',max([s['before'] for s in solve_log]+[0]),
    'max after',max([s['after'] for s in solve_log]+[0]),
    'worst before mm',min([s['worst_before_mm'] for s in solve_log]+[0]),
    'worst after mm',min([s['worst_after_mm'] for s in solve_log]+[0]))
json.dump(dict(repair=stats,solve=solve_log),open(os.path.join(WORK,'v2_stats.json'),'w'),indent=1)
# save repaired blend (bind pose, opaque materials)
arm.animation_data.action=None
for pb in arm.pose.bones:
    pb.rotation_quaternion=(1,0,0,0); pb.location=(0,0,0)
sc.frame_set(1)
try: bpy.ops.file.pack_all()
except Exception as e: log('pack',e)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(WORK,'kiriko-collision-v2.blend'))
log('DONE')
