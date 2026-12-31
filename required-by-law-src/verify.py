# -*- coding: utf-8 -*-
"""Checks every menu entry: the Wikipedia article exists (through Wikidata's link to it, or the page's own text), the place has
coordinates in Wikidata, and for United States Supreme Court rulings the year, citation and the judges in the majority are read
from the article's information box. Writes data/wiki.json."""
import json, re, sys, os, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"; sys.path.insert(0, HERE)
import wp, menu, inst_a, inst_b, inst_c, inst_d, inst_e
M = menu.M
arts = sorted({m["wp"] for m in M if m["wp"]}); import places as PLC
places = sorted({m["wpp"] for m in M if m["wpp"]} | {p[0] for p in PLC.P if isinstance(p[0], str)})
def sparql(q):
    return json.loads(wp.get("https://query.wikidata.org/sparql?format=json&query=" + urllib.parse.quote(q), wait=2.0))["results"]["bindings"]
def raw(title, section=None):
    u = "https://en.wikipedia.org/w/index.php?action=raw&title=" + urllib.parse.quote(title.replace(" ", "_")) + ("&section=%d" % section if section is not None else "")
    try: return wp.get(u, wait=3.0, tries=3)
    except IOError: return None
def resolve(title):
    """follow one redirect; returns (final title, text of the lead section) or (None, None)"""
    t = raw(title, 0)
    if t is None: return None, None
    m = re.match(r"\s*#REDIRECT\s*\[\[([^\]#|]+)", t, flags=re.I)
    if m: title = m.group(1).strip(); t = raw(title, 0)
    return title, t
found = {}
allt = sorted(set(arts) | set(places))
for i in range(0, len(allt), 40):
    ch = allt[i:i + 40]
    vals = " ".join('"%s"@en' % t.replace("\\", "\\\\").replace('"', '\\"') for t in ch)
    for b in sparql("SELECT ?t ?i ?c ?d WHERE { VALUES ?t {%s} ?a schema:about ?i; schema:isPartOf <https://en.wikipedia.org/>; schema:name ?t. OPTIONAL { ?i wdt:P625 ?c } OPTIONAL { ?i schema:description ?d FILTER(LANG(?d) = 'en') } }" % vals):
        t = b["t"]["value"]; f = found.setdefault(t, {"q": b["i"]["value"].rsplit("/", 1)[1], "d": b.get("d", {}).get("value", ""), "c": None})
        if "c" in b and not f["c"]:
            m = re.match(r"Point\(([-\d.]+) ([-\d.]+)\)", b["c"]["value"]); f["c"] = [round(float(m.group(1)), 4), round(float(m.group(2)), 4)]
out = {"art": {}, "place": {}, "sc": {}}
for a in arts: out["art"][a] = {"title": a, "d": found[a]["d"]} if a in found else None
for p in places: out["place"][p] = found.get(p, {}).get("c")
# United States Supreme Court rulings since 1955: the vote of each justice, from the Oyez API (term/docket)
OYEZ = {"Harlow v. Fitzgerald (qualified immunity)": "1981/80-945", "Bennis v. Michigan": "1995/94-8729", "Circuit City Stores v. Adams": "2000/99-1379", "J.E.M. Ag Supply v. Pioneer Hi-Bred": "2001/99-1996",
        "Hoffman Plastic Compounds v. NLRB": "2001/00-1595", "Kelo v. City of New London": "2004/04-108", "City of Sherrill v. Oneida Indian Nation": "2004/03-855", "Riegel v. Medtronic": "2007/06-179",
        "Exxon Shipping Co. v. Baker": "2007/07-219", "Citizens United v. FEC": "2008/08-205", "AT&T Mobility v. Concepcion": "2010/09-893", "PLIVA v. Mensing": "2010/09-993", "Bowman v. Monsanto Co.": "2012/11-796",
        "Epic Systems Corp. v. Lewis": "2017/16-285", "Nestlé USA v. Doe": "2020/19-416", "Snyder v. United States": "2023/23-108"}
for m in M:
    if not m["sc"] or m["n"] not in OYEZ: continue
    d = json.loads(wp.get("https://api.oyez.org/cases/" + OYEZ[m["n"]], wait=1.5))
    dec = (d.get("decisions") or [{}])[0]; votes = dec.get("votes") or []
    maj = [v["member"]["name"] for v in votes if v.get("vote") == "majority"]; mino = [v["member"]["name"] for v in votes if v.get("vote") == "minority"]
    wrote = [v["member"]["name"] for v in votes if v.get("vote") == "majority" and (v.get("opinion_type") == "majority")]
    out["sc"][m["n"]] = {"name": d.get("name"), "cite": (d.get("citation") or {}), "maj": maj, "min": mino, "wrote": wrote, "mv": dec.get("majority_vote"), "nv": dec.get("minority_vote"), "href": "https://www.oyez.org/cases/" + OYEZ[m["n"]]}
json.dump(out, open(HERE + "data/wiki.json", "w"), ensure_ascii=False, indent=1)
print("articles", len(arts), "no Wikidata link under this title:", [a for a, v in out["art"].items() if not v])
print("places", len(places), "no coordinates:", [p for p, v in out["place"].items() if not v])
for n, d in out["sc"].items(): print(n, "|", d["name"], (d["cite"].get("volume"), d["cite"].get("page"), d["cite"].get("year")), d["mv"], d["nv"], "wrote", d["wrote"], "maj", d["maj"])
