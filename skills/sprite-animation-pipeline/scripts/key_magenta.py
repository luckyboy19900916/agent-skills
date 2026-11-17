"""Key a flat-magenta generated strip to RGBA: image models cannot emit alpha, so ask for #FF00FF and key it here.

Usage: key_magenta.py IN.png OUT.png   (needs numpy and Pillow)
Use magenta, not green, when the character has green parts (leaves, scarves).
"""
import sys
import numpy as np
from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert('RGB'), dtype=np.float32)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
excess = np.minimum(r, b) - g                       # how magenta a pixel is
dist = np.sqrt((r - 255) ** 2 + g ** 2 + (b - 255) ** 2)
alpha = np.minimum(np.clip((dist - 52) / 58, 0, 1), np.clip(1 - (excess - 72) / 68, 0, 1))
spill = np.clip(excess - 18, 0, None) * (1 - alpha * 0.5)   # pull magenta fringe back toward neutral
out = a.copy(); out[..., 0] -= spill * 0.6; out[..., 2] -= spill * 0.6
rgba = np.dstack([np.clip(out, 0, 255), alpha * 255]).astype(np.uint8)
Image.fromarray(rgba, 'RGBA').save(sys.argv[2])
