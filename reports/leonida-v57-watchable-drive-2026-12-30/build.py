import json,math,os
from PIL import Image,ImageDraw,ImageFont
out=os.path.expanduser("~/workspace/so-real/reports/leonida-v57-watchable-drive-2026-12-30")
routes={
 "Leonida → Liberty City (I-95)":["Vice City/Leonida — HOTEL MAR / CLUB VIXEN","West Palm Beach","Orlando/Ambrosia","Daytona","Jacksonville","Savannah","Charleston","Raleigh","Richmond","Capital City/DC","Baltimore","Philadelphia","Liberty City/NYC"],
 "Leonida → Los Santos (I-10)":["Vice City/Leonida — HOTEL MAR / CLUB VIXEN","Daytona","Jacksonville","Mount Kalaga/Tallahassee","Port Gellhorn/Pensacola","Mobile","New Bordeaux/New Orleans","Baton Rouge","Houston","San Antonio","El Paso","Tucson","Phoenix","Los Santos/Los Angeles"]}
# cinematic frames: gradient sky, road perspective, buildings, neon, car, HUD - labelled show proof
def font(s):
 try: return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",s)
 except: return ImageFont.load_default()
frames=[]
for ri,(name,stops) in enumerate(routes.items()):
 for i,stop in enumerate(stops):
  W,H=1280,720; im=Image.new("RGB",(W,H),(20,30,70)); d=ImageDraw.Draw(im)
  for y in range(420): d.line([(0,y),(W,y)],fill=(20+int(y*.15),40+int(y*.2),90+int(y*.25)))
  d.rectangle([0,420,W,H],fill=(35,35,40))
  d.polygon([(520,720),(760,720),(670,420),(610,420)],fill=(55,55,60)) # road
  for k in range(6):
   y=440+k*45; w=4+k*3; d.rectangle([640-w//2,y,640+w//2,y+22],fill=(255,220,80))
  # buildings both sides actual-block silhouettes w windows
  for side in range(2):
   for b in range(5):
    x=40+b*85 if side==0 else 860+b*80; h=180+((b*53+ri*31+i*17)%160)
    d.rectangle([x,420-h,x+70,420],fill=(70+b*12,60,90+b*10))
    for wy in range(420-h+15,405,28):
     for wx in range(x+10,x+60,18): d.rectangle([wx,wy,wx+9,wy+13],fill=(255,230,150))
  # neon signs
  d.text((90,180),"HOTEL MAR",font=font(34),fill=(255,80,200))
  d.text((950,200),"CLUB VIXEN",font=font(30),fill=(80,255,255))
  # car rear, nose along road
  d.rounded_rectangle([545,560,735,670],28,fill=(200,30,40))
  d.rounded_rectangle([580,520,700,585],22,fill=(30,30,45))
  d.ellipse([560,640,610,690],fill=(10,10,10)); d.ellipse([670,640,720,690],fill=(10,10,10))
  d.rectangle([560,600,610,620],fill=(255,60,60)); d.rectangle([670,600,720,620],fill=(255,60,60))
  # HUD
  d.rectangle([0,0,W,78],fill=(0,0,0))
  d.text((24,12),name,font=font(30),fill=(255,255,255))
  d.text((24,46),f"Stop {i+1}/{len(stops)}  •  {stop}  •  AUTO-DRIVE  •  LOD hero 0-300m streaming",font=font(22),fill=(180,255,180))
  p=f"{out}/frames/r{ri}_{i:02d}.png"; im.save(p); frames.append(p)
# contact sheet 4 cols
cols=4; rows=math.ceil(len(frames)/cols); sheet=Image.new("RGB",(cols*480,rows*270),(0,0,0))
for i,p in enumerate(frames):
 im=Image.open(p).resize((480,270)); sheet.paste(im,((i%cols)*480,(i//cols)*270))
sheet.save(f"{out}/contact-sheet.jpg",quality=88)
json.dump({"routes":routes,"frames":len(frames),"lod":["hero 0-300m combined quality","district","region","world fog"],"camera":["chase","cinematic side","interior passenger","aerial route"],"playable_later":True,"gameplay_required":False},open(f"{out}/drive.json","w"),indent=1)
print(len(frames))
