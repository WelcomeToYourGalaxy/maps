"""Which local areas (Kew/TDWG level-3 botanical countries) each map square lies in.

The map's squares are a 256 x 256 Web Mercator grid (square k: column k & 255, row k >> 8).
A square is given every area whose outline touches it; a square on a coast or a small island that touches
none is given the nearest area within half a degree. The page uses this so that squares picked on the map
count a plant only where it lives wild without humans needed, as the local-area choices already do.

Input: level3.geojson from https://github.com/tdwg/wgsrpd (geojson/level3.geojson). Run:
  python3 make_cell_areas.py path/to/level3.geojson
Writes cell_areas.json: {area code: "square numbers in hexadecimal, comma-joined"}.
"""
import json, math, os, sys
from shapely.geometry import shape, box
from shapely.strtree import STRtree

def mlat(j): return math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * j / 256))))

g = json.load(open(sys.argv[1], encoding="utf8"))
codes, geoms = [], []
for f in g["features"]:
    s = shape(f["geometry"])
    if not s.is_valid: s = s.buffer(0)
    codes.append(f["properties"]["LEVEL3_COD"]); geoms.append(s)
tree = STRtree(geoms)
out = {}
for k in range(65536):
    i, j = k & 255, k >> 8
    w = -180 + i * 360 / 256
    b = box(w, mlat(j + 1), w + 360 / 256, mlat(j))
    hit = [q for q in tree.query(b) if geoms[q].intersects(b)]
    if not hit:
        near = tree.query(b.buffer(0.5))
        hit = [q for q in near if geoms[q].distance(b) <= 0.5]
    for q in set(hit):
        out.setdefault(codes[q], []).append(k)
res = {c: ",".join(format(k, "x") for k in sorted(v)) for c, v in sorted(out.items())}
json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cell_areas.json"), "w"), separators=(",", ":"))
print(len(res), "areas,", sum(len(v) for v in out.values()), "square-area pairs")
