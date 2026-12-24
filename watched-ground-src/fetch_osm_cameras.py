#!/usr/bin/env python3
"""Snapshot every OpenStreetMap node tagged man_made=surveillance -> ../watched_ground_osm.json.gz

The world is asked for in 20-degree tiles from the public Overpass servers, one request per tile, as
latitude, longitude and surveillance:type rows. Nothing is filtered out. The busiest tiles are asked
first; a tile that gets no answer is asked for again in smaller pieces, and any piece that still fails keeps
the previous snapshot's cameras. The run stops asking after 150 minutes so the workflow always finishes. Output: {"updated", "count", "alpr", "pts": [lon*1e4, lat*1e4, kind, ...]} with kind 1 for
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
    """20-degree tiles first. A tile that gets no answer is cut into four 10-degree tiles, and those into
    four 5-degree tiles, so a crowded or slow area is asked for in pieces small enough to answer.
    Any piece that still gets no answer keeps the cameras the previous snapshot had there, so a busy
    server never leaves a hole in the map. The boxes that kept old points are listed in the file."""
    t0 = time.time(); budget = 150 * 60
    tiles = [(s, w, 20) for s in (40, 20, 60, 0, -20, -40, -60) for w in range(-180, 180, 20)]   # busiest latitudes first
    pts = {}
    def run(batch):
        bad = []
        for s, w, z in batch:
            if time.time() - t0 > budget:
                bad.append((s, w, z)); continue
            try:
                a = rows(s, w, s + z, w + z)
            except Exception as ex:
                bad.append((s, w, z)); print("  no answer", s, w, z, ex, flush=True); continue
            for lo, la, k in a: pts[(lo, la)] = max(k, pts.get((lo, la), 0))
            if a: print("  %6d (%5d plate readers)  lat %d lon %d size %d" % (len(a), sum(x[2] for x in a), s, w, z), flush=True)
            time.sleep(2)
        return bad
    def split(batch):
        h = batch[0][2] // 2 if batch else 0
        return [(s + i * (z // 2), w + j * (z // 2), z // 2) for s, w, z in batch for i in (0, 1) for j in (0, 1)]
    failed = run(tiles)
    for _ in range(2):            # 20 -> 10 -> 5 degrees
        if not failed: break
        failed = run(split(failed))
    if failed: failed = run(failed)   # one last try at the smallest size
    kept = 0
    if failed:
        if OUT.exists():
            old = json.loads(gzip.decompress(OUT.read_bytes()))
            q = old.get("pts", [])
            boxes = [(s * 1e4, w * 1e4, (s + z) * 1e4, (w + z) * 1e4) for s, w, z in failed]
            for i in range(0, len(q), 3):
                lo, la, k = q[i], q[i + 1], q[i + 2]
                if any(bs <= la < bn and bw <= lo < be for bs, bw, bn, be in boxes) and (lo, la) not in pts:
                    pts[(lo, la)] = k; kept += 1
            print("kept", kept, "points from the previous snapshot in", len(failed), "unanswered boxes", flush=True)
        elif sum(z * z for _, _, z in failed) > 0.1 * 126 * 400:
            sys.exit("%d boxes got no answer and there is no previous snapshot; not writing" % len(failed))
    flat = []
    for (lo, la), k in sorted(pts.items()):
        flat += [lo, la, k]
    alpr = sum(pts.values())
    doc = {"updated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "count": len(pts), "alpr": alpr,
           "failed_tiles": len(failed), "failed_boxes": [[s, w, s + z, w + z] for s, w, z in failed], "kept_from_previous": kept, "pts": flat}
    OUT.write_bytes(gzip.compress(json.dumps(doc, separators=(",", ":")).encode(), 9))
    print("wrote", OUT, len(pts), "points,", alpr, "plate readers,", len(failed), "boxes unanswered (%d old points kept), %.1f MB" % (kept, OUT.stat().st_size / 1e6))

if __name__ == "__main__":
    main()
