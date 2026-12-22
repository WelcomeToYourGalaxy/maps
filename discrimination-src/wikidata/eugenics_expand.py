"""Widen the Discrimination Map's eugenics layer (December 2026).
The first build took only Wikidata items whose ideology (P1142) is eugenics: one item.
This adds every non-person Wikidata item that is an organisation, institute, office, court, law,
programme or national eugenics/sterilisation programme and that Wikidata either
 (A) links to eugenics (Q170480) or compulsory sterilization (Q706716), or to a subclass/instance of them,
     through field of work, ideology, use, instance/subclass, main subject, interested in or part of; or
 (B) names as eugenic in its label or description (found by searching Wikidata for eugenics terms).
Books, films, articles, fiction, archive collections, parliamentary questions, objects and bare concepts are left out:
they are not organisations or programmes. People are left out as in every culprit layer.
Usage: python3 eugenics_expand.py <repo>"""
import json, sys, os, gzip, math, subprocess
from collections import defaultdict
from shapely.geometry import Polygon, MultiPolygon, Point

LINKED = "Q10649808 Q16564983 Q19979060 Q106784700 Q115603061 Q19878453 Q30314155 Q5157251 Q7093686 Q10706877 Q835711 Q65083003 Q97170499 Q104901889 Q136764839 Q139683774 Q131801883 Q123690018 Q574173 Q1032395 Q650429 Q24963267 Q16519498 Q22082721 Q5408225 Q1102213 Q701673 Q188005 Q422332 Q5519377 Q16251731 Q2891943 Q136763254 Q131390024 Q7196688 Q16251727 Q106235470 Q115819417 Q133283557 Q4400997 Q187955 Q12284867 Q85795519 Q114952774 Q154494 Q116521432 Q65248925 Q65064407 Q23021792".split()
NAMED = "Q108557830 Q1140579 Q5408221 Q881143 Q1518946 Q123689025 Q123689768 Q123689950 Q123690067 Q124459257 Q126372339 Q30314032 Q123882414 Q97446537 Q7279568 Q119996994 Q3825189 Q876504 Q4743703 Q120199420".split()
# Country names Wikidata uses for historical states, mapped to today's outline
HIST = {"Nazi Germany": "DE", "German Reich": "DE", "Germany": "DE", "Weimar Republic": "DE", "Kingdom of Denmark": "DK", "Soviet Union": "RU",
        "Francoist Spain": "ES", "Kingdom of Italy": "IT", "England and Wales": "GB"}
# Wikidata gives no place or country for these; their own title names one
TITLE_COUNTRY = {"Q10649808": "SE", "Q97446537": "FR", "Q123882414": "US", "Q24963267": "US", "Q126372339": "US", "Q4400997": "RU"}
# Wikidata has no English label: the meaning of its label in the language it has
GLOSS = {"Q131390024": "Bureau of Eugenics, a division of the Soviet Academy of Sciences' KEPS commission (Wikidata's Russian label)",
         "Q123690018": "the Danish Mental Deficiency Act of 1934 (Wikidata's Danish label)",
         "Q131801883": "racial hygiene and eugenics in Finland (Wikidata's Swedish label)"}
NAMES = {"GL": "Greenland", "HU": "Hungary", "SE": "Sweden", "FR": "France", "US": "United States", "DE": "Germany", "DK": "Denmark", "RU": "Russia", "ES": "Spain", "GB": "United Kingdom", "IT": "Italy"}
UA = "WTYG-maps/1.0 (github.com/WelcomeToYourGalaxy)"

def sparql(q):
    r = subprocess.run(["curl", "-s", "-m", "120", "-X", "POST", "https://query.wikidata.org/sparql", "--data-urlencode", "query=" + q,
                        "-H", "Accept: application/sparql-results+json", "-A", UA], capture_output=True, text=True).stdout
    return json.loads(r)["results"]["bindings"]

def main(repo):
    ids = LINKED + NAMED
    vals = " ".join("wd:" + i for i in ids)
    q = f"""SELECT ?i ?label ?desc ?instLabel ?hqLabel ?hqc ?hqIso ?locLabel ?locc ?locIso ?ctyLabel ?ctyIso2 ?ctyc ?coord ?incep ?diss ?wp WHERE {{
 VALUES ?i {{ {vals} }}
 OPTIONAL {{ ?i rdfs:label ?label FILTER(lang(?label)="en") }}
 OPTIONAL {{ ?i schema:description ?desc FILTER(lang(?desc)="en") }}
 OPTIONAL {{ ?i wdt:P31 ?inst . ?inst rdfs:label ?instLabel FILTER(lang(?instLabel)="en") }}
 OPTIONAL {{ ?i wdt:P159 ?hq . ?hq rdfs:label ?hqLabel FILTER(lang(?hqLabel)="en") OPTIONAL {{ ?hq wdt:P625 ?hqc }} OPTIONAL {{ ?hq wdt:P297 ?hqIso }} }}
 OPTIONAL {{ ?i wdt:P131|wdt:P276|wdt:P740 ?loc . ?loc rdfs:label ?locLabel FILTER(lang(?locLabel)="en") OPTIONAL {{ ?loc wdt:P625 ?locc }} OPTIONAL {{ ?loc wdt:P297 ?locIso }} }}
 OPTIONAL {{ ?i wdt:P17|wdt:P1001|wdt:P495 ?cty . ?cty rdfs:label ?ctyLabel FILTER(lang(?ctyLabel)="en") OPTIONAL {{ ?cty wdt:P297 ?ctyIso2 }} OPTIONAL {{ ?cty wdt:P625 ?ctyc }} }}
 OPTIONAL {{ ?i wdt:P625 ?coord }}
 OPTIONAL {{ ?i wdt:P571|wdt:P580 ?incep }}
 OPTIONAL {{ ?i wdt:P576|wdt:P582 ?diss }}
 OPTIONAL {{ ?wp schema:about ?i ; schema:isPartOf <https://en.wikipedia.org/> }}
}}"""
    B = sparql(q)
    # labels in other languages for items with no English label
    q2 = f"""SELECT ?i ?l ?lang WHERE {{ VALUES ?i {{ {vals} }} ?i rdfs:label ?l BIND(lang(?l) AS ?lang) FILTER(?lang IN ("sv","da","de","ru","fi","fr","es")) }}"""
    alt = defaultdict(dict)
    for b in sparql(q2): alt[b["i"]["value"].rsplit("/", 1)[1]][b["lang"]["value"]] = b["l"]["value"]
    I = defaultdict(lambda: defaultdict(list))
    for b in B:
        i = b["i"]["value"].rsplit("/", 1)[1]
        for k, v in b.items():
            if v["value"] not in I[i][k]: I[i][k].append(v["value"])
    outl = json.load(gzip.open(os.path.join(repo, "country_outlines.json.gz")))
    iso2to3 = {}
    G = json.load(open(os.path.join(repo, "discrimination_data", "wikidata_culprit_groups.json")))
    for r in G["records"]:
        pass
    def pt(s):
        lon, lat = s.replace("Point(", "").rstrip(")").split()
        return float(lat), float(lon)
    def ylo(s): return s[:10] if s else None
    def shape(iso2):
        rings = outl.get(iso2)
        if not rings: return None
        polys = [Polygon(r) for r in rings if len(r) >= 4]
        return max(polys, key=lambda p: p.area) if polys else None
    recs, bycountry = [], defaultdict(list)
    for i in ids:
        x = I.get(i)
        if not x: print("missing", i); continue
        name = (x.get("label") or [None])[0] or next((alt[i][l] for l in ("sv", "da", "de", "ru", "fi", "fr", "es") if l in alt[i]), i)
        desc = (x.get("desc") or [""])[0] or GLOSS.get(i, "")
        ctys = [c for c in x.get("ctyLabel", []) if c]
        iso2 = None
        for c in ctys:
            if c in HIST: iso2 = HIST[c]; break
        if not iso2 and x.get("ctyIso2"): iso2 = x["ctyIso2"][0]
        if x.get("locIso"): x.pop("locc", None); iso2 = x["locIso"][0]
        if x.get("hqIso"): x.pop("hqc", None); iso2 = x["hqIso"][0]
        by_title = False
        if not iso2 and i in TITLE_COUNTRY: iso2 = TITLE_COUNTRY[i]; by_title = True
        r = {"id": i, "name": name, "description": desc, "kinds": x.get("instLabel", []), "cats": ["disability"],
             "why": ["Wikidata links it to eugenics or compulsory sterilisation"] if i in LINKED else ["its Wikidata name or description names it as eugenic"],
             "ideology": [], "country": " / ".join(ctys) or None, "inception": ylo((x.get("incep") or [None])[0]),
             "dissolved": ylo((x.get("diss") or [None])[0]), "wikipedia": (x.get("wp") or [None])[0],
             "source_url": "https://www.wikidata.org/wiki/" + i, "added": "December 2026 widening"}
        r["date"] = r["inception"]
        if x.get("coord"):
            r["lat"], r["lon"] = pt(x["coord"][0]); r["precision"] = "exact"; r["placed"] = "its own coordinates (Wikidata P625)"; r["area"] = None
        elif x.get("hqc"):
            r["lat"], r["lon"] = pt(x["hqc"][0]); r["precision"] = "town"; r["placed"] = "headquarters (Wikidata P159)"; r["area"] = x["hqLabel"][0]
        elif x.get("locc"):
            r["lat"], r["lon"] = pt(x["locc"][0]); r["precision"] = "town"; r["placed"] = "the place Wikidata says it is located in or was founded in"; r["area"] = x["locLabel"][0]
        elif iso2 and shape(iso2):
            r["precision"] = "country"; r["placed"] = "country only"; r["spread_in"] = NAMES.get(iso2) or (ctys[0] if ctys else iso2);
            if by_title: r["placed"] = "the country its title names (Wikidata gives no place or country)"; r["spread_why"] = "its title names only a country"
            else: r["spread_why"] = "Wikidata gives only its country"
            r["country"] = r["country"] or r["spread_in"]; r["spread_src"] = "country outline"
            bycountry[iso2].append(r)
        else:
            r["precision"] = None; r["placed"] = "not placed: Wikidata gives no place or country"
        recs.append(r)
    # several items in one country: spread evenly inside its outline
    for iso2, rs in bycountry.items():
        poly = shape(iso2); c = poly.representative_point()
        minx, miny, maxx, maxy = poly.bounds; rad = min(maxx - minx, maxy - miny) * 0.18
        k = 0; n = 0
        while n < len(rs) and k < 2000:
            a = k * 2.39996; d = rad * math.sqrt((k + 0.5) / max(len(rs), 1)) if len(rs) > 1 else 0
            p = Point(c.x + d * math.cos(a), c.y + d * math.sin(a)); k += 1
            if poly.contains(p): rs[n]["lat"], rs[n]["lon"] = round(p.y, 5), round(p.x, 5); n += 1
        for r in rs[n:]: r["lat"], r["lon"] = round(c.y, 5), round(c.x, 5)
    old = {r["id"] for r in G["records"]}
    new = [r for r in recs if r["id"] not in old]
    for r in G["records"]:
        if r["id"] in {x["id"] for x in recs}: r["cats"] = sorted(set(r["cats"]) | {"disability"})
    G["records"] += new
    G["_meta"].setdefault("not_placed", [])
    G["_meta"]["eugenics_not_placed"] = [r["name"] for r in new if r.get("lat") is None]
    G["_meta"]["eugenics_widening_2026_12"] = __doc__.strip().split("\nUsage")[0]
    json.dump(G, open(os.path.join(repo, "discrimination_data", "wikidata_culprit_groups.json"), "w"), ensure_ascii=False)
    print("added", len(new), "placed", sum(1 for r in new if r.get("lat") is not None))
    for r in new: print(r["id"], r["name"], "|", r["precision"], r.get("area") or r.get("spread_in") or "", "|", r["inception"])

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
