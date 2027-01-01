# -*- coding: utf-8 -*-
"""Run after towns.py and recent.py. Makes data/rates.json, the two weighted sightings layers. The world is cut into H3 hexagons (resolution 3, about 12,400 km2 each).
Reports: UFOSINT records with a full date and a position, one for each day and 0.1 degree place, so that copies in several catalogues count once.
Land is compared with people, and with people who are connected. Sea is compared with ship traffic.
Run: python3 rates.py <ufosint/pieces> <countries-10m.geojson> <pop_2020.npy> <factbook.json folder> <cells.csv>   (needs numpy shapely h3 pycountry)
 countries-10m  Natural Earth outlines, from the npm package world-atlas turned into GeoJSON
 pop_2020.npy   287 x 720 array, half-degree cells from 84 N, millions of people: layer p1_2020 of github.com/Nowosad/popgrids (Murakami and Yamagata)
 factbook.json  github.com/factbook/factbook.json: internet users and mobile subscriptions for each country
 cells.csv      github.com/Tristan-Hotham/lost-at-sea, World Bank and IMF ship density (2015 to 2021) as a share for each 2 degree square"""
import base64, collections as C, csv, glob, gzip, json, math, os, re, sys
import numpy as np, h3, pycountry
from shapely.geometry import shape, Point
from shapely.strtree import STRtree
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"; A = sys.argv; RES = 3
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
at = {(r, c): country(83.75 - r * .5, -179.75 + c * .5) for r, c in zip(*np.nonzero(g > 0))}; inside = C.Counter()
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
fix = json.load(open(HERE + "data/misplaced.json")); lost = set(fix["lost"]); unsure = set(fix["unsure"]); vague = 0; town = {i: (a, b) for a, b, v in json.load(open(HERE + "data/towns.json")) for i in v}; town.update({int(i): tuple(v) for i, v in fix["moved"].items()}); wrong = 0
seen = set(); seasee = set(); bad = 0; near = {}
for f in sorted(glob.glob(A[1] + "/*.json.gz")):
    for o in json.load(gzip.open(f)).values():
        r = o["properties"]; d = str(r.get("date_event") or "")[:10]; lat, lng = r.get("lat", r.get("location_latitude")), r.get("lng", r.get("location_longitude"))
        if len(d) != 10: continue
        if r["id"] in lost: wrong += 1; continue
        if r["id"] in unsure: vague += 1; continue
        if r["id"] in town: lat, lng = town[r["id"]]
        if lat is None or lng is None: continue
        k = (round(lat, 1), round(lng, 1))
        if (lat, lng) not in near: near[lat, lng] = off(lat, lng)
        if near[lat, lng] < .12: seen.add((d,) + k)
        elif str(r.get("location_state") or "") in OCEAN or AT.search(str(r.get("location_raw_text") or "").upper()): seasee.add((d,) + k)
        else: bad += 1
late = json.load(open(HERE + "data/recent.json"))             # the reports from April 2023 on, all placed in towns
for la, lo, v in late["at"]:
    for q in v: seen.add((q[1], round(la, 1), round(lo, 1)))
rep = C.Counter(h3.latlng_to_cell(a, b, RES) for _, a, b in seen); reps = C.Counter(h3.latlng_to_cell(a, b, RES) for _, a, b in seasee - seen)
# Sea hexagons have their centre more than 0.5 degrees from land. Coastal ones are judged by the people on the shore.
cells = set(pop) | set(rep) | set(reps) | set(ship); kind = {}
for h in cells: kind[h] = 1 if pop[h] < 1000 and off(*h3.cell_to_latlng(h)) > .5 else 0
land = [h for h in cells if not kind[h]]; sea = [h for h in cells if kind[h]]; tot = lambda m, hs: sum(m.get(h, 0) for h in hs)
RL = tot(rep, land); RS = tot(reps, sea); w = [RL / tot(pop, land), RL / tot(conn, land), RS / tot(ship, sea)]
print("reports", len(seen), "at sea", len(seasee - seen), RS, "misplaced left out", bad, "land", RL, "people", tot(pop, land) / 1e9, "connected", tot(conn, land) / 1e9, "no data for", dict(miss.most_common(8)))
# Each hexagon is judged together with its six neighbours of the same kind, which steadies places with few reports or few people.
# One report at the world rate is added to both sides, so that a single report in an empty place does not look extreme.
out = []; ratio = lambda o, e: (o + 1) / (e + 1)
for h in cells:
    q = [x for x in h3.grid_disk(h, 1) if kind.get(x) == kind[h]]; s1 = lambda m: sum(m.get(x, 0) for x in q)
    if kind[h]: o = s1(reps); e1 = e2 = s1(ship) * w[2]; keep = o + e1 >= 1.5; pc = (0, 0)
    else: o = s1(rep); pc = (s1(pop), s1(conn)); e1, e2 = pc[0] * w[0], pc[1] * w[1]; keep = o + e1 >= 3 and (pop[h] > 0 or rep[h] > 0)
    if keep: out.append((h, kind[h], o, pc[0], pc[1], e1 if kind[h] else 0, ratio(o, e1), ratio(o, e2)))
out.sort(key=lambda q: q[0]); xy = []
for q in out:
    b = h3.cell_to_boundary(q[0]); c0 = h3.cell_to_latlng(q[0])[1]; b = [b[int(i * len(b) / 6)] for i in range(6)]
    for la, lo in b: xy += [round(la * 180), round((lo - 360 * round((lo - c0) / 360)) * 90)]
b64 = lambda a, t: base64.b64encode(np.array(a, dtype=t).tobytes()).decode()
area = float(np.mean([h3.cell_area(q[0], "km^2") for q in out]))
json.dump({"n": len(out), "xy": b64(xy, "<i2"), "k": b64([q[1] for q in out], "u1"), "o": b64([q[2] for q in out], "<i4"), "p": b64([float("%.3g" % q[3]) for q in out], "<i4"), "c": b64([float("%.3g" % q[4]) for q in out], "<i4"), "s": b64([float("%.3g" % q[5]) for q in out], "<f4"),
  "area": round(area), "reports": len(seen) + len(seasee - seen), "land": RL, "sea": RS, "dropped": bad, "wrong": wrong, "vague": vague, "moved": len(fix["moved"]), "perM": [round(w[0] * 1e6, 2), round(w[1] * 1e6, 2)], "connected": round(tot(conn, land) / tot(pop, land), 3)},
  open(HERE + "data/rates.json", "w"), separators=(",", ":"))
for i, kk in ((6, 0), (7, 0), (6, 1)):
    v = sorted((q for q in out if q[1] == kk), key=lambda q: -q[i]); a = np.array([q[i] for q in v]); print(len(v), np.percentile(a, [1, 10, 25, 50, 75, 90, 99]).round(2))
    for q in v[:6]: print("  ", [round(x, 1) for x in h3.cell_to_latlng(q[0])], q[2], int(q[3]), round(q[5], 1), round(q[i], 1))
print(os.path.getsize(HERE + "data/rates.json"))
