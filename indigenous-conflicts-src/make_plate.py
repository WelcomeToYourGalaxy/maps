# Letters the atlas plate's cartouche for indigenous_environmental_conflicts.html.
# The plate it starts from is the one already inside that page (same painted base as the others),
# so run it as:  python3 make_plate.py ../indigenous_environmental_conflicts.html
# It refills the parchment, letters it, writes plate.webp and puts the new plate back into the page.
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, sys, re, base64, io
page = sys.argv[1]
html = open(page, encoding='utf-8').read()
m = re.search(r'(window\.PLATE_IMG = "data:image/webp;base64,)([A-Za-z0-9+/=]+)(")', html)
src = Image.open(io.BytesIO(base64.b64decode(m.group(2)))).convert('RGBA')
x0, y0, x1, y1 = 27, 997, 196, 1112
p = np.array(src).astype(np.float32)
# the old lettering ran almost edge to edge, so the clean parchment is only the outer 4 px each side
lcol = p[y0:y1, x0:x0 + 4, :3].mean(axis=1); rcol = p[y0:y1, x1 - 4:x1, :3].mean(axis=1)
blur = lambda c: np.array(Image.fromarray(c.astype(np.uint8)[:, None, :]).filter(ImageFilter.GaussianBlur(14)))[:, 0, :].astype(np.float32)
lcol, rcol = blur(lcol), blur(rcol)
t = np.linspace(0, 1, x1 - x0)[None, :, None]
fill = lcol[:, None, :] * (1 - t) + rcol[:, None, :] * t
fill += np.random.default_rng(7).normal(0, 2.2, fill.shape)
p[y0:y1, x0:x1, :3] = np.clip(fill, 0, 255)
img = Image.fromarray(np.clip(p, 0, 255).astype(np.uint8), 'RGBA'); d = ImageDraw.Draw(img)
ink = (78, 60, 37, 255)
def font(sz, wt):
    f = ImageFont.truetype('../who-invaded-whom-src/cinzel.ttf', sz)
    try: f.set_variation_by_axes([wt])
    except Exception: pass
    return f
f1 = font(15, 500); f2 = font(22, 800); cx = (24 + 198) / 2
def centred(text, f, y, sp):
    w = sum(d.textlength(c, font=f) for c in text) + sp * (len(text) - 1); x = cx - w / 2
    for c in text: d.text((x, y), c, font=f, fill=ink); x += d.textlength(c, font=f) + sp
    return w
centred('INDIGENOUS', f1, 1009, 2.0)
centred('ENVIRONMENTAL', f1, 1029, 1.0)
d.line([(cx - 52, 1056), (cx + 52, 1056)], fill=ink, width=2)
centred('CONFLICTS', f2, 1064, 1.5)
buf = io.BytesIO(); img.save(buf, 'WEBP', quality=90, method=6)
open('plate.webp', 'wb').write(buf.getvalue())
html = html[:m.start(2)] + base64.b64encode(buf.getvalue()).decode() + html[m.end(2):]
open(page, 'w', encoding='utf-8').write(html)
bg = Image.new('RGBA', img.size, (20, 30, 30, 255)); bg.alpha_composite(img); bg.convert('RGB').crop((0, 960, 260, 1140)).resize((780, 540)).save('/tmp/check_cart.png')
print('plate', len(buf.getvalue()), 'bytes; alpha kept:', np.array_equal(np.array(src)[..., 3], np.array(Image.open(io.BytesIO(buf.getvalue())).convert('RGBA'))[..., 3]))
