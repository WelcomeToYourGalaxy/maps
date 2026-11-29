"""Packs the Cliopatria polity borders (Seshat Global History Databank, CC BY 4.0) for the map and works out,
for every change of border, which state the land came from. Input: cliopatria.geojson run through mapshaper
(-filter Type=="POLITY" -simplify visvalingam weighted interval=1500 keep-shapes -o precision=0.01)."""
import json, sys, math, collections
import shapely
from shapely.geometry import shape
from shapely.strtree import STRtree

src, out = sys.argv[1], sys.argv[2]
# names in brackets are umbrella groupings drawn over their own members (the members carry MemberOf), so they are left out
feats = [f for f in json.load(open(src))["features"] if f["geometry"] and not f["properties"]["Name"].startswith("(")]
feats.sort(key=lambda f: (f["properties"]["FromYear"], f["properties"]["Name"]))

def enc(v):
    v = ~(v << 1) if v < 0 else (v << 1); o = ""
    while v >= 0x20: o += chr((0x20 | (v & 0x1f)) + 63); v >>= 5
    return o + chr(v + 63)
def ring(r):
    o = []; px = py = 0; first = True
    for x, y in r:
        ix, iy = round(x * 100), round(y * 100)
        if not first and ix == px and iy == py: continue
        o.append(enc(ix - px) + enc(iy - py)); px, py = ix, iy; first = False
    return "".join(o)
def km2(g):
    if g.is_empty: return 0.0
    return g.area * math.cos(math.radians(max(-85, min(85, g.centroid.y)))) * 12392.0

names, nidx, meta = [], {}, []
rings, ridx = [], {}
recs, geoms = [], []
for f in feats:
    p = f["properties"]; n = p["Name"]
    if n not in nidx: nidx[n] = len(names); names.append(n); meta.append([(p.get("MemberOf") or "").strip("()"), p.get("Wikipedia") or ""])
    g = f["geometry"]; P = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    polys = []
    for poly in P:
        rr = []
        for r in poly:
            if len(r) < 4: continue
            s = ring(r)
            if s not in ridx: ridx[s] = len(rings); rings.append(s)
            rr.append(ridx[s])
        if rr: polys.append(rr)
    sg = shapely.make_valid(shape(g))
    if sg.geom_type not in ("Polygon", "MultiPolygon"): sg = shapely.unary_union([x for x in getattr(sg, "geoms", [sg]) if x.geom_type in ("Polygon", "MultiPolygon")])
    big = max(getattr(sg, "geoms", [sg]), key=lambda x: x.area) if not sg.is_empty else sg
    c = big.centroid if not big.is_empty else None
    if c is not None and not big.contains(c): c = big.representative_point()
    recs.append([nidx[n], p["FromYear"], p["ToYear"], round(c.x, 2) if c else 0, round(c.y, 2) if c else 0, round(math.sqrt(max(km2(big), 0)) / 111, 1), polys])
    geoms.append(sg)

# ---- who the land came from ----
tree = STRtree(geoms)
byname = collections.defaultdict(list)
for i, r in enumerate(recs): byname[r[0]].append(i)
def at(name, y):
    for i in byname[name]:
        if recs[i][1] <= y <= recs[i][2]: return i
    return -1
moves = []
for i, r in enumerate(recs):
    a, f = r[0], r[1]
    if f <= -3400: continue
    pi = at(a, f - 1)
    gained = geoms[i] if pi < 0 else geoms[i].difference(geoms[pi])
    if gained.is_empty or km2(gained) < 300: continue
    for j in tree.query(gained):
        b = recs[j]
        if b[0] == a or not (b[1] <= f - 1 <= b[2]): continue
        try: part = gained.intersection(geoms[j])
        except Exception: continue
        if part.is_empty: continue
        ar = km2(part)
        if ar < 400: continue
        per = part.length * 111.0
        if per > 0 and ar / (per / 2) < 6 and ar < 0.25 * km2(geoms[j]): continue   # a thin sliver along a border: drawing noise, not a change
        bigp = max(getattr(part, "geoms", [part]), key=lambda x: x.area if hasattr(x, "area") else 0)
        c = bigp.representative_point()
        gone = at(b[0], f) < 0
        share = ar / max(1.0, km2(geoms[j]))
        moves.append([f, a, b[0], round(c.x, 2), round(c.y, 2), int(round(ar)), (1 if pi < 0 else 0) | (2 if gone else 0) | (4 if share > 0.6 else 0)])
moves.sort()
json.dump({"names": names, "meta": meta, "rings": rings, "recs": recs, "moves": moves}, open(out, "w"), ensure_ascii=False, separators=(",", ":"))
print("names", len(names), "rings", len(rings), "recs", len(recs), "moves", len(moves))
