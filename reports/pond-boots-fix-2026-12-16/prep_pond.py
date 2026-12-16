import bpy, bmesh
keep={"tsuyu","Hair","boots","tsuyu rig"}
for o in list(bpy.data.objects):
    if o.name not in keep:
        bpy.data.objects.remove(o, do_unlink=True)
body=bpy.data.objects["tsuyu"]
print("before verts",len(body.data.vertices),"keys",len(body.data.shape_keys.key_blocks) if body.data.shape_keys else 0)
# remove all mask modifiers (suit hide etc) - Bootshide baked by deleting its faces
for m in list(body.modifiers):
    if m.type=='MASK':
        body.modifiers.remove(m)
gi=body.vertex_groups["Bootshide"].index
bm=bmesh.new(); bm.from_mesh(body.data)
bm.verts.ensure_lookup_table()
# deform layer for vertex groups
dl=bm.verts.layers.deform.active
def w(v):
    return v[dl].get(gi,0.0) if dl else 0.0
faces=[f for f in bm.faces if all(w(v)>0.5 for v in f.verts)]
print("deleting Bootshide faces",len(faces),"of",len(bm.faces))
bmesh.ops.delete(bm, geom=faces, context='FACES_ONLY')
# delete now-loose verts that were bootshide
loose=[v for v in bm.verts if not v.link_faces]
print("deleting loose verts",len(loose))
bmesh.ops.delete(bm, geom=loose, context='VERTS')
bm.to_mesh(body.data); bm.free()
print("after verts",len(body.data.vertices),"keys",len(body.data.shape_keys.key_blocks) if body.data.shape_keys else 0)
pts=[body.matrix_world@v.co for v in body.data.vertices]
print("body z min",min(p.z for p in pts))
bpy.ops.wm.save_as_mainfile(filepath="/home/hatch/workspace/3d-show-casting/pond-boots-fix/work/pond-bare-bootsfixed.blend")
