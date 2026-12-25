#!/usr/bin/env python3
"""Fallback for fetch_osm_cameras.py (which asks QLever): the same snapshot built tile by tile from Overpass servers.
The camera workflow runs this only when the QLever fetch fails.

Snapshot every OpenStreetMap node tagged man_made=surveillance -> ../watched_ground_osm.json.gz

The world is asked for in 20-degree tiles from the public Overpass servers, one request per tile, as
latitude, longitude and surveillance:type rows. Nothing is filtered out. The busiest tiles are asked
first; a tile that gets no answer is asked for again in smaller pieces, and any piece that still fails keeps
the previous snapshot's cameras. Every answer must end with the server's own count
of what it sent, or it counts as no answer. The run stops asking after 150 minutes so the workflow always finishes. Output: {"updated", "count", "alpr", "pts": [lon*1e4, lat*1e4, kind, ...]} with kind 1 for
a plate reader and 0 for anything else. The page draws this when zoomed out and asks OpenStreetMap
live for full details at street level.

    python watched-ground-src/fetch_osm_cameras.py
"""
import gzip, json, pathlib, sys, time, urllib.parse, urllib.request
from datetime import datetime, timezone

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "watched_ground_osm.json.gz"
# overpass-api.de timed out (HTTP 504) on almost every tile on the night of 23-24 Dec 2026; the Mail.ru copy answered
# quickly, so it is asked first.
SERVERS = ["https://maps.mail.ru/osm/tools/overpass/api/interpreter", "https://overpass-api.de/api/interpreter",
           "https://overpass.kumi.systems/api/interpreter", "https://overpass.private.coffee/api/interpreter"]
UA = "watched-ground-cameras/1.0 (+https://welcometoyourgalaxy.com)"

def ask(q, tries=4):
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
    """[(lon*1e4, lat*1e4, is_plate_reader)] for one tile.

    The query ends with a count line from the server. Overpass does not report errors in CSV output, so an
    overloaded server can answer with an empty or cut-off list and an OK status; without the count line
    that would read as "no cameras here". An answer without the count line, or with a count that does not
    match the rows received, is treated as no answer."""
    q = ('[out:csv(::lat,::lon,"surveillance:type",::count;false)][timeout:170];'
         'node["man_made"="surveillance"](%d,%d,%d,%d)->.a;.a out;.a out count;' % (s, w, n, e))
    out, total = [], None
    for line in ask(q).splitlines():
        a = line.split("\t")
        if len(a) < 4:
            continue
        if a[0].strip() and a[1].strip():
            try: out.append((round(float(a[1]) * 1e4), round(float(a[0]) * 1e4), 1 if a[2].strip() == "ALPR" else 0))
            except ValueError: pass
        elif a[3].strip().isdigit():
            total = int(a[3])
    if total is None:
        raise RuntimeError("answer has no count line (cut off)")
    if total != len(out):
        raise RuntimeError("server counted %d, received %d" % (total, len(out)))
    return out

def previous():
    """The last snapshot's points as {(lon, lat): kind}, or {} if there is none."""
    if not OUT.exists():
        return {}
    q = json.loads(gzip.decompress(OUT.read_bytes())).get("pts", [])
    return {(q[i], q[i + 1]): q[i + 2] for i in range(0, len(q), 3)}

def in_box(lo, la, s, w, z):
    return s * 1e4 <= la < (s + z) * 1e4 and w * 1e4 <= lo < (w + z) * 1e4

def main():
    """20-degree tiles first. A tile that gets no answer is cut into four 10-degree tiles, and those into
    four 5-degree tiles, so a crowded or slow area is asked for in pieces small enough to answer.
    A tile that comes back with under half the cameras the previous snapshot had there (and the previous
    snapshot had at least 2,000) is asked for again in pieces before its answer is believed.
    Any piece that still gets no answer keeps the cameras the previous snapshot had there, so a busy
    server never leaves a hole in the map. The boxes that kept old points are listed in the file.
    If the new total is under 85% of the previous one, nothing is written and the run fails, so the
    page keeps the last good snapshot."""
    t0 = time.time(); budget = 150 * 60
    prev = previous()
    print("previous snapshot:", len(prev), "points", flush=True)
    # Check the count line is understood before asking for the world (a small, busy box in central London).
    try:
        probe = rows(51, -1, 52, 0)
        print("probe ok:", len(probe), "points", flush=True)
    except Exception as ex:
        sys.exit("probe failed, not running: %s" % ex)
    tiles = [(s, w, 20) for s in (40, 20, 60, 0, -20, -40, -60) for w in range(-180, 180, 20)]   # busiest latitudes first
    pts = {}
    def run(batch, check_drop):
        bad = []
        for s, w, z in batch:
            if time.time() - t0 > budget:
                bad.append((s, w, z)); continue
            try:
                a = rows(s, w, s + z, w + z)
            except Exception as ex:
                bad.append((s, w, z)); print("  no answer", s, w, z, ex, flush=True); continue
            if check_drop and z > 5:
                was = sum(1 for lo, la in prev if in_box(lo, la, s, w, z))
                if was >= 2000 and len(a) < was / 2:
                    bad.append((s, w, z)); print("  suspect", s, w, z, "got", len(a), "had", was, flush=True); continue
            for lo, la, k in a: pts[(lo, la)] = max(k, pts.get((lo, la), 0))
            if a: print("  %6d (%5d plate readers)  lat %d lon %d size %d" % (len(a), sum(x[2] for x in a), s, w, z), flush=True)
            time.sleep(2)
        return bad
    def split(batch):
        return [(s + i * (z // 2), w + j * (z // 2), z // 2) for s, w, z in batch for i in (0, 1) for j in (0, 1)]
    failed = run(tiles, True)
    for _ in range(2):            # 20 -> 10 -> 5 degrees
        if not failed: break
        failed = run(split(failed), True)
    if failed: failed = run(failed, False)   # one last try at the smallest size
    kept = 0
    if failed:
        if prev:
            for (lo, la), k in prev.items():
                if (lo, la) not in pts and any(in_box(lo, la, s, w, z) for s, w, z in failed):
                    pts[(lo, la)] = k; kept += 1
            print("kept", kept, "points from the previous snapshot in", len(failed), "unanswered boxes", flush=True)
        elif sum(z * z for _, _, z in failed) > 0.1 * 126 * 400:
            sys.exit("%d boxes got no answer and there is no previous snapshot; not writing" % len(failed))
    if prev and len(pts) < 0.85 * len(prev):
        sys.exit("new snapshot has %d points, previous had %d; not writing" % (len(pts), len(prev)))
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
