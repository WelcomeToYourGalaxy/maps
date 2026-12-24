#!/usr/bin/env python3
"""How often the sharpest commercial satellites have photographed each 2-degree square of the Earth
-> ../../watched_ground_satscenes.json.gz

Source: NASA's Common Metadata Repository (CMR, https://cmr.earthdata.nasa.gov), which indexes the
Maxar (now Vantor) archive that NASA's Commercial Satellite Data Acquisition (CSDA) program can use under
the National Geospatial-Intelligence Agency's NextView licence: the imagery the US government has bought.
Only the metadata (where and when each scene was taken) is public; the images themselves are restricted.

Collections counted (panchromatic, the sharpest band of each satellite):
  WorldView-1 (0.5 m), WorldView-2 (0.46 m), WorldView-3 (0.31 m), WorldView-4 (0.31 m), GeoEye-1 (0.41 m).

For each 2-degree square, CMR is asked how many scenes touch it (all years, and since 1 January 2023).
A scene that crosses a square's edge is counted in both squares. Squares with none are left out.

    python watched-ground-src/extra/satellite_scenes.py
"""
import gzip, json, pathlib, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "watched_ground_satscenes.json.gz"
COLL = {"C2497387766-CSDA": "WorldView-1", "C2497398128-CSDA": "WorldView-2", "C2497431983-CSDA": "WorldView-3",
        "C2497439327-CSDA": "WorldView-4", "C2497510652-CSDA": "GeoEye-1"}
Q = "&".join("collection_concept_id[]=" + c for c in COLL)
URL = "https://cmr.earthdata.nasa.gov/search/granules.json?" + Q + "&page_size=0&bounding_box=%d,%d,%d,%d"
RECENT = "2023-01-01T00:00:00Z"
STEP = 2

def hits(url):
    for a in range(6):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "watched-ground/1.0 (+https://welcometoyourgalaxy.github.io/maps/watched-ground.html)"})
            with urllib.request.urlopen(req, timeout=120) as r:
                return int(r.headers.get("CMR-Hits", "0"))
        except Exception as ex:
            time.sleep(5 * (a + 1))
    raise RuntimeError("CMR gave no answer for " + url)

def cell(wsen):
    w, s, e, n = wsen
    t = hits(URL % (w, s, e, n))
    r = hits(URL % (w, s, e, n) + "&temporal=" + RECENT + ",") if t else 0
    return w, s, t, r

def main():
    cells = [(w, s, w + STEP, s + STEP) for s in range(-60, 84, STEP) for w in range(-180, 180, STEP)]
    out, done = [], 0
    with ThreadPoolExecutor(6) as ex:
        for w, s, t, r in ex.map(cell, cells):
            done += 1
            if t:
                out += [w, s, t, r]
            if done % 500 == 0:
                print(done, "of", len(cells), flush=True)
    total = {}
    for c, name in COLL.items():
        total[name] = hits("https://cmr.earthdata.nasa.gov/search/granules.json?collection_concept_id[]=%s&page_size=0" % c)
    doc = {"updated": datetime.now(timezone.utc).strftime("%Y-%m-%d"), "step": STEP, "recent_from": RECENT[:10],
           "collections": total, "cells": out}
    OUT.write_bytes(gzip.compress(json.dumps(doc, separators=(",", ":")).encode(), 9))
    print("wrote", OUT, len(out) // 4, "squares with scenes", total)

if __name__ == "__main__":
    main()
