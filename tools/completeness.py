#!/usr/bin/env python3
"""Where the map stands, per layer and per field, measured rather than estimated.

Run this at the end of every round and paste the two tables it prints into
the round's section of HOW_TO_REACH_THEM_HANDOFF.md.  The point is not
bookkeeping: the second table is what decides which country the next round
should touch, because it separates "no contact published anywhere" from
"published and not joined yet".

    python3 -I tools/completeness.py            # the whole chart
    python3 -I tools/completeness.py --cover    # municipalities with a council, record and law
    python3 -I tools/completeness.py --quick    # layers only, no per-country
    python3 -I tools/completeness.py --record 23   # and add a row to the ledger
    python3 -I tools/completeness.py --history     # the ledger, as a table

`--record N` appends this round's figures to `tools/rounds.json` and prints
the whole ledger. Run it once at the end of every round and paste the
history table into the round's section, because a single round's chart says
where the map stands and only the ledger says whether a round moved it:
rounds five to eleven in this file added no municipal records at all, and
nothing in the file at the time said so.

QLever first and Wikidata's own service second, for the reason round
nineteen gives: WDQS has been answering `429 Aggressively rate-limiting to
1 req / min` through an outage, which makes a census of this shape
impossible, and QLever answers the same dump in milliseconds.  QLever is a
third party and its index is a dump rather than the live store, so a figure
from it is "as of that dump" and the two are spot-checked against each
other on the totals.
"""
import json, os, sys, time, urllib.parse, urllib.request

# Run from anywhere: the ledger sits beside this file and the shards above it.
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

ENDPOINTS = ["https://query.wikidata.org/sparql",
             "https://qlever.dev/api/wikidata"]
PRE = ("PREFIX wdt: <http://www.wikidata.org/prop/direct/> "
       "PREFIX wd: <http://www.wikidata.org/entity/> ")

def ask(q, tries=2):
    body = urllib.parse.urlencode({"query": PRE + q}).encode()
    last = ""
    for ep in ENDPOINTS:
        for att in range(tries):
            try:
                rq = urllib.request.Request(ep, data=body, headers={
                    "Accept": "application/sparql-results+json",
                    "Content-Type": "application/x-www-form-urlencoded",
                    "User-Agent": "HowToReachThem/1.0 (welcometoyourgalaxy.com)"})
                with urllib.request.urlopen(rq, timeout=300) as r:
                    return json.loads(r.read())["results"]["bindings"]
            except Exception as e:
                last = f"{ep}: {e}"
                # a 429 asks for a wait; anything else is tried once more then moved on
                time.sleep(2 * (att + 1))
    raise SystemExit("every endpoint refused: " + last)

def one(q):
    b = ask(q)
    return int(b[0]["n"]["value"]) if b else 0

# The layers, each by the class the chain actually resolves to. The
# second-level row that was here measured nothing and is gone: no country
# types its counties as "second-level administrative division" — they are
# counties, powiats, comarcas, each its own class — so that tier is counted
# by the body that makes its law instead, under the table.
LAYERS = [
    ("Countries",             "wd:Q6256",     True),
    ("First-level divisions", "wd:Q10864048", False),
    ("Municipalities",        "wd:Q15284",    False),
]
# the fields the panel draws, in the order a reader uses them, each with
# the keys of a muni/ record that fill the same field for the reader
FIELDS = [("Website", "w", ("u",)), ("Email", "e", ("e", "c")),
          ("Telephone", "p", ("p",)), ("Street address", "a", ("o", "a")),
          ("Lawmaking body", "b", ())]

# One query a layer: every live item with one value of each field, counted
# here. The first version asked one COUNT per layer per field, twenty-odd
# queries, and in round twenty-eight that spent a whole hour's allowance at
# QLever (which is shared with other users of the same network) before the
# chart was half drawn.
# Round thirty-one: an item typed as a former administrative unit
# (Q19953632 and below: "former municipality" and the like) is left out. It
# has no government, so no website can exist for it, and 9,327 of the
# municipalities counted as "without a website" were such items: 1,844 of
# Germany's 2,485, 1,152 of Estonia's, 879 of Switzerland's.
CENSUS = """SELECT ?x (SAMPLE(?o_) AS ?own) (SAMPLE(?i_) AS ?iso) (SAMPLE(?w_) AS ?w)
  (SAMPLE(?e_) AS ?e) (SAMPLE(?p_) AS ?p) (SAMPLE(?a_) AS ?a) (SAMPLE(?b_) AS ?b) WHERE {
  ?x wdt:P31/wdt:P279* %s . FILTER NOT EXISTS { ?x wdt:P576 ?d }
  FILTER NOT EXISTS { ?x wdt:P31/wdt:P279* wd:Q19953632 }
  OPTIONAL { ?x wdt:P298 ?o_ } OPTIONAL { ?x wdt:P17 ?c . ?c wdt:P298 ?i_ }
  OPTIONAL { ?x wdt:P856 ?w_ } OPTIONAL { ?x wdt:P968 ?e_ } OPTIONAL { ?x wdt:P1329 ?p_ }
  OPTIONAL { ?x wdt:P6375 ?a_ } OPTIONAL { ?x wdt:P194 ?b_ } } GROUP BY ?x"""

# Round forty-two: the query above has been refused by both services for
# three rounds (QLever answers 429, Wikidata's runs out of time). The same
# table from one plain list a field, each of which Wikidata's own service
# answers in a few seconds; the joining is done here.
def ids(where, tries=4):
    qid = lambda r, k: r[k]["value"].rsplit("/", 1)[-1]
    body = urllib.parse.urlencode({"query": PRE + "SELECT DISTINCT ?x ?v WHERE { %s }" % where}).encode()
    for att in range(tries):
        try:
            rq = urllib.request.Request(ENDPOINTS[0], data=body, headers={
                "Accept": "application/sparql-results+json",
                "Content-Type": "application/x-www-form-urlencoded",
                "User-Agent": "HowToReachThem/1.0 (welcometoyourgalaxy.com)"})
            with urllib.request.urlopen(rq, timeout=120) as r:
                rows = json.loads(r.read())["results"]["bindings"]
            time.sleep(1)
            return {qid(r, "x"): (qid(r, "v") if "v" in r else "") for r in rows}
        except Exception as e:
            last = e; time.sleep(8 * (att + 1))
    raise SystemExit("refused: %s (%s)" % (last, where[:90]))

def census_split(cls, own):
    inn = "?x wdt:P31/wdt:P279* %s . " % cls
    al = ids(inn)
    for gone in ("?x wdt:P576 [] . ", "?x wdt:P31/wdt:P279* wd:Q19953632 . "):
        for q in ids(inn + gone): al.pop(q, None)
    iso = ids("?x wdt:P298 ?v . ")
    land = ids(inn + "?x wdt:P17 ?v . ")
    f = {k: ids(inn + "?x wdt:%s [] . " % p) for k, p in
         (("w", "P856"), ("e", "P968"), ("p", "P1329"), ("a", "P6375"), ("b", "P194"))}
    out = {}
    for q in al:
        if own and q not in iso: continue
        # Dutch municipalities give the Kingdom (Q29999), which has no code
        out[q] = {"iso": iso.get(q) or ("NLD" if land.get(q) == "Q29999" else iso.get(land.get(q, ""), ""))}
        for k in "wepab": out[q][k] = q in f[k]
    return out

_census = {}
def census(cls, own):
    """qid -> {iso, w, e, p, a, b} for a layer. Countries are the items that
    carry an ISO code of their own, which is what leaves out the empires."""
    if cls not in _census:
        out = {}
        try:
            big = ask(CENSUS % cls, tries=1)
        except SystemExit as e:
            print("  (one big query refused, asking field by field)", file=sys.stderr)
            _census[cls] = census_split(cls, own)
            return _census[cls]
        for r in big:
            if own and "own" not in r:
                continue
            q = r["x"]["value"].rsplit("/", 1)[-1]
            out[q] = {"iso": (r.get("own") or r.get("iso") or {}).get("value", "")}
            for k in "wepab":
                out[q][k] = k in r
        _census[cls] = out
    return _census[cls]

def pairs(where, tries=4):
    """ids() for a value that can repeat: qid -> set of values."""
    body = urllib.parse.urlencode({"query": PRE + "SELECT DISTINCT ?x ?v WHERE { %s }" % where}).encode()
    for att in range(tries):
        try:
            rq = urllib.request.Request(ENDPOINTS[0], data=body, headers={
                "Accept": "application/sparql-results+json",
                "Content-Type": "application/x-www-form-urlencoded",
                "User-Agent": "HowToReachThem/1.0 (welcometoyourgalaxy.com)"})
            out = {}
            with urllib.request.urlopen(rq, timeout=150) as r:
                for b in json.loads(r.read())["results"]["bindings"]:
                    out.setdefault(b["x"]["value"].rsplit("/", 1)[-1], set()).add(b["v"]["value"].rsplit("/", 1)[-1])
            return out
        except Exception as e:
            last = e; time.sleep(8 * (att + 1))
    raise SystemExit("refused: %s (%s)" % (last, where[:90]))

def cover_table(top=25):
    """Round forty-two: of the municipalities on Wikidata, how many show a
    lawmaking body, from the record alone and with tools/local_bodies.json.
    A place counts when its class is one a rule names (subclasses included,
    `notcls` left out). `in` and `notin` are not tested: they cut a few
    dozen places, and need a walk up the map for each one."""
    law = json.load(open(os.path.join(HERE, "local_bodies.json")))["c"]
    c = census("wd:Q15284", False)
    kinds = pairs("?x wdt:P31/wdt:P279* wd:Q15284 . ?x wdt:P31 ?v . ")
    rules = sorted({k for v in law.values() for l in v["levels"] for k in l["cls"] + l.get("notcls", [])})
    up = pairs("VALUES ?v { %s } ?x wdt:P279* ?v . " % " ".join("wd:" + k for k in rules))
    per = {}
    for q, r in c.items():
        t = per.setdefault(r["iso"] or "?", [0, 0, 0, 0]); t[0] += 1
        have = set().union(*[up.get(k, set()) for k in kinds.get(q, ())]) if kinds.get(q) else set()
        hit = [l for l in law.get(r["iso"], {}).get("levels", []) if have & set(l["cls"]) and not have & set(l.get("notcls", []))]
        t[1] += r["b"]; t[2] += bool(r["b"] or hit); t[3] += bool(not hit and not r["b"] and r["iso"] in law)
    n = [sum(t[i] for t in per.values()) for i in range(3)]
    out = ["| Municipalities | Lawmaking body in the record | Shown on the page, record and law |", "| ---: | ---: | ---: |",
           "| {:,} | {:,} ({}%) | {:,} ({}%) |".format(n[0], n[1], round(100*n[1]/n[0]), n[2], round(100*n[2]/n[0])), "",
           "Most municipalities still without one:", "",
           "| Country | Municipalities | Still without | Why |", "| --- | ---: | ---: | --- |"]
    for iso, t in sorted(per.items(), key=lambda kv: kv[1][2] - kv[1][0])[:top]:
        out.append("| {} | {:,} | {:,} | {} |".format(iso, t[0], t[0]-t[2], "its class has no rule" if iso in law else "no rule for the country"))
    return "\n".join(out)

_shard = None
def shard_records():
    """Every record in muni/, by Wikidata id; empty when the folder is not
    in the checkout."""
    global _shard
    if _shard is None:
        import glob
        _shard = {}
        for f in glob.glob(os.path.join(ROOT, "muni", "[0-9]*.json")):
            _shard.update(json.load(open(f)))
    return _shard

def has(q, row, wk, mk, shards=True):
    return row[wk] or (shards and any(k in shard_records().get(q, {}) for k in mk))

def layer_table(quick=False):
    """Two figures a cell: what a reader of the page is shown (Wikidata read
    live, or the register record in muni/), and in brackets what Wikidata
    holds alone. Until round twenty-nine only the second was printed, so a
    round that shipped forty thousand register records moved nothing here."""
    rows = []
    out = ["| Layer | Units | " + " | ".join(f for f, _, _ in FIELDS) + " |",
           "| --- | ---: | " + " | ".join("---:" for _ in FIELDS) + " |"]
    for name, cls, own in LAYERS:
        c = census(cls, own)
        tot, got, cells = len(c), {}, []
        for fname, wk, mk in FIELDS:
            shown = sum(1 for q, r in c.items() if has(q, r, wk, mk))
            alone = sum(1 for r in c.values() if r[wk])
            got[fname] = (shown, alone)
            pc = lambda n: 0 if not tot else round(100 * n / tot)
            cells.append(f"{shown:,} ({pc(shown)}%)" + ("" if shown == alone else f" [{pc(alone)}%]"))
        rows.append((name, tot, got))
        out.append(f"| {name} | {tot:,} | " + " | ".join(cells) + " |")
    out.append("\nEach cell is what the page shows: Wikidata or the register record. "
               "A figure in square brackets is Wikidata alone, where the two differ.")
    return "\n".join(out), rows

def country_table(top=40):
    c = census("wd:Q15284", False)
    per = {}
    for q, r in c.items():
        if not r["iso"]: continue
        t = per.setdefault(r["iso"], {"n": 0, "w": 0, "e": 0, "p": 0, "a": 0, "w0": 0})
        t["n"] += 1; t["w0"] += r["w"]
        for _, wk, mk in FIELDS[:4]:
            t[wk] += bool(has(q, r, wk, mk))
    out = ["| Country | Municipalities | Website | Email | Telephone | Street | Without a website |",
           "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    order = sorted(per.items(), key=lambda kv: -(kv[1]["n"] - kv[1]["w"]))[:top]
    for iso, t in order:
        pc = lambda k: f"{round(100*t[k]/t['n'])}%"
        out.append(f"| {iso} | {t['n']:,} | {pc('w')} | {pc('e')} | {pc('p')} | {pc('a')} | {t['n']-t['w']:,} |")
    gap = sum(t["n"] - t["w"] for t in per.values())
    out.append(f"\nOrdered by how many municipalities still have no website. Those {len(order)} "
               f"countries hold {sum(t['n']-t['w'] for _, t in order):,} of the {gap:,} without one.")
    return "\n".join(out)

def shards():
    """What the registers have actually shipped, read off disk."""
    try:
        idx = json.load(open(os.path.join(ROOT, "muni", "index.json")))
    except Exception:
        return ("`muni/` is not in this checkout, so the register layer "
                "cannot be counted here. If the shards exist only on a local "
                "machine they are not deployed: the page fetches them from "
                "this repo.")
    recs, fields = 0, {}
    for q, v in shard_records().items():
        recs += 1
        for k in v:
            fields[k] = fields.get(k, 0) + 1
    line = ", ".join(f"{k} {v:,}" for k, v in sorted(fields.items(),
                     key=lambda kv: -kv[1]))
    return (f"Shards: {recs:,} records across "
            f"{len(idx.get('registers', idx) or [])} sources. Fields: {line}")

LEDGER = os.path.join(HERE, "rounds.json")

def municipal_fields():
    """The municipal columns for the ledger: Wikidata alone, and as shown
    on the page with the register records counted."""
    c = census("wd:Q15284", False)
    out = {"municipalities": len(c)}
    for name, (fname, wk, mk) in zip(("website", "email", "telephone", "street"), FIELDS):
        out[name] = sum(1 for r in c.values() if r[wk])
        out[name + "_shown"] = sum(1 for q, r in c.items() if has(q, r, wk, mk))
    return out

def shard_counts():
    try:
        idx = json.load(open(os.path.join(ROOT, "muni", "index.json")))
    except Exception:
        return {}, 0
    per = {k: v["shipped"] for k, v in (idx.get("counts") or {}).items()}
    return per, sum(per.values())

def record(n):
    try:
        led = json.load(open(LEDGER))
    except Exception:
        led = []
    per, tot = shard_counts()
    # what is on disk, not the sum of what each source offered: a fill's
    # record that fell on a register's is counted by its source and not written
    row = {"round": int(n), "date": time.strftime("%Y-%m-%d"),
           "shards": len(shard_records()) or tot, "registers": len(per), "per_register": per}
    row.update(municipal_fields())
    led = [r for r in led if r.get("round") != int(n)] + [row]
    led.sort(key=lambda r: r["round"])
    json.dump(led, open(LEDGER, "w"), indent=1)
    return led

def history():
    try:
        led = json.load(open(LEDGER))
    except Exception:
        return "(no ledger yet — run with --record N)"
    out = ["| Round | Date | Registers | Records in the shards | "
           "Municipal website | email | telephone | street |",
           "| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for r in led:
        m = r.get("municipalities") or 0
        pc = lambda k: (f"{round(100*r.get(k + '_shown', r.get(k, 0))/m)}%" if m else "—")
        out.append(f"| {r['round']} | {r['date']} | {r.get('registers',0)} | "
                   f"{r.get('shards',0):,} | {pc('website')} | {pc('email')} | "
                   f"{pc('telephone')} | {pc('street')} |")
    led2 = [r for r in led if r.get("shards") is not None]
    if len(led2) >= 2:
        d = led2[-1]["shards"] - led2[0]["shards"]
        n = led2[-1]["round"] - led2[0]["round"]
        if n > 0:
            out.append(f"\nAcross those {n} rounds the shards grew by {d:,} "
                       f"records, {round(d/n):,} a round. From round 29 the "
                       f"percentages count the register records as well as "
                       f"Wikidata; before it they are Wikidata alone.")
    return "\n".join(out)


def law_table():
    """Round forty: the units that now get a council (and often a head) on
    their page from tools/local_bodies.json, against those whose own record
    already names a lawmaking body (P194). "Before" is the record alone;
    "after" is the record plus the law, because the page adds the law's
    council to every unit of a listed class whose record has none."""
    law = json.load(open(os.path.join(HERE, "local_bodies.json")))
    rows, tb, ta, th = [], 0, 0, 0
    for iso, c in sorted(law["c"].items()):
        for lv in c["levels"]:
            vals = " ".join("wd:" + q for q in lv["cls"])
            # Round forty-one: rules limited to some states or provinces
            # (`in`), with places or classes left out (`notin`, `notcls`).
            # Up to three P131 hops reach a German Land from a municipality
            # through its district and Amt.
            where = ""
            if lv.get("in"):
                where += "VALUES ?s { %s } ?x wdt:P131/wdt:P131?/wdt:P131? ?s . " % " ".join("wd:" + q for q in lv["in"])
            for q in lv.get("notin", []):
                where += "FILTER NOT EXISTS { ?x wdt:P131/wdt:P131? wd:%s } FILTER(?x != wd:%s) " % (q, q)
            for q in lv.get("notcls", []):
                where += "FILTER NOT EXISTS { ?x wdt:P31/wdt:P279? wd:%s } " % q
            try:
                b = ask("SELECT (COUNT(DISTINCT ?x) AS ?n) (COUNT(DISTINCT ?y) AS ?m) WHERE { "
                        "VALUES ?k { %s } ?x wdt:P31/wdt:P279* ?k . %s FILTER NOT EXISTS { ?x wdt:P576 ?d } "
                        "OPTIONAL { ?x wdt:P194 ?b . BIND(?x AS ?y) } }" % (vals, where))
                n, m = int(b[0]["n"]["value"]), int(b[0]["m"]["value"])
            except SystemExit as e:
                rows.append(f"| {iso} | {lv['unit']} | not measured ({e}) | | |"); continue
            tb += m; ta += n; th += n if lv.get("h") else 0
            rows.append(f"| {iso} | {lv['unit']} | {n:,} | {m:,} ({100*m//max(n,1)}%) | {n:,} (100%) | {'yes' if lv.get('h') else 'council only'} |")
    head = ("| Country | Level | Units | With a lawmaking body, record alone | With one, record and law | Head added too |\n"
            "| --- | --- | ---: | ---: | ---: | --- |")
    return head + "\n" + "\n".join(rows) + f"\n| **All** | | **{ta:,}** | **{tb:,} ({100*tb//max(ta,1)}%)** | **{ta:,} (100%)** | {th:,} units |"

if __name__ == "__main__":
    argv = sys.argv[1:]
    if "--history" in argv:
        print("### The ledger, one row per round\n")
        print(history())
        raise SystemExit(0)
    rec = None
    if "--record" in argv:
        i = argv.index("--record")
        rec = argv[i+1] if len(argv) > i+1 else None
        if rec is None:
            raise SystemExit("--record needs a round number")
    if "--cover" in argv:
        print(cover_table()); raise SystemExit(0)
    if "--law" in argv:
        print("### Units given a council by their country's law\n")
        print(law_table())
        raise SystemExit(0)
    quick = "--quick" in argv
    t, rows = layer_table()
    print("### Completeness by layer and field\n")
    print(t)
    # The county tier, counted the way round eleven rebuilt it: a territory
    # or a government with a legislature, rather than anything carrying P194.
    # These two walk a very large class and are the first thing a busy
    # endpoint refuses; the chart above does not depend on them.
    try:
        terr = one("SELECT (COUNT(DISTINCT ?x) AS ?n) WHERE { "
                   "?x wdt:P31/wdt:P279* wd:Q56061 ; wdt:P194 ?b . "
                   "FILTER NOT EXISTS { ?x wdt:P576 ?d } }")
        govs = one("SELECT (COUNT(DISTINCT ?x) AS ?n) WHERE { "
                   "?x wdt:P31/wdt:P279* wd:Q7188 ; wdt:P194 ?b . "
                   "FILTER NOT EXISTS { ?x wdt:P576 ?d } }")
        print(f"\nJurisdictions of any level with a lawmaking body recorded: "
              f"{terr:,} territories and {govs:,} governments (the SUBLEG universe; "
              f"round eleven exhausted this source).")
    except SystemExit as e:
        print(f"\nJurisdictions with a lawmaking body: not counted this run ({str(e)[:90]}).")
    print(f"\n{shards()}\n")
    if not quick:
        print("### Municipalities by country, worst gaps first to work from\n")
        print(country_table())
    if rec is not None:
        record(rec)
        print("\n### The ledger, one row per round\n")
        print(history())
