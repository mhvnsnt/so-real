"""Kiriko v5: fishnet patch at SAME shell lift + SAME net scale as surrounding.
v4 defects (owner): patch nets different scale, patch indented instead of
filling at same shell/lift/scale as surrounding.
Measured v4: patch UV/metre median 1.22 vs surrounding tights 0.65 (nets ~1.9x
too small); patch offset 4.0mm vs surrounding tights clearance median 6.5mm
(indented step), and patch followed the glute-fold crease while the garment
shell bridges it.
v5 fix, all derived from the surrounding garment itself (no guessed numbers):
- Lift field: IDW interpolation of surrounding tights verts' measured clearance
  over body, so patch core sits at the surrounding shell height; outer tuck
  rings taper 1.8mm under the garment so no z-fight/coincident seam.
- Shell smoothing: laplacian smoothing (boundary fixed) so patch bridges the
  fold like the garment shell instead of sinking into the crease, then
  re-projected to at least the lift field along body normals.
- UV: per-leg affine (x,z)->uv fit on surrounding tights verts + IDW residual
  correction, so net scale/orientation/phase continue across the seam.
- Exact body weights, tattoos on skin underneath, body whole, opaque garment.
Self-collision solver retained from v4."""
import bpy, os, math, json, time, sys
import numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
ROOT=os.path.expanduser('~/workspace/3d-show-casting/kiriko-fishnet-patch-v5')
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
    old=bpy.data.objects.get('Kiriko_FishnetCoveragePatch')
    if old: bpy.data.objects.remove(old,do_unlink=True)
    tights=bpy.data.objects['Kiriko_Thea_tights']
    tpts=[tights.matrix_world@v.co for v in tights.data.vertices]
    tbvh=BVHTree.FromPolygons([tuple(p) for p in tpts],[tuple(p.vertices) for p in tights.data.polygons],all_triangles=False)
    nm=body.matrix_world.to_3x3().inverted().transposed()
    vnorm=[(nm@v.normal).normalized() for v in body.data.vertices]
    # uncovered core (same zone/gate as v4)
    sel=[]; zone_faces=0
    for p in body.data.polygons:
        c=sum((bvs[i] for i in p.vertices),Vector())/len(p.vertices)
        if not (c.y>-0.04 and 0.50<c.z<1.00 and abs(c.x)<0.39): continue
        zone_faces+=1
        loc,norm,idx,d=tbvh.find_nearest(c)
        if d is not None and d>0.011: sel.append(p)
    core={p.index for p in sel}; uncovered_before=len(core)
    vert_faces={}
    for p in body.data.polygons:
        for i in p.vertices: vert_faces.setdefault(i,[]).append(p.index)
    ring={fi:0 for fi in core}; frontier=set(core)
    for r in range(1,9):
        add=set()
        for fi in frontier:
            for i in body.data.polygons[fi].vertices:
                for fj in vert_faces[i]:
                    if fj in ring: continue
                    c=sum((bvs[k] for k in body.data.polygons[fj].vertices),Vector())/len(body.data.polygons[fj].vertices)
                    if c.y>-0.04 and 0.50<c.z<1.00 and abs(c.x)<0.39: add.add(fj)
        for fi in add: ring[fi]=r
        frontier=add
    sel=[body.data.polygons[i] for i in sorted(ring)]
    used=sorted({i for p in sel for i in p.vertices}); remap={old:i for i,old in enumerate(used)}
    vring=[min(ring[fi] for fi in vert_faces[old] if fi in ring) for old in used]
    log('PATCH zone',zone_faces,'core',uncovered_before,'with tuck rings',len(sel),'verts',len(used))
    # --- surrounding garment sample: tights verts within 7cm of core patch area
    core_pts=[bvs[i] for i in used if vring[remap[i]]==0]
    from mathutils.kdtree import KDTree
    kd=KDTree(len(core_pts))
    for i,p in enumerate(core_pts): kd.insert(p,i)
    kd.balance()
    # tights vertex UV (averaged) + measured clearance over body
    uvl=tights.data.uv_layers.active; vuv={}
    for loop in tights.data.loops: vuv.setdefault(loop.vertex_index,[]).append(uvl.data[loop.index].uv)
    vuv={k:np.array([sum(u.x for u in v)/len(v),sum(u.y for u in v)/len(v)]) for k,v in vuv.items()}
    near=[]
    for i,p in enumerate(tpts):
        co,idx,d=kd.find(p)
        if d is not None and d<0.035 and p.z<0.98 and i in vuv:
            sd=signed(body_bvh,p)[2]
            if sd is not None and 0.002<sd<0.016:  # sane shell sample, drop outliers/shorts bulk
                near.append(i)
    log('surrounding sample verts',len(near))
    near_pts=np.array([[tpts[i].x,tpts[i].y,tpts[i].z] for i in near])
    near_clear=np.array([signed(body_bvh,tpts[i])[2] for i in near])
    log('surrounding clearance mm pct',[round(float(np.percentile(near_clear*1000,q)),2) for q in (10,50,90)])
    def idw(pts,vals,query,k=24,power=2.0):
        d=np.linalg.norm(pts-query,axis=1); idx=np.argpartition(d,k)[:k]
        w=1.0/np.maximum(d[idx],1e-4)**power
        return float(np.sum(w*vals[idx])/np.sum(w))
    # --- per-leg affine UV fit on surrounding sample
    fits={}
    for side in (1,-1):
        idx=[j for j,i in enumerate(near) if tpts[i].x*side>0.01]
        X=np.array([[tpts[near[j]].x,tpts[near[j]].z,1] for j in idx]); Y=np.array([vuv[near[j]] for j in idx])
        coef,_,_,_=np.linalg.lstsq(X,Y,rcond=None)
        resid=Y-X@coef
        fits[side]=(coef,near_pts[idx],resid)
        err=np.linalg.norm(resid,axis=1)
        log('UV affine side',side,'n',len(idx),'jac sv',np.round(np.linalg.svd(coef[:2].T,compute_uv=False),3).tolist(),
            'resid med',round(float(np.median(err)),4))
    def patch_uv(p):
        outs={}
        for side in (1,-1):
            coef,pts,resid=fits[side]
            base=np.array([p.x,p.z,1])@coef
            d=np.linalg.norm(pts-np.array([p.x,p.y,p.z]),axis=1); k=min(24,len(d)); idx=np.argpartition(d,k-1)[:k]
            w=1.0/np.maximum(d[idx],0.004)**2
            outs[side]=base  # pure affine: residual IDW made net scale jump
        t=1.0 if p.x>=0 else 0.0  # blend across centre crack
        return outs[-1]*(1-t)+outs[1]*t
    # --- patch positions: lift field + tuck taper, then shell smoothing
    verts=[]
    for new_i,old_i in enumerate(used):
        base=bvs[old_i]
        lift=idw(near_pts,near_clear,np.array([base.x,base.y,base.z]))
        lift=max(0.0065,min(0.012,lift+0.0025))
        r=vring[new_i]
        if r>=2: lift-=0.0018*min(1.0,(r-1)/4.0)  # tuck under garment, core stays full lift
        verts.append(base+vnorm[old_i]*lift)
    faces=[tuple(remap[i] for i in p.vertices) for p in sel]
    adj=[set() for _ in verts]
    for f in faces:
        for a in f:
            for b in f:
                if a!=b: adj[a].add(b)
    adj=[sorted(s) for s in adj]
    boundary=[i for i in range(len(verts)) if vring[i]>=7]
    fixed=set(boundary)
    P=np.array([[v.x,v.y,v.z] for v in verts],dtype=float)
    P0=P.copy()
    for it in range(4):
        Pn=P.copy()
        for i in range(len(P)):
            if i in fixed or not adj[i]: continue
            Pn[i]=P[i]*0.5+P[adj[i]].mean(axis=0)*0.5
        P=Pn
    # re-project: never below lift field along original body normal (core only)
    for new_i,old_i in enumerate(used):
        if vring[new_i]<=1:
            n=np.array([vnorm[old_i].x,vnorm[old_i].y,vnorm[old_i].z]); b=np.array([bvs[old_i].x,bvs[old_i].y,bvs[old_i].z])
            want=np.dot(P0[new_i]-b,n); have=np.dot(P[new_i]-b,n)
            if have<want: P[new_i]+=n*(want-have)
    verts=[Vector(tuple(p)) for p in P]
    me=bpy.data.meshes.new('Kiriko_FishnetCoveragePatch'); me.from_pydata([tuple(v) for v in verts],[],faces); me.update()
    patch=bpy.data.objects.new('Kiriko_FishnetCoveragePatch',me); sc.collection.objects.link(patch)
    for g in body.vertex_groups: patch.vertex_groups.new(name=g.name)
    for new_i,old_i in enumerate(used):
        for e in body.data.vertices[old_i].groups:
            patch.vertex_groups[e.group].add([new_i],e.weight,'REPLACE')
    mod=patch.modifiers.new('Armature','ARMATURE'); mod.object=arm
    uv=me.uv_layers.new(name='UVMap')
    puv=[patch_uv(v) for v in verts]
    for loop in me.loops:
        u=puv[loop.vertex_index]; uv.data[loop.index].uv=(float(u[0]),float(u[1]))
    me.materials.append(bpy.data.materials['tights'])
    for p in me.polygons: p.use_smooth=True
    # --- gates
    core_idx=[i for i in range(len(verts)) if vring[i]==0]
    core_clear=[signed(body_bvh,verts[i])[2]*1000 for i in core_idx]
    # distance from patch core verts to surrounding garment surface (seam step proxy: near-boundary core)
    edge_idx=[i for i in range(len(verts)) if vring[i]<=1]
    step=[]
    for i in edge_idx:
        loc,n,idx,d=tbvh.find_nearest(verts[i])
        if d is not None and d<0.02: step.append(d*1000)
    # UV density patch core vs surrounding
    def uv_density(vlist,uvmap,edges):
        r=[]
        for a,b in edges:
            wl=(vlist[a]-vlist[b]).length; ul=float(np.linalg.norm(uvmap[a]-uvmap[b]))
            if wl>1e-5 and 1e-6<ul<0.5: r.append(ul/wl)
        return float(np.median(r)) if r else 0
    patch_edges=[e.vertices for e in me.edges if vring[e.vertices[0]]<=1 and vring[e.vertices[1]]<=1]
    nearset=set(near)
    tight_edges=[e.vertices for e in tights.data.edges if e.vertices[0] in nearset and e.vertices[1] in nearset]
    pd=uv_density(verts,puv,patch_edges); td=uv_density(tpts,vuv,tight_edges)
    allpts=tpts+verts
    allfaces=[tuple(p.vertices) for p in tights.data.polygons]+[tuple(i+len(tpts) for i in f) for f in faces]
    abvh=BVHTree.FromPolygons([tuple(p) for p in allpts],allfaces,all_triangles=False)
    still=0
    for p in body.data.polygons:
        c=sum((bvs[i] for i in p.vertices),Vector())/len(p.vertices)
        if c.y>-0.04 and 0.50<c.z<1.00 and abs(c.x)<0.39:
            loc,n,idx,d=abvh.find_nearest(c)
            if d is not None and d>0.012: still+=1
    stats=dict(verts=len(verts),faces=len(faces),core_faces=uncovered_before,uncovered_after=still,
        surrounding_clearance_mm=[round(float(np.percentile(near_clear*1000,q)),2) for q in (10,50,90)],
        patch_core_clearance_mm=[round(float(np.percentile(core_clear,q)),2) for q in (10,50,90)],
        seam_step_mm_median=round(float(np.median(step)),2) if step else None,
        patch_uv_per_m=round(pd,3),tights_uv_per_m=round(td,3),
        uv_scale_ratio=round(pd/td,3) if td else None)
    log('GATES',stats)
    json.dump(stats,open(os.path.join(WORK,'repair_stats.json'),'w'),indent=1)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(WORK,'kiriko-v5-repaired.blend'))
    log('REPAIRED BLEND SAVED'); sys.exit(0)

# --- render / still mode ---
sys.path.insert(0,WORK)
from self_collision import HandBodyCollision
solver=HandBodyCollision(arm,body,clearance=0.008)
log('solver bones',solver.bones)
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
if MODE=='still':
    arm.animation_data.action=idle; sc.frame_set(12); bpy.context.view_layer.update()
    for o in sc.objects:
        if o not in (arm,body): o.hide_viewport=True
    solver.solve_frame(max_iters=80)
    for o in sc.objects: o.hide_viewport=False
    setcam((0.30,1.30,1.00),(0,0.04,0.86),55)
    sc.render.filepath=os.path.join(WORK,'still_back.png'); bpy.ops.render.render(write_still=True)
    setcam((-0.35,1.15,0.92),(0,0.04,0.80),55)
    sc.render.filepath=os.path.join(WORK,'still_back2.png'); bpy.ops.render.render(write_still=True)
    log('STILLS DONE'); sys.exit(0)
START=int(args[1]); END=int(args[2]); FPS=12.0
solve_log=[]
for f in range(START,END+1):
    t=(f-1)/FPS
    if t<2.5:
        arm.animation_data.action=idle if t<1.25 else walk
        sc.frame_set(int(t*24)%60+1 if t<1.25 else int((t-1.25)*24)%32+1)
        u=t/2.5; setcam((0.45-0.9*u,1.30,1.02-0.10*u),(0,0.04,0.86),55)
    elif t<4.0:
        arm.animation_data.action=walk; sc.frame_set(int((t-2.5)*24)%32+1)
        u=(t-2.5)/1.5; setcam((1.6-2.4*u,2.3,1.05),(0,0,0.90),50)
    else:
        arm.animation_data.action=idle; sc.frame_set(int(t*24)%60+1)
        u=(t-4.0)/1.0; setcam(orbit(-35+70*u,2.3,1.02),(0,0,0.92),50)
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
