import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
for p in ["/home/hatch/workspace/3d-show-ep1/models/Adri-served.glb","/home/hatch/workspace/3d-show-ep1/models/adri-dressed.glb","/home/hatch/workspace/3d-show-ep1/models/adri-dress.glb"]:
 bpy.ops.import_scene.gltf(filepath=p)
rig=bpy.data.objects["Adri Rig"]
for o in list(bpy.data.objects):
 if o.name in ("Icosphere","Lights and Camera","Plane"): bpy.data.objects.remove(o,do_unlink=True)
# bone names present
bones=[b.name for b in rig.data.bones]
print("BONES sample",[b for b in bones if any(k in b.lower() for k in ("head","neck","chest","spine","hip","thigh","shoulder","upper_arm"))][:40])
def assign(obj,weights_fn):
 # weights_fn(z)->list[(bone,w)]
 groups={}
 for v in obj.data.vertices:
  for bone,w in weights_fn(v.co.z):
   if bone not in groups:
    groups[bone]=obj.vertex_groups.get(bone) or obj.vertex_groups.new(name=bone)
   groups[bone].add([v.index],w,'REPLACE')
 arm=obj.modifiers.new("Armature","ARMATURE");arm.object=rig;obj.parent=rig
 print("ASSIGNED",obj.name)
assign(bpy.data.objects["Hair 1"],lambda z:[("head",1.0)])
assign(bpy.data.objects["Eyelashes"],lambda z:[("head",1.0)])
assign(bpy.data.objects["Necklace"],lambda z:[("neck",0.5),("chest",0.5)])
assign(bpy.data.objects["Bottom"],lambda z:[("hips",1.0)])
def dress_w(z):
 if z>1.35:return [("chest",1.0)]
 if z>1.1:return [("spine_fk.002",1.0)] if "spine_fk.002" in bones else [("chest",0.5),("hips",0.5)]
 return [("hips",1.0)]
assign(bpy.data.objects["Dress"],dress_w)
bpy.ops.export_scene.gltf(filepath="/tmp/alive2/adri-complete.glb",export_format='GLB',export_animations=True,export_apply=False)
print("EXPORTED")
