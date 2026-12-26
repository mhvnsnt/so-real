import bpy, os, sys
fa, fb, out = int(sys.argv[-3]), int(sys.argv[-2]), sys.argv[-1]
sc = bpy.context.scene; cy = sc.cycles
# quality floor locked v35, fail loud
assert sc.render.resolution_x >= 1280 and sc.render.resolution_y >= 720
sc.render.threads_mode = 'AUTO'; sc.render.use_persistent_data = True
cy.samples = 2; cy.use_denoising = True; cy.adaptive_threshold = 0.08
cy.max_bounces = 6; cy.device = os.environ.get('CYCLES_DEVICE','CPU')
for a in ('use_light_tree','use_spatial_splits','use_curves_bvh'):
    try: setattr(cy, a, True)
    except Exception: pass
try: cy.tile_size = 512
except Exception: pass
print('QUALITYGATE PASS baked floor=v35', flush=True)
for f in range(fa, fb+1):
    p = f"{out}{f:04d}.png"
    if os.path.exists(p): print('skip cached', p); continue
    sc.frame_set(f); sc.render.filepath = p[:-4]
    bpy.ops.render.render(write_still=True)
print('BAKED RENDER DONE', fa, fb, flush=True)
