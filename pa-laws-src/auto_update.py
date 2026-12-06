#!/usr/bin/env python3
"""Keeps the threat rundowns moving without anyone writing anything.

Run once a week by .github/workflows/pa-laws-auto.yml. No AI and no person
is involved, so it never changes a rundown's text or rating. It writes
pa-laws/auto.json, which the map shows in its "Live feed" row (the dead
links are marked in the "Threat rundowns" row):

  news    for each rundown, headlines found since the rundown was last
          checked (same search as flag_rundowns.py: GDELT, or Google News
          when GDELT refuses). Kept: the 10 newest, none older than a year.
          A place search's headlines carry true or false for whether the
          title names the place; the map folds the false ones.
  laws    laws newly catalogued for a country (from flags.json, made
          monthly) whose title repeats the number or a distinctive name of
          one of that country's written-up laws, filed under that rundown.
  added   newly catalogued laws that name none of them, each shown on the
          map as an entry of its own: title, year and link, with no
          description and no rating. Each new law appears in one place only.
          An entry leaves after two years, or as soon as a written rundown
          cites its record.
  archived  the Internet Archive's saved copy of each failing link, if any.
            pa-laws/archive.json holds a copy's address for every source:
            each run looks pages up and asks the Archive to save up to 40
            that have none.
  pa-laws/place_names.json holds each place's name in the country's own
  script, from Wikidata, for searches in Russian, Arabic, Chinese and so on.
  newest  the 40 newest findings across all countries; feed.xml holds 100
          as an Atom feed anyone can subscribe to.
  Rundowns in 119 countries are searched a second time in the country's
  own language, 30 languages in all (auto_extra.py). Headlines carry any words that suggest a
  decision ("repeal", "ruling", "aprueba").
  dead    source links that answered "not found" or "gone", or whose site
          no longer exists, and still do a week later. The map marks them
          as not loading for the test, since a few sites answer "not found"
          to scripts and still open in a browser. A site that refuses
          scripts outright (403, 429, timeouts) is not counted.

Nobody reads the headlines. Some will be off-topic; the map says so.

  python3 auto_update.py PA_LAWS_DIR [--no-press] [--no-links] [--only N]
"""
import concurrent.futures, datetime, json, os, re, socket, sys, time, urllib.error, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flag_rundowns as F
import auto_extra as X

NEWS_KEEP, NEWS_DAYS, ADDED_DAYS = 10, 365, 730
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"


# Matching a newly catalogued law to a rundown, with nobody reading it.
# A catalogue title counts as being about a rundown's law when it repeats
# that law's number (an amending law nearly always does: "Lei 14.285 ...
# altera a Lei no 12.651") or a distinctive word from its title ("Baikal",
# "Ngorongoro", "Specially"). Words that name a kind of protected place or a
# kind of instrument are too common to match on, so they are ignored, and
# only laws of the same country are compared. A law that matches nothing
# becomes an entry of its own, so each appears in one place only. The match
# is crude: a miss gives a law its own entry, a false hit files it under the
# wrong law, and both are labelled on the map as automatic.
GENERIC = set("""act law laws decree decrees decreto order orders ordinance regulation regulations rule rules
code statute bill chapter article section schedule part title ley lei loi legge gesetz zakon
national state public federal provincial regional local municipal park parks parque parc reserve reserves
reserved forest forests forestry protected protection protecting natural nature area areas zone zones
land lands landscape territory territories site sites wildlife wild fauna flora species conservation
conserving environment environmental heritage monument monuments sanctuary sanctuaries wilderness marine
coastal maritime water waters wetland wetlands game hunting fishing fisheries amendment amending amended
establishing establishment declaring designation management general special the and for with from that
this its their our concerning respecting relating certain other""".split())

PLACE_GENERIC = set("lake mount mountain mountains hills range valley river island islands region district province county coast coastal plain north south east west central northern southern eastern western upper lower great near edge deposit mine".split())

NUM = re.compile(r"""(?x)
    \b\d{1,3}[-‑/]?(?:FZ|FL|FKZ|ФЗ)\b              # 33-FZ
  | \b\d{1,3}\.\d{3}(?:\.\d{3})?\b                      # 12.651, 22.351
  | \b\d{1,3}/L[-‑]?\d{3}\b                        # 04/L-087
  | \b\d{1,4}/\d{2,4}\b                                 # 364/2019, 22-07
  | \bcap\.?\s?\d{1,4}\b                                # Cap. 284
  | \b\d{1,3}\s?U\.?\s?S\.?\s?C\.?\s?§?\s?\d{3,6}\b  # 54 U.S.C. 320301
  | \bno\.?\s?\d{2,7}\b                                 # No. 1096223
""", re.I)

FLAT = re.compile(r"[\s‑§]")


def keys_of(law):
    """(number keys, word keys) for one rundown's law title."""
    head = law.split(", against ")[0]
    nums = {FLAT.sub("", m.group(0)).lower() for m in NUM.finditer(head)}
    words = re.findall(r"[^\W\d_]{5,}", head, re.UNICODE)
    names = {w.lower() for w in words if w.lower() not in GENERIC}
    return nums, names


def matches(title, nums, names):
    t = title.lower()
    return any(n in FLAT.sub("", t) for n in nums) or any(n in t for n in names)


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

    # 0. each place's name in the country's own script, from Wikidata (kept)
    names_path = os.path.join(d, "place_names.json")
    place_names = json.load(open(names_path, encoding="utf-8")) if os.path.exists(names_path) else {}
    looked = 0
    for e in E:
        lang = X.LANG_OF.get(e.get("iso3") or "")
        if with_press and lang in X.OTHER_SCRIPT and "(" not in e["place"] and looked < (only or 80) \
                and (e["id"] not in place_names or "error" in place_names[e["id"]] or place_names[e["id"]].get("place") != e["place"]):
            looked += 1
            place_names[e["id"]] = dict(X.place_name(e["place"].split(",")[0].strip(), e["iso3"], lang), lang=lang, place=e["place"])
    place_names = {k: v for k, v in place_names.items() if k in {e["id"] for e in E}}
    json.dump(place_names, open(names_path, "w", encoding="utf-8"), ensure_ascii=False, indent=0)

    # 1. news and new laws under each rundown
    asked = 0
    for e in E:
        was = prev.get("entries", {}).get(e["id"], {})
        since = e["checked"].replace("-", "")
        by, q, _ = F.press_query(e)
        rec = {"by": by, "news": [n for n in was.get("news", []) if n[0] > since and n[0] >= cut_news]}
        words = [w.lower() for w in re.findall(r"[^\W\d_]{4,}", e["place"], re.UNICODE) if w.lower() not in GENERIC and w.lower() not in PLACE_GENERIC]
        loc = place_names.get(e["id"], {}).get("name")
        local = X.local_query(e, by, words, loc)
        if loc:
            rec["place_local"] = loc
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
            if local:                       # the same search in the country's own language
                rec["lang"] = local[0]
                time.sleep(F.PAUSE)
                try:
                    seen = {norm(n[1]) for n in rec["news"]}
                    for t, u, day in X.google_news(local[2], local[1]):  # noqa
                        if t and u and len(day) == 8 and day > since and day >= cut_news and norm(t) not in seen:
                            seen.add(norm(t))
                            # one edition serves every country of a language, so a
                            # country search there is marked by whether the
                            # headline names this country
                            rec["news"].append([day, t[:200], u] + ([any(w in t.lower() for w in local[3])] if by == "country" else []))
                except Exception as err:
                    rec["lang_err"] = str(err)[:120]
        else:
            rec["asked"] = was.get("asked")
            if was.get("lang"):
                rec["lang"] = was["lang"]
        # A place search often returns strays (a school fixture, another town
        # of the same name). Each headline of a place search is marked with
        # whether its title names the place; the map lists those and folds
        # the rest under them. Nothing is thrown away. Each headline also
        # carries any words in it that suggest a decision ("repeal", "ruling").
        rec["news"] = [[n[0], n[1], n[2], (any(w in n[1].lower() for w in words + ([loc.lower()] if loc else [])) if by == "place" and (words or loc) else (n[3] if len(n) > 3 else None)), X.decision_words(n[1])] for n in rec["news"]]
        rec["news"] = sorted(rec["news"], key=lambda n: n[:3], reverse=True)[:NEWS_KEEP]
        rec["laws"] = []
        out["entries"][e["id"]] = rec

    # 2. each newly catalogued law goes under the rundown whose law it names,
    #    or, naming none of them, becomes an entry of its own
    fresh = {}
    for e in E:
        for name, year, url in flags.get(e["id"], {}).get("new_laws", []):
            fresh.setdefault(url or name, [name, year, url, e.get("iso3"), e["jur"]])
    keyed = [(e, *keys_of(e["law"])) for e in E]
    unmatched = []
    for name, year, url, iso3, jur in fresh.values():
        hit = [e["id"] for e, nums, names in keyed
               if (e.get("iso3") or None) == iso3 and matches(name, nums, names)]
        if hit:
            for i in hit:
                out["entries"][i]["laws"].append([name[:240], year, url])
        else:
            unmatched.append([name, year, url, iso3, jur])
    for r in out["entries"].values():
        r["laws"] = r["laws"][:20]

    # 2. newly catalogued laws that no rundown covers
    cited = {u for e in E for _, u in e["sources"]}
    jur_of = {}
    for e in E:
        if e.get("iso3") and e["level"] == "National":
            jur_of.setdefault(e["iso3"], e["jur"])
    added = {a["url"] or a["law"]: a for a in prev.get("added", [])}
    for name, year, url, iso3, jur in unmatched:
        if iso3:
            added.setdefault(url or name, {"iso3": iso3, "jur": jur_of.get(iso3, jur), "law": name[:300],
                                           "year": year, "url": url, "seen": today.isoformat()})
    cut_added = (today - datetime.timedelta(days=ADDED_DAYS)).isoformat()
    out["added"] = sorted((a for a in added.values() if a["seen"] >= cut_added and a["url"] not in cited),
                          key=lambda a: (a["iso3"], a["seen"], a["law"]))

    # 3. source links that have stopped loading
    if with_links:
        urls = sorted(cited)[: only * 10 if only else None]
        with concurrent.futures.ThreadPoolExecutor(16) as pool:
            states = dict(zip(urls, pool.map(link_state, urls)))
        # link_fail holds the day a link first failed. It is marked only when it
        # is still failing a week or more later, so two runs on one day (a push
        # starts a run) cannot mark anything.
        first = {u: (d if isinstance(d, str) else today.isoformat()) for u, d in prev.get("link_fail", {}).items()}
        out["link_fail"] = {u: first.get(u, today.isoformat()) for u, st in states.items() if st == "dead"}
        week_ago = (today - datetime.timedelta(days=6)).isoformat()
        out["dead"] = sorted(u for u, d in out["link_fail"].items() if d <= week_ago)
    else:
        out["link_fail"], out["dead"] = prev.get("link_fail", {}), prev.get("dead", [])
    # a saved copy of every source page at the Internet Archive, so that a
    # page that later stops loading can still be read (pa-laws/archive.json)
    arch_path = os.path.join(d, "archive.json")
    arch = json.load(open(arch_path, encoding="utf-8")) if os.path.exists(arch_path) else {}
    if with_links:
        arch, n_look, n_ask, n_got = X.archive_all(sorted(cited), arch, today.isoformat(), look_n=(only * 10 if only else 700), save_n=(2 if only else 40))
        json.dump(arch, open(arch_path, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
        print("archive:", len(arch["saved"]), "of", len(cited), "sources have a saved copy;", n_look, "looked up,", n_ask, "asked to be saved,", n_got, "saved")
    out["archived"] = {u: arch.get("saved", {}).get(u) for u in out["link_fail"] if arch.get("saved", {}).get(u)}

    # 4. the newest findings in one list (for the map's row) and as a feed
    out["newest"] = X.newest(out, E)[:40]
    X.write_feed(os.path.join(d, "feed.xml"), X.newest(out, E), out["generated"])

    json.dump(out, open(os.path.join(d, "auto.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    failed = sum(1 for r in out["entries"].values() if r.get("err"))
    print(sum(len(r["news"]) for r in out["entries"].values()), "headlines under", sum(1 for r in out["entries"].values() if r["news"]), "of", len(E), "rundowns;",
          failed, "searches failed;", len(out["added"]), "automatic law entries;", len(out["link_fail"]), "links failing,", len(out["dead"]), "marked dead")
    if with_press and asked and failed == asked:
        sys.exit("every press search failed; auto.json keeps last week's headlines")


if __name__ == "__main__":
    a = sys.argv
    main(a[1], "--no-press" not in a, "--no-links" not in a, int(a[a.index("--only") + 1]) if "--only" in a else None)
