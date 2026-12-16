"""Pond top fix only. Bottom (panel/back/under/hip straps) untouched, hash-checked.
Top: smaller sparse triangle cups (areola edge visible), center connecting strap
surface-following across sternum (was missing/phasing), shoulder+side straps
surface-following, shell-of-own-surface fit law same as fitfix round."""
import bpy, math, hashlib
from mathutils import Vector
from mathutils.bvhtree import BVHTree

SRC='/home/hatch/workspace/3d-show-casting/pond-bikini-fitfix/work/pond-bikini-fitfix.blend'
OUT='/home/hatch/workspace/3d-show-casting/pond-bikini-topfix/work/pond-bikini-topfix.blend'
bpy.ops.wm.open_mainfile(filepath=SRC)
body=bpy.data.objects['tsuyu']; rig=bpy.data.objects['tsuyu rig']

BOTTOM=['Pond bikini front panel (shell fit)','Pond body-hide panel',
 'Pond thong back strip (shell fit)','Pond thong under strip',
 'Pond hip V strap L','Pond hip V strap R']
def bottom_hash():
    h=hashlib.sha256()
    for n in BOTTOM:
        o=bpy.data.objects[n]
        for v in o.data.vertices: h.update(('%.6f,%.6f,%.6f;'%tuple(v.co)).encode())
    return h.hexdigest()
BH=bottom_hash(); print('BOTTOM_HASH_BEFORE',BH)

for o in list(bpy.data.objects):
    if any(k in o.name for k in ('bikini cup','body-hide cup','shoulder strap','underband')):
        bpy.data.objects.remove(o,do_unlink=True)

mw=body.matrix_world
verts=[mw@v.co for v in body.data.vertices]
norms=[]; nm=mw.to_3x3().inverted().transposed()
for v in body.data.vertices:
    n=nm@v.normal; n.normalize(); norms.append(n)
deps=bpy.context.evaluated_depsgraph_get(); bvh=BVHTree.FromObject(body,deps)
GREEN=bpy.data.materials.get('pond-bikini-green')
HIDE=bpy.data.materials.get('body-hide')

def shell(name, face_filter, offset, material):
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
        loc,n,idx,d=bvh.find_nearest(coords[i]); coords[i]=loc+n*offset
    if 'cup' in name and offset>0:
        apex=Vector((0.25 if ' R' in name else -0.25,-0.639,2.90))
        coords=[c+Vector((0,-0.004*max(0,1-(c-apex).length/0.04)
            -0.006*abs(__import__('math').sin((c.x-apex.x)*90))*(1-abs(c.z-2.90)/0.14),0)) for c in coords]
    coords=[tuple(c) for c in coords]
    me=bpy.data.meshes.new(name); me.from_pydata(coords,[],faces); me.update()
    ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob)
    me.materials.append(material)
    for vg in body.vertex_groups: ob.vertex_groups.new(name=vg.name)
    for new_i,vi in enumerate(src):
        for g in body.data.vertices[vi].groups:
            ob.vertex_groups[g.group].add([new_i],g.weight,'REPLACE')
    if body.data.shape_keys:
        ob.shape_key_add(name='Basis')
        for kb in body.data.shape_keys.key_blocks[1:]:
            sk=ob.shape_key_add(name=kb.name); sk.value=kb.value; sk.mute=kb.mute
            for new_i,vi in enumerate(src):
                sk.data[new_i].co=(mw@kb.data[vi].co)+norms[vi]*offset
    arm=ob.modifiers.new('Armature','ARMATURE'); arm.object=rig; ob.parent=rig
    for p in me.polygons: p.use_smooth=True
    print(name,'faces',len(faces),'verts',len(src)); return ob

# Smaller sparse triangle: radii 0.145/0.175 -> 0.098/0.128, stronger top taper.
# Centered on apex so areola edge shows around the small triangle.
def cup_filter(side):
    # True triangle: straight edges from wide base (z=2.815) to point (z=3.035),
    # small/sparse so areola edge shows around it.
    def f(c,n):
        if side*c.x<0.03 or n.y>0.35 or c.y>-0.28: return False
        if c.z<2.80 or c.z>3.04: return False
        t=(c.z-2.815)/0.22
        half=0.082*(1-t)+0.008*t
        if c.z<2.815: half=0.082*max(0.3,1-(2.815-c.z)/0.03)
        return abs(abs(c.x)-0.25)<half
    return f
for side,label in ((-1,'L'),(1,'R')):
    shell(f'Pond bikini cup {label} (shell fit)',cup_filter(side),0.010,GREEN)
    shell(f'Pond body-hide cup {label}',cup_filter(side),-0.004,HIDE)

def strap(name, points, width=0.024, material=GREEN):
    pts=[]
    for p in points:
        loc,n,idx,d=bvh.find_nearest(Vector(p)); pts.append(loc+n*0.012)
    for _ in range(3):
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
        sidev=tan.cross(n).normalized()*width/2
        verts2 += [tuple(p-sidev),tuple(p+sidev)]
        if i:
            a=2*(i-1); faces.append([a,a+1,a+3,a+2])
    me=bpy.data.meshes.new(name); me.from_pydata(verts2,[],faces); me.update()
    ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob)
    me.materials.append(material)
    so=ob.modifiers.new('cloth','SOLIDIFY'); so.thickness=0.006; so.offset=1.0
    bpy.context.view_layer.objects.active=ob
    bpy.ops.object.modifier_apply(modifier=so.name)
    for vg in body.vertex_groups: ob.vertex_groups.new(name=vg.name)
    for i,v in enumerate(ob.data.vertices):
        loc,n,idx,d=bvh.find_nearest(v.co)
        poly=body.data.polygons[idx]
        vi=min(poly.vertices,key=lambda j:(verts[j]-v.co).length)
        for g in body.data.vertices[vi].groups:
            ob.vertex_groups[g.group].add([i],g.weight,'REPLACE')
    arm=ob.modifiers.new('Armature','ARMATURE'); arm.object=rig; ob.parent=rig
    for p in me.polygons: p.use_smooth=True
    print(name,'pts',len(pts)); return ob

# REAL triangle-bikini construction (reference study):
# - cups slide/gather on ONE underband string through their bottom channel;
#   that same string is the center connector and continues as side ties to back.
# - halter straps run from each triangle apex up around the neck, tied at back.
# No pasty discs, no separate perfect areola cover: sparse gathered triangles.
strap('Pond underband string center+side ties',
    [(-0.20,0.19,2.74),(-0.34,0.10,2.76),(-0.40,-0.10,2.78),(-0.36,-0.34,2.80),
     (-0.30,-0.50,2.815),(-0.25,-0.56,2.82),(-0.19,-0.54,2.83),(-0.10,-0.50,2.845),
     (0,-0.48,2.85),
     (0.10,-0.50,2.845),(0.19,-0.54,2.83),(0.25,-0.56,2.82),(0.30,-0.50,2.815),
     (0.36,-0.34,2.80),(0.40,-0.10,2.78),(0.34,0.10,2.76),(0.20,0.19,2.74)],width=0.016)
for side in (-1,1):
    lab='L' if side<0 else 'R'
    # halter: triangle apex -> up chest -> around neck -> back tie
    strap(f'Pond halter strap {lab}',
        [(side*0.25,-0.58,3.02),(side*0.22,-0.44,3.18),(side*0.18,-0.30,3.32),
         (side*0.15,-0.12,3.42),(side*0.13,0.06,3.44),(side*0.07,0.15,3.40),
         (0,0.17,3.38)],width=0.016)
    # side strap: cup outer edge -> around ribs -> back connecting string
    strap(f'Pond cup side strap {lab}',
        [(side*0.33,-0.44,2.90),(side*0.39,-0.24,2.86),(side*0.40,0.0,2.83),
         (side*0.32,0.15,2.81),(side*0.15,0.20,2.80),(0,0.21,2.80)],width=0.014)

# underbust band, front center segment (visible band under cups, center front)
strap('Pond underbust band front center',
    [(-0.30,-0.52,2.795),(-0.18,-0.55,2.79),(-0.08,-0.52,2.785),(0,-0.50,2.785),
     (0.08,-0.52,2.785),(0.18,-0.55,2.79),(0.30,-0.52,2.795)],width=0.030)
for o in bpy.context.scene.objects:
    if o.type=='MESH' and any(k in o.name for k in ('cup','halter','underband string','underbust')):
        ds=sorted(bvh.find_nearest(o.matrix_world@v.co)[3] for v in o.data.vertices)
        vs=[o.matrix_world@v.co for v in o.data.vertices]
        print('CLEAR',o.name,'med mm',round(ds[len(ds)//2]*394,1),'p90',round(ds[int(len(ds)*.9)]*394,1),
              'x',round(min(v.x for v in vs),3),round(max(v.x for v in vs),3),
              'z',round(min(v.z for v in vs),3),round(max(v.z for v in vs),3))
assert bottom_hash()==BH, 'BOTTOM CHANGED'
print('BOTTOM_HASH_AFTER',bottom_hash(),'UNCHANGED')
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('SAVED',OUT)
