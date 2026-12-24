#!/usr/bin/env python3
"""Where satellite positioning (GPS and similar) was jammed or spoofed over the last 30 days
-> ../../watched_ground_gnss.json.gz

Source: GPSJam (https://gpsjam.org, John Wiseman), which counts, for each H3 hexagon (resolution 4, about
1,770 square km) and each day, how many aircraft broadcast good and poor navigation accuracy, from flight-
tracking receivers run by ADS-B Exchange and airplanes.live. GPSJam names no licence for its files; they
are credited and linked here.

GPSJam's own daily rule is kept: a hex counts as interfered with on a day when
100 x (bad - 1) / (good + bad) is above 2% (low) or 10% (high). For each hex this file keeps how many of the
last 30 days were above 10%, how many above 2%, and the share of aircraft with poor accuracy over the period.
Hexes never above 2% are left out.

    python watched-ground-src/extra/gps_interference.py [DAYS]
"""
import csv, gzip, io, json, pathlib, sys, time, urllib.request
from datetime import datetime, timezone
import h3

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "watched_ground_gnss.json.gz"
BASE = "https://gpsjam.org/data/"
UA = {"User-Agent": "watched-ground/1.0 (+https://welcometoyourgalaxy.github.io/maps/watched-ground.html)", "Accept-Encoding": "gzip"}

def get(url):
    for a in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                b = r.read()
                if r.headers.get("Content-Encoding") == "gzip" or b[:2] == b"\x1f\x8b":
                    b = gzip.decompress(b)
                return b.decode("utf8")
        except Exception as ex:
            print("  retry", url, ex, flush=True); time.sleep(5 * (a + 1))
    raise RuntimeError("no answer from " + url)

def main():
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    man = list(csv.reader(io.StringIO(get(BASE + "manifest.csv"))))
    rows = [r for r in man if r and r[0][:2] == "20"]
    rows = rows[-days:]
    H = {}
    for r in rows:
        date, sub = r[0], (r[3] if len(r) > 3 and r[3] else "")
        url = BASE + (sub + "/" if sub else "") + date + "-h3_4.csv"
        for d in csv.DictReader(io.StringIO(get(url))):
            g, b = int(d["count_good_aircraft"]), int(d["count_bad_aircraft"])
            h = H.setdefault(d["hex"], [0, 0, 0, 0, 0])      # days>10%, days>2%, good, bad, days seen
            pct = 100.0 * (b - 1) / (g + b) if g + b else 0
            if pct > 10: h[0] += 1
            if pct > 2: h[1] += 1
            h[2] += g; h[3] += b; h[4] += 1
        print(" ", date, len(H), flush=True)
    out = []
    for hx, (hi, lo, g, b, n) in H.items():
        if lo == 0:
            continue
        ring = h3.cell_to_boundary(hx)                       # [(lat, lon), ...]
        pts = []
        for la, lo_ in ring:
            pts += [round(lo_, 3), round(la, 3)]
        out.append([hx, hi, lo, n, round(100.0 * b / max(g + b, 1), 1), pts])
    doc = {"updated": datetime.now(timezone.utc).strftime("%Y-%m-%d"), "from": rows[0][0], "to": rows[-1][0], "days": len(rows), "hexes": out}
    OUT.write_bytes(gzip.compress(json.dumps(doc, separators=(",", ":")).encode(), 9))
    print("wrote", OUT, len(out), "hexes")

if __name__ == "__main__":
    main()
