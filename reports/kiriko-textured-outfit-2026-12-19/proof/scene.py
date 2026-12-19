import bpy,math,os
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
def imp(p):
    b=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.expanduser(p))
    return [o for o in bpy.data.objects if o not in b]
kir=imp('~/workspace/kiriko-textured-dec19/Kiriko-textured.glb')
adri=imp('~/workspace/3d-show-ep1/models/Adri-served.glb')
dress=imp('~/workspace/3d-show-casting/adri-outfits-fix/work/adri-dress-set.glb')
hair=imp('~/workspace/3d-show-casting/adri-outfits-fix/work/adri-hair1.glb')
_names=[[o.name for o in lst] for lst in (kir,adri,dress,hair)]
for o in list(bpy.data.objects):
    if o.type=='EMPTY' or o.name.startswith('Icosphere'): bpy.data.objects.remove(o,do_unlink=True)
kir,adri,dress,hair=[[bpy.data.objects[n] for n in names if n in bpy.data.objects] for names in _names]
for m in dress:
    if m.type=='MESH' and m.name.startswith('Bottom'): m.hide_render=True
roots={}
for tag,objs,x in [('kir',kir,-0.55),('adri',adri+dress+hair,0.55)]:
    rs=[o for o in objs if o.parent is None and o.name in bpy.data.objects]
    for o in rs: o.location.x+=x
    roots[tag]=[(o,o.location.copy()) for o in rs]
for o in bpy.data.objects:
    if o.animation_data:
        o.animation_data.action=None
        for tr in list(o.animation_data.nla_tracks): o.animation_data.nla_tracks.remove(tr)
s=bpy.context.scene; s.render.engine='BLENDER_WORKBENCH'
s.display.shading.light='STUDIO'; s.display.shading.color_type='TEXTURE'; s.display.shading.show_cavity=False
s.render.resolution_x=512; s.render.resolution_y=341; s.render.fps=12
s.world=bpy.data.worlds.new('W'); s.world.color=(0.10,0.11,0.14)
# floor
bpy.ops.mesh.primitive_plane_add(size=8,location=(0,0,0))
cam=bpy.data.cameras.new('C'); cam.lens=50; co=bpy.data.objects.new('C',cam); s.collection.objects.link(co); s.camera=co
for o in bpy.data.objects:
    if o.type=='MESH' and len(o.data.vertices)>40000:
        bpy.context.view_layer.objects.active=o
        mod=o.modifiers.new('dec','DECIMATE'); mod.ratio=0.25
        bpy.ops.object.modifier_apply(modifier=mod.name)
os.makedirs('/home/hatch/workspace/kiriko-textured-dec19/frames',exist_ok=True)
for f in range(36):
    t=f/6
    for o,base in roots['kir']:
        o.location=base+Vector((0,0,0.012*math.sin(t*2.2))); o.rotation_euler.z=0.03*math.sin(t*1.1)
    for o,base in roots['adri']:
        o.location=base+Vector((0,0,0.02*abs(math.sin(t*3.4)))); o.rotation_euler.z=0.04*math.sin(t*1.7+1)
    d=4.5-0.5*math.sin(min(t/6,1)*math.pi/2)
    co.location=(0.25*math.sin(t*0.5),-d,1.25)
    co.rotation_euler=(Vector((0,0,0.95))-co.location).to_track_quat('-Z','Y').to_euler()
    s.render.filepath=f'/home/hatch/workspace/kiriko-textured-dec19/frames/f_{f:03d}.png'
    bpy.ops.render.render(write_still=True)
    if f in (0,18,35):
        s.render.filepath=f'/home/hatch/workspace/kiriko-textured-dec19/still-{f}.png'; bpy.ops.render.render(write_still=True)
print('DONE')
