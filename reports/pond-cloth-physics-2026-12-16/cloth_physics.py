import bpy, numpy as np, math, os, sys, time
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree

RENDER = '--render' in sys.argv
OUTDIR = '/home/hatch/workspace/3d-show-casting/pond-cloth-physics'
FRAMES = os.path.join(OUTDIR, 'frames')
os.makedirs(FRAMES, exist_ok=True)
FPS = 15.0
NFRAMES = 285  # 19s

bpy.ops.wm.open_mainfile(filepath='/home/hatch/workspace/3d-show-casting/pond-bikini-topfix/work/pond-bikini-topfix-bob.blend')
sc = bpy.context.scene
for o in bpy.data.objects:
    if 'body-hide' in o.name:
        o.hide_render = True; o.hide_viewport = True

PIECES = ['Pond bikini cup L (shell fit)','Pond bikini cup R (shell fit)',
 'Pond bikini front panel (shell fit)','Pond cup side strap L','Pond cup side strap R',
 'Pond halter strap L','Pond halter strap R','Pond hip V strap L','Pond hip V strap R',
 'Pond thong back strip (shell fit)','Pond thong under strip',
 'Pond underband string center+side ties','Pond underbust band front center']
objs = [bpy.data.objects[n] for n in PIECES]
starts, counts = [], []
pos_list, edge_list = [], []
off = 0
for o in objs:
    n = len(o.data.vertices); starts.append(off); counts.append(n)
    arr = np.empty(n*3, dtype=np.float64)
    o.data.vertices.foreach_get('co', arr)
    pos_list.append(arr.reshape(n,3))
    e = np.empty(len(o.data.edges)*2, dtype=np.int64)
    o.data.edges.foreach_get('vertices', e)
    edge_list.append(e.reshape(-1,2) + off)
    off += n
rest = np.vstack(pos_list)
edges = np.vstack(edge_list)
piece_id = np.concatenate([np.full(c, i) for i, c in enumerate(counts)])
N = len(rest)
print('PARTICLES', N, 'EDGES', len(edges), flush=True)

# ---- stitches between connected pieces (nearest verts < 22mm) ----
def stitch(a, b, maxd=0.022):
    ia, ib = PIECES.index(a), PIECES.index(b)
    pa = rest[starts[ia]:starts[ia]+counts[ia]]
    kd = KDTree(counts[ib])
    for j, p in enumerate(rest[starts[ib]:starts[ib]+counts[ib]]):
        kd.insert(Vector(p), j)
    kd.balance()
    pairs = []
    for i, p in enumerate(pa):
        co, j, d = kd.find(Vector(p))
        if d < maxd:
            pairs.append((starts[ia]+i, starts[ib]+j))
    return pairs

STITCH_DEFS = [
 ('Pond bikini front panel (shell fit)','Pond hip V strap L'),
 ('Pond bikini front panel (shell fit)','Pond hip V strap R'),
 ('Pond bikini front panel (shell fit)','Pond thong under strip'),
 ('Pond thong under strip','Pond thong back strip (shell fit)'),
 ('Pond thong back strip (shell fit)','Pond hip V strap L'),
 ('Pond thong back strip (shell fit)','Pond hip V strap R'),
 ('Pond bikini cup L (shell fit)','Pond halter strap L'),
 ('Pond bikini cup R (shell fit)','Pond halter strap R'),
 ('Pond bikini cup L (shell fit)','Pond cup side strap L'),
 ('Pond bikini cup R (shell fit)','Pond cup side strap R'),
 ('Pond bikini cup L (shell fit)','Pond underband string center+side ties'),
 ('Pond bikini cup R (shell fit)','Pond underband string center+side ties'),
 ('Pond bikini cup L (shell fit)','Pond underbust band front center'),
 ('Pond bikini cup R (shell fit)','Pond underbust band front center'),
]
stitches, stitch_group = [], []
for gi, (a, b) in enumerate(STITCH_DEFS):
    ps = stitch(a, b)
    stitches += ps; stitch_group += [gi]*len(ps)
    print('STITCH', a, '<->', b, len(ps), flush=True)
stitches = np.array(stitches, dtype=np.int64)
stitch_group = np.array(stitch_group)
stitch_rest = np.linalg.norm(rest[stitches[:,0]] - rest[stitches[:,1]], axis=1)
stitch_alive = np.ones(len(stitches), dtype=bool)
TEAR_GROUP = 1  # panel <-> hip strap R

# ---- pins ----
pin = np.zeros(N, dtype=bool)
def pin_where(piece, cond):
    i = PIECES.index(piece); s = starts[i]
    m = cond(rest[s:s+counts[i]])
    pin[s:s+counts[i]] |= m
    print('PIN', piece, int(m.sum()), flush=True)
pin_where('Pond halter strap L', lambda p: p[:,1] > 0.06)
pin_where('Pond halter strap R', lambda p: p[:,1] > 0.06)
pin_where('Pond cup side strap L', lambda p: p[:,1] > 0.06)
pin_where('Pond cup side strap R', lambda p: p[:,1] > 0.06)
pin_where('Pond underband string center+side ties', lambda p: p[:,1] > 0.05)
pin_where('Pond hip V strap L', lambda p: p[:,1] > 0.10)
pin_where('Pond hip V strap R', lambda p: p[:,1] > 0.10)
pin_where('Pond thong back strip (shell fit)', lambda p: p[:,2] > 2.40)
halter_pin = pin.copy()
# halter-only pins to release at untie
halter_only = np.zeros(N, dtype=bool)
for nm in ('Pond halter strap L','Pond halter strap R'):
    i = PIECES.index(nm); s = starts[i]
    halter_only[s:s+counts[i]] = rest[s:s+counts[i],1] > 0.06

# ---- body SDF grid ----
body = bpy.data.objects['tsuyu']
dg = bpy.context.evaluated_depsgraph_get()
bev = body.evaluated_get(dg)
bmesh = bev.to_mesh()
bverts = [bev.matrix_world @ v.co for v in bmesh.vertices]
bpolys = [tuple(p.vertices) for p in bmesh.polygons]
bvh = BVHTree.FromPolygons(bverts, bpolys)
lo = np.array([-0.65,-0.85,1.65]); hi = np.array([0.65,0.55,3.65]); h = 0.02
dims = np.ceil((hi-lo)/h).astype(int) + 1
print('SDF dims', dims, flush=True)
t0 = time.time()
sdf = np.zeros(tuple(dims), dtype=np.float32)
for ix in range(dims[0]):
    x = lo[0] + ix*h
    for iy in range(dims[1]):
        y = lo[1] + iy*h
        for iz in range(dims[2]):
            z = lo[2] + iz*h
            loc, nrm, idx, dist = bvh.find_nearest(Vector((x,y,z)))
            if loc is None:
                sdf[ix,iy,iz] = 1.0
            else:
                s = 1.0 if (Vector((x,y,z))-loc).dot(nrm) >= 0 else -1.0
                sdf[ix,iy,iz] = s*dist
print('SDF built', round(time.time()-t0,1), 's', flush=True)
grad = np.stack(np.gradient(sdf, h, h, h), axis=-1).astype(np.float32)  # (x,y,z,3)

def sample_sdf(p):
    g = (p - lo) / h
    gi = np.floor(g).astype(np.int64)
    frac = g - gi
    gi_c = np.clip(gi, 0, dims-2)
    # trilinear
    val = np.zeros(len(p))
    gr = np.zeros((len(p),3))
    for dx in (0,1):
        for dy in (0,1):
            for dz in (0,1):
                w = ((frac[:,0] if dx else 1-frac[:,0]) *
                     (frac[:,1] if dy else 1-frac[:,1]) *
                     (frac[:,2] if dz else 1-frac[:,2]))
                idx = (gi_c[:,0]+dx, gi_c[:,1]+dy, gi_c[:,2]+dz)
                val += w * sdf[idx]
                gr += w[:,None] * grad[idx]
    outside = np.any((g < 0) | (g > dims-1), axis=1)
    val[outside] = 1.0
    n = np.linalg.norm(gr, axis=1, keepdims=True); n[n==0] = 1
    return val, gr/n

# ---- body jiggle (soft-body oscillator regions) ----
bn = len(bmesh.vertices)
body_base = np.empty(bn*3); bmesh.vertices.foreach_get('co', body_base); body_base = body_base.reshape(bn,3)
body_nrm = np.empty(bn*3); bmesh.vertices.foreach_get('normal', body_nrm); body_nrm = body_nrm.reshape(bn,3)
REGIONS = {  # name: (center, sigma)
 'buttL': (np.array([-0.17,0.20,2.16]), 0.17),
 'buttR': (np.array([ 0.17,0.20,2.16]), 0.17),
 'breastL': (np.array([-0.20,-0.50,2.90]), 0.16),
 'breastR': (np.array([ 0.20,-0.50,2.90]), 0.16),
}
region_w = {}
for name,(cen,sig) in REGIONS.items():
    d = np.linalg.norm(body_base-cen, axis=1)
    region_w[name] = np.exp(-(d/sig)**2)
osc = {k:[0.0,0.0] for k in REGIONS}  # amp, vel
def impulse(name, v):
    osc[name][1] += v
def step_osc(dt):
    for k,(a,v) in osc.items():
        om = 2*math.pi*3.2; zeta = 0.14
        acc = -om*om*a - 2*zeta*om*v
        v += acc*dt; a += v*dt
        osc[k] = [a,v]
def body_displaced(squish_breast=0.0, squish_butt=0.0):
    disp = np.zeros_like(body_base)
    for k in REGIONS:
        a = osc[k][0]
        if abs(a) > 1e-5:
            disp += body_nrm * (a * region_w[k])[:,None]
    if squish_breast:
        for k in ('breastL','breastR'):
            disp -= body_nrm * (squish_breast * region_w[k])[:,None]
    if squish_butt:
        for k in ('buttL','buttR'):
            disp -= body_nrm * (squish_butt * region_w[k])[:,None]
    return body_base + disp

# ---- grab definitions ----
def grab_set(piece, cond):
    i = PIECES.index(piece); s = starts[i]
    m = cond(rest[s:s+counts[i]])
    idx = np.where(m)[0] + s
    return idx
panel_grab = grab_set('Pond bikini front panel (shell fit)', lambda p: p[:,0] > -0.04)
panel_grab_w = np.clip((rest[panel_grab,0]+0.04)/0.14, 0.25, 1.0)
cup_grab = np.concatenate([
    grab_set('Pond bikini cup L (shell fit)', lambda p: np.ones(len(p),bool)),
    grab_set('Pond bikini cup R (shell fit)', lambda p: np.ones(len(p),bool))])
cup_grab_w = np.ones(len(cup_grab))
gstring_grab = grab_set('Pond thong back strip (shell fit)', lambda p: (p[:,2]>2.05)&(p[:,2]<2.32))
gstring_grab_w = np.ones(len(gstring_grab))

def smooth(a,b,t):
    if t<=a: return 0.0
    if t>=b: return 1.0
    u=(t-a)/(b-a); return u*u*(3-2*u)
def envelope(t, t_in0,t_in1, t_out0,t_out1):
    return smooth(t_in0,t_in1,t) * (1.0 - smooth(t_out0,t_out1,t))

# timeline beats (seconds)
# 1.0-3.4 bottom pull side, release 3.4-3.55 snap
# 5.0-7.4 cups pull down, release snap
# 8.2-10.2 top pull up deeper, release snap
# 11.4-13.8 G-string pull out back, release snap + butt jiggle
# 14.2-15.2 butt poke squish/jiggle
# 16.0 untie halter, cups drop hang
# 17.0-18.8 tear: pull panel hard right, right hip stitches break
def grab_state(t):
    grabs = []  # (idx, weights, offset vec, strength)
    e = envelope(t, 1.0,2.2, 3.4,3.55)
    if e>0: grabs.append((panel_grab, panel_grab_w, np.array([0.50,-0.28,0.03])*e, 0.88))
    e = envelope(t, 5.0,6.2, 7.4,7.55)
    if e>0: grabs.append((cup_grab, cup_grab_w, np.array([0.0,-0.14,-0.38])*e, 0.85))
    e = envelope(t, 8.2,9.4, 10.2,10.35)
    if e>0: grabs.append((cup_grab, cup_grab_w, np.array([0.0,-0.18,0.38])*e, 0.85))
    e = envelope(t, 11.4,12.6, 13.8,13.95)
    if e>0: grabs.append((gstring_grab, gstring_grab_w, np.array([0.0,0.48,0.06])*e, 0.88))
    e = smooth(17.0,18.0,t)
    if e>0: grabs.append((panel_grab, panel_grab_w, np.array([0.58,-0.32,0.05])*e, 0.88))
    return grabs

impulses = [  # (time, region, vel)
 (3.55,'buttL',0.35),(3.55,'buttR',0.35),
 (7.55,'breastL',0.70),(7.55,'breastR',0.70),
 (10.35,'breastL',-0.65),(10.35,'breastR',-0.65),
 (13.95,'buttL',0.95),(13.95,'buttR',0.95),
 (14.25,'buttR',-1.70),(14.45,'buttL',-1.40),
]
fired = set()

pos = rest.copy(); prev = rest.copy(); vel = np.zeros_like(rest)
edge_rest = np.linalg.norm(rest[edges[:,0]]-rest[edges[:,1]], axis=1)
inv_mass = np.where(pin, 0.0, 1.0)
tether = np.full(N, 0.020)
for i,nm in enumerate(PIECES):
    if 'strap' in nm or 'string' in nm or 'band' in nm: tether[starts[i]:starts[i]+counts[i]] = 0.030
    if 'cup' in nm: tether[starts[i]:starts[i]+counts[i]] = 0.016
    if 'front panel' in nm: tether[starts[i]:starts[i]+counts[i]] = 0.010
dt_frame = 1.0/FPS; SUB = 6; dt = dt_frame/SUB; ITER = 12
untied = False

def simulate_frame(t):
    global untied
    for i,(ti,reg,v) in enumerate(impulses):
        if t >= ti and i not in fired:
            fired.add(i); impulse(reg, v)
    if t >= 16.0 and not untied:
        untied = True
        inv_mass[halter_only] = 1.0
        for nm in ('Pond halter strap L','Pond halter strap R'):
            i=PIECES.index(nm); tether[starts[i]:starts[i]+counts[i]] = 0.0
        for nm in ('Pond bikini cup L (shell fit)','Pond bikini cup R (shell fit)'):
            i=PIECES.index(nm); tether[starts[i]:starts[i]+counts[i]] *= 0.12
        print('UNTIE halter at', t, flush=True)
    if t >= 17.0:
        i=PIECES.index('Pond bikini front panel (shell fit)')
        tether[starts[i]:starts[i]+counts[i]] = 0.006
        # strain-based tear of panel<->right hip strap stitches
        m = stitch_alive & (stitch_group == TEAR_GROUP)
        if m.any():
            d = np.linalg.norm(pos[stitches[m,0]]-pos[stitches[m,1]], axis=1)
            broken = np.where(m)[0][d > stitch_rest[m] + 0.055]
            if len(broken):
                stitch_alive[broken] = False
                print('TEAR broke', len(broken), 'stitches at', round(t,2),
                      'remaining', int((stitch_alive&(stitch_group==TEAR_GROUP)).sum()), flush=True)
    grabs = grab_state(t)
    squish_b = 0.02*envelope(t,5.0,6.2,7.4,7.55) + 0.015*envelope(t,8.2,9.4,10.2,10.35)
    squish_butt = 0.035*envelope(t,14.2,14.35,14.9,15.2)
    for sub in range(SUB):
        vel[:] += np.array([0,0,-9.8])*dt
        vel[:] *= 0.995
        prev[:] = pos
        pos[:] += vel*dt
        pos[inv_mass==0] = rest[inv_mass==0]
        for it in range(ITER):
            # structural edges (elastic swimwear)
            d = pos[edges[:,1]] - pos[edges[:,0]]
            dist = np.linalg.norm(d, axis=1); dist[dist==0] = 1e-9
            diff = (dist - edge_rest)/dist * 0.16
            corr = d * diff[:,None] * 0.5
            w0 = inv_mass[edges[:,0]]; w1 = inv_mass[edges[:,1]]
            ws = w0+w1; ws[ws==0]=1
            np.add.at(pos, edges[:,0], corr * (2*w0/ws)[:,None] * 0.5)
            np.add.at(pos, edges[:,1], -corr * (2*w1/ws)[:,None] * 0.5)
            # stitches
            if stitch_alive.any():
                si = stitches[stitch_alive]
                d = pos[si[:,1]] - pos[si[:,0]]
                dist = np.linalg.norm(d, axis=1); dist[dist==0]=1e-9
                diff = (dist - stitch_rest[stitch_alive])/dist * 0.30
                corr = d * diff[:,None] * 0.5
                w0 = inv_mass[si[:,0]]; w1 = inv_mass[si[:,1]]
                ws = w0+w1; ws[ws==0]=1
                np.add.at(pos, si[:,0], corr * (2*w0/ws)[:,None] * 0.5)
                np.add.at(pos, si[:,1], -corr * (2*w1/ws)[:,None] * 0.5)
            # grabs (kinematic spring to rest+offset)
            for idx, w, offv, strength in grabs:
                target = rest[idx] + offv[None,:]
                pos[idx] += (target - pos[idx]) * (strength*w)[:,None]
            # elastic tether to worn rest shape (garment tension + friction)
            pos[:] += (rest - pos) * tether[:,None]
            pos[inv_mass==0] = rest[inv_mass==0]
        # body collision
        val, nrm = sample_sdf(pos)
        clear = 0.007
        pen = val < clear
        if pen.any():
            pos[pen] += nrm[pen] * (clear - val[pen])[:,None]
        pos[:,2] = np.maximum(pos[:,2], -0.17)  # floor
        vel[:] = (pos - prev)/dt
        vel[:] *= 0.96  # cloth damping
        step_osc(dt)
    return squish_b, squish_butt

# ---- render setup ----
if RENDER:
    sc.render.engine='CYCLES'; c=sc.cycles
    c.samples=8; c.use_adaptive_sampling=True; c.adaptive_threshold=0.15
    c.use_denoising=False; c.max_bounces=2; c.diffuse_bounces=1; c.glossy_bounces=1
    c.transparent_max_bounces=2; c.use_light_tree=False
    sc.render.resolution_x=240; sc.render.resolution_y=427
    w=bpy.data.worlds.new('W'); sc.world=w; w.use_nodes=True
    w.node_tree.nodes['Background'].inputs[0].default_value=(0.16,0.17,0.20,1)
    bpy.ops.mesh.primitive_plane_add(size=30,location=(0,0,-0.19))
    f=bpy.context.object; m=bpy.data.materials.new('floor'); m.diffuse_color=(0.28,0.29,0.33,1); f.data.materials.append(m)
    for loc,e in [((3,-4,6),3),((-3,-2,4),1.5),((0,4,5),1.5)]:
        ld=bpy.data.lights.new('L','SUN'); ld.energy=e
        lob=bpy.data.objects.new('L',ld); sc.collection.objects.link(lob); lob.location=loc
        lob.rotation_euler=(Vector((0,0,2.1))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    cam=bpy.data.cameras.new('C'); cam.lens=50
    co=bpy.data.objects.new('C',cam); sc.collection.objects.link(co); sc.camera=co
    # grab ring indicator
    bpy.ops.mesh.primitive_torus_add(major_radius=0.09, minor_radius=0.012, location=(0,0,-5))
    ring=bpy.context.object
    rm=bpy.data.materials.new('ring'); rm.diffuse_color=(1,0.75,0.1,1)
    ring.data.materials.append(rm)
    # remove armature modifiers on garment+body so vertex writes show directly
    for o in objs+[body]:
        for mod in list(o.modifiers):
            o.modifiers.remove(mod)
    solidify_note='shell pieces rendered as authored'

def camera_pose(t):
    # azimuth: 0=front(-Y), pi=back(+Y); orbit to back 10.6-11.4, return 15.4-16.2
    az = math.pi * (smooth(10.6,11.4,t) - smooth(15.4,16.2,t))
    az += 0.35 * smooth(10.6,11.4,t) * (1-smooth(15.4,16.2,t))  # back three-quarter
    dist = 5.2 - 0.7*envelope(t,11.4,12.0,14.8,15.4)
    target = Vector((0,0,2.55))
    loc = Vector((math.sin(az)*dist, -math.cos(az)*dist, 2.62))
    return loc, target

grab_centers = {
 'panel': rest[panel_grab].mean(axis=0),
 'cup': np.array([0,-0.55,2.92]),
 'gstring': rest[gstring_grab].mean(axis=0),
 'butt': np.array([0.17,0.34,2.16]),
}
def ring_pose(t):
    beats = [(1.0,3.55,'panel',np.array([0.50,-0.28,0.03])),
             (5.0,7.55,'cup',np.array([0,-0.14,-0.38])),
             (8.2,10.35,'cup',np.array([0,-0.18,0.38])),
             (11.4,13.95,'gstring',np.array([0,0.48,0.06])),
             (14.2,15.2,'butt',np.array([0,-0.05,0])),
             (17.0,19.0,'panel',np.array([0.58,-0.32,0.05]))]
    for a,b,name,offv in beats:
        if a<=t<=b:
            e = envelope(t,a,a+1.2,b-0.15,b) if name!='butt' else envelope(t,a,a+0.15,b-0.3,b)
            return grab_centers[name] + offv*e, True
    return np.array([0,0,-5.0]), False

max_strain = 0.0
for fr in range(NFRAMES):
    t = fr/FPS
    squish_b, squish_butt = simulate_frame(t)
    if fr % 15 == 0 or fr in (52,113,155,209,270,284):
        d = np.linalg.norm(pos[edges[:,1]]-pos[edges[:,0]],axis=1)
        m=edge_rest>0.002; strain = float(np.max(d[m]/edge_rest[m]))
        max_strain = max(max_strain, strain)
        print(f'FRAME {fr} t={t:.2f} pos x[{pos[:,0].min():.2f},{pos[:,0].max():.2f}] '
              f'y[{pos[:,1].min():.2f},{pos[:,1].max():.2f}] z[{pos[:,2].min():.2f},{pos[:,2].max():.2f}] '
              f'maxstrain {strain:.2f} panel_cx {pos[starts[2]:starts[2]+counts[2],0].mean():.3f} '
              f'cup_cz {pos[starts[0]:starts[0]+counts[0],2].mean():.3f} '
              f'gstr_cy {pos[starts[9]:starts[9]+counts[9],1].mean():.3f} '
              f'osc ' + ' '.join(f"{k}={v[0]:.3f}" for k,v in osc.items()), flush=True)
    if RENDER and fr % 2 == 0:
        for i,o in enumerate(objs):
            seg = pos[starts[i]:starts[i]+counts[i]]
            o.data.vertices.foreach_set('co', seg.astype(np.float32).ravel())
            o.data.update()
        bd = body_displaced(squish_b, squish_butt)
        body.data.vertices.foreach_set('co', bd.astype(np.float32).ravel())
        body.data.update()
        loc, target = camera_pose(t)
        co.location = loc
        co.rotation_euler = (target-loc).to_track_quat('-Z','Y').to_euler()
        rp, vis = ring_pose(t)
        ring.location = Vector(rp)
        ring.rotation_euler = (loc-Vector(rp)).to_track_quat('Z','Y').to_euler()
        ring.hide_render = not vis
        sc.render.filepath = os.path.join(FRAMES, f'f_{fr:04d}.png')
        bpy.ops.render.render(write_still=True)
print('DONE max_strain', round(max_strain,2),
      'tear stitches remaining', int((stitch_alive&(stitch_group==TEAR_GROUP)).sum()),
      '/', int((stitch_group==TEAR_GROUP).sum()), flush=True)
