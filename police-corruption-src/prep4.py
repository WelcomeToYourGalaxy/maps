# -*- coding: utf-8 -*-
"""Builds data/cases.json: one point for each Wikipedia article filed under Category:Police misconduct or one of its
sub-categories about police, in English (27 December 2026) and in the matching categories of 35 other language editions
(28 December 2026). Inputs, made by the scripts in tools/ (crawl2.py, crawl_ol.py, details.py, details2.py, places.py):
  crawl2.json    English article titles with their Wikidata ids and the categories they were found in
  ol_arts.json   articles found only through another language's category, with the English name of that category
  det*.json      Wikidata statements for each id: coordinates, country, location, dates, description, place of work
  dbp2.json      DBpedia infobox fields for articles with an English title: date, place, death place
  placefix.json  a town or city read from the description or infobox and looked up on Wikidata
Rules, applied to every article with no selection by hand:
  dropped as loosely related: list articles; articles whose only categories are about protests, activists, animals, wartime
      crimes against humanity, treason, the Stasi or the Irish War of Independence; organisations, laws, treaties, books, films,
      prisons and other things that are not a case; protests, riots and strikes; people filed only under a general heading
      (kept: people filed as convicted, executed, victims, killed, or under a named scandal); people described on Wikidata
      as a politician, drug lord, writer, journalist, footballer or performer who are not filed as a victim;
  dropped as general topics: articles that are not about a person and have no year;
  year: a year in the title; else Wikidata's point in time or start time; else the infobox date; else the first year in the
      description; for a person, the year of conviction or arrest, else (for victims and the executed) the year of death;
  place: the article's own coordinates, or those of its location, administrative area or place of death; else the officer's
      place of work, employer or residence; else a town named in the description or infobox (all of these count as precise);
      else the centre of the country or American state (not precise; several at one centre are spread in a ring).
  data/case_years.json: for articles still without a year after those rules, the opening section of each article was read on
      28 December 2026 and the year entered where it plainly dates the offence, or failing that the arrest or conviction.
  data/case_places.json: for articles still at a country or state centre, the opening section and information box were read on
      29 December 2026 and the town they name was looked up on Wikidata.
  data/book_cases.json: four American cases read from Michael Newton, Killer Cops (1997), that have no Wikipedia article in the list.
      A birthplace is never used, because it is not where the case happened."""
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
A = dict(A)
OL = json.load(open(W + "ol_arts.json"))["arts"]; LAB = json.load(open(W + "lab_ol.json")); DBP = json.load(open(W + "dbp2.json")); FIX = json.load(open(W + "placefix.json"))
DET.update(json.load(open(W + "det_ol.json"))); DET2 = json.load(open(W + "det2.json")); DET2.update(json.load(open(W + "det2_ol.json")))
LINK = {}; n_en = len(A); n_ol = 0; n_ol_only = 0
for q, a in OL.items():
    l = LAB.get(q, {}); en = l.get("en")
    if en and en in A: continue
    title = en or l.get("lab") or a["ol"][0][1]; key = en or ("#" + q)
    if title in A: title = title + " (" + a["ol"][0][0] + ")"
    A[title] = {"q": q, "cats": a["cats"], "fixkey": key, "anyd": l.get("anyd")}; n_ol += 1
    if not en: LINK[title] = a["ol"][0]; n_ol_only += 1
EXCL = re.compile(r"Protests against|activists|Animals shot|crimes against humanity|treason|Stasi|Irish War of Independence|^Lists? of", re.I)
PERSONCAT = re.compile(r"convicted|executed|serial killers|Victims|People (murdered|shot dead|killed)|Deaths in police custody|Asphyxia|Murders by|scandal|corruption and misconduct|Police gangs", re.I)
CASETITLE = re.compile(r"^(Killing|Death|Murder|Shooting|Lynching|Assassination|Disappearance|Assault|Torture|Arrest|Beating|Rape|Kidnapping)s? of |^(Asesinato|Muerte|Caso|Affaire|Mort|Meurtre|Todesfall|Fall|Caso|Morte) ", re.I)
BADINST = {"Q13406463", "Q43229", "Q163740", "Q131569", "Q7725634", "Q571", "Q11424", "Q40357", "Q5398426", "Q482994", "Q4830453", "Q7278", "Q2659904", "Q327333", "Q732717", "Q4167836", "Q275186", "Q24634210",
           "Q7397", "Q1002697", "Q820655", "Q49371", "Q15416", "Q21191270", "Q1110794", "Q17537576", "Q47461344", "Q8436", "Q35127", "Q79913", "Q4438121", "Q15265344", "Q7210356", "Q48204"}
PROT = re.compile(r"\b(protests?|riots?|strikes?|rall(y|ies)|movement|uprising|unrest|demonstrations?|manifestations?|protestas?)\b", re.I); KEEPEV = re.compile(r"massacre|killing|shooting|firing|crackdown|masacre", re.I)
VICT = re.compile(r"victim|killed|deaths|shot|murdered|executed", re.I)
Y = r"\b(1[5-9]\d\d|20[0-2]\d)\b"
def yof(s):
    m = re.search(Y, s or ""); return m.group(1) if m else ""
READ = json.load(open(HERE + "data/case_years.json")); nread = 0; PLREAD = json.load(open(HERE + "data/case_places.json")); BOOK = json.load(open(HERE + "data/book_cases.json"))
out = []; drop = {"list": 0, "loose": 0, "notcase": 0, "protest": 0, "person": 0, "topic": 0, "noplace": 0}; ring = {}; how = {}
for title, a in sorted(A.items()):
    q = a.get("q") or ""; d = dict(DET.get(q, {}) or {}); d2 = DET2.get(q, {}) or {}; key = a.get("fixkey", title); db = DBP.get(key, [])
    for kk in ("t", "s", "dod"):
        if d.get(kk) and not re.fullmatch(r"\d{4}", d[kk]): d[kk] = ""
    desc = d.get("desc") or a.get("anyd") or ""; inst = d.get("inst") or ""; person = inst == "Q5"
    if re.match(r"(Lists?|Timeline|Liste|Lista|Anexo) (of|de|der|des)\b|^Anexo:", title) or inst == "Q13406463": drop["list"] += 1; continue
    if all(EXCL.search(c) for c in a["cats"]): drop["loose"] += 1; continue
    if inst in BADINST: drop["notcase"] += 1; continue
    if not person and (PROT.search(title) or PROT.search(desc[:60])) and not KEEPEV.search(title + " " + desc): drop["protest"] += 1; continue
    if re.search(r"drug lord|politician|footballer|historian|journalist|writer|singer|actor|rapper", desc) and not (CASETITLE.search(title) or any(VICT.search(c) for c in a["cats"])): drop["person"] += 1; continue
    if person and not (any(PERSONCAT.search(c) for c in a["cats"]) or CASETITLE.search(title)): drop["person"] += 1; continue
    yr = yof(title) or d.get("t") or d.get("s") or ""
    if not yr and not person:
        for p, v, la, lo in db:
            if p in ("date", "years", "year") and yof(v): yr = yof(v); break
    if not yr and not re.search(r"born|\(\d{4}\s*[–-]", desc): yr = yof(desc)
    if not yr and person:
        yr = yof(d2.get("conv")) or yof(d2.get("evt")) or next((yof(v) for p, v, la, lo in db if p == "apprehended" and yof(v)), "")
        if not yr and any(VICT.search(c) for c in a["cats"]):
            yr = d.get("dod") or next((yof(v) for p, v, la, lo in db if p == "deathDate" and yof(v)), "")
    if not yr and CASETITLE.search(title):
        m = re.search(r"[–-]\s*(1[5-9]\d\d|20[0-2]\d)\)", desc); yr = m.group(1) if m else (d.get("dod") or next((yof(v) for p, v, la, lo in db if p in ("deathDate", "date") and yof(v)), ""))
    if not yr and title in READ: yr = str(READ[title]); nread += 1
    if not yr and not person: drop["topic"] += 1; continue
    pos = None
    for tier, v in (("own", d.get("coord")), ("location", d.get("loc")), ("area", d.get("adm")), ("death", d.get("pod")), ("work", d2.get("work")), ("employer", d2.get("emp")), ("residence", d2.get("res")), ("named", (FIX.get(key) or [None, None])[:2] if FIX.get(key) else None), ("read", PLREAD[title][:2] if title in PLREAD else None)):
        if v and v[0] is not None: pos = v; how[tier] = how.get(tier, 0) + 1; break
    precise = 1 if pos else 0
    cn = ISO2N.get(d.get("iso") or "") or None; st = None
    if not cn or not pos:
        for c in a["cats"]:
            c1, s1 = cty_of_cat(c)
            if c1 and not cn: cn = c1
            if s1 and not st: st = s1
    if not cn: cn = ISO2N.get(d.get("cit") or "")
    if not pos:
        base = STATES.get(st) if st else ([114.17, 22.32] if cn == "HK" else CEN.get(CTY.get(cn or "", "")))
        if not base: drop["noplace"] += 1; continue
        k0 = st or cn; k = ring.get(k0, 0); ring[k0] = k + 1
        if k:
            r_ = 0.5 * (1 + (k - 1) // 10); ang = 2 * math.pi * ((k - 1) % 10) / 10 + 0.3 * ((k - 1) // 10)
            base = [round(base[0] + r_ * math.cos(ang) / max(0.3, math.cos(math.radians(base[1]))), 3), round(base[1] + r_ * math.sin(ang), 3)]
        pos = base
    cname = "Hong Kong" if cn == "HK" else (cn or "")
    row = [pos[0], pos[1], title, int(yr) if yr else 0, cname, desc[:200], precise]
    if title in LINK: row.append(LINK[title])
    out.append(row)
have = {o[2] for o in out}; out += [b for b in BOOK if b[2] not in have]
n = len(out); post = sum(1 for o in out if o[3] >= 2000); und = sum(1 for o in out if not o[3])
print("english", n_en, "other-language additions", n_ol, "of which no English article", n_ol_only, "kept", n, "since 2000", post, "undated", und, "precise", sum(o[6] for o in out), "dropped", drop, "countries", len({o[4] for o in out if o[4]}), "place from", how, "kept non-English only", sum(1 for o in out if len(o) > 7 and o[7][0] != "book"))
json.dump({"cases": out, "n_articles": n_en + n_ol, "n_en": n_en, "n_ol": n_ol, "n_ol_only": n_ol_only, "dropped": drop, "how": how, "nread": nread, "nplread": how.get("read", 0), "nbook": sum(1 for o in out if len(o) > 7 and o[7][0] == "book")}, open(HERE + "data/cases.json", "w"), ensure_ascii=False, separators=(",", ":"))
