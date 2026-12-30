#!/usr/bin/env python3
"""Connected US scale handoff (Cape continent lane) - Muse Fringe.
Real relative placement CA (Los Angeles) <-> FL (Miami), 1 unit = 1 metre,
double-precision world coords + origin rebasing cells (industry streaming).
Middle not filled yet: reserved interstate corridor spline between regions."""
import math, json
LA=(34.0522,-118.2437); MIA=(25.7617,-80.1918); R=6371000.0
def hav(a,b):
    p1,p2=math.radians(a[0]),math.radians(b[0])
    dp=math.radians(b[0]-a[0]); dl=math.radians(b[1]-a[1])
    h=math.sin(dp/2)**2+math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
    return 2*R*math.asin(math.sqrt(h))
d=hav(LA,MIA)
# local ENU offset of LA relative to Miami (equirectangular, metres)
dx=R*math.radians(LA[1]-MIA[1])*math.cos(math.radians((LA[0]+MIA[0])/2))
dy=R*math.radians(LA[0]-MIA[0])
out=dict(unit='1 unit = 1 metre', los_angeles=LA, miami=MIA,
  straight_line_m=round(d), straight_line_mi=round(d/1609.344,1),
  straight_line_km=round(d/1000,1),
  la_offset_from_miami_m=dict(east=round(dx),north=round(dy)),
  la_offset_mi=dict(east=round(dx/1609.344,1),north=round(dy/1609.344,1)),
  streaming=dict(cell_m=512, origin_rebase_m=2048, coord='float64 world, float32 cell-local',
                 lod=['HLOD region','LOD0 district','LOD1 block','LOD2 prop']),
  regions=dict(san_andreas_ca=dict(anchor='LA offset above',base='GTA V lawful own-copy'),
               leonida_fl=dict(anchor=[0,0],base='GTA VI top layer, own-copy pipeline'),
               middle=dict(state='reserved corridor, not filled',route='I-10 spline LA->Miami')),
  travel=dict(drive_70mph_h=round(d/1609.344/70,1),note='literal scale; fast-travel/flight + time-scale for show cuts'))
print(json.dumps(out,indent=1))
assert 2300<out['straight_line_mi']<2380
print('SCALE PASS')
