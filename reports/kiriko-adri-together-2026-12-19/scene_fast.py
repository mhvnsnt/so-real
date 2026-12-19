import bpy, math, os, sys
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
def imp(p):
    b=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.expanduser(p))
    return [o for o in bpy.data.objects if o not in b]
kir=imp('~/workspace/kiriko-adri-together-dec19/work/Kiriko-textured.glb')
adri=imp('~/workspace/3d-show-ep1/models/Adri-served.glb')
dress=imp('~/workspace/3d-show-casting/adri-outfits-fix/work/adri-dress-set.glb')
hair=imp('~/workspace/3d-show-casting/adri-outfits-fix/work/adri-hair1.glb')
print('COUNTS', len(kir), len(adri), len(dress), len(hair))
for tag,lst in [('kir',kir),('adri',adri),('dress',dress),('hair',hair)]:
    for o in lst: print(tag, o.type, o.name, 'parent=', o.parent.name if o.parent else None)
# strip shape keys (all at 0) to save RAM; geometry/textures untouched
for o in bpy.data.objects:
    if o.type=='MESH' and o.data.shape_keys:
        o.shape_key_clear()
    if o.animation_data:
        o.animation_data.action=None
        for tr in list(o.animation_data.nla_tracks): o.animation_data.nla_tracks.remove(tr)
for m in dress:
    print('DRESSPIECE', m.type, m.name)
roots={}
for tag,objs,x,yaw in [('kir',kir,-0.55,0.18),('adri',adri+dress+hair,0.55,-0.18)]:
    rs=[o for o in objs if o.parent is None]
    for o in rs:
        o.location.x+=x; o.rotation_euler.z+=yaw
    roots[tag]=[(o,o.location.copy(),o.rotation_euler.z) for o in rs]
s=bpy.context.scene; s.render.engine='BLENDER_WORKBENCH'
s.display.shading.light='STUDIO'; s.display.shading.color_type='TEXTURE'; s.display.shading.show_cavity=True
s.render.resolution_x=512; s.render.resolution_y=320; s.render.fps=12
s.world=bpy.data.worlds.new('W'); s.world.color=(0.10,0.11,0.14)
bpy.ops.mesh.primitive_plane_add(size=10,location=(0,0,0))
floor=bpy.context.object
mat=bpy.data.materials.new('floor'); mat.diffuse_color=(0.16,0.15,0.20,1); floor.data.materials.append(mat)
cam=bpy.data.cameras.new('C'); cam.lens=50; co=bpy.data.objects.new('C',cam); s.collection.objects.link(co); s.camera=co
for o in bpy.data.objects:
    if o.type=='MESH' and len(o.data.vertices)>30000:
        bpy.context.view_layer.objects.active=o
        mod=o.modifiers.new('dec','DECIMATE'); mod.ratio=0.3
        bpy.ops.object.modifier_apply(modifier=mod.name)
out='/home/hatch/workspace/kiriko-adri-together-dec19'
mode=sys.argv[sys.argv.index('--')+1] if '--' in sys.argv else 'still'
frames=[0] if mode=='still' else range(36)
os.makedirs(out+'/frames',exist_ok=True)
for f in frames:
    t=f/12
    for o,base,yaw in roots['kir']:
        o.location=base+Vector((0,0,0.014*math.sin(t*2.4))); o.rotation_euler.z=yaw+0.05*math.sin(t*1.3)
    for o,base,yaw in roots['adri']:
        o.location=base+Vector((0,0,0.020*abs(math.sin(t*3.6)))); o.rotation_euler.z=yaw+0.06*math.sin(t*1.9+1)
    d=4.6-0.7*math.sin(min(t/4,1)*math.pi/2)
    co.location=(0.30*math.sin(t*0.6),-d,1.30)
    co.rotation_euler=(Vector((0,0,0.92))-co.location).to_track_quat('-Z','Y').to_euler()
    s.render.filepath=f'{out}/frames/f_{f:03d}.png' if mode!='still' else f'{out}/still.png'
    bpy.ops.render.render(write_still=True)
    print('FRAME',f)
print('DONE')
