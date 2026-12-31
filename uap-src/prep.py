# -*- coding: utf-8 -*-
"""Builds data/reports.json from the public geocoded copy of the National UFO Reporting Center's report list
(github.com/planetsig/ufo-reports, file ufo-scrubbed-geocoded-time-standardized.csv; reports posted up to May 2014).
Every row with coordinates is kept. Rows are grouped by place so that one circle stands for all reports from that place."""
import csv, json, html, collections, os, re
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
rows = list(csv.reader(open(HERE + "data/nuforc_raw.csv", encoding="utf-8", errors="replace")))
places = collections.OrderedDict(); years = collections.Counter(); ctry = collections.Counter(); n = 0; bad = 0
for r in rows:
    if len(r) < 11: bad += 1; continue
    try: lat = float(r[9]); lon = float(r[10])
    except ValueError: bad += 1; continue
    if lat == 0 and lon == 0: bad += 1; continue
    n += 1
    try: y = int(r[0].split()[0].split("/")[2]); years[y] += 1
    except Exception: pass
    ctry[r[3] or "none given"] += 1
    city = html.unescape(r[1]).strip(); st = r[2].strip().upper()
    city = re.sub(r"\s*\(.*?\)", "", city).strip() or city
    name = " ".join(w.capitalize() for w in city.split()) + (", " + st if st else "")
    k = (round(lon, 2), round(lat, 2))
    if k not in places: places[k] = [name, 0]
    places[k][1] += 1
pts = [[k[0], k[1], v[0], v[1]] for k, v in places.items()]
out = {"total": n, "skipped": bad, "places": len(pts), "years": {str(y): c for y, c in sorted(years.items())}, "country_field": dict(ctry), "pts": pts}
json.dump(out, open(HERE + "data/reports.json", "w"), ensure_ascii=False, separators=(",", ":"))
print(n, "reports", bad, "skipped", len(pts), "places", "| 1990:", years[1990], "2000:", years[2000], "2010:", years[2010], "2012:", years[2012], "2013:", years[2013], "2014:", years[2014], "| min/max year", min(years), max(years))
print(ctry.most_common(8)); print(sorted(pts, key=lambda p: -p[3])[:8]); print(os.path.getsize(HERE + "data/reports.json"))
