import bpy, json, math, random, sys
import numpy as np
from mathutils import Vector
W="/home/hatch/workspace/so-real-leonida-v4/work/"
OLD="/home/hatch/workspace/so-real-leonida/work/"
d=np.load(OLD+"leonida.npz"); lines=json.load(open(OLD+"lines.json"))
CX,CY=-1042.0,-890.0   # Vice City road point, world metres
random.seed(11)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.unit_settings.system='METRIC'; sc.unit_settings.scale_length=1.0  # 1 unit = 1 m
sc.render.engine='BLENDER_EEVEE'; sc.eevee.taa_render_samples=1
if hasattr(sc.eevee,'use_soft_shadows'): sc.eevee.use_soft_shadows=True
sc.render.resolution_x=960; sc.render.resolution_y=540; sc.render.fps=12
sc.render.image_settings.file_format='PNG'; sc.render.filepath=W+"frames/f_"
sc.frame_start=int(sys.argv[sys.argv.index('--')+1]) if '--' in sys.argv else 1
sc.frame_end=int(sys.argv[sys.argv.index('--')+2]) if '--' in sys.argv else 144
world=bpy.data.worlds.new("W"); sc.world=world; world.use_nodes=True
world.node_tree.nodes["Background"].inputs[0].default_value=(0.45,0.75,0.95,1)
world.node_tree.nodes["Background"].inputs[1].default_value=0.65
sun=bpy.data.objects.new("sun",bpy.data.lights.new("sun",'SUN')); sc.collection.objects.link(sun)
sun.rotation_euler=(math.radians(48),0,math.radians(35)); sun.data.energy=3.2

def tex_mat(name,path,rough=0.85,vertex_tint=False):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree
    bsdf=nt.nodes["Principled BSDF"]; bsdf.inputs["Roughness"].default_value=rough
    t=nt.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(path); t.extension='REPEAT'
    if vertex_tint:
        vc=nt.nodes.new("ShaderNodeVertexColor"); mix=nt.nodes.new("ShaderNodeMixRGB")
        mix.blend_type='MULTIPLY'; mix.inputs[0].default_value=1.0
        nt.links.new(t.outputs["Color"],mix.inputs[1]); nt.links.new(vc.outputs["Color"],mix.inputs[2])
        nt.links.new(mix.outputs["Color"],bsdf.inputs["Base Color"])
    else:
        nt.links.new(t.outputs["Color"],bsdf.inputs["Base Color"])
    return m
def col_mat(name,col,rough=0.8,metal=0.0):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(*col,1)
    b.inputs["Roughness"].default_value=rough; b.inputs["Metallic"].default_value=metal
    return m
FACADE=tex_mat("facade 12m tile, 4m floors",W+"tex/facade.png",0.8,True)
STORE=tex_mat("storefront 12x4m",W+"tex/storefront.png",0.6,True)
ROOF=tex_mat("roof",W+"tex/roof.png",0.95,True)
ASPH=tex_mat("asphalt lane tile 12m",W+"tex/asphalt.png",0.95)
CONC=tex_mat("sidewalk concrete",W+"tex/concrete.png",0.95)

def mesh_obj(name,verts,faces,mats,uvs=None,colors=None,mat_idx=None):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.update()
    o=bpy.data.objects.new(name,me); sc.collection.objects.link(o)
    for m in mats: me.materials.append(m)
    if mat_idx:
        for p,i in zip(me.polygons,mat_idx): p.material_index=i
    if uvs:
        uv=me.uv_layers.new(name="UVMap")
        for loop in me.loops: uv.data[loop.index].uv=uvs[loop.vertex_index]
    if colors:
        ca=me.color_attributes.new(name="Col",type='FLOAT_COLOR',domain='POINT')
        for i,c in enumerate(colors): ca.data[i].color=(*c,1)
    return o

# ---- ground: real land.webp, exact 8 m/px bounds x[-11344,4072] y[-9680,11216]
LAND=tex_mat("Leonida land.webp 8m/px real colours",
  "/home/hatch/workspace/chimera-save-garage/save-garage-src/ui/map/land.webp",1.0)
# clamp texture repeat off via material node
for n in LAND.node_tree.nodes:
    if n.type=='TEX_IMAGE': n.extension='EXTEND'
R=1400
verts=[(-R,-R,0.0),(R,-R,0.0),(R,R,0.0),(-R,R,0.0)]
def land_uv(x,y): return ((CX+x+11344)/15416.0,(CY+y+9680)/20896.0)
mesh_obj("ground land.webp true scale",verts,[(0,1,2,3)],[LAND],
         uvs=[land_uv(x,y) for x,y,z in verts])

# ---- buildings: real footprints/heights, facade UV in metres
PALETTE=[(1.0,0.85,0.70),(1.0,0.65,0.62),(0.55,0.85,0.92),(0.98,0.82,0.45),
         (0.65,0.92,0.70),(0.92,0.70,0.92),(0.95,0.93,0.88),(0.62,0.72,0.95),
         (1.0,0.60,0.45),(0.45,0.88,0.78)]
mask=(np.abs(d["bx"]-CX)<380)&(np.abs(d["by"]-CY)<380)
bx,by,bw,bd,bh,bgz=[d[k][mask] for k in ("bx","by","bw","bd","bh","bgz")]
print("buildings in 1040m crop",len(bx))
verts=[];faces=[];uvs=[];cols=[];midx=[]
def quad(p1,p2,p3,p4,uv1,uv2,uv3,uv4,col,mi):
    i=len(verts); verts.extend([p1,p2,p3,p4]); faces.append((i,i+1,i+2,i+3))
    uvs.extend([uv1,uv2,uv3,uv4]); cols.extend([col]*4); midx.append(mi)
for x,y,w,dep,h,g in zip(bx,by,bw,bd,bh,bgz):
    x0,x1=x-CX,x+w-CX; y1,y0=y-CY,y-dep-CY
    roof=g+h; base=min(g,1.0)
    if roof<3: continue
    col=PALETTE[hash((int(x),int(y)))%len(PALETTE)]
    store_h=4.0 if (roof-base>9 and abs(x-CX)<260 and abs(y-CY)<260) else 0.0
    # sides: (corner A, corner B, width)
    sides=[((x0,y0),(x1,y0),w),((x1,y0),(x1,y1),dep),((x1,y1),(x0,y1),w),((x0,y1),(x0,y0),dep)]
    for (ax,ay),(bbx,bby),wid in sides:
        z=base
        if store_h:
            quad((ax,ay,z),(bbx,bby,z),(bbx,bby,z+store_h),(ax,ay,z+store_h),
                 (0,0),(wid/12,0),(wid/12,1),(0,1),col,1); z+=store_h
        quad((ax,ay,z),(bbx,bby,z),(bbx,bby,roof),(ax,ay,roof),
             (0,0),(wid/12,0),(wid/12,(roof-z)/12),(0,(roof-z)/12),col,0)
    quad((x0,y0,roof),(x1,y0,roof),(x1,y1,roof),(x0,y1,roof),
         (0,0),(w/12,0),(w/12,dep/12),(0,dep/12),(0.9,0.88,0.85),2)
mesh_obj("Vice City buildings real footprint+roof height m",verts,faces,
         [FACADE,STORE,ROOF],uvs=uvs,colors=cols,mat_idx=midx)
print("building quads",len(faces))

# ---- roads + sidewalks: real graph, real widths m
WIDTHS={0:22,1:14,2:10,3:6}  # expressway/A/B-C/service
for extra,mat,zoff,nm in [(7,CONC,0.01,"sidewalks"),(0,ASPH,0.02,"roads asphalt")]:
    verts=[];faces=[];uvs=[]
    for kind,ls in lines["roads"]:
        if kind>2: continue  # no floating expressway ribbons in frame
        wid=(WIDTHS[kind]+extra)/2
        for pts in ls:
            dist=0.0
            for (x1,y1,z1),(x2,y2,z2) in zip(pts,pts[1:]):
                if abs(x1-CX)>560 or abs(y1-CY)>560: continue
                dx,dy=x2-x1,y2-y1; L=math.hypot(dx,dy)
                if L<0.5: continue
                px,py=-dy/L*wid,dx/L*wid; i=len(verts)
                zz=max(z1,0.2)+zoff; zz2=max(z2,0.2)+zoff
                verts+=[(x1-CX+px,y1-CY+py,zz),(x1-CX-px,y1-CY-py,zz),
                        (x2-CX-px,y2-CY-py,zz2),(x2-CX+px,y2-CY+py,zz2)]
                faces.append((i,i+1,i+2,i+3))
                uvs+=[(0,dist/12),(1,dist/12),(1,(dist+L)/12),(0,(dist+L)/12)]
                dist+=L
    mesh_obj(nm,verts,faces,[mat],uvs=uvs)
    print(nm,len(faces))

# ---- props at real size: cars 4.8x1.9x1.45, palms 7m, lamps 6m
def box(name,loc,dim,mat,rz=0):
    bpy.ops.mesh.primitive_cube_add(location=loc); o=bpy.context.object; o.name=name
    o.dimensions=dim; o.rotation_euler=(0,0,rz); o.data.materials.append(mat); return o
CARCOLS=[(0.8,0.1,0.1),(0.1,0.3,0.8),(0.95,0.95,0.95),(0.05,0.05,0.05),(0.95,0.7,0.1),(0.1,0.7,0.6)]
glass=col_mat("car glass",(0.1,0.2,0.3),0.2,0.4); tyre=col_mat("tyre",(0.02,0.02,0.02),0.95)
roadpts=[]
for kind,ls in lines["roads"]:
    if kind not in (1,2): continue
    for pts in ls:
        for (x,y,z) in pts:
            if abs(x-CX)<180 and abs(y-CY)<180 and 0<z<6: roadpts.append((x-CX,y-CY,z))
random.shuffle(roadpts)
_DIR0=(18/45.7,42/45.7); _P0=(_DIR0[1],-_DIR0[0]); _yaw0=math.atan2(_DIR0[0],_DIR0[1])
_parked=[(-26,5.4),(-14,-5.4),(20,5.4),(30,-5.4),(42,5.4),(-38,-5.4)]
for i,(_s,_off) in enumerate(_parked):
    x,y=_DIR0[0]*_s+_P0[0]*_off,_DIR0[1]*_s+_P0[1]*_off; z=2.5
    rz=-_yaw0+(0 if _off>0 else math.pi); m=col_mat(f"parked{i}",CARCOLS[i%len(CARCOLS)],0.35,0.3)
    box(f"car body 4.8m", (x,y,z+0.55),(4.8,1.9,0.75),m,rz)
    box(f"car cabin",(x-math.sin(rz)*0,y,z+1.12),(2.4,1.7,0.55),glass,rz)
    for dx,dy in [(1.6,0.85),(1.6,-0.85),(-1.6,0.85),(-1.6,-0.85)]:
        wx=x+dx*math.cos(rz)-dy*math.sin(rz); wy=y+dx*math.sin(rz)+dy*math.cos(rz)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.34,depth=0.24,location=(wx,wy,z+0.34),
            rotation=(math.radians(90),0,rz)); bpy.context.object.data.materials.append(tyre)
PALMLEAVES=[]
trunkm=col_mat("palm trunk",(0.45,0.35,0.25),0.95); leafm=col_mat("palm leaf",(0.1,0.55,0.2),0.9)
for i,(x,y,z) in enumerate(roadpts[20:32]):
    x+=random.uniform(-9,9); y+=random.uniform(-9,9)
    bpy.ops.mesh.primitive_cone_add(radius1=0.16,radius2=0.09,depth=7.0,location=(x,y,z+3.5))
    bpy.context.object.data.materials.append(trunkm)
    for k in range(7):
        a=k/7*6.28
        bpy.ops.mesh.primitive_cone_add(radius1=0.02,radius2=0.28,depth=2.6,
          location=(x+math.cos(a)*1.1,y+math.sin(a)*1.1,z+7.15),
          rotation=(math.radians(105),0,-a+math.radians(90)))
        bpy.context.object.data.materials.append(leafm); PALMLEAVES.append(bpy.context.object)
lampm=col_mat("lamp post",(0.25,0.27,0.3),0.6,0.5)
for x,y,z in roadpts[50:58]:
    bpy.ops.mesh.primitive_cylinder_add(radius=0.07,depth=6.0,location=(x+8,y,z+3))
    bpy.context.object.data.materials.append(lampm)
    box("lamp head",(x+8,y,z+6.05),(0.9,0.25,0.12),lampm)

# ---- GROUND CONTROLLER: real GTA ground grid + road graph heights.
# Root cause of v2 clipping: Pond was placed at guessed z=2.1 while the
# road graph height at her spot is 2.5 and drawn asphalt 2.59, so her
# boots sat ~0.49 m under the street. Now every character/prop height
# comes from data: 8 m walkable ground grid (ground.bin.gz, decoded the
# same way Save Garage engine/teleport.py decodes it) bilinear-sampled,
# maxed with the nearest road-segment surface (+0.02 asphalt skin).
import gzip, struct, array
_raw=gzip.decompress(open("/home/hatch/workspace/chimera-save-garage/save-garage-src/ui/map/ground.bin.gz","rb").read())
_ver,_cell,_gw,_gh,_gxmin,_gymax=struct.unpack_from('<HHHHii',_raw,4); _gn=_gw*_gh
def _plane(at):
    lo,hi=_raw[at:at+_gn],_raw[at+_gn:at+2*_gn]; b=bytearray(2*_gn)
    b[0::2],b[1::2]=lo,hi; return array.array('H',bytes(b))
_street=_plane(20)
def _cellz(col,row):
    if not (0<=col<_gw and 0<=row<_gh): return None
    v=_street[row*_gw+col]
    return None if v in (0,1) else (v-4000)/10.0
def ground_grid(x,y):  # world metres -> street-level walkable z, bilinear
    fx=(x-_gxmin)/_cell-0.5; fy=(_gymax-y)/_cell-0.5
    c0,r0=math.floor(fx),math.floor(fy); tx,ty=fx-c0,fy-r0
    vals=[(_cellz(c0+dc,r0+dr),(1-abs(tx-dc))*(1-abs(ty-dr)))
          for dc in (0,1) for dr in (0,1)]
    vals=[(z,w) for z,w in vals if z is not None]
    return sum(z*w for z,w in vals)/sum(w for z,w in vals) if vals else 0.0
ROADSEGS=[]
for kind,ls in lines["roads"]:
    if kind>3: continue
    for pts in ls:
        for a,b in zip(pts,pts[1:]):
            if abs(a[0]-CX)<300 and abs(a[1]-CY)<300:
                ROADSEGS.append((a,b,WIDTHS[kind]/2))
def road_surface(x,y):
    best=None
    for (x1,y1,z1),(x2,y2,z2),hw in ROADSEGS:
        dx,dy=x2-x1,y2-y1; L2=dx*dx+dy*dy
        if L2<0.01: continue
        t=max(0.0,min(1.0,((x-x1)*dx+(y-y1)*dy)/L2))
        px,py=x1+t*dx,y1+t*dy; dist=math.hypot(x-px,y-py)
        if dist<hw and (best is None or dist<best[0]):
            best=(dist,z1+t*(z2-z1)+0.02)
    return best[1] if best else None
_SURFC={}
def surface_z(x,y):  # local scene coords -> contact surface height (cached 0.25 m)
    k=(round(x*4),round(y*4))
    if k in _SURFC: return _SURFC[k]
    wx,wy=CX+x,CY+y
    g=ground_grid(wx,wy); r=road_surface(wx,wy)
    v=max(g,r) if r is not None else g
    _SURFC[k]=v; return v
print("GROUND at Pond start: grid",round(ground_grid(CX,CY),3),
      "road",road_surface(CX,CY),"surface",round(surface_z(0,0),3))

# building footprints for capsule collision clearance
FOOT=[(float(x-CX),float(y-dep-CY),float(x+w-CX),float(y-CY))
      for x,y,w,dep in zip(bx,by,bw,bd)]
def building_clearance(x,y):
    m=1e9
    for x0,y0,x1,y1 in FOOT:
        dx=max(x0-x,0,x-x1); dy=max(y0-y,0,y-y1)
        m=min(m,math.hypot(dx,dy))
    return m

# ---- Pond, true scale, alive in world (bob default)
before=set(bpy.data.objects)
bpy.ops.import_scene.gltf(filepath="/home/hatch/workspace/3d-show-casting/pond-bikini-topfix/work/pond-bikini-topfix-bob.glb")
for o in list(sc.objects):
    if o not in before and o.name=="Icosphere": bpy.data.objects.remove(o,do_unlink=True)
POND_OBJS=[o for o in sc.objects if o not in before]
arm=bpy.data.objects["tsuyu rig"]
S=1.75/4.312; arm.scale=(S,S,S)
SOLE=-0.0758  # measured evaluated boot sole z at rest, scaled metres
print("Pond scale",S,"height m",4.312*S,"sole",SOLE)
bpy.context.view_layer.objects.active=arm
def set_bone(name,rx=0,ry=0,rz=0):
    pb=arm.pose.bones.get(name)
    if pb:
        pb.rotation_mode='XYZ'
        pb.rotation_euler=(math.radians(rx),math.radians(ry),math.radians(rz))
    return pb
def key_bone(name,f):
    if f%2==0 and f<144: return
    pb=arm.pose.bones.get(name)
    if pb: pb.keyframe_insert("rotation_euler",frame=f)
MORPH_OBJS=[o for o in sc.objects if o.type=='MESH' and o.data.shape_keys]
def set_morph(name,val,f):
    for o in MORPH_OBJS:
        kb=o.data.shape_keys.key_blocks.get(name)
        if kb: kb.value=val; kb.keyframe_insert("value",frame=f)
boots=bpy.data.objects["boots"]
def boot_sole_z():
    dg=bpy.context.evaluated_depsgraph_get()
    eo=boots.evaluated_get(dg); me=eo.to_mesh()
    mn=min((eo.matrix_world@v.co).z for v in me.vertices)
    eo.to_mesh_clear(); return mn

# measured Pond sole-vs-phase table (exact boot mesh, 16 phases + static)
POND_TAB=[]
arm.location=(0,0,0); arm.rotation_euler=(0,0,0)
for _k in range(17):
    _ph=_k/16*2*math.pi; _w=0.0 if _k==16 else 1.0
    for _side,_p in (("L",_ph),("R",_ph+math.pi)):
        _sw=math.sin(_p)*33*_w; _kn=max(0.0,-math.sin(_p-0.6))*38*_w+2
        set_bone(f"thigh.{_side}",-_sw,0,0); set_bone(f"shin.{_side}",_kn,0,0)
        set_bone(f"foot.{_side}",_sw-_kn+4,0,0)
    bpy.context.view_layer.update(); POND_TAB.append(boot_sole_z())
print("POND sole table",round(min(POND_TAB),3),round(max(POND_TAB),3),flush=True)
# walk path along the real road: (-1042,-890)->(-1024,-848)
DIR=(18/45.7,42/45.7)            # unit heading, local metres
HEADING=math.atan2(DIR[0],-DIR[1])  # character front is -Y at rest
# gravity/wind/weather constants (top-standard values, GTA-like tuning)
GRAV=9.81
def wind(t):  # gusting Vice City sea breeze, m/s, +x/+y
    g=2.2+1.6*math.sin(t*0.9)+1.1*math.sin(t*2.7+1.3)
    return (g*0.8,g*0.45,0.35*math.sin(t*3.1))

FPS=12; NF=144
clearances=[]; bclear=[]
for f in range(1,NF+1):
    t=(f-1)/FPS; sc.frame_set(f)
    # timeline: 0-2 idle, 2-8 walk 6 m, 8-10 stop pose
    if t<1.5: dist=0.0; walk=0.0
    elif t<9.5:
        u=(t-1.5)/8; dist=9*(u*u*(3-2*u)); walk=min(1,(t-1.5)*2)*min(1,(9.5-t)*2+0.2)
    else: dist=9.0; walk=0.0
    PERP=(DIR[1],-DIR[0]); px,py=DIR[0]*dist+PERP[0]*5.8,DIR[1]*dist+PERP[1]*5.8
    surf=surface_z(px,py)
    phase=dist/1.3*2*math.pi  # 1.3 m gait cycle
    bob=abs(math.sin(phase))*0.022*walk + math.sin(t*1.9)*0.006  # gait+breathe
    sway=math.sin(phase)*4*walk + math.sin(t*1.35)*2.0
    # legs: thigh X- = forward step (measured), shin bends back, foot flat
    for side,ph in (("L",phase),("R",phase+math.pi)):
        swing=math.sin(ph)*33*walk
        knee=max(0.0,-math.sin(ph-0.6))*38*walk + 2
        set_bone(f"thigh.{side}",-swing,0,sway*0.15)
        set_bone(f"shin.{side}",knee,0,0)
        set_bone(f"foot.{side}",swing-knee+4,0,0)
        for bn in (f"thigh.{side}",f"shin.{side}",f"foot.{side}"): key_bone(bn,f)
    # arms: down base -66, swing opposite legs, fingers curl alive
    for side,ph in (("L",phase+math.pi),("R",phase)):
        set_bone(f"upper_arm.{side}",-66+math.sin(ph)*22*walk+math.sin(t*1.9)*2,0,0)
        set_bone(f"forearm.{side}",-14-max(0,math.sin(ph))*16*walk,0,0)
        key_bone(f"upper_arm.{side}",f); key_bone(f"forearm.{side}",f)
        curl=18+14*math.sin(t*2.3+(0 if side=="L" else 1.7))+10*walk
        for fn in ("f_index","f_middle","f_ring","f_pinky","thumb"):
            for j in ("01","02","03"):
                nm=f"{fn}.{j}.{side}"
                if arm.pose.bones.get(nm):
                    set_bone(nm,-curl*(0.7 if j=="01" else 0.45),0,0); key_bone(nm,f)
    if t>9.5:  # wave back at the waving pedestrian
        set_bone("upper_arm.R",-165+math.sin(t*7)*18,0,0); set_bone("forearm.R",-12,0,0)
        key_bone("upper_arm.R",f); key_bone("forearm.R",f)
    # spine/head: breathing, counter-sway, look around then at camera
    set_bone("spine",math.sin(t*1.9)*1.6,0,sway*0.5); key_bone("spine",f)
    set_bone("spine.003",math.sin(t*1.9+0.4)*1.8,0,-sway*0.7); key_bone("spine.003",f)
    look_yaw=math.sin(t*0.55)*16*(1-walk*0.6)
    set_bone("spine.004",-3,0,look_yaw*0.5); key_bone("spine.004",f)
    # face morphs: blink ~3.1 s, smile, gaze
    blink=1.0 if (t%3.1)>2.95 else 0.0
    set_morph("Blink",blink,f); set_morph("mouth-smile",0.5+0.25*math.sin(t*0.8),f)
    set_morph("eyes-look-left",max(0,math.sin(t*0.55))*0.7,f)
    set_morph("eyes-look-right",max(0,-math.sin(t*0.55))*0.7,f)
    set_morph("brows-cheerful",0.35,f)
    # root: heading + ground contact solve (feet IK ground clamp)
    arm.rotation_euler=(0,0,HEADING+math.sin(t*0.55)*0.05*(1-walk))
    if walk<0.05: sole_rel=POND_TAB[16]
    else:
        _u=((phase%(2*math.pi))/(2*math.pi))*16; _k0=int(_u)%16; _fr=_u-int(_u)
        sole_rel=(POND_TAB[_k0]*(1-_fr)+POND_TAB[(_k0+1)%16]*_fr)*walk+POND_TAB[16]*(1-walk)
    arm.location=(px,py,surf+0.014-sole_rel+bob*0.3)
    if f%24==1:
        bpy.context.view_layer.update(); clearances.append(boot_sole_z()-surf)
    bclear.append(building_clearance(px,py))
    arm.keyframe_insert("location",frame=f); arm.keyframe_insert("rotation_euler",frame=f)
print("CONTACT sole clearance sampled m min/max",round(min(clearances),4),round(max(clearances),4))
print("COLLISION building clearance m min",round(min(bclear),3))

# height ruler at start point, base on surface
sz0=surface_z(1.1,0.4)
box("ruler pole",(1.1,0.4,sz0+1.0),(0.05,0.05,2.0),col_mat("ruler",(1,1,1),0.5))
for h,c in [(1.60,(1,0.2,0.5)),(1.75,(0.1,0.9,0.4)),(1.85,(0.2,0.4,1))]:
    box(f"ruler {h}m",(1.1,0.4,sz0+h),(0.45,0.06,0.035),col_mat(f"mark{h}",c,0.5))

# ---- gravity + contact + wind: beach ball drop/bounce/roll
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.22,location=(1.6,-0.6,5))
ball=bpy.context.object; ball.name="beach ball gravity/contact"
ball.data.materials.append(col_mat("ball",(0.95,0.35,0.15),0.45))
bp=[1.6,-0.6,surface_z(1.6,-0.6)+2.0]; bv=[-0.35,0.25,0.0]; REST=0.72
for f in range(1,NF+1):
    t=(f-1)/FPS
    for _ in range(4):  # substeps, semi-implicit Euler
        dt=1/(FPS*4); w=wind(t)
        bv[2]-=GRAV*dt
        bv[0]+=(w[0]*0.06-bv[0]*0.02)*dt; bv[1]+=(w[1]*0.06-bv[1]*0.02)*dt
        bp=[bp[i]+bv[i]*dt for i in range(3)]
        s=surface_z(bp[0],bp[1])+0.22
        if bp[2]<s:  # contact: restitution + friction
            bp[2]=s
            if abs(bv[2])>0.4: bv[2]=-bv[2]*REST
            else: bv[2]=0.0
            bv[0]*=0.86; bv[1]*=0.86
    ball.location=tuple(bp); ball.rotation_euler=(bp[1]/0.22,-bp[0]/0.22,0)
    ball.keyframe_insert("location",frame=f); ball.keyframe_insert("rotation_euler",frame=f)

# ---- wind + gravity + ground contact: falling palm leaves
leaf_mat=col_mat("fallen leaf",(0.45,0.5,0.18),0.9)
random.seed(7); leaves=[]
for i in range(24):
    bpy.ops.mesh.primitive_plane_add(size=0.09,location=(0,0,-10))
    o=bpy.context.object; o.name=f"leaf{i}"; o.data.materials.append(leaf_mat)
    leaves.append([o,[random.uniform(-6,8),random.uniform(-6,10),random.uniform(3.5,7)],
                   [0,0,0],random.uniform(0,6.28)])
for f in range(1,NF+1):
    t=(f-1)/FPS; w=wind(t)
    for o,p,v,seed in leaves:
        dt=1/FPS
        v[2]+=(-GRAV*0.22-v[2]*1.4)*dt  # light leaf: drag-limited fall
        v[0]+=(w[0]-v[0])*1.8*dt; v[1]+=(w[1]-v[1])*1.8*dt
        p=[p[i]+v[i]*dt for i in range(3)]
        p[0]+=math.sin(t*5+seed)*0.012; p[1]+=math.cos(t*4.3+seed)*0.012
        s=surface_z(p[0],p[1])+0.015
        if p[2]<s: p[2]=s; v=[0,0,0]
        o.location=tuple(p); o.rotation_euler=(t*2.1+seed,seed,t*1.4)
        o.keyframe_insert("location",frame=f); o.keyframe_insert("rotation_euler",frame=f)
# palm fronds sway in same wind field
for i,o in enumerate(PALMLEAVES):
    base=tuple(o.rotation_euler)
    for f in range(1,NF+1,3):
        t=(f-1)/FPS; w=wind(t)
        o.rotation_euler=(base[0]+math.sin(t*1.8+i)*0.03*(w[0]/3),
                          base[1],base[2]+math.cos(t*1.5+i*0.7)*0.025*(w[0]/3))
        o.keyframe_insert("rotation_euler",frame=f)
# weather: passing cloud dims sun + sky mid-clip
for f in range(1,NF+1,6):
    t=(f-1)/FPS
    cloud=math.exp(-((t-5.5)**2)/2.2)
    sun.data.energy=3.2-1.7*cloud
    sun.data.keyframe_insert("energy",frame=f)
    bg=world.node_tree.nodes["Background"].inputs[1]
    bg.default_value=0.65-0.28*cloud
    bg.keyframe_insert("default_value",frame=f)

# ---- LIVE WORLD v4: pedestrians (real Pond model, linked clones),
# traffic both lanes with following/braking, traffic lights, POI pins.
PERP=(DIR[1],-DIR[0])
def road_pos(s,off): return (DIR[0]*s+PERP[0]*off, DIR[1]*s+PERP[1]*off)

# POI + vehicle catalogue wiring (held Save Garage data)
import json as _json
_pl=_json.load(open("/home/hatch/workspace/chimera-save-garage/save-garage-src/ui/map/places.json"))
_near=[]
for cat,v in _pl["pts"].items():
    pp=v.get("p",[])
    for i in range(0,len(pp)-2,3):
        dx,dy=pp[i]-CX,pp[i+1]-CY; dd=math.hypot(dx,dy)
        if dd<260: _near.append((dd,cat,dx,dy,pp[i+2]))
_near.sort(); print("POI within 260m:",len(_near),[(c,round(d)) for d,c,x,y,z in _near[:10]])
poim=col_mat("POI pin",(1.0,0.55,0.05),0.4)
for dd,cat,x,y,z in _near[:14]:
    bpy.ops.mesh.primitive_cone_add(radius1=0.35,radius2=0.0,depth=1.4,
        location=(x,y,surface_z(x,y)+2.6),rotation=(math.pi,0,0))
    bpy.context.object.data.materials.append(poim); bpy.context.object.name=f"POI {cat}"
_vh=_json.load(open("/home/hatch/workspace/chimera-save-garage/save-garage-src/ui/map/places-vehicles.json"))
_vnear=[]
for cat,v in _vh["pts"].items():
    pp=v.get("p",[])
    for i in range(0,len(pp)-2,3):
        dd=math.hypot(pp[i]-CX,pp[i+1]-CY); _vnear.append((dd,cat,pp[i]-CX,pp[i+1]-CY))
_vnear.sort(); print("nearest vehicle-catalogue spawn:",_vnear[0][1],round(_vnear[0][0]),"m")

# --- pedestrian clones: linked data (shared mesh/textures), own armature
def clone_pond(name,height):
    mp={}
    for o in POND_OBJS:
        n=o.copy(); n.name=name+"_"+o.name; sc.collection.objects.link(n); mp[o]=n
    for o,n in mp.items():
        if n.animation_data: n.animation_data_clear()  # own action, not shared
        if o.parent in mp: n.parent=mp[o.parent]
        for mod in n.modifiers:
            if mod.type=='ARMATURE' and mod.object in mp: mod.object=mp[mod.object]
    a=mp[arm]; sc_ =height/4.312; a.scale=(sc_,sc_,sc_)
    boots_o=[n for o,n in mp.items() if o.name=="boots"][0]
    return a,boots_o
def sb(a,name,rx=0,ry=0,rz=0):
    pb=a.pose.bones.get(name)
    if pb:
        pb.rotation_mode='XYZ'; pb.rotation_euler=(math.radians(rx),math.radians(ry),math.radians(rz))
    return pb
def kb(a,name,f):
    if f%2==0 and f<144: return
    pb=a.pose.bones.get(name)
    if pb: pb.keyframe_insert("rotation_euler",frame=f)
def sole_z(bo):
    dg=bpy.context.evaluated_depsgraph_get(); eo=bo.evaluated_get(dg); me=eo.to_mesh()
    vs=list(me.vertices)[::15]
    mn=min((eo.matrix_world@v.co).z for v in vs); eo.to_mesh_clear(); return mn
# ped scripts: (name,height, fn(t)->(s,off,heading_sign,walk,mode))
def smooth(u): return u*u*(3-2*u)
PEDS=[
 ("ped_walk_toward",1.68,lambda t:(20-1.25*t,7.6,-1,1.0,"walk")),
 ("ped_phone",1.64,lambda t:(7.0,-7.6,1,0.0,"phone" if t<8 else "walk") if t<8 else (7.0+1.1*(t-8),-7.6,1,1.0,"walk")),
 ("ped_wave",1.72,lambda t:(6.8,7.6,-1,0.0,"wave")),
 ("ped_cross",1.70,lambda t:(16.0,7.6-15.2*smooth(max(0,min(1,(t-3.5)/5.5))),0,1.0 if 3.5<t<9 else 0.0,"cross")),
]
ped_objs=[]
for nm,h,fn in PEDS:
    a,bo=clone_pond(nm,h); ped_objs.append((nm,a,bo,fn,h))
ped_clear=[]
# measured sole-height-vs-gait-phase table per ped (16 phases + static),
# exact evaluated boot mesh; per-frame clamp uses table, verified sampled
SOLE_TAB={}
for nm,a,bo,fn,h in ped_objs:
    a.location=(0,0,0); a.rotation_euler=(0,0,0); tab=[]
    for k in range(17):
        phase=k/16*2*math.pi; walk=0.0 if k==16 else 1.0
        for side,ph in (("L",phase),("R",phase+math.pi)):
            swing=math.sin(ph)*30*walk; knee=max(0.0,-math.sin(ph-0.6))*34*walk+2
            sb(a,f"thigh.{side}",-swing,0,0); sb(a,f"shin.{side}",knee,0,0)
            sb(a,f"foot.{side}",swing-knee+4,0,0)
        bpy.context.view_layer.update(); tab.append(sole_z(bo))
    SOLE_TAB[nm]=tab
print("SOLE tables built", {k:(round(min(v),3),round(max(v),3)) for k,v in SOLE_TAB.items()})
cross_off=lambda t: 7.6-15.2*smooth(max(0,min(1,(t-3.5)/5.5)))
for f in range(1,NF+1):
    t=(f-1)/FPS; sc.frame_set(f)
    for nm,a,bo,fn,h in ped_objs:
        s_,off,hsign,walk,mode=fn(t)
        x,y=road_pos(s_,off); surf=surface_z(x,y)
        dist_travelled=abs(s_)+abs(off)
        phase=(t*1.25/1.3)*2*math.pi + hash(nm)%7
        bob=abs(math.sin(phase))*0.02*walk+math.sin(t*1.9+hash(nm)%5)*0.006
        sway=math.sin(phase)*4*walk
        for side,ph in (("L",phase),("R",phase+math.pi)):
            swing=math.sin(ph)*30*walk; knee=max(0.0,-math.sin(ph-0.6))*34*walk+2
            sb(a,f"thigh.{side}",-swing,0,sway*0.15); sb(a,f"shin.{side}",knee,0,0)
            sb(a,f"foot.{side}",swing-knee+4,0,0)
            for bn in (f"thigh.{side}",f"shin.{side}",f"foot.{side}"): kb(a,bn,f)
        for side,ph in (("L",phase+math.pi),("R",phase)):
            sb(a,f"upper_arm.{side}",-66+math.sin(ph)*20*walk,0,0)
            sb(a,f"forearm.{side}",-14-max(0,math.sin(ph))*14*walk,0,0)
            kb(a,f"upper_arm.{side}",f); kb(a,f"forearm.{side}",f)
        head_rx=-3; head_yaw=math.sin(t*0.5+hash(nm)%4)*12
        if mode=="phone":
            sb(a,"upper_arm.L",-52,0,0); sb(a,"forearm.L",-72,0,0)
            sb(a,"upper_arm.R",-52,0,0); sb(a,"forearm.R",-78+math.sin(t*6)*4,0,0)
            for bn in ("upper_arm.L","forearm.L","upper_arm.R","forearm.R"): kb(a,bn,f)
            head_rx=24; head_yaw=math.sin(t*0.8)*4
        if mode=="wave":
            sb(a,"upper_arm.R",-168+math.sin(t*7)*20,0,0); sb(a,"forearm.R",-10,0,0)
            kb(a,"upper_arm.R",f); kb(a,"forearm.R",f); head_yaw=10
        sb(a,"spine",math.sin(t*1.9)*1.5,0,sway*0.5); kb(a,"spine",f)
        sb(a,"spine.003",math.sin(t*1.9+0.4)*1.6,0,-sway*0.6); kb(a,"spine.003",f)
        sb(a,"spine.004",head_rx,0,head_yaw*0.5); kb(a,"spine.004",f)
        if mode=="cross": yaw=math.atan2(-PERP[0],PERP[1])  # heading -PERP across road
        else:
            hd=(DIR[0]*hsign,DIR[1]*hsign); yaw=math.atan2(hd[0],-hd[1])
        a.rotation_euler=(0,0,yaw)
        tab=SOLE_TAB[nm]
        if walk<0.05: sole_rel=tab[16]
        else:
            u=((phase%(2*math.pi))/(2*math.pi))*16; k0=int(u)%16; fr=u-int(u)
            sole_rel=tab[k0]*(1-fr)+tab[(k0+1)%16]*fr
            sole_rel=sole_rel*walk+tab[16]*(1-walk)
        a.location=(x,y,surf+0.014-sole_rel+bob*0.3)
        if f%24==1:  # exact sampled verification of table clamp
            bpy.context.view_layer.update(); ped_clear.append(sole_z(bo)-surf)
        a.keyframe_insert("location",frame=f); a.keyframe_insert("rotation_euler",frame=f)
print("PED sole clearance sampled m min/max",round(min(ped_clear),4),round(max(ped_clear),4),"peds",len(ped_objs))

# --- traffic lights (both directions, offset cycle)
def emis_mat(name,col):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(*col,1)
    b.inputs["Emission Color"].default_value=(*col,1); b.inputs["Emission Strength"].default_value=0.15
    return m
def light_state(t,off=0.0):  # 12 s cycle
    u=(t+off)%12
    return "green" if u<5 else "yellow" if u<6 else "red" if u<10.5 else "green"
LIGHTS=[]
for s_,off,loff in [(12.5,6.8,0.0),(-7.5,-6.8,6.0)]:
    x,y=road_pos(s_,off); z=surface_z(x,y)
    pole_m=col_mat("tl pole",(0.15,0.15,0.17),0.6,0.4)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.07,depth=4.6,location=(x,y,z+2.3))
    bpy.context.object.data.materials.append(pole_m)
    box("tl head",(x,y,z+4.4),(0.34,0.34,1.05),pole_m)
    lamps={}
    for i,(nm,col) in enumerate([("red",(1,0.08,0.05)),("yellow",(1,0.75,0.1)),("green",(0.1,1,0.3))]):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.115,location=(x,y-0.19,z+4.72-i*0.32))
        o=bpy.context.object; m=emis_mat(f"tl {nm} {s_}",col); o.data.materials.append(m)
        lamps[nm]=m
    LIGHTS.append((lamps,loff))
for f in range(1,NF+1,2):
    t=(f-1)/FPS
    for lamps,loff in LIGHTS:
        st=light_state(t,loff)
        for nm,m in lamps.items():
            inp=m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
            inp.default_value=3.2 if nm==st else 0.12; inp.keyframe_insert("default_value",frame=f)

# --- traffic simulation: 8 cars, both lanes, IDM-lite following/braking
# lane +1: travel +DIR at off +2.6, light stop s=9.5 (offset 0)
# lane -1: travel -DIR at off -2.6, light stop s=-4.0 (offset 6), coord u=-s
cars=[]
for i,(lane,s0,v0,vt) in enumerate([(1,-34,8,8.5),(1,-20,7,8.0),(1,-6,6.5,7.5),(1,26,8,8.5),
                                     (-1,34,8,8.2),(-1,20,7.5,7.8),(-1,6,7,8.4),(-1,-24,8,8.0)]):
    cars.append(dict(lane=lane,u=s0*lane,v=v0,vt=vt,col=CARCOLS[i%len(CARCOLS)],brake=0.0))
STOP={1:(9.5,0.0),-1:(4.0,6.0)}  # stop u, light offset
states=[]
for f in range(NF):
    t=f/FPS
    for _ in range(4):
        dt=1/(FPS*4)
        for c in cars:
            a=1.6*(1-(c["v"]/c["vt"])**2)  # free accel toward target
            # leader same lane
            ahead=[o for o in cars if o is not c and o["lane"]==c["lane"] and o["u"]>c["u"]]
            if ahead:
                lead=min(ahead,key=lambda o:o["u"]); gap=lead["u"]-c["u"]-4.8
                if gap<11: a=min(a,(lead["v"]-c["v"])*0.9-(11-gap)*0.55)
            su,loff=STOP[c["lane"]]; st=light_state(t,loff)
            if st!="green" and c["u"]<su and su-c["u"]<16:
                a=min(a,-(c["v"]**2)/(2*max(0.6,su-c["u"]-0.5))-0.4)
            # brake for crossing pedestrian in this lane
            co=cross_off(t)
            if c["lane"]==1 and abs(co-2.6)<2.2 and 0<16-c["u"]<15:
                a=min(a,-(c["v"]**2)/(2*max(0.6,16-c["u"]-3.0))-0.5)
            if c["lane"]==-1 and abs(co+2.6)<2.2 and 0<(-16)-c["u"]<15:
                a=min(a,-(c["v"]**2)/(2*max(0.6,(-16)-c["u"]-3.0))-0.5)
            a=max(-4.5,min(2.2,a)); c["brake"]=1.0 if a<-0.7 else 0.0
            c["v"]=max(0.0,c["v"]+a*dt); c["u"]+=c["v"]*dt
    states.append([(c["lane"],c["u"],c["v"],c["brake"]) for c in cars])
mingap=1e9
for st_ in states:
    for lane in (1,-1):
        us=sorted(u for l,u,v,b in st_ if l==lane)
        for a_,b_ in zip(us,us[1:]): mingap=min(mingap,b_-a_-4.8)
print("TRAFFIC cars",len(cars),"min same-lane gap m",round(mingap,2),
      "speeds end",[round(v,1) for l,u,v,b in states[-1]])
# build car objects + keyframe
for ci,c in enumerate(cars):
    m=col_mat(f"live car{ci}",c["col"],0.3,0.3)
    tail=emis_mat(f"brake{ci}",(1,0.05,0.03)); head=emis_mat(f"head{ci}",(1,0.95,0.8))
    parts=[(box(f"live{ci} body",(0,0,-10),(1.9,4.8,0.75),m),0,0,0.58),
           (box(f"live{ci} cabin",(0,0,-10),(1.7,2.4,0.55),glass),0,-0.2,1.15),
           (box(f"live{ci} tail",(0,0,-10),(1.5,0.08,0.18),tail),0,-2.42,0.72),
           (box(f"live{ci} head",(0,0,-10),(1.5,0.08,0.16),head),0,2.42,0.68)]
    wheels=[]
    for dx,dy in [(0.85,1.6),(-0.85,1.6),(0.85,-1.6),(-0.85,-1.6)]:
        bpy.ops.mesh.primitive_cylinder_add(radius=0.34,depth=0.24,location=(0,0,-10),
            rotation=(0,math.radians(90),0))
        wo=bpy.context.object; wo.data.materials.append(tyre); wheels.append((wo,dx,dy))
    for f in range(1,NF+1):
        lane,u,v,brake=states[f-1][ci]
        s_=u*lane; off=2.6*lane; cx,cy=road_pos(s_,off); cz=surface_z(cx,cy)
        hd=(DIR[0]*lane,DIR[1]*lane); yaw=math.atan2(hd[0],hd[1])
        for o,ox,oy,oz in parts:
            o.location=(cx+ox*math.cos(yaw)+oy*math.sin(yaw),
                        cy-ox*math.sin(yaw)+oy*math.cos(yaw),cz+oz)
            o.rotation_euler=(0,0,-yaw)
            o.keyframe_insert("location",frame=f); o.keyframe_insert("rotation_euler",frame=f)
        for o,ox,oy in wheels:
            o.location=(cx+ox*math.cos(yaw)+oy*math.sin(yaw),
                        cy-ox*math.sin(yaw)+oy*math.cos(yaw),cz+0.34)
            o.rotation_euler=(u/0.34,math.radians(90),-yaw)
            o.keyframe_insert("location",frame=f); o.keyframe_insert("rotation_euler",frame=f)
        if f%2==1:
            inp=tail.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
            inp.default_value=3.5 if brake else 0.5; inp.keyframe_insert("default_value",frame=f)
            hin=head.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
            hin.default_value=0.8; hin.keyframe_insert("default_value",frame=f)

cam=bpy.data.objects.new("cam",bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera=cam
cam.data.clip_end=6000; cam.data.lens=30
def look(o,t): o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def pond_pos(t):
    if t<1.5: dist=0.0
    elif t<9.5:
        u=(t-1.5)/8; dist=9*(u*u*(3-2*u))
    else: dist=9.0
    return road_pos(dist,5.8)
def cam_off(t):
    pts=[(0,(7.0,-6.0,2.8)),(3,(7.8,-2.4,3.1)),(6,(8.6,1.2,3.8)),
         (9,(9.2,3.2,5.0)),(12,(10.5,-0.8,7.2))]
    for (t0,p0),(t1,p1) in zip(pts,pts[1:]):
        if t<=t1:
            u=(t-t0)/(t1-t0); u=u*u*(3-2*u)
            return tuple(p0[i]+(p1[i]-p0[i])*u for i in range(3))
    return pts[-1][1]
for f in range(1,NF+1):
    t=(f-1)/FPS; sc.frame_set(f)
    px,py=pond_pos(t); o=cam_off(t)
    cam.location=(px+o[0],py+o[1],surface_z(px,py)+o[2])
    # look between Pond and road centre so traffic+peds stay in frame
    rx,ry=road_pos(min(9.0,max(0.0,(t-1.5)/8*9)) if t>1.5 else 0,0)
    look(cam,(px*0.68+rx*0.32,py*0.68+ry*0.32,surface_z(px,py)+1.0))
    cam.keyframe_insert("location",frame=f); cam.keyframe_insert("rotation_euler",frame=f)

sc.frame_set(55); bpy.context.view_layer.update()
print("FIG Pond loc",tuple(round(v,2) for v in arm.location),"cam",tuple(round(v,2) for v in cam.location),flush=True)
for nm,a,bo,fn,h in ped_objs: print("FIG",nm,tuple(round(v,2) for v in a.location),flush=True)
if sc.frame_start==1: bpy.ops.wm.save_as_mainfile(filepath=W+"leonida_v4.blend")
bpy.ops.render.render(animation=True)
print("DONE")
