#!/usr/bin/env python3
"""Where the world's internet traffic physically passes: undersea cables and their landing points (TeleGeography's
Submarine Cable Map, CC BY-NC-SA) and internet exchange points and the buildings networks meet in (PeeringDB).

    python3 watched-ground-src/extra/wires.py [--cache DIR]

Writes ../../watched_ground_wires.json.gz:
  cables   [id, name, owners, ready-for-service text, year, planned 0/1, length, [landing point indexes], [[ [lon,lat],... ], ...]]
  landings [lon, lat, name, id, [cable indexes]]
  ix       [lon, lat, name, city, country, networks, buildings, id, placed: 1 at one of its buildings, 2 at the town centre (GeoNames), 0 not placed]
  fac      [lon, lat, name, city, country, networks, exchanges, operator, id]
Everything each source publishes is kept; an exchange is drawn at the first of its buildings that has coordinates, and
exchanges or buildings with no coordinates are counted in "notdrawn" and still listed (lon/lat null).
"""
import gzip, json, pathlib, sys, time, datetime, urllib.request

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
UA = {"User-Agent": "watched-ground/1.0 (research map; github.com/WelcomeToYourGalaxy/maps)"}
SCM = "https://www.submarinecablemap.com/api/v3/"
PDB = "https://www.peeringdb.com/api/"
CACHE = None

def get(url, tries=6):
    key = None
    if CACHE:
        key = CACHE / (url.replace("://", "_").replace("/", "_").replace("?", "_")[:180])
        if key.exists():
            return json.loads(key.read_text(encoding="utf8"))
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                j = json.loads(r.read().decode("utf8"))
            if key: key.write_text(json.dumps(j), encoding="utf8")
            time.sleep(0.4)
            return j
        except Exception as e:
            if i + 1 == tries: raise
            wait = 4 * (i + 1)
            if getattr(e, "code", 0) == 429:            # asked too fast: wait as long as the server says, at least a minute
                try: wait = max(60, int(e.headers.get("Retry-After") or 0))
                except Exception: wait = 60
            time.sleep(min(wait, 300))

def r3(x): return round(float(x), 3)

def cables():
    geo = get(SCM + "cable/cable-geo.json")["features"]
    lps = get(SCM + "landing-point/landing-point-geo.json")["features"]
    lidx, landings = {}, []
    for f in lps:
        p = f["properties"]; c = f["geometry"]["coordinates"]
        lidx[p["id"]] = len(landings)
        landings.append([round(c[0], 4), round(c[1], 4), p["name"], p["id"], []])
    lines = {}
    for f in geo:
        g = f["geometry"]; parts = g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]
        lines.setdefault(f["properties"]["id"], []).extend([[[r3(x), r3(y)] for x, y in part] for part in parts])
    out, failed = [], 0
    for n, c in enumerate(get(SCM + "cable/all.json")):
        try:
            d = get(SCM + "cable/%s.json" % c["id"])
        except Exception:
            d = {}; failed += 1
        li = []
        for lp in d.get("landing_points") or []:
            if lp["id"] in lidx:
                li.append(lidx[lp["id"]]); landings[lidx[lp["id"]]][4].append(len(out))
        out.append([c["id"], c["name"], d.get("owners") or "", d.get("rfs") or "", d.get("rfs_year"), 1 if d.get("is_planned") else 0,
                    d.get("length") or "", li, lines.get(c["id"], [])])
    for cid, ln in lines.items():           # a line on the map with no entry in the list is still kept
        if not any(o[0] == cid for o in out):
            out.append([cid, cid, "", "", None, 0, "", [], ln])
    return out, landings, failed

def towns():
    """GeoNames towns of 15,000 people or more (CC BY 4.0): (lower-case name or alternate name, country code) -> (lon, lat), biggest town wins."""
    import io, zipfile, unicodedata
    f = (CACHE / "cities15000.zip") if CACHE else None
    if f and f.exists(): raw = f.read_bytes()
    else:
        with urllib.request.urlopen(urllib.request.Request("https://download.geonames.org/export/dump/cities15000.zip", headers=UA), timeout=180) as r: raw = r.read()
        if f: f.write_bytes(raw)
    def norm(s): return "".join(ch for ch in unicodedata.normalize("NFKD", s.lower()) if not unicodedata.combining(ch)).strip()
    best = {}
    for line in zipfile.ZipFile(io.BytesIO(raw)).read("cities15000.txt").decode("utf8").split("\n"):
        c = line.split("\t")
        if len(c) < 15: continue
        pop = int(c[14] or 0); ll = (round(float(c[5]), 4), round(float(c[4]), 4))
        for nm in {c[1], c[2], *c[3].split(",")}:
            k = (norm(nm), c[8])
            if nm and (k not in best or best[k][0] < pop): best[k] = (pop, ll)
    return {k: v[1] for k, v in best.items()}, norm

def peering():
    fac = get(PDB + "fac")["data"]; ix = get(PDB + "ix")["data"]; ixfac = get(PDB + "ixfac")["data"]
    pos, facs, nofac = {}, [], 0
    for f in fac:
        if f.get("status") not in (None, "ok"): continue
        la, lo = f.get("latitude"), f.get("longitude")
        ok = la is not None and lo is not None and abs(la) <= 90 and abs(lo) <= 180 and not (la == 0 and lo == 0)
        if ok: pos[f["id"]] = (round(lo, 4), round(la, 4))
        else: nofac += 1
        facs.append([pos[f["id"]][0] if ok else None, pos[f["id"]][1] if ok else None, f["name"], f.get("city") or "", f.get("country") or "",
                     f.get("net_count") or 0, f.get("ix_count") or 0, f.get("org_name") or "", f["id"]])
    at = {}
    for x in sorted(ixfac, key=lambda x: x["id"]):
        if x.get("status") in (None, "ok") and x["fac_id"] in pos: at.setdefault(x["ix_id"], pos[x["fac_id"]])
    try: tw, norm = towns()
    except Exception as e: print("GeoNames towns unavailable:", e); tw, norm = {}, (lambda s: s.lower())
    ixs, noix = [], 0
    for x in ix:
        if x.get("status") not in (None, "ok"): continue
        p = at.get(x["id"]); how = 1 if p else 0
        if not p:       # no building with coordinates: the centre of the town PeeringDB names (first town when several are listed)
            for nm in [x.get("city") or ""] + [s for s in (x.get("city") or "").replace("/", ",").replace(";", ",").split(",")]:
                p = tw.get((norm(nm), x.get("country") or ""))
                if p: how = 2; break
        if not p: noix += 1
        ixs.append([p[0] if p else None, p[1] if p else None, x["name"], x.get("city") or "", x.get("country") or "",
                    x.get("net_count") or 0, x.get("fac_count") or 0, x["id"], how])
    return ixs, facs, noix, nofac

def main():
    global CACHE
    if "--cache" in sys.argv:
        CACHE = pathlib.Path(sys.argv[sys.argv.index("--cache") + 1]); CACHE.mkdir(parents=True, exist_ok=True)
    cb, lp, failed = cables()
    ixs, facs, noix, nofac = peering()
    assert len(cb) > 500 and len(lp) > 1200 and len(ixs) > 900 and len(facs) > 4000, (len(cb), len(lp), len(ixs), len(facs))
    out = {"updated": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "cables": cb, "landings": lp, "ix": ixs, "fac": facs,
           "notdrawn": {"ix": noix, "fac": nofac, "cable_details_missing": failed},
           "sources": {"cables": ["TeleGeography Submarine Cable Map", "https://www.submarinecablemap.com/", "CC BY-NC-SA 3.0"],
                       "peering": ["PeeringDB", "https://www.peeringdb.com/", "PeeringDB acceptable use policy"],
                       "towns": ["GeoNames", "https://www.geonames.org/", "CC BY 4.0"]}}
    b = json.dumps(out, ensure_ascii=False, separators=(",", ":")).encode("utf8")
    (ROOT / "watched_ground_wires.json.gz").write_bytes(gzip.compress(b, 9))
    print("cables", len(cb), "planned", sum(c[5] for c in cb), "no detail", failed, "| landings", len(lp), "| exchanges", len(ixs), "at a building", sum(1 for x in ixs if x[8] == 1), "at the town", sum(1 for x in ixs if x[8] == 2), "not placed", noix,
          "| buildings", len(facs), "no coordinates", nofac, "| %.0f KB" % ((ROOT / "watched_ground_wires.json.gz").stat().st_size / 1e3))

if __name__ == "__main__":
    main()
