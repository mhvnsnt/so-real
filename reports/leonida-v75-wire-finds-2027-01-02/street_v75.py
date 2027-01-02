import bpy, os, math, random
from mathutils import Vector, Matrix
random.seed(74)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
sc=bpy.context.scene
W=os.path.expanduser('~/workspace/so-real/work-v50/work'); V74=os.path.expanduser('~/workspace/so-real/work-v74')
def mat_tex(name,path,tint=(1,1,1),rough=0.9):
    m=bpy.data.materials.new(name); m.use_nodes=True
    bs=m.node_tree.nodes['Principled BSDF']; bs.inputs['Roughness'].default_value=rough
    bs.inputs['Base Color'].default_value=(*tint,1)
    if path and os.path.exists(path):
        t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(path)
        m.node_tree.links.new(t.outputs['Color'],bs.inputs['Base Color'])
    return m
def mat_col(name,c,rough=0.85,emit=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; bs=m.node_tree.nodes['Principled BSDF']
    bs.inputs['Base Color'].default_value=(*c,1); bs.inputs['Roughness'].default_value=rough
    if emit: bs.inputs['Emission Color'].default_value=(*c,1); bs.inputs['Emission Strength'].default_value=emit
    return m
# world sky
w=bpy.data.worlds.new('sky'); sc.world=w; w.use_nodes=True
bg=w.node_tree.nodes['Background']; env=w.node_tree.nodes.new('ShaderNodeTexEnvironment'); env.image=bpy.data.images.load(W+'/sky/kloofendal_48d_partly_cloudy_puresky_2k.hdr')
w.node_tree.links.new(env.outputs['Color'],bg.inputs[0]); bg.inputs[1].default_value=1.05
sun=bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN')); sc.collection.objects.link(sun)
sun.rotation_euler=(math.radians(50),0,math.radians(35)); sun.data.energy=3.2
# road/sidewalk/curb painted, single planes
def plane(x,y,z,sx,sy,mat,name,rot=(0,0,0)):
    bpy.ops.mesh.primitive_plane_add(location=(x,y,z),rotation=rot); o=bpy.context.object; o.name=name; o.dimensions=(sx,sy,0)
    if mat: o.data.materials.append(mat)
    return o
def box(x,y,z,sx,sy,sz,mat,name):
    bpy.ops.mesh.primitive_cube_add(location=(x,y,z)); o=bpy.context.object; o.name=name; o.dimensions=(sx,sy,sz)
    if mat: o.data.materials.append(mat)
    return o
road=mat_tex('road painted PBR',V74+'/road_painted.jpg',rough=0.92)
plane(0,0,0,240,10.4,road,'road painted markings')
sw=mat_tex('sidewalk painted',V74+'/sidewalk_painted.jpg')
conc=mat_tex('curb concrete',W+'/assets/concrete_Diffuse.jpg',(0.7,0.7,0.7))
for side in (-1,1):
    plane(0,side*8.6,-0.01,240,6.8,sw,'sidewalk')
    box(0,side*5.32,0.02,240,0.28,0.16,conc,'single curb')
plane(0,0,-0.08,700,700,mat_tex('ground',W+'/assets/grass_Diffuse.jpg',(0.5,0.6,0.45)),'horizon ground')
# kit
before=set(bpy.data.objects)
bpy.ops.import_scene.gltf(filepath=W+'/assets/modular_urban_apartments_facade/modular_urban_apartments_facade_2k.gltf')
kit={}
for o in bpy.data.objects:
    if o not in before:
        o.hide_render=True
        if o.type=='MESH': kit[o.name.split('.')[0]]=o
print('kit',len(kit))
WALLS=['wall_window_centered_large_01','wall_window_centered_large_02','wall_window_centered_large_03','wall_window_centered_double_01','wall_window_centered_double_02','wall_window_centered_small_01']
DOORS=['wall_door_centered_large_01','wall_door_centered_small_01','wall_door_offset_small_01']
palette=[(1.0,0.82,0.66),(0.98,0.72,0.62),(0.72,0.88,0.80),(0.95,0.90,0.78),(0.78,0.82,0.95),(0.92,0.68,0.55),(0.85,0.85,0.82),(0.98,0.85,0.70)]
texswap=[None,None,W+'/tex2/brick_wall_006_diff.jpg',W+'/tex2/blue_plaster_weathered_diff.jpg',W+'/tex3/plastered_wall_04_Diffuse.jpg',W+'/tex3/concrete_wall_008_Diffuse.jpg',None,None]
base=[m for m in bpy.data.materials if 'plaster' in m.name][0]
variants=[]
for i,tint in enumerate(palette):
    m=base.copy(); m.name=f'facade variant {i}'
    for n in m.node_tree.nodes:
        if n.type=='BSDF_PRINCIPLED': n.inputs['Base Color'].default_value=(*tint,1)
        if n.type=='TEX_IMAGE' and 'diff' in n.image.name.lower() and texswap[i]:
            n.image=bpy.data.images.load(texswap[i])
    variants.append(m)
def place(name,cx,cy,outward,zb,variant):
    src=kit.get(name)
    if not src: return 0
    bb=[Vector(c) for c in src.bound_box]
    mn=Vector((min(c[i] for c in bb) for i in range(3))); mx=Vector((max(c[i] for c in bb) for i in range(3)))
    c=Vector(((mn.x+mx.x)/2,(mn.y+mx.y)/2,mn.z))
    Z=Vector((0,0,1)); X=Z.cross(outward).normalized(); Y=-outward
    R=Matrix((X,Y,Z)).transposed()
    o=src.copy(); o.data=src.data; o.hide_render=False; o.parent=None
    o.matrix_world=Matrix.Translation(Vector((cx,cy,zb))-R@c)@R.to_4x4()
    for slot in o.material_slots:
        if slot.material and 'plaster' in slot.material.name:
            slot.link='OBJECT'; slot.material=variant
    sc.collection.objects.link(o); return 1
mods=0; buildings=0
store=mat_col('storefront glass',(0.05,0.12,0.16),0.15)
awn=[mat_tex('awning '+n,V74+f'/awning_{n}.jpg') for n in ('teal','coral','navy')]
for side in (-1,1):
    for bi,s0 in enumerate(range(-42,49,14)):
        floors=3+(bi+ (1 if side>0 else 0))%3; variant=variants[(bi*2+(0 if side<0 else 1))%8]
        face_y=side*12.6; back_y=side*24.6
        for bay in range(4):
            x=s0-4.5+bay*3
            for (y,out,isfront) in [(face_y,Vector((0,-side,0)),True),(back_y,Vector((0,side,0)),False)]:
                mods+=place('base_standard_01',x,y,out,0,variant)
                mods+=place('dado_standard_standard_01',x,y,out,0.75,variant)
                for f in range(floors):
                    nm=random.choice(DOORS) if (f==0 and isfront and bay in (1,2)) else random.choice(WALLS)
                    mods+=place(nm,x,y,out,f*3,variant)
                    mods+=place(nm.replace('wall_','',1),x,y,out,f*3,variant)
                mods+=place('cornice_standard_standard_01',x,y,out,floors*3,variant)
                mods+=place('crown_standard_standard_01',x,y,out,floors*3+0.2,variant)
        for sx in (-6,6):
            for k in range(4):
                y=side*(12.6+1.5+k*3)
                for f in range(floors):
                    nm=random.choice(WALLS)
                    mods+=place(nm,s0+sx,y,Vector((1 if sx>0 else -1,0,0)),f*3,variant)
                    mods+=place(nm.replace('wall_','',1),s0+sx,y,Vector((1 if sx>0 else -1,0,0)),f*3,variant)
        box(s0,side*18.6,floors*1.5,11.5,11.5,floors*3,mat_tex('core',W+'/tex3/concrete_wall_008_Diffuse.jpg',(0.6,0.6,0.6)),'core')
        box(s0,side*18.6,floors*3+0.1,12.5,12.5,0.2,mat_tex('roof',W+'/assets/gravel_Diffuse.jpg',(0.5,0.5,0.5)),'roof')
        # storefront glass + awning, door bays left open at centre
        for ds in (-4.5,4.5): box(s0+ds,side*12.45,1.6,2.7,0.12,3.0,store,'storefront glass')
        a=plane(s0,side*11.55,3.35,11.5,2.0,awn[bi%3],'awning',(math.radians(28 if side>0 else -28),0,0))
        buildings+=1
print(f'V74STREET buildings={buildings} modules={mods} variants=8 storefronts={buildings} awnings={buildings}')
# neon blades readable
for text,x,side,z,col in [('HOTEL MAR',-14,-1,6,(1,.2,.6)),('CLUB VIXEN',14,1,7,(.2,.9,1)),('CAFE SOL',0,-1,5,(1,.6,.1)),('BAR AZUL',-28,1,5.5,(.25,.45,1))]:
    for sgn in (1,-1):
        cu=bpy.data.curves.new(text,'FONT'); cu.body=text; cu.size=0.55; cu.extrude=0.06; cu.align_x='CENTER'; cu.align_y='CENTER'
        o=bpy.data.objects.new(text,cu); sc.collection.objects.link(o)
        o.location=(x+sgn*0.09,side*11.9,z); o.rotation_euler=(math.radians(90),0,math.radians(90 if sgn>0 else -90))
        cu.materials.append(mat_col('neon '+text,col,0.35,4))
    box(x,side*11.9,z,0.07,len(text)*0.40+0.4,0.95,mat_col('backing',(0.05,0.05,0.06)),'neon backing')

for path,loc,yaw in [(os.path.expanduser('~/workspace/so-real/work-v60/work/CarConcept.glb'),(-6,-2.4,0),1.5708),(os.path.expanduser('~/workspace/so-real/work-v60/work/CarConcept.glb'),(10,2.4,0),-1.5708)]:
    before=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=path)
    new=[o for o in bpy.data.objects if o not in before]
    for r in [o for o in new if o.parent is None]:
        r.location=(r.location.x+loc[0],r.location.y+loc[1],r.location.z+loc[2]); r.matrix_world=Matrix.Translation(Vector(loc))@Matrix.Rotation(yaw,4,'Z')@Matrix.Translation(Vector((-loc[0],-loc[1],-loc[2])))@r.matrix_world
    print('V75 IMPORT car',len(new))

cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera=cam
cam.data.lens=28
sc.render.engine='CYCLES'; sc.cycles.samples=8; sc.cycles.use_denoising=True; sc.cycles.max_bounces=4
sc.render.resolution_x=1280; sc.render.resolution_y=720
for name,loc,tgt in [v for v in [('downstreet',(-34,0,7),(10,0,5)),('storefront',(-18,1,2.6),(2,-12.6,3.2)),('reverse',(34,0,7),(-16,0,5))] if v[0]=='downstreet']:
    cam.location=loc; d=(Vector(tgt)-Vector(loc)).normalized()
    cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    sc.render.filepath=f'/tmp/sr75/v75-{name}.png'; bpy.ops.render.render(write_still=True)
    print('V74 RENDER',name)
print('V74 DONE')
