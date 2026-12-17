import gzip,struct,json,pathlib,collections
import numpy as np
base=pathlib.Path.home()/"workspace/chimera-save-garage/save-garage-src/ui/map"
b=gzip.decompress((base/"world.bin.gz").read_bytes()); o=0
assert b[:4]==b'SGWD'; o=6
w,h,x0,y0,step=struct.unpack_from('<HHfff',b,o); o+=16
terr=np.frombuffer(b,dtype='<u2',count=w*h,offset=o).reshape(h,w); o+=w*h*2
print("terrain",w,h,x0,y0,step,"land verts",int(((terr&0x7fff)>0).sum()))
def lines(o,three=False):
    ox,oy,n=struct.unpack_from('<iiI',b,o); o+=12; out=[]
    counts=np.frombuffer(b,dtype='<u2',count=n,offset=o); o+=2*n
    for m in counts:
        x,y=ox,oy; pts=[]
        for i in range(m):
            if three:
                dx,dy,z=struct.unpack_from('<hhh',b,o); o+=6
            else:
                dx,dy=struct.unpack_from('<hh',b,o); o+=4; z=0
            x+=dx; y+=dy; pts.append((x,y,z/10))
        out.append(pts)
    return out,o
coast,o=lines(o); print("coast lines",len(coast),sum(len(x) for x in coast))
nl=b[o]; o+=1; roads=[]
for _ in range(nl):
    kind=b[o]; o+=1; ls,o=lines(o,True); roads.append((kind,ls)); print("road kind",kind,len(ls),sum(len(x) for x in ls))
borders,o=lines(o); print("borders",len(borders))
xmin,ymax,n=struct.unpack_from('<iiI',b,o); o+=12
rows=np.frombuffer(b,dtype='<u2',count=n,offset=o); o+=2*n
cols=np.frombuffer(b,dtype='<u2',count=n,offset=o); o+=2*n
hc=np.frombuffer(b,dtype='u1',count=n,offset=o); o+=n
wc=np.frombuffer(b,dtype='u1',count=n,offset=o); o+=n
hh=np.frombuffer(b,dtype='u1',count=n,offset=o); o+=n
gz=np.frombuffer(b,dtype='<i2',count=n,offset=o); o+=2*n
print("buildings",n,xmin,ymax,"maxH m",int(hh.max()*2),"consumed",o,len(b))
# building world coords: col->x=xmin+col*8, row->y=ymax-row*8
bx=xmin+cols.astype(float)*8; by=ymax-rows.astype(float)*8
# densest 1000m cell
cells=collections.Counter(zip((bx//1000).astype(int),(by//1000).astype(int)))
print("densest km cells",cells.most_common(8))
np.savez_compressed(pathlib.Path(__file__).parent/"leonida.npz",terr=terr,x0=x0,y0=y0,step=step,
 bx=bx,by=by,bw=wc.astype(float)*8,bd=hc.astype(float)*8,bh=hh.astype(float)*2,bgz=gz.astype(float)/10)
json.dump({"coast":coast,"roads":[[k,ls] for k,ls in roads]},open(pathlib.Path(__file__).parent/"lines.json","w"))
places=json.loads((base/"places.json").read_text())
print("place cats",len(places['pts']),"points",sum(len(v['p'])//3 for v in places['pts'].values()))
leo=json.loads((base/"leonida.json").read_text())
print("areas",leo.get('areas')); print("places names",str(leo.get('places'))[:800])
