#!/usr/bin/env python3
"""Fetch Surveillance Watch's published data and write surveillance_watch.json.gz for build.py.

    python3 watched-ground-src/fetch_surveillance_watch.py [GEO_DIR]

Source: the documented public API at https://www.surveillancewatch.io/docs
(/api/v1/entities and /api/v1/funders). Every entity and funder the API returns is kept.
Their written descriptions are not copied into the page; they are read here only to find a
headquarters town when the description names one.

Placing. Surveillance Watch gives a headquarters country for nearly every entry and a town for few.
  0 town     the town Surveillance Watch gives, or the town its description says the organisation is
             headquartered or based in (looked up in GeoNames, same country only)
  1 capital  only the country is given: placed at the national capital
  2 country  only the country is given and no capital is in the table: Surveillance Watch's own point
  3 none     no headquarters given: listed, not drawn

GEO_DIR needs GeoNames cities15000.zip and countryInfo.txt (download.geonames.org/export/dump/).
Pass --cache DIR to read api_entities.json / api_funders.json from disk instead of the network.
"""
import collections, datetime, gzip, json, pathlib, re, sys, urllib.request, zipfile

HERE = pathlib.Path(__file__).resolve().parent
API = "https://www.surveillancewatch.io/api/v1/"
UA = "watched-ground-map (welcometoyourgalaxy.github.io/maps)"
ALIAS = {"United States": "US", "United Kingdom": "GB", "Russia": "RU", "South Korea": "KR", "North Korea": "KP",
         "Czech Republic": "CZ", "Palestine": "PS", "Vietnam": "VN", "Iran": "IR", "Syria": "SY", "Netherlands": "NL",
         "Macedonia": "MK", "Virgin Islands, British": "VG", "Moldova": "MD", "Tanzania": "TZ", "Laos": "LA",
         "Bolivia": "BO", "Venezuela": "VE", "Brunei": "BN", "Ivory Coast": "CI", "Cote d'Ivoire": "CI",
         "Democratic Republic of the Congo": "CD", "Republic of the Congo": "CG", "Macau": "MO", "Hong Kong": "HK",
         "Taiwan": "TW", "Turkey": "TR", "Türkiye": "TR", "Swaziland": "SZ", "Cape Verde": "CV", "Burma": "MM", "Myanmar": "MM"}
PAT = re.compile(r"(?:headquartered|based|headquarters(?: is| are)?(?: located)?) (?:in|at) "
                 r"((?:[A-Z][\w.'’-]+)(?: (?:de |del |am |el |al-)?[A-Z][\w.'’-]+){0,3})")


def get(name, cache):
    if cache:
        return json.loads((pathlib.Path(cache) / ("api_%s.json" % name)).read_text(encoding="utf8"))["items"]
    req = urllib.request.Request(API + name, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=180) as r:
        return json.loads(r.read().decode("utf8"))["items"]


def text(d):
    out = []

    def walk(n):
        if isinstance(n, dict):
            if n.get("type") == "text":
                out.append(n.get("text", ""))
            for c in n.get("children") or []:
                walk(c)
            if n.get("type") in ("paragraph", "heading", "listitem"):
                out.append("\n")
    if isinstance(d, dict):
        walk(d.get("root", {}))
    return "".join(out)


def main():
    args = sys.argv[1:]
    cache = None
    if "--cache" in args:
        i = args.index("--cache"); cache = args[i + 1]; del args[i:i + 2]
    geo = pathlib.Path(args[0]) if args else HERE
    name2cc = dict(ALIAS)
    for line in (geo / "countryInfo.txt").read_text(encoding="utf8").splitlines():
        if line.startswith("#"):
            continue
        p = line.split("\t")
        name2cc.setdefault(p[4], p[0])
    rows = [l.split("\t") for l in zipfile.ZipFile(geo / "cities15000.zip").read("cities15000.txt").decode("utf8").splitlines()]
    by = collections.defaultdict(list); caps = {}
    for r in rows:
        rec = (int(r[14] or 0), float(r[4]), float(r[5]), r[1])
        for nm in {r[1], r[2]}:
            by[(r[8], nm.lower())].append(rec)
        if r[7] == "PPLC":
            caps[r[8]] = rec
    caps.setdefault("IL", max(by[("IL", "jerusalem")]))  # GeoNames tags it PPLC; kept explicit in case that changes

    ents = get("entities", cache); funders = get("funders", cache)
    countries = []; cidx = {}; types = []; tidx = {}

    def ci(name):
        if name not in cidx:
            cidx[name] = len(countries); countries.append(name)
        return cidx[name]

    stats = collections.Counter()

    def place(x):
        hq = x.get("headquarters") or {}
        cname = hq.get("name") if isinstance(hq, dict) else None
        if not cname:
            stats["none"] += 1
            return None, None, None, 3, ""
        cc = name2cc.get(cname)
        city = x.get("headquartersCity")
        if isinstance(city, dict) and city.get("name") and cc:
            # Surveillance Watch's own city points are rounded or sometimes wrong; use GeoNames for the same name
            k = (cc, city["name"].lower())
            if k in by:
                g = max(by[k]); stats["town"] += 1
                return cname, g[1], g[2], 0, g[3]
        if cc:
            for m in PAT.finditer(text(x.get("description"))[:1500]):
                words = m.group(1).split()
                for n in range(len(words), 0, -1):
                    k = (cc, " ".join(words[:n]).lower().rstrip(".,"))
                    if k in by:
                        g = max(by[k]); stats["town"] += 1
                        return cname, g[1], g[2], 0, g[3]
            if cc in caps:
                g = caps[cc]; stats["capital"] += 1
                return cname, g[1], g[2], 1, g[3]
        if isinstance(hq.get("latitude"), (int, float)) and isinstance(hq.get("longitude"), (int, float)):
            stats["country"] += 1
            return cname, hq["latitude"], hq["longitude"], 2, ""
        stats["none"] += 1
        return cname, None, None, 3, ""

    fslug = {}; fout = []
    for f in sorted(funders, key=lambda f: f["name"].lower()):
        cname, la, lo, prec, town = place(f)
        fslug[f["slug"]] = len(fout)
        fout.append([f["slug"], f["name"], ci(cname) if cname else -1, None if la is None else round(la, 4), None if lo is None else round(lo, 4), prec, town])
    eout = []
    for e in sorted(ents, key=lambda e: e["name"].lower()):
        cname, la, lo, prec, town = place(e)
        ty = []
        for t in e.get("types") or []:
            if t["name"] not in tidx:
                tidx[t["name"]] = len(types); types.append(t["name"])
            ty.append(tidx[t["name"]])
        prov = sorted({ci(c["name"]) for c in e.get("providingTo") or [] if isinstance(c, dict) and c.get("name")})
        targ = sorted({ci(c["name"]) for c in e.get("surveilling") or [] if isinstance(c, dict) and c.get("name")})
        fu = sorted({fslug[f["slug"]] for f in e.get("funders") or [] if isinstance(f, dict) and f.get("slug") in fslug})
        srcs = [[(s.get("title") or "").strip(), s["url"]] for s in (e.get("sources") or []) + (e.get("otherData") or []) if isinstance(s, dict) and str(s.get("url", "")).startswith("http")]
        aff = [a.get("label") for a in e.get("affiliationsList") or [] if isinstance(a, dict) and a.get("label")]
        if not aff and e.get("affiliations"):
            aff = [a.strip() for a in str(e["affiliations"]).split(",") if a.strip()]
        mk = ["%s: %s" % ((m.get("market") or {}).get("abbreviation") or (m.get("market") or {}).get("name") or "", m.get("ticker") or "") for m in e.get("marketInfo") or [] if isinstance(m, dict)]
        harm = e.get("harmIndex")
        eout.append([e["slug"], e["name"], e.get("alsoKnownAs") or "", ci(cname) if cname else -1,
                     None if la is None else round(la, 4), None if lo is None else round(lo, 4), prec, town,
                     ty, prov, targ, fu, int(harm) if str(harm or "").isdigit() else 0, srcs, aff,
                     e.get("subsidiaries") or "", mk, (e.get("updatedAt") or "")[:10]])
    out = {"fetched": datetime.date.today().isoformat(), "countries": countries, "types": types, "ents": eout, "funders": fout}
    raw = json.dumps(out, ensure_ascii=False, separators=(",", ":")).encode("utf8")
    (HERE / "surveillance_watch.json.gz").write_bytes(gzip.compress(raw, 9, mtime=0))
    print("entities", len(eout), "| funders", len(fout), "| placing", dict(stats), "| sources", sum(len(e[13]) for e in eout),
          "| %.0f KB gz" % ((HERE / "surveillance_watch.json.gz").stat().st_size / 1e3))


if __name__ == "__main__":
    main()
