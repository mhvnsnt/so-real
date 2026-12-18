import base64,pathlib,json
here=pathlib.Path(__file__).parent
for name,info in json.loads((here/"MANIFEST.json").read_text()).items():
    b64="".join((here/f"{name}.b64.{i:03d}").read_text() for i in range(info["chunks"]))
    (here/name).write_bytes(base64.b64decode(b64)); print(name,"ok")
