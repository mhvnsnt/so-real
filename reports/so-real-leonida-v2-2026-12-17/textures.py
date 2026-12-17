from PIL import Image, ImageDraw
import random, pathlib
out=pathlib.Path(__file__).parent/"tex"; out.mkdir(exist_ok=True)
random.seed(7)
# Facade tile = 12m wide x 12m tall (3 floors @4m floorM, 4 bays @3m)
W=H=512
im=Image.new("RGB",(W,H),(235,230,220)); d=ImageDraw.Draw(im)
for fy in range(3):
 y0=fy*171
 d.rectangle([0,y0,W,y0+14],fill=(255,255,255))  # slab band
 for bx in range(4):
  x0=bx*128
  # balcony rail
  d.rectangle([x0+10,y0+118,x0+118,y0+132],fill=(90,100,110))
  for i in range(12): d.line([x0+14+i*9,y0+104,x0+14+i*9,y0+132],fill=(70,80,90),width=2)
  # window glass gradient-ish
  for yy in range(y0+28,y0+104):
   t=(yy-y0-28)/76; c=(int(70+90*t),int(140+70*t),int(180+50*t)); d.line([x0+22,yy,x0+106,yy],fill=c)
  d.rectangle([x0+22,y0+28,x0+106,y0+104],outline=(250,250,250),width=5)
  d.line([x0+64,y0+28,x0+64,y0+104],fill=(250,250,250),width=4)
  if random.random()<.4: d.rectangle([x0+30,y0+40,x0+58,y0+100],fill=(240,235,220)) # curtain
im.save(out/"facade.png")
# Storefront tile 12m x 4m
im=Image.new("RGB",(512,171),(245,240,230)); d=ImageDraw.Draw(im)
d.rectangle([0,0,512,34],fill=(30,160,170)); d.rectangle([0,34,512,44],fill=(255,90,120))
for bx in range(4):
 x0=bx*128; d.rectangle([x0+8,54,x0+120,160],fill=(60,110,140),outline=(255,255,255),width=4)
 d.line([x0+20,160,x0+70,54],fill=(170,220,240),width=8)
im.save(out/"storefront.png")
# Asphalt tile: width across road, length 12m, lane dashes
im=Image.new("RGB",(256,512),(52,54,58)); d=ImageDraw.Draw(im)
for _ in range(4000):
 x,y=random.randrange(256),random.randrange(512); g=random.randrange(40,85); d.point((x,y),fill=(g,g,g+4))
d.rectangle([6,0,12,512],fill=(240,240,240)); d.rectangle([244,0,250,512],fill=(240,240,240))
for y in range(0,512,128): d.rectangle([124,y,132,y+64],fill=(250,210,60))
im.save(out/"asphalt.png")
# Sidewalk / concrete
im=Image.new("RGB",(256,256),(185,182,175)); d=ImageDraw.Draw(im)
for _ in range(3000):
 x,y=random.randrange(256),random.randrange(256); g=random.randrange(155,210); d.point((x,y),fill=(g,g,g-5))
for i in range(0,257,64): d.line([i,0,i,256],fill=(140,138,130),width=3); d.line([0,i,256,i],fill=(140,138,130),width=3)
im.save(out/"concrete.png")
# Roof
im=Image.new("RGB",(256,256),(120,112,105)); d=ImageDraw.Draw(im)
for _ in range(2500):
 x,y=random.randrange(256),random.randrange(256); g=random.randrange(95,150); d.point((x,y),fill=(g,g-5,g-12))
im.save(out/"roof.png")
# Water
im=Image.new("RGB",(256,256),(20,130,175)); d=ImageDraw.Draw(im)
for _ in range(120):
 y=random.randrange(256); x=random.randrange(200); d.line([x,y,x+random.randrange(20,60),y],fill=(90,200,225),width=2)
im.save(out/"water.png")
print("textures",list(out.iterdir()))
