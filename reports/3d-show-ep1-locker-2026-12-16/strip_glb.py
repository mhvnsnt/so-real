import json,struct,sys
src,dst=sys.argv[1],sys.argv[2]
d=open(src,'rb').read(); ln=struct.unpack('<I',d[12:16])[0]; j=json.loads(d[20:20+ln])
off=20+ln; bln=struct.unpack('<I',d[off:off+4])[0]; buf=d[off+8:off+8+bln]
for m in j.get('meshes',[]):
    m.pop('weights',None)
    for p in m['primitives']: p.pop('targets',None)
# collect used accessors
used=set()
for m in j.get('meshes',[]):
    for p in m['primitives']:
        used.update(p.get('attributes',{}).values())
        if 'indices' in p: used.add(p['indices'])
for s in j.get('skins',[]):
    if 'inverseBindMatrices' in s: used.add(s['inverseBindMatrices'])
for a in j.get('animations',[]):
    for s in a['samplers']: used.add(s['input']); used.add(s['output'])
# remap accessors + bufferViews, rebuild buffer
acc_map={}; bv_map={}; newbuf=bytearray(); newacc=[]; newbv=[]
for i,a in enumerate(j.get('accessors',[])):
    if i not in used: continue
    a=dict(a)
    if 'bufferView' in a:
        bv=j['bufferViews'][a['bufferView']]
        if a['bufferView'] not in bv_map:
            start=bv.get('byteOffset',0); data=buf[start:start+bv['byteLength']]
            while len(newbuf)%4: newbuf.append(0)
            nb=dict(bv); nb['byteOffset']=len(newbuf); nb['buffer']=0
            bv_map[a['bufferView']]=len(newbv); newbv.append(nb); newbuf+=data
        a['bufferView']=bv_map[a['bufferView']]
    a.pop('sparse',None)
    acc_map[i]=len(newacc); newacc.append(a)
# images bufferViews
for im in j.get('images',[]):
    if 'bufferView' in im:
        bv=j['bufferViews'][im['bufferView']]
        if im['bufferView'] not in bv_map:
            start=bv.get('byteOffset',0); data=buf[start:start+bv['byteLength']]
            while len(newbuf)%4: newbuf.append(0)
            nb=dict(bv); nb['byteOffset']=len(newbuf); nb['buffer']=0
            bv_map[im['bufferView']]=len(newbv); newbv.append(nb); newbuf+=data
        im['bufferView']=bv_map[im['bufferView']]
for m in j.get('meshes',[]):
    for p in m['primitives']:
        p['attributes']={k:acc_map[v] for k,v in p['attributes'].items()}
        if 'indices' in p: p['indices']=acc_map[p['indices']]
for s in j.get('skins',[]):
    if 'inverseBindMatrices' in s: s['inverseBindMatrices']=acc_map[s['inverseBindMatrices']]
for a in j.get('animations',[]):
    for s in a['samplers']: s['input']=acc_map[s['input']]; s['output']=acc_map[s['output']]
j['accessors']=newacc; j['bufferViews']=newbv; j['buffers']=[{'byteLength':len(newbuf)}]
js=json.dumps(j,separators=(',',':')).encode()
while len(js)%4: js+=b' '
while len(newbuf)%4: newbuf.append(0)
out=struct.pack('<III',0x46546C67,2,12+8+len(js)+8+len(newbuf))+struct.pack('<I',len(js))+b'JSON'+js+struct.pack('<I',len(newbuf))+b'BIN\x00'+bytes(newbuf)
open(dst,'wb').write(out); print(src,len(d),'->',dst,len(out))
