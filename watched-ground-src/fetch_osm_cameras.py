#!/usr/bin/env python3
"""Snapshot every OpenStreetMap node tagged man_made=surveillance -> ../watched_ground_osm.json.gz

The whole planet is asked for in one query from QLever's OpenStreetMap endpoint (University of Freiburg,
https://qlever.dev/osm-planet), which holds a full copy of OpenStreetMap updated about daily
and answers a worldwide query in seconds. (The earlier version asked the public Overpass servers in tiles;
busy servers left whole countries empty, which is why this changed.) Nothing is filtered out.

If the new total is under 85% of the previous snapshot, nothing is written and the run fails, so the
page keeps the last good file.

Output: {"updated", "source", "count", "alpr", "pts": [lon*1e4, lat*1e4, kind, ...]} with kind 1 for a
plate reader and 0 for anything else. The page draws this when zoomed out and asks OpenStreetMap live
(Overpass) for full details at street level.

    python watched-ground-src/fetch_osm_cameras.py
"""
import gzip, json, pathlib, re, sys
from datetime import datetime, timezone
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from qlever import ask

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "watched_ground_osm.json.gz"

Q = """PREFIX osmkey: <https://www.openstreetmap.org/wiki/Key:>
PREFIX geo: <http://www.opengis.net/ont/geosparql#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
SELECT ?w ?t WHERE {
  ?o osmkey:man_made "surveillance" .
  ?o rdf:type <https://www.openstreetmap.org/node> .
  ?o geo:hasGeometry/geo:asWKT ?w .
  OPTIONAL { ?o <https://www.openstreetmap.org/wiki/Key:surveillance:type> ?t }
}"""

PT = re.compile(r'POINT\(([-\d.eE]+) ([-\d.eE]+)\)')

def main():
    prev = 0
    if OUT.exists():
        prev = json.loads(gzip.decompress(OUT.read_bytes())).get("count", 0)
    pts = []
    for row in ask(Q):
        m = PT.match(row[0])
        if not m:
            continue
        lo, la = round(float(m[1]) * 1e4), round(float(m[2]) * 1e4)
        k = 1 if len(row) > 1 and row[1].strip('"') == "ALPR" else 0
        pts.append((lo, la, k))       # every node kept, even two at the same spot
    if prev and len(pts) < 0.85 * prev:
        sys.exit("new snapshot has %d points, previous had %d; not writing" % (len(pts), prev))
    flat = []
    for lo, la, k in sorted(pts):
        flat += [lo, la, k]
    alpr = sum(p[2] for p in pts)
    doc = {"updated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "source": "OpenStreetMap via QLever",
           "count": len(pts), "alpr": alpr, "pts": flat}
    OUT.write_bytes(gzip.compress(json.dumps(doc, separators=(",", ":")).encode(), 9))
    print("wrote", OUT, len(pts), "points,", alpr, "plate readers, %.1f MB" % (OUT.stat().st_size / 1e6))

if __name__ == "__main__":
    main()
