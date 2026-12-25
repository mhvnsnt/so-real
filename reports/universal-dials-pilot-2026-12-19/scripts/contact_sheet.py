#!/usr/bin/env python3
"""contact_sheet.py out.jpg cols label1=img1 label2=img2 ..."""
import sys
from PIL import Image, ImageDraw

out, cols = sys.argv[1], int(sys.argv[2])
items = [a.split('=', 1) for a in sys.argv[3:]]
TW = 360
tiles = []
for label, path in items:
    im = Image.open(path).convert('RGB')
    im.thumbnail((TW, 520))
    tile = Image.new('RGB', (TW, im.height + 26), (24, 24, 28))
    tile.paste(im, ((TW - im.width) // 2, 26))
    d = ImageDraw.Draw(tile)
    d.text((8, 6), label, fill=(255, 255, 120))
    tiles.append(tile)
rows = (len(tiles) + cols - 1) // cols
rh = max(t.height for t in tiles)
sheet = Image.new('RGB', (cols * TW, rows * rh), (10, 10, 12))
for i, t in enumerate(tiles):
    sheet.paste(t, ((i % cols) * TW, (i // cols) * rh))
sheet.save(out, quality=88)
print(out, sheet.size)
