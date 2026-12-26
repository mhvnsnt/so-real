# Quality-neutral Cycles speed settings, applied after scene.py builds.
# Signed: Muse Fringe. Never touches samples/bounces/resolution/denoise.
import bpy, os
sc = bpy.context.scene; cy = sc.cycles
if os.environ.get('THREADS','0') == '0':
    sc.render.threads_mode = 'AUTO'   # all logical cores (was FIXED 1)
for attr, val in [('use_light_tree', True),      # faster many-light sampling
                  ('use_spatial_splits', True),  # mixed large/small polys
                  ('use_curves_bvh', True),      # hair BVH
                  ('use_bvh_time_steps', False)]:
    try: setattr(cy, attr, val)
    except Exception as e: print('PATCH skip', attr, e)
try: cy.tile_size = int(os.environ.get('TILE','512'))
except Exception: pass
sc.render.use_persistent_data = True  # keep BVH/textures between frames
print('SPEEDPATCH threads_mode', sc.render.threads_mode,
      'tile', getattr(cy,'tile_size',None), 'light_tree',
      getattr(cy,'use_light_tree',None), flush=True)
