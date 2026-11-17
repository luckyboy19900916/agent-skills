"""Register a keyed N-frame strip onto the shipped seed sprite by an anchor region, not the bounding box.

Usage: register_strip.py KEYED_STRIP.png SEED.png FRAMES OUT_DIR [--anchor x0,y0,x1,y1] [--lock-frame1]
  --anchor   part of the seed (fractions of its trimmed box) that does not move in the action; default
             0.50,0.08,0.98,0.62 = the head of a character facing right whose wings or arms are on the left
  --lock-frame1  put the exact seed in frame 1 (only when the animation must start from that shipped pose)
Needs numpy and Pillow. Writes OUT_DIR/01.png..NN.png on one shared canvas and OUT_DIR/meta.json with the
canvas size and where the seed image sits on it (seedX, seedY), so the game can keep the seed's view box.

Why: image models do not keep the edit canvas's scale, and when limbs swing the bounding box changes, so the
official bottom-center alignment makes the body jump. Frames are scaled by frame 1 / seed and aligned on the anchor.
"""
import argparse, json
from pathlib import Path
import numpy as np
from PIL import Image

p = argparse.ArgumentParser()
p.add_argument('strip'); p.add_argument('seed'); p.add_argument('frames', type=int); p.add_argument('out')
p.add_argument('--anchor', default='0.50,0.08,0.98,0.62'); p.add_argument('--lock-frame1', action='store_true')
args = p.parse_args()
out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
strip, seed = Image.open(args.strip).convert('RGBA'), Image.open(args.seed).convert('RGBA')
step = strip.width / args.frames
frames = [strip.crop((round(i * step), 0, round((i + 1) * step), strip.height)) for i in range(args.frames)]
frames = [f.crop(f.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox()) for f in frames]
sb = seed.getbbox(); seed_c = seed.crop(sb)
s = (seed_c.width / frames[0].width + seed_c.height / frames[0].height) / 2
frames = [f.resize((max(1, round(f.width * s)), max(1, round(f.height * s))), Image.LANCZOS) for f in frames]

def premul(im):
    x = np.asarray(im, dtype=np.float32); return x[..., :3] * (x[..., 3:] / 255), x[..., 3] / 255

fx0, fy0, fx1, fy1 = (float(v) for v in args.anchor.split(','))
sw, sh = seed_c.size
hx0, hy0, hx1, hy1 = int(sw * fx0), int(sh * fy0), int(sw * fx1), int(sh * fy1)
t_rgb, t_a = premul(seed_c)
tr, ta = t_rgb[hy0:hy1, hx0:hx1], t_a[hy0:hy1, hx0:hx1]
th, tw = ta.shape
offsets = []
for f in frames:
    f_rgb, f_a = premul(f)
    best = None
    for y0 in range(f.height - th + 1):
        for x0 in range(f.width - tw + 1):
            d = f_rgb[y0:y0 + th, x0:x0 + tw] - tr
            da = f_a[y0:y0 + th, x0:x0 + tw] - ta
            e = float((d * d).mean() + 4000 * (da * da).mean())
            if best is None or e < best[0]:
                best = (e, x0 - hx0, y0 - hy0)
    offsets.append(best[1:])
boxes = [(0, 0, sw, sh)] + [(-ox, -oy, -ox + f.width, -oy + f.height) for (ox, oy), f in zip(offsets, frames)]
L, T = min(b[0] for b in boxes) - 4, min(b[1] for b in boxes) - 4
W, H = max(b[2] for b in boxes) - L + 4, max(b[3] for b in boxes) - T + 4
for i, (box, image) in enumerate(zip(boxes[1:], frames), start=1):
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    if i == 1 and args.lock_frame1:
        c.alpha_composite(seed_c, (-L, -T))
    else:
        c.alpha_composite(image, (box[0] - L, box[1] - T))
    c.save(out / f'{i:02d}.png')
meta = {'width': W, 'height': H, 'seedX': -L - sb[0], 'seedY': -T - sb[1], 'seedWidth': seed.width, 'seedHeight': seed.height, 'scale': round(s, 4), 'offsets': offsets}
(out / 'meta.json').write_text(json.dumps(meta))
print(json.dumps(meta))
