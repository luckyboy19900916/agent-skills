#!/usr/bin/env python3
"""Compose one side-by-side review image: source visual target on the left, rendered implementation on the right.

Usage: python3 pair.py SOURCE.png IMPLEMENTATION.png OUT.png [--height 844] [--max-source-width 780]
Small pixel-art sources are scaled with nearest neighbour; larger ones with Lanczos. Requires Pillow.
"""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw

parser = argparse.ArgumentParser()
parser.add_argument("source", type=Path)
parser.add_argument("implementation", type=Path)
parser.add_argument("out", type=Path)
parser.add_argument("--height", type=int, default=844)
parser.add_argument("--max-source-width", type=int, default=780)
args = parser.parse_args()

src = Image.open(args.source).convert("RGB")
impl = Image.open(args.implementation).convert("RGB")
scale = min(args.height / src.height, args.max_source_width / src.width)
resample = Image.NEAREST if src.width < 600 else Image.LANCZOS
src2 = src.resize((round(src.width * scale), round(src.height * scale)), resample)
canvas = Image.new("RGB", (src2.width + 24 + impl.width, max(args.height, impl.height) + 28), (255, 255, 255))
canvas.paste(src2, (0, 28 + (args.height - src2.height) // 2))
canvas.paste(impl, (src2.width + 24, 28))
draw = ImageDraw.Draw(canvas)
draw.text((4, 6), f"LEFT: source visual target ({args.source.name}, {src.width}x{src.height})", fill=(0, 0, 0))
draw.text((src2.width + 28, 6), f"RIGHT: rendered implementation ({impl.width}x{impl.height})", fill=(0, 0, 0))
args.out.parent.mkdir(parents=True, exist_ok=True)
canvas.save(args.out)
print(args.out, canvas.size)
