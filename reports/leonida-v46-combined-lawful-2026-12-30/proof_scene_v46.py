import bpy,os,math,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from v43_actual_buildings import build
bpy.ops.wm.read_factory_settings(use_empty=True)
build()
def mat(n,c,rough=0.9,emit=None):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=rough
    if emit: b.inputs['Emission Color'].default_value=(*emit,1); b.inputs['Emission Strength'].default_value=3
    return m
def plane(n,loc,scale,m):
    bpy.ops.mesh.primitive_plane_add(location=loc); o=bpy.context.object; o.name=n; o.scale=scale; o.data.materials.append(m); return o
plane('ground',(0,0,-0.02),(90,60,1),mat('ground',(0.16,0.17,0.15)))
plane('road',(0,0,0),(90,5.5,1),mat('asphalt',(0.05,0.05,0.06),0.6))
for x in range(-60,61,6): plane('lane',(x,0,0.01),(1.4,0.12,1),mat('paint',(0.9,0.8,0.3)))
# real car (Fringe/Khronos)
car=os.path.expanduser('~/workspace/so-real/work-v33/assets/CarConcept.glb')
if os.path.exists(car):
    bpy.ops.import_scene.gltf(filepath=car)
    for o in bpy.data.objects:
        if o.name not in ('ground','road') and not o.get('actual_mesh') and o.type=='MESH' and o.parent is None:
            o.location=(2,-2.5,0); o.rotation_euler=(0,0,math.radians(90))
# neon signs (owner districts reskin)
def sign(text,loc,color,rz=0):
    bpy.ops.object.text_add(location=loc,rotation=(math.radians(90),0,rz))
    o=bpy.context.object; o.data.body=text; o.data.size=1.1; o.data.align_x='CENTER'; o.data.extrude=0.06
    o.data.materials.append(mat(text,color,0.4,color)); return o
sign('HOTEL MAR',(-8,-9.6,8),(1,0.2,0.6),math.pi)
sign('CLUB VIXEN',(8,9.6,12),(0.2,0.9,1))
sign('CAFE SOL',(4,-9.6,6),(1,0.6,0.1),math.pi)
sign('BAR AZUL',(-16,9.6,7),(0.2,0.4,1))
# trees actual
tree=os.path.expanduser('~/workspace/so-real/work-v24/assets/tree/island_tree_01_2k.gltf')
if os.path.exists(tree):
    for x in (-30,-15,15,30):
        before=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=tree)
        for o in bpy.data.objects:
            if o not in before and o.parent is None: o.location=(x,-7 if x%2 else 7,0)
sun=bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN')); bpy.context.collection.objects.link(sun)
sun.rotation_euler=(math.radians(55),0,math.radians(35)); sun.data.energy=4
w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True
w.node_tree.nodes['Background'].inputs[0].default_value=(0.35,0.55,0.85,1); w.node_tree.nodes['Background'].inputs[1].default_value=0.7
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=8; sc.cycles.use_denoising=True
sc.render.resolution_x=960; sc.render.resolution_y=540
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); bpy.context.collection.objects.link(cam); sc.camera=cam
cam.data.lens=28
shots=[((-42,-2,3),(20,0,7),'proof-a-street.png'),((-16,-20,16),(10,8,6),'proof-b-oblique.png'),((-4,-24,3),(8,12,9),'proof-c-vixen.png')]
out=os.path.dirname(os.path.abspath(__file__))
for loc,tgt,name in shots:
    cam.location=loc
    d=[t-l for t,l in zip(tgt,loc)]; cam.rotation_euler=(math.atan2(math.hypot(d[0],d[1]),d[2]),0,math.atan2(d[1],d[0])+math.pi/2)
    # fix with track
    import mathutils
    cam.rotation_euler=mathutils.Vector(d).to_track_quat('-Z','Y').to_euler()
    sc.render.filepath=os.path.join(out,name); bpy.ops.render.render(write_still=True)
    print('RENDERED',name)
