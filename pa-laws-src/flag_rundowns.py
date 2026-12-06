#!/usr/bin/env python3
"""Flags the hand-written rundowns that may be out of date.

Run once a month by .github/workflows/pa-laws-refresh.yml, after the law
lists have been rebuilt. For each rundown in pa-laws/rundowns.json it records:

  new laws  entries in that country's law list that were not there at the
            last run. They stay on the flag until the rundown itself is
            edited, so a month without a review does not lose them.
  press     how many articles the GDELT DOC API returns for the last month,
            with the newest headlines. GDELT often refuses GitHub's shared
            runners (HTTP 429), so a refused search is asked of Google News
            RSS instead; flags.json says which one answered. Rundowns pinned to a real place are
            searched by that place's name; rundowns pinned to a capital are
            searched by country with the same words the map uses.

Nothing here rewrites a rundown. It writes pa-laws/flags.json and a plain
summary (flags.md) for the reminder issue; a person decides what to change.

  python3 flag_rundowns.py OLD_LISTS_DIR PA_LAWS_DIR [--no-press]
"""
import datetime, email.utils, hashlib, json, os, re, sys, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

PLACE_MIN = 1      # articles naming the rundown's own place that raise a flag
COUNTRY_MIN = 10   # articles for a country-wide search that raise a flag
PAUSE = 6          # seconds between press requests (GDELT asks for one per 5 s)
LAW_WORDS = "(law OR bill OR decree OR court OR repeal OR degazette OR mining OR reserve)"
NEWS_Q = '("national park" OR "protected area" OR "nature reserve" OR "public land" OR "wildlife sanctuary") (law OR bill OR decree OR court OR repeal OR degazette OR mining)'


def rows_of(path):
    """Every law in one country file as {key: [name, year, url]}."""
    if not os.path.exists(path):
        return None
    d = json.load(open(path, encoding="utf-8"))
    out = {}
    for r in d.get("nat", []) + [x for v in d.get("sub", {}).values() for x in v]:
        out[r[3] or (r[0] + "|" + r[1])] = [r[0], r[1], r[3]]
    return out


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (pa-laws-refresh; github.com/WelcomeToYourGalaxy/maps)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def gdelt(query):
    text = get("https://api.gdeltproject.org/api/v2/doc/doc?query=" + urllib.parse.quote(query)
               + "&mode=artlist&format=json&maxrecords=75&sort=datedesc&timespan=1months")
    if not text.strip().startswith("{"):        # a plain-text refusal is not "no articles"
        raise ValueError("GDELT answered: " + text.strip()[:80])
    return [[a.get("title", ""), a.get("url", ""), (a.get("seendate") or "")[:8]] for a in json.loads(text).get("articles", [])]


def google_news(query):
    url = "https://news.google.com/rss/search?q=" + urllib.parse.quote(query + " when:30d") + "&hl=en-US&gl=US&ceid=US:en"
    for attempt in (1, 2, 3):                   # it answers 503 now and then; a second ask usually works
        try:
            text = get(url)
            break
        except Exception:
            if attempt == 3:
                raise
            time.sleep(10)
    out = []
    for it in ET.fromstring(text).iter("item"):
        d = email.utils.parsedate_to_datetime(it.findtext("pubDate")).strftime("%Y%m%d") if it.findtext("pubDate") else ""
        out.append([it.findtext("title") or "", it.findtext("link") or "", d])
    return sorted(out, key=lambda r: r[2], reverse=True)


GDELT_OFF = [0]     # refusals in a row; after three GDELT is left alone for the run


def press(query):
    """(articles, source). GDELT first, Google News RSS if GDELT refuses."""
    if GDELT_OFF[0] < 3:
        try:
            arts = gdelt(query)
            GDELT_OFF[0] = 0
            return arts, "GDELT"
        except Exception:
            GDELT_OFF[0] += 1
    return google_news(query), "Google News"


def press_query(e):
    """(searched by, query, articles needed for a flag) for one rundown.
    Rundowns pinned to a real place are searched by that place's name, those
    pinned to a capital by country, international ones by the law's name."""
    place = e["place"].split(",")[0].strip()
    country = e["jur"].split(",")[-1].strip()
    if not e.get("iso3"):
        return "law name", '"' + e["law"].split(" of ")[0].split(",")[0].strip() + '" ' + LAW_WORDS, PLACE_MIN
    if "(" in e["place"]:
        return "country", NEWS_Q + ' "' + country + '"', COUNTRY_MIN
    return "place", '"' + place.replace('"', "") + '" ' + LAW_WORDS, PLACE_MIN


def main(old_dir, out_dir, with_press=True):
    run = json.load(open(os.path.join(out_dir, "rundowns.json"), encoding="utf-8"))
    prev_path = os.path.join(out_dir, "flags.json")
    prev = json.load(open(prev_path, encoding="utf-8")) if os.path.exists(prev_path) else {"entries": {}}
    today = datetime.date.today().isoformat()
    out = {"generated": today, "compiled": run.get("compiled"), "entries": {},
           "note": "Made by pa-laws-src/flag_rundowns.py. A flag means look again, not that the rundown is wrong."}
    first = True
    for e in run["entries"]:
        was = prev["entries"].get(e["id"], {})
        # "checked" (the day the entry was last read against its sources) is
        # left out of the digest, so that adding the field did not clear every
        # flag. A later check date clears the flag like an edit does: the
        # entry was looked at again.
        body = {k: v for k, v in e.items() if k != "checked"}
        digest = hashlib.sha1(json.dumps(body, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()[:12]
        if was.get("digest") and "checked" not in was:      # flags written before the field existed: keep them
            was = dict(was, digest=digest)
        edited = was.get("digest") not in (None, digest) or (was.get("checked") and e.get("checked") and e["checked"] > was["checked"])
        kept = {} if edited else {r[2] or r[0]: r for r in was.get("new_laws", [])}
        iso = e.get("iso3") or "GLOBAL"
        new, old = rows_of(os.path.join(out_dir, iso + ".json")), rows_of(os.path.join(old_dir, iso + ".json"))
        if new is not None and old is not None:
            for k, r in new.items():
                if k not in old:
                    kept[r[2] or r[0]] = r
        rec = {"jur": e["jur"], "law": e["law"], "digest": digest, "checked": e.get("checked"),
               "new_laws": sorted(kept.values(), key=lambda r: r[1], reverse=True)}
        rec["press_by"], q, need = press_query(e)
        rec["press_q"] = q
        if with_press:
            if not first:
                time.sleep(PAUSE)
            first = False
            try:
                arts, rec["press_src"] = press(q)
                rec["press_n"], rec["press"] = len(arts), arts[:5]
            except Exception as err:            # one failed search must not lose the rest
                rec["press_n"], rec["press"], rec["press_err"] = None, [], str(err)[:160]
        else:
            rec["press_n"], rec["press"] = None, []
        why = []
        if rec["new_laws"]:
            why.append(str(len(rec["new_laws"])) + " new on the law list")
        if rec["press_n"] is not None and rec["press_n"] >= need:
            why.append(str(rec["press_n"]) + (" or more" if rec["press_n"] >= 75 else "") + " articles in the last month (searched by " + rec["press_by"] + ")")
        rec["why"], rec["flag"] = why, bool(why)
        out["entries"][e["id"]] = rec
    json.dump(out, open(prev_path, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    flagged = [(k, v) for k, v in out["entries"].items() if v["flag"]]
    unread = [k for k, v in out["entries"].items() if v.get("press_err")]
    md = ["Monthly check of the protected-land law rundowns, " + today + ".", "",
          str(len(flagged)) + " of " + str(len(out["entries"])) + " rundowns have something new since they were last edited. "
          "A flag means look again; it does not mean the rundown is wrong.", ""]
    for k, v in sorted(flagged, key=lambda kv: kv[1]["jur"]):
        md.append("### " + v["jur"] + " — `" + k + "`")
        md.append(v["law"])
        md.append("")
        md.append("Why: " + "; ".join(v["why"]) + ".")
        for r in v["new_laws"][:8]:
            md.append("- law list: " + (r[1] + " — " if r[1] else "") + ("[" + r[0][:160] + "](" + r[2] + ")" if r[2] else r[0][:160]))
        if len(v["new_laws"]) > 8:
            md.append("- and " + str(len(v["new_laws"]) - 8) + " more in pa-laws/flags.json")
        for t, u, d in v["press"]:
            md.append("- press" + (" " + d[:4] + "-" + d[4:6] + "-" + d[6:8] if len(d) == 8 else "") + ": [" + t[:160].replace("[", "(").replace("]", ")") + "](" + u + ")")
        md.append("")
    if unread:
        md += ["Press could not be read this run for: " + ", ".join(unread) + ".", ""]
    md.append("To clear a flag, edit that entry in `pa-laws-src/rundowns.py` and rebuild; the next run starts it again from zero.")
    open(os.path.join(out_dir, "flags.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    print(len(flagged), "flagged of", len(out["entries"]), "rundowns;", len(unread), "press searches failed")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], "--no-press" not in sys.argv)
