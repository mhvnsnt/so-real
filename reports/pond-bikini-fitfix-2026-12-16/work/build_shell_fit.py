"""Pond bikini fit fix: shell of her own morphed surface (permanent law).
Diagnosis of prior failure:
 - Landmark 'crotch z=1.76' was thigh-top/inseam, not pelvic floor (~1.92
   where front mons profile curves under). Panel placed 16cm-units too low.
 - NEAREST_SURFACEPOINT shrinkwrap collapsed cup volume into pasty discs and
   dragged panel to inner thighs; clearance-to-ANY-surface metric passed it.
Fix: garment = body-surface shell patches, offset along vertex normals
(authored clearance), exact body weights + shape keys copied per-vertex,
body-hide shell underneath, straps as surface-following ribbons.
"""
import bpy, math
from mathutils import Vector
from mathutils.bvhtree import BVHTree

SRC='/home/hatch/workspace/3d-show-casting/pond-bikini-skimpy/work/pond-bikini-final.blend'
OUT='/home/hatch/workspace/3d-show-casting/pond-bikini-fitfix/work/pond-bikini-fitfix.blend'
bpy.ops.wm.open_mainfile(filepath=SRC)
body=bpy.data.objects['tsuyu']
rig=bpy.data.objects['tsuyu rig']
for o in list(bpy.data.objects):
    if 'bikini top' in o.name or 'V thong' in o.name:
        bpy.data.objects.remove(o,do_unlink=True)

mw=body.matrix_world
verts=[mw@v.co for v in body.data.vertices]
# vertex normals in world
norms=[]
nm=mw.to_3x3().inverted().transposed()
for v in body.data.vertices:
    n=nm@v.normal; n.normalize(); norms.append(n)
deps=bpy.context.evaluated_depsgraph_get()
bvh=BVHTree.FromObject(body,deps)

def mat(name,rgb,rough=0.55):
    m=bpy.data.materials.new(name); m.use_nodes=True
    bsdf=m.node_tree.nodes['Principled BSDF']
    bsdf.inputs['Base Color'].default_value=(*rgb,1)
    bsdf.inputs['Roughness'].default_value=rough
    m.diffuse_color=(*rgb,1)
    return m
GREEN=mat('pond-bikini-green',(0.02,0.42,0.07))
HIDE=mat('body-hide',(0.45,0.28,0.22))

def shell(name, face_filter, offset, material):
    """Extract body faces passing filter(center,normal); offset along normals."""
    faces=[]; used={}
    for p in body.data.polygons:
        c=mw@p.center; n=nm@p.normal; n.normalize()
        if not face_filter(c,n): continue
        idx=[]
        for vi in p.vertices:
            if vi not in used: used[vi]=len(used)
            idx.append(used[vi])
        faces.append(idx)
    src=list(used.keys())
    coords=[verts[vi]+norms[vi]*offset for vi in src]
    # smooth stair-step boundary, reproject flush to body surface
    from collections import Counter,defaultdict
    ec=Counter(); adj=defaultdict(set)
    for f in faces:
        for a,b in zip(f,f[1:]+f[:1]):
            ec[tuple(sorted((a,b)))]+=1; adj[a].add(b); adj[b].add(a)
    bnd={i for e,c in ec.items() if c==1 for i in e}
    for _ in range(6):
        new=list(coords)
        for i in bnd:
            nb=[j for j in adj[i] if j in bnd]
            if nb:
                avg=sum((coords[j] for j in nb),Vector())/len(nb)
                new[i]=coords[i]*0.45+avg*0.55
        coords=new
    for i in bnd:
        loc,n,idx,d=bvh.find_nearest(coords[i])
        coords[i]=loc+n*offset
    if 'cup' in name and offset>0:
        apex=Vector((0.25 if ' R' in name else -0.25,-0.639,2.90))
        coords=[c+Vector((0,-0.018*max(0,1-(c-apex).length/0.07),0)) for c in coords]
    coords=[tuple(c) for c in coords]
    me=bpy.data.meshes.new(name); me.from_pydata(coords,[],faces); me.update()
    ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob)
    me.materials.append(material)
    # exact weights from body
    for vg in body.vertex_groups: ob.vertex_groups.new(name=vg.name)
    for new_i,vi in enumerate(src):
        for g in body.data.vertices[vi].groups:
            ob.vertex_groups[g.group].add([new_i],g.weight,'REPLACE')
    # shape keys copied (morphed surface shell)
    if body.data.shape_keys:
        ob.shape_key_add(name='Basis')
        for kb in body.data.shape_keys.key_blocks[1:]:
            sk=ob.shape_key_add(name=kb.name); sk.value=kb.value; sk.mute=kb.mute
            for new_i,vi in enumerate(src):
                sk.data[new_i].co=(mw@kb.data[vi].co)+norms[vi]*offset
    arm=ob.modifiers.new('Armature','ARMATURE'); arm.object=rig; ob.parent=rig
    for p in me.polygons: p.use_smooth=True
    print(name,'faces',len(faces),'verts',len(src))
    return ob

# --- CUPS: skimpy triangle shell over each breast mound, apex (+-0.25,-0.639,2.90)
def cup_filter(side):
    def f(c,n):
        if side*c.x<0.02 or n.y>0.35 or c.y>-0.28: return False
        dx=(abs(c.x)-0.25)/0.145; dz=(c.z-2.90)/0.175
        # taper to triangle point above apex
        if dz>0: dx/=max(0.25,1-0.62*dz)
        return dx*dx+dz*dz<1.0
    return f
for side,label in ((-1,'L'),(1,'R')):
    shell(f'Pond bikini cup {label} (shell fit)',cup_filter(side),0.010,GREEN)
    shell(f'Pond body-hide cup {label}',cup_filter(side),-0.004,HIDE)

# --- FRONT PANEL: narrow V panel over mons, bottom at pelvic floor z~1.93,
#     top edge diagonal rising to hips. Front surface only.
def panel_filter(c,n):
    if n.y>0.20 or c.y>-0.08 or c.y<-0.40: return False
    if c.z<1.925 or c.z>2.46: return False
    # half-width: narrow at pelvic floor, widening up the V taper
    t=(c.z-1.925)/0.5
    half=0.075+0.085*t
    # diagonal top edge: centre lower, sides rise to hip straps
    top=2.24+0.85*abs(c.x)
    return abs(c.x)<half and c.z<top
shell('Pond bikini front panel (shell fit)',panel_filter,0.010,GREEN)
shell('Pond body-hide panel',panel_filter,-0.004,HIDE)

# --- BACK THONG strip: narrow shell up the crack, back surface
def back_filter(c,n):
    return abs(c.x)<0.045 and 2.02<c.z<2.42 and n.y>0.25 and c.y>0.05
shell('Pond thong back strip (shell fit)',back_filter,0.010,GREEN)

# --- STRAPS: ribbons following body surface (project + normal offset)
def strap(name, points, width=0.028, material=GREEN):
    pts=[]
    for p in points:
        loc,n,idx,d=bvh.find_nearest(Vector(p))
        pts.append(loc+n*0.012)
    # resample smooth (Catmull-Rom-ish via subdivision averaging)
    for _ in range(3):
        pts=[pts[0]]+[ (a+b)/2 for a,b in zip(pts,pts[1:]) for _ in (0,)] if False else pts
        new=[pts[0]]
        for a,b in zip(pts,pts[1:]): new += [(a*3+b)/4,(a+b)/2,(a+3*b)/4]
        new.append(pts[-1]); pts=new
        proj=[]
        for p in pts:
            loc,n,idx,d=bvh.find_nearest(p); proj.append(loc+n*0.012)
        pts=proj
    verts2=[]; faces=[]
    for i,p in enumerate(pts):
        if i==0: tan=(pts[1]-p).normalized()
        elif i==len(pts)-1: tan=(p-pts[-2]).normalized()
        else: tan=(pts[i+1]-pts[i-1]).normalized()
        loc,n,idx,d=bvh.find_nearest(p)
        side=tan.cross(n).normalized()*width/2
        verts2 += [tuple(p-side),tuple(p+side)]
        if i: 
            a=2*(i-1); faces.append([a,a+1,a+3,a+2])
    me=bpy.data.meshes.new(name); me.from_pydata(verts2,[],faces); me.update()
    ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob)
    me.materials.append(material)
    so=ob.modifiers.new('cloth','SOLIDIFY'); so.thickness=0.006; so.offset=1.0
    bpy.context.view_layer.objects.active=ob
    bpy.ops.object.modifier_apply(modifier=so.name)
    # weights: copy nearest body vertex groups exactly
    for vg in body.vertex_groups: ob.vertex_groups.new(name=vg.name)
    for i,v in enumerate(ob.data.vertices):
        loc,n,idx,d=bvh.find_nearest(v.co)
        # nearest body vertex of that face
        poly=body.data.polygons[idx]
        vi=min(poly.vertices,key=lambda j:(verts[j]-v.co).length)
        for g in body.data.vertices[vi].groups:
            ob.vertex_groups[g.group].add([i],g.weight,'REPLACE')
    arm=ob.modifiers.new('Armature','ARMATURE'); arm.object=rig; ob.parent=rig
    for p in me.polygons: p.use_smooth=True
    print(name,'pts',len(pts))
    return ob

# hip V straps: panel top corner -> over hip -> back waist centre
for side in (-1,1):
    strap(f'Pond hip V strap {"L" if side<0 else "R"}',
        [(side*0.13,-0.30,2.32),(side*0.24,-0.26,2.40),(side*0.36,-0.12,2.44),
         (side*0.40,0.05,2.44),(side*0.30,0.18,2.43),(side*0.12,0.22,2.42),(0,0.23,2.42)])
    # cup top strap over shoulder to back band
    strap(f'Pond shoulder strap {"L" if side<0 else "R"}',
        [(side*0.25,-0.52,3.06),(side*0.24,-0.38,3.22),(side*0.23,-0.15,3.34),
         (side*0.23,0.08,3.30),(side*0.24,0.17,3.05),(side*0.24,0.18,2.78)],width=0.024)
# underband around torso under bust
band=[(0.36*math.sin(a),-0.02-0.34*math.cos(a),2.70) for a in [i*math.pi/8 for i in range(17)]]
strap('Pond underband strap',band,width=0.032)
# under strip: front panel bottom, under pelvic floor, to back strip (flush, no hang)
strap('Pond thong under strip',
    [(0,-0.26,1.96),(0,-0.20,1.90),(0,-0.08,1.87),(0,0.04,1.88),(0,0.14,1.96),(0,0.20,2.08)],width=0.07)

# clearance report per garment (to body surface)
for o in bpy.context.scene.objects:
    if o.type=='MESH' and ('bikini' in o.name or 'thong' in o.name or 'strap' in o.name):
        ds=sorted(bvh.find_nearest(o.matrix_world@v.co)[3] for v in o.data.vertices)
        vs=[o.matrix_world@v.co for v in o.data.vertices]
        print('CLEAR',o.name,'med mm',round(ds[len(ds)//2]*394,1),'p90',round(ds[int(len(ds)*.9)]*394,1),
              'z',round(min(v.z for v in vs),3),round(max(v.z for v in vs),3))
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('SAVED',OUT)
