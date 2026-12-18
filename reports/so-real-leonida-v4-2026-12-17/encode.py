from PIL import Image, ImageDraw, ImageFont
import pathlib, subprocess
root = pathlib.Path(__file__).parent.parent
frames = sorted((root / "work/frames").glob("*.png"))
assert len(frames) == 144, len(frames)
out = root / "work/captioned"; out.mkdir(exist_ok=True)
try: font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
except Exception: font = ImageFont.load_default()
CAPS = [
    (36, "Leonida LIVE v4: Pond (bob) + 4 pedestrians on real road/sidewalks, feet ground-clamped"),
    (72, "8 cars both lanes: following/braking spacing, brake lights, traffic-light cycle"),
    (108, "Pedestrians doing stuff: walk, phone, wave, cross street (cars brake for crossing)"),
    (144, "Real Leonida ground/road/buildings/POI data + our animation/physics - not GTA engine"),
]
for i, f in enumerate(frames, 1):
    im = Image.open(f).convert("RGB"); d = ImageDraw.Draw(im)
    txt = next(c for lim, c in CAPS if i <= lim)
    d.rectangle([0, im.height - 36, im.width, im.height], fill=(10, 12, 18))
    d.text((12, im.height - 29), txt, fill=(255, 255, 255), font=font)
    im.save(out / f"f_{i:04d}.png")
subprocess.run(["ffmpeg", "-y", "-framerate", "12", "-i", str(out / "f_%04d.png"),
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19", "-r", "12",
                str(root / "so-real-leonida-v4.mp4")], check=True, capture_output=True)
sel = [0, 29, 59, 89, 119, 143]
ims = []
for i in sel:
    im = Image.open(out / f"f_{i+1:04d}.png"); im.thumbnail((480, 270)); ims.append(im)
sheet = Image.new("RGB", (960, 810), (20, 20, 20))
for i, im in enumerate(ims):
    sheet.paste(im, ((i % 2) * 480, (i // 2) * 270))
sheet.save(root / "contact-sheet.jpg", quality=88)
print("encoded", len(frames))
