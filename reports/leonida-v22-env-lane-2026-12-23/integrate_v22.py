"""Insert v19+v22 env grafts into newest scene.py (v21 base, approved-
base lock: builds on 3bc5b5f, no character-end changes).
Usage: python3 integrate_v22.py scene.py [out.py]
Anchor: after parked2 placement print. Idempotent.
— Muse Cape (v22-env lane)"""
import sys

ANCHOR = "print('PARKED2 across street s=-24',flush=True)"
BLOCK = '''
# --- v19+v22 ENV GRAFT (Muse Cape env lane, audit Dec23: pieces were
# missing from v19/v20/v21 cuts; grafted on newest base, env only) ---
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.expanduser('~/workspace/so-real/reports/leonida-v22-env-lane-2026-12-23'))
try:
    import v19_env_graft as _v19
    _v19.build(origin=(0,0,2.53), heading_deg=__import__('math').degrees(__import__('math').atan2(DIR[1],DIR[0])), ground_z=2.53)
    print('V19ENV skyline/trees/props grafted',flush=True)
except Exception as _e:
    print('V19ENV graft failed',_e,flush=True)
try:
    import v22_env_graft as _v22
    _v22.build(DIR, PERP, ground_z=2.53,
               traffic_roots=[r for r,_s,_l,_sp in TRAFFIC],
               parked_roots=[_parked,_parked2])
    print('V22ENV traffic paint/storefront/time grafted',flush=True)
except Exception as _e:
    print('V22ENV graft failed',_e,flush=True)
'''

def integrate(src):
    if 'V22ENV traffic paint' in src:
        return src, False
    assert ANCHOR in src, 'anchor not found — scene base changed, re-audit'
    return src.replace(ANCHOR, ANCHOR + BLOCK, 1), True

if __name__ == '__main__':
    src = open(sys.argv[1]).read()
    out, changed = integrate(src)
    open(sys.argv[2] if len(sys.argv) > 2 else sys.argv[1], 'w').write(out)
    print('integrated' if changed else 'already integrated')
