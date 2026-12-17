import bpy, json, math, random, sys
import numpy as np
from mathutils import Vector
W="/home/hatch/workspace/so-real-leonida-v2/work/"
OLD="/home/hatch/workspace/so-real-leonida/work/"
d=np.load(OLD+"leonida.npz"); lines=json.load(open(OLD+"lines.json"))
CX,CY=-1042.0,-890.0   # Vice City road point, world metres
random.seed(11)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.unit_settings.system='METRIC'; sc.unit_settings.scale_length=1.0  # 1 unit = 1 m
sc.render.engine='BLENDER_EEVEE'; sc.eevee.taa_render_samples=2; sc.eevee.use_soft_shadows=True
sc.render.resolution_x=960; sc.render.resolution_y=540; sc.render.fps=12
sc.render.image_settings.file_format='PNG'; sc.render.filepath=W+"frames/f_"
sc.frame_start=int(sys.argv[sys.argv.index('--')+1]) if '--' in sys.argv else 1
sc.frame_end=int(sys.argv[sys.argv.index('--')+2]) if '--' in sys.argv else 96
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
mask=(np.abs(d["bx"]-CX)<520)&(np.abs(d["by"]-CY)<520)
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
for extra,mat,zoff,nm in [(7,CONC,0.04,"sidewalks"),(0,ASPH,0.09,"roads asphalt")]:
    verts=[];faces=[];uvs=[]
    for kind,ls in lines["roads"]:
        if kind>3: continue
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
for i,(x,y,z) in enumerate(roadpts[:14]):
    rz=random.uniform(0,6.28); m=col_mat(f"car{i}",CARCOLS[i%len(CARCOLS)],0.35,0.3)
    box(f"car body 4.8m", (x,y,z+0.55),(4.8,1.9,0.75),m,rz)
    box(f"car cabin",(x-math.sin(rz)*0,y,z+1.12),(2.4,1.7,0.55),glass,rz)
    for dx,dy in [(1.6,0.85),(1.6,-0.85),(-1.6,0.85),(-1.6,-0.85)]:
        wx=x+dx*math.cos(rz)-dy*math.sin(rz); wy=y+dx*math.sin(rz)+dy*math.cos(rz)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.34,depth=0.24,location=(wx,wy,z+0.34),
            rotation=(math.radians(90),0,rz)); bpy.context.object.data.materials.append(tyre)
trunkm=col_mat("palm trunk",(0.45,0.35,0.25),0.95); leafm=col_mat("palm leaf",(0.1,0.55,0.2),0.9)
for i,(x,y,z) in enumerate(roadpts[20:44]):
    x+=random.uniform(-9,9); y+=random.uniform(-9,9)
    bpy.ops.mesh.primitive_cone_add(radius1=0.16,radius2=0.09,depth=7.0,location=(x,y,z+3.5))
    bpy.context.object.data.materials.append(trunkm)
    for k in range(7):
        a=k/7*6.28
        bpy.ops.mesh.primitive_cone_add(radius1=0.02,radius2=0.28,depth=2.6,
          location=(x+math.cos(a)*1.1,y+math.sin(a)*1.1,z+7.15),
          rotation=(math.radians(105),0,-a+math.radians(90)))
        bpy.context.object.data.materials.append(leafm)
lampm=col_mat("lamp post",(0.25,0.27,0.3),0.6,0.5)
for x,y,z in roadpts[50:66]:
    bpy.ops.mesh.primitive_cylinder_add(radius=0.07,depth=6.0,location=(x+8,y,z+3))
    bpy.context.object.data.materials.append(lampm)
    box("lamp head",(x+8,y,z+6.05),(0.9,0.25,0.12),lampm)

# ---- Pond, true scale: GLB sole->hair 4.312 units = 1.75 m
before=set(bpy.data.objects)
bpy.ops.import_scene.gltf(filepath="/home/hatch/workspace/3d-show-casting/pond-bikini-topfix/work/pond-bikini-topfix-bob.glb")
new=[o for o in sc.objects if o not in before]
for o in new:
    if o.name=="Icosphere": bpy.data.objects.remove(o,do_unlink=True)
arm=bpy.data.objects["tsuyu rig"]
S=1.75/4.312
arm.scale=(S,S,S)
# feet: sole at z=-0.187 units -> lift 0.187*S ; stand on road z=2.1
arm.location=(0,0,2.1+0.187*S); arm.rotation_euler=(0,0,math.radians(200))
print("Pond scale",S,"height m",4.312*S)
# pose arms down + slight sway keys
bpy.context.view_layer.objects.active=arm
for side,sign in [("L",1),("R",-1)]:
    pb=arm.pose.bones.get(f"upper_arm.{side}")
    if pb:
        pb.rotation_mode='XYZ'; pb.rotation_euler=(math.radians(-66),0,0)
    fb=arm.pose.bones.get(f"forearm.{side}")
    if fb:
        fb.rotation_mode='XYZ'; fb.rotation_euler=(math.radians(-14),0,0)
for f in range(1,97,8):
    sc.frame_set(f)
    arm.rotation_euler=(0,0,math.radians(200+math.sin(f/96*6.28)*14))
    arm.location=(0,0,2.1+0.187*S+abs(math.sin(f/12*3.14))*0.015)
    arm.keyframe_insert("rotation_euler",frame=f); arm.keyframe_insert("location",frame=f)
# height ruler pole beside Pond: marks Lucia 1.60 / Pond 1.75 / Jason 1.85
box("ruler pole",(1.1,0.4,2.1+1.0),(0.05,0.05,2.0),col_mat("ruler",(1,1,1),0.5))
for h,c in [(1.60,(1,0.2,0.5)),(1.75,(0.1,0.9,0.4)),(1.85,(0.2,0.4,1))]:
    box(f"ruler {h}m",(1.1,0.4,2.1+h),(0.45,0.06,0.035),col_mat(f"mark{h}",c,0.5))

cam=bpy.data.objects.new("cam",bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera=cam
cam.data.clip_end=6000; cam.data.lens=32
def look(o,t): o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
# aerial true-scale descent 1-36, street orbit 37-96
keys=[(1,(700,-900,650),(0,0,0)),(18,(260,-380,240),(0,0,10)),(36,(60,-110,55),(0,0,8)),
      (48,(3.4,-4.2,3.4),(0,0,3.0)),(66,(-3.8,-3.4,3.0),(0,0,3.0)),
      (82,(-4.2,2.6,3.6),(0,0,3.0)),(96,(3.2,3.8,4.0),(0,0,3.1))]
for f,pos,tgt in keys:
    sc.frame_set(f); cam.location=pos; look(cam,tgt)
    cam.keyframe_insert("location",frame=f); cam.keyframe_insert("rotation_euler",frame=f)
bpy.ops.wm.save_as_mainfile(filepath=W+"leonida_v2.blend")
bpy.ops.render.render(animation=True)
print("DONE")
