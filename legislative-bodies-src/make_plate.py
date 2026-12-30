# Letters the Atlas plate's cartouche for this map, starting from the Infiltration Map's plate
# (same painted base). Run: python3 make_plate.py   -> writes plate.webp
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, os
HERE = os.path.dirname(os.path.abspath(__file__))
src = Image.open(os.path.join(HERE, '..', 'secret-society-src', 'plate.webp')).convert('RGBA')
x0, y0, x1, y1 = 27, 1002, 196, 1106
p = np.array(src).astype(np.float32)
lcol = p[y0:y1, x0:x0 + 6, :3].mean(axis=1); rcol = p[y0:y1, x1 - 6:x1, :3].mean(axis=1)
blur = lambda c: np.array(Image.fromarray(c.astype(np.uint8)[:, None, :]).filter(ImageFilter.GaussianBlur(4)))[:, 0, :].astype(np.float32)
lcol, rcol = blur(lcol), blur(rcol)
t = np.linspace(0, 1, x1 - x0)[None, :, None]
fill = lcol[:, None, :] * (1 - t) + rcol[:, None, :] * t
fill += np.random.default_rng(7).normal(0, 2.2, fill.shape)
p[y0:y1, x0:x1, :3] = np.clip(fill, 0, 255)
img = Image.fromarray(np.clip(p, 0, 255).astype(np.uint8), 'RGBA'); d = ImageDraw.Draw(img)
ink = (78, 60, 37, 255)
def font(sz):
    f = ImageFont.truetype(os.path.join(HERE, '..', 'financial-system-src', 'cinzel.ttf'), sz)
    try: f.set_variation_by_axes([600])
    except Exception: pass
    return f
cx = (x0 + x1) / 2
def centred(text, f, y, sp):
    w = sum(d.textlength(c, font=f) for c in text) + sp * (len(text) - 1); x = cx - w / 2
    for c in text: d.text((x, y), c, font=f, fill=ink); x += d.textlength(c, font=f) + sp
centred('EVERY SEAT,', font(15), 1030, 1.2)
centred('EVERY OFFICE', font(15), 1055, 0.8)
img.save(os.path.join(HERE, 'plate.webp'), 'WEBP', quality=90, method=6)
