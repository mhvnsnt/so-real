"""Any-color: blender -b pond-bikini-library.blend --python recolor.py -- SET COLOR1 [COLOR2]
COLOR = palette name (see library-manifest.json) or r,g,b floats. Saves blend."""
import bpy,sys,json
argv=sys.argv[sys.argv.index('--')+1:]
pal=json.load(open('/home/hatch/workspace/3d-show-casting/pond-bikini-library/work/library-manifest.json'))['palette_any_color']
def col(s): return pal[s] if s in pal else [float(x) for x in s.split(',')]
mat=[m for m in bpy.data.materials if m.name.startswith('lib-'+argv[0])][0]
mix=[n for n in mat.node_tree.nodes if n.type=='MIX_RGB']
bsdf=mat.node_tree.nodes['Principled BSDF']
c1=col(argv[1]); c2=col(argv[2]) if len(argv)>2 else c1
if mix: mix[0].inputs[1].default_value=(*c1,1); mix[0].inputs[2].default_value=(*c2,1)
else: bsdf.inputs['Base Color'].default_value=(*c1,1)
bpy.ops.wm.save_mainfile(); print('RECOLORED',mat.name,c1,c2)
