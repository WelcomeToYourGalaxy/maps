#!/usr/bin/env python3
"""Where man-made radio emitters drown out the SMOS satellite: a 25 km grid of RFI probability
-> ../../watched_ground_rfi.json.gz

Source: CATDS-PDC L3TB, the daily global brightness-temperature product of ESA's SMOS satellite
(CNES, Ifremer, CESBIO; DOI 10.12770/6294e08c-baec-4282-a251-33fee22ec67f), published openly at
https://data.catds.fr/cpdc/Common_products/GRIDDED/L3/OPER/ (MIR_CDF3TA ascending, MIR_CDF3TD descending).

SMOS listens at 1.4 GHz, a band reserved by international treaty for passive science where nothing may
transmit. Natural land and sea never look hotter than about 320 K at that frequency. Following the
threshold ESA's own RFI monitoring team uses (brightness temperature above 350 K in either polarisation,
or the 3rd or 4th Stokes value beyond +-50 K), each angle-class measurement in each 25 km cell on each day
is marked as interfered with or not. The probability for a cell is the share of its measurements over the
period that crossed the line. A lower line of 340 K is used for the angle-class averages, which smooth out
part of a source's peak.

    python watched-ground-src/extra/smos_rfi.py [DAYS]     (default 30, ending two days ago)

Needs numpy and netCDF4. Each daily file is about 140 MB; files are streamed and deleted as they go.
"""
import gzip, io, json, os, pathlib, re, sys, tarfile, tempfile, time, urllib.request
from datetime import date, datetime, timedelta, timezone
import numpy as np
import netCDF4

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "watched_ground_rfi.json.gz"
BASE = "https://data.catds.fr/cpdc/Common_products/GRIDDED/L3/OPER/"
UA = {"User-Agent": "watched-ground/1.0 (+https://welcometoyourgalaxy.github.io/maps/watched-ground.html)"}
HOT = 340.0

def get(url, tries=5):
    for a in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=600)
        except Exception as ex:
            print("  retry", url, ex, flush=True); time.sleep(10 * (a + 1))
    raise RuntimeError("no answer from " + url)

def one(kind, d):
    day = "%d/%03d/" % (d.year, d.timetuple().tm_yday)
    try:
        html = get(BASE + kind + "/" + day).read().decode()
    except Exception:
        return None
    m = re.search(r'href="(SM_OPER_%s_[^"]+\.tgz)"' % kind, html)
    if not m:
        return None
    for a in range(4):
        try:
            with tempfile.TemporaryDirectory() as tmp:
                r = get(BASE + kind + "/" + day + m.group(1))
                with tarfile.open(fileobj=r, mode="r|gz") as tf:
                    for mem in tf:
                        if mem.name.endswith(".nc"):
                            p = os.path.join(tmp, "x.nc")
                            with open(p, "wb") as f:
                                f.write(tf.extractfile(mem).read())
                            ds = netCDF4.Dataset(p); ds.set_auto_mask(False)
                            nv = ds["Nviews"][:]
                            ok = nv > 0
                            bh, bv = ds["BT_H"][:], ds["BT_V"][:]
                            b3, b4 = ds["BT_3"][:], ds["BT_4"][:]
                            hot = ok & ((bh > HOT) | (bv > HOT) | (np.abs(b3) > 50) | (np.abs(b4) > 50))
                            lat, lon = ds["lat"][:].copy(), ds["lon"][:].copy()
                            res = (ok.sum(0).astype(np.int32), hot.sum(0).astype(np.int32), lat, lon)
                            ds.close()
                            return res
            return None
        except Exception as ex:
            print("  failed", kind, d, ex, flush=True); time.sleep(20)
    return None

def main():
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    end = date.today() - timedelta(days=2)
    N = H = None; lat = lon = None; used = []
    for i in range(days):
        d = end - timedelta(days=i)
        for kind in ("MIR_CDF3TA", "MIR_CDF3TD"):
            r = one(kind, d)
            if r is None:
                print("  none", kind, d, flush=True); continue
            n, h, lat, lon = r
            N = n if N is None else N + n
            H = h if H is None else H + h
            used.append("%s %s" % (d.isoformat(), "asc" if kind.endswith("A") else "desc"))
            print("  ok", kind, d, int(h.sum()), flush=True)
    if N is None:
        sys.exit("no SMOS files read")
    # cell edges: longitudes are evenly spaced; latitude edges are the midpoints between row centres
    dlon = float(lon[1] - lon[0])
    le = np.concatenate([[lat[0] - (lat[1] - lat[0]) / 2], (lat[1:] + lat[:-1]) / 2, [lat[-1] + (lat[-1] - lat[-2]) / 2]])
    P = np.where(N > 0, H / np.maximum(N, 1), 0)
    cells = []
    for i, j in zip(*np.nonzero((P >= 0.02) & (H >= 2) & (N >= 20))):     # at least 20 measurements, so one stray reading cannot colour a square
        cells += [round(float(lon[j] - dlon / 2), 3), round(float(le[i]), 3), round(float(lon[j] + dlon / 2), 3), round(float(le[i + 1]), 3),
                  int(round(P[i, j] * 1000)), int(N[i, j])]
    doc = {"updated": datetime.now(timezone.utc).strftime("%Y-%m-%d"), "from": min(used)[:10], "to": max(used)[:10],
           "passes": len(used), "threshold_K": HOT, "min_measurements": 20, "cells": cells}
    OUT.write_bytes(gzip.compress(json.dumps(doc, separators=(",", ":")).encode(), 9))
    print("wrote", OUT, len(cells) // 6, "cells from", len(used), "daily files")

if __name__ == "__main__":
    main()
