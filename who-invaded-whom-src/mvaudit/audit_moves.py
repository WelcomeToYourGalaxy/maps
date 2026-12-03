"""For every border change in borders.json, measure: kept = share of the moved land that the losing state still holds the year
of the change (overlapping outlines, not a transfer); iou = overlap between a new state's outline and the loser's outline the
year before (a renaming or a new ruling house in the same land)."""
import json, sys, math, collections, shapely
from shapely.geometry import Polygon, MultiPolygon
B = json.load(open(sys.argv[1])); N = B['names']; R = B['rings']; RC = B['recs']
def dec(s):
    pts = []; i = 0; x = y = 0
    while i < len(s):
        vals = []
        for _ in range(2):
            r = sh = 0
            while True:
                b = ord(s[i]) - 63; i += 1; r |= (b & 0x1f) << sh; sh += 5
                if b < 0x20: break
            vals.append(~(r >> 1) if r & 1 else r >> 1)
        x += vals[0]; y += vals[1]; pts.append((x / 100, y / 100))
    return pts
G = {}
def geom(ri):
    if ri in G: return G[ri]
    polys = []
    for pr in RC[ri][6]:
        rr = [dec(R[k]) for k in pr]; rr = [r for r in rr if len(r) >= 3]
        if rr: polys.append(Polygon(rr[0], rr[1:]))
    g = shapely.make_valid(MultiPolygon([p for p in polys if not p.is_empty]) if len(polys) > 1 else polys[0]) if polys else Polygon()
    if g.geom_type not in ('Polygon', 'MultiPolygon'): g = shapely.unary_union([x for x in getattr(g, 'geoms', [g]) if x.geom_type in ('Polygon', 'MultiPolygon')])
    G[ri] = g; return g
byn = collections.defaultdict(list)
for i, r in enumerate(RC): byn[r[0]].append(i)
def at(n, y):
    for i in byn[n]:
        if RC[i][1] <= y <= RC[i][2]: return i
    return -1
out = {}
for k, m in enumerate(B['moves']):
    y, a, b = m[0], m[1], m[2]
    ra, rap, rb, rbn = at(a, y), at(a, y - 1), at(b, y - 1), at(b, y)
    rec = {'kept': 0.0, 'iou': 0.0}
    try:
        if ra >= 0 and rb >= 0:
            ga = geom(ra); gb = geom(rb)
            part = (ga if rap < 0 else ga.difference(geom(rap))).intersection(gb)
            if not part.is_empty and part.area > 0:
                if rbn >= 0: rec['kept'] = round(part.intersection(geom(rbn)).area / part.area, 3)
            if rap < 0:
                u = ga.union(gb).area
                if u > 0: rec['iou'] = round(ga.intersection(gb).area / u, 3)
    except Exception as e: rec['err'] = str(e)[:60]
    out[f"{y}|{N[a]}|{N[b]}"] = rec
    if k % 1000 == 0: print(k, file=sys.stderr)
json.dump(out, open(sys.argv[2], 'w'))
