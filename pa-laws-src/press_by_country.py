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

Added 6 December 2026, for the row's general, country-by-country reading:
  "local"    a second search in the country's own language, through that
             country's Google News edition, in the 129 countries auto_extra.py
             has words for (40 languages);
  "n"        how many headlines each search returned for the 30 days, English
             and local, which the map shades countries by;
  "mongabay" Mongabay's protected-areas topic feed, each article filed under
             every country its title or summary names, kept for 120 days.

  python3 press_by_country.py PA_LAWS_DIR
"""
import datetime, email.utils, json, os, re, sys, time, urllib.request
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flag_rundowns import google_news  # noqa: E402  (the same reader)
import auto_extra as X  # noqa: E402  (the words and editions for each language)

PLACE_Q = '("national park" OR "protected area" OR "nature reserve" OR "public land" OR "wildlife sanctuary")'

BOUNDARIES = "https://raw.githubusercontent.com/WelcomeToYourGalaxy/culprits/main/map/data/boundaries.geojson"
KEEP = 10          # headlines kept per country
PAUSE = 2.0        # seconds between searches
MONGABAY = "https://news.mongabay.com/feed/?post_type=post&feedtype=bulletpoints&topic=protected-areas"
MONGABAY_DAYS = 120
# The names the map itself searches GDELT with, where the plain name misleads.
WORD = {"USA": "United States", "TZA": "Tanzania", "COD": "Congo", "GBR": "United Kingdom"}


def rows_of(found):
    """[[headline, url, day, outlet]] from Google News rows, newest first, one
    row a headline: a wire story reprinted by eight outlets is listed once."""
    out, seen = [], set()
    for title, url, d in found:
        head, _, src = title.rpartition(" - ")
        key = re.sub(r"\W+", " ", (head or title).lower()).strip()
        if key in seen:
            continue
        seen.add(key)
        out.append([head or title, url, d, src if head else ""])
        if len(out) == KEEP:
            break
    return out


def mongabay(names, prev, today):
    """{"read": day, "by": {ISO3: [[title, url, day, "Mongabay"], ...]}}. An
    article is filed under each country whose name is in its title or
    summary; the longest names are looked for first, so "Papua New Guinea"
    is not also filed under Guinea. Older finds are kept for MONGABAY_DAYS."""
    by = {k: [r for r in v] for k, v in ((prev or {}).get("by") or {}).items()}
    req = urllib.request.Request(MONGABAY, headers={"User-Agent": "Mozilla/5.0 (pa-laws-press; github.com/WelcomeToYourGalaxy/maps)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        root = ET.fromstring(r.read())
    order = sorted(((WORD.get(iso, n), iso) for iso, n in names.items() if len(n) > 3), key=lambda x: -len(x[0]))
    for it in root.iter("item"):
        title, url = (it.findtext("title") or "").strip(), (it.findtext("link") or "").strip()
        day = email.utils.parsedate_to_datetime(it.findtext("pubDate")).strftime("%Y-%m-%d") if it.findtext("pubDate") else today
        text = " " + title + " " + re.sub(r"<[^>]+>", " ", it.findtext("description") or "") + " "
        for name, iso in order:
            pat = r"(?<![A-Za-z])" + re.escape(name) + r"(?![a-z])"
            if re.search(pat, text):
                text = re.sub(pat, " ", text)
                if all(x[1] != url for x in by.get(iso, [])):
                    by.setdefault(iso, []).append([title, url, day, "Mongabay"])
    old = (datetime.date.fromisoformat(today) - datetime.timedelta(days=MONGABAY_DAYS)).isoformat()
    by = {k: sorted((r for r in v if r[2] >= old), key=lambda r: r[2], reverse=True)[:20] for k, v in by.items()}
    return {"read": today, "by": {k: v for k, v in by.items() if v}}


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
    by, failed, local, n = {}, [], {}, {}
    was_local, was_n = prev.get("local", {}), prev.get("n", {})
    for iso in sorted(names):
        word = WORD.get(iso, names[iso]).replace('"', "")
        n[iso] = list(was_n.get(iso, [0, 0]))
        try:
            rows = google_news(PLACE_Q + ' "' + word + '"')
            n[iso][0] = len(rows)
            by[iso] = rows_of(rows)
        except Exception as e:  # keep last week's copy rather than nothing
            failed.append(iso)
            if iso in prev.get("by", {}):
                by[iso] = prev["by"][iso]
            print(iso, "failed:", e, file=sys.stderr)
        time.sleep(PAUSE)
        # the same search in the country's own language, in its own edition
        if iso in X.COUNTRY:
            lang, _, lname = X.COUNTRY[iso]
            try:
                rows = X.google_news(X.LANGS[lang][2] + ' "' + lname + '"', X.edition(iso))
                n[iso][1] = len(rows)
                local[iso] = {"lang": lang, "rows": rows_of(rows)}
            except Exception as e:
                failed.append(iso + ":" + lang)
                if iso in was_local:
                    local[iso] = was_local[iso]
                print(iso, lang, "failed:", e, file=sys.stderr)
            time.sleep(PAUSE)
    today = datetime.date.today().isoformat()
    try:
        mb = mongabay(names, prev.get("mongabay"), today)
    except Exception as e:
        mb = prev.get("mongabay", {})
        print("mongabay failed:", e, file=sys.stderr)
    # Parliament registers that refuse a web page, read here instead
    # (registers_weekly.py); last week's copy is kept if the reading fails.
    try:
        from registers_weekly import collect
        registers = collect(prev.get("registers"))
    except Exception as e:
        registers = prev.get("registers", {})
        print("registers failed:", e, file=sys.stderr)
    json.dump({"generated": datetime.date.today().isoformat(), "source": "Google News RSS, last 30 days",
               "query": PLACE_Q + ' "<country>"', "failed": failed, "by": by, "local": local, "n": n, "mongabay": mb, "registers": registers},
              open(path, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(len(by), "countries;", sum(len(v) for v in by.values()), "headlines;", len(local), "also in their own language;",
          sum(len(v) for v in mb.get("by", {}).values()), "Mongabay articles under", len(mb.get("by", {})), "countries;", len(failed), "failed")


if __name__ == "__main__":
    main(sys.argv[1])
