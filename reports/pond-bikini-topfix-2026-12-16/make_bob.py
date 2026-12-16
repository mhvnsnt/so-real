import bpy, bmesh
bpy.ops.wm.open_mainfile(filepath='/home/hatch/workspace/3d-show-casting/pond-bikini-topfix/work/pond-bikini-topfix.blend')
hair=bpy.data.objects['Hair']; mw=hair.matrix_world
bm=bmesh.new(); bm.from_mesh(hair.data)
# mid-back bob: cut everything below z=2.78 (under breast level, mid-back);
# ponytail+b ow below that line go in this variant; original blend preserved.
kill=[f for f in bm.faces if (mw@f.calc_center_median()).z<2.78 or ((mw@f.calc_center_median()).y>0.08 and abs((mw@f.calc_center_median()).x)>0.30)]
print('HAIR faces',len(bm.faces),'cut',len(kill))
bmesh.ops.delete(bm,geom=kill,context='FACES')
bm.to_mesh(hair.data); bm.free()
hair.name='Hair (mid-back bob variant)'
bpy.ops.wm.save_as_mainfile(filepath='/home/hatch/workspace/3d-show-casting/pond-bikini-topfix/work/pond-bikini-topfix-bob.blend')
print('SAVED bob')
