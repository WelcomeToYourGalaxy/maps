#!/usr/bin/env python3
"""Border zones outside the US: strips inland from a border where the law gives border police or guards extra
powers to stop, question, search or bar people. -> raw/border_zones_world.json (read by prep_extra.py)

Two kinds:

1. Drawn here from a distance written in law, measured from Natural Earth 1:10m country outlines
   (ne_10m_admin_0_countries, ne_10m_admin_1_states_provinces in /tmp/src; downloaded if missing):
     Germany      30 km from the land border; on the coast, 50 km measured from the outer edge of the territorial
                  sea (Bundespolizeigesetz s. 2(2) no. 3 and s. 23(1a)), drawn here as 28 km inland from the coast,
                  since the territorial sea runs about 22 km out (12 nautical miles)
     France       20 km from the land border with other Schengen states, and 20 km from the land border and coast
                  of French Guiana (Code de procedure penale, art. 78-2)
     Netherlands  20 km from the land border with Belgium and Germany (Vreemdelingenbesluit 2000, art. 4.17a)
     India        Border Security Force powers of arrest, search and seizure: 50 km from the international border in
                  Gujarat, Rajasthan, Punjab, West Bengal and Assam; the whole of Manipur, Mizoram, Tripura, Nagaland,
                  Meghalaya, Jammu and Kashmir and Ladakh (Ministry of Home Affairs notification of 11 October 2021)
2. Mapped on OpenStreetMap as boundary=border_zone (Russia's FSB border zones region by region, Belarus,
   Finland's rajavyohyke, Hong Kong's Frontier Closed Area and others), fetched from QLever with their geometry.

    python watched-ground-src/extra/border_zones_world.py
"""
import json, pathlib, sys, urllib.request
from shapely.geometry import shape, mapping, Polygon, MultiPolygon, LineString, MultiLineString
from shapely import wkt as WKT
from shapely.ops import transform, unary_union
from pyproj import Transformer

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from qlever import ask

SRC = pathlib.Path("/tmp/src")
OUT = HERE / "raw" / "border_zones_world.json"
NE = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/"
SCHENGEN = {"AUT", "BEL", "BGR", "HRV", "CZE", "DNK", "EST", "FIN", "FRA", "DEU", "GRC", "HUN", "ISL", "ITA", "LVA", "LIE", "LTU", "LUX",
            "MLT", "NLD", "NOR", "POL", "PRT", "ROU", "SVK", "SVN", "ESP", "SWE", "CHE", "AND", "MCO"}   # Andorra and Monaco: open borders with France

def load(name):
    p = SRC / (name + ".geojson")
    if not p.exists():
        SRC.mkdir(parents=True, exist_ok=True); urllib.request.urlretrieve(NE + name + ".geojson", p)
    return json.load(open(p))

A0 = {}
for f in load("ne_10m_admin_0_countries")["features"]:
    a = f["properties"]["ADM0_A3"]
    A0[a] = shape(f["geometry"]).buffer(0)
A1 = {}
for f in load("ne_10m_admin_1_states_provinces")["features"]:
    p = f["properties"]
    if p.get("adm0_a3") == "IND":
        A1[p["name"]] = shape(f["geometry"]).buffer(0)

def proj(g):
    c = g.representative_point()
    s = "+proj=aeqd +lat_0=%f +lon_0=%f +datum=WGS84 +units=m" % (c.y, c.x)
    return Transformer.from_crs("EPSG:4326", s, always_xy=True).transform, Transformer.from_crs(s, "EPSG:4326", always_xy=True).transform

def shared_border(a, others):
    """the land border between country a and any of the countries in others, as lines"""
    A = A0[a].boundary
    out = []
    for o in others:
        if o == a or o not in A0: continue
        if not A0[a].buffer(0.05).intersects(A0[o]): continue
        seg = A0[a].buffer(0.002).boundary.intersection(A0[o].buffer(0.004))   # thin overlap tolerates outline mismatches
        if not seg.is_empty: out.append(seg)
    return unary_union(out)

def strip(region, lines, km):
    fwd, back = proj(region)
    R, L = transform(fwd, region), transform(fwd, lines)
    return transform(back, L.buffer(km * 1000, resolution=6).intersection(R))

def coast(a, land):
    """country outline minus its land borders"""
    return A0[a].boundary.difference(land.buffer(0.02))

zones = []
def add(country, label, law, src, geom):
    g = geom.simplify(0.004, preserve_topology=True)
    zones.append({"country": country, "label": label, "law": law, "src": src, "kind": "law", "geom": mapping(g)})

# Germany
landDE = shared_border("DEU", [k for k in A0 if k != "DEU"])
add("Germany", "30 km from the land border, 50 km from the sea boundary", "Federal Police may stop anyone and check their identity in this strip without suspicion (Bundespolizeigesetz s. 2(2) no. 3, s. 23(1) no. 3 and (1a)).",
    ["https://www.gesetze-im-internet.de/bgsg_1994/__2.html", "https://www.gesetze-im-internet.de/bgsg_1994/__23.html"],
    unary_union([strip(A0["DEU"], landDE, 30), strip(A0["DEU"], coast("DEU", landDE), 28)]))
# France (mainland and Corsica: Schengen land borders) and French Guiana (land border and coast)
FR = A0["FRA"]
guiana = [p for p in (FR.geoms if isinstance(FR, MultiPolygon) else [FR]) if p.representative_point().x < -40 and p.representative_point().y > 0]
metro = unary_union([p for p in (FR.geoms if isinstance(FR, MultiPolygon) else [FR]) if -10 < p.representative_point().x < 12 and p.representative_point().y > 40])
landFR = shared_border("FRA", SCHENGEN)
landFR = landFR.intersection(metro.buffer(0.05))
gz = [strip(g, g.exterior, 20) for g in guiana]
add("France", "20 km from the land border with Schengen states, and 20 km inland in French Guiana", "Police may check the identity of anyone in this strip, as well as in ports, airports and international stations, without suspicion (Code de procedure penale, art. 78-2).",
    ["https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000043541327", "https://www.justice.fr/fiche/controle-identite"],
    unary_union([strip(metro, landFR, 20)] + gz))
# Netherlands
landNL = shared_border("NLD", ["BEL", "DEU"])
add("Netherlands", "20 km from the land border with Belgium and Germany", "The Royal Marechaussee's mobile checks against irregular stay after crossing a border (Mobiel Toezicht Veiligheid) may be held on roads and waterways in this strip (Vreemdelingenbesluit 2000, art. 4.17a; widened in hours and vehicle types from 1 October 2026).",
    ["https://zoek.officielebekendmakingen.nl/stb-2011-262.pdf", "https://www.rijksoverheid.nl/themas/migratie-en-reizen/migratie/binnengrenscontroles-illegale-migratie"],
    strip(A0["NLD"], landNL, 20))
# India
landIN = shared_border("IND", [k for k in A0 if k != "IND"])
belt = [strip(A1[s], landIN, 50) for s in ("Gujarat", "Rajasthan", "Punjab", "West Bengal", "Assam") if s in A1]
whole = [A1[s] for s in ("Manipur", "Mizoram", "Tripura", "Nagaland", "Meghalaya", "Jammu and Kashmir", "Ladakh") if s in A1]
add("India", "Border Security Force area: 50 km in five border states, and seven states and territories in full", "The Border Security Force may arrest, search and seize here under the criminal procedure code, the Passport Act and the Passport (Entry into India) Act (Ministry of Home Affairs notification, 11 October 2021, which raised the belt from 15 km to 50 km in Punjab, West Bengal and Assam and cut it from 80 km in Gujarat).",
    ["https://www.idsa.in/publisher/system/files/events/even-report-jurisdiction-of-bsf.pdf", "https://www.tribuneindia.com/news/nation/mha-empowers-bsf-to-make-raids-arrests-up-to-50-km-from-ib-in-punjab-west-bengal-assam-and-tripura-324097"],
    unary_union(belt + whole))

# Mapped on OpenStreetMap
Q = """PREFIX osmkey: <https://www.openstreetmap.org/wiki/Key:>
PREFIX geo: <http://www.opengis.net/ont/geosparql#>
SELECT ?o ?n ?ne ?w WHERE { ?o osmkey:boundary "border_zone" . ?o geo:hasGeometry/geo:asWKT ?w .
  OPTIONAL { ?o osmkey:name ?n } OPTIONAL { ?o <https://www.openstreetmap.org/wiki/Key:name:en> ?ne } }"""
osm = 0
for o, n, ne, w in ask(Q):
    try:
        g = WKT.loads(w.strip('"').split('"^^')[0])
    except Exception:
        continue
    if not isinstance(g, (Polygon, MultiPolygon)) or g.is_empty:
        continue
    g = g.buffer(0).simplify(0.003, preserve_topology=True)
    if g.is_empty: continue
    oid = o.strip("<>").replace("https://www.openstreetmap.org/", "")
    c = g.representative_point()
    who = next((k for k, v in A0.items() if v.contains(c)), "")
    zones.append({"country": who, "label": (ne or n or "").strip('"'), "law": "", "src": ["https://www.openstreetmap.org/" + oid], "kind": "osm", "osm": oid, "geom": mapping(g)})
    osm += 1

def rnd(c):
    if isinstance(c, (list, tuple)) and c and isinstance(c[0], (int, float)): return [round(c[0], 3), round(c[1], 3)]
    return [rnd(x) for x in c]
for z in zones:
    z["geom"] = {"type": z["geom"]["type"], "coordinates": rnd(z["geom"]["coordinates"])}
json.dump(zones, open(OUT, "w"), ensure_ascii=False, separators=(",", ":"))
print("wrote", OUT, len(zones), "zones (%d from OpenStreetMap), %.0f KB" % (osm, OUT.stat().st_size / 1e3))
