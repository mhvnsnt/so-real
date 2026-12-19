"""Kiriko v4: back pants/fishnet hole repair + full self-collision.
Hole root cause (magenta diag): tights GEOMETRY missing coverage at back
glute-fold/inner-thigh/crack (325 boundary edges back zone) - skin showed
through, not alpha. Fix = coverage shell extracted from her own body surface
in uncovered zone, offset 4.5mm along normals (cloth collision thickness,
DAZ smoothing-collision / UE Chaos cloth method class), exact body weights,
fishnet UV region. Hands: exact-mesh self-collision solver (see module)."""
import bpy, os, math, json, time, sys
import numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
ROOT=os.path.expanduser('~/workspace/3d-show-casting/kiriko-selfcollision-v4')
WORK=os.path.join(ROOT,'work'); FR=os.path.join(WORK,'frames'); os.makedirs(FR,exist_ok=True)
T0=time.time()
def log(*a): print('[%6.1fs]'%(time.time()-T0),*a,flush=True)
sc=bpy.context.scene; arm=bpy.data.objects['Kiriko']; body=bpy.data.objects['Kiriko Mesh']
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
MODE=args[0] if args else 'repair'
if arm.animation_data: arm.animation_data.action=None
for pb in arm.pose.bones:
    pb.rotation_quaternion=(1,0,0,0); pb.rotation_euler=(0,0,0); pb.location=(0,0,0); pb.scale=(1,1,1)
sc.frame_set(1); bpy.context.view_layer.update()
for m in bpy.data.materials:
    try:
        if any(k in m.name.lower() for k in ('hair','eyebrow','eyelash','lash','brow')):
            m.blend_method='CLIP'; m.alpha_threshold=0.35
        else: m.blend_method='OPAQUE'
    except Exception: pass
bvs=[body.matrix_world@v.co for v in body.data.vertices]
body_bvh=BVHTree.FromPolygons([tuple(p) for p in bvs],[tuple(p.vertices) for p in body.data.polygons],all_triangles=False)
def signed(bvh,p):
    loc,norm,idx,d=bvh.find_nearest(p)
    if loc is None: return None,None,None
    return Vector(loc),Vector(norm),(p-Vector(loc)).dot(Vector(norm))

if MODE=='repair':
    # --- measurements: waist/hip/thigh/hand (slice hull perimeters) ---
    def hull_perim(pts):
        pts=sorted(set(pts))
        if len(pts)<3: return 0
        def cross(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
        lo=[]
        for p in pts:
            while len(lo)>=2 and cross(lo[-2],lo[-1],p)<=0: lo.pop()
            lo.append(p)
        up=[]
        for p in reversed(pts):
            while len(up)>=2 and cross(up[-2],up[-1],p)<=0: up.pop()
            up.append(p)
        h=lo[:-1]+up[:-1]
        return sum(math.hypot(h[i][0]-h[i-1][0],h[i][1]-h[i-1][1]) for i in range(len(h)))
    def slice_perim(z,side=0):
        pts=[(round(p.x,4),round(p.y,4)) for p in bvs if abs(p.z-z)<0.008 and (side==0 or p.x*side>0.02)]
        return hull_perim(pts)
    waist=min((slice_perim(z/100),z/100) for z in range(104,128,2))
    hip=max((slice_perim(z/100),z/100) for z in range(82,104,2))
    thigh={s:round(slice_perim(0.72,1 if s=='l' else -1)*100,1) for s in 'lr'}
    meas=dict(waist_cm=round(waist[0]*100,1),waist_z=waist[1],hip_cm=round(hip[0]*100,1),hip_z=hip[1],
              thigh_cm=thigh,height_cm=round(max(p.z for p in bvs)*100,1))
    log('MEASURE',meas)
    # --- garment shell repair (full body BVH, authored clearance) ---
    CLEAR={'brassiere':0.011,'tights':0.006,'shoes':0.014,'l_wrist':0.004,'r_wrist':0.004}
    stats={}
    for o in list(sc.objects):
        if not o.name.startswith('Kiriko_Thea_'): continue
        slot=o.name.replace('Kiriko_Thea_',''); cmin=CLEAR[slot]
        pts=[o.matrix_world@v.co for v in o.data.vertices]
        if slot=='shoes':
            pts=[Vector((p.x*1.10 if p.z>0.22 else p.x,(p.y+0.012) if (p.z>0.22 and p.y>0) else p.y,p.z)) for p in pts]
        adj=[[] for _ in pts]
        for e in o.data.edges:
            a,b=e.vertices; adj[a].append(b); adj[b].append(a)
        for it in range(4):
            disp=[]
            for p in pts:
                loc,norm,sd=signed(body_bvh,p)
                if sd is None or sd>=cmin: disp.append(Vector((0,0,0)))
                elif slot=='shoes' and p.z<0.10 and sd>-0.002: disp.append(Vector((0,0,0)))
                else: disp.append(norm*(cmin-sd))
            for _ in range(3):
                disp=[d*0.5+(sum((disp[j] for j in adj[i]),Vector((0,0,0)))/len(adj[i]))*0.5 if adj[i] else d for i,d in enumerate(disp)]
            pts=[p+d for p,d in zip(pts,disp)]
        for i,p in enumerate(pts):
            loc,norm,sd=signed(body_bvh,p)
            if sd is not None and sd<0.001 and not (slot=='shoes' and p.z<0.10):
                pts[i]=loc+norm*max(cmin*0.7,0.003)
        inv=o.matrix_world.inverted()
        for v,p in zip(o.data.vertices,pts): v.co=inv@p
        o.data.update()
        # weight blur (no crumple), boots height-banded
        gnames=[g.name for g in o.vertex_groups]
        W=np.zeros((len(pts),len(gnames)),dtype=np.float32)
        for v in o.data.vertices:
            for e in v.groups: W[v.index,e.group]=e.weight
        if slot=='shoes':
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
            for i in range(len(pts)):
                if W[i,j]>0.003: g.add([i],float(W[i,j]),'REPLACE')
        clears=sorted(sd for sd in (signed(body_bvh,p)[2] for p in pts) if sd is not None)
        stats[slot]=dict(verts=len(pts),pen=sum(1 for c in clears if c<-0.0005),
            min_mm=round(clears[0]*1000,2),med_mm=round(clears[len(clears)//2]*1000,2))
        log('REPAIR',slot,stats[slot])
    # --- coverage patch: back glute-fold / crack / inner-thigh hole ---
    tights=bpy.data.objects['Kiriko_Thea_tights']
    tpts=[tights.matrix_world@v.co for v in tights.data.vertices]
    tbvh=BVHTree.FromPolygons([tuple(p) for p in tpts],[tuple(p.vertices) for p in tights.data.polygons],all_triangles=False)
    # body vertex normals world
    nm=body.matrix_world.to_3x3().inverted().transposed()
    vnorm=[(nm@v.normal).normalized() for v in body.data.vertices]
    sel=[]; uncovered_before=0; zone_faces=0
    for p in body.data.polygons:
        c=sum((bvs[i] for i in p.vertices),Vector())/len(p.vertices)
        if not (c.y>-0.04 and 0.50<c.z<1.00 and abs(c.x)<0.39): continue
        zone_faces+=1
        loc,norm,idx,d=tbvh.find_nearest(c)
        if d is not None and d>0.011:
            uncovered_before+=1; sel.append(p)
    selset={p.index for p in sel}
    vert_faces={}
    for p in body.data.polygons:
        for i in p.vertices: vert_faces.setdefault(i,[]).append(p.index)
    for _ in range(6):
        add=set()
        for fi in selset:
            for i in body.data.polygons[fi].vertices:
                for fj in vert_faces[i]:
                    c=sum((bvs[k] for k in body.data.polygons[fj].vertices),Vector())/len(body.data.polygons[fj].vertices)
                    if c.y>-0.04 and 0.50<c.z<1.00 and abs(c.x)<0.39: add.add(fj)
        selset|=add
    sel=[body.data.polygons[i] for i in sorted(selset)]
    log('PATCH zone faces',zone_faces,'uncovered',uncovered_before,'with dilation',len(sel))
    used=sorted({i for p in sel for i in p.vertices}); remap={old:i for i,old in enumerate(used)}
    verts=[tuple(bvs[i]+vnorm[i]*0.004) for i in used]
    faces=[tuple(remap[i] for i in p.vertices) for p in sel]
    me=bpy.data.meshes.new('Kiriko_FishnetCoveragePatch'); me.from_pydata(verts,[],faces); me.update()
    patch=bpy.data.objects.new('Kiriko_FishnetCoveragePatch',me); sc.collection.objects.link(patch)
    # exact body weights
    for g in body.vertex_groups: patch.vertex_groups.new(name=g.name)
    for new_i,old_i in enumerate(used):
        for e in body.data.vertices[old_i].groups:
            patch.vertex_groups[e.group].add([new_i],e.weight,'REPLACE')
    mod=patch.modifiers.new('Armature','ARMATURE'); mod.object=arm
    # fishnet UV region planar (x,z) -> atlas fishnet area
    uv=me.uv_layers.new(name='UVMap')
    for loop in me.loops:
        co=verts[loop.vertex_index]
        uv.data[loop.index].uv=(0.10+((co[0]*1.35)%0.80), 0.05+((co[2]*1.35)%0.58))
    me.materials.append(bpy.data.materials['tights'])
    for p in me.polygons: p.use_smooth=True
    log('PATCH verts',len(verts),'faces',len(faces))
    # coverage gate after: body zone face centres vs tights+patch
    allpts=tpts+[Vector(v) for v in verts]
    allfaces=[tuple(p.vertices) for p in tights.data.polygons]+[tuple(i+len(tpts) for i in f) for f in faces]
    abvh=BVHTree.FromPolygons([tuple(p) for p in allpts],allfaces,all_triangles=False)
    still=0
    for p in body.data.polygons:
        c=sum((bvs[i] for i in p.vertices),Vector())/len(p.vertices)
        if c.y>-0.04 and 0.50<c.z<1.00 and abs(c.x)<0.39:
            loc,norm,idx,d=abvh.find_nearest(c)
            if d is not None and d>0.012: still+=1
    log('PATCH gate uncovered_after',still)
    json.dump(dict(measure=meas,repair=stats,patch=dict(verts=len(verts),faces=len(faces),
        zone_faces=zone_faces,uncovered_before=uncovered_before,uncovered_after=still)),
        open(os.path.join(WORK,'repair_stats.json'),'w'),indent=1)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(WORK,'kiriko-v4-repaired.blend'))
    log('REPAIRED BLEND SAVED'); sys.exit(0)

# --- render mode: self-collision solve per frame ---
sys.path.insert(0,WORK)
from self_collision import HandBodyCollision
solver=HandBodyCollision(arm,body,clearance=0.008)
log('solver bones',solver.bones,'hand verts',{k:len(v) for k,v in solver.hand_idx.items()})
sc.render.engine='BLENDER_WORKBENCH'
sh=sc.display.shading; sh.light='STUDIO'; sh.color_type='TEXTURE'; sh.show_cavity=False
try: sh.show_shadows=False
except Exception: pass
sc.render.resolution_x,sc.render.resolution_y=360,450; sc.render.resolution_percentage=100
for im in bpy.data.images:
    w,h=im.size
    if max(w,h)>1024:
        f=1024/max(w,h)
        try: im.scale(int(w*f),int(h*f))
        except Exception: pass
for name in ('Kiriko Hair Mesh','Kiriko Eyebrowns Mesh','Genesis 8 Female Eyelashes Mesh'):
    o=bpy.data.objects.get(name)
    if o:
        for m in list(o.modifiers): o.modifiers.remove(m)
        mw=o.matrix_world.copy(); o.parent=arm; o.parent_type='BONE'; o.parent_bone='head'
        o.matrix_parent_inverse=(arm.matrix_world@arm.pose.bones['head'].matrix).inverted(); o.matrix_basis=mw
bpy.context.view_layer.update()
co=sc.camera
def setcam(loc,target,lens=50):
    co.data.lens=lens; co.location=loc
    co.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def orbit(az,r=3.0,h=1.05):
    a=math.radians(az); return (r*math.sin(a),-r*math.cos(a),h)
if not arm.animation_data: arm.animation_data_create()
idle=bpy.data.actions['KirikoIdle_Kiriko']; walk=bpy.data.actions['KirikoWalk_Kiriko']
START=int(args[1]); END=int(args[2]); FPS=12.0; N=60
solve_log=[]
for f in range(START,END+1):
    t=(f-1)/FPS
    if t<2.0:   # back pelvis closeup slow: the named hole, idle->walk
        arm.animation_data.action=idle if t<1.0 else walk
        sc.frame_set(int(t*24)%60+1 if t<1.0 else int((t-1.0)*24)%32+1)
        u=t/2.0; setcam((0.45-0.9*u,1.25,1.02-0.08*u),(0,0.04,0.88),55)
    elif t<3.5: # walk back three-quarter
        arm.animation_data.action=walk; sc.frame_set(int((t-2.0)*24)%32+1)
        u=(t-2.0)/1.5; setcam((1.6-2.4*u,2.3,1.05),(0,0,0.90),50)
    else:       # front idle hands/hips self-collision
        arm.animation_data.action=idle; sc.frame_set(int(t*24)%60+1)
        u=(t-3.5)/1.5; setcam(orbit(-35+70*u,2.3,1.02),(0,0,0.92),50)
    bpy.context.view_layer.update()
    for o in sc.objects:
        if o not in (arm,body): o.hide_viewport=True
    r=solver.solve_frame(max_iters=80)
    for o in sc.objects: o.hide_viewport=False
    solve_log.append(dict(frame=f,**r)); log('FRAME',f,r)
    sc.render.filepath=os.path.join(FR,'f%04d.png'%f)
    bpy.ops.render.render(write_still=True)
json.dump(solve_log,open(os.path.join(WORK,'solve_%d_%d.json'%(START,END)),'w'),indent=1)
log('CHUNK DONE',START,END)
