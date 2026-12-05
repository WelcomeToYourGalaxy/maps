"""Round eighty-seven: makes border changes play in the year they happened, where data/mvyear.js gives that year and it differs
from the border data's year. The user agreed (round eighty-six) to edit the outline dates for this.

How. The border data gives each state's outline for a span of years. A change "Y|gainer|loser" is the land L that the gainer's
outline gains at Y inside the loser's outline of the year before. Moving the whole outline boundary of the two states from Y to the
right year R would drag along every other change those states make at Y, so instead only the land L is moved:
  - right year earlier (R < Y): for the years R to Y-1, the part of L the loser holds in each stretch of years passes to the gainer.
  - right year later (R > Y): for the years Y to R-1, the part of L the gainer holds in each stretch passes back to the loser.
  A state with no outline in a stretch is given one made of that land alone. The two outlines are cut at each other's dates, so
  only land the one state really holds in the border data is handed over, and nothing is drawn under two states by the move.
An outline that spans the right year is split there; outlines outside the span are untouched.
A change is moved only when the land is where the move assumes: for R < Y, nine tenths of L must lie inside the loser's outline in
every year from R to Y-1; for R > Y, nine tenths of L must lie inside the gainer's outline in every year from Y to R-1; and in those
years no third state may hold more than a tenth of it, so the move never draws two states on the same ground. It is not
moved where L is under 400 km2, where the change is marked x, o or s (no land passed), or where the shift is over 150 years.
The change keeps its key: index 8 of the change holds the border data's own year, and index 0 the year it now plays, so every
note, hand link and mark keyed "year|gainer|loser" carries over. Recs and changes are re-sorted by year, as the page expects.
Run from who-invaded-whom-src: python3 retime.py borders.json  (keeps a copy as borders.before_retime.json)
"""
import json, sys, math, re, collections, shutil
import shapely
from shapely.geometry import Polygon, MultiPolygon, GeometryCollection

path = sys.argv[1] if len(sys.argv) > 1 else 'borders.json'
B = json.load(open(path)); N = B['names']; R = B['recs']; M = B['moves']; RINGS = B['rings']
if any(len(m) > 8 for m in M): sys.exit('already retimed: the changes carry a ninth field')

def dec(s):
    out = []; x = y = 0; i = 0
    while i < len(s):
        for w in (0, 1):
            sh = 0; res = 0
            while True:
                b = ord(s[i]) - 63; i += 1; res |= (b & 0x1f) << sh; sh += 5
                if b < 0x20: break
            d = ~(res >> 1) if res & 1 else (res >> 1)
            if w == 0: x += d
            else: y += d
        out.append((x / 100, y / 100))
    return out
def enc(v):
    v = ~(v << 1) if v < 0 else (v << 1); o = ''
    while v >= 0x20: o += chr((0x20 | (v & 0x1f)) + 63); v >>= 5
    return o + chr(v + 63)
def ring(r):
    o = []; px = py = 0; first = True
    for x, y in r:
        ix, iy = round(x * 100), round(y * 100)
        if not first and ix == px and iy == py: continue
        o.append(enc(ix - px) + enc(iy - py)); px, py = ix, iy; first = False
    return ''.join(o)
def km2(g):
    if g is None or g.is_empty: return 0.0
    return g.area * math.cos(math.radians(max(-85, min(85, g.centroid.y)))) * 12392.0
def polys(g):
    if g is None or g.is_empty: return []
    if g.geom_type == 'Polygon': return [g]
    if g.geom_type == 'MultiPolygon': return list(g.geoms)
    return [p for x in getattr(g, 'geoms', []) for p in polys(x)]
def clean(g):
    g = shapely.make_valid(g)
    ps = [p for p in polys(g) if p.area > 0]
    return MultiPolygon(ps) if len(ps) > 1 else (ps[0] if ps else GeometryCollection())

RP = [dec(r) for r in RINGS]
def geom(rec):
    ps = []
    for poly in rec[6]:
        sh = RP[poly[0]]
        if len(sh) < 4: continue
        try: ps.append(Polygon(sh, [RP[h] for h in poly[1:] if len(RP[h]) >= 4]))
        except Exception: pass
    return clean(MultiPolygon(ps) if len(ps) > 1 else ps[0]) if ps else GeometryCollection()

# each state's outlines as a list of intervals [from, to, geometry or None, original rec index or None (None = rewritten)]
ST = collections.defaultdict(list)
for i, r in enumerate(R): ST[r[0]].append([r[1], r[2], None, i])
for s in ST: ST[s].sort(key=lambda t: t[0])
def g_of(t):
    if t[2] is None: t[2] = geom(R[t[3]])
    return t[2]
def at(s, y):
    for t in ST[s]:
        if t[0] <= y <= t[1]: return t
    return None
def split(s, y):
    """make sure no interval of state s spans the boundary between y-1 and y"""
    L = ST[s]
    for k, t in enumerate(L):
        if t[0] < y <= t[1]:
            g = g_of(t)
            a = [t[0], y - 1, g, t[3]]; b = [y, t[1], g, t[3]]
            L[k:k + 1] = [a, b]; return
def span(s, y0, y1):
    split(s, y0); split(s, y1 + 1)
    return [t for t in ST[s] if t[0] >= y0 and t[1] <= y1]
def others(s1, s2, y0, y1, Lg, most=0.1):
    """no state but s1 and s2 may hold more than a tenth of the land in the years y0 to y1"""
    a = km2(Lg); bx = Lg.bounds
    for s, L in ST.items():
        if s in (s1, s2): continue
        for t in L:
            if t[1] < y0 or t[0] > y1: continue
            g = g_of(t)
            if g.is_empty: continue
            b = g.bounds
            if b[0] > bx[2] or b[2] < bx[0] or b[1] > bx[3] or b[3] < bx[1]: continue
            try:
                if km2(g.intersection(Lg)) > most * a: return False
            except Exception: return False
    return True
def covers(s, y0, y1, Lg, need=0.9):
    a = km2(Lg); y = y0
    for t in sorted([t for t in ST[s] if t[1] >= y0 and t[0] <= y1], key=lambda t: t[0]):
        if t[0] > y: return False
        try:
            if km2(g_of(t).intersection(Lg)) < need * a: return False
        except Exception: return False
        y = t[1] + 1
    return y > y1

MY = {k: int(v) for k, v in re.findall(r'"(-?\d+\|[^"]+)"\s*:\s*(-?\d+)', open('data/mvyear.js').read())}
MK = dict(re.findall(r'^"([^"]+)"\s*:\s*"(\w)"', re.search(r'\{(.*)\}', open('data/mvkind.js').read(), re.S).group(1), re.M))
key = lambda m: '%d|%s|%s' % (m[0], N[m[1]], N[m[2]])
stat = collections.Counter(); moved = []
for i, m in enumerate(M):
    k = key(m)
    if k not in MY: continue
    Y, RY, g, l = m[0], MY[k], m[1], m[2]
    kind = MK.get(k) or (m[7] if len(m) > 7 else '')
    if RY == Y: stat['same year'] += 1; continue
    if kind in ('x', 'o', 's'): stat['marked ' + kind + ', no land passed'] += 1; continue
    if abs(RY - Y) > 150: stat['shift over 150 years'] += 1; continue
    gn, gp, lp = at(g, Y), at(g, Y - 1), at(l, Y - 1)
    if gn is None or lp is None: stat['no outline to work from'] += 1; continue
    try:
        gained = g_of(gn) if gp is None else g_of(gn).difference(g_of(gp))
        Lg = clean(gained.intersection(g_of(lp)))
    except Exception: stat['geometry error'] += 1; continue
    if km2(Lg) < 400: stat['under 400 km2'] += 1; continue
    if RY < Y:
        if not covers(l, RY, Y - 1, Lg): stat['loser did not hold the land in the years between'] += 1; continue
        if not others(g, l, RY, Y - 1, Lg): stat['a third state held the land in the years between'] += 1; continue
        y0, y1, src_, dst = RY, Y - 1, l, g
    else:
        if not covers(g, Y, RY - 1, Lg): stat['gainer did not hold the land in the years between'] += 1; continue
        if not others(g, l, Y, RY - 1, Lg): stat['a third state held the land in the years between'] += 1; continue
        y0, y1, src_, dst = Y, RY - 1, g, l
    # a move must never wipe a state off the map: if the holder has no outline outside these years and would keep less than 400 km2
    # in every one of them, the change is left in the border data's year
    if not any(t[1] < y0 or t[0] > y1 for t in ST[src_]):
        try: keep = max(km2(g_of(t).difference(Lg)) for t in ST[src_] if t[1] >= y0 and t[0] <= y1)
        except Exception: keep = 0
        if keep < 400: stat['would leave a state with no land at all'] += 1; continue
    # the two states' outlines are cut at each other's dates, so that in every stretch of years exactly the part of the land the
    # holder (src_) has in that stretch passes to the other state (dst): nothing is ever drawn under two states by the move
    cuts = {y0, y1 + 1}
    for st in (src_, dst):
        for t in ST[st]:
            if y0 < t[0] <= y1: cuts.add(t[0])
            if y0 <= t[1] < y1: cuts.add(t[1] + 1)
    for c in sorted(cuts):
        split(src_, c); split(dst, c)
    for t in [t for t in ST[src_] if t[0] >= y0 and t[1] <= y1]:
        try: piece = clean(Lg.intersection(g_of(t)))
        except Exception: continue
        if piece.is_empty: continue
        t[2] = clean(g_of(t).difference(piece)); t[3] = None
        d = [u for u in ST[dst] if u[0] == t[0] and u[1] == t[1]]
        if d: d[0][2] = clean(g_of(d[0]).union(piece)); d[0][3] = None
        else: ST[dst].append([t[0], t[1], piece, None]); ST[dst].sort(key=lambda u: u[0])
    moved.append(i); stat['moved'] += 1

# rebuild recs: untouched intervals keep their rings; rewritten ones are encoded afresh
ridx = {s: j for j, s in enumerate(RINGS)}
def addring(r):
    s = ring(r)
    if s not in ridx: ridx[s] = len(RINGS); RINGS.append(s)
    return ridx[s]
out = []
for s, L in ST.items():
    for t in L:
        if t[3] is not None:
            r = R[t[3]]; out.append([s, t[0], t[1], r[3], r[4], r[5], r[6]]); continue
        ps = [p for p in polys(t[2]) if km2(p) > 1]
        if not ps or sum(km2(p) for p in ps) < 400: continue   # a sliver left over is not an outline: the same 400 km2 floor as the first build
        pp = []
        for p in ps:
            ex = list(p.exterior.coords)
            if len(ex) < 4: continue
            rr = [addring(ex)] + [addring(list(h.coords)) for h in p.interiors if len(h.coords) >= 4]
            pp.append(rr)
        if not pp: continue
        big = max(ps, key=lambda x: x.area); c = big.centroid
        if not big.contains(c): c = big.representative_point()
        out.append([s, t[0], t[1], round(c.x, 2), round(c.y, 2), round(math.sqrt(max(km2(big), 0)) / 111, 1), pp])
out.sort(key=lambda r: (r[1], N[r[0]]))
for i in moved:
    m = M[i]; Y = m[0]; m[0] = MY[key(m)]
    while len(m) < 8: m.append('')
    m.append(Y)
for m in M:
    while len(m) < 8: m.append('')
M.sort(key=lambda m: m[0])
B['recs'] = out; B['rings'] = RINGS
shutil.copy(path, path.replace('.json', '.before_retime.json'))
json.dump(B, open(path, 'w'), separators=(',', ':'))
print('changes with a right year', sum(1 for m in M if key(m) in MY or (len(m) > 8 and m[8] != '')))
for k, v in stat.most_common(): print('  %-52s %d' % (k, v))
print('recs', len(R), '->', len(out), '| rings', len(RINGS))
