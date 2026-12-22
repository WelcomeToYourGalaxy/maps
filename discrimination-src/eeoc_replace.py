"""EEOC cases: a second, closer look for the workplace town, and a spread inside each town.

1. For every case placed at the city in the release's dateline (usually the EEOC office that brought it),
   the whole release is read again (bodies.jsonl, fetched by fetch.py) for a town named with its state:
   "Rockford, Ill.-based", "its store in Elk Grove Village, Illinois", "a plant in Dalton, Ga." and so on.
   The first such town found in the US Census Gazetteer (2024 places) is used. The EEOC office's own
   description at the foot of each release is skipped.
2. Cases that share one town point are drawn at evenly spread spots inside that town (a sunflower spread
   over a circle of about 55% of the town's land radius) so that each can be clicked at city zoom; each
   record keeps the town point in town_lat/town_lon and says spread_in.

Usage: python3 eeoc_replace.py eeoc_cases.json bodies.jsonl 2024_Gaz_place_national.txt
"""
import json, re, sys, math, collections

SRC, BODIES, GAZ = sys.argv[1:4]
D = json.load(open(SRC))

STATES = {"AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas", "CA": "California", "CO": "Colorado", "CT": "Connecticut", "DE": "Delaware",
          "DC": "District of Columbia", "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "IA": "Iowa", "KS": "Kansas",
          "KY": "Kentucky", "LA": "Louisiana", "ME": "Maine", "MD": "Maryland", "MA": "Massachusetts", "MI": "Michigan", "MN": "Minnesota", "MS": "Mississippi",
          "MO": "Missouri", "MT": "Montana", "NE": "Nebraska", "NV": "Nevada", "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico", "NY": "New York",
          "NC": "North Carolina", "ND": "North Dakota", "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina",
          "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VT": "Vermont", "VA": "Virginia", "WA": "Washington", "WV": "West Virginia",
          "WI": "Wisconsin", "WY": "Wyoming", "PR": "Puerto Rico"}
AP = {"Ala.": "AL", "Ariz.": "AZ", "Ark.": "AR", "Calif.": "CA", "Cal.": "CA", "Colo.": "CO", "Conn.": "CT", "Del.": "DE", "D.C.": "DC", "Fla.": "FL", "Ga.": "GA",
      "Ill.": "IL", "Ind.": "IN", "Kan.": "KS", "Kans.": "KS", "Ky.": "KY", "La.": "LA", "Md.": "MD", "Mass.": "MA", "Mich.": "MI", "Minn.": "MN", "Miss.": "MS",
      "Mo.": "MO", "Mont.": "MT", "Neb.": "NE", "Nebr.": "NE", "Nev.": "NV", "N.H.": "NH", "N.J.": "NJ", "N.M.": "NM", "N.Y.": "NY", "N.C.": "NC", "N.D.": "ND",
      "Okla.": "OK", "Ore.": "OR", "Pa.": "PA", "R.I.": "RI", "S.C.": "SC", "S.D.": "SD", "Tenn.": "TN", "Tex.": "TX", "Vt.": "VT", "Va.": "VA", "Wash.": "WA",
      "W.Va.": "WV", "W. Va.": "WV", "Wis.": "WI", "Wisc.": "WI", "Wyo.": "WY"}
STATE_ALT = {v: k for k, v in STATES.items()}
STATE_ALT.update(AP)
STATE_ALT.update({k: k for k in STATES})
st_pat = "|".join(sorted((re.escape(x) for x in STATE_ALT), key=len, reverse=True))
CITY = r"((?:(?:St\.|Ft\.|Mt\.|[A-Z][a-zA-Z'\u2019\-]+)\s){0,3}(?:St\.|Ft\.|Mt\.|[A-Z][a-zA-Z'\u2019\-]+))"
RX = re.compile(CITY + r",\s+(" + st_pat + r")(?=[\s,.;:)\-\u2013\u2014]|$)")

LSAD = r"\s+(city and borough|consolidated government \(balance\)|metropolitan government \(balance\)|unified government \(balance\)|metro government \(balance\)|urban county|municipality|borough|city|town|township|village|CDP|comunidad|zona urbana)$"
GZ = {}
GEOID = {}
for i, line in enumerate(open(GAZ, encoding="latin-1")):
    if i == 0: continue
    c = [x.strip() for x in line.split("\t")]
    st, geoid, name, aland, lat, lon = c[0], c[1], c[3], float(c[6] or 0), float(c[10]), float(c[11])
    base = re.sub(LSAD, "", name).strip()
    rec = (lat, lon, aland, name, geoid)
    GEOID[geoid] = rec
    k = (st, base.lower())
    if k not in GZ or aland > GZ[k][2]: GZ[k] = rec   # the larger place where two share a name in one state
ALIAS = {"saint": "st.", "fort": "ft.", "mount": "mt."}


def km(a, b, c, d):
    p = math.pi / 180
    h = math.sin((c - a) * p / 2) ** 2 + math.cos(a * p) * math.cos(c * p) * math.sin((d - b) * p / 2) ** 2
    return 12742 * math.asin(math.sqrt(h))


def look(city, st):
    c = city.strip().replace("\u2019", "'")
    for cand in (c, re.sub(r"^St\. ", "Saint ", c), re.sub(r"^Saint ", "St. ", c), re.sub(r"^Ft\. ", "Fort ", c), re.sub(r"^Mt\. ", "Mount ", c)):
        r = GZ.get((st, cand.lower()))
        if r: return r
    # leading words that are not part of the name ("Downtown Dallas", "Greater Phoenix")
    ws = c.split()
    for k in range(1, len(ws)):
        r = GZ.get((st, " ".join(ws[k:]).lower()))
        if r: return r
    return None


SKIP = re.compile(r"(District Office is responsible|Area Office|Field Office|is responsible for processing|advances opportunity|More information is available|For more information|"
                  r"Stay connected|subscribing to our|www\.eeoc\.gov|1-800-669|District of [A-Z]|District Court for|U\.S\. District Court)", re.I)
BAD_SENT = re.compile(r"(court|filed (?:suit |the lawsuit |its lawsuit )?in|jury in|jurisdiction|prosecutes|legal staff|law firm|counsel for|attorneys? (?:at|with|of)|represented by|District Office|Area Office|Field Office|offices in|office in|EEOC office|charge (?:with|at) the EEOC)", re.I)
HQ_SENT = re.compile(r"(headquartered|headquarters|corporate office|parent company|based in|-based)", re.I)
BAD_LEAD = re.compile(r"^(The|A|An|In|At|On|Its|Their|Our|This|That|EEOC|U\.S\.|US|District|Judge|Senior|Regional|Trial|Attorney|Director)\s", re.I)

bodies = {}
for l in open(BODIES):
    d = json.loads(l)
    bodies[d["id"]] = d.get("paras") or []

moved = 0
why = collections.Counter()
for r in D["records"]:
    if not (r.get("geo_source") or "").startswith("dateline"): continue
    paras = bodies.get(r["id"])
    if not paras: why["no text"] += 1; continue
    hit = fallback = None
    for pi, p in enumerate(paras):
        if SKIP.search(p) and pi > 0: continue
        if p.lstrip().startswith(("\u201c", '"')): continue        # quotations from EEOC officials
        for m in RX.finditer(p):
            if pi == 0 and m.start() < 3: continue   # the dateline itself
            city, stw = m.group(1), m.group(2)
            city = re.sub(r"^(?:(?:The|A|An|In|At|Of|Near|Outside|Its|Their|Based|Inc\.|LLC|Company|Corp\.|Co\.)\s+)+", "", city)
            if not city or BAD_LEAD.match(city + " ") or city in STATE_ALT or city.isupper(): continue
            st = STATE_ALT.get(stw)
            if not st: continue
            # the sentence the town is in
            a = max(p.rfind(". ", 0, m.start()), 0); b = p.find(". ", m.end()); sent = p[a:b if b > 0 else len(p)]
            if BAD_SENT.search(sent): continue
            g = look(city, st)
            if not g: continue
            # EEOC offices work within their own region: a town far from the dateline is a head office or a home town
            dist = km(g[0], g[1], r["lat"], r["lon"]) if r.get("lat") is not None else 0
            national = (r.get("area") or "").startswith("Washington, DC")
            if HQ_SENT.search(sent):
                if national or dist <= 250: fallback = fallback or (g, city, st, pi)
                continue
            if not national and dist > 1500: continue
            hit = (g, city, st, pi); break
        if hit: break
    hit = hit or fallback
    if not hit: why["no town named with its state"] += 1; continue
    g, city, st, pi = hit
    r["dateline_lat"], r["dateline_lon"], r["dateline_area"] = r["lat"], r["lon"], r["area"]
    r["lat"], r["lon"] = g[0], g[1]
    r["area"] = f"{re.sub(LSAD, '', g[3]).strip()}, {st}"
    r["gazetteer_place"] = f"{g[3]}, {st} (GEOID {g[4]})"
    r["geo_source"] = f"text (paragraph {pi + 1} of the release, read again in December 2026)"
    moved += 1
    why["moved to the town the release names"] += 1
print(dict(why))

# ---- spread the cases that share a town point
def aland_of(r):
    m = re.search(r"GEOID (\d+)", r.get("gazetteer_place") or "")
    if m and m.group(1) in GEOID: return GEOID[m.group(1)][2]
    return 50e6
groups = collections.defaultdict(list)
for r in D["records"]:
    if r.get("lat") is None: continue
    for k in ("town_lat", "town_lon", "spread_in"): r.pop(k, None)
    groups[(round(r["lat"], 5), round(r["lon"], 5))].append(r)
spread = 0
for (la, lo), rs in groups.items():
    if len(rs) < 2: continue
    rs.sort(key=lambda x: x["id"])
    R = 0.55 * math.sqrt(max(aland_of(rs[0]), 4e6) / math.pi)   # metres
    R = min(R, 14000)
    n = len(rs)
    for k, r in enumerate(rs):
        rr = R * math.sqrt((k + 0.5) / n); th = k * 2.399963
        dlat = rr * math.sin(th) / 111320.0; dlon = rr * math.cos(th) / (111320.0 * max(0.2, math.cos(math.radians(la))))
        r["town_lat"], r["town_lon"] = la, lo
        r["lat"], r["lon"] = round(la + dlat, 6), round(lo + dlon, 6)
        r["spread_in"] = r.get("area")
        spread += 1
D["_meta"]["placement_note_2026_12"] = (f"December 2026: the {moved} cases first placed at the dateline city were checked again against the whole release; "
    "where a town is named with its state anywhere in the release (not only its first two paragraphs), the case is now placed at that town (geo_source says which paragraph). "
    f"Then the {spread} cases that share a town with another case are drawn at evenly spread spots inside that town (a circle of about 55% of the town's land radius, "
    "at most 14 km), so each can be clicked at city zoom; town_lat and town_lon keep the town point and spread_in names the town.")
c = collections.Counter((r.get("geo_source") or "none")[:4] for r in D["records"])
D["_meta"].setdefault("counts", {})["placement_after_2026_12"] = dict(c)
json.dump(D, open(SRC, "w"), ensure_ascii=False, separators=(",", ":"))
print("moved", moved, "spread", spread, dict(c))
