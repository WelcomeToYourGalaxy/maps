#!/usr/bin/env python3
"""Keeps the threat rundowns moving without anyone writing anything.

Run once a week by .github/workflows/pa-laws-auto.yml. No AI and no person
is involved, so it never changes a rundown's text or rating. It writes
pa-laws/auto.json, which the map reads beside rundowns.json:

  news    for each rundown, headlines found since the rundown was last
          checked (same search as flag_rundowns.py: GDELT, or Google News
          when GDELT refuses). Kept: the 10 newest, none older than a year.
  laws    for each rundown, laws that have appeared on its country's list
          since it was last checked (from flags.json, made monthly).
  added   laws newly catalogued for a country that no rundown covers. The
          map shows each as an automatic entry: its title, year and link,
          with no description and no rating. One leaves after two years, or
          as soon as a written rundown cites its record.
  dead    source links that answered "not found" or "gone", or whose site
          no longer exists, on two runs in a row. The map marks them. A
          site that merely refuses scripts (403, 429, timeouts) is not
          counted.

Nobody reads the headlines. Some will be off-topic; the map says so.

  python3 auto_update.py PA_LAWS_DIR [--no-press] [--no-links] [--only N]
"""
import concurrent.futures, datetime, json, os, re, socket, sys, time, urllib.error, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flag_rundowns as F

NEWS_KEEP, NEWS_DAYS, ADDED_DAYS = 10, 365, 730
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"


def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", re.sub(r"\s+-\s+[^-]+$", "", t.lower())).strip()


def link_state(url):
    """'ok', 'dead' (404, 410 or no such site) or 'unknown' (anything else)."""
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, method=method, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=25):
                return "ok"
        except urllib.error.HTTPError as err:
            if err.code in (404, 410) and method == "GET":
                return "dead"
            if err.code not in (404, 405, 410, 501):
                return "unknown"
        except urllib.error.URLError as err:
            return "dead" if isinstance(err.reason, socket.gaierror) else "unknown"
        except Exception:
            return "unknown"
    return "unknown"


def main(d, with_press=True, with_links=True, only=None):
    run = json.load(open(os.path.join(d, "rundowns.json"), encoding="utf-8"))
    E = run["entries"]
    load = lambda name, empty: json.load(open(os.path.join(d, name), encoding="utf-8")) if os.path.exists(os.path.join(d, name)) else empty
    flags = load("flags.json", {"entries": {}})["entries"]
    prev = load("auto.json", {})
    today = datetime.date.today()
    cut_news = (today - datetime.timedelta(days=NEWS_DAYS)).strftime("%Y%m%d")
    out = {"generated": today.isoformat(), "entries": {}, "added": [], "dead": [], "link_fail": {},
           "note": "Made by pa-laws-src/auto_update.py with no person or AI reading anything. Headlines are search results, not findings."}

    # 1. news and new laws under each rundown
    asked = 0
    for e in E:
        was = prev.get("entries", {}).get(e["id"], {})
        since = e["checked"].replace("-", "")
        by, q, _ = F.press_query(e)
        rec = {"by": by, "news": [n for n in was.get("news", []) if n[0] > since and n[0] >= cut_news]}
        if with_press and (only is None or asked < only):
            if asked:
                time.sleep(F.PAUSE)
            asked += 1
            try:
                arts, rec["src"] = F.press(q)
                seen = {norm(n[1]) for n in rec["news"]}
                for t, u, day in arts:
                    if t and u and len(day) == 8 and day > since and day >= cut_news and norm(t) not in seen:
                        seen.add(norm(t))
                        rec["news"].append([day, t[:200], u])
                rec["asked"] = today.isoformat()
            except Exception as err:        # one refused search must not lose the rest
                rec["err"] = str(err)[:120]
                rec["asked"] = was.get("asked")
        else:
            rec["asked"] = was.get("asked")
        rec["news"] = sorted(rec["news"], reverse=True)[:NEWS_KEEP]
        rec["laws"] = [[r[0][:240], r[1], r[2]] for r in flags.get(e["id"], {}).get("new_laws", [])][:20]
        out["entries"][e["id"]] = rec

    # 2. newly catalogued laws that no rundown covers
    cited = {u for e in E for _, u in e["sources"]}
    jur_of = {}
    for e in E:
        if e.get("iso3") and e["level"] == "National":
            jur_of.setdefault(e["iso3"], e["jur"])
    added = {a["url"] or a["law"]: a for a in prev.get("added", [])}
    for e in E:
        if not e.get("iso3"):
            continue
        for name, year, url in flags.get(e["id"], {}).get("new_laws", []):
            added.setdefault(url or name, {"iso3": e["iso3"], "jur": jur_of.get(e["iso3"], e["jur"]), "law": name[:300], "year": year, "url": url, "seen": today.isoformat()})
    cut_added = (today - datetime.timedelta(days=ADDED_DAYS)).isoformat()
    out["added"] = sorted((a for a in added.values() if a["seen"] >= cut_added and a["url"] not in cited),
                          key=lambda a: (a["iso3"], a["seen"], a["law"]))

    # 3. source links that have stopped loading
    if with_links:
        urls = sorted(cited)[: only * 10 if only else None]
        with concurrent.futures.ThreadPoolExecutor(16) as pool:
            states = dict(zip(urls, pool.map(link_state, urls)))
        streak = prev.get("link_fail", {})
        out["link_fail"] = {u: streak.get(u, 0) + 1 for u, s in states.items() if s == "dead"}
        out["dead"] = sorted(u for u, n in out["link_fail"].items() if n >= 2)
    else:
        out["link_fail"], out["dead"] = prev.get("link_fail", {}), prev.get("dead", [])

    json.dump(out, open(os.path.join(d, "auto.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    failed = sum(1 for r in out["entries"].values() if r.get("err"))
    print(sum(len(r["news"]) for r in out["entries"].values()), "headlines under", sum(1 for r in out["entries"].values() if r["news"]), "of", len(E), "rundowns;",
          failed, "searches failed;", len(out["added"]), "automatic law entries;", len(out["link_fail"]), "links failing,", len(out["dead"]), "marked dead")
    if with_press and asked and failed == asked:
        sys.exit("every press search failed; auto.json keeps last week's headlines")


if __name__ == "__main__":
    a = sys.argv
    main(a[1], "--no-press" not in a, "--no-links" not in a, int(a[a.index("--only") + 1]) if "--only" in a else None)
