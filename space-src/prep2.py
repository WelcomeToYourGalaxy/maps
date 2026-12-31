# -*- coding: utf-8 -*-
"""Collects the space-sector organisations and sites held by Wikidata into data/entities.json.

Wikidata's own data is published under the Creative Commons CC0 public domain dedication, so it can be
reused with attribution to the project. The query service is at https://query.wikidata.org/sparql.

An entry is collected if Wikidata records the organisation as any of the following, and gives coordinates
either for the organisation itself or for its headquarters:
  - a space agency (Q17505024), including subclasses
  - a launch service provider (Q11753232)
  - a space company (Q124972530)
  - an organisation whose industry (P452) is the space industry (Q2729047)
  - the operator (P137) of at least one artificial satellite (Q26540)
  - a maker whose products (P1056) include a launch vehicle (Q40218)
  - an aerospace manufacturer (Q936518) whose industry is the space industry
and, as a separate kind of point, every spaceport (Q194188).

Nothing that meets a rule is dropped. Run:  python3 prep2.py
"""
import json, os, re, sys, time, urllib.parse, urllib.request, collections

HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
UA = "wtyg-space-map/1.0 (static research map; https://github.com/WelcomeToYourGalaxy/maps)"
EP = "https://query.wikidata.org/sparql"


def q(sparql, tries=5):
    for i in range(tries):
        req = urllib.request.Request(EP + "?" + urllib.parse.urlencode({"query": sparql}),
                                     headers={"Accept": "application/sparql-results+json", "User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                return json.loads(r.read().decode())["results"]["bindings"]
        except Exception as e:
            sys.stderr.write("  retry %d: %s\n" % (i, str(e)[:150]))
            time.sleep(8 * (i + 1))
    raise SystemExit("query failed")


V = lambda b, k, d=None: b[k]["value"] if k in b else d

# ---- pass 1: which organisations meet each rule (cheap queries, ids only)
# (key for this map, shown in the key, the WHERE clause that defines membership)
RULES = [
 ("agency", "Space agencies and government bodies", "?o wdt:P31/wdt:P279* wd:Q17505024 ."),
 ("launch", "Launch service providers", "?o wdt:P31/wdt:P279* wd:Q11753232 ."),
 ("spaceco", "Space companies", "?o wdt:P31/wdt:P279* wd:Q124972530 ."),
 ("industry", "Firms whose industry is the space industry", "?o wdt:P452/wdt:P279* wd:Q2729047 ."),
 ("maker", "Makers of launch vehicles", "?o wdt:P1056/wdt:P279* wd:Q40218 ."),
 ("aero", "Aerospace manufacturers in the space industry", "?o wdt:P31/wdt:P279* wd:Q936518 . ?o wdt:P452/wdt:P279* wd:Q2729047 ."),
 ("operator", "Operators of satellites", "?s wdt:P31/wdt:P279* wd:Q26540 . ?s wdt:P137 ?o ."),
 ("port", "Spaceports and launch sites", "?o wdt:P31/wdt:P279* wd:Q194188 ."),
]
# the kind a point is given on the map, in order of precedence
ORDER = ["port", "agency", "launch", "maker", "spaceco", "aero", "industry", "operator"]

hits = collections.defaultdict(set)
for key, label, where in RULES:
    r = q("SELECT DISTINCT ?o WHERE { %s { ?o wdt:P625 ?x } UNION { ?o wdt:P159/wdt:P625 ?x } }" % where)
    for b in r:
        hits[V(b, "o").rsplit("/", 1)[-1]].add(key)
    print("%-9s %-46s %4d with coordinates" % (key, label, len(r)))
    time.sleep(2)
ids = sorted(hits, key=lambda z: int(z[1:]))
print("\n%d organisations meet at least one rule" % len(ids))

# ---- pass 2: the fields, fetched in batches
FIELDS = """SELECT ?o ?oLabel ?oDesc ?lon ?lat ?hqLabel ?cLabel ?site ?inc ?emp WHERE {
  VALUES ?o { %s }
  { ?o p:P625/psv:P625 ?cv . ?cv wikibase:geoLongitude ?lon ; wikibase:geoLatitude ?lat . }
  UNION
  { FILTER NOT EXISTS { ?o wdt:P625 ?any }
    ?o wdt:P159 ?hq . ?hq p:P625/psv:P625 ?cv . ?cv wikibase:geoLongitude ?lon ; wikibase:geoLatitude ?lat .
    OPTIONAL { ?hq rdfs:label ?hqLabel FILTER(lang(?hqLabel)="en") } }
  OPTIONAL { ?o wdt:P17 ?c . ?c rdfs:label ?cLabel FILTER(lang(?cLabel)="en") }
  OPTIONAL { ?o wdt:P856 ?site }
  OPTIONAL { ?o wdt:P571 ?inc }
  OPTIONAL { ?o wdt:P1128 ?emp }
  OPTIONAL { ?o rdfs:label ?oLabel FILTER(lang(?oLabel)="en") }
  OPTIONAL { ?o schema:description ?oDesc FILTER(lang(?oDesc)="en") }
}"""
rows = {}
B = 120
for i in range(0, len(ids), B):
    chunk = ids[i:i + B]
    for b in q(FIELDS % " ".join("wd:" + x for x in chunk)):
        qid = V(b, "o").rsplit("/", 1)[-1]
        if qid not in rows:
            rows[qid] = b
    print("  fields %d/%d" % (min(i + B, len(ids)), len(ids)))
    time.sleep(2)

out = []
for qid, b in rows.items():
    name = V(b, "oLabel")
    if not name or re.fullmatch(r"Q\d+", name):
        continue  # no English label: nothing to show the reader
    ks = hits[qid]
    kind = next(k for k in ORDER if k in ks)
    inc = V(b, "inc", "")[:4]
    out.append({"q": qid, "n": name, "k": kind, "ks": sorted(ks), "lng": round(float(V(b, "lon")), 5), "lat": round(float(V(b, "lat")), 5),
                "c": V(b, "cLabel", ""), "hq": V(b, "hqLabel", ""), "d": (V(b, "oDesc", "") or "")[:220], "u": V(b, "site", ""),
                "y": int(inc) if inc.isdigit() else None, "e": int(float(V(b, "emp"))) if V(b, "emp") else None})
out.sort(key=lambda z: (z["k"], z["n"]))
by_kind = collections.Counter(o["k"] for o in out)
by_cty = collections.Counter(o["c"] for o in out)
print("\nentries", len(out), "with a country", sum(1 for o in out if o["c"]), "with a website", sum(1 for o in out if o["u"]))
print("by kind", dict(by_kind))
print("top countries", by_cty.most_common(12))
json.dump({"asof": time.strftime("%Y-%m-%d"), "kinds": [[k, l] for k, l, _ in RULES], "rows": out},
          open(HERE + "data/entities.json", "w"), ensure_ascii=False, separators=(",", ":"))
print("wrote data/entities.json", os.path.getsize(HERE + "data/entities.json"), "bytes")
