import bpy, numpy as np, math, os, sys, time
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree

MODE = 'sim'
for m in ('render','stills'):
    if '--'+m in sys.argv: MODE = m
OUTDIR = '/home/hatch/workspace/3d-show-casting/pond-deeper'
FRAMES = os.path.join(OUTDIR, 'frames')
os.makedirs(FRAMES, exist_ok=True)
FPS = 24.0
NFRAMES = 408  # 17s native 24fps deeper movement, every frame rendered, no interpolation
if '--frames' in sys.argv: NFRAMES = int(sys.argv[sys.argv.index('--frames')+1])
# ---- fabric presets: friction is Coulomb tangential keep-factor per contact
# substep (1.0 = frictionless slide, 0 = glued). rest_hug = pull back to rest
# shape while in contact (the sticky/glue term; 0 for real fabric, only the
# sticky preset keeps it). thickness = skin offset the collision layer holds.
PRESETS = {
 # friction_keep: tangential slide kept (1=frictionless,0=glued); stretch_limit: max edge strain before hard strain-limiting (fabric never tears in-panel); tear_strain: seam stitch break threshold (seams only); bend/compress govern bunch/ball/wrinkle
 'swim':   dict(friction_keep=0.94, rest_hug=0.0, memory=0.0, stretch=0.94, compress=0.78, bend=0.68, pretension=1.00, strap_pretension=0.95, thickness_scale=1.0, stretch_limit=1.85, tear_strain=2.2, color=(0.05,0.65,0.25)),
 'cotton': dict(friction_keep=0.75, rest_hug=0.0, memory=0.0, stretch=0.98, compress=0.55, bend=0.35, pretension=0.99, strap_pretension=0.94, thickness_scale=1.3, stretch_limit=1.18, tear_strain=1.9, color=(0.92,0.88,0.45)),
 'satin':  dict(friction_keep=0.97, rest_hug=0.0, memory=0.0, stretch=0.95, compress=0.40, bend=0.18, pretension=0.98, strap_pretension=0.92, thickness_scale=0.8, stretch_limit=1.22, tear_strain=1.8, color=(0.75,0.15,0.35)),
 'denim':  dict(friction_keep=0.70, rest_hug=0.0, memory=0.0, stretch=0.995, compress=0.70, bend=0.65, pretension=0.995, strap_pretension=0.97, thickness_scale=1.8, stretch_limit=1.08, tear_strain=2.6, color=(0.10,0.20,0.55)),
 'leather':dict(friction_keep=0.72, rest_hug=0.0, memory=0.0, stretch=0.99, compress=0.65, bend=0.60, pretension=0.99, strap_pretension=0.95, thickness_scale=1.6, stretch_limit=1.12, tear_strain=2.8, color=(0.35,0.18,0.08)),
 'mesh':   dict(friction_keep=0.82, rest_hug=0.0, memory=0.0, stretch=0.92, compress=0.35, bend=0.22, pretension=0.95, strap_pretension=0.88, thickness_scale=0.7, stretch_limit=1.55, tear_strain=1.7, color=(0.15,0.15,0.18)),
 'latex':  dict(friction_keep=0.88, rest_hug=0.0, memory=0.0, stretch=0.90, compress=0.50, bend=0.30, pretension=0.88, strap_pretension=0.80, thickness_scale=0.9, stretch_limit=1.80, tear_strain=2.4, color=(0.85,0.05,0.10)),
 'sticky': dict(friction_keep=0.30, rest_hug=0.030, memory=0.0004, stretch=0.94, compress=0.45, bend=0.40, pretension=0.93, strap_pretension=0.84, thickness_scale=1.0, stretch_limit=1.60, tear_strain=2.0, color=(0.55,0.25,0.85)),
}
PRESET_NAME = 'swim'
if '--preset' in sys.argv: PRESET_NAME = sys.argv[sys.argv.index('--preset')+1]
FAB = PRESETS[PRESET_NAME]
print('PRESET', PRESET_NAME, FAB, flush=True)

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
# target skin clearance per piece (flush seating)
CLEAR = {nm: 0.0035 for nm in PIECES}
for nm in PIECES[:3] + ['Pond thong back strip (shell fit)']:
    CLEAR[nm] = 0.005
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
rest_raw = np.vstack(pos_list)
edges = np.vstack(edge_list)
piece_id = np.concatenate([np.full(c, i) for i, c in enumerate(counts)])
N = len(rest_raw)
print('PARTICLES', N, 'EDGES', len(edges), flush=True)

# ---- body BVH + seat every piece flush on skin (smoothed normal shift,
# preserves piece shape/thickness, removes authored floating gap) ----
body = bpy.data.objects['tsuyu']
dg = bpy.context.evaluated_depsgraph_get()
bev = body.evaluated_get(dg)
bmesh = bev.to_mesh()
bverts = [bev.matrix_world @ v.co for v in bmesh.vertices]
bpolys = [tuple(p.vertices) for p in bmesh.polygons]
bvh = BVHTree.FromPolygons(bverts, bpolys)

rest = rest_raw.copy()
# reroute halter top segment behind neck (authored path hooks forward at
# neck front = floating strings owner flagged); blend by height, then seat
for nm in ('Pond halter strap L','Pond halter strap R'):
    i = PIECES.index(nm); s0,c0 = starts[i],counts[i]
    p = rest[s0:s0+c0]
    u = np.clip((p[:,2]-3.18)/0.27, 0, 1); u = u*u*(3-2*u)
    p[:,1] += u * (0.16 - p[:,1]) * 0.92   # pull to back of neck
    p[:,0] *= (1 - 0.55*u)                  # converge to center back knot
    rest[s0:s0+c0] = p
for i, nm in enumerate(PIECES):
    s, c = starts[i], counts[i]
    p = rest[s:s+c].copy()
    delta = np.zeros_like(p)
    for j, v in enumerate(p):
        loc, nrm, idx, dist = bvh.find_nearest(Vector(v))
        if loc is not None and dist > CLEAR[nm]:
            delta[j] = np.array(nrm) * (CLEAR[nm] - dist)
    # laplacian-smooth the shift over piece edges so tubes/shells keep form
    pe = edges[(piece_id[edges[:,0]] == i)] - s
    for _ in range(6):
        acc = np.zeros_like(delta); cnt = np.zeros(c)
        np.add.at(acc, pe[:,0], delta[pe[:,1]]); np.add.at(cnt, pe[:,0], 1)
        np.add.at(acc, pe[:,1], delta[pe[:,0]]); np.add.at(cnt, pe[:,1], 1)
        avg = acc / np.maximum(cnt,1)[:,None]
        delta = 0.45*delta + 0.55*avg
    rest[s:s+c] = p + delta
    d = np.array([bvh.find_nearest(Vector(v))[3] for v in rest[s:s+c:7]])
    print(f'SEAT {nm} shift_med {np.median(np.linalg.norm(delta,axis=1))*1000:.0f}mm '
          f'dist_mm med={np.median(d)*1000:.0f} p90={np.percentile(d,90)*1000:.0f}', flush=True)

# ---- stitches between connected pieces ----
def stitch(a, b, maxd=0.030):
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
 ('Pond cup side strap L','Pond underband string center+side ties'),
 ('Pond cup side strap R','Pond underband string center+side ties'),
 ('Pond underbust band front center','Pond underband string center+side ties'),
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
TEAR_GROUP = 1

# ---- pins: ONLY tiny knot clusters at back ties (v1 pinned whole strap
# runs at floating authored positions = floating strings) ----
pin = np.zeros(N, dtype=bool)
anchor_mask = np.zeros(N, dtype=bool)
anchor_slack = np.full(N, 0.010)
def pin_cluster(piece, center, radius=0.035):
    i = PIECES.index(piece); s = starts[i]
    p = rest[s:s+counts[i]]
    m = np.linalg.norm(p - np.array(center), axis=1) < radius
    anchor_mask[s:s+counts[i]] |= m  # soft knot tether, never hard pin
    print('PIN', piece, int(m.sum()), flush=True)
    return m
def backmost(piece):
    i = PIECES.index(piece); s = starts[i]
    p = rest[s:s+counts[i]]
    return p[np.argmax(p[:,1])]
for nm in ('Pond halter strap L','Pond halter strap R'):
    i = PIECES.index(nm); s0 = starts[i]
    _c = backmost(nm)
    m = np.linalg.norm(rest[s0:s0+counts[i]]-_c,axis=1) < 0.045
    anchor_mask[s0:s0+counts[i]] |= m
    print('ANCHOR halter KNOT only', nm, int(m.sum()), flush=True)
pin_cluster('Pond cup side strap L', backmost('Pond cup side strap L'))
pin_cluster('Pond cup side strap R', backmost('Pond cup side strap R'))
pin_cluster('Pond underband string center+side ties', backmost('Pond underband string center+side ties'))
pin_cluster('Pond hip V strap L', backmost('Pond hip V strap L'))
pin_cluster('Pond hip V strap R', backmost('Pond hip V strap R'))
# SLACK long-range tethers (LRA): seam/knot anchors are FREE within slack
# radius - stretch/slide/tension propagation unimpeded - and only resist
# beyond slack so garment cannot fall off. Panel + hip strings have NO
# anchors at all: pulling front elongates/slides strings to the knots.
def anchor(piece, cond_fn, label, slack=0.010):
    i = PIECES.index(piece); s0 = starts[i]; pp = rest[s0:s0+counts[i]]
    m = cond_fn(pp); anchor_mask[s0:s0+counts[i]] |= m
    idx=np.where(m)[0]+s0
    anchor_slack[idx]=slack
    print('ANCHOR slack', label, int(m.sum()), 'slack', slack, flush=True)
anchor('Pond underbust band front center', lambda pp: np.ones(len(pp),bool), 'underbust band')
anchor('Pond underband string center+side ties', lambda pp: (np.abs(pp[:,0])<0.12)&(pp[:,1]<-0.38), 'underband center')
anchor('Pond bikini cup L (shell fit)', lambda pp: pp[:,2] < np.percentile(pp[:,2],10), 'cup L bottom channel')
anchor('Pond bikini cup R (shell fit)', lambda pp: pp[:,2] < np.percentile(pp[:,2],10), 'cup R bottom channel')
anchor('Pond thong back strip (shell fit)', lambda pp: pp[:,2] > np.percentile(pp[:,2],90), 'back strip top')
anchor('Pond thong under strip', lambda pp: np.abs(pp[:,1]-np.median(pp[:,1]))<0.05, 'under strip center')
anchor('Pond hip V strap L', lambda pp: pp[:,1] < np.percentile(pp[:,1],18), 'free hip strap L front', 0.025)
anchor('Pond hip V strap R', lambda pp: pp[:,1] < np.percentile(pp[:,1],18), 'free hip strap R front', 0.025)
anchor('Pond bikini front panel (shell fit)', lambda pp: (pp[:,2]>np.percentile(pp[:,2],88))&(np.abs(pp[:,0])>0.09), 'free panel top corners', 0.012)
anchor('Pond bikini front panel (shell fit)', lambda pp: (np.abs(pp[:,0])>np.percentile(np.abs(pp[:,0]),92))&(pp[:,2]>np.percentile(pp[:,2],55)), 'free panel side seams', 0.012)
anchor('Pond bikini cup L (shell fit)', lambda pp: pp[:,2] > np.percentile(pp[:,2],94), 'free cup L apex', 0.012)
anchor('Pond bikini cup R (shell fit)', lambda pp: pp[:,2] > np.percentile(pp[:,2],94), 'free cup R apex', 0.012)
anchor('Pond bikini cup L (shell fit)', lambda pp: pp[:,0] < np.percentile(pp[:,0],8), 'free cup L outer', 0.012)
anchor('Pond bikini cup R (shell fit)', lambda pp: pp[:,0] > np.percentile(pp[:,0],92), 'free cup R outer', 0.012)
anchor('Pond halter strap L', lambda pp: pp[:,1]>0.08, 'halter L behind neck', 0.015)
anchor('Pond halter strap R', lambda pp: pp[:,1]>0.08, 'halter R behind neck', 0.015)
anchor('Pond cup side strap L', lambda pp: pp[:,1]>0.08, 'side strap L back', 0.015)
anchor('Pond cup side strap R', lambda pp: pp[:,1]>0.08, 'side strap R back', 0.015)
anchor('Pond underband string center+side ties', lambda pp: np.abs(pp[:,0])>0.355, 'underband side ties', 0.015)
anchor('Pond hip V strap L', lambda pp: pp[:,0]<-0.335, 'free hip L side', 0.02)
anchor('Pond hip V strap R', lambda pp: pp[:,0]>0.335, 'free hip R side', 0.02)
print('ANCHOR total slack-tether verts', int(anchor_mask.sum()), '/', N, flush=True)
halter_only = np.zeros(N, dtype=bool)
for nm in ('Pond halter strap L','Pond halter strap R'):
    i = PIECES.index(nm); s = starts[i]
    c = backmost(nm)
    halter_only[s:s+counts[i]] = rest[s:s+counts[i],1] > 0.08

# ---- body SDF grid for collision ----
lo = np.array([-0.75,-0.95,1.55]); hi = np.array([0.75,0.65,3.75]); h = 0.012
dims = np.ceil((hi-lo)/h).astype(int) + 1
print('SDF dims', dims, flush=True)
t0 = time.time()
_cache = os.path.join(OUTDIR,'work','sdf_cache.npz')
if os.path.exists(_cache):
    _z = np.load(_cache)
    if tuple(_z['dims']) == tuple(dims):
        sdf = _z['sdf']
        print('SDF cache hit', sdf.shape, flush=True)
        grad = np.stack(np.gradient(sdf, h, h, h), axis=-1).astype(np.float32)
        # skip build loops below by jumping via flag
        _sdf_done = True
    else:
        _sdf_done = False
else:
    _sdf_done = False
sdf = sdf if _sdf_done else np.zeros(tuple(dims), dtype=np.float32)
for ix in range(0 if _sdf_done else dims[0]):
    x = lo[0] + ix*h
    for iy in range(dims[1]):
        y = lo[1] + iy*h
        for iz in range(dims[2]):
            z = lo[2] + iz*h
            loc, nrm, idx, dist = bvh.find_nearest(Vector((x,y,z)))
            if loc is None:
                sdf[ix,iy,iz] = 1.0
            else:
                sgn = 1.0 if (Vector((x,y,z))-loc).dot(nrm) >= 0 else -1.0
                sdf[ix,iy,iz] = sgn*dist
print('SDF built', round(time.time()-t0,1), 's', flush=True)
np.savez_compressed(os.path.join(OUTDIR,'work','sdf_cache.npz'), sdf=sdf, dims=dims)
grad = np.stack(np.gradient(sdf, h, h, h), axis=-1).astype(np.float32)

def sample_sdf(p):
    g = (p - lo) / h
    gi = np.floor(g).astype(np.int64)
    frac = g - gi
    gi_c = np.clip(gi, 0, dims-2)
    val = np.zeros(len(p)); gr = np.zeros((len(p),3))
    for dx in (0,1):
        for dy in (0,1):
            for dz in (0,1):
                w = ((frac[:,0] if dx else 1-frac[:,0]) *
                     (frac[:,1] if dy else 1-frac[:,1]) *
                     (frac[:,2] if dz else 1-frac[:,2]))
                idx = (gi_c[:,0]+dx, gi_c[:,1]+dy, gi_c[:,2]+dz)
                val += w * sdf[idx]; gr += w[:,None] * grad[idx]
    outside = np.any((g < 0) | (g > dims-1), axis=1)
    val[outside] = 1.0
    n = np.linalg.norm(gr, axis=1, keepdims=True); n[n==0] = 1
    return val, gr/n

# ---- body jiggle regions ----
bn = len(bmesh.vertices)
body_base = np.empty(bn*3); bmesh.vertices.foreach_get('co', body_base); body_base = body_base.reshape(bn,3)
body_nrm = np.empty(bn*3); bmesh.vertices.foreach_get('normal', body_nrm); body_nrm = body_nrm.reshape(bn,3)
REGIONS = {
 'buttL': (np.array([-0.17,0.20,2.16]), 0.17),
 'buttR': (np.array([ 0.17,0.20,2.16]), 0.17),
 'breastL': (np.array([-0.20,-0.50,2.90]), 0.16),
 'breastR': (np.array([ 0.20,-0.50,2.90]), 0.16),
}
region_w = {k: np.exp(-(np.linalg.norm(body_base-c,axis=1)/s)**2) for k,(c,s) in REGIONS.items()}
osc = {k:[0.0,0.0] for k in REGIONS}
def step_osc(dt):
    for k,(a,v) in osc.items():
        om = 2*math.pi*3.2; zeta = 0.14
        v += (-om*om*a - 2*zeta*om*v)*dt; a += v*dt
        osc[k] = [a,v]
def body_displaced(squish_breast=0.0, squish_butt=0.0):
    disp = np.zeros_like(body_base)
    for k in REGIONS:
        if abs(osc[k][0]) > 1e-5:
            disp += body_nrm * (osc[k][0] * region_w[k])[:,None]
    if squish_breast:
        for k in ('breastL','breastR'):
            disp -= body_nrm * (squish_breast * region_w[k])[:,None]
    if squish_butt:
        for k in ('buttL','buttR'):
            disp -= body_nrm * (squish_butt * region_w[k])[:,None]
    return body_base + disp

# ---- localized grab patches (gaussian falloff; rest of piece follows
# through cloth constraints = peel/stretch/wrinkle, not rigid drag) ----
def grab_patch(piece, center, radius):
    i = PIECES.index(piece); s = starts[i]
    p = rest[s:s+counts[i]]
    d = np.linalg.norm(p - np.array(center), axis=1)
    w = np.exp(-(d/radius)**2)
    m = w > 0.15
    return np.where(m)[0] + s, w[m]
# panel right edge mid-height
pi = PIECES.index('Pond bikini front panel (shell fit)')
pp = rest[starts[pi]:starts[pi]+counts[pi]]
panel_edge = pp[np.argmin(np.linalg.norm(pp-np.array([0.13,-0.30,2.18]),axis=1))]
panel_grab, panel_w = grab_patch(PIECES[pi], np.array([0.08,-0.32,2.16]), 0.065)
cup_grabs = []
for nm, cx in (('Pond bikini cup L (shell fit)',-0.25), ('Pond bikini cup R (shell fit)',0.25)):
    i = PIECES.index(nm); p = rest[starts[i]:starts[i]+counts[i]]
    apex = p[np.argmin(np.linalg.norm(p-np.array([cx,-0.60,2.86]),axis=1))]
    cup_grabs.append(grab_patch(nm, apex, 0.09))
# GLITCH FIX: v5 grab radius 0.11 covered whole strip width + dragged
# under-strip stitches, strip widened and skin showed through. Narrow
# fingertip patch on strap centre only, strap-only pull.
gstring_grab, gstring_w = grab_patch('Pond thong back strip (shell fit)',
                                      np.array([0.0,0.20,2.18]), 0.042)
hip_grabs=[]
for nm,cx in (('Pond hip V strap L',-0.34),('Pond hip V strap R',0.34)):
    i=PIECES.index(nm); pp2=rest[starts[i]:starts[i]+counts[i]]
    cen=pp2[np.argmin(np.linalg.norm(pp2-np.array([cx,-0.18,2.30]),axis=1))]
    hip_grabs.append(grab_patch(nm,cen,0.055))
halter_grabs=[]
for nm,cx in (('Pond halter strap L',-0.20),('Pond halter strap R',0.20)):
    i=PIECES.index(nm); pp2=rest[starts[i]:starts[i]+counts[i]]
    cen=pp2[np.argmin(np.linalg.norm(pp2-np.array([cx,-0.42,3.05]),axis=1))]
    halter_grabs.append(grab_patch(nm,cen,0.05))
panel_center_grab, panel_center_w = grab_patch('Pond bikini front panel (shell fit)', np.array([0.0,-0.34,2.24]), 0.055)
print('GRAB panel_center', len(panel_center_grab), 'panel', len(panel_grab), 'cups', [len(g[0]) for g in cup_grabs],
      'gstring', len(gstring_grab), flush=True)

def smooth(a,b,t):
    if t<=a: return 0.0
    if t>=b: return 1.0
    u=(t-a)/(b-a); return u*u*(3-2*u)
def envelope(t, t_in0,t_in1, t_out0,t_out1):
    return smooth(t_in0,t_in1,t) * (1.0 - smooth(t_out0,t_out1,t))

def phase_amt(t, t0,t1, hold_end, ret_end):
    return smooth(t0,t1,t)*(1.0-smooth(hold_end,ret_end,t))
TOP_PIECES=['Pond bikini cup L (shell fit)','Pond bikini cup R (shell fit)','Pond cup side strap L','Pond cup side strap R','Pond halter strap L','Pond halter strap R','Pond underband string center+side ties','Pond underbust band front center']
BOT_PIECES=['Pond bikini front panel (shell fit)','Pond hip V strap L','Pond hip V strap R','Pond thong back strip (shell fit)','Pond thong under strip']
def anchor_scale_piece(nm,t):
    return 1.0  # bikini stays seated flush this clip; bottom fit locked

def grab_state(t):
    return []  # no garment pulling this clip; solver+collision still run

impulses = [(7.05,'breastL',0.35),(7.05,'breastR',0.35),(7.05,'buttL',0.4),(7.05,'buttR',0.4),
 (7.6,'breastL',0.4),(7.6,'breastR',0.4),(9.85,'buttL',0.45),(9.85,'buttR',0.45),
 (11.45,'breastL',0.4),(11.45,'breastR',0.4),(13.3,'breastL',0.5),(13.3,'breastR',0.5),
 (14.05,'buttL',0.5),(14.05,'buttR',0.5),(14.55,'buttL',0.5),(14.55,'buttR',0.5),
 (15.85,'breastL',0.7),(15.85,'breastR',0.7),(15.85,'buttL',0.6),(15.85,'buttR',0.6)]
fired = set()

pos = rest.copy(); prev = rest.copy(); vel = np.zeros_like(rest)
edge_rest = np.linalg.norm(rest[edges[:,0]]-rest[edges[:,1]], axis=1)
# elastic pre-tension: straps/bands hug body; shells near-neutral
edge_scale = np.ones(len(edges))
for i,nm in enumerate(PIECES):
    m = piece_id[edges[:,0]] == i
    if 'strap' in nm or 'string' in nm or 'band' in nm: edge_scale[m] = FAB['strap_pretension']
    elif 'under strip' in nm: edge_scale[m] = FAB['pretension']
    else: edge_scale[m] = FAB['pretension']
edge_rest = edge_rest * edge_scale
# drop degenerate/tiny edges (seam duplicates) - zero-rest constraints explode PBD
keep = edge_rest > 0.0
print('EDGES kept', int(keep.sum()), '/', len(edges), flush=True)
edges = edges[keep]; edge_rest = edge_rest[keep]
inv_mass = np.where(pin, 0.0, 1.0)
# weak elastic memory (recovery), applied ONCE per substep.
# v1 applied 1-3% x72/frame = rigid shell. This is ~0.9%/frame total.
# v4: NO rest hug, NO shape memory for fabric presets. Recovery comes only
# from elastic pre-tension through the constraint network + anchors, so cloth
# slides and peels freely; nothing glues it to the skin or its rest shape.
memory = np.full(N, FAB['memory'])
contact_mem = np.full(N, FAB['rest_hug'])
# per-particle fabric thickness offset held by the collision layers
# shell pieces are authored with an inner layer ~2mm off skin; thickness
# offset is fabric half-thickness, not the full seating clearance, or the
# collision layer inflates the garment off the body.
thick = np.array([CLEAR[PIECES[piece_id[i]]] for i in range(N)]) * 0.55 * FAB['thickness_scale']
thick = np.ascontiguousarray(thick, dtype=np.float64)
edge_limit = np.full(len(edges), FAB['stretch_limit'])
for i,nm in enumerate(PIECES):
    if 'strap' in nm or 'string' in nm or 'band' in nm:
        edge_limit[piece_id[edges[:,0]]==i] = 1.35
dt_frame = 1.0/FPS; SUB = 6; dt = dt_frame/SUB; ITER = 3  # dt=1/144  # CCD substeps: half-size steps, speculative midpoint check below
untied = False
contact = np.zeros(N, dtype=bool)

# Graph-colored Gauss-Seidel PBD: constraints sharing a vertex get
# different colors; each color solves exactly (disjoint verts, vectorized).
# Jacobi iteration (v1/v2 attempts) overshoots on dense meshes and explodes
# on snap-back; colored GS is the stable game-cloth standard.
bend_pairs = []
for i,o in enumerate(objs):
    o.data.calc_loop_triangles()
    lt = o.data.loop_triangles
    tri = np.empty(len(lt)*3, dtype=np.int64)
    lt.foreach_get('vertices', tri); tri = tri.reshape(-1,3)
    from collections import defaultdict
    emap = defaultdict(list)
    for a,b,c in tri:
        for u,v,w in ((a,b,c),(b,c,a),(c,a,b)):
            emap[(min(u,v),max(u,v))].append(w)
    for (u,v),ws in emap.items():
        if len(ws)==2 and ws[0]!=ws[1]:
            bend_pairs.append((starts[i]+ws[0], starts[i]+ws[1]))
bend = np.array(sorted(set(bend_pairs)), dtype=np.int64)
bend_rest = np.linalg.norm(rest[bend[:,0]]-rest[bend[:,1]], axis=1)
bk = bend_rest > 0.004
bend, bend_rest = bend[bk][::2], bend_rest[bk][::2]
print('BENDING constraints', len(bend), flush=True)
cons = np.vstack([edges, stitches, bend])
cons_rest = np.concatenate([edge_rest, stitch_rest, bend_rest])
# asymmetric fabric: stiff in stretch, soft in compression -> excess
# fabric buckles into wrinkles instead of stretching like rubber/glue.
cons_stiff = np.concatenate([np.full(len(edges), FAB['stretch']),
                             np.full(len(stitches), 0.95),
                             np.full(len(bend), FAB['bend'])])
cons_comp = np.concatenate([np.full(len(edges), FAB['compress']),
                            np.full(len(stitches), 0.60),
                            np.full(len(bend), FAB['bend'])])
GROUP_STIFF = {10:0.45,11:0.45,12:0.45,13:0.45}
for g,v in GROUP_STIFF.items():
    cons_stiff[len(edges):len(edges)+len(stitches)][stitch_group==g] = v
# strap/string/band edges stiffer than shell fabric
for i,nm in enumerate(PIECES):
    if 'strap' in nm or 'string' in nm or 'band' in nm:
        cons_stiff[:len(edges)][piece_id[edges[:,0]]==i] = 0.98
        cons_comp[:len(edges)][piece_id[edges[:,0]]==i] = FAB['compress']
cons_group = np.concatenate([np.full(len(edges), -1), stitch_group, np.full(len(bend), -2)])
vert_colors = [set() for _ in range(N)]
cons_color = np.zeros(len(cons), dtype=np.int64)
for ci in range(len(cons)):
    a, b = cons[ci]
    forbidden = vert_colors[a] | vert_colors[b]
    c = 0
    while c in forbidden: c += 1
    cons_color[ci] = c
    vert_colors[a].add(c); vert_colors[b].add(c)
NCOLORS = int(cons_color.max()) + 1
color_idx = [np.where(cons_color == c)[0] for c in range(NCOLORS)]
print('CONSTRAINTS', len(cons), 'COLORS', NCOLORS, flush=True)
cons_alive = np.ones(len(cons), dtype=bool)

import ctypes
_lib=ctypes.CDLL('/home/hatch/workspace/3d-show-casting/pond-undress/work/libcloth.so')
_lib.mesh_init.argtypes=[ctypes.c_void_p,ctypes.c_long,ctypes.c_void_p,ctypes.c_long,ctypes.c_double]
_lib.mesh_collide.argtypes=[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_long,ctypes.c_void_p,ctypes.c_void_p]
_lib.mesh_collide.restype=ctypes.c_long
_lib.self_collide.argtypes=[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_long,ctypes.c_double]
_lib.self_collide.restype=ctypes.c_long
# exact body-mesh collision grid (full tsuyu mesh, triangulated)
body.data.calc_loop_triangles()
_btri = np.empty(len(body.data.loop_triangles)*3, dtype=np.int64)
body.data.loop_triangles.foreach_get('vertices', _btri)
_btri = np.ascontiguousarray(_btri.reshape(-1,3))
_bverts_c = np.ascontiguousarray(body_base, dtype=np.float64)
_lib.mesh_init(_bverts_c.ctypes.data, len(body_base), _btri.ctypes.data, len(_btri), 0.025)
print('MESH COLLISION body tris', len(_btri), 'verts', len(body_base), flush=True)
coll_stats = {'mesh':0,'self':0,'ccd':0,'contact':0,'substeps':0}
_lib.solve.argtypes=[ctypes.c_void_p]*8+[ctypes.c_long,ctypes.c_long,ctypes.c_int]
_color_flat=np.concatenate(color_idx).astype(np.int64)
_color_off=np.zeros(NCOLORS+1,dtype=np.int64)
for _i,_ci in enumerate(color_idx): _color_off[_i+1]=_color_off[_i]+len(_ci)
_cons_c=np.ascontiguousarray(cons,dtype=np.int64)
_rest_c=np.ascontiguousarray(cons_rest,dtype=np.float64)
_stiff_c=np.ascontiguousarray(cons_stiff,dtype=np.float64)
_comp_c=np.ascontiguousarray(cons_comp,dtype=np.float64)
def solve_constraints():
    _lib.solve(pos.ctypes.data, _cons_c.ctypes.data, _rest_c.ctypes.data,
               _stiff_c.ctypes.data, _comp_c.ctypes.data,
               cons_alive.ctypes.data, inv_mass.ctypes.data,
               _color_flat.ctypes.data, _color_off.ctypes.data,
               NCOLORS, len(cons), ITER)

def simulate_frame(t):
    global untied, contact
    for i,(ti,reg,v) in enumerate(impulses):
        if t >= ti and i not in fired:
            fired.add(i); osc[reg][1] += v
    if t >= 999 and not untied:
        untied = True
        inv_mass[halter_only] = 1.0
        anchor_mask[halter_only] = False
        for nm in ('Pond halter strap L','Pond halter strap R',
                   'Pond bikini cup L (shell fit)','Pond bikini cup R (shell fit)'):
            i = PIECES.index(nm)
            contact_mem[starts[i]:starts[i]+counts[i]] = 0.0
            memory[starts[i]:starts[i]+counts[i]] = FAB['memory']
        print('UNTIE halter at', t, flush=True)
    if t >= 999:
        m = cons_alive & (cons_group == TEAR_GROUP)
        if m.any():
            d = np.linalg.norm(pos[cons[m,0]]-pos[cons[m,1]], axis=1)
            broken = np.where(m)[0][d > np.maximum(cons_rest[m]*FAB['tear_strain'], cons_rest[m]+0.020)]
            if len(broken):
                cons_alive[broken] = False
                print('TEAR broke', len(broken), 'at', round(t,2), 'remaining',
                      int((cons_alive&(cons_group==TEAR_GROUP)).sum()), flush=True)
    grabs = grab_state(t)
    grabbed = np.zeros(N, dtype=bool)
    for idx,w,_,_s in grabs: grabbed[idx[w>0.08]] = True
    squish_b = 0.0
    squish_butt = 0.0
    for sub in range(SUB):
        vel[:] += np.array([0,0,-9.8])*dt
        vel[:] *= (1.0 - 0.5*dt)
        prev[:] = pos
        pos[:] += vel*dt
        pos[inv_mass==0] = rest[inv_mass==0]
        solve_constraints()
        # SOFT ANCHOR TETHERS (v5): seam anchors pull toward rest with
        # compliance instead of hard pinning - no vertices stuck behind.
        if anchor_mask.any():
            _ad = rest[anchor_mask]-pos[anchor_mask]
            _sl = anchor_slack[anchor_mask]
            _ex = np.sign(_ad)*np.maximum(np.abs(_ad)-np.stack([_sl,_sl,_sl*0.35],axis=1),0.0)
            _ps=np.array([anchor_scale_piece(nm,t) for nm in PIECES]); _scale=_ps[piece_id]
            pos[anchor_mask] += _ex*np.array([0.16,0.16,0.28])[None,:]*_scale[anchor_mask][:,None]
        # STRAIN LIMITING (v5, PhysX/Vellum standard): fabric edges may
        # never exceed stretch_limit x rest; excess pull distributes to
        # neighbours/seams instead of opening holes. 3 colored passes.
        for _sl in range(1):
            _d = pos[edges[:,1]]-pos[edges[:,0]]
            _len = np.linalg.norm(_d,axis=1); _max = edge_rest*edge_limit
            _over = _len > _max
            if not _over.any(): break
            _corr = (_d[_over]/_len[_over][:,None])*((_len[_over]-_max[_over])*0.22)[:,None]
            _a,_b = edges[_over,0], edges[_over,1]
            _wa = inv_mass[_a]; _wb = inv_mass[_b]; _ws = np.maximum(_wa+_wb,1e-9)
            np.add.at(pos,_a,_corr*(_wa/_ws)[:,None]*2*0.5)
            np.add.at(pos,_b,-_corr*(_wb/_ws)[:,None]*2*0.5)
            pos[inv_mass==0]=rest[inv_mass==0]
        # fingertip hold applied after solve: hand grips fabric, tension
        # distributes through cloth on following substeps
        for idx, w, offv, gstr in grabs:
            target = rest[idx] + offv[None,:]
            pos[idx] += (target - pos[idx]) * (gstr*w*w)[:,None]
            pos[inv_mass==0] = rest[inv_mass==0]
        for _sl in range(1):
            _d = pos[edges[:,1]]-pos[edges[:,0]]
            _len = np.linalg.norm(_d,axis=1); _max = edge_rest*edge_limit
            _over = _len > _max
            if not _over.any(): break
            _corr = (_d[_over]/_len[_over][:,None])*((_len[_over]-_max[_over])*0.22)[:,None]
            _a,_b = edges[_over,0], edges[_over,1]
            _wa = inv_mass[_a]; _wb = inv_mass[_b]; _ws = np.maximum(_wa+_wb,1e-9)
            np.add.at(pos,_a,_corr*(_wa/_ws)[:,None])
            np.add.at(pos,_b,-_corr*(_wb/_ws)[:,None])
            pos[inv_mass==0]=rest[inv_mass==0]
        for _sl in range(1):
            _d = pos[edges[:,1]]-pos[edges[:,0]]
            _len = np.linalg.norm(_d,axis=1); _max = edge_rest*edge_limit
            _over = _len > _max
            if not _over.any(): break
            _corr = (_d[_over]/_len[_over][:,None])*((_len[_over]-_max[_over])*0.22)[:,None]
            _a,_b = edges[_over,0], edges[_over,1]
            _wa = inv_mass[_a]; _wb = inv_mass[_b]; _ws = np.maximum(_wa+_wb,1e-9)
            np.add.at(pos,_a,_corr*(_wa/_ws)[:,None])
            np.add.at(pos,_b,-_corr*(_wb/_ws)[:,None])
            pos[inv_mass==0]=rest[inv_mass==0]
        # weak elastic recovery, once per substep (not per iteration)
        pos[:] += (rest - pos) * memory[:,None]
        # --- collision stack v4 ---
        # 1) speculative CCD: fast particles whose swept midpoint penetrates
        #    skin are clamped at the midpoint, so pulls cannot tunnel cloth
        #    through the body between substeps.
        spd = np.linalg.norm(pos-prev, axis=1)
        fast_idx = np.where((spd > 0.012) & (inv_mass > 0))[0]
        if len(fast_idx):
            mid = (pos[fast_idx] + prev[fast_idx]) * 0.5
            mval, mnrm = sample_sdf(mid)
            hit = mval < thick[fast_idx]
            if hit.any():
                hi_ = fast_idx[hit]
                pos[hi_] = mid[hit] + mnrm[hit] * (thick[hi_] - mval[hit])[:,None]
                coll_stats['ccd'] += int(hit.sum())
        # 2) SDF broad phase (12mm grid, was 20mm) with per-particle fabric
        #    thickness offset instead of one flat clearance.
        val, nrm = sample_sdf(pos)
        pen = val < thick
        if pen.any():
            pos[pen] += nrm[pen] * (thick[pen] - val[pen])[:,None]
        # 3) exact body-mesh narrow phase for near-skin particles:
        #    point-triangle distance on the real mesh, no SDF grid error.
        near = np.where((val < thick + 0.002) & (inv_mass > 0))[0].astype(np.int64) if sub % 2 == 0 else np.empty(0,dtype=np.int64)
        if len(near):
            near = np.ascontiguousarray(near)
            coll_stats['mesh'] += _lib.mesh_collide(
                pos.ctypes.data, near.ctypes.data, len(near),
                thick.ctypes.data, inv_mass.ctypes.data)
        # 4) cloth self-collision: layers cannot pass through each other
        #    (cup over strap, panel fold over panel, untied drop onto band).
        if sub % 8 == 0:  # self-collision
            coll_stats['self'] += _lib.self_collide(
                pos.ctypes.data, rest.ctypes.data, inv_mass.ctypes.data, N, 0.0035)
        # 5) low-friction tangential contact: cloth slides along skin.
        #    Normal motion is free (peel), tangential keeps FAB friction
        #    factor (swim 0.92 = near-frictionless; v3 glued at 0.30).
        #    NO rest-hug pull for fabric presets (rest_hug=0).
        contact = (val < thick + 0.002) & ~grabbed & (inv_mass > 0)
        coll_stats['contact'] += int(contact.sum()); coll_stats['substeps'] += 1
        if contact.any():
            move = pos[contact] - prev[contact]
            n = nrm[contact]
            mn = np.sum(move*n, axis=1, keepdims=True)
            tang = move - mn*n
            pos[contact] = prev[contact] + mn*n + tang*FAB['friction_keep']
            if FAB['rest_hug'] > 0:
                pos[contact] += (rest[contact] - pos[contact]) * contact_mem[contact][:,None]
        pos[:,2] = np.maximum(pos[:,2], -0.17)
        vel[:] = (pos - prev)/dt
        vel[:] *= (1.0 - 1.2*dt)
        sp = np.linalg.norm(vel, axis=1)
        fast = sp > 4.5
        if fast.any(): vel[fast] *= (4.5/sp[fast])[:,None]
        if not np.isfinite(pos).all():
            bad = ~np.isfinite(pos).all(axis=1)
            pos[bad] = rest[bad]; vel[bad] = 0
            print('NAN GUARD reset', int(bad.sum()), flush=True)
        step_osc(dt)
    return squish_b, squish_butt

def metrics(t):
    val,_ = sample_sdf(pos)
    def piece_stats(nm):
        i = PIECES.index(nm); s,c = starts[i],counts[i]
        disp = np.linalg.norm(pos[s:s+c]-rest[s:s+c],axis=1)
        return disp.mean(), disp.max(), np.median(val[s:s+c])*1000, np.percentile(val[s:s+c],90)*1000
    d = np.linalg.norm(pos[edges[:,1]]-pos[edges[:,0]],axis=1)
    m = edge_rest > 0.010
    strain = d[m]/edge_rest[m]
    out = [f't={t:.2f} strain p99={np.percentile(strain,99):.2f} max={strain.max():.2f} '
           f'skin_min_mm={val.min()*1000:.1f} below_thick={int((val<thick-0.001).sum())} '
           f"coll mesh={coll_stats['mesh']} self={coll_stats['self']} ccd={coll_stats['ccd']}"]
    for _nm in ('Pond hip V strap L','Pond hip V strap R'):
        _i=PIECES.index(_nm); _m=piece_id[edges[:,0]]==_i
        _st=np.linalg.norm(pos[edges[_m,1]]-pos[edges[_m,0]],axis=1)/np.maximum(edge_rest[_m],1e-9)
        out.append(f'{_nm} strain mean{_st.mean():.2f} p90 {np.percentile(_st,90):.2f}')
    for nm in ('Pond bikini front panel (shell fit)','Pond bikini cup L (shell fit)',
               'Pond halter strap L','Pond underbust band front center',
               'Pond thong back strip (shell fit)','Pond hip V strap R'):
        dm,dx,sm,s9 = piece_stats(nm)
        out.append(f'{nm.split("Pond ")[1][:22]}: disp mean{dm:.3f}/max{dx:.3f} skin med{sm:.0f}mm p90 {s9:.0f}mm')
    return ' | '.join(out)


# ================= ALIVE LAYER =================
# Face morphs (her own keys), arm IK skinning (her own rig weights),
# breathing/sway. Captured before shape keys are cleared for render.
MORPH = {}
if body.data.shape_keys:
    _basis = np.empty(len(body.data.vertices)*3)
    body.data.shape_keys.key_blocks[0].data.foreach_get('co', _basis)
    _basis = _basis.reshape(-1,3)
    for _k in body.data.shape_keys.key_blocks[1:]:
        _arr = np.empty(len(body.data.vertices)*3)
        _k.data.foreach_get('co', _arr)
        MORPH[_k.name] = _arr.reshape(-1,3) - _basis
print('MORPHS captured', sorted(MORPH.keys()), flush=True)
# arm vertex weights from her rig groups
_WC_PATH='/home/hatch/workspace/3d-show-casting/pond-deeper/work/weights_cache.npz'
_WC=dict(np.load(_WC_PATH)) if os.path.exists(_WC_PATH) else {}
_WC_NEW={}
def save_weights_cache():
    if _WC_NEW and not os.path.exists(_WC_PATH):
        np.savez_compressed(_WC_PATH, **{**_WC, **_WC_NEW})
        print('WEIGHTS cache saved', len(_WC_NEW), flush=True)
def group_weights(obj, names):
    key=obj.name+'|'+','.join(names)
    if key in _WC: return _WC[key].astype(np.float64)
    if key in _WC_NEW: return _WC_NEW[key]
    w = np.zeros(len(obj.data.vertices))
    idx = {g.name:g.index for g in obj.vertex_groups}
    for nm in names:
        if nm not in idx: continue
        gi = idx[nm]
        for v in obj.data.vertices:
            for g in v.groups:
                if g.group == gi: w[v.index] = max(w[v.index], g.weight)
    _WC_NEW[key]=w
    return w
ARM = {}
for side in ('L','R'):
    sgn = 1.0 if side=='L' else -1.0
    ARM[side] = dict(
        shoulder=np.array([0.339*sgn,0.013,3.135]),
        elbow_rest=np.array([0.888*sgn,0.042,3.135]),
        wrist_rest=np.array([1.429*sgn,0.029,3.135]),
        w_bone_upper=group_weights(body,[f'upper_arm.{side}']),
        w_bone_fore=group_weights(body,[f'forearm.{side}']),
        w_bone_hand=group_weights(body,[f'hand.{side}']+[f'palm.0{i}.{side}' for i in range(1,5)]),
    )
    print('ARM',side,'upper verts',int((ARM[side]['w_bone_upper']>0.01).sum()),
          'fore verts',int((ARM[side]['w_bone_fore']>0.01).sum()),
          'hand verts',int((ARM[side]['w_bone_hand']>0.01).sum()),flush=True)
# finger chains from her own rig: joint heads + per-segment skin weights
_rig=bpy.data.objects['tsuyu rig']
FINGERS={}
for _side in ('L','R'):
    FINGERS[_side]=[]
    for _fname in ('thumb','f_index','f_middle','f_ring','f_pinky'):
        _segs=[]
        for _j in (1,2,3):
            _bn=f'{_fname}.0{_j}.{_side}'
            _head=np.array(_rig.data.bones[_bn].head_local)
            _w=group_weights(body,[_bn])
            _segs.append((_head,_w,np.where(_w>0.01)[0]))
        FINGERS[_side].append((_fname,_segs))
    print('FINGERS',_side,[(f,[len(x[2]) for x in segs]) for f,segs in FINGERS[_side]],flush=True)
LEG={}
for _side in ('L','R'):
    _sgn=1.0 if _side=='L' else -1.0
    LEG[_side]=dict(
        hip=np.array([0.272*_sgn,-0.037,2.081]),
        knee_rest=np.array([0.265*_sgn,-0.037,1.241]),
        ankle_rest=np.array([0.240*_sgn,0.098,0.174]),
        toe_rest=np.array([0.240*_sgn,-0.181,0.044]),
        w_thigh=group_weights(body,[f'thigh.{_side}']),
        w_shin=group_weights(body,[f'shin.{_side}',f'Knee.{_side}']),
        w_foot=group_weights(body,[f'foot.{_side}']),
        w_toe=group_weights(body,[f'toe.{_side}']),
    )
    print('LEG',_side,'thigh',int((LEG[_side]['w_thigh']>0.01).sum()),
          'shin',int((LEG[_side]['w_shin']>0.01).sum()),
          'foot',int((LEG[_side]['w_foot']>0.01).sum()),
          'toe',int((LEG[_side]['w_toe']>0.01).sum()),flush=True)
save_weights_cache()
def finger_curl(t,side):
    # Returns (curls dict 0=open..1=fist, spread_scale).
    # L hand: count 1-5 (fist -> thumb,index,middle,ring,pinky extend),
    # pinch, grip squeeze, ripple wave, hair comb, overhead grip,
    # crouch open balance, blow-kiss open + wave ripple.
    names=['thumb','f_index','f_middle','f_ring','f_pinky']
    ph=0.0 if side=='L' else 1.7
    curls={}; spread=0.6
    for i,fname in enumerate(names):
        curls[fname]=0.22+0.14*math.sin(t*2.2+i*0.9+ph)
    if side=='R':
        grip=envelope(t,11.5,12.0,12.9,13.4)*0.55+envelope(t,13.4,13.8,14.6,15.0)*0.45
        for fname in names: curls[fname]=max(curls[fname],grip)
        crouch=envelope(t,14.9,15.3,15.5,15.9)
        for fname in names: curls[fname]=curls[fname]*(1-crouch)+0.14*crouch
        spread=0.6+0.5*crouch
        return {k:min(max(v,0.0),1.0) for k,v in curls.items()}, spread
    # count: fist then extend one by one
    fist=envelope(t,1.85,2.15,4.05,4.25)
    if fist>0:
        for i,fname in enumerate(names):
            ext=smooth(2.30+i*0.35,2.48+i*0.35,t)
            c=0.95*(1-ext)+0.06*ext
            curls[fname]=curls[fname]*(1-fist)+c*fist
        spread=0.6+0.9*fist*smooth(3.6,4.0,t)
    # pinch thumb+index, others folded
    pinch=envelope(t,4.15,4.40,4.65,4.90)
    if pinch>0:
        rub=0.10*math.sin(t*10.0)
        tgt={'thumb':0.80+rub,'f_index':0.82-rub,'f_middle':0.92,'f_ring':0.94,'f_pinky':0.95}
        for fname in names: curls[fname]=curls[fname]*(1-pinch)+tgt[fname]*pinch
        spread=0.5
    # grip squeeze x2
    grip=envelope(t,4.85,5.05,5.45,5.70)
    if grip>0:
        sq=0.78+0.20*math.sin((t-4.85)*9.0)
        base={'thumb':0.55,'f_index':0.75,'f_middle':0.90,'f_ring':0.95,'f_pinky':1.0}
        for fname in names: curls[fname]=max(curls[fname]*(1-grip),base[fname]*sq*grip+curls[fname]*(1-grip))
        spread=0.4
    # ripple wave (finger wave) after grip and at final wave
    for (a,b) in ((5.55,6.15),(16.55,17.0)):
        rip=envelope(t,a,a+0.15,b-0.15,b+0.05)
        if rip>0:
            for i,fname in enumerate(names):
                c=0.10+0.55*max(0.0,math.sin((t-a)*11.0-i*1.1))
                curls[fname]=curls[fname]*(1-rip)+c*rip
            spread=1.3
    # hair tuck comb then flip open
    tuck=envelope(t,5.95,6.20,6.45,6.75)
    if tuck>0:
        tgt={'thumb':0.35,'f_index':0.18,'f_middle':0.22,'f_ring':0.30,'f_pinky':0.38}
        for fname in names: curls[fname]=curls[fname]*(1-tuck)+tgt[fname]*tuck
        spread=0.9
    # overhead grip / dance hip grip
    oh=envelope(t,11.5,12.0,12.9,13.4)*0.55+envelope(t,13.4,13.8,14.6,15.0)*0.45
    for fname in names: curls[fname]=max(curls[fname],oh)
    # crouch open balance fingers
    crouch=envelope(t,14.9,15.3,15.5,15.9)
    if crouch>0:
        for i,fname in enumerate(names):
            curls[fname]=curls[fname]*(1-crouch)+(0.10+0.05*i)*crouch
        spread=1.4
    # blow kiss: soft to mouth, open extend
    kiss=envelope(t,15.95,16.20,16.45,16.70)
    if kiss>0:
        for fname in names: curls[fname]=curls[fname]*(1-kiss)+0.06*kiss
        spread=1.2
    return {k:min(max(v,0.0),1.0) for k,v in curls.items()}, spread

def rot_about(pts, center, axis, angle, weights):
    # Rodrigues, angle scaled by skin weight (smooth joint falloff)
    a = np.asarray(axis,dtype=float); n=np.linalg.norm(a)
    if n<1e-9 or abs(angle)<1e-9: return pts
    a=a/n; rel=pts-center
    th=angle*weights
    cos=np.cos(th)[:,None]; sin=np.sin(th)[:,None]
    cross=np.cross(np.broadcast_to(a,rel.shape),rel)
    dot=np.sum(rel*a,axis=1,keepdims=True)
    return center + rel*cos + cross*sin + a*dot*(1-cos)
def axis_angle(d0,d1):
    d0=d0/np.linalg.norm(d0); d1=d1/np.linalg.norm(d1)
    ax=np.cross(d0,d1); s=np.linalg.norm(ax)
    if s<1e-9: return np.array([0,0,1.0]),0.0
    return ax/s, math.atan2(s,float(np.dot(d0,d1)))
def rot_mat(axis, angle):
    a=np.asarray(axis,dtype=float); a=a/max(np.linalg.norm(a),1e-9)
    K=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]])
    return np.eye(3)+math.sin(angle)*K+(1-math.cos(angle))*(K@K)
def pose_arm(pts, side, hand_target, pole, t=0.0):
    # Proper linear blend skinning: per-bone weights, bone matrices
    # composed shoulder->elbow, remainder weight = identity (torso).
    A=ARM[side]; S=A['shoulder']
    L1=np.linalg.norm(A['elbow_rest']-S); L2=np.linalg.norm(A['wrist_rest']-A['elbow_rest'])
    to_hand=hand_target-S; dist=min(np.linalg.norm(to_hand), (L1+L2)*0.985)
    dir_h=to_hand/np.linalg.norm(to_hand)
    cos_a=(L1*L1+dist*dist-L2*L2)/(2*L1*dist); cos_a=max(-1,min(1,cos_a))
    sin_a=math.sqrt(max(0,1-cos_a*cos_a))
    pole_dir=pole-dir_h*np.dot(pole,dir_h); pole_dir/=max(np.linalg.norm(pole_dir),1e-9)
    elbow=S+dir_h*(L1*cos_a)+pole_dir*(L1*sin_a)
    wrist=S+dir_h*dist
    ax,ang=axis_angle(A['elbow_rest']-S, elbow-S)
    R1=rot_mat(ax,ang)
    d_fore_now=R1@(A['wrist_rest']-A['elbow_rest'])
    ax2,ang2=axis_angle(d_fore_now, wrist-elbow)
    R2=rot_mat(ax2,ang2)@R1
    # transforms: upper rotates about shoulder; fore/hand rotate about
    # elbow with composed rotation, elbow itself carried by R1
    p_upper=S+(pts-S)@R1.T
    p_fore=elbow+(pts-A['elbow_rest'])@R2.T
    wu=A['w_bone_upper'][:,None]; wf=A['w_bone_fore'][:,None]; wh=A['w_bone_hand'][:,None]
    wsum=wu+wf+wh
    # identity remainder only for shoulder blend (upper-arm verts);
    # forearm/hand verts must NOT blend back to T-pose (streak glitch)
    wi=np.clip(1-wsum,0,1)
    wi[(wf+wh)[:,0]>0.01]=0.0
    denom=np.maximum(wu+wf+wh+wi,1e-9)
    out=(pts*wi + p_upper*wu + p_fore*(wf+wh))/denom
    # fingers: curl each segment about its own joint (rest space), then
    # carry through the same forearm/hand transform. Joint angles within
    # human ranges (knuckle<=~55deg, middle<=~65, tip<=~45 at full grip).
    sgn=1.0 if side=='L' else -1.0
    curls,spread_scale=finger_curl(t,side)
    for fi,(fname,segs) in enumerate(FINGERS[side]):
        c=curls[fname]
        angs=[0.95*c,1.15*c,0.75*c]
        if fname=='thumb': angs=[0.55*c,0.70*c,0.55*c]
        axis=np.array([0.0,sgn,0.0]) if fname!='thumb' else np.array([0.55*sgn,0.85,0.0])
        spread=(fi-2)*0.055*spread_scale*(1.0-c)
        allidx=np.unique(np.concatenate([segs[j][2] for j in range(3)]))
        if len(allidx)==0: continue
        pos_of={v:i for i,v in enumerate(allidx)}
        # base = hand transform (NOT T-pose identity, which stretched
        # finger triangles across the body in stills v1)
        out[allidx]=elbow+(pts[allidx]-A['elbow_rest'])@R2.T
        cur=pts[allidx].copy(); lvl=[cur]
        ones=np.ones(len(allidx))
        for j in range(3):
            head=segs[j][0]
            if j==0 and spread: cur=rot_about(cur,head,np.array([0,0,1.0]),spread,ones)
            cur=rot_about(cur,head,axis,angs[j],ones)
            lvl.append(cur)
        for j in range(3):
            head,w,idx=segs[j]
            if len(idx)==0: continue
            sub=np.array([pos_of[v] for v in idx])
            posed=elbow+(lvl[j+1][sub]-A['elbow_rest'])@R2.T
            wj=np.clip(w[idx],0,1)[:,None]
            out[idx]=out[idx]*(1-wj)+posed*wj
    return out, wrist
def blend_pose(t, keys):
    # keys: [(time, vec)] smoothstep interpolation, human ease in/out
    if t<=keys[0][0]: return keys[0][1].copy()
    for k in range(len(keys)-1):
        t0,v0=keys[k]; t1,v1=keys[k+1]
        if t0<=t<=t1:
            u=smooth(t0,t1,t); return v0*(1-u)+v1*u
    return keys[-1][1].copy()
def blend_scalar(t,keys):
    if t<=keys[0][0]: return keys[0][1]
    for k in range(len(keys)-1):
        t0,v0=keys[k]; t1,v1=keys[k+1]
        if t0<=t<=t1:
            u=smooth(t0,t1,t); return v0*(1-u)+v1*u
    return keys[-1][1]
def root_motion(t):
    # hips/torso: heel-raise lift, weight shifts, step, pivot yaw,
    # stretch bend/twist, dance sway/bob, crouch drop.
    heel=envelope(t,6.55,6.85,6.95,7.15)+envelope(t,7.15,7.40,7.50,7.75)
    up=0.075*min(heel,1.0)+0.035*envelope(t,11.5,12.0,12.9,13.4)
    hipx=0.055*envelope(t,7.85,8.15,8.95,9.25)          # weight onto L for R point
    hipx+=0.045*envelope(t,8.55,8.80,9.05,9.30)         # foot-roll weight shift
    fwd=0.10*envelope(t,9.45,9.85,10.05,10.45)          # step forward
    drop=0.05*envelope(t,9.45,9.85,10.05,10.45)+0.04*envelope(t,10.55,10.95,11.15,11.50)
    yaw=0.55*envelope(t,10.55,11.00,11.15,11.55)        # pivot turn and back
    dance=envelope(t,13.35,13.70,14.55,14.90)
    bob=0.030*abs(math.sin((t-13.35)*6.9))*dance
    crouch=envelope(t,14.90,15.35,15.50,15.95)
    drop+=0.38*crouch; back=0.18*crouch
    pitch=-0.13*envelope(t,11.55,11.95,12.15,12.45)     # overhead arch
    pitch+=0.20*envelope(t,12.55,12.85,13.05,13.35)     # forward fold release
    pitch+=0.36*crouch                                   # crouch torso forward
    roll=0.30*math.sin((t-11.9)*3.6)*envelope(t,11.9,12.2,12.8,13.2)  # side bends
    twist=0.32*math.sin((t-12.1)*3.2)*envelope(t,12.1,12.4,12.9,13.3)
    twist+=0.16*math.sin((t-13.35)*6.9+0.8)*dance       # dance shoulder/hip counter
    return dict(up=up+bob,drop=drop,back=back,fwd=fwd,hipx=hipx,yaw=yaw,
                pitch=pitch,roll=roll,twist=twist,dance=dance,crouch=crouch)
def leg_state(t):
    # ankle targets + foot pitch (toe-down +), roll, yaw, toe bend, ground-pivot amt
    aL=np.array([0.240,0.098,0.174]); aR=np.array([-0.240,0.098,0.174])
    heel_up=np.array([0,0.035,0.110])
    L=blend_pose(t,[(0,aL),(6.5,aL),(6.85,aL+heel_up),(7.10,aL+heel_up*0.25),
      (7.40,aL+heel_up),(7.70,aL),(8.6,aL),(9.3,aL),(10.5,aL),
      (11.0,aL+np.array([0,0.02,0.05])),(11.5,aL),(11.9,aL+heel_up*0.45),
      (13.3,aL),(13.75,aL+np.array([0.30,-0.05,0.16])),(14.05,aL+np.array([0.30,-0.05,0.0])),
      (14.35,aL+np.array([0.12,0,0.14])),(14.65,aL),(15.0,aL+heel_up*0.4),
      (15.9,aL),(17.0,aL)])
    R=blend_pose(t,[(0,aR),(6.5,aR),(6.85,aR+heel_up),(7.10,aR+heel_up*0.25),
      (7.40,aR+heel_up),(7.70,aR),(8.05,aR+np.array([0.02,-0.40,0.30])),
      (8.45,aR+np.array([0.02,-0.44,0.12])),(8.70,aR+np.array([0.02,-0.44,0.20])),
      (8.95,aR),(9.45,aR),(9.80,aR+np.array([0,-0.28,0.24])),
      (10.05,aR+np.array([0,-0.46,0.0])),(10.35,aR+np.array([0,-0.46,0.0])),
      (10.60,aR+np.array([0,-0.20,0.22])),(10.85,aR),(11.05,aR+np.array([0.16,-0.18,0.24])),
      (11.30,aR+np.array([-0.06,-0.28,0.0])),(11.60,aR),(11.9,aR+heel_up*0.45),
      (13.3,aR),(13.9,aR),(14.25,aR+np.array([-0.30,-0.05,0.16])),
      (14.55,aR+np.array([-0.30,-0.05,0.0])),(14.80,aR),(15.0,aR+heel_up*0.4),
      (15.9,aR),(17.0,aR)])
    pitchL=blend_scalar(t,[(0,0),(6.5,0),(6.85,0.52),(7.10,0.13),(7.40,0.52),(7.70,0),
      (10.8,0),(11.05,0.30),(11.5,0),(11.9,0.24),(13.3,0),(13.75,0.45),(14.05,0.05),
      (14.35,0.40),(14.65,0),(15.1,0.22),(15.9,0),(17,0)])
    pitchR=blend_scalar(t,[(0,0),(6.5,0),(6.85,0.52),(7.10,0.13),(7.40,0.52),(7.70,0),
      (8.05,0.88),(8.45,0.42),(8.70,0.60),(8.95,0),(9.45,0),(9.80,0.55),
      (10.05,0.03),(10.35,0.03),(10.60,0.50),(10.85,0),(11.05,0.55),(11.30,0.05),
      (11.60,0),(11.9,0.24),(13.3,0),(14.25,0.45),(14.55,0.05),(14.80,0),
      (15.1,0.22),(15.9,0),(17,0)])
    toeL=blend_scalar(t,[(0,0),(6.85,-0.25),(7.10,0.15),(7.40,-0.25),(7.70,0),
      (13.75,-0.30),(14.05,0.25),(15.1,-0.15),(15.9,0),(17,0)])
    toeR=blend_scalar(t,[(0,0),(6.85,-0.25),(7.40,-0.25),(7.70,0),(8.05,-0.35),
      (8.45,0.75),(8.60,0.10),(8.75,0.75),(8.95,0),(9.80,-0.30),(10.05,0.20),
      (11.05,-0.30),(14.25,-0.30),(14.55,0.25),(15.1,-0.15),(15.9,0),(17,0)])
    rollL=blend_scalar(t,[(0,0),(8.55,0),(8.85,0.16),(9.10,-0.14),(9.35,0),(17,0)])
    rollR=blend_scalar(t,[(0,0),(8.55,0),(8.85,-0.10),(9.10,0.12),(9.35,0),(17,0)])
    yawL=blend_scalar(t,[(0,0),(10.55,0),(11.05,0.55),(11.30,0.55),(11.60,0),(17,0)])
    yawR=blend_scalar(t,[(0,0),(10.55,0),(11.05,0.30),(11.30,0.55),(11.60,0),(17,0)])
    gndL=blend_scalar(t,[(0,0.85),(6.5,0.85),(7.7,0.85),(10.8,0.85),(11.05,0.9),
      (11.9,0.85),(13.5,0.85),(13.75,0.0),(14.05,0.85),(14.35,0.0),(14.65,0.85),(17,0.85)])
    gndR=blend_scalar(t,[(0,0.85),(6.5,0.85),(7.7,0.85),(7.9,0.0),(8.8,0.0),(8.95,0.85),
      (9.6,0.0),(10.05,0.85),(10.5,0.0),(10.85,0.85),(11.05,0.0),(11.30,0.85),
      (13.9,0.85),(14.25,0.0),(14.55,0.85),(17,0.85)])
    return {'L':dict(ankle=L,pitch=pitchL,toe=toeL,roll=rollL,yaw=yawL,gnd=gndL),
            'R':dict(ankle=R,pitch=pitchR,toe=toeR,roll=rollR,yaw=yawR,gnd=gndR)}
def pose_leg(pts,side,t,weights=None):
    # Two-bone IK thigh/shin on her own rig weights + foot pitch/roll/yaw
    # about ankle or ground toe-ball pivot + toe-joint bend. Boots get the
    # same treatment with transferred weights, so heel raise / point /
    # toe flex read through the boot (feet are inside boots in this outfit).
    G=LEG[side]; st=leg_state(t)[side]; rm=root_motion(t)
    if weights is None:
        wt,ws,wf,wtoe=G['w_thigh'],G['w_shin'],G['w_foot'],G['w_toe']
    else:
        wt,ws,wf,wtoe=weights
    Hrest=G['hip']
    H=Hrest+np.array([rm['hipx'],rm['back']-rm['fwd'],rm['up']-rm['drop']])
    cy,sy=math.cos(rm['yaw']),math.sin(rm['yaw'])
    H=np.array([H[0]*cy-H[1]*sy,H[0]*sy+H[1]*cy,H[2]])
    L1=np.linalg.norm(G['knee_rest']-Hrest); L2=np.linalg.norm(G['ankle_rest']-G['knee_rest'])
    A=st['ankle']
    to_a=A-H; dist=min(np.linalg.norm(to_a),(L1+L2)*0.995)
    dir_a=to_a/np.linalg.norm(to_a)
    cos_a=max(-1,min(1,(L1*L1+dist*dist-L2*L2)/(2*L1*dist)))
    sin_a=math.sqrt(max(0,1-cos_a*cos_a))
    pole=np.array([0.0,-1.0,0.15])  # knees forward
    pole_dir=pole-dir_a*np.dot(pole,dir_a); pole_dir/=max(np.linalg.norm(pole_dir),1e-9)
    knee=H+dir_a*(L1*cos_a)+pole_dir*(L1*sin_a)
    ankle=H+dir_a*dist
    ax,ang=axis_angle(G['knee_rest']-Hrest,knee-H); R1=rot_mat(ax,ang)
    d_shin_now=R1@(G['ankle_rest']-G['knee_rest'])
    ax2,ang2=axis_angle(d_shin_now,ankle-knee); R2=rot_mat(ax2,ang2)@R1
    p_thigh=H+(pts-Hrest)@R1.T
    p_shin=knee+(pts-G['knee_rest'])@R2.T
    wtu,wsu,wfu,wtu2=wt[:,None],ws[:,None],wf[:,None],wtoe[:,None]
    wsum=wtu+wsu+wfu+wtu2
    wi=np.clip(1-wsum,0,1); wi[(wsu+wfu+wtu2)[:,0]>0.01]=0.0
    denom=np.maximum(wsum+wi,1e-9)
    out=(pts*wi+p_thigh*wtu+p_shin*(wsu+wfu+wtu2))/denom
    # foot orientation about pivot (ground toe-ball when planted/heel raise)
    ground_pivot=np.array([ankle[0],ankle[1]-0.52,-0.187])
    pivot=ankle*(1-st['gnd'])+ground_pivot*st['gnd']
    Rf=rot_mat(np.array([0,0,1.0]),st['yaw'])@rot_mat(np.array([1.0,0,0]),st['pitch'])@rot_mat(np.array([0,1.0,0]),st['roll'])
    wfoot=np.clip(wf+wtoe,0,1)[:,None]
    if wfoot.max()>0.01 and (abs(st['pitch'])>1e-4 or abs(st['roll'])>1e-4 or abs(st['yaw'])>1e-4):
        p_foot=pivot+(p_shin-pivot)@Rf.T
        out=out*(1-wfoot)+p_foot*wfoot
    # toe bend about posed toe joint
    if abs(st['toe'])>1e-4 and wtoe.max()>0.01:
        toe_joint_shin=knee+(G['toe_rest']-G['knee_rest'])@R2.T
        toe_joint=pivot+(toe_joint_shin-pivot)@Rf.T
        Rt=rot_mat(np.array([1.0,0,0]),st['toe'])
        p_toe=toe_joint+(out-toe_joint)@Rt.T
        w2=np.clip(wtoe,0,1)[:,None]
        out=out*(1-w2)+p_toe*w2
    return out
def hand_targets(t):
    swayx=0.025*math.sin(t*1.35)
    hipL=np.array([0.40,-0.10,2.42]); hipR=np.array([-0.40,-0.10,2.42])
    outL=np.array([0.52,-0.18,2.50]); outR=np.array([-0.52,-0.18,2.50])
    L=blend_pose(t,[(0,hipL),(1.8,hipL),(2.2,np.array([0.74,-0.58,3.32])),
      (4.05,np.array([0.74,-0.58,3.32])),(4.45,np.array([0.62,-0.62,3.28])),
      (5.05,np.array([0.68,-0.60,3.24])),(5.70,np.array([0.70,-0.56,3.34])),
      (6.15,np.array([0.34,-0.16,3.80])),(6.50,np.array([0.58,-0.28,3.62])),
      (6.90,outL),(7.70,outL),(8.10,hipL),(9.40,hipL),
      (9.85,np.array([0.55,-0.30,2.70])),(10.35,hipL),
      (10.90,np.array([0.58,-0.25,2.75])),(11.45,hipL),
      (11.85,np.array([0.27,-0.14,4.12])),(12.90,np.array([0.27,-0.14,4.12])),
      (13.40,hipL),(14.70,hipL),(15.25,np.array([0.46,-0.62,2.48])),
      (15.85,hipL),(16.15,np.array([0.10,-0.40,3.42])),
      (16.50,np.array([0.34,-0.68,3.46])),(16.75,np.array([0.56,-0.32,3.62])),
      (17.0,np.array([0.58,-0.30,3.64]))])
    R=blend_pose(t,[(0,hipR),(6.50,hipR),(6.90,outR),(7.70,outR),(8.10,hipR),
      (9.40,hipR),(9.85,np.array([-0.55,0.05,2.55])),(10.35,hipR),
      (10.90,np.array([-0.58,-0.25,2.75])),(11.45,hipR),
      (11.85,np.array([-0.27,-0.14,4.12])),(12.90,np.array([-0.27,-0.14,4.12])),
      (13.40,hipR),(14.70,hipR),(15.25,np.array([-0.46,-0.62,2.48])),
      (15.85,hipR),(17.0,hipR)])
    rm=root_motion(t)
    # hands ride hips/torso: root offset + pivot yaw + stretch side-bend shift
    off=np.array([rm['hipx']+swayx,rm['back']-rm['fwd'],rm['up']-rm['drop']+0.010*math.sin(t*2.7)])
    bend_shift=np.array([0.55*rm['roll'],0,0])*envelope(t,11.6,12.0,12.9,13.3)
    cy,sy=math.cos(rm['yaw']*0.92),math.sin(rm['yaw']*0.92)
    def xform(v):
        v=v+off+bend_shift
        return np.array([v[0]*cy-v[1]*sy,v[0]*sy+v[1]*cy,v[2]])
    L=xform(L); R=xform(R+np.array([0,0,0.010*math.sin(t*2.7+1.2)]))
    oh=envelope(t,11.5,11.9,12.9,13.3)
    pole_L=np.array([1.0,0.55,-0.20])*(1-oh)+np.array([1.0,0.75,0.35])*oh
    pole_R=np.array([-1.0,0.55,-0.20])*(1-oh)+np.array([-1.0,0.75,0.35])*oh
    return L,R,pole_L,pole_R

def face_values(t):
    vals={}
    talk=(envelope(t,0.2,0.6,1.6,1.95)+envelope(t,5.7,6.0,6.5,6.85)
          +envelope(t,8.9,9.2,9.35,9.6)+envelope(t,16.55,16.75,16.95,17.05))
    if talk>0:
        vals['mouth-a']=talk*max(0,math.sin(t*9.0))*0.55
        vals['mouth-e']=talk*max(0,math.sin(t*9.0+2.1))*0.40
        vals['mouth-o']=talk*max(0,math.sin(t*9.0+4.2))*0.35
    # counting mouth pulses, one per finger
    for i in range(5):
        vals['mouth-a']=max(vals.get('mouth-a',0),0.55*math.exp(-((t-(2.42+i*0.35))/0.11)**2))
    look=math.sin(t*0.8)
    vals['eyes-look-left']=max(0,look)*0.45*envelope(t,0,0.3,1.7,2.0)
    vals['eyes-look-right']=max(0,-look)*0.45*envelope(t,0,0.3,1.7,2.0)
    vals['eyes-look-right']=max(vals.get('eyes-look-right',0),0.55*envelope(t,2.1,2.4,5.6,6.0))
    vals['eyes-look-down']=(0.75*envelope(t,6.6,7.0,9.0,9.4)
                            +0.45*envelope(t,14.95,15.3,15.55,15.9))
    vals['eyes-look-up']=0.55*envelope(t,11.6,12.0,12.9,13.3)
    vals['mouth-smile']=0.40+0.30*envelope(t,3.8,4.2,5.4,5.9)+0.30*smooth(15.9,16.4,t)
    vals['mouth-grin']=(0.40*envelope(t,6.15,6.45,6.8,7.1)
                        +0.45*envelope(t,13.45,13.8,14.6,15.0)
                        +0.30*envelope(t,10.9,11.2,11.5,11.8))
    vals['brows-upper']=(0.35*envelope(t,3.7,4.05,4.4,4.8)
                         +0.40*envelope(t,14.95,15.3,15.55,15.9)
                         +0.30*smooth(15.9,16.4,t))
    vals['brows-cheerful']=0.30+0.18*math.sin(t*0.8+0.6)
    # blow kiss pucker then wink (left eye) at the wave
    kiss=envelope(t,16.0,16.25,16.45,16.70)
    if kiss>0:
        vals['mouth-o']=max(vals.get('mouth-o',0),0.85*kiss)
        vals['mouth-u']=0.70*kiss
    wink=envelope(t,16.55,16.70,16.85,17.0)
    if wink>0:
        vals['eye-blink-left']=0.95*wink
        vals['mouth-grin']=max(vals.get('mouth-grin',0),0.45*wink)
    bt=t%2.9
    vals['Blink']=math.exp(-((bt-0.12)/0.05)**2)
    return {k:min(v,1.0) for k,v in vals.items() if k in MORPH and abs(v)>0.001}

def head_pose(t):
    yaw=(0.22*math.sin(t*0.8)*envelope(t,0,0.3,1.7,2.05)
         +0.38*envelope(t,2.1,2.45,5.55,5.95)      # watch counting/pinch hand
         +0.30*envelope(t,6.05,6.30,6.55,6.90)     # hair tuck tilt toward hand
         -0.25*envelope(t,10.7,11.05,11.35,11.70)  # glance back on pivot
         +0.18*math.sin((t-13.35)*6.9)*envelope(t,13.4,13.75,14.55,14.9))
    pitch=(0.30*envelope(t,6.6,7.0,9.0,9.4)        # look down at feet
           -0.28*envelope(t,11.6,12.0,12.9,13.3)   # look up in stretch
           +0.10*envelope(t,14.95,15.3,15.55,15.9) # crouch, eyes to camera-ish
           +0.08*envelope(t,2.1,2.45,5.55,5.95))
    return yaw,pitch

def hip_shift(t):
    dance=envelope(t,13.35,13.70,14.55,14.90)
    return (0.035*math.sin(t*1.35)*(1-dance)
            +0.085*math.sin((t-13.35)*6.9)*dance)

def deform_body(pts,t,head=True):
    # ONE deformation field for body, cloth and hair: whatever the body
    # does (breath, hip sway, shoulder counter, spine twist, head turn)
    # cloth and hair do identically, so they stay seated/attached and
    # cannot phase through skin from animation mismatch. Cloth physics
    # and collision run in rest space; this field carries the result.
    bd=pts.copy()
    breath=0.007*math.sin(t*1.9)
    chest=np.exp(-((bd[:,2]-2.95)/0.28)**2)
    bd[:,1]-=breath*chest*(bd[:,1]<0)
    hs=hip_shift(t)
    hipw=np.exp(-((bd[:,2]-2.25)/0.45)**2)
    bd[:,0]+=hs*hipw
    upper=np.clip((bd[:,2]-2.45)/0.75,0,1); upper=upper*upper*(3-2*upper)
    bd[:,0]-=hs*0.55*upper
    ang=(0.05*math.sin(t*1.35+0.9)+root_motion(t)['twist'])*upper
    ca,sa=np.cos(ang),np.sin(ang)
    x,y=bd[:,0].copy(),bd[:,1].copy()
    bd[:,0]=x*ca-y*sa; bd[:,1]=x*sa+y*ca
    # root motion (crouch/step/pivot/stretch/dance) weighted by height so
    # hips, torso, cloth and hair move as one; legs/feet are IK-planted after.
    rm=root_motion(t)
    hipw2=np.clip((bd[:,2]-1.85)/0.45,0,1); hipw2=hipw2*hipw2*(3-2*hipw2)
    bd[:,0]+=rm['hipx']*hipw2
    bd[:,1]+=(rm['back']-rm['fwd'])*hipw2
    bd[:,2]+=(rm['up']-rm['drop'])*hipw2
    if abs(rm['yaw'])>1e-4:
        ay=rm['yaw']*hipw2; cy,sy=np.cos(ay),np.sin(ay)
        x,y=bd[:,0].copy(),bd[:,1].copy()
        bd[:,0]=x*cy-y*sy; bd[:,1]=x*sy+y*cy
    if abs(rm['pitch'])>1e-4 or abs(rm['roll'])>1e-4:
        piv2=np.array([rm['hipx'],rm['back']-rm['fwd'],2.15+rm['up']-rm['drop']])
        rel=bd-piv2
        ap=rm['pitch']*upper; cp,sp=np.cos(ap),np.sin(ap)
        y,z=rel[:,1].copy(),rel[:,2].copy()
        rel[:,1]=y*cp-z*sp; rel[:,2]=y*sp+z*cp
        ar=rm['roll']*upper; cr,sr=np.cos(ar),np.sin(ar)
        x,z=rel[:,0].copy(),rel[:,2].copy()
        rel[:,0]=x*cr+z*sr; rel[:,2]=-x*sr+z*cr
        bd=piv2+rel
    if head:
        yaw,pitch=head_pose(t)
        hw=np.clip((bd[:,2]-3.30)/0.25,0,1); hw=hw*hw*(3-2*hw)
        piv=np.array([rm['hipx'],rm['back']-rm['fwd'],3.42+rm['up']-rm['drop']])
        rel=bd-piv
        cy,sy=np.cos(yaw*hw),np.sin(yaw*hw)
        x,y=rel[:,0].copy(),rel[:,1].copy()
        rel[:,0]=x*cy-y*sy; rel[:,1]=x*sy+y*cy
        cp,sp=np.cos(pitch*hw),np.sin(pitch*hw)
        y,z=rel[:,1].copy(),rel[:,2].copy()
        rel[:,1]=y*cp-z*sp; rel[:,2]=y*sp+z*cp
        bd=piv+rel
    return bd
def jiggle_follow(pts):
    # cloth near breast/butt rides the same jiggle oscillators as skin
    disp=np.zeros_like(pts)
    for k,(c,sg) in REGIONS.items():
        if abs(osc[k][0])>1e-5:
            w=np.exp(-(np.linalg.norm(pts-c,axis=1)/sg)**2)
            nrm=(pts-c)/np.maximum(np.linalg.norm(pts-c,axis=1,keepdims=True),1e-9)
            disp+=nrm*(osc[k][0]*w)[:,None]
    return disp
def alive_body(t, squish_b, squish_butt):
    bd=body_displaced(squish_b,squish_butt)
    for nm,v in face_values(t).items():
        bd=bd+MORPH[nm]*v
    bd=deform_body(bd,t,head=True)
    L,R,pL,pR=hand_targets(t)
    bd,_=pose_arm(bd,'L',L,pL,t)
    bd,_=pose_arm(bd,'R',R,pR,t)
    bd=pose_leg(bd,'L',t)
    bd=pose_leg(bd,'R',t)
    return bd

HAIR_BASE=None; BOOT_BASE=None
def hair_posed(t):
    # hair rigidly follows head field at scalp, lag/overshoot grows toward
    # the ends (secondary motion), never detaches from head.
    hb=deform_body(HAIR_BASE,t,head=True)
    loose=np.clip((3.65-HAIR_BASE[:,2])/0.9,0,1)**1.5
    lagx=0.022*math.sin(t*1.35-0.85)+0.012*math.sin(t*0.8-0.7)
    lagy=0.010*math.sin(t*1.9-0.6)
    flip=envelope(t,6.35,6.60,7.05,7.45)
    lagx+=0.075*math.sin((t-6.35)*7.5)*flip   # hair flip overshoot/settle
    lagy+=0.035*math.sin((t-6.35)*7.5-0.9)*flip
    dance=envelope(t,13.35,13.70,14.55,14.90)
    lagx+=0.045*math.sin((t-13.35)*6.9-1.0)*dance
    hb[:,0]+=lagx*loose; hb[:,1]+=lagy*loose
    return hb

# ---- render setup ----
if MODE in ('render','stills'):
    sc.render.engine = os.environ.get('ENGINE','CYCLES')
    if sc.render.engine == 'BLENDER_WORKBENCH':
        try:
            sc.display.shading.light='STUDIO'; sc.display.shading.color_type='TEXTURE'
            sc.display.shading.show_cavity=True
        except Exception as e: print('WB',e)
    if sc.render.engine != 'CYCLES':
        try:
            sc.eevee.taa_render_samples = 1; sc.eevee.use_shadows = False; sc.eevee.use_raytracing=False
        except Exception: pass
    cy = sc.cycles
    cy.samples = int(os.environ.get('SAMPLES','4')); cy.use_adaptive_sampling = True; cy.adaptive_threshold = 0.25
    cy.use_denoising = os.environ.get('DENOISE','1')=='1'  # spatial OIDN per native frame; blur was interpolation+upscale cy.max_bounces = 2
    cy.diffuse_bounces = 1; cy.glossy_bounces = 1; cy.transparent_max_bounces = 2
    cy.use_light_tree = False
    sc.render.resolution_x = int(os.environ.get('RESX','270')); sc.render.resolution_y = int(os.environ.get('RESY','480'))  # native, no upscale
    sc.render.film_transparent = False
    w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (0.16,0.17,0.20,1)
    w.node_tree.nodes['Background'].inputs[1].default_value = 0.7
    bpy.ops.mesh.primitive_plane_add(size=30, location=(0,0,-0.19))
    f = bpy.context.object; m = bpy.data.materials.new('floor')
    m.diffuse_color = (0.28,0.29,0.33,1); f.data.materials.append(m)
    for loc,e in [((3,-4,6),3),((-3,-2,4),1.5),((0,4,5),1.5)]:
        ld = bpy.data.lights.new('L','SUN'); ld.energy = e
        lob = bpy.data.objects.new('L',ld); sc.collection.objects.link(lob); lob.location = loc
        lob.rotation_euler = (Vector((0,0,2.1))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    cam = bpy.data.cameras.new('C'); cam.lens = 55
    co = bpy.data.objects.new('C',cam); sc.collection.objects.link(co); sc.camera = co
    bpy.ops.mesh.primitive_torus_add(major_radius=0.07, minor_radius=0.010, location=(0,0,-5))
    ring = bpy.context.object
    rm = bpy.data.materials.new('ring'); rm.use_nodes = True
    bsdf = rm.node_tree.nodes['Principled BSDF']
    bsdf.inputs['Base Color'].default_value = (1,0.6,0.05,1)
    bsdf.inputs['Emission Color'].default_value = (1,0.55,0.0,1)
    bsdf.inputs['Emission Strength'].default_value = 1.6
    ring.data.materials.append(rm)
    for _nm,_var in (('Hair (mid-back bob variant)','HAIR_BASE'),('boots','BOOT_BASE')):
        if _nm in bpy.data.objects:
            _o=bpy.data.objects[_nm]; _a=np.empty(len(_o.data.vertices)*3)
            _o.data.vertices.foreach_get('co',_a)
            globals()[_var]=_a.reshape(-1,3).copy()
            print('CAPTURE',_nm,globals()[_var].shape,flush=True)
    # boot weights: nearest-body-vert transfer of leg groups + procedural
    # toe-bend weight on the boot front, so boots follow leg IK/foot/toe.
    BOOT_W={}
    if BOOT_BASE is not None:
        _kd=KDTree(len(body_base))
        for _i,_p in enumerate(body_base): _kd.insert(Vector(_p),_i)
        _kd.balance()
        _near=np.array([_kd.find(Vector(_p))[1] for _p in BOOT_BASE])
        for _side in ('L','R'):
            _G=LEG[_side]
            _wt=_G['w_thigh'][_near]; _ws=_G['w_shin'][_near]
            _wf=_G['w_foot'][_near]; _wtoe=_G['w_toe'][_near]
            _sgn=1.0 if _side=='L' else -1.0
            _front=np.clip((-BOOT_BASE[:,1]-0.30)/0.25,0,1)*np.clip((0.30-BOOT_BASE[:,2])/0.25,0,1)
            _front*= (BOOT_BASE[:,0]*_sgn>0)
            _wtoe=np.maximum(_wtoe,_front*0.9)
            _low=np.clip((0.42-BOOT_BASE[:,2])/0.25,0,1)*(BOOT_BASE[:,0]*_sgn>0)
            _wf=np.maximum(_wf,np.maximum(_front*0.4,_low))
            BOOT_W[_side]=(_wt,_ws,_wf,_wtoe)
            print('BOOT_W',_side,'thigh',int((_wt>0.01).sum()),'shin',int((_ws>0.01).sum()),
                  'foot',int((_wf>0.01).sum()),'toe',int((_wtoe>0.01).sum()),flush=True)
    globals()['BOOT_W']=BOOT_W
    # smooth fabric shading, preset tint on garment materials
    for o in objs:
        for pol in o.data.polygons: pol.use_smooth=True
    for o in objs+[body]:
        for mod in list(o.modifiers):
            o.modifiers.remove(mod)
        # CRITICAL: shape keys override mesh vertex writes in evaluated/
        # render mesh (v1 hardened-shell root cause: cups/panel/back strip
        # and body jiggle never moved on screen). All key values are 0
        # except Basis, so clearing preserves authored shape exactly.
        if o.data.shape_keys:
            o.shape_key_clear()
    # NO render subsurf: smeared straps + cost. Smooth shading only.
    # write seated rest into meshes so frame 0 is flush
    for i,o in enumerate(objs):
        o.data.vertices.foreach_set('co', rest[starts[i]:starts[i]+counts[i]].astype(np.float32).ravel())
        o.data.update()

# camera keyframes: (t, azimuth, dist, target)
CAM_KEYS = [
 (0.0, 0.08, 4.9, (0,-0.05,2.25)),
 (1.8, -0.06, 4.4, (0,-0.05,2.45)),
 (2.4, 0.18, 3.7, (0.10,-0.05,2.85)),
 (5.6, 0.10, 3.9, (0.05,-0.05,2.80)),
 (6.4, -0.12, 4.3, (0,-0.05,2.55)),
 (7.0, 0.10, 5.9, (0,-0.05,1.95)),
 (9.2, -0.14, 5.9, (0,-0.05,1.95)),
 (10.2, 0.22, 5.7, (0,-0.08,2.00)),
 (11.2, -0.30, 5.7, (0,-0.05,2.00)),
 (12.2, 0.08, 5.9, (0,-0.05,2.05)),
 (13.6, -0.10, 5.8, (0,-0.05,1.98)),
 (15.3, 0.14, 5.6, (0,-0.05,1.90)),
 (16.2, 0.0, 4.6, (0,-0.05,2.40)),
 (17.0, 0.0, 4.6, (0,-0.05,2.40)),
]
def camera_pose(t):
    for k in range(len(CAM_KEYS)-1):
        t0,az0,d0,tg0 = CAM_KEYS[k]; t1,az1,d1,tg1 = CAM_KEYS[k+1]
        if t0 <= t <= t1:
            u = smooth(t0,t1,t)
            az = az0+(az1-az0)*u; dist = d0+(d1-d0)*u
            target = Vector(tg0).lerp(Vector(tg1), u)
            loc = Vector((target.x+math.sin(az)*dist, target.y-math.cos(az)*dist, target.z+0.12))
            return loc, target
    t0,az0,d0,tg0 = CAM_KEYS[-1]
    return Vector((math.sin(az0)*d0, -math.cos(az0)*d0, tg0[2]+0.12)), Vector(tg0)

def ring_pose(t):
    return np.array([0,0,-5.0]), False

STILL_TIMES = {1.0:'still_00_idle_talk', 3.2:'still_01_count_fingers',
               4.45:'still_02_pinch', 5.15:'still_03_grip', 6.45:'still_04_hair_flip',
               6.85:'still_05_heel_raise', 8.15:'still_06_point_toe', 8.85:'still_07_foot_roll',
               10.15:'still_08_step_fwd', 11.15:'still_09_pivot', 12.35:'still_10_stretch_bend',
               14.1:'still_11_dance_sway', 15.35:'still_12_crouch', 16.35:'still_13_blow_kiss',
               16.8:'still_14_wink_wave'}
_cache_save=os.environ.get('CACHE_SAVE'); _cache_load=os.environ.get('CACHE_LOAD')
_cache_pos=[]; _cache_osc=[]; _loaded_pos=None; _loaded_osc=None
if _cache_load and os.path.exists(_cache_load):
    _z=np.load(_cache_load); _loaded_pos=_z['pos']; _loaded_osc=_z['osc']
    _cache_pos=[_loaded_pos[i] for i in range(len(_loaded_pos))]
    _cache_osc=[list(_loaded_osc[i]) for i in range(len(_loaded_osc))]
    print('CACHE loaded',_loaded_pos.shape,flush=True)
for fr in range(NFRAMES):
    t = fr/FPS
    if _loaded_pos is not None and fr < len(_loaded_pos):
        pos[:]=_loaded_pos[fr]
        for _i,_k in enumerate(REGIONS): osc[_k]=[float(_loaded_osc[fr,_i]),0.0]
        squish_b, squish_butt = 0.0, 0.0
    else:
        if _loaded_pos is not None and fr == len(_loaded_pos) and fr>1:
            pos[:]=_loaded_pos[-1].astype(np.float64); prev[:]=_loaded_pos[-2].astype(np.float64)
            vel[:]=(_loaded_pos[-1]-_loaded_pos[-2]).astype(np.float64)*FPS
            print('CACHE resume sim at frame',fr,flush=True)
        squish_b, squish_butt = simulate_frame(t)
        if _cache_save:
            _cache_pos.append(pos.astype(np.float32).copy())
            _cache_osc.append([osc[k][0] for k in REGIONS])
            if fr % 48 == 47:
                np.savez_compressed(_cache_save,pos=np.array(_cache_pos),osc=np.array(_cache_osc))
                print('CACHE checkpoint',len(_cache_pos),flush=True)
    if fr % 24 == 0 or any(abs(t-st)<0.03 for st in STILL_TIMES):
        print('METRIC', metrics(t), flush=True)
    do_render = (MODE=='render' and not (os.environ.get('SKIP_EXISTING')=='1' and os.path.exists(os.path.join(FRAMES,f'f_{fr:04d}.png'))) and int(os.environ.get('RENDER_FROM','0')) <= fr < int(os.environ.get('RENDER_TO','99999'))) or (MODE=='stills' and any(abs(t-st)<0.03 for st in STILL_TIMES))
    if do_render:
        for i,o in enumerate(objs):
            _p=pos[starts[i]:starts[i]+counts[i]]
            _p=deform_body(_p,t,head=False)+jiggle_follow(_p)
            o.data.vertices.foreach_set('co', _p.astype(np.float32).ravel())
            (o.data.update() if os.environ.get('FAST')!='1' else o.data.update_tag())
        bd = alive_body(t, squish_b, squish_butt)
        body.data.vertices.foreach_set('co', bd.astype(np.float32).ravel())
        (body.data.update() if os.environ.get('FAST')!='1' else body.data.update_tag())
        if HAIR_BASE is not None:
            _ho=bpy.data.objects['Hair (mid-back bob variant)']
            _ho.data.vertices.foreach_set('co', hair_posed(t).astype(np.float32).ravel()); (_ho.data.update() if os.environ.get('FAST')!='1' else _ho.data.update_tag())
        if BOOT_BASE is not None:
            _bo=bpy.data.objects['boots']
            _bp=deform_body(BOOT_BASE,t,head=False)
            _bp=pose_leg(_bp,'L',t,weights=BOOT_W.get('L'))
            _bp=pose_leg(_bp,'R',t,weights=BOOT_W.get('R'))
            if fr%24==0: print('POSE t=%.2f boot_min_z=%.3f body_min_z=%.3f'%(t,_bp[:,2].min(),bd[:,2].min()),flush=True)
            _bo.data.vertices.foreach_set('co', _bp.astype(np.float32).ravel()); (_bo.data.update() if os.environ.get('FAST')!='1' else _bo.data.update_tag())
        loc, target = camera_pose(t)
        co.location = loc
        co.rotation_euler = (target-loc).to_track_quat('-Z','Y').to_euler()
        rp, vis = ring_pose(t)
        ring.location = Vector(rp)
        ring.rotation_euler = (loc-Vector(rp)).to_track_quat('Z','Y').to_euler()
        ring.hide_render = not vis
        if MODE=='stills':
            name = [v for k,v in STILL_TIMES.items() if abs(t-k)<0.03][0]
            sc.render.filepath = os.path.join(OUTDIR, name+'.png')
        else:
            sc.render.filepath = os.path.join(FRAMES, f'f_{fr:04d}.png')
        bpy.ops.render.render(write_still=True)
if _cache_save:
    np.savez_compressed(_cache_save,pos=np.array(_cache_pos),osc=np.array(_cache_osc))
    print('CACHE saved',_cache_save,flush=True)
print('DONE tear remaining', int((cons_alive&(cons_group==TEAR_GROUP)).sum()),
      '/', int((cons_group==TEAR_GROUP).sum()), flush=True)
