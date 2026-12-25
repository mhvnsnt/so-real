import bpy, os
for o in bpy.data.objects:
    if o.type=='MESH' and not o.name.startswith(('WGT','GZM')):
        print("OBJ",o.name,"hide_render",o.hide_render,"verts",len(o.data.vertices),"keys",len(o.data.shape_keys.key_blocks) if o.data.shape_keys else 0)
keep={'Eyelashes','Hair 1','Top','Bottom','Necklace'}
for o in bpy.data.objects:
    if o.name in keep and o.name not in bpy.context.scene.collection.objects:
        try: bpy.context.scene.collection.objects.link(o)
        except Exception as e: print("link",o.name,e)
# choose Hair 1 only if both exist (avoid double hair)
names={o.name for o in bpy.data.objects}
if 'Hair 1' in names and 'Hair 2' in names: keep.discard('Hair 2')
for o in bpy.data.objects:
    o.select_set(o.name in keep or o.type=='ARMATURE' and o.name=='rig')
    if o.name in keep: o.hide_render=False; o.hide_viewport=False
for o in bpy.data.objects:
    if o.name in keep and o.data.shape_keys:
        for kb in reversed(o.data.shape_keys.key_blocks): o.shape_key_remove(kb)
print("EXPORTING",sorted(keep & names))
bpy.ops.export_scene.gltf(filepath="/home/hatch/workspace/3d-show-ep1/models/adri-dressed.glb",export_format='GLB',use_selection=True,export_apply=False,export_morph=False,export_animations=False,export_image_format='AUTO')
print("ADRI EXPORT DONE")
