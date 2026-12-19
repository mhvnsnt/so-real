import bpy,math,os,sys
from mathutils import Vector
who=sys.argv[sys.argv.index('--')+1]
bpy.ops.wm.read_factory_settings(use_empty=True)
def imp(p):
    b=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.expanduser(p))
    return [o.name for o in bpy.data.objects if o not in b]
if who=='kir': names=imp('~/workspace/kiriko-textured-dec19/Kiriko-textured.glb')
else:
    names=imp('~/workspace/3d-show-ep1/models/Adri-served.glb')+imp('~/workspace/3d-show-casting/adri-outfits-fix/work/adri-dress-set.glb')+imp('~/workspace/3d-show-casting/adri-outfits-fix/work/adri-hair1.glb')
for o in list(bpy.data.objects):
    if o.type=='EMPTY' or o.name.startswith('Icosphere'): bpy.data.objects.remove(o,do_unlink=True)
objs=[bpy.data.objects[n] for n in names if n in bpy.data.objects]
for m in objs:
    if m.type=='MESH' and m.name.startswith('Bottom'): m.hide_render=True
roots=[(o,o.location.copy()) for o in objs if o.parent is None]
for o in bpy.data.objects:
    if o.animation_data:
        o.animation_data.action=None
        for tr in list(o.animation_data.nla_tracks): o.animation_data.nla_tracks.remove(tr)
s=bpy.context.scene; s.render.engine='BLENDER_WORKBENCH'
s.display.shading.light='STUDIO'; s.display.shading.color_type='TEXTURE'
s.render.resolution_x=320; s.render.resolution_y=426
s.world=bpy.data.worlds.new('W'); s.world.color=(0.10,0.11,0.14)
bpy.ops.mesh.primitive_plane_add(size=8,location=(0,0,0))
cam=bpy.data.cameras.new('C'); cam.lens=50; co=bpy.data.objects.new('C',cam); s.collection.objects.link(co); s.camera=co
co.location=(0,-4.2,1.15); co.rotation_euler=(Vector((0,0,0.92))-co.location).to_track_quat('-Z','Y').to_euler()
os.makedirs(f'/home/hatch/workspace/kiriko-textured-dec19/frames-{who}',exist_ok=True)
for f in range(36):
    t=f/6
    for o,base in roots:
        if who=='kir': o.location=base+Vector((0,0,0.012*math.sin(t*2.2))); o.rotation_euler.z=0.03*math.sin(t*1.1)
        else: o.location=base+Vector((0,0,0.02*abs(math.sin(t*3.4)))); o.rotation_euler.z=0.04*math.sin(t*1.7+1)
    s.render.filepath=f'/home/hatch/workspace/kiriko-textured-dec19/frames-{who}/f_{f:03d}.png'
    bpy.ops.render.render(write_still=True)
print('DONE',who)
