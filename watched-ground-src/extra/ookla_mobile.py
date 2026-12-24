#!/usr/bin/env python3
"""Where phones connect to a mobile network -> ../../watched_ground_mobile.webp (and .json with its date)

Source: Speedtest by Ookla Global Fixed and Mobile Network Performance Maps, mobile tiles (CC BY-NC-SA 4.0),
https://registry.opendata.aws/speedtest-global-performance/ . Each row is a zoom-16 web-Mercator tile (about
600 m) where at least one speed test was run over a cellular connection from a device with a GPS-quality
location in that quarter, with the number of devices.

The tiles are summed into zoom-12 squares (4096 x 4096 for the world, about 10 km at the equator) and written
as a white image whose opacity rises with the logarithm of the number of devices. The page lays it over the
map in web-Mercator coordinates (85.05 S to 85.05 N).

    python watched-ground-src/extra/ookla_mobile.py [YEAR QUARTER]     (default: the latest quarter published)

Needs pyarrow, numpy and Pillow.
"""
import json, pathlib, re, sys, tempfile, urllib.request
import numpy as np
import pyarrow.parquet as pq
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "watched_ground_mobile.webp"
BUCKET = "https://ookla-open-data.s3.amazonaws.com/"
Z = 12

def latest():
    t = urllib.request.urlopen(BUCKET + "?list-type=2&prefix=parquet/performance/type=mobile/", timeout=120).read().decode()
    keys = re.findall(r"<Key>(parquet/performance/type=mobile/year=\d+/quarter=\d/[^<]+\.parquet)</Key>", t)
    return sorted(keys)[-1]

def main():
    if len(sys.argv) == 3:
        y, q = int(sys.argv[1]), int(sys.argv[2])
        key = "parquet/performance/type=mobile/year=%d/quarter=%d/%d-%02d-01_performance_mobile_tiles.parquet" % (y, q, y, 3 * q - 2)
    else:
        key = latest()
    print("reading", key, flush=True)
    with tempfile.NamedTemporaryFile(suffix=".parquet") as tmp:
        with urllib.request.urlopen(BUCKET + key, timeout=1800) as r:
            while True:
                b = r.read(1 << 22)
                if not b: break
                tmp.write(b)
        tmp.flush()
        t = pq.read_table(tmp.name, columns=["quadkey", "devices"]).to_pydict()
    N = 1 << Z
    acc = np.zeros((N, N), np.float64)
    for qk, d in zip(t["quadkey"], t["devices"]):
        x = y = 0
        for ch in qk[:Z]:
            c = ord(ch) - 48
            x = (x << 1) | (c & 1); y = (y << 1) | ((c >> 1) & 1)
        acc[y, x] += d
    m = acc > 0
    a = np.zeros(acc.shape, np.uint8)
    a[m] = (90 + 165 * np.log1p(acc[m]) / np.log1p(np.percentile(acc[m], 99.5))).clip(0, 255).astype(np.uint8)
    img = np.zeros(acc.shape + (4,), np.uint8); img[..., :3] = 255; img[..., 3] = a
    Image.fromarray(img, "RGBA").save(OUT, lossless=True, quality=100, method=4)
    period = re.search(r"(\d{4}-\d{2}-\d{2})_performance", key).group(1)
    (ROOT / "watched_ground_mobile.json").write_text(json.dumps({"quarter_start": period, "squares": int(m.sum()), "tiles": len(t["quadkey"])}))
    print("wrote", OUT, int(m.sum()), "squares from", len(t["quadkey"]), "tiles, %.0f KB" % (OUT.stat().st_size / 1e3))

if __name__ == "__main__":
    main()
