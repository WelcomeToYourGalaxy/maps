# -*- coding: utf-8 -*-
"""Builds satellite_industry.html (Who Owns Orbit). Run from the repository root:  python3 satellite-industry-src/build.py [out.html]
The page shell, basemaps and box handling are shared with prison_industry_world.html; the Atlas plate is lettered here."""
import sys, os, io, re, json, base64
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"; REPO = os.environ.get("MAPS_REPO", HERE + "../")
OUT = sys.argv[1] if len(sys.argv) > 1 else REPO + "satellite_industry.html"
TITLE = "Who Owns Orbit"
rd = lambda p: open(p, encoding="utf-8").read()
head = rd(REPO + "prison-industry-src/shell_head.html")
head = head.replace("family=Marcellus&", "family=Inter:wght@400;600&family=Marcellus&", 1)
assert head.count("The Captive Market") == 2
head = head.replace("The Captive Market", TITLE)
head = head.replace("Reference library: <span id=\"libN\"></span> essays", "Reference library: <span id=\"libN\"></span> write-ups")
head = head.replace(">Whole map</button>", ">Whole world</button>").replace("Zoom back out to the whole map", "Zoom back out to the whole world")
assert "Whole world" in head and "write-ups" in head
CSS = rd(REPO + "prison-industry-world-src/boxes.css") + """
#key h1{font:400 23px/1.15 'Marcellus','Georgia',serif;letter-spacing:2.6px;text-transform:uppercase}
.secbar{display:flex;border-radius:2px;overflow:hidden}
.seg .chk{font-size:12.4px}
"""
head = head.replace("</style>", CSS + "</style>", 1)
bm = rd(REPO + "prison-industry-world-src/basemaps.html")

# ---- the pieces of the shared engine this map uses unchanged
eng = rd(REPO + "prison-industry-world-src/app_c.js").split("\n")
def lines(a, b, must):
    s = "\n".join(eng[a - 1:b]); assert must in eng[a - 1], (a, eng[a - 1][:60]); return s
PAL = "\n".join([lines(64, 70, "const PAL = {"), lines(72, 73, "const SC_DARK"), lines(77, 81, "const UNSC")])
ARC = lines(237, 245, "function arc(a, b)")
TIP = lines(273, 274, 'const tt = $("#ttip")')
BOXES = lines(499, 548, "function freeze(el)")
FACTS = lines(564, 570, "function facts(list)")
app = rd(HERE + "app.js")
for k, v in (("PAL", PAL), ("ARC", ARC), ("TIP", TIP), ("BOXES", BOXES), ("FACTS", FACTS), ("PAGES", rd(HERE + "pages.js"))):
    assert "/*@@%s@@*/" % k in app, k; app = app.replace("/*@@%s@@*/" % k, v)
assert "@@" not in app

# ---- the Atlas plate, lettered for this map (same steps as space-src/build.py)
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
src = Image.open(REPO + "space-src/plate.webp").convert("RGBA")
x0, y0, x1, y1 = 27, 997, 196, 1112
p = np.array(src).astype(np.float32)
lcol = p[y0:y1, x0:x0 + 6, :3].mean(axis=1); rcol = p[y0:y1, x1 - 6:x1, :3].mean(axis=1)
blur = lambda c: np.array(Image.fromarray(c.astype(np.uint8)[:, None, :]).filter(ImageFilter.GaussianBlur(4)))[:, 0, :].astype(np.float32)
lcol, rcol = blur(lcol), blur(rcol)
t = np.linspace(0, 1, x1 - x0)[None, :, None]
fill = lcol[:, None, :] * (1 - t) + rcol[:, None, :] * t
fill += np.random.default_rng(7).normal(0, 2.2, fill.shape)
p[y0:y1, x0:x1, :3] = np.clip(fill, 0, 255)
img = Image.fromarray(np.clip(p, 0, 255).astype(np.uint8), "RGBA"); d = ImageDraw.Draw(img)
ink = (78, 60, 37, 255)
def font(sz):
    f = ImageFont.truetype(REPO + "stock-market-src/cinzel.ttf", sz)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    return f
cx = (24 + 198) / 2
def centred(text, f, y, sp):
    w = sum(d.textlength(c, font=f) for c in text) + sp * (len(text) - 1); x = cx - w / 2
    assert w < (x1 - x0) - 10, (text, w)
    for c in text: d.text((x, y), c, font=f, fill=ink); x += d.textlength(c, font=f) + sp
centred("WHO OWNS", font(21), 1016, 2.0)
d.line([(cx - 52, 1054), (cx + 52, 1054)], fill=ink, width=2)
centred("ORBIT", font(26), 1062, 3.4)
buf = io.BytesIO(); img.save(buf, "WEBP", quality=90, method=6)
open(HERE + "plate.webp", "wb").write(buf.getvalue())
bg = Image.new("RGBA", img.size, (20, 30, 30, 255)); bg.alpha_composite(img); bg.convert("RGB").crop((0, 960, 260, 1140)).resize((780, 540)).save("/tmp/check_cart.png")
plate = "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()

data = rd(HERE + "data.json")
D = json.loads(data); assert len(D["R"]) > 1500 and D["T"]["pay"] > 25000
out = head + bm + '\n<script>\nwindow.PLATE_IMG = "' + plate + '";\nvar DATA = ' + data + ";\n</script>\n<script>\n" + rd(HERE + "essays.js") + "\n" + app + "\n</script>\n</body>\n</html>\n"
open(OUT, "w", encoding="utf-8").write(out)
print(OUT, len(out), "bytes;", len(D["R"]), "organisations")
