#!/usr/bin/env python3
"""
Refine the coordinates behind global_sanctions.html.

What it does
------------
Most points on the map sit at a city centre or a country centre, because that is
all the sanctions list published. This script takes every listing whose address
looks more precise than where its point currently sits, asks a street geocoder
where that address is, and writes out replacement data files.

It is safe to stop it at any time (Ctrl-C) and run it again; it picks up where it
left off. Expect it to take several hours the first time.

How to run it
-------------
    cd ~/Desktop/sanctions-geocoding      (any folder you like)
    python3 refine_sanctions_geocoding.py

No pip install needed — standard library only.

When it finishes it writes a folder called `global_sanctions_data` next to the
script. Copy those files over the ones in the maps repo, in the folder of the
same name, and the map picks up the better coordinates with no other change.

Options
-------
    --rate 2.0      requests per second (default 2.0; raise only if the geocoder
                    is comfortable with it — be considerate, it is a free service)
    --limit 5000    stop after this many addresses this run
    --rebuild       skip geocoding and just rebuild the data files from
                    whatever progress has already been saved
    --check         ask the geocoder five addresses whose answers are not in
                    doubt, print what comes back, and stop. Run this first if
                    the hit rate looks wrong
    --tier city     which addresses to work on. city is the default and is where
                    the gain is; country are the ones nothing could place at all
    --retry-misses  try again on addresses recorded earlier as no match, for
                    instance after the geocoder had been refusing requests
"""

import argparse, gzip, json, math, os, queue, random, re, sys, threading, time
import unicodedata, urllib.parse, urllib.request

BASE = "https://welcometoyourgalaxy.github.io/maps/global_sanctions_data/"
SHARDS = ["sanctions", "crime", "debarment", "wanted", "special_interest", "enforcement"]
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "cache")
PROGRESS = os.path.join(HERE, "geocode_progress.jsonl")
OUTDIR = os.path.join(HERE, "global_sanctions_data")
UA = {"User-Agent": "welcometoyourgalaxy-sanctions-map/1.0 (civic education map)"}
PHOTON = "https://photon.komoot.io/api/?limit=1&q="

CITY_TYPES = {"city", "locality", "district", "county", "borough",
              "village", "town", "suburb", "municipality"}
JUNK = re.compile(
    r"\b(p\.?\s?o\.?\s*box|apt|apartment|suite|ste|floor|room|rm|unit|office|pom|kom|kv|"
    r"korp|bldg|building|block|blok|etazh|litera|lit|pod|antr|prim|kimn|bud)\b[^,;]*", re.I)


def log(*a):
    print(*a, flush=True)


def fetch(url, timeout=40):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
        return r.read()


def download_inputs():
    os.makedirs(CACHE, exist_ok=True)
    out = {}
    meta_path = os.path.join(CACHE, "meta.json")
    # Always take meta.json fresh. If the map has been rebuilt since this cache
    # was filled, the cached shards hold superseded coordinates, and rebuilding
    # from them would push stale positions back onto the map.
    live = None
    try:
        live = json.loads(fetch(BASE + "meta.json").decode("utf-8"))
    except Exception as e:
        log("could not check for a newer build (%s) — using what is cached" % e)
    if live is not None:
        old = None
        if os.path.exists(meta_path):
            try:
                old = json.load(open(meta_path, encoding="utf-8"))
            except Exception:
                old = None
        def fp(m): return (m or {}).get("stamp") or (m or {}).get("built")
        if old is not None and fp(old) != fp(live):
            log("the map has been rebuilt since this cache was filled (%s);"
                " clearing it so this run works from the current data" % fp(live))
            for name in SHARDS:
                f = os.path.join(CACHE, name + ".json.gz")
                if os.path.exists(f):
                    os.remove(f)
        open(meta_path, "w", encoding="utf-8").write(json.dumps(live, ensure_ascii=False))
    out["meta"] = json.load(open(meta_path, encoding="utf-8"))
    for name in SHARDS:
        p = os.path.join(CACHE, name + ".json.gz")
        if not os.path.exists(p):
            log("downloading %s.json.gz" % name)
            try:
                open(p, "wb").write(fetch(BASE + name + ".json.gz", timeout=600))
            except Exception as e:
                log("  could not download %s (%s) — skipping it" % (name, e))
                continue
        try:
            out[name] = json.loads(gzip.decompress(open(p, "rb").read()).decode("utf-8"))
        except Exception as e:
            log("  %s is unreadable (%s); delete cache/ and run again" % (name, e))
            sys.exit(1)
    return out


def norm(s):
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", s)).strip()


def clean(a):
    s = re.sub(r"\([^)]*\)", " ", a)
    s = JUNK.sub(" ", s)
    s = re.sub(r"\b\d{4,6}\b", " ", s)
    s = re.sub(r"[№#]", "", s)
    s = re.sub(r"\s*,\s*", ", ", s)
    s = re.sub(r"(,\s*)+", ", ", s)
    return re.sub(r"\s{2,}", " ", s).strip(" ,;-")


def tail(a, n=2):
    segs = [x.strip() for x in re.split(r"[,\n]", a)
            if x.strip() and not re.fullmatch(r"[\d\s\-/.]+", x.strip())]
    return ", ".join(segs[-n:]) if segs else a


def ask(text, rate_lock):
    """One geocoder call. Returns (status, feature). status is 'ok' when the
    geocoder answered — feature may still be None, meaning it knows of no such
    place — or 'err' when the request itself failed, which is not the address's
    fault and must be tried again rather than written off."""
    last = ""
    for attempt in range(4):
        with rate_lock:
            pass
        try:
            raw = fetch(PHOTON + urllib.parse.quote(text[:200]), timeout=30)
            feats = json.loads(raw).get("features") or []
            return ("ok", feats[0] if feats else None)
        except Exception as e:
            last = str(e)
            if "429" in last or "503" in last or "403" in last:
                time.sleep(4 + attempt * 6 + random.random() * 2)
            else:
                time.sleep(1 + attempt)
    return ("err", None)


class Pacer:
    """Lets through at most `rate` calls a second, across all threads."""
    def __init__(self, rate):
        self.gap = 1.0 / max(0.2, rate)
        self.lock = threading.Lock()
        self.next = time.time()

    def __enter__(self):
        with self.lock:
            now = time.time()
            if now < self.next:
                time.sleep(self.next - now)
            self.next = max(now, self.next) + self.gap

    def __exit__(self, *a):
        return False


def targets_from(data, tier="all"):
    """Every address whose point is not already street level, with its countries.

    Ordered by what stands to gain most: an address already resolved to a city
    usually carries a street that a geocoder can find, so those come first. An
    address sitting on a country centre is there because nothing could resolve
    it, and most of those are post-office boxes and descriptions, so they come
    last."""
    want, best = {}, {}
    for name in SHARDS:
        for r in data.get(name) or []:
            if r[2] == 0 or not r[6]:
                continue
            ccs = [c.strip().upper() for c in (r[10] or "").split(";") if c.strip()]
            want.setdefault(r[6], set()).update(ccs)
            best[r[6]] = min(best.get(r[6], 9), r[2])
    # 1 = city, 2 = state or province, 3 = country only
    keep = {"city": {1}, "state": {2}, "country": {3}, "all": {1, 2, 3}}[tier]
    rank = {1: 0, 2: 1, 3: 2}
    out = [(a, sorted(c)) for a, c in want.items() if best.get(a, 9) in keep]
    return sorted(out, key=lambda t: rank.get(best.get(t[0], 9), 9))


def progress_lines():
    """Every line of the progress record, whether it is plain or gzipped. The
    gzipped copy is what gets committed; the plain one is what a run appends to."""
    for path, opener in ((PROGRESS + ".gz", lambda f: gzip.open(f, "rt", encoding="utf-8")),
                         (PROGRESS, lambda f: open(f, encoding="utf-8"))):
        if os.path.exists(path):
            with opener(path) as fh:
                for line in fh:
                    yield line


def geocode_all(data, rate, limit, tier="all", retry_misses=False):
    done, errs, miss = set(), 0, 0
    if True:
        for line in progress_lines():
            try:
                r = json.loads(line)
            except Exception:
                continue          # a half-written last line, from a crash
            st = r.get("s")
            if st == "err":
                errs += 1         # a failed request: always worth another go
                continue
            if st == "miss":
                miss += 1
                if retry_misses:
                    continue
            done.add(r["a"])
    todo = [t for t in targets_from(data, tier) if t[0] not in done]
    if limit:
        todo = todo[:limit]
    log("%d addresses to look up (%d already settled, %d failed requests to retry%s)"
        % (len(todo), len(done), errs, ", %d earlier misses being retried" % miss if retry_misses else ""))
    if not todo:
        return
    pacer = Pacer(rate)
    q = queue.Queue()
    for t in todo:
        q.put(t)
    fh = open(PROGRESS, "a", encoding="utf-8")
    lock = threading.Lock()
    counts = {"street": 0, "city": 0, "miss": 0, "failed": 0}
    t0 = time.time()

    def accept(f, ccs, qn, want_street):
        p = f["properties"]
        cc = (p.get("countrycode") or "").upper()
        if ccs and cc and cc not in ccs:
            return None
        t = p.get("type", "")
        c = f["geometry"]["coordinates"]
        if want_street and t in ("house", "street"):
            street = norm(p.get("street") or p.get("name") or "")
            if p.get("housenumber") or (street and len(street) > 4 and street in qn):
                return (round(c[1], 6), round(c[0], 6), 0)
            return None
        if t in CITY_TYPES:
            return (round(c[1], 6), round(c[0], 6), 1)
        return None

    def worker():
        while True:
            try:
                addr, ccs = q.get_nowait()
            except queue.Empty:
                return
            rec = {"a": addr, "s": "miss"}
            cq = clean(addr)
            qn = norm(cq)
            st, f = ask(cq, pacer) if cq else ("ok", None)
            hit = accept(f, ccs, qn, True) if f else None
            if hit is None and f:
                hit = accept(f, ccs, qn, False)
            if hit is None:
                st2, f2 = ask(tail(cq or addr, 2), pacer)
                if st2 == "err":
                    st = "err"
                if f2:
                    hit = accept(f2, ccs, qn, False)
            if hit:
                rec.update(s="ok", lat=hit[0], lon=hit[1], q=hit[2])
            elif st == "err":
                rec["s"] = "err"
            with lock:
                fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
                fh.flush()        # a pulled cable then costs one line, not two hundred
                if rec["s"] == "ok":
                    counts["street" if rec["q"] == 0 else "city"] += 1
                elif rec["s"] == "err":
                    counts["failed"] += 1
                else:
                    counts["miss"] += 1
                n = sum(counts.values())
                if n % 100 == 0:
                    el = time.time() - t0
                    left = (len(todo) - n) * el / max(1, n)
                    log("  %d/%d  street %d  city %d  no match %d  request failed %d  ~%d min left"
                        % (n, len(todo), counts["street"], counts["city"],
                           counts["miss"], counts["failed"], left / 60))
                    if n >= 300 and counts["failed"] > n * 0.5:
                        log("  more than half the requests are failing. The geocoder is"
                            " probably refusing this volume. Stop with Ctrl-C, wait an"
                            " hour, and start again with --rate 0.5 — nothing is lost.")

    threads = [threading.Thread(target=worker, daemon=True) for _ in range(3)]
    for t in threads:
        t.start()
    try:
        while any(t.is_alive() for t in threads):
            time.sleep(1)
    except KeyboardInterrupt:
        log("\nstopping — progress is saved, run the script again to carry on")
    fh.flush()
    fh.close()
    log("this run: street %d, city %d, no match %d, request failed %d"
        % (counts["street"], counts["city"], counts["miss"], counts["failed"]))


def haversine(a, b, c, d):
    R = 6371.0
    p = math.radians
    return 2 * R * math.asin(math.sqrt(
        math.sin((p(c) - p(a)) / 2) ** 2 +
        math.cos(p(a)) * math.cos(p(c)) * math.sin((p(d) - p(b)) / 2) ** 2))


def rebuild(data):
    better = {}
    for line in progress_lines():
        try:
            r = json.loads(line)
            if r.get("s") == "ok":
                better[r["a"]] = (r["lat"], r["lon"], r["q"])
        except Exception:
            pass
    if not better:
        log("nothing geocoded yet — nothing to rebuild")
        return
    os.makedirs(OUTDIR, exist_ok=True)
    moved = improved = 0
    gain = {}
    prec = [0] * len(data["meta"]["prec"])
    for name in SHARDS:
        rows = data.get(name)
        if rows is None:
            continue
        for r in rows:
            b = better.get(r[6])
            # Only take a result that lands in a finer band. A town-level answer
            # for a point already at its town is not an improvement: it swaps one
            # gazetteer's idea of the centre for another's, and a same-name town
            # elsewhere in the country would pass unnoticed.
            if b and b[2] < r[2]:
                if haversine(r[0], r[1], b[0], b[1]) > 0.05:
                    moved += 1
                improved += 1
                gain[(r[2], b[2])] = gain.get((r[2], b[2]), 0) + 1
                r[0], r[1], r[2] = round(b[0], 5), round(b[1], 5), b[2]
            prec[r[2]] += 1
        blob = json.dumps(rows, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
        open(os.path.join(OUTDIR, name + ".json.gz"), "wb").write(gzip.compress(blob, 9))
        log("wrote %s.json.gz (%d rows)" % (name, len(rows)))
    meta = data["meta"]
    meta["precnt"] = prec
    open(os.path.join(OUTDIR, "meta.json"), "w", encoding="utf-8").write(
        json.dumps(meta, separators=(",", ":"), ensure_ascii=False))
    log("wrote meta.json")
    labels = [x[0] for x in data["meta"]["prec"]]
    log("\n%d listings moved to a finer band" % improved)
    for (a, b2) in sorted(gain):
        log("   %-18s -> %-18s %6d" % (labels[a].lower(), labels[b2].lower(), gain[(a, b2)]))
    log("%d of them moved more than 50 m" % moved)
    log("precision now: " + ", ".join(
        "%d %s" % (prec[i], data["meta"]["prec"][i][0].lower()) for i in range(len(prec))))
    log("\nCopy everything in:\n  %s\ninto the maps repo folder global_sanctions_data/ and commit." % OUTDIR)


def check():
    """Ask the geocoder a few addresses whose answers are not in doubt. If these
    come back empty, the problem is the geocoder refusing us, not the data."""
    tests = ["10 Downing Street, London",
             "1600 Pennsylvania Avenue, Washington",
             "Via Giovanni Lavaggi 152, Augusta, Siracusa",
             "Praca dos Tres Poderes, Brasilia",
             "Alexanderplatz 1, Berlin"]
    pacer = Pacer(1.0)
    ok = err = empty = 0
    for t in tests:
        st, f = ask(t, pacer)
        if st == "err":
            err += 1
            log("  FAILED   %s" % t)
        elif not f:
            empty += 1
            log("  no match %s" % t)
        else:
            ok += 1
            p = f["properties"]
            c = f["geometry"]["coordinates"]
            log("  found    %-46s -> %s, %s  (%s)"
                % (t, round(c[1], 4), round(c[0], 4), p.get("type")))
    log("")
    if err:
        log("%d of %d requests did not get through. The geocoder is refusing us;"
            " waiting an hour and running with --rate 0.5 is the fix." % (err, len(tests)))
    elif ok >= 3:
        log("The geocoder is answering normally. A low hit rate is then the"
            " addresses, not the connection.")
    else:
        log("The geocoder answered but found nothing, which is unexpected for"
            " these five. Something has changed at its end.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rate", type=float, default=1.0, help="requests per second (default 1)")
    ap.add_argument("--limit", type=int, default=0, help="stop after this many addresses")
    ap.add_argument("--tier", default="city", choices=["city", "state", "country", "all"],
                    help="which addresses to work on. city (the default) is where"
                         " the gain is: those already resolve to a town, so the"
                         " street often resolves too. country are the ones nothing"
                         " could place, mostly post-office boxes")
    ap.add_argument("--retry-misses", action="store_true",
                    help="try again on addresses recorded earlier as no match")
    ap.add_argument("--rebuild", action="store_true", help="rebuild data files only")
    ap.add_argument("--check", action="store_true",
                    help="ask the geocoder five known addresses and stop")
    args = ap.parse_args()
    if args.check:
        check()
        return
    data = download_inputs()
    if not args.rebuild:
        geocode_all(data, args.rate, args.limit, args.tier, args.retry_misses)
    rebuild(data)


if __name__ == "__main__":
    main()
