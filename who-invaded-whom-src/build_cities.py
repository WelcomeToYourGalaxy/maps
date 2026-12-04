"""Builds data/cities.js for who_invaded_whom.html (round sixty-three): cities with their recorded populations through time.

Source: Reba, Reitsma and Seto, "Spatializing 6,000 years of global urbanization from 3700 BC to AD 2000", Scientific Data 3, 160034
(2016), CC BY 4.0: the tables of Tertius Chandler (Four Thousand Years of Urban Growth, 1987) and George Modelski (World Cities: -3000 to
2000, 2003), geocoded. The three V2 files are in cities-src/ (taken from a public copy on GitHub, since figshare refuses scripted downloads).

Nothing is left out: every row of the three files with coordinates and at least one figure is kept. Rows for the same city in more than
one file (same name, or one name inside the other, within 60 km) are joined; where two files give a figure for the same year, Chandler's
is kept and the other is dropped. One repair: Chandler's column BC_100 holds his table for AD 100, filed 200 years early (it lists London,
Lyon and Nimes, which did not exist in 100 BC, and Carthage and Corinth, which lay destroyed then, and leaves out Rome); its figures are
moved to AD 100 where that year has none.

Three more repairs, added in round eighty-three. (1) Names of two letters were left out of the matching, so Ur appeared twice,
once from each table at the same coordinates; names of two letters now match. (2) Chandler's St. Louis row carries a figure of
15,000 for AD 1000, which is Cahokia, the Mississippian city whose mounds stand across the river; the town of St. Louis was
founded in 1764. Chandler has a Cahokia row of its own, so the figure is moved to it. (3) The second column of the tables, which
holds other names and the American state, is now carried through to the output, so two places of the same name (Brasov and
Kronstadt, Gwalior and Lashkar, the three Springfields) can be told apart on the map.

Output: WI.cities = [[name, lng, lat, country, certainty, [year, people, year, people, ...]], ...]"""
import csv, json, os, re, math, unicodedata
here = os.path.dirname(os.path.abspath(__file__)); src = os.path.join(here, "cities-src")
def rows(fn):
    out = []
    with open(os.path.join(src, fn), encoding="cp1252", newline="") as f:
        r = csv.reader(f); h = next(r)
        for x in r:
            if len(x) < 7: continue
            try: lat = float(x[3]); lng = float(x[4])
            except ValueError: continue
            rec = {}
            for i in range(6, len(h)):
                v = (x[i] if i < len(x) else "").strip().replace(",", "")
                if not v: continue
                try: n = int(float(v))
                except ValueError: continue
                if n <= 0: continue
                m = re.match(r"(BC|AD)_(\d+)", h[i]);
                if not m: continue
                rec[(-int(m.group(2)) if m.group(1) == "BC" else int(m.group(2)))] = n
            if rec: out.append({"n": x[0].strip(), "o": x[1].strip(), "c": x[2].strip(), "lat": lat, "lng": lng, "cert": x[5].strip(), "rec": rec, "src": fn})
    return out
ch = rows("chandlerV2.csv"); ma = rows("modelskiAncientV2.csv"); mm = rows("modelskiModernV2.csv")
moved = 0
for c in ch:
    if -100 in c["rec"]:
        v = c["rec"].pop(-100)
        if 100 not in c["rec"]: c["rec"][100] = v; moved += 1
norm = lambda s: re.sub(r"[^a-z]", "", unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower())
def km(a, b): return 111 * math.hypot((a["lng"] - b["lng"]) * math.cos(math.radians(a["lat"])), a["lat"] - b["lat"])
def names(c): return set(x for x in [norm(c["n"])] + [norm(p) for p in re.split(r"[,;/()]", c["o"])] if len(x) >= 2)
out = [dict(c, srcs={"Chandler"}) for c in ch]; joined = 0
for extra, lab in ((ma, "Modelski"), (mm, "Modelski")):
    for c in extra:
        nm = names(c); hit = None
        for o in out:
            if abs(o["lat"] - c["lat"]) > 1 or km(o, c) > 60: continue
            if nm & names(o): hit = o; break
        if hit:
            joined += 1; hit["srcs"].add(lab)
            for y, v in c["rec"].items(): hit["rec"].setdefault(y, v)
        else: out.append(dict(c, srcs={lab}))
# Chandler files Cahokia's people of AD 1000 under St. Louis; Chandler has a Cahokia row too, so move the figure there
sl = next((c for c in out if c["n"] == "St. Louis" and 1000 in c["rec"]), None)
ca = next((c for c in out if c["n"] == "Cahokia"), None)
if sl and ca: ca["rec"].setdefault(1000, sl["rec"].pop(1000)); print("Cahokia's AD 1000 figure moved out of St. Louis")
res = []
for c in out:
    ys = sorted(c["rec"]); flat = []
    for y in ys: flat += [y, c["rec"][y]]
    res.append([c["n"], round(c["lng"], 3), round(c["lat"], 3), c["c"], c["cert"], "+".join(sorted(c["srcs"])), flat, c["o"]])
res.sort(key=lambda r: r[6][0])
open(os.path.join(here, "data", "cities.js"), "w", encoding="utf8").write("/* Cities and their recorded populations through time. Built by build_cities.py from Reba, Reitsma and Seto (2016), CC BY 4.0: the tables of Chandler (1987) and Modelski (2003). [name, lng, lat, country today, certainty of the place (1 best to 3), tables, [year, people, ...], other names and American state as the tables give them] */\nWI.cities = " + json.dumps(res, ensure_ascii=False, separators=(",", ":")) + ";\n")
print(len(ch), len(ma), len(mm), "rows; joined", joined, "; cities", len(res), "; figures", sum(len(r[6]) // 2 for r in res), "; BC_100 moved", moved)
