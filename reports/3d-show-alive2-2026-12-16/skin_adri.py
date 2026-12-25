import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
for p in ["/home/hatch/workspace/3d-show-ep1/models/Adri-served.glb","/home/hatch/workspace/3d-show-ep1/models/adri-dressed.glb","/home/hatch/workspace/3d-show-ep1/models/adri-dress.glb"]:
 bpy.ops.import_scene.gltf(filepath=p)
body=bpy.data.objects["Adri Mesh"]; rig=bpy.data.objects["Adri Rig"]
for o in list(bpy.data.objects):
 if o.name in ("Icosphere","Lights and Camera","Plane"): bpy.data.objects.remove(o,do_unlink=True)
for name in ["Hair 1","Necklace","Eyelashes","Bottom","Dress"]:
 o=bpy.data.objects[name]
 # copy vertex groups from body
 for vg in body.vertex_groups:
  if vg.name not in o.vertex_groups: o.vertex_groups.new(name=vg.name)
 mod=o.modifiers.new("DT","DATA_TRANSFER"); mod.object=body; mod.use_vert_data=True; mod.data_types_verts={'VGROUP_WEIGHTS'}; mod.vert_mapping='POLYINTERP_NEAREST'
 bpy.context.view_layer.objects.active=o; o.select_set(True)
 bpy.ops.object.modifier_apply(modifier=mod.name)
 o.select_set(False)
 arm=o.modifiers.new("Armature","ARMATURE"); arm.object=rig; o.parent=rig
 print("SKINNED",name,len(o.data.vertices))
bpy.ops.export_scene.gltf(filepath="/tmp/alive2/adri-complete.glb",export_format='GLB',export_animations=True,export_apply=False)
print("EXPORTED")
