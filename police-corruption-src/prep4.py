# -*- coding: utf-8 -*-
"""Builds data/cases.json: one point for each English Wikipedia article filed under Category:Police misconduct or one of its
sub-categories about police (27 December 2026). Inputs, made by the scripts in ../../work (crawl2.py, details.py):
  crawl2.json  article titles with their Wikidata ids and the categories they were found in
  det.json     Wikidata statements for each id: coordinates, country, location, dates, English description
Rules, applied to every article with no selection by hand:
  dropped: list articles, and articles with no year that are not about a person (these are general topics, not cases);
  year: a year in the article title, else Wikidata's point in time or start time, else the first year in the Wikidata description,
        else (for a person filed as a victim or as killed) the date of death; otherwise 'year not recorded';
  place: the article's own coordinates, else those of its location, administrative area or place of death (precise);
         else the country named in its Wikidata record or in its category, placed at that country's centre point, or at the
         centre of the American state its category names (not precise; several at one centre are spread in a ring)."""
import json, re, os, math, sys
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"; W = os.environ.get("WORK", "/home/claude/work/")
A = json.load(open(W + "crawl2.json"))["arts"]; DET = json.load(open(W + "det.json")); CC = json.load(open(W + "ctycen.json"))
CTY = CC["cty"]; CEN = CC["cen"]; ISO2N = {v: k for k, v in CTY.items()}
AL = {"the United States": "United States", "the United Kingdom": "United Kingdom", "the Philippines": "Philippines", "Turkey": "Turkiye", "South Korea": "Korea, Rep.", "North Korea": "Korea, DPR",
      "the Netherlands": "Netherlands", "the Czech Republic": "Czech Republic", "the Democratic Republic of the Congo": "Congo, Dem. Rep.", "Ivory Coast": "Cote d'Ivoire", "the Gambia": "Gambia",
      "the Bahamas": "Bahamas", "the Republic of Ireland": "Ireland", "England": "United Kingdom", "Scotland": "United Kingdom", "Wales": "United Kingdom", "Northern Ireland": "United Kingdom",
      "London": "United Kingdom", "the Soviet Union": "Russia", "Georgia (country)": "Georgia", "the State of Palestine": None, "Hong Kong": "HK"}
DEM = {"American": "United States", "British": "United Kingdom", "English": "United Kingdom", "Scottish": "United Kingdom", "Indian": "India", "Australian": "Australia", "Canadian": "Canada", "French": "France", "German": "Germany",
       "Irish": "Ireland", "Italian": "Italy", "Brazilian": "Brazil", "Mexican": "Mexico", "Russian": "Russia", "Chinese": "China", "Japanese": "Japan", "South African": "South Africa", "Nigerian": "Nigeria",
       "Pakistani": "Pakistan", "Filipino": "Philippines", "Argentine": "Argentina", "Spanish": "Spain", "Turkish": "Turkiye", "Israeli": "Israel", "New Zealand": "New Zealand", "Kenyan": "Kenya", "Indonesian": "Indonesia"}
STATES = {"Alabama": [-86.8, 32.8], "Alaska": [-152.4, 64.2], "Arizona": [-111.7, 34.2], "Arkansas": [-92.4, 34.9], "California": [-119.4, 37.2], "Colorado": [-105.5, 39.0], "Connecticut": [-72.7, 41.6],
          "Delaware": [-75.5, 39.0], "Florida": [-81.7, 28.1], "Georgia (U.S. state)": [-83.4, 32.7], "Hawaii": [-157.5, 20.9], "Idaho": [-114.5, 44.2], "Illinois": [-89.2, 40.0], "Indiana": [-86.3, 39.9],
          "Iowa": [-93.5, 42.0], "Kansas": [-98.4, 38.5], "Kentucky": [-84.9, 37.5], "Louisiana": [-91.9, 31.0], "Maine": [-69.2, 45.3], "Maryland": [-76.8, 39.0], "Massachusetts": [-71.8, 42.3],
          "Michigan": [-84.7, 43.3], "Minnesota": [-94.3, 46.3], "Mississippi": [-89.7, 32.7], "Missouri": [-92.5, 38.4], "Montana": [-109.6, 47.0], "Nebraska": [-99.8, 41.5], "Nevada": [-116.6, 39.3],
          "New Hampshire": [-71.6, 43.7], "New Jersey": [-74.4, 40.1], "New Mexico": [-106.1, 34.4], "New York (state)": [-75.5, 42.9], "New York City": [-73.95, 40.73], "North Carolina": [-79.4, 35.6],
          "North Dakota": [-100.5, 47.5], "Ohio": [-82.8, 40.3], "Oklahoma": [-97.5, 35.6], "Oregon": [-120.5, 43.9], "Pennsylvania": [-77.8, 40.9], "Rhode Island": [-71.5, 41.7], "South Carolina": [-80.9, 33.9],
          "South Dakota": [-100.2, 44.4], "Tennessee": [-86.4, 35.9], "Texas": [-99.3, 31.5], "Utah": [-111.7, 39.3], "Vermont": [-72.7, 44.0], "Virginia": [-78.8, 37.5], "Washington (state)": [-120.5, 47.4],
          "Washington, D.C.": [-77.03, 38.9], "West Virginia": [-80.6, 38.6], "Wisconsin": [-89.9, 44.6], "Wyoming": [-107.5, 43.0], "Chicago": [-87.63, 41.88], "Los Angeles": [-118.24, 34.05]}
def cty_of_cat(c):
    m = re.search(r"\b(?:in|of|by) (the [A-Z][\w .'()-]+|[A-Z][\w .'()-]+)$", c)
    if m:
        n = m.group(1).strip()
        if n in STATES: return "United States", n
        n2 = AL.get(n, n if n in CTY else (n[4:] if n.startswith("the ") and n[4:] in CTY else None))
        if n2: return n2, None
    for dname, cn in DEM.items():
        if c.startswith(dname + " "): return cn, None
    return None, None
VICT = re.compile(r"victim|killed|deaths|shot|murder", re.I)
out = []; drop = {"list": 0, "topic": 0, "noplace": 0}; ring = {}
for title, a in sorted(A.items()):
    d = DET.get(a.get("q") or "", {}) or {}
    for kk in ("t", "s", "dod"):
        if d.get(kk) and not re.fullmatch(r"\d{4}", d[kk]): d[kk] = ""
    if title.startswith("List of") or title.startswith("Lists of") or title.startswith("Timeline of"): drop["list"] += 1; continue
    desc = d.get("desc") or ""
    m = re.search(r"\b(1[5-9]\d\d|20[0-2]\d)\b", title); yr = m.group(1) if m else (d.get("t") or d.get("s") or "")
    if not yr:
        m = re.search(r"\b(1[5-9]\d\d|20[0-2]\d)\b", desc)
        if m and not re.search(r"born|\(\d{4}[–-]", desc): yr = m.group(1)
    if not yr and d.get("dod") and any(VICT.search(c) for c in a["cats"]): yr = d["dod"]
    pos = d.get("coord") or d.get("loc") or d.get("adm") or d.get("pod"); precise = 1 if pos else 0
    cn = ISO2N.get(d.get("iso") or "") or None; st = None
    if not cn or not pos:
        for c in a["cats"]:
            c1, s1 = cty_of_cat(c)
            if c1 and not cn: cn = c1
            if s1 and not st: st = s1
    if not cn: cn = ISO2N.get(d.get("cit") or "")
    if not yr and not pos and not d.get("inst") and not cn: drop["topic"] += 1; continue
    if not yr and re.match(r"(Killing|Death|Murder|Shooting|Lynching|Assassination|Disappearance)s? of ", title):
        m = re.search(r"[–-]\s*(1[5-9]\d\d|20[0-2]\d)\)", desc) or re.search(r"\b(1[5-9]\d\d|20[0-2]\d)\b", desc)
        if m: yr = m.group(1)
    if not yr and d.get("inst") != "Q5": drop["topic"] += 1; continue
    if not pos:
        base = STATES.get(st) if st else ([114.17, 22.32] if cn == "HK" else CEN.get(CTY.get(cn or "", "")))
        if not base: drop["noplace"] += 1; continue
        key = st or cn; k = ring.get(key, 0); ring[key] = k + 1
        if k:  # spread in rings of 10, 0.5 degrees apart
            r_ = 0.5 * (1 + (k - 1) // 10); ang = 2 * math.pi * ((k - 1) % 10) / 10 + 0.3 * ((k - 1) // 10)
            base = [round(base[0] + r_ * math.cos(ang) / max(0.3, math.cos(math.radians(base[1]))), 3), round(base[1] + r_ * math.sin(ang), 3)]
        pos = base
    cname = "Hong Kong" if cn == "HK" else (cn or "")
    out.append([pos[0], pos[1], title, int(yr) if yr else 0, cname, desc[:200], precise])
n = len(out); post = sum(1 for o in out if o[3] >= 2000); und = sum(1 for o in out if not o[3])
print("articles", len(A), "kept", n, "since 2000", post, "undated", und, "precise", sum(o[6] for o in out), "dropped", drop, "countries", len({o[4] for o in out if o[4]}))
json.dump({"cases": out, "n_articles": len(A), "dropped": drop}, open(HERE + "data/cases.json", "w"), ensure_ascii=False, separators=(",", ":"))
