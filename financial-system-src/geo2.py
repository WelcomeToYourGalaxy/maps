import json, os, ssl, sys, time, math, urllib.request, urllib.parse
sys.path.insert(0, ".")
import orgs, addr
from geo import city_ll, km
ctx = ssl.create_default_context(cafile=os.path.expanduser('~/.ccr/ca-bundle.crt'))
UA = {"User-Agent": "wtyg-maps/1.0 (financial system story map; github.com/WelcomeToYourGalaxy)"}
G = json.load(open("data/geo.json"))
OUT = json.load(open("data/geo2.json")) if os.path.exists("data/geo2.json") else {}
for p in orgs.O:
    k = p["k"]
    if k in OUT or k not in addr.A: continue
    ref = tuple(p["ll"]) if p["ll"] else city_ll(p["city"].replace("New York City", "New York"), p["cc"])
    time.sleep(2.2)
    try:
        r = json.load(urllib.request.urlopen(urllib.request.Request("https://nominatim.openstreetmap.org/search?format=json&limit=3&countrycodes=" + p["cc"].lower() + "&q=" + urllib.parse.quote(addr.A[k]), headers=UA), timeout=60, context=ctx))
    except Exception as e:
        print(k, "ERR", e); continue
    r = [x for x in r if ref and km((float(x["lat"]), float(x["lon"])), ref) < 45]
    OUT[k] = {"ll": [float(r[0]["lat"]), float(r[0]["lon"])], "type": r[0].get("addresstype"), "name": r[0]["display_name"][:80]} if r else {"ll": None}
    print(k, OUT[k].get("type"), OUT[k].get("name", "NONE"), flush=True)
    json.dump(OUT, open("data/geo2.json", "w"), ensure_ascii=False, indent=0)
