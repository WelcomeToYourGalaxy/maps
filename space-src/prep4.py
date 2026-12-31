# -*- coding: utf-8 -*-
"""Downloads every upcoming launch from Launch Library 2 (The Space Devs, https://thespacedevs.com/llapi, free, 15 calls an hour)
and writes data/launches.json. Run:  python3 prep4.py [folder already holding ll0.json, ll1.json ...]"""
import json, os, re, sys, urllib.request, datetime
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
import headliners as HL
SRC = "https://ll.thespacedevs.com/2.3.0/launches/upcoming/?limit=100&mode=normal"
UA = "wtyg-space-map/1.0 (static research map; https://github.com/WelcomeToYourGalaxy/maps)"
L = []
if len(sys.argv) > 1:
    i = 0
    while os.path.exists(os.path.join(sys.argv[1], "ll%d.json" % i)): L += json.load(open(os.path.join(sys.argv[1], "ll%d.json" % i)))["results"]; i += 1
else:
    u = SRC
    while u: d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=120)); L += d["results"]; u = d["next"]
assert len({l["id"] for l in L}) == len(L)
TYPES, PROV, LOC, rows, hit = [], [], {}, [], set()
def ix(a, v):
    if v not in a: a.append(v)
    return a.index(v)
for l in L:
    rocket, name = [x.strip() for x in l["name"].split(" | ", 1)]
    lo = l["pad"]["location"]; LOC[lo["id"]] = lo["name"]
    note = link = ""
    for k, (pat, nt, lk) in enumerate(HL.H):
        if re.search(pat, l["name"]): note, link = nt, lk; hit.add(k); break
    rows.append({"id": l["id"], "n": name, "r": rocket, "t": l["net"][:16], "p": (l["net_precision"] or {}).get("name", ""), "ty": ix(TYPES, (l["mission"] or {}).get("type") or "Not stated"),
                 "pr": ix(PROV, l["launch_service_provider"]["name"]), "lo": lo["id"], **({"h": note} if note else {}), **({"u": link} if link else {})})
miss = [HL.H[k][0] for k in range(len(HL.H)) if k not in hit]
print("patterns that matched nothing:", miss)
for (n, r, t, p, lo, note, link, prov) in HL.X:
    rows.append({"id": "x-" + re.sub(r"\W+", "-", n.lower()), "n": n, "r": r, "t": t + "T00:00", "p": p, "ty": ix(TYPES, "Planetary Science" if n != "Xihe-2" else "Heliophysics"), "pr": ix(PROV, prov), "lo": lo, "h": note, "u": link, "x": 1})
rows.sort(key=lambda r: r["t"])
now = os.path.getmtime(os.path.join(sys.argv[1], "ll0.json")) if len(sys.argv) > 1 else datetime.datetime.now().timestamp()
out = {"asof": datetime.datetime.fromtimestamp(now, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "types": TYPES, "prov": PROV, "loc": LOC, "rows": rows}
json.dump(out, open(HERE + "data/launches.json", "w"), ensure_ascii=False, separators=(",", ":"))
print(len(L), "from the library,", len(rows), "in all,", sum("h" in r for r in rows), "highlighted, as of", out["asof"])
