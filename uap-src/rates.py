# -*- coding: utf-8 -*-
"""Run after locate.py and recent.py. Makes data/rates.json and data/ratesby.json, the three weighted sightings layers. The world is cut into H3 hexagons (resolution 3, about 12,400 km2 each).
Reports: UFOSINT records with a full date and a position, one for each day and 0.1 degree place, so that copies in several catalogues count once.
ratesby.json holds the same reports split by the types in sorts.py, so that the page can work the layers out again for any choice of types.
Land is compared with people, with people who are connected, and with what the same country's own reports would predict. Sea is compared with ship traffic.
Run: python3 rates.py <ufosint/pieces> <countries-10m.geojson> <pop_2020.npy> <factbook.json folder> <cells.csv>   (needs numpy scipy shapely h3 pycountry)
 countries-10m  Natural Earth outlines, from the npm package world-atlas turned into GeoJSON
 pop_2020.npy   287 x 720 array, half-degree cells from 84 N, millions of people: layer p1_2020 of github.com/Nowosad/popgrids (Murakami and Yamagata)
 factbook.json  github.com/factbook/factbook.json: internet users and mobile subscriptions for each country
 cells.csv      github.com/Tristan-Hotham/lost-at-sea, World Bank and IMF ship density (2015 to 2021) as a share for each 2 degree square"""
import base64, collections as C, csv, glob, gzip, json, math, os, re, sys
import numpy as np, h3, pycountry
from scipy.special import gammaln
from shapely.geometry import shape, Point, box as shapely_box
from shapely.strtree import STRtree
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"; A = sys.argv; RES = 3
sys.path.insert(0, HERE); import sorts, typepoints
BIT = {t[0]: 1 << i for i, t in enumerate(sorts.T)}; ty = C.Counter()      # (day, place) -> the types of the reports there, one bit each
bits = lambda sh, c: sum(BIT[k] for k in typepoints.sort(sh, c))
fs = json.load(open(A[2]))["features"]; geo = [shape(f["geometry"]).buffer(0) for f in fs]; tree = STRtree(geo)
def a3(f):
    k = pycountry.countries.get(numeric=f["id"]) if f.get("id") else None
    return k.alpha_3 if k else {"Kosovo": "XKX", "N. Cyprus": "CYP", "Somaliland": "SOM"}.get(f["properties"]["name"], "")
iso = [a3(f) for f in fs]
off = lambda lat, lng: (lambda p: geo[tree.nearest(p)].distance(p))(Point(lng, lat))       # degrees from the nearest land
def country(lat, lng, near=3):
    p = Point(lng, lat); r = next((iso[i] for i in tree.query(p) if geo[i].contains(p)), "")
    if not r: i = tree.nearest(p); r = iso[i] if geo[i].distance(p) < near else ""
    return r
def country_all(la, lo, near=3):
    """country() for many points at once"""
    import shapely
    p = shapely.points(lo, la); o = [""] * len(p)
    for a, b in zip(*tree.query(p, predicate="within")): o[a] = iso[b]
    m = [i for i, k in enumerate(o) if not k]; (a, b), d = tree.query_nearest(p[m], return_distance=True, all_matches=False)
    for i, j, x in zip(a, b, d):
        if x < near: o[m[i]] = iso[j]
    return o
# connected share: the mean of internet users (% of people) and mobile subscriptions per 100 people, each capped at 100
num = lambda t: float(re.match(r"[<>~\s]*([\d.]+)", t).group(1)); con = {}; people = {}
for f in glob.glob(A[4] + "/*/*.json"):
    c = json.load(open(f)).get("Communications") or {}
    a = c.get("Internet users", {}).get("percent of population", {}).get("text"); b = c.get("Telephones - mobile cellular", {}).get("subscriptions per 100 inhabitants", {}).get("text"); t = (c.get("Internet country code") or {}).get("text", "")
    m = re.search(r"\.([a-z]{2})", t)
    if not m: continue
    k = pycountry.countries.get(alpha_2={"uk": "GB"}.get(m.group(1), m.group(1).upper()))
    v = [min(100, num(x)) for x in (a, b) if x]
    if k and v: con[k.alpha_3] = sum(v) / len(v) / 100
    q = (json.load(open(f)).get("People and Society") or {}).get("Population", {}); q = re.match(r"([\d,.]+)( million| billion)?", (q.get("total") or q).get("text", ""))
    if k and q: people[k.alpha_3] = float(q.group(1).replace(",", "")) * {" million": 1e6, " billion": 1e9}.get(q.group(2), 1)
# people
pop = C.Counter(); by = C.defaultdict(C.Counter); g = np.nan_to_num(np.load(A[3])); miss = C.Counter()
rr, cc = np.nonzero(g > 0); at = dict(zip(zip(rr, cc), country_all(83.75 - rr * .5, -179.75 + cc * .5))); inside = C.Counter()
for q, k in at.items(): inside[k] += g[q] * 1e6
# The grid is a projection, so each country is scaled to its population in the World Factbook. That also mends Taiwan, South Sudan and the two Congos, which the grid has badly wrong. Very small countries the grid misses stay as they are.
scale = {k: people[k] / v for k, v in inside.items() if k in people and (.6 < people[k] / v < 1.6 or v > 5e5 and people[k] > 5e5)}
print("people in the grid", sum(inside.values()) / 1e9, "scaled", len(scale), "left alone", {k: (round(v / 1e6, 2), round(people.get(k, 0) / 1e6, 2)) for k, v in inside.items() if k not in scale and max(v, people.get(k, 0)) > 1e6})
for (r, c), k in at.items():
    lat, lng, v = 83.75 - r * .5, -179.75 + c * .5, g[r, c] * 1e6 * scale.get(k, 1)
    if k not in con: miss[k] += v
    # each half-degree cell is split in 25 so that it spreads over the hexagons it covers
    for i in range(5):
        for j in range(5):
            h = h3.latlng_to_cell(lat - .2 + .1 * i, lng - .2 + .1 * j, RES); pop[h] += v / 25; by[h][k] += v / 25
mean = sum(con.get(k, 0) * v for h in by for k, v in by[h].items()) / sum(pop.values())
conn = {h: sum(v * con.get(k, mean) for k, v in b.items()) for h, b in by.items()}
# ships: each 2 degree square's share spread over the hexagons inside it, by sampling
ship = C.Counter()
for q in csv.DictReader(open(A[5])):
    s = float(q["traffic_share_ppm"]); la, lo = float(q["lat0"]), float(q["lon0"])
    if s <= 0: continue
    hs = [h3.latlng_to_cell(la + .1 + .2 * i, lo + .1 + .2 * j, RES) for i in range(10) for j in range(10)]
    sea = [h for h in hs if pop[h] < 1000] or hs
    for h in sea: ship[h] += s / len(sea)
# reports. A point at sea counts only if its record places it at sea: an ocean code, a ship, or words such as "gulf" or "island W90NM".
# The rest are towns whose coordinates are wrong, such as Alice Springs with its longitude reversed.
OCEAN = {"P", "A", "GM", "PG", "M", "I", "CS", "SJ"}
AT = re.compile(r"OCEAN|\bSEA\b|GULF|GOLFE|STRAIT|CHANNEL|\bBAY OF\b|COAST|OFFSHORE|\bOFF\b|ATLANTIC|PACIFIC|\b(USS|SS|HMS|HMAS|USCG|USAT|USNS|MV|M\.V\.|NAV|SHIP)\b|\b(N|S|E|W|NE|NW|SE|SW|[NSEW]{3})\s?\d+\.?\d*\s?(M|NM|KM|MI)?\b|ISLANDS? (N|S|E|W|NE|NW|SE|SW)$")
loc = json.load(open(HERE + "data/located.json")); off_ = set(loc["off"]) | set(loc["area"]); town = loc["at"]; unsure = loc["unsure"]; shared = 0; wrong = 0
# seen: (day, 0.1 degree place) -> weight. A report whose town name exists in several places counts as a share at each of them, adding up to one.
seen = {}; seasee = set(); bad = 0; near = {}
def add(d, la, lo, w=1, b=0): k = (d, round(la, 1), round(lo, 1)); seen[k] = max(w, seen.get(k, 0)); ty[k] |= b
for f in sorted(glob.glob(A[1] + "/*.json.gz")):
    for o in json.load(gzip.open(f)).values():
        r = o["properties"]; d = str(r.get("date_event") or "")[:10]; lat, lng = r.get("lat", r.get("location_latitude")), r.get("lng", r.get("location_longitude")); i = str(r["id"]); b = bits([r.get("standardized_shape"), r.get("shape")], r.get("hynek"))
        if len(d) != 10 or r["id"] in off_: wrong += len(d) == 10; continue
        if i in unsure:
            z = sum(q[0] for q in unsure[i]); shared += 1
            for q in unsure[i]: add(d, q[1], q[2], q[0] / z, b)
            continue
        if i in town: lat, lng = town[i]
        if lat is None or lng is None: continue
        if (lat, lng) not in near: near[lat, lng] = off(lat, lng)
        if near[lat, lng] < .12: add(d, lat, lng, 1, b)
        elif str(r.get("location_state") or "") in OCEAN or AT.search(str(r.get("location_raw_text") or "").upper()): k = (d, round(lat, 1), round(lng, 1)); seasee.add(k); ty[k] |= b
        else: bad += 1
late = json.load(open(HERE + "data/recent.json"))             # the reports from April 2023 on, all placed in towns
for la, lo, v in late["at"]:
    for q in v: add(q[1], la, lo, 1, bits([q[3]], None))
# The accounts from before 1900, the underwater cases and the cases in government files, read and sorted by hand. One that the catalogues hold on the
# same day near by only adds its types to that report. A case spread over a wide area, or without a place, cannot be put in one hexagon.
import hand
days = C.defaultdict(list); BIT["pre"] = 1 << len(BIT); left = C.Counter()
for k in list(seen) + list(seasee): days[k[0]].append(k)
for s_, i, la, lo, km, d, known, t in hand.add():
    b = sum(BIT[k] for k in t) | BIT.get(s_, 0); had = [k for k in days.get(d, []) if la is not None and hand.close(k[1:], (la, lo))] if known else []
    if had: ty[min(had, key=lambda k: abs(k[1] - la) + abs(k[2] - lo))] |= b; left["already there"] += 1; continue
    if la is None or km > 60 or s_ == "pre" and i in hand.TWICE or s_ == "war" and known: left[s_] += 1; continue
    h = h3.latlng_to_cell(la, lo, RES); k = (s_ + str(i), round(la, 1), round(lo, 1)); left["added"] += 1
    if pop[h] >= 1000 or off(*h3.cell_to_latlng(h)) <= .5: add(k[0], la, lo, 1, b)
    else: seasee.add(k); ty[k] |= b
print("sorted by hand", dict(left))
spot = C.Counter(); rep = C.Counter()
for (_, a, b), v in seen.items(): spot[a, b] += v
for (a, b), v in spot.items(): rep[h3.latlng_to_cell(a, b, RES)] += v
reps = C.Counter(h3.latlng_to_cell(a, b, RES) for _, a, b in seasee - set(seen))
# Sea hexagons have their centre more than 0.5 degrees from land. Coastal ones are judged by the people on the shore.
cells = set(pop) | set(rep) | set(reps) | set(ship); kind = {}
for h in cells: kind[h] = 1 if pop[h] < 1000 and off(*h3.cell_to_latlng(h)) > .5 else 0
land = [h for h in cells if not kind[h]]; sea = [h for h in cells if kind[h]]; tot = lambda m, hs: sum(m.get(h, 0) for h in hs)
RL = tot(rep, land); RS = tot(reps, sea); w = [RL / tot(pop, land), RL / tot(conn, land), RS / tot(ship, sea)]
print("reports", len(seen), "at sea", len(seasee - set(seen)), RS, "misplaced left out", bad, "land", RL, "people", tot(pop, land) / 1e9, "connected", tot(conn, land) / 1e9, "no data for", dict(miss.most_common(8)))
# Third layer: each country against itself. What a country's catalogues collect depends on language, on whether a reporting centre exists and on who
# was asked, so a hexagon is compared with the rest of its own country. Expected reports = the country's total, shared out by people x (people per km2) ^ B.
# B is fitted to all countries at once, by negative binomial likelihood. It comes out below zero: crowded places send fewer reports for each person.
KA = {h: h3.cell_area(h, "km^2") for h in by}; RC = C.Counter(); where = {}
where = dict(zip(spot, country_all([q[0] for q in spot], [q[1] for q in spot], 1)))
for q, v in spot.items(): RC[where[q]] += v
JUDGE = {k for k, v in RC.items() if v >= 50 and k}
def share(B):
    g = {(h, k): v * (pop[h] / KA[h]) ** B for h in by for k, v in by[h].items() if k in JUDGE and v > 0 and pop[h] > 0}; z = C.Counter()
    for (h, k), v in g.items(): z[k] += v
    e = C.Counter()
    for (h, k), v in g.items(): e[h] += v / z[k] * RC[k]
    return e
def like(B):
    e = share(B); hs = [h for h in e if e[h] > .05]; m = np.array([e[h] for h in hs]); o = np.round([rep[h] for h in hs]); best = (-1e99, 0)
    for k in (.3, .5, .7, 1, 1.5, 2, 3): best = max(best, (float(np.sum(gammaln(o + k) - gammaln(k) - gammaln(o + 1) + k * np.log(k / (k + m)) + o * np.log(m / (k + m)))), k))
    return best
fit = {B: like(B) for B in np.round(np.arange(-.6, .31, .1), 2)}; B = max(fit, key=fit.get); HOME = share(B); print("crowding exponent", B, {k: (round(v[0]), v[1]) for k, v in fit.items()}, "countries judged", len(JUDGE))
# Each hexagon is judged together with its six neighbours of the same kind, which steadies places with few reports or few people.
# One report at the world rate is added to both sides, so that a single report in an empty place does not look extreme.
out = []; ratio = lambda o, e: (o + 1) / (e + 1)
for h in cells:
    q = [x for x in h3.grid_disk(h, 1) if kind.get(x) == kind[h]]; s1 = lambda m: sum(m.get(x, 0) for x in q)
    if kind[h]: o = s1(reps); e1 = e2 = s1(ship) * w[2]; keep = o + e1 >= 1.5; pc = (0, 0)
    else: o = s1(rep); pc = (s1(pop), s1(conn)); e1, e2 = pc[0] * w[0], pc[1] * w[1]; keep = o + e1 >= 3 and (pop[h] > 0 or rep[h] > 0)
    eh = s1(HOME) if not kind[h] else 0; ok = not kind[h] and eh + o >= 3 and max(by[h], key=by[h].get, default="") in JUDGE
    if keep: out.append((h, kind[h], o, pc[0], pc[1], e1 if kind[h] else 0, ratio(o, e1), ratio(o, e2), eh if ok else -1, (o + 3) / (eh + 3) if ok else 0))
# The same counts for each mix of types. Cells are numbered in the order of rates.json, then any others that hold sorted reports.
def split():
    n = C.Counter(); tot_ = C.Counter(); far = seasee - set(seen); land_ = C.Counter(); sea_ = C.Counter()
    for k, b in ty.items():
        if not b: continue
        h = h3.latlng_to_cell(k[1], k[2], RES); v = seen.get(k, 1); kind.setdefault(h, 1 if off(*h3.cell_to_latlng(h)) > .5 else 0)
        if kind[h] and k in far: n[h, b] += v; sea_[b] += v
        elif not kind[h] and k in seen: n[h, b] += v; land_[b] += v
        if k in seen: tot_[where[k[1:]], b] += v
    first = {q[0]: i for i, q in enumerate(out)}; ids = dict(first)
    for h, _ in sorted(n): ids.setdefault(h, len(ids))
    js = sorted(JUDGE); ji = {k: i for i, k in enumerate(js)}; nb = []; hc = []; main = []
    each = {(h, k): v * (pop[h] / KA[h]) ** B for h in by for k, v in by[h].items() if k in JUDGE and v > 0 and pop[h] > 0}; z = C.Counter(); cell = C.defaultdict(dict)
    for (h, k), v in each.items(): z[k] += v
    for (h, k), v in each.items(): cell[h][k] = v / z[k]
    for i, q in enumerate(out):
        h = q[0]; ring = [x for x in h3.grid_disk(h, 1) if kind.get(x) == kind[h]]; w_ = [ids[x] for x in ring if x in ids and x != h]; nb += (w_ + [65535] * 6)[:6]; c = C.Counter()
        if not kind[h]:
            for x in ring: c.update(cell.get(x, {}))
        hc += [(i, ji[k], v) for k, v in c.items()]; main.append(ji.get(max(by[h], key=by[h].get, default=""), 255) if not kind[h] else 255)
    P = sorted((ids[h], b, v) for (h, b), v in n.items()); ms = sorted({b for _, b, _ in P} | {b for _, b in tot_}); mi = {b: i for i, b in enumerate(ms)}; assert len(ids) < 65535 and len(ms) < 65535
    T_ = sorted((ji[k], mi[b], v) for (k, b), v in tot_.items() if k in JUDGE); print("types: pairs", len(P), "mixes", len(ms), "cells", len(ids), "country rows", len(T_))
    return {"bits": list(BIT), "mix": ms, "nb": b64(nb, "<u2"), "main": b64(main, "u1"), "pc": b64([q[0] for q in P], "<u2"), "pm": b64([mi[q[1]] for q in P], "<u2"), "pn": b64([round(q[2] * 10) for q in P], "<i4"),
      "hi": b64([q[0] for q in hc], "<u2"), "hk": b64([q[1] for q in hc], "u1"), "hv": b64([float("%.3g" % q[2]) for q in hc], "<f4"), "tk": b64([q[0] for q in T_], "u1"), "tm": b64([q[1] for q in T_], "<u2"), "tn": b64([round(q[2] * 10) for q in T_], "<i4"),
      "land": [round(land_[b]) for b in ms], "sea": [round(sea_[b]) for b in ms]}
def six(b):
    """the six true corners: a hexagon that crosses an edge of the H3 solid carries extra points along its sides"""
    b = list(b)
    while len(b) > 6:
        c = math.cos(math.radians(b[0][0])) or 1e-9; d = lambda p, q: math.hypot(p[0] - q[0], ((p[1] - q[1] + 180) % 360 - 180) * c)
        b.pop(min(range(len(b)), key=lambda i: d(b[i - 1], b[i]) + d(b[i], b[(i + 1) % len(b)]) - d(b[i - 1], b[(i + 1) % len(b)])))
    return (b + b[-1:])[:6]                                    # the twelve pentagons repeat a corner
out.sort(key=lambda q: q[0]); xy = []
for q in out:
    b = h3.cell_to_boundary(q[0]); c0 = h3.cell_to_latlng(q[0])[1]; b = six(b)
    for la, lo in b: xy += [round(la * 180), round((lo - 360 * round((lo - c0) / 360)) * 90)]
b64 = lambda a, t: base64.b64encode(np.array(a, dtype=t).tobytes()).decode()
area = float(np.mean([h3.cell_area(q[0], "km^2") for q in out]))
json.dump({"n": len(out), "xy": b64(xy, "<i2"), "k": b64([q[1] for q in out], "u1"), "o": b64([round(q[2]) for q in out], "<i4"), "p": b64([float("%.3g" % q[3]) for q in out], "<i4"), "c": b64([float("%.3g" % q[4]) for q in out], "<i4"), "s": b64([float("%.3g" % q[5]) for q in out], "<f4"), "h": b64([float("%.3g" % q[8]) for q in out], "<f4"), "B": float(B), "judged": len(JUDGE),
  "area": round(area), "reports": round(sum(seen.values())) + len(seasee - set(seen)), "land": RL, "sea": RS, "dropped": bad, "wrong": wrong, "shared": shared, "perM": [round(w[0] * 1e6, 2), round(w[1] * 1e6, 2)], "connected": round(tot(conn, land) / tot(pop, land), 3)},
  open(HERE + "data/rates.json", "w"), separators=(",", ":"))
json.dump(split(), open(HERE + "data/ratesby.json", "w"), separators=(",", ":"))
for i, kk in ((6, 0), (7, 0), (9, 0), (6, 1)):
    v = sorted((q for q in out if q[1] == kk), key=lambda q: -q[i]); a = np.array([q[i] for q in v]); print(len(v), np.percentile(a, [1, 10, 25, 50, 75, 90, 99]).round(2))
    for q in v[:6]: print("  ", [round(x, 1) for x in h3.cell_to_latlng(q[0])], q[2], int(q[3]), round(q[5], 1), round(q[i], 1))
print(os.path.getsize(HERE + "data/rates.json"))

# The sharp edges at the borders of the United States: reports for each million people within 150 km of the border, on each side
US_ = geo[iso.index("USA")]; P = C.Counter(); O = C.Counter(); border = {}
def band(k, pts):
    import shapely
    return shapely.distance(line, shapely.points([q[1] for q in pts], [q[0] for q in pts])) < 1.5
for o_, box in (("MEX", (24, 34, -119, -95)), ("CAN", (41, 50, -125, -66))):
    line = US_.boundary.intersection(geo[iso.index(o_)].buffer(.05)); line = shapely_box(box[2], box[0], box[3], box[1]).intersection(line)
    for k in ("USA", o_):
        q = [(83.75 - r * .5, -179.75 + c * .5, g[r, c] * 1e6 * scale.get(k, 1)) for (r, c), x in at.items() if x == k]; z = [(a, b, v) for (a, b), v in spot.items() if where[a, b] == k]
        for n, m in (("all", None), ("border", 1)):
            p = [sum(x[2] * (not m or i) for x, i in zip(L, band(k, L))) for L in (q, z)]; border[o_ + " " + k + " " + n] = [round(p[1]), round(p[0] / 1e6, 1), round(p[1] / p[0] * 1e6)]
print(border); json.dump(border, open(HERE + "data/border.json", "w"))
