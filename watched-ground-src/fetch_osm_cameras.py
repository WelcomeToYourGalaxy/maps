#!/usr/bin/env python3
"""Snapshot every OpenStreetMap node tagged man_made=surveillance -> ../watched_ground_osm.json.gz

The world is asked for in 20-degree tiles from the public Overpass servers, as bare latitude/longitude
rows, once for everything and once for licence-plate readers (surveillance:type=ALPR). Nothing is
filtered out. Output: {"updated", "count", "alpr", "pts": [lon*1e4, lat*1e4, kind, ...]} with kind 1 for
a plate reader and 0 for anything else. The page draws this when zoomed out and asks OpenStreetMap
live for full details at street level.

    python watched-ground-src/fetch_osm_cameras.py
"""
import gzip, json, pathlib, sys, time, urllib.parse, urllib.request
from datetime import datetime, timezone

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "watched_ground_osm.json.gz"
SERVERS = ["https://overpass-api.de/api/interpreter", "https://overpass.private.coffee/api/interpreter", "https://overpass.kumi.systems/api/interpreter"]
UA = "watched-ground-cameras/1.0 (+https://welcometoyourgalaxy.com)"

def ask(q):
    last = None
    for attempt in range(6):
        url = SERVERS[attempt % len(SERVERS)]
        try:
            req = urllib.request.Request(url, data=urllib.parse.urlencode({"data": q}).encode(), headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=240) as r:
                t = r.read().decode("utf8", "replace")
            if t.lstrip().startswith("<"):
                raise RuntimeError("server busy")
            return t
        except Exception as ex:
            last = ex; time.sleep(8 + attempt * 10)
    raise RuntimeError("no answer: %s" % last)

def rows(extra, s, w, n, e):
    q = '[out:csv(::lat,::lon;false)][timeout:200];node["man_made"="surveillance"]%s(%d,%d,%d,%d);out;' % (extra, s, w, n, e)
    out = []
    for line in ask(q).splitlines():
        a = line.split("\t")
        if len(a) == 2:
            try: out.append((round(float(a[1]) * 1e4), round(float(a[0]) * 1e4)))
            except ValueError: pass
    return out

def main():
    allp, alpr, failed = set(), set(), []
    for s in range(-60, 80, 20):
        for w in range(-180, 180, 20):
            try:
                a = rows("", s, w, s + 20, w + 20)
                b = rows('["surveillance:type"="ALPR"]', s, w, s + 20, w + 20) if a else []
            except Exception as ex:
                failed.append((s, w)); print("  FAILED", s, w, ex); continue
            allp.update(a); alpr.update(b)
            if a: print("  %6d (%5d plate readers)  lat %d lon %d" % (len(a), len(b), s, w), flush=True)
            time.sleep(1.5)
    if failed and OUT.exists():
        sys.exit("%d tiles failed; keeping the previous snapshot" % len(failed))
    pts = []
    for lo, la in sorted(allp):
        pts += [lo, la, 1 if (lo, la) in alpr else 0]
    doc = {"updated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "count": len(allp), "alpr": len(alpr), "failed_tiles": len(failed), "pts": pts}
    OUT.write_bytes(gzip.compress(json.dumps(doc, separators=(",", ":")).encode(), 9))
    print("wrote", OUT, len(allp), "points,", len(alpr), "plate readers, %.1f MB" % (OUT.stat().st_size / 1e6))

if __name__ == "__main__":
    main()
