from PIL import Image, ImageDraw, ImageFont
import pathlib, subprocess
root=pathlib.Path(__file__).parent.parent
frames=sorted((root/"work/frames").glob("*.png"))[:80]
out=root/"work/captioned"; out.mkdir(exist_ok=True)
try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",22)
except: font=ImageFont.load_default()
for i,f in enumerate(frames,1):
    im=Image.open(f).convert("RGB"); d=ImageDraw.Draw(im)
    txt=("LEONIDA TRUE SCALE 1 unit = 1 m - real footprints/heights/roads, land.webp 8 m/px"
         if i<=36 else
         "Pond 1.75 m (Lucia 1.60 / Jason 1.85 ruler) - doors/storefront 4 m floor, cars 4.8 m, palms 7 m")
    d.rectangle([0,im.height-38,im.width,im.height],fill=(10,12,18))
    d.text((14,im.height-31),txt,fill=(255,255,255),font=font)
    im.save(out/f"f_{i:04d}.png")
subprocess.run(["ffmpeg","-y","-framerate","12","-i",str(out/"f_%04d.png"),
  "-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-r","12",
  str(root/"so-real-leonida-v2.mp4")],check=True,capture_output=True)
# contact sheet from captioned
sel=[0,17,35,47,60,72,79]; ims=[]
for i in sel:
    im=Image.open(out/f"f_{i+1:04d}.png"); im.thumbnail((480,270)); ims.append(im)
sheet=Image.new("RGB",(960,1080),(20,20,20))
for i,im in enumerate(ims): sheet.paste(im,((i%2)*480,(i//2)*270))
sheet.save(root/"contact-sheet.jpg",quality=88)
print("encoded",len(frames))
