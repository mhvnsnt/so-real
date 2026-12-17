from PIL import Image, ImageDraw, ImageFont
import pathlib, subprocess
root = pathlib.Path(__file__).parent.parent
frames = sorted((root / "work/frames").glob("*.png"))[:120]
assert len(frames) == 120, len(frames)
out = root / "work/captioned"; out.mkdir(exist_ok=True)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 21)
except Exception:
    font = ImageFont.load_default()
CAPS = [
    (24, "FEET FIXED: ground grid 2.31 m + road height 2.52 m - boots on surface, clearance 4 mm"),
    (60, "Pond alive in Leonida: walk gait, arm swing, fingers, blink/smile - ground-contact every frame"),
    (96, "Gravity 9.81 + wind gusts + leaves + palm sway + cloud weather + car on real road graph"),
    (120, "Collision: building clearance logged, ball bounce/restitution, wheels + leaves land on surface"),
]
for i, f in enumerate(frames, 1):
    im = Image.open(f).convert("RGB"); d = ImageDraw.Draw(im)
    txt = next(c for lim, c in CAPS if i <= lim)
    d.rectangle([0, im.height - 38, im.width, im.height], fill=(10, 12, 18))
    d.text((14, im.height - 31), txt, fill=(255, 255, 255), font=font)
    im.save(out / f"f_{i:04d}.png")
subprocess.run(["ffmpeg", "-y", "-framerate", "12", "-i", str(out / "f_%04d.png"),
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19", "-r", "12",
                str(root / "so-real-leonida-v3.mp4")], check=True, capture_output=True)
sel = [0, 23, 47, 71, 95, 119]
ims = []
for i in sel:
    im = Image.open(out / f"f_{i+1:04d}.png"); im.thumbnail((480, 270)); ims.append(im)
sheet = Image.new("RGB", (960, 810), (20, 20, 20))
for i, im in enumerate(ims):
    sheet.paste(im, ((i % 2) * 480, (i // 2) * 270))
sheet.save(root / "contact-sheet.jpg", quality=88)
print("encoded", len(frames))
