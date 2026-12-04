"""Builds places.json for who_invaded_whom.html: today's countries (outline for clicking, who held the capital through time, which accounts crossed it,
alliances, refugee figures) and the dated records copied from the Wars, Militaries and Weapons map's files (older than 2020).
Inputs in ../ext and ../tiles (Natural Earth 50m, UNHCR API results, culprits-tiles-more files, wars_militaries_weapons.data.json). Run after build_extra.py."""
import json, os, re, math, collections
import shapely
from shapely.geometry import shape, Point, Polygon, MultiPolygon
from shapely.strtree import STRtree
here = os.path.dirname(os.path.abspath(__file__)); ext = os.path.join(here, "..", "ext"); tiles = os.path.join(here, "..", "tiles")
J = lambda p: json.load(open(p, encoding="utf8"))
# ---------- countries ----------
ne = J(os.path.join(ext, "ne_50m_admin_0_countries.geojson"))["features"]
caps = {}
for f in J(os.path.join(ext, "ne_50m_populated_places_simple.geojson"))["features"]:
    p = f["properties"]
    if (p.get("featurecla") or "").startswith("Admin-0 capital") and p.get("adm0_a3") and p["adm0_a3"] not in caps: caps[p["adm0_a3"]] = [p["name"], f["geometry"]["coordinates"][0], f["geometry"]["coordinates"][1]]
C = []
for f in ne:
    p = f["properties"]; iso = p["ADM0_A3"] if p.get("ISO_A3") in (None, "-99") else p["ISO_A3"]
    if p.get("TYPE") in ("Dependency", "Lease", "Indeterminate") and p.get("ISO_A3") in (None, "-99"): continue
    g = shapely.make_valid(shape(f["geometry"]))
    C.append({"iso": iso, "a3": p["ADM0_A3"], "name": p["NAME_LONG"] if len(p["NAME_LONG"]) < 34 else p["NAME"], "short": p["NAME"], "g": g, "sov": p.get("SOVEREIGNT"), "type": p.get("TYPE"), "pop": p.get("POP_EST"), "cont": p.get("CONTINENT")})
C.sort(key=lambda c: c["name"]); CI = {c["iso"]: i for i, c in enumerate(C)}
ctree = STRtree([c["g"] for c in C])
def country_at(lng, lat, near=0.0):
    pt = Point(lng, lat)
    for j in ctree.query(pt):
        if C[j]["g"].contains(pt): return int(j)
    if near:
        j = ctree.nearest(pt)
        if C[j]["g"].distance(pt) <= near: return int(j)
    return -1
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
def unring(s):
    out = []; i = 0; x = y = 0
    def rd():
        nonlocal i; r = 0; sh = 0
        while True:
            b = ord(s[i]) - 63; i += 1; r |= (b & 31) << sh; sh += 5
            if b < 32: break
        return ~(r >> 1) if r & 1 else r >> 1
    while i < len(s): x += rd(); y += rd(); out.append((x / 100, y / 100))
    return out
# who held the capital: every outline in the border set that contains it
B = J(os.path.join(here, "borders.json")); RG = {}
def rec_geom(r):
    polys = []
    for poly in r[6]:
        rr = []
        for k in poly:
            if k not in RG: RG[k] = unring(B["rings"][k])
            if len(RG[k]) >= 3: rr.append(RG[k])
        if rr: polys.append(Polygon(rr[0], rr[1:]))
    g = MultiPolygon(polys) if polys else Polygon()
    return g if g.is_valid else shapely.make_valid(g)
geoms = [rec_geom(r) for r in B["recs"]]; rtree = STRtree(geoms)
for c in C:
    cap = caps.get(c["a3"]); rp = c["g"].representative_point()
    c["cap"] = cap or [None, round(rp.x, 2), round(rp.y, 2)]
    pt = Point(c["cap"][1], c["cap"][2]); held = []
    for j in rtree.query(pt):
        if geoms[j].contains(pt): held.append([B["recs"][j][0], B["recs"][j][1], B["recs"][j][2]])
    held.sort(key=lambda h: (h[1], h[2])); merged = []
    for h in held:
        m = next((x for x in merged if x[0] == h[0] and h[1] <= x[2] + 1), None)
        if m: m[2] = max(m[2], h[2])
        else: merged.append(h[:])
    c["held"] = merged
    g = c["g"].simplify(0.06, preserve_topology=True)
    polys = [x for x in getattr(g, "geoms", [g]) if x.geom_type == "Polygon" and x.area > 0.004] or [max(getattr(g, "geoms", [g]), key=lambda x: x.area)]
    c["poly"] = [[ring(list(p.exterior.coords)[:-1])] + [ring(list(h.coords)[:-1]) for h in p.interiors if Polygon(h).area > 0.02] for p in polys]
    b = c["g"].bounds; c["bb"] = [round(b[0], 2), round(b[1], 2), round(b[2], 2), round(b[3], 2)]
mvc = [country_at(m[3], m[4], 0.5) for m in B["moves"]]
X = J(os.path.join(here, "extra.json")); btc = [country_at(b[0], b[1], 0.4) for b in X["battles"]]
# alliances, as the Wars map's file gives them
for f in J(os.path.join(tiles, "mil_alliances.geojson"))["features"]:
    p = f["properties"]
    if p["iso3"] in CI and p.get("list"): C[CI[p["iso3"]]]["alli"] = p["list"]
# refugees, end of 2024
num = lambda v: 0 if v in ("-", None, "") else int(v)
for r in J(os.path.join(ext, "u_coo_2024.json"))["items"]:
    if r["coo_iso"] in CI: C[CI[r["coo_iso"]]]["rf"] = [num(r["refugees"]) + num(r["asylum_seekers"]) + num(r["oip"]), num(r["idps"])]
for r in J(os.path.join(ext, "u_coa_2024.json"))["items"]:
    if r["coa_iso"] in CI: C[CI[r["coa_iso"]]]["rh"] = num(r["refugees"]) + num(r["asylum_seekers"]) + num(r["oip"])
countries = [{k: c[k] for k in ("iso", "name", "short", "cap", "held", "poly", "bb", "pop", "cont", "sov", "type", "alli", "rf", "rh") if c.get(k) is not None} for c in C]
print("countries", len(countries), "with a holder of the capital", sum(1 for c in C if c["held"]), "battles placed in a country", sum(1 for x in btc if x >= 0), "of", len(btc), "moves", sum(1 for x in mvc if x >= 0))
# ---------- dated records older than 2020 from the Wars map's files ----------
yo = lambda v: (int(m.group(1)) if (m := re.search(r"(-?\d{3,4})", str(v))) else None) if v not in (None, "") else None
REC = []   # [cat, lng, lat, y0, y1 (None = still there), name, line, link]
def add(cat, f, y0, y1, name, line, link):
    g = f["geometry"]
    if not g or g["type"] != "Point" or y0 is None or y0 >= 2020: return
    REC.append([cat, round(g["coordinates"][0], 3), round(g["coordinates"][1], 3), y0, y1, name, line, link or ""])
G = lambda n: J(os.path.join(tiles, n + ".geojson"))["features"]
for f in G("attacks"):
    p = f["properties"]; y = yo(p.get("date"))
    add(0, f, y, y, p["name"], "; ".join(x for x in [p.get("date"), p.get("country"), ("deaths: " + str(p["deaths"])) if p.get("deaths") not in (None, "") else "", ("injured: " + str(p["injured"])) if p.get("injured") not in (None, "") else "", ("carried out by " + p["perpetrator"]) if p.get("perpetrator") else ""] if x), p.get("wikidata"))
for f in G("nuclear"):
    p = f["properties"]; d = p.get("nuclear_explosion:date:utc")
    if p.get("kind") == "nuclear explosion site":
        y = yo(d); add(1, f, y, y, p.get("name") or p.get("nuclear_explosion:shot_name:en") or "Nuclear explosion", "; ".join(x for x in [d, p.get("nuclear_explosion:country"), p.get("nuclear_explosion:site"), p.get("nuclear_explosion:type"), ("yield " + p["nuclear_explosion:yield"] + " kt") if p.get("nuclear_explosion:yield") else "", p.get("nuclear_explosion:purpose")] if x), p.get("osm"))
    else:
        add(5, f, yo(p.get("opened")), yo(p.get("closed")), p.get("name") or p["kind"], "; ".join(x for x in [p["kind"], p.get("country"), p.get("status")] if x), p.get("wikidata") or p.get("osm"))
for f in G("units"):
    p = f["properties"]
    add(2, f, yo(p.get("formed")), yo(p.get("disbanded")), p["name"], "; ".join(x for x in [p.get("kind"), p.get("branch"), p.get("country"), ("headquarters: " + p["headquarters"]) if p.get("headquarters") else "", "formed %s" % p["formed"], ("disbanded %s" % p["disbanded"]) if p.get("disbanded") else "no end recorded"] if x), p.get("wikidata"))
for n in ("bases", "air", "naval"):
    for f in G(n):
        p = f["properties"]; y0, y1 = yo(p.get("opened")), yo(p.get("closed"))
        if y0 is None and y1 is not None: y0 = y1   # a closing year alone: shown in that year
        add(3, f, y0, y1, p.get("name") or p["kind"], "; ".join(x for x in [p["kind"], p.get("country"), ("run by " + p["run_by"]) if p.get("run_by") else "", ("opened %s" % p["opened"]) if p.get("opened") else "", ("closed %s" % p["closed"]) if p.get("closed") else "no closing recorded"] if x), p.get("wikidata") or p.get("osm"))
for f in G("forts"):
    p = f["properties"]; y0, y1 = yo(p.get("opened")), yo(p.get("closed"))
    if y0 is None and y1 is not None: y0 = y1
    add(4, f, y0, y1, p.get("name") or p["kind"], "; ".join(x for x in [p["kind"], p.get("country"), ("built or first recorded %s" % p["opened"]) if p.get("opened") else "", ("closed, ruined or demolished %s" % p["closed"]) if p.get("closed") else ""] if x), p.get("wikidata"))
for r in J(os.path.join(ext, "terr_old.json")):   # organisations listed as terrorist that were dissolved before 2020, taken off the present-day map
    if r[2] is not None and r[2] < 2020: REC.append([6, r[0], r[1], r[2], r[3], r[4], r[5].rstrip("."), r[6]])
REC.sort(key=lambda r: (r[3], r[0]))
print("records older than 2020:", collections.Counter(["attacks", "nuclear explosions", "units", "bases", "forts", "missile and test sites", "dissolved organisations"][r[0]] for r in REC))
# armed clashes 1989-2019, summed by half-degree square and year (UCDP), as the Wars map's data file holds them
U = J(os.path.join(ext, "wars_data.json"))["ucdp"]
cl = [[U["cells"][e[0]][0], U["cells"][e[0]][1], e[1], e[2], e[3], e[4]] for e in U["e"] if e[1] < 2020]
print("clash square-years before 2020:", len(cl), "of", len(U["e"]), "sample", cl[0], "events in file", U.get("events"))
out = {"countries": countries, "mvc": mvc, "btc": btc, "rec": REC, "clash": cl}
# round eighty-three: repairs to what the sources give, kept in mvaudit/source_fixes.py so a rebuild carries them
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "mvaudit"))
import source_fixes
print("record end years dropped:", source_fixes.fix_record_ends(REC))

s = json.dumps(out, ensure_ascii=False, separators=(",", ":")); open(os.path.join(here, "places.json"), "w", encoding="utf8").write(s); print("places.json", round(len(s.encode()) / 1e6, 2), "MB")
