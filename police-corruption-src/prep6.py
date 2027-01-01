# -*- coding: utf-8 -*-
"""Round of 1 January 2027: puts every case dot at a real place.
Run once, on the output of prep4.py and prep5.py. data/case_places2.json holds, by article title, the town or building used and
any corrected year, country or description; null drops the dot. Country labels are then read from the point itself."""
import json, math, os, re
H = os.path.dirname(os.path.abspath(__file__)) + "/"
F = json.load(open(H + "data/cases.json")); FIX = json.load(open(H + "data/case_places2.json"))
assert "round7" not in F, "already applied"
L = F["cases"]; titles = {c[2] for c in L}
for t in FIX: assert t in titles, t
GEO = json.load(open(H + "../central-bank-src/geo/culprits_boundaries.geojson"))
T = open(H + "../religion.html", encoding="utf-8").read(); a = T.index("window.RELIGION_DATA = ") + 23
CTY = json.loads(T[a:T.index("\n", a)].rstrip(";"))["cty"]; NAME = {v["iso"]: n for n, v in CTY.items()}
for g in GEO["features"]: NAME.setdefault(str(g["properties"].get("iso3")), {"PSE": "Palestine", "HKG": "Hong Kong"}.get(g["properties"].get("iso3"), g["properties"].get("name")))
NAME.update({"-99": "Kosovo", "XKX": "Kosovo", "ESH": "Western Sahara"})
P = []
for g in GEO["features"]:
    m = g["geometry"]
    for p in (m["coordinates"] if m["type"] == "MultiPolygon" else [m["coordinates"]]):
        xs = [q[0] for q in p[0]]; ys = [q[1] for q in p[0]]; P.append((str(g["properties"].get("iso3")), min(xs), min(ys), max(xs), max(ys), p))
def ins(x, y, r):
    c = False; j = len(r) - 1
    for i in range(len(r)):
        xi, yi = r[i][:2]; xj, yj = r[j][:2]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi: c = not c
        j = i
    return c
def seg(x, y, a, b):
    k = math.cos(math.radians(y)); ax, ay, bx, by = (a[0] - x) * k, a[1] - y, (b[0] - x) * k, b[1] - y
    d = (bx - ax) ** 2 + (by - ay) ** 2; t = 0 if d == 0 else max(0, min(1, -(ax * (bx - ax) + ay * (by - ay)) / d))
    return math.hypot(ax + t * (bx - ax), ay + t * (by - ay))
def country(x, y):
    for i, a, b, c, d, p in P:
        if a <= x <= c and b <= y <= d and ins(x, y, p[0]) and not any(ins(x, y, q) for q in p[1:]): return i, 0
    best = (None, 9)   # on a coast the simplified outline can fall just inland of the town
    for i, a, b, c, d, p in P:
        if a - .6 <= x <= c + .6 and b - .6 <= y <= d + .6:
            m = min(seg(x, y, p[0][k], p[0][k + 1]) for k in range(len(p[0]) - 1))
            if m < best[1]: best = (i, m)
    return best
out = []; dropped = []; moved = 0; placed = 0; relab = []
EV = [re.match(r"^(?:Killing|Death|Murder|Shooting|Assassination|death) of (.+)$", t) for t in titles]
PERSON = {m.group(1) for m in EV if m} & titles   # one dot for a case that has both an article on the person and one on the death
for c in L:
    c = list(c); t = c[2]; fx = FIX.get(t, 0)
    if fx is None: dropped.append(t); continue
    if t in PERSON: dropped.append(t + " (same case as the article on the death)"); continue
    if fx:
        if c[6]: moved += 1
        else: placed += 1
        c[1], c[0], c[6] = fx[0], fx[1], 1
        for k, v in (fx[2] if len(fx) > 2 else {}).items(): c[{"y": 3, "c": 4, "d": 5}[k]] = v
    else: assert c[6], ("no place for", t)
    if not (fx and len(fx) > 2 and "c" in fx[2]):
        i, d = country(c[0], c[1])   # a small island can be missing from the simplified outlines: keep the label then
        n = NAME.get(i) if i and d < .5 else c[4]; assert n, (i, t, c[:2])
        if n != c[4]: relab.append((t, c[4], n)); c[4] = n
    out.append(c)
F["cases"] = out; F["round7"] = {"placed": placed, "moved": moved, "dropped": dropped, "relabelled": len(relab)}
json.dump(F, open(H + "data/cases.json", "w"), ensure_ascii=False, separators=(",", ":"))
print(len(out), "dots | placed", placed, "| moved", moved, "| dropped", len(dropped), "| country labels changed", len(relab))
for r in relab:
    if r[1]: print("  ", r)
