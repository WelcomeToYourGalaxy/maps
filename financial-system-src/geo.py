# Finds address-level headquarters coordinates for the directory: Wikidata first, then OpenStreetMap's geocoder.
import json, os, ssl, sys, time, math, urllib.request, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import orgs, geonamescache
ctx = ssl.create_default_context(cafile=os.path.expanduser('~/.ccr/ca-bundle.crt'))
UA = {"User-Agent": "wtyg-maps/1.0 (financial system story map; github.com/WelcomeToYourGalaxy)"}
def get(u):
    for i in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60, context=ctx))
        except Exception as e: err = e; time.sleep(2)
    raise err
CACHE = "data/geo.json"; G = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
gc = geonamescache.GeonamesCache(); CITIES = gc.get_cities()
def city_ll(name, cc):
    best = None
    for c in CITIES.values():
        if c["countrycode"] != cc: continue
        if c["name"] == name or name in c.get("alternatenames", []):
            score = (c["name"] == name, c["population"])
            if best is None or score > best[0]: best = (score, c["latitude"], c["longitude"])
    return (best[1], best[2]) if best else None
def km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, [a[0], a[1], b[0], b[1]])
    return 6371 * 2 * math.asin(math.sqrt(math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2))
def wd_coord(v): return (v["latitude"], v["longitude"])
def nomi(q):
    time.sleep(1.1)
    return get("https://nominatim.openstreetmap.org/search?format=json&limit=5&addressdetails=0&q=" + urllib.parse.quote(q))
def _run():
    for p in orgs.O:
      k = p["k"]
      if k in G and G[k].get("done"): continue
      cc = p["cc"]; city = p["city"].split(",")[0].replace(" (La Défense)", "")
      ref = tuple(p["ll"]) if p["ll"] else city_ll(city, cc)
      if not ref: ref = city_ll(city.replace("New York City", "New York"), cc)
      out = {"ref": ref, "done": True}
      try:
          res = get("https://www.wikidata.org/w/api.php?action=wbsearchentities&format=json&language=en&type=item&limit=6&search=" + urllib.parse.quote(p["n"].split(" (")[0]))["search"]
          ids = [r["id"] for r in res]
          best = None
          if ids:
              ents = get("https://www.wikidata.org/w/api.php?action=wbgetentities&format=json&props=claims&ids=" + "|".join(ids))["entities"]
              for q in ids:
                  cl = ents[q].get("claims", {})
                  cands = []
                  for h in cl.get("P159", []):
                      for qq in h.get("qualifiers", {}).get("P625", []):
                          try: cands.append(("hq-coord", wd_coord(qq["datavalue"]["value"])))
                          except Exception: pass
                      for qq in h.get("qualifiers", {}).get("P6375", []):
                          try: cands.append(("hq-address", qq["datavalue"]["value"]["text"]))
                          except Exception: pass
                  for h in cl.get("P625", []):
                      try: cands.append(("item-coord", wd_coord(h["mainsnak"]["datavalue"]["value"])))
                      except Exception: pass
                  for h in cl.get("P6375", []):
                      try: cands.append(("item-address", h["mainsnak"]["datavalue"]["value"]["text"]))
                      except Exception: pass
                  if cands: best = (q, cands); break
          if best:
              out["qid"] = best[0]
              for kind, v in best[1]:
                  if kind.endswith("coord") and ref and km(v, ref) < 40 and km(v, ref) > 0.8:
                      out.update(ll=v, how="wikidata " + kind); break
                  if kind.endswith("address"):
                      r = nomi(v + ", " + p["city"])
                      r = [x for x in r if ref and km((float(x["lat"]), float(x["lon"])), ref) < 40]
                      if r: out.update(ll=(float(r[0]["lat"]), float(r[0]["lon"])), how="address " + v); break
          if "ll" not in out:
              r = nomi(p["n"].split(" (")[0] + ", " + city)
              r = [x for x in r if ref and km((float(x["lat"]), float(x["lon"])), ref) < 40 and x.get("addresstype") not in ("city", "town", "suburb", "state", "country", "county", "municipality")]
              if r: out.update(ll=(float(r[0]["lat"]), float(r[0]["lon"])), how="osm name " + r[0].get("display_name", "")[:90])
      except Exception as e:
          out["err"] = str(e)[:100]
      G[k] = out
      json.dump(G, open(CACHE, "w"), ensure_ascii=False, indent=0)
      print(k, out.get("how", "CITY ONLY"), out.get("err", ""), flush=True)

if __name__ == '__main__': _run()
