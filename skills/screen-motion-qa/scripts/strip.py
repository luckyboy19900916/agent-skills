#!/usr/bin/env python3
"""Turn frames from frames.mjs into a labelled contact sheet.

Usage: python3 strip.py FRAMES_DIR OUT.png [--cols 6] [--width 195] [--count 30] [--crop X0,Y0,X1,Y1]
Each cell is labelled with its time after the click. With --crop, cells keep the crop at its original size,
which is what reveals dithering or pixel-level dissolves. Requires Pillow.
"""
import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw

parser = argparse.ArgumentParser()
parser.add_argument("frames", type=Path)
parser.add_argument("out", type=Path)
parser.add_argument("--cols", type=int, default=6)
parser.add_argument("--width", type=int, default=195)
parser.add_argument("--count", type=int, default=30)
parser.add_argument("--crop", default="")
args = parser.parse_args()

stamps = json.loads((args.frames / "stamps.json").read_text(encoding="utf-8"))["stamps"]
cells = [("before", Image.open(args.frames / "f_000_before.png"))]
cells += [(f"+{ms / 1000:.2f}s", Image.open(args.frames / f"f_{i:03d}.png")) for i, ms in stamps[: args.count - 1]]
box = tuple(int(v) for v in args.crop.split(",")) if args.crop else None
images = []
for label, image in cells:
    image = image.convert("RGB")
    if box:
        image = image.crop(box)
    else:
        image = image.resize((args.width, round(image.height * args.width / image.width)), Image.LANCZOS)
    images.append((label, image))
w, h = images[0][1].size
rows = (len(images) + args.cols - 1) // args.cols
sheet = Image.new("RGB", (args.cols * w, rows * (h + 16)), (255, 255, 255))
draw = ImageDraw.Draw(sheet)
for k, (label, image) in enumerate(images):
    x, y = (k % args.cols) * w, (k // args.cols) * (h + 16)
    sheet.paste(image, (x, y + 16))
    draw.text((x + 3, y + 2), label, fill=(0, 0, 0))
args.out.parent.mkdir(parents=True, exist_ok=True)
sheet.save(args.out)
print(args.out, sheet.size)
