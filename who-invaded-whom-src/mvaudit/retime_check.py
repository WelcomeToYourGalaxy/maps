"""Round eighty-seven: checks retime.py's work. For every year a change was moved to or from, the total ground drawn under two
states at once must not grow against borders.before_retime.json by more than 1,000 km2."""
import json, math, collections
src = open('retime.py').read()
import shapely
from shapely.geometry import Polygon, MultiPolygon, GeometryCollection
from shapely.strtree import STRtree
exec(src[src.index('def dec(s):'):src.index('RP = [dec(r)')])
def load(p):
    B = json.load(open(p)); R = B['recs']; RP = [dec(r) for r in B['rings']]; C = {}
    def G(i):
        if i in C: return C[i]
        ps = []
        for poly in R[i][6]:
            sh = RP[poly[0]]
            if len(sh) < 4: continue
            try: ps.append(Polygon(sh, [RP[h] for h in poly[1:] if len(RP[h]) >= 4]))
            except Exception: pass
        C[i] = clean(MultiPolygon(ps) if len(ps) > 1 else ps[0]) if ps else GeometryCollection(); return C[i]
    return B, G
def overlap(B, G, y):
    ids = [i for i, r in enumerate(B['recs']) if r[1] <= y <= r[2]]; gs = [G(i) for i in ids]; t = STRtree(gs); tot = 0
    for a, g in enumerate(gs):
        for b in t.query(g):
            if b > a:
                try: tot += km2(g.intersection(gs[b]))
                except Exception: pass
    return tot
B, G = load('borders.json'); B0, G0 = load('borders.before_retime.json')
yrs = sorted({m[0] for m in B['moves'] if len(m) > 8} | {m[8] for m in B['moves'] if len(m) > 8})
worse = [(y, int(o0), int(o1)) for y in yrs for o0, o1 in [(overlap(B0, G0, y), overlap(B, G, y))] if o1 > o0 + 1000]
print(len(yrs), 'years checked;', len(worse), 'with more ground under two states than before', worse[:10])
