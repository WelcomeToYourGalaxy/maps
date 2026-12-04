#!/usr/bin/env python3
"""A stored copy of the press, country by country, for the live feed row.

The row "Live feed: the newest bills, government rules and press reports"
in invasion-of-nonhumans.html asks GDELT for each country's press at the
moment a country is clicked. GDELT allows one search every five seconds
from each connection and refuses whole networks at busy times, and a
refusal reaches the page as "Failed to fetch". This script keeps a copy to
show when that happens: for every country on the map, the newest headlines
Google News lists for the last 30 days under the same words the map asks
GDELT for (the place words only: Google News returns next to nothing
when the law words are added as a second group). Run weekly by .github/workflows/pa-laws-press.yml.

  python3 press_by_country.py PA_LAWS_DIR
"""
import datetime, json, os, sys, time, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flag_rundowns import google_news  # noqa: E402  (the same reader)

PLACE_Q = '("national park" OR "protected area" OR "nature reserve" OR "public land" OR "wildlife sanctuary")'

BOUNDARIES = "https://raw.githubusercontent.com/WelcomeToYourGalaxy/culprits/main/map/data/boundaries.geojson"
KEEP = 10          # headlines kept per country
PAUSE = 1.5        # seconds between searches
# The names the map itself searches GDELT with, where the plain name misleads.
WORD = {"USA": "United States", "TZA": "Tanzania", "COD": "Congo", "GBR": "United Kingdom"}


def main(out_dir):
    req = urllib.request.Request(BOUNDARIES, headers={"User-Agent": "Mozilla/5.0 (pa-laws-press; github.com/WelcomeToYourGalaxy/maps)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        gj = json.load(r)
    names = {}
    for f in gj.get("features", []):
        p = f.get("properties") or {}
        if p.get("iso3") and len(p["iso3"]) == 3:
            names[p["iso3"]] = p.get("name") or p["iso3"]
    path = os.path.join(out_dir, "press.json")
    prev = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {"by": {}}
    by, failed = {}, []
    for iso in sorted(names):
        word = WORD.get(iso, names[iso]).replace('"', "")
        try:
            rows = google_news(PLACE_Q + ' "' + word + '"')[:KEEP]
            out = []
            for title, url, d in rows:
                head, _, src = title.rpartition(" - ")
                out.append([head or title, url, d, src if head else ""])
            by[iso] = out
        except Exception as e:  # keep last week's copy rather than nothing
            failed.append(iso)
            if iso in prev.get("by", {}):
                by[iso] = prev["by"][iso]
            print(iso, "failed:", e, file=sys.stderr)
        time.sleep(PAUSE)
    # Parliament registers that refuse a web page, read here instead
    # (registers_weekly.py); last week's copy is kept if the reading fails.
    try:
        from registers_weekly import collect
        registers = collect(prev.get("registers"))
    except Exception as e:
        registers = prev.get("registers", {})
        print("registers failed:", e, file=sys.stderr)
    json.dump({"generated": datetime.date.today().isoformat(), "source": "Google News RSS, last 30 days",
               "query": PLACE_Q + ' "<country>"', "failed": failed, "by": by, "registers": registers},
              open(path, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(len(by), "countries;", sum(len(v) for v in by.values()), "headlines;", len(failed), "failed")


if __name__ == "__main__":
    main(sys.argv[1])
