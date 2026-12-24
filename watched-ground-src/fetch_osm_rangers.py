#!/usr/bin/env python3
"""Every OpenStreetMap feature tagged amenity=ranger_station, worldwide, written to watched_ground_rangers.json.gz.
Run weekly by .github/workflows/watched-ground-rangers.yml (Overpass cannot be reached from the chat sandbox).
Rows: [lon, lat, name, operator, place, status, "node/123"]. The file is not replaced if the new count is under 85% of the old one."""
import gzip, json, pathlib, sys, time, datetime, urllib.request, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "watched_ground_rangers.json.gz"
SERVERS = ["https://overpass-api.de/api/interpreter", "https://overpass.private.coffee/api/interpreter", "https://maps.mail.ru/osm/tools/overpass/api/interpreter"]
Q = '[out:json][timeout:900];nwr["amenity"="ranger_station"];out center tags;'

def ask():
    for attempt in range(3):
        for s in SERVERS:
            try:
                req = urllib.request.Request(s, data=urllib.parse.urlencode({"data": Q}).encode(), headers={"User-Agent": "WatchedGround weekly ranger-station snapshot (github.com/WelcomeToYourGalaxy/maps)"})
                with urllib.request.urlopen(req, timeout=960) as r:
                    j = json.loads(r.read())
                if j.get("remark") and "error" in j["remark"].lower():
                    print("server remark:", j["remark"][:200]); continue
                return j
            except Exception as e:
                print("failed", s, e)
        time.sleep(60)
    sys.exit("no Overpass server answered")

j = ask()
rows = []
for e in j.get("elements", []):
    t = e.get("tags", {})
    lat = e.get("lat", (e.get("center") or {}).get("lat")); lon = e.get("lon", (e.get("center") or {}).get("lon"))
    if lat is None or lon is None: continue
    status = "disused" if t.get("disused") == "yes" else ""
    place = ", ".join(v for v in (t.get("addr:city"), t.get("addr:state") or t.get("is_in"), t.get("addr:country")) if v)
    rows.append([round(lon, 5), round(lat, 5), t.get("name", "") or t.get("name:en", ""), t.get("operator", ""), place, status, "%s/%d" % (e["type"], e["id"])])
old = 0
if OUT.exists():
    try: old = len(json.loads(gzip.decompress(OUT.read_bytes()))["rows"])
    except Exception: pass
print("ranger stations:", len(rows), "previous:", old)
if old and len(rows) < 0.85 * old:
    sys.exit("new count is under 85%% of the previous file (%d < %d); keeping the old file" % (len(rows), old))
OUT.write_bytes(gzip.compress(json.dumps({"rows": rows, "updated": datetime.date.today().strftime("%-d %B %Y")}, ensure_ascii=False, separators=(",", ":")).encode("utf8"), 9))
