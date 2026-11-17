#!/usr/bin/env python3
"""Copy a built web game and inject one calibration defect: a transparent layer that swallows input.

Usage: python3 inject_overlay.py DIST_DIR OUT_DIR [--bottom 24]
The layer covers the bottom N percent of the viewport (where start buttons usually sit) and stops pointer,
mouse, touch and click events, so a real player cannot press what is underneath while internal start
functions still work. Never run this on the original build; it writes only to OUT_DIR.
"""
import argparse
import shutil
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("dist", type=Path)
parser.add_argument("out", type=Path)
parser.add_argument("--bottom", type=int, default=24, help="percent of viewport height to cover")
args = parser.parse_args()

assert not args.out.exists(), f"{args.out} already exists"
shutil.copytree(args.dist, args.out)
index = args.out / "index.html"
html = index.read_text(encoding="utf-8")
assert "</body>" in html, "index.html has no </body>"
layer = (
    f'<div id="qa-swallow" style="position:fixed;left:0;right:0;bottom:0;height:{args.bottom}%;z-index:2147483647"></div>\n'
    '<script>for(const t of ["pointerdown","pointerup","mousedown","mouseup","touchstart","touchend","click"])'
    'document.getElementById("qa-swallow").addEventListener(t,e=>{e.stopPropagation();e.preventDefault()})</script>\n'
)
index.write_text(html.replace("</body>", layer + "</body>", 1), encoding="utf-8")
print("injected input-swallowing layer into", index)
