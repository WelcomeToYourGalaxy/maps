#!/usr/bin/env python3
"""Snapshot every OpenStreetMap node tagged man_made=surveillance -> ../watched_ground_osm.json.gz

The world is asked for in 20-degree tiles from the public Overpass servers, one request per tile, as
latitude, longitude and surveillance:type rows. Nothing is filtered out. The busiest tiles are asked
first, tiles that get no answer are tried again at the end, and the run stops asking after 75 minutes
so the workflow always finishes. The snapshot is written if at least nine tiles in ten answered, and
records how many did not. Output: {"updated", "count", "alpr", "pts": [lon*1e4, lat*1e4, kind, ...]} with kind 1 for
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

def ask(q, tries=3):
    last = None
    for attempt in range(tries):
        url = SERVERS[attempt % len(SERVERS)]
        try:
            req = urllib.request.Request(url, data=urllib.parse.urlencode({"data": q}).encode(), headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=200) as r:
                t = r.read().decode("utf8", "replace")
            if t.lstrip().startswith("<"):
                raise RuntimeError("server busy")
            return t
        except Exception as ex:
            last = ex; time.sleep(6 + attempt * 6)
    raise RuntimeError("no answer: %s" % last)

def rows(s, w, n, e):
    """[(lon*1e4, lat*1e4, is_plate_reader)] for one tile."""
    q = '[out:csv(::lat,::lon,"surveillance:type";false)][timeout:170];node["man_made"="surveillance"](%d,%d,%d,%d);out;' % (s, w, n, e)
    out = []
    for line in ask(q).splitlines():
        a = line.split("\t")
        if len(a) >= 2:
            try: out.append((round(float(a[1]) * 1e4), round(float(a[0]) * 1e4), 1 if len(a) > 2 and a[2].strip() == "ALPR" else 0))
            except ValueError: pass
    return out

def main():
    t0 = time.time(); budget = 75 * 60
    tiles = [(s, w) for s in (40, 20, 60, 0, -20, -40, -60) for w in range(-180, 180, 20)]   # busiest latitudes first
    pts, failed = {}, []
    def run(batch, tries):
        bad = []
        for s, w in batch:
            if time.time() - t0 > budget:
                bad.append((s, w)); continue
            try:
                a = rows(s, w, s + 20, w + 20)
            except Exception as ex:
                bad.append((s, w)); print("  no answer", s, w, ex, flush=True); continue
            for lo, la, k in a: pts[(lo, la)] = max(k, pts.get((lo, la), 0))
            if a: print("  %6d (%5d plate readers)  lat %d lon %d" % (len(a), sum(x[2] for x in a), s, w), flush=True)
            time.sleep(2)
        return bad
    failed = run(tiles, 2)
    if failed: failed = run(failed, 3)
    if len(failed) > len(tiles) // 10:
        sys.exit("%d of %d tiles got no answer; keeping the previous snapshot" % (len(failed), len(tiles)))
    flat = []
    for (lo, la), k in sorted(pts.items()):
        flat += [lo, la, k]
    alpr = sum(pts.values())
    doc = {"updated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "count": len(pts), "alpr": alpr, "failed_tiles": len(failed), "pts": flat}
    OUT.write_bytes(gzip.compress(json.dumps(doc, separators=(",", ":")).encode(), 9))
    print("wrote", OUT, len(pts), "points,", alpr, "plate readers,", len(failed), "tiles unanswered, %.1f MB" % (OUT.stat().st_size / 1e6))

if __name__ == "__main__":
    main()
