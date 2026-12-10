#!/usr/bin/env python3
"""Which months of the year each food is there to be gathered.

    python3 eating-src/seasons/make_seasons.py slavery_pain_death_free_eating.html

Reads the foods off the page and asks, one name at a time:
  fruits, pods, pulps      iNaturalist observations marked "fruits or seeds", by month
  flowers, pollen, nectar  iNaturalist observations marked "flowers", by month
  mushrooms                GBIF records by month (a record of a mushroom is a record of it fruiting)
Only the half of the world (north or south of the equator) where the food has more map squares is asked
about, so that opposite seasons do not blur into "all year". Writes seasons.json:
  {name: [n, [12 monthly counts], "N" or "S", "fr" | "fl" | "mu"]}
Safe to stop and run again: names already in seasons.json are skipped (pass --redo NAME to ask again).
Run it again after new foods are added to the page; until then a new food just shows "season not known".
"""
import json, os, re, sys, time, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "seasons.json")
B64 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"
B64I = {c: i for i, c in enumerate(B64)}


def dcells(s):
    out, prev, d, sh = [], -1, 0, 0
    for ch in s:
        x = B64I[ch]; d |= (x & 31) << sh
        if x & 32: sh += 5
        else: prev += d + 1; out.append(prev); d = 0; sh = 0
    return out


def name_of(s):
    m = re.match(r"^([A-Z][a-z-]+)\s+(?:[x×]\s*)?([a-z][a-z-]+)", s or "")
    if m and m.group(2) not in ("sp", "spp", "var", "subsp"): return m.group(1) + " " + m.group(2)
    m = re.match(r"^([A-Z][a-z-]{2,})\s+spp?\.?$", s or "")
    return m.group(1) if m else ""


def get(url, tries=5):
    for t in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "welcometoyourgalaxy-eating-page/1.0"})
            with urllib.request.urlopen(req, timeout=40) as r: return json.load(r)
        except Exception as e:
            code = getattr(e, "code", 0)
            if code in (404, 422): return {}
            time.sleep(8 * (t + 1) if code == 429 else 3 * (t + 1))
    return None


def main():
    html = open(sys.argv[1], encoding="utf8").read()
    line = next(l for l in html.split("\n") if l.startswith("const DATA = "))
    data = json.loads(line[len("const DATA = "):].rstrip().rstrip(";"))
    want = {}
    for r in data:
        kind = "fr" if r[2] in "ABCDEFG" else "fl" if r[2] in "HIJ" else "mu" if r[2] == "K" else ""
        nm = name_of(r[1])
        if not kind or not nm: continue
        w = want.setdefault((nm, kind), {"n": 0, "s": 0, "keys": set()})
        for k in dcells(r[19] or ""):
            if (k >> 8) < 128: w["n"] += 1
            else: w["s"] += 1
        w["keys"].update(k for k in (r[16] or "").split(",") if k)
    done = json.load(open(OUT)) if os.path.exists(OUT) else {}
    todo = [(k, v) for k, v in sorted(want.items()) if k[0] + "|" + k[1] not in done]
    print(len(want), "names,", len(todo), "to ask", flush=True)
    import threading
    from concurrent.futures import ThreadPoolExecutor
    lock, gate, nxt, count = threading.Lock(), threading.Lock(), [0.0], [0]

    def one(item):
        (nm, kind), w = item
        hemi = "S" if w["s"] > w["n"] else "N"
        lat = (-90, 0) if hemi == "S" else (0, 90)
        c = [0] * 12
        if kind == "mu":
            if w["keys"]:
                u = "https://api.gbif.org/v1/occurrence/search?limit=0&facet=month&facetLimit=12&decimalLatitude=%d,%d&" % lat + "&".join("taxonKey=" + k for k in sorted(w["keys"]))
                j = get(u)
                if j is None: return
                for f in j.get("facets", []):
                    for x in f["counts"]: c[int(x["name"]) - 1] = x["count"]
        else:
            with gate:  # iNaturalist asks for about one request a second
                wait = nxt[0] - time.time()
                if wait > 0: time.sleep(wait)
                nxt[0] = time.time() + 0.7
            u = "https://api.inaturalist.org/v1/observations/histogram?" + urllib.parse.urlencode({"taxon_name": nm, "iconic_taxa": "Plantae", "term_id": 12, "term_value_id": 14 if kind == "fr" else 13,
                "interval": "month_of_year", "swlat": lat[0], "nelat": lat[1], "swlng": -180, "nelng": 180})
            j = get(u)
            if j is None: return
            m = j.get("results", {}).get("month_of_year", {})
            c = [int(m.get(str(k), 0)) for k in range(1, 13)]
        with lock:
            done[nm + "|" + kind] = [sum(c), c, hemi, kind]; count[0] += 1
            if count[0] % 100 == 0:
                json.dump(done, open(OUT, "w"), separators=(",", ":")); print(count[0], "of", len(todo), flush=True)

    with ThreadPoolExecutor(6) as ex:
        list(ex.map(one, todo))
    json.dump(done, open(OUT, "w"), separators=(",", ":"), sort_keys=True)
    print("done", len(done))


if __name__ == "__main__":
    main()
