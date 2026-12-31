# -*- coding: utf-8 -*-
"""Merges five public lists of launch sites into data/spaceports.json.
  WP  Wikipedia, List of rocket launch sites (parsed to wp.json by wpsites.py)
  LL  Launch Library 2, launch locations (loc0.json)
  WD  Wikidata, every item recorded as a spaceport (data/entities.json, written by prep2.py)
  CT  CelesTrak satellite catalogue, launch sites with launches that reached orbit (data/series.json, written by prep.py)
  FAA the American licensing agency's list of spaceports, https://www.faa.gov/space/spaceports_by_state (typed in below)
Entries within 25 km are treated as one site unless SPLIT says otherwise; MERGE joins entries whose published positions differ by more.
Run:  python3 prep3.py folder_with_wp.json_and_loc0.json"""
import json, math, os, re, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"; RAW = sys.argv[1] + "/"
recs = []
def add(s, n, ll, **k): recs.append(dict(s=s, n=n, ll=(round(ll[0], 4), round(ll[1], 4)), **k))
for l in json.load(open(RAW + "loc0.json"))["results"]:
    if (l["celestial_body"] or {}).get("name") == "Earth" and l["latitude"] is not None:
        add("LL", l["name"], (l["latitude"], l["longitude"]), id=l["id"], act=l["active"], num=l["total_launch_count"], c=(l["country"] or {}).get("name", ""))
W = json.load(open(RAW + "wp.json"))
for r in W["rows"]:
    if r["ll"]: add("WP", r["n"] or "Niijima", r["ll"], dates=r["dates"], c=r["country"], note=r["note"], alt=r["alt"], bold=r["bold"])
NOPOS = [r["n"] for r in W["rows"] if not r["ll"]]
for r in W["bul"]:
    if r["ll"]: add("WP", re.split(r"[(,]", r["n"].replace(" )", ""))[0].strip(), r["ll"], dates="", c="", note="", alt="", bold=False, extra=1)
for r in json.load(open(HERE + "data/entities.json"))["rows"]:
    if "port" in r["ks"]: add("WD", r["n"], (r["lat"], r["lng"]), c=r["c"], d=r["d"])
for r in json.load(open(HERE + "data/series.json"))["rings"]: add("CT", r[3], (r[1], r[0]), tot=r[2], s20=int(r[4].split()[0]))
US = "United States"
FAA = [("Huntsville International Air and Space Port", 34.6372, -86.7750, "FAA licence, for spacecraft landing from orbit"), ("Pacific Spaceport Complex", 57.4353, -152.34, "FAA licence"), ("Mojave Air and Space Port", 35.0591, -118.1520, "FAA licence, for craft that take off from a runway"),
       ("Vandenberg", 34.7513, -120.5202, "Federal site with an FAA licence"), ("Colorado Air and Space Port", 39.7853, -104.5431, "FAA licence, for craft that take off from a runway"), ("Cape Canaveral", 28.4889, -80.5778, "Federal site"), ("Kennedy Space Center", 28.5242, -80.6508, "Federal site"),
       ("Shuttle Landing Facility", 28.6150, -80.6945, "FAA licence, for runway take-off and landing from orbit"), ("Cecil Air and Space Port", 30.2186, -81.8767, "FAA licence, for craft that take off from a runway"), ("Exploration Spaceport (Space Coast Regional Airport)", 28.5148, -80.7992, "FAA licence, for craft that take off from a runway"),
       ("Spaceport America", 32.9903, -106.9697, "FAA licence"), ("Infinity One Oklahoma Spaceport", 35.3397, -99.2006, "FAA licence, for craft that take off from a runway"), ("Corn Ranch", 31.4229, -104.7572, "Private site, exclusive use by Blue Origin"), ("Starbase", 25.997, -97.157, "Private site, exclusive use by SpaceX"),
       ("Houston Spaceport (Ellington Airport)", 29.6072, -95.1589, "FAA licence, for craft that take off from a runway"), ("Midland International Air and Space Port", 31.9425, -102.2019, "FAA licence, for craft that take off from a runway"), ("Mid-Atlantic Regional Spaceport", 37.8334, -75.4833, "FAA licence"), ("Wallops Flight Facility", 37.9333, -75.4678, "Federal site")]
for n, la, lo, d in FAA: add("FAA", n, (la, lo), c=US, d=d)
# sites the Wikipedia article lists without a position; the position is that of the place it names
PLAN = [("Biak Spaceport", -1.18, 136.08, "Indonesia"), ("Chabahar Space Center", 25.2928, 60.6497, "Iran"), ("Spaceport Sweden, Kiruna", 67.8222, 20.3367, "Sweden"), ("Santa Maria, Azores", 36.9747, -25.0947, "Portugal"), ("Taranto-Grottaglie Airport", 40.5175, 17.4032, "Italy"),
        ("Atlantic Spaceport Complex, Newfoundland", 46.9081, -55.4044, "Canada"), ("Cape Breton Spaceport", 46.295, -60.67, "Canada"), ("Cape Rich, Ontario", 44.664, -80.667, "Canada"), ("Silver Space Ports, Joseph City", 34.9558, -110.3339, US), ("Spaceport Washington, Moses Lake", 47.1447, -119.2758, US),
        ("Roosevelt Roads, Puerto Rico", 18.2381, -65.6278, "Puerto Rico"), ("Space Centre Australia, Weipa", -12.6233, 142.0867, "Australia"), ("Space Centre Australia, Bamaga", -10.8879, 142.3888, "Australia"), ("Christmas Island", -10.49, 105.6275, "Australia"), ("Cape York Peninsula", -15.0, 143.0, "Australia")]
for n, la, lo, c in PLAN: add("WP", n, (la, lo), c=c, dates="", note="", alt="", bold=False, plan=1)
add("WP", "Pampa de Achala", (-31.6826, -64.8372), c="Argentina", dates="1961\u20131962", note="First Argentine launch site", alt="25 km", bold=False)
add("WP", "Green River Launch Complex", (38.9413, -110.0753), c=US, dates="", note="", alt="", bold=False, extra=1)

def dist(a, b):
    p = math.pi / 180; h = math.sin((b[0] - a[0]) * p / 2) ** 2 + math.cos(a[0] * p) * math.cos(b[0] * p) * math.sin((b[1] - a[1]) * p / 2) ** 2
    return 12742 * math.asin(math.sqrt(h))
# a name matching one of these is its own site even when another is close by
OWN = ["^(?!Cape).*Kennedy Space", "Huntsville", "Shuttle Landing", "Exploration Spaceport", "Svobodny", "NAOTS", "Wenchang Commercial", "Space Harbor", "Nantian", "National Launch Site", "Xuhai", "Gangzi", "Nausta", "Leba in Pommern", "Rabka|R\u0105bka", "Clark University", "Goddard (Test|Rocket)", "Point Arguello", "^Mercury", "Holloman"]
# published positions of one and the same site that lie more than 25 km apart
MERGE = [r"[Ii]nterarm", r"Kapustin", r"Corn Ranch", r"Spaceport Camden", r"Barreira|do Inferno", r"Sval[Rr]ak|Svalbard Rocket", r"Woomera", r"Shah?roo?u?d", r"Reagan|Kwajalein|Omelek", r"Dombar", r"Taiki|Hokkaido Spaceport", r"Kronog", r"Christmas Island"]
def key(n):
    for i, p in enumerate(OWN):
        if re.search(p, n): return "own%d" % i
    return ""
def mk(n):
    for i, p in enumerate(MERGE):
        if re.search(p, n): return i
    return None
par = list(range(len(recs)))
def f(i):
    while par[i] != i: i = par[i]
    return i
for i in range(len(recs)):
    for j in range(i):
        a, b = recs[i], recs[j]
        if (key(a["n"]) == key(b["n"]) and dist(a["ll"], b["ll"]) < 25) or (mk(a["n"]) is not None and mk(a["n"]) == mk(b["n"])): par[f(i)] = f(j)
G = collections.OrderedDict()
for i, r in enumerate(recs): G.setdefault(f(i), []).append(r)
NAME = {r"Spaceport America, NM": "Spaceport America", r"Spaceport Nova Scotia": "Spaceport Nova Scotia", r"Spaceport Camden": "Spaceport Camden", r"Maine Spaceport": "Maine Spaceport Complex", r"Base 603": "Base 603, Guangde", r"Jabal Hamzah": "Jabal Hamzah", r"Sabha, ": "Sabha (OTRAG)", r"Shaba North": "Shaba North (OTRAG)", r"Gangzi": "Gangzi Station, Pingtung", r"Nantian": "Nantian Launch Facility", r"Eden Valley": "Eden Valley, Roswell", r"Xuhai": "Xuhai sounding rocket site", r"Blizna": "Blizna (German wartime site)", r"Centre interarm": "Hammaguir (French military test centre)", r"Haiyang": "Haiyang Oriental Spaceport", r"Cape Canaveral": "Cape Canaveral Space Force Station", r"Kennedy Space": "Kennedy Space Center", r"Reagan": "Reagan Test Site, Kwajalein Atoll", r"Vandenberg": "Vandenberg Space Force Base", r"Starbase, TX|SpaceX Starbase, TX": "Starbase, Texas",
        r"Wallops": "Wallops Flight Facility and Mid-Atlantic Regional Spaceport", r"Dombarov": "Yasny (Dombarovsky)", r"Kapustin": "Kapustin Yar", r"Hokkaido Spaceport": "Hokkaido Spaceport, Taiki", r"Interarmy": "Hammaguir (French military test centre)", r"White Sands Missile": "White Sands Missile Range", r"Pacific Missile": "Pacific Missile Range Facility, Barking Sands",
        r"Rocket Lab Launch Complex 1": "Rocket Lab Launch Complex 1, Mahia Peninsula", r"Shahrud Missile": "Shahroud Space Center", r"Corn Ranch": "Corn Ranch (Blue Origin Launch Site One)", r"Guiana Space": "Guiana Space Centre, Kourou", r"Sohae": "Sohae Satellite Launching Station", r"Pacific Spaceport": "Pacific Spaceport Complex, Kodiak",
        r"Vikram Sarabhai|Thumba": "Thumba Equatorial Rocket Launching Station", r"Kheysa|Krenkel": "Heiss Island (Kheysa)", r"Chilca": "Chilca and Punta Lobos", r"Peenem": "Peenem\u00fcnde", r"SS-Proving": "Westpreu\u00dfen proving ground, Tuchola Forest", r"Leba in": "Leba (German wartime site)", r"Goddard": "Goddard Test Site, Auburn", r"LAPAN|Lapan": "Pameungpeuk rocket launch station",
        r"SpaceX Starbase, Louisiana": "Starbase Louisiana, Pecan Island", r"Centro de Exp.*Chamical|CELPA": "CELPA, Chamical", r"Centro de Exp.*Mar Ch|^Mar Chiquita": "Mar Chiquita", r"Manuel Belgrano|Puerto Belgrano": "Manuel Belgrano Space Center", r"Natal-Barreira": "Barreira do Inferno Launch Center", r"Abdul": "Abdul Kalam Island", r"MLP": "Baltic Sea platform of Copenhagen Suborbitals",
        r"Cecil": "Cecil Air and Space Port", r"Overberg": "Overberg Test Range", r"Clark Univ": "Clark University, Worcester", r"Mojave": "Mojave Air and Space Port", r"Keweenaw": "Keweenaw Rocket Range", r"Nevada Test": "Nevada Test and Training Range", r"SvalRak|Svalbard": "Svalbard Rocket Range", r"RAAF Woomera": "Woomera Range Complex", r"Broglio": "Broglio Space Centre (San Marco platform)",
        r"Vostochny": "Vostochny Cosmodrome", r"Svobodny": "Svobodny Cosmodrome", r"Eareckson": "Eareckson, Shemya Island", r"Sierra de Juarez": "Sierra de Ju\u00e1rez", r"San Clemente": "San Clemente Island", r"Kagoshima|Tanegashima": "Tanegashima Space Center"}
LAND = {"French Guiana": "French Guiana (France)", "Flag of": None}
# country for entries whose source gives none
CTRY = {"Cecil": US, "Barter|Black Mesa|Charlestown|Datil|Eareckson|Eglin|Fort Bliss|Fort Greely|Fort Wingate|Fort Yukon|Gilson|Holloman|NAOTS|North Truro|Point |San Clemente|San Nicolas|Sheboygan|Tonopah|Yuma|Green River Launch": US, "Cape Parry|Cold Lake|Gillam|Primrose|Red Lake": "Canada", "Barbados": "Barbados", "Fort Sherman": "Panama", "Grand Turk": "Turks and Caicos Islands (United Kingdom)",
        "Ramey": "Puerto Rico", "Sierra de Ju": "Mexico", "Sondre": "Greenland (Denmark)", "Ascension": "Ascension Island (United Kingdom)", "Matienzo|Dumont|McMurdo|Molod|Rothera|Siple|Syowa|Marambio": "Antarctica", "Bigen|Bikini|Eniwetok": "Marshall Islands", "Guam": "Guam (United States)", "Johnston|Wake": "Pacific territory of the United States", "Kerguelen": "Kerguelen Islands (France)", "Kindley": "Bermuda (United Kingdom)", "Rarotonga": "Cook Islands",
        "Hammaguir": "Algeria", "Shaba": "Democratic Republic of the Congo", "Sabha": "Libya", "Coronie": "Suriname", "Baikonur|Sary": "Kazakhstan", "Plesetsk|Kapustin|Vostochny|Svobodny|Yasny|Heiss|Sovetskaya|Okhotsk|Nyonoksa": "Russia", "Broglio": "Kenya", "Westpreu|Leba|\u0141eba|Blizna": "Poland", "Peenem|Cuxhaven|Hespen|Zingst|Rocket Launch Site Berlin": "Germany", "Ahtopol": "Bulgaria", "Copenhagen": "Denmark", "Guiana Space": "French Guiana (France)", "Pituffik": "Greenland (Denmark)", "Reagan": "Marshall Islands",
        "Yellow Sea|South China Sea|Jiangsu": "China", "off California|off Florida|^Mercury": US, "Sea Launch": "International waters", "Barents": "Russia", "Canary": "Spain", "Birdling|Great Mercury": "New Zealand"}
PLANNED = r"Biak|Chabahar|Spaceport Sweden|Santa Maria|Grottaglie|Atlantic Spaceport|Cape Breton|Cape Rich|Silver Space|Spaceport Washington|Roosevelt|Space Centre Australia|Christmas Island|Cape York|Kulasek|Sutherland|SaxaVord|Louisiana|El Hierro|Spaceport 1|Manuel Belgrano|National Launch Site"
PAST = r"Spaceport Camden|Spaceport Cornwall|Obachi|Arlington|Gorodomlya|Kepler|Los Escullos|Liseberg|Arnhem|Sheboygan|Birdling|Space Harbor|Rocket Propulsion|Redstone|Intergalactic"
NOTE = {"Haiyang": "The port for launches from ships in the Yellow Sea, where they are counted.", "Spaceport America": "Built with about 220 million dollars of public money. Used for flights to the edge of space, none to orbit.", "Corn Ranch": "Blue Origin's private site, for flights to the edge of space.", "Mojave": "FAA licence. The first private crewed flight to space left from here in 2004.", "Spaceport Camden": "Licensed in 2021 and never built. Voters rejected it in 2022.", "Spaceport Cornwall": "One launch attempt, from an aircraft in January 2023, which failed.", "Sutherland": "Approved and never opened for launches.", "SaxaVord": "Built and licensed; no launch from it is on record.", "Kennedy Space": "Orbital launches are counted together with Cape Canaveral.", "Cape Canaveral": "Orbital launches are counted together with the Kennedy Space Center.",
        "Wenchang Commercial": "Launches are counted with the state site beside it.", "Liseberg": "Recorded as a spaceport by Wikidata. It is an attraction in an amusement park.", "Intergalactic": "A small American airport with a spaceport's name. No rocket has used it.", "Arlington": "Recorded as a spaceport by Wikidata. It is a former army base.", "Sheboygan": "Small rockets were flown over the lake; the planned spaceport was not built."}
out = []
for g in G.values():
    by = collections.defaultdict(list)
    for r in g: by[r["s"]].append(r)
    first = (by["LL"] or by["CT"] if by["LL"] else by["WP"] or by["WD"] or by["FAA"] or by["CT"])[0]
    base = re.sub(r",? (People's Republic of China|Russian Federation|Islamic Republic of Iran|State of Israel|Federative Republic of Brazil|Republic of Kazakhstan|Japan|India|South Korea|Kenya|French Guiana|New Zealand|South Australia)$", "", first["n"])
    base = re.split(r", (Las Bela|Upham|Kushimoto|Garut|Tirupati|Thiruv|Delmarva|Maryland)", base)[0]
    joined = " ".join(r["n"] for r in g); nm = base
    for p, v in NAME.items():
        if re.search(p, first["n"]) or (len(p) > 6 and re.search(p, base)): nm = v; break
    ll = (by["LL"] or by["FAA"] or by["WD"] or by["WP"] or by["CT"])[0]["ll"]
    if "Reagan" in nm: ll = (9.0482, 167.7431)
    c = ""
    for p, v in CTRY.items():
        if re.search(p, nm): c = v; break
    if not c:
        for s in ("LL", "WD", "FAA", "WP"):
            for r in by[s]:
                if r.get("c") and not c: c = r["c"]
    c = {"United States of America": US, "People's Republic of China": "China"}.get(re.sub(r"^Flag of.*?svg ", "", c), re.sub(r"^Flag of.*?svg ", "", c))
    if "Launch Site Berlin" in nm: nm = "Raketenflugplatz Berlin, Tegel"
    ct = by["CT"]; tot = sum(r["tot"] for r in ct); s20 = sum(r["s20"] for r in ct)
    if "Kennedy" in nm: tot = s20 = -1
    dates = "; ".join(dict.fromkeys(r["dates"] for r in by["WP"] if r.get("dates")))
    openend = bool(re.search(r"[\u2013-]\s*$", by["WP"][0]["dates"])) if by["WP"] else False
    if re.search(PLANNED, nm): st = 2
    elif s20 > 0 or "Kennedy" in nm or "Wenchang Commercial" in nm or "Haiyang" in nm: st = 0
    elif re.search(PAST, nm): st = 3
    elif (by["LL"] and by["LL"][0]["act"]) or openend or by["FAA"]: st = 1
    else: st = 3
    if any(not r["act"] for r in by["LL"]): st = 3
    note = next((v for p, v in NOTE.items() if re.search(p, nm)), "")
    if not note and by["FAA"]: note = by["FAA"][0]["d"] + "."
    o = {"n": nm, "c": c, "lat": ll[0], "lng": ll[1], "st": st, "src": sorted(k for k in by if by[k]), "dates": dates}
    if tot: o["tot"], o["s20"] = tot, s20
    if note: o["note"] = note
    if by["FAA"]: o["faa"] = 1
    if by["LL"]: o["ids"] = [r["id"] for r in by["LL"]]
    o["sn"] = {k: by[k][0]["n"] for k in by if by[k]}
    out.append(o)
out.sort(key=lambda o: (o["st"], -(o.get("tot") or 0), o["n"]))
assert len({o["n"] for o in out}) == len(out), [k for k, v in collections.Counter(o["n"] for o in out).items() if v > 1]
json.dump({"asof": "2026-12-30", "rows": out, "nopos": NOPOS}, open(HERE + "data/spaceports.json", "w"), ensure_ascii=False, separators=(",", ":"))
print(len(recs), "entries,", len(out), "sites", collections.Counter(o["st"] for o in out), "without country:", [o["n"] for o in out if not o["c"]])
for o in out: print(o["st"], o["n"], "|", o["c"], "|", o["lat"], o["lng"], "|", o.get("tot"), o.get("s20"), "|", o["dates"], "|", ",".join(o["src"]), "|", o.get("note", "")[:50])
print("no position:", NOPOS)
