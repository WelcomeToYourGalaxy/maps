#!/usr/bin/env python3
"""Where the not-alive foods can be found in the ground, worldwide.

    python3 make_minerals.py mrds.csv minfac.csv whymap_karst__v1_poly.shp clay_15-30cm_mean_5000.tif \
        [--med MED_export.csv] [--ores "Mineral ores round the world.csv"] [--rocks complete.csv]

Sources, joined:
  mrds.csv    USGS Mineral Resources Data System (mrdata.usgs.gov/mrds, mrds-csv.zip). Known deposits; mostly United States.
  minfac.csv  USGS Mineral Facilities and Operations outside the United States (mrdata.usgs.gov/mineral-operations,
              minfac-csv.zip). Mines, quarries and salt works in every other country.
  wikidata_sites.json  Places typed in Wikidata as a salt mine, salt pan, salt dome, salt deposit, salt lake, soda lake
              or limestone quarry, with coordinates. Made by --wikidata (needs the network).
  the .shp    World Karst Aquifer Map (BGR, IAH, KIT, UNESCO 2017, doi 10.25928/b2.21_sfkq-r406; download.bgr.de,
              WHYMAP_WOKAM_v1.zip). The whole world's limestone-type rock and salt-bearing rock at the surface, as areas.
  the .tif    SoilGrids 2.0 (ISRIC), clay share of the soil 15 to 30 cm down, 5 km grid
              (files.isric.org/soilgrids/latest/data_aggregated/5000m/clay/). Soil that is 35% clay or more counts
              as clay-rich. This is clay-rich soil of any kind, not only kaolin or bentonite.
  --med       Mineral Evolution Database export (rruff.info/Evolution, MED_export.csv, tab-separated). Every locality where
              one of the minerals below is listed as found at that place itself (MED_minerals_at_loc), with its
              coordinates. Localities with no coordinates (0,0) are skipped. Its localities come from mindat.org (to 2019).
  --ores      "Mineral ores round the world.csv", a reduced copy of USGS MRDS; read like mrds.csv, duplicates drop out.
  --rocks     Global whole-rock geochemical database (Gard et al. 2019, ESSD 11:1553, complete.csv). Samples whose
              rock name is a limestone, chalk, marl, travertine or calcrete; a clay, claystone, kaolin or bentonite;
              an evaporite or halite; or trona.
              Needs: pip install pyshp pillow numpy rasterio

A point counts for a food when its commodity (or, in mrds, a mineral named in its ore) matches:
  Rock salt            halite, salt (not sodium sulfate, not sea or solar salt works); salt mines, pans, domes, lakes
  Baking soda, natron  sodium carbonate, soda ash, trona, natron, nahcolite; soda lakes
  Slaked lime          limestone, high-calcium, lime (slaked lime is made by burning limestone and wetting it)
  Edible clay          any clay, kaolin or bentonite
Writes minerals.json  {food: [[lon, lat], ...]}  (3 decimals, duplicates dropped)
and    rocks.png      2880 x 1440, one pixel per 1/8 degree: bits: 1 limestone-type rock, 2 salt-bearing rock, 4 clay-rich soil."""
import csv, json, os, re, sys, collections, time
HERE = os.path.dirname(os.path.abspath(__file__))
TESTS = {"Rock salt": r"\b(halite|salt)\b(?! ?cake)", "Baking soda and natron": r"sodium carbonate|soda ash|\btrona\b|\bnatron\b|nahcolite",
         "Slaked lime (cal)": r"limestone|high calcium|\blime\b", "Edible clay": r"\bclays?\b|kaolin|bentonite"}
WD = {"salt mine": ("Q40551", "Rock salt"), "salt pan": ("Q935277", "Rock salt"), "salt dome": ("Q477449", "Rock salt"), "salt deposit": ("Q16717225", "Rock salt"),
      "salt lake": ("Q188025", "Rock salt"), "soda lake": ("Q11349558", "Baking soda and natron"), "limestone quarry": ("Q2940297", "Slaked lime (cal)")}


def wikidata():
    import urllib.request, urllib.parse
    out = {}
    for nm, (q, _) in WD.items():
        sp = "SELECT ?i ?c ?co WHERE { ?i wdt:P31/wdt:P279* wd:%s; wdt:P625 ?c. OPTIONAL{?i wdt:P17 ?k. ?k wdt:P297 ?co} }" % q
        req = urllib.request.Request("https://query.wikidata.org/sparql?format=json&query=" + urllib.parse.quote(sp), headers={"User-Agent": "welcometoyourgalaxy-eating-page/1.0"})
        rows = {}
        for b in json.load(urllib.request.urlopen(req, timeout=120))["results"]["bindings"]:
            c = b["c"]["value"]
            if c.startswith("Point("):
                lo, la = map(float, c[6:-1].split()); rows[b["i"]["value"]] = [round(lo, 3), round(la, 3), b.get("co", {}).get("value", "")]
        out[nm] = list(rows.values()); print(nm, len(rows)); time.sleep(2)
    json.dump(out, open(os.path.join(HERE, "wikidata_sites.json"), "w"))


def rocks(shp, clay=None):
    import shapefile, numpy as np
    from PIL import Image, ImageDraw
    W, H = 2880, 1440
    grid = np.zeros((H, W), np.uint8)
    sf = shapefile.Reader(shp)
    for sr in sf.iterShapeRecords():
        t = sr.record[0]; bit = (1 if t in (1, 2, 4) else 0) | (2 if t in (3, 4, 5) else 0)
        s = sr.shape; parts = list(s.parts) + [len(s.points)]
        im = Image.new("L", (W, H), 0); d = ImageDraw.Draw(im)
        rings = []
        for a, b in zip(parts, parts[1:]):
            pts = s.points[a:b]
            area = sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(pts, pts[1:]))
            rings.append((area, [((x + 180) * 8, (90 - y) * 8) for x, y in pts]))
        for area, xy in rings:           # outer rings run clockwise in a shapefile (negative area here), holes the other way
            if area < 0 and len(xy) > 2: d.polygon(xy, fill=1, outline=1)
        for area, xy in rings:
            if area >= 0 and len(xy) > 2: d.polygon(xy, fill=0)
        grid |= (np.asarray(im) * bit).astype(np.uint8)
    if clay:
        import rasterio
        from rasterio.warp import reproject, Resampling
        from rasterio.transform import from_origin
        with rasterio.open(clay) as src:
            dst = np.full((H, W), -32768, np.int16)
            reproject(rasterio.band(src, 1), dst, dst_transform=from_origin(-180, 90, 0.125, 0.125), dst_crs="EPSG:4326", dst_nodata=-32768, resampling=Resampling.average)
        grid |= ((dst >= 350) * 4).astype(np.uint8)   # SoilGrids gives clay in g per kg
        print("clay-rich pixels", int((dst >= 350).sum()))
    Image.fromarray(grid, "L").save(os.path.join(HERE, "rocks.png"), optimize=True)
    print("rocks.png: limestone-type pixels", int((grid & 1).sum()), "salt-bearing pixels", int(((grid & 2) > 0).sum()))


# Minerals that stand for each food in the mineral locality database.
MED_MIN = {"Rock salt": {"Halite"}, "Baking soda and natron": {"Natron", "Trona", "Nahcolite", "Thermonatrite"},
           "Slaked lime (cal)": {"Calcite", "Aragonite"},
           "Edible clay": {"Kaolinite", "Halloysite", "Dickite", "Nacrite", "Montmorillonite", "Beidellite", "Nontronite", "Saponite",
                           "Illite", "Palygorskite", "Sepiolite"}}
ROCK_NAME = {"Slaked lime (cal)": r"\blimestone|\bchalk\b|\bmarl|travertine|calcrete", "Edible clay": r"\bclay|claystone|kaolin|bentonite",
             "Rock salt": r"\bevaporites?\b|\bhalite\b|rock salt", "Baking soda and natron": r"\btrona\b|\bnatron\b"}


def opt(name):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else None


def main():
    if "--wikidata" in sys.argv: wikidata(); return
    pos = [a for i, a in enumerate(sys.argv[1:], 1) if not a.startswith("--") and not sys.argv[i - 1].startswith("--")]
    mrds, minfac, shp = pos[:3]; clay = pos[3] if len(pos) > 3 else None
    out = collections.defaultdict(set); land = collections.defaultdict(collections.Counter)
    for r in [x for f in [mrds, opt("--ores")] if f for x in csv.DictReader(open(f, encoding="utf8", errors="replace"))]:
        try: la, lo = float(r["latitude"]), float(r["longitude"])
        except ValueError: continue
        com = " | ".join((r.get(k) or "") for k in ("commod1", "commod2", "commod3")).lower(); ore = (r.get("ore") or "").lower()
        for food, pat in TESTS.items():
            txt = com + " | " + (ore if food != "Slaked lime (cal)" else "")
            if food == "Slaked lime (cal)": txt = re.sub(r"\blime\b", "", txt) if "limestone" not in txt and "high calcium" not in txt else txt
            if re.search(pat, txt) and not (food == "Rock salt" and "sodium sulfate" in com and "halite" not in txt and "salt" not in com.replace("sodium sulfate", "")):
                out[food].add((round(lo, 3), round(la, 3))); land[food][r.get("country") or "?"] += 1
    for r in csv.DictReader(open(minfac, encoding="latin-1")):
        try: la, lo = float(r["latitude"]), float(r["longitude"])
        except ValueError: continue
        com = r["commodity"].lower()
        if re.search(r"cement|chlorate|molybdenum|sodalite|basalt|glauber|sea salt|solar|marine|refined", com): continue
        for food, pat in TESTS.items():
            if re.search(pat, com): out[food].add((round(lo, 3), round(la, 3))); land[food][r["country"]] += 1
    wd = json.load(open(os.path.join(HERE, "wikidata_sites.json")))
    for nm, rows in wd.items():
        if nm not in WD: continue
        food = WD[nm][1]
        for lo, la, co in rows: out[food].add((lo, la)); land[food]["wikidata " + (co or "?")] += 1
    if opt("--med"):
        csv.field_size_limit(10 ** 9)
        for r in csv.DictReader(open(opt("--med"), encoding="utf8", errors="replace"), delimiter="\t"):
            at = set((r["MED_minerals_at_loc"] or "").split(","))
            if not at: continue
            try: la, lo = map(float, r["gps"].split(","))
            except ValueError: continue
            if la == 0 and lo == 0: continue
            for food, ms in MED_MIN.items():
                if at & ms: out[food].add((round(lo, 3), round(la, 3))); land[food]["mineral localities"] += 1
    if opt("--rocks"):
        csv.field_size_limit(10 ** 9)
        for r in csv.DictReader(open(opt("--rocks"), encoding="utf8", errors="replace")):
            nm = (r.get("rock_name") or "").lower()
            if not nm: continue
            for food, pat in ROCK_NAME.items():
                if re.search(pat, nm):
                    try: la, lo = float(r["latitude"]), float(r["longitude"])
                    except ValueError: continue
                    out[food].add((round(lo, 3), round(la, 3))); land[food]["rock samples"] += 1
    res = {f: sorted(map(list, v)) for f, v in out.items()}
    json.dump(res, open(os.path.join(HERE, "minerals.json"), "w"), separators=(",", ":"))
    for f in res: print(f, len(res[f]), "places;", land[f].most_common(8))
    rocks(shp, clay)


if __name__ == "__main__":
    main()
