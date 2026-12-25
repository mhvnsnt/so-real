import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath="/home/hatch/workspace/3d-show-ep1/models/megami-final-combine-v2.glb")
for o in bpy.data.objects:
    print("OBJ",o.name,o.type)
    if o.type=='MESH' and o.data.shape_keys:
        for kb in reversed(o.data.shape_keys.key_blocks): o.shape_key_remove(kb)
bpy.ops.export_scene.gltf(filepath="/home/hatch/workspace/3d-show-ep1/models/megami-capture.glb",export_format='GLB',export_apply=False,export_morph=False,export_animations=False,export_image_format='JPEG',export_image_quality=82)
print("PRUNE DONE")
