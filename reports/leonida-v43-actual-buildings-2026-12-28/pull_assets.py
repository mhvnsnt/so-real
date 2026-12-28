import json,urllib.request,os
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'SoReal-asset-pull'})).read()
for aid in ['modular_urban_apartments_facade','modular_factory_facade']:
    node=json.loads(get(f'https://api.polyhaven.com/files/{aid}'))['gltf']['1k']['gltf']
    os.makedirs(aid+'/textures',exist_ok=True)
    for rel,info in node['include'].items(): open(f"{aid}/{rel}",'wb').write(get(info['url']))
    open(f"{aid}/{aid}_1k.gltf",'wb').write(get(node['url']))
print('pulled CC0 actual building facades')
