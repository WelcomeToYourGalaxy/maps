"""Bends each leg of each route around coasts: a least-cost path over a half-degree grid of land and sea (Natural Earth 50m).
Land to land moves overland where it can; changing between land and sea costs extra, so a path only takes ship where the way round by land is much longer.
It follows coastlines, not roads, rivers or mountain passes. Output: routes.json. Run: python3 build_routes.py"""
import json, os, math, heapq
import numpy as np, shapely
from shapely.geometry import shape
here = os.path.dirname(os.path.abspath(__file__)); ext = os.path.join(here, "..", "ext")
R = 0.5; NX, NY = int(360 / R), int(170 / R)            # lat -85..85
ne = json.load(open(os.path.join(ext, "ne_50m_admin_0_countries.geojson")))["features"]
land_g = shapely.unary_union([shapely.make_valid(shape(f["geometry"])) for f in ne]); shapely.prepare(land_g)
xs = -180 + R / 2 + R * np.arange(NX); ys = -85 + R / 2 + R * np.arange(NY)
X, Y = np.meshgrid(xs, ys); LAND = shapely.contains_xy(land_g, X.ravel(), Y.ravel()).reshape(NY, NX)
print("land cells", int(LAND.sum()), "of", NX * NY)
COS = np.cos(np.radians(ys))
def cell(lng, lat): return (int((lng + 180) / R) % NX, min(NY - 1, max(0, int((lat + 85) / R))))
def km(a, b):
    la1, la2 = math.radians(a[1]), math.radians(b[1]); dl = math.radians(b[0] - a[0])
    return 6371 * math.acos(max(-1, min(1, math.sin(la1) * math.sin(la2) + math.cos(la1) * math.cos(la2) * math.cos(dl))))
NB = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1)]
# accounts whose movers went by ship: for these the sea is the cheap way and the land the costly one
SEA = set("portugal_route columbus_caribbean austronesian vikings dutch_indies spanish_philippines atlantic_slave_trade english_north_america british_australia perry_japan opium_wars chola_srivijaya falklands spanish_american_war ww2_pacific scramble_africa french_indochina french_mexico british_india seven_years_war american_revolution portuguese_colonial_war suez_1956 gulf_war indonesia_east_timor japan_empire".split())
def route(a, b, sea=False):
    s, t = cell(*a), cell(*b)
    if s == t: return None
    tx, ty = xs[t[0]], ys[t[1]]
    def h(c): return km((xs[c[0]], ys[c[1]]), (tx, ty)) * (0.58 if sea else 0.78)
    dist = {s: 0.0}; prev = {}; pq = [(h(s), 0.0, s)]; n = 0
    while pq:
        f, d, u = heapq.heappop(pq)
        if u == t: break
        if d > dist.get(u, 1e18): continue
        n += 1
        if n > 400000: return None
        ul = LAND[u[1], u[0]]
        for dx, dy in NB:
            vy = u[1] + dy
            if vy < 0 or vy >= NY: continue
            v = ((u[0] + dx) % NX, vy); vl = LAND[vy, v[0]]
            step = 111 * R * math.hypot(dx * (COS[u[1]] + COS[vy]) / 2, dy)
            w = step * ((1.7 if sea else 1.0) if (ul and vl) else (0.6 if sea else 0.8) if (not ul and not vl) else 1.0) + (0 if ul == vl else (0 if v == t or u == s else (30 if sea else 260)))
            nd = d + w
            if nd < dist.get(v, 1e18): dist[v] = nd; prev[v] = u; heapq.heappush(pq, (nd + h(v), nd, v))
    if t not in prev: return None
    path = [t]
    while path[-1] != s: path.append(prev[path[-1]])
    path.reverse()
    pts = [list(a)] + [[float(xs[c[0]]), float(ys[c[1]])] for c in path[1:-1]] + [list(b)]
    for i in range(1, len(pts)):            # keep longitudes continuous across the date line
        while pts[i][0] - pts[i - 1][0] > 180: pts[i][0] -= 360
        while pts[i][0] - pts[i - 1][0] < -180: pts[i][0] += 360
    return pts
def smooth(p, it=3):
    for _ in range(it):
        q = [p[0]]
        for i in range(len(p) - 1):
            a, b = p[i], p[i + 1]; q.append([a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25]); q.append([a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75])
        q.append(p[-1]); p = q
    return p
def thin(p, tol=0.12):                     # Douglas-Peucker
    if len(p) < 3: return p
    a, b = p[0], p[-1]; dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1e-9; mi, md = 0, 0
    for i in range(1, len(p) - 1):
        d = abs((p[i][0] - a[0]) * dy - (p[i][1] - a[1]) * dx) / L
        if d > md: mi, md = i, d
    return thin(p[:mi + 1], tol)[:-1] + thin(p[mi:], tol) if md > tol else [a, b]
T = json.load(open(os.path.join(ext, "tracks.json"))); out = {}; nl = nr = 0; cache = {}
for eid, trs in T.items():
    for k, pts in trs.items():
        legs = []
        for i in range(len(pts) - 1):
            a, b = pts[i], pts[i + 1]; nl += 1; leg = None
            if max(abs(a[0]), abs(b[0])) <= 180 and abs(a[1]) < 84 and abs(b[1]) < 84 and km(a, b) > 250:
                key = (tuple(a), tuple(b), eid in SEA)
                if key not in cache:
                    p = route(a, b, eid in SEA); cache[key] = [[round(x, 2), round(y, 2)] for x, y in thin(smooth(thin(p, 0.3)))] if p else None
                leg = cache[key]
                if leg and len(leg) > 2: nr += 1
                else: leg = None
            legs.append(leg)
        if any(legs): out.setdefault(eid, {})[k] = legs
s = json.dumps(out, separators=(",", ":")); open(os.path.join(here, "routes.json"), "w").write(s); print("legs", nl, "bent", nr, "routes.json", round(len(s) / 1e6, 2), "MB")
