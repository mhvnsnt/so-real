import bpy, numpy as np
bpy.ops.wm.open_mainfile(filepath='/home/hatch/workspace/3d-show-casting/pond-bikini-topfix/work/pond-bikini-topfix-bob.blend')
print("OBJS",[(o.name,o.type,len(o.data.vertices) if hasattr(o.data,'vertices') else 0) for o in bpy.data.objects])
rig=bpy.data.objects.get('tsuyu rig')
if rig:
 for b in rig.data.bones:
  print("BONE",b.name,[round(x,3) for x in b.head_local],[round(x,3) for x in b.tail_local],"parent",b.parent.name if b.parent else None)
body=bpy.data.objects['tsuyu']
print("VGROUPS",[g.name for g in body.vertex_groups])
a=np.empty(len(body.data.vertices)*3);body.data.vertices.foreach_get('co',a);a=a.reshape(-1,3)
print("BODY bbox min",a.min(0),"max",a.max(0))
for nm in bpy.data.objects:
 if hasattr(nm.data,'vertices') and len(nm.data.vertices):
  v=np.empty(len(nm.data.vertices)*3);nm.data.vertices.foreach_get('co',v);v=v.reshape(-1,3)
  print("BBOX",nm.name,v.min(0).round(3),v.max(0).round(3))
