from PIL import Image, ImageDraw, ImageFont
import os
B='/home/hatch/workspace/3d-show-casting/kiriko-source-outfit'
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
F2='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(s,b=True): return ImageFont.truetype(F if b else F2,s)
# rows: (section title, color, [(file,label),...])
rows=[
 ("A  SOURCE — came with Kiriko (hidden in her source file): horn visor-cap 'Mask' + bikini-bottom 'PS Panty'",(46,160,90),[
   ('kiriko-source-on-front.png','A SOURCE on her — front'),
   ('kiriko-source-on-side.png','A SOURCE on her — side'),
   ('kiriko-source-on-back.png','A SOURCE on her — back'),
   ('kiriko-source-head-front.png','A SOURCE horn cap — head front')]),
 ("A  SOURCE pieces isolated (same meshes, nothing else shown) — flat white = texture missing in export, NOT final colour",(46,160,90),[
   ('mask-isolated-front.png','SOURCE Mask — front: 2 horns'),
   ('mask-isolated-side.png','SOURCE Mask — side: visor + strap'),
   ('mask-isolated-threequarter.png','SOURCE Mask — 3/4'),
   ('panty-isolated-front.png','SOURCE PS Panty — front')]),
 ("A  SOURCE panty isolated, other angles",(46,160,90),[
   ('panty-isolated-back.png','SOURCE PS Panty — back'),
   ('panty-isolated-threequarter.png','SOURCE PS Panty — 3/4'),
   ('kiriko-source-head-side.png','A SOURCE horn cap — head side'),
   ('kiriko-source-on-threequarter.png','A SOURCE on her — 3/4')]),
 ("B  REFIT — NOT hers: WWE 2K26 Thea Hail outfit shell-fitted onto Kiriko (blue/black/gold top, fishnets, boots)",(210,130,40),[
   ('thea-hail-refit-front.png','B REFIT Thea Hail — front'),
   ('thea-hail-refit-side.png','B REFIT Thea Hail — side'),
   ('thea-hail-refit-back.png','B REFIT Thea Hail — back'),
   (None,'No option C: no other real\nfitted outfit in hand.\nNothing hand-made shown.')]),
]
CW,CH,LH,TH=430,538,44,54
W=CW*4; H=sum(TH+CH+LH for _ in rows)+86
sheet=Image.new('RGB',(W,H),(24,25,30)); d=ImageDraw.Draw(sheet)
d.text((18,14),'KIRIKO OUTFIT OPTIONS — horn visor-cap + bikini bottoms: SOURCE, not hand-made',font=font(30),fill=(255,255,255))
d.text((18,50),'Tattoos + teal hair kept in all. Source pieces render flat white/grey because Helmet-1 / Panty-1 textures were not relinked in the export — intended colour not proven.',font=font(19,False),fill=(200,205,215))
y=86
for title,color,cells in rows:
    d.rectangle([0,y,W,y+TH],fill=color)
    d.text((14,y+13),title,font=font(23),fill=(255,255,255)); y+=TH
    for i,(fn,label) in enumerate(cells):
        x=i*CW
        if fn and os.path.exists(os.path.join(B,fn)):
            im=Image.open(os.path.join(B,fn)).convert('RGB')
            im.thumbnail((CW,CH))
            sheet.paste(im,(x+(CW-im.width)//2,y+(CH-im.height)//2))
        else:
            d.multiline_text((x+24,y+180),label if fn is None else 'MISSING '+fn,font=font(24),fill=(255,180,120),spacing=8)
            label='—'
        d.rectangle([x,y+CH,x+CW,y+CH+LH],fill=(12,12,16))
        d.text((x+10,y+CH+11),label,font=font(20),fill=(255,255,255))
    y+=CH+LH
sheet.save(os.path.join(B,'kiriko-outfit-options-sheet.jpg'),quality=88)
print(sheet.size)
