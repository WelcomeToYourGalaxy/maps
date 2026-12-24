#!/usr/bin/env python3
"""Snapshot every radio, phone and radar mast mapped on OpenStreetMap -> ../watched_ground_masts.json.gz

One query to QLever's full copy of OpenStreetMap (https://qlever.dev/osm-planet, updated about daily).
Nodes counted:
  man_made=mast, unless its tower:type says it is something other than radio (floodlights, lightning rods and so on)
  man_made=tower with tower:type communication, radar or broadcast
  man_made=communications_tower and man_made=antenna
Each is put in one kind, in this order:
  2 radar        tower:type=radar
  0 phone        communication:mobile_phone=yes
  1 broadcast    communication:television or communication:radio=yes, or tower:type=broadcast
  3 unspecified  everything else (mappers often leave out what a mast carries)
Output: {"updated", "count", "kinds", "n", "pts": [lon*1e4, lat*1e4, kind, ...]}. A run that finds under 85% of
the previous count does not replace the file.

    python watched-ground-src/fetch_osm_masts.py
"""
import gzip, json, pathlib, re, sys
from datetime import datetime, timezone
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from qlever import ask

OUT = pathlib.Path(__file__).resolve().parent.parent / "watched_ground_masts.json.gz"
K = "https://www.openstreetmap.org/wiki/Key:"
Q = """PREFIX osmkey: <%(K)s>
PREFIX geo: <http://www.opengis.net/ont/geosparql#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
SELECT ?w ?m ?t ?mob ?tv ?rad WHERE {
  ?o osmkey:man_made ?m .
  FILTER(?m IN ("mast", "tower", "communications_tower", "antenna"))
  ?o rdf:type <https://www.openstreetmap.org/node> .
  ?o geo:hasGeometry/geo:asWKT ?w .
  OPTIONAL { ?o <%(K)stower:type> ?t }
  OPTIONAL { ?o <%(K)scommunication:mobile_phone> ?mob }
  OPTIONAL { ?o <%(K)scommunication:television> ?tv }
  OPTIONAL { ?o <%(K)scommunication:radio> ?rad }
}""" % {"K": K}
RADIO = {"", "communication", "radar", "broadcast", "radio", "telecommunication", "telecom", "transmitter", "cellular", "antenna"}
PT = re.compile(r'POINT\(([-\d.eE]+) ([-\d.eE]+)\)')
KINDS = ["phone", "broadcast", "radar", "unspecified"]

def clean(v):
    return v.strip().strip('"').lower() if v else ""

def main():
    prev = 0
    if OUT.exists():
        prev = json.loads(gzip.decompress(OUT.read_bytes())).get("count", 0)
    seen, pts = set(), []
    for row in ask(Q):
        row += [""] * (6 - len(row))
        m = PT.match(row[0])
        if not m:
            continue
        man, tt, mob, tv, rad = (clean(x) for x in row[1:6])
        if man == "tower" and tt not in ("communication", "radar", "broadcast"):
            continue
        if man == "mast" and tt not in RADIO:
            continue
        lo, la = round(float(m[1]) * 1e4), round(float(m[2]) * 1e4)
        if (lo, la, man) in seen:          # OPTIONAL tags with several values repeat a row
            continue
        seen.add((lo, la, man))
        if tt == "radar": k = 2
        elif mob == "yes": k = 0
        elif tv == "yes" or rad == "yes" or tt == "broadcast": k = 1
        else: k = 3
        pts.append((lo, la, k))
    if prev and len(pts) < 0.85 * prev:
        sys.exit("new snapshot has %d masts, previous had %d; not writing" % (len(pts), prev))
    flat = []
    for lo, la, k in sorted(pts):
        flat += [lo, la, k]
    n = [sum(1 for p in pts if p[2] == i) for i in range(4)]
    doc = {"updated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "source": "OpenStreetMap via QLever",
           "count": len(pts), "kinds": KINDS, "n": n, "pts": flat}
    OUT.write_bytes(gzip.compress(json.dumps(doc, separators=(",", ":")).encode(), 9))
    print("wrote", OUT, len(pts), "masts", dict(zip(KINDS, n)), "%.1f MB" % (OUT.stat().st_size / 1e6))

if __name__ == "__main__":
    main()
