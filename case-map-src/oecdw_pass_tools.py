#!/usr/bin/env python3
"""Tools for running an OECD Watch pass: collision check between writers and checkers, a
completeness audit of verdicts, and the lead-file bookkeeping after the merge.

  python3 oecdw_pass_tools.py collide --tag r49 --kind out     # before dispatching checkers
  python3 oecdw_pass_tools.py audit   --tag r49 --kind chk     # every lead has exactly one verdict
  python3 oecdw_pass_tools.py book    --tag r49 --label "round 49-50" [--write]

Ranks and removes nothing. "book" writes a verdict under the pass tag for every lead the pass
touched, and sets already_on_map to the case id on a conversion or a link, as round 47 and round 48
did, so the open-queue count falls honestly.
"""
import json, glob, re, os, math, argparse, collections, unicodedata

S = os.path.dirname(os.path.abspath(__file__)) + "/"
VERDICTS = {"case", "already_on_map", "drop", "unresolved"}

def files(tag, kind):
    fs = glob.glob(S + "rounds/%s_%s_*.json" % (tag, kind))
    return sorted(fs, key=lambda f: int(re.findall(r"_(\d+)\.json$", f)[0]) if re.findall(r"_(\d+)\.json$", f) else 0)

def batchno(f):
    m = re.findall(r"_(\d+)\.json$", f); return int(m[0]) if m else None

def base():
    s = open(S + "base.html", encoding="utf-8").read(); d = json.JSONDecoder()
    i = s.index("window.CASES = ") + 15; C = d.raw_decode(s[i:])[0]
    j = s.index("window.CMP = ") + 13; M = d.raw_decode(s[j:])[0]
    return C, M

def norm(t):
    t = unicodedata.normalize("NFKD", t or "").encode("ascii", "ignore").decode()
    return " ".join(re.sub(r"[^a-z0-9]+", " ", t.lower()).split())

def km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 12742 * math.asin(math.sqrt(h))

def collide(tag, kind):
    C, M = base()
    new = []
    for f in files(tag, kind):
        d = json.load(open(f))
        for c in d.get("cases", []):
            new.append((batchno(f), c))
    ids = collections.Counter(c["id"] for _, c in new)
    print("new cases:", len(new))
    for k, n in ids.items():
        if n > 1: print("SAME ID in two files:", k)
    existing = {c["id"]: c for c in C}
    for b, c in new:
        if c["id"] in existing: print("ID ALREADY ON MAP:", c["id"], "(batch %s)" % b)
    # near-ids and near coordinates, new against new and new against existing
    pool = [(("b%s" % b), c) for b, c in new] + [("map", c) for c in C]
    for i, (b1, c1) in enumerate(pool[:len(new)]):
        t1 = set(norm(c1["id"].replace("-", " ")).split())
        for b2, c2 in pool[i + 1:]:
            if c2 is c1: continue
            try: dist = km((c1["lat"], c1["lng"]), (c2["lat"], c2["lng"]))
            except Exception: dist = 1e9
            t2 = set(norm(c2["id"].replace("-", " ")).split())
            shared = t1 & t2 - {"mine", "plant", "coal", "dam", "oil", "gas", "the", "and", "of"}
            if dist < 25 or len(shared) >= 2:
                print("CHECK %-5s %-45s ~ %-5s %-45s %6.0f km  shared=%s" % (b1, c1["id"][:45], b2, c2["id"][:45], dist, sorted(shared)[:4]))
    # one complaint claimed by two files
    claims = collections.defaultdict(set)
    for f in files(tag, kind):
        d = json.load(open(f)); b = batchno(f)
        for c in d.get("cases", []):
            for h in c.get("cx", []): claims[h[1]].add((b, c["id"]))
        for x in d.get("complaints", []):
            for cs in x.get("cs", []): claims[x["k"].split(":", 1)[-1]].add((b, cs))
        for x in d.get("complaint_links", []): claims[x["k"].split(":", 1)[-1]].add((b, x["cs"]))
    for k, v in claims.items():
        if len({cs for _, cs in v}) > 1: print("ONE COMPLAINT, TWO CASES:", k, sorted(v))

def audit(tag, kind):
    want = {}
    for f in files(tag, "batch"):
        for e in json.load(open(f))["event_list"]:
            for s in e["these_leads_are_one_event"]: want[s] = (batchno(f), e["event_key"])
    got = collections.defaultdict(list)
    for f in files(tag, kind):
        for e in json.load(open(f)).get("events", []):
            v = e.get("verdict")
            if v not in VERDICTS: print("BAD VERDICT %r in %s on %s" % (v, os.path.basename(f), e.get("event_key")))
            for s in e.get("leads", []): got[s].append((batchno(f), v, e.get("case_id")))
    miss = [s for s in want if s not in got]
    extra = [s for s in got if s not in want]
    dup = {s: v for s, v in got.items() if len(v) > 1}
    print("leads in batches: %d, with a verdict: %d, missing: %d, not in batches: %d, more than one verdict: %d"
          % (len(want), len([s for s in want if s in got]), len(miss), len(extra), len(dup)))
    for s in miss: print("  MISSING", want[s], s)
    for s in extra: print("  EXTRA", s)
    for s, v in dup.items(): print("  DUP", s, v)
    c = collections.Counter(v[0][1] for v in got.values())
    print("by verdict (leads):", dict(c))

def book(tag, label, write):
    leads = json.load(open(S + "docs/leads_oecdwatch.json")); by = {r["slug"]: r for r in leads}
    C, _ = base(); ids = {c["id"] for c in C}
    n = collections.Counter()
    for f in files(tag, "chk"):
        b = batchno(f)
        for e in json.load(open(f)).get("events", []):
            v = e.get("verdict"); cid = e.get("case_id")
            for s in e.get("leads", []):
                r = by.get(s)
                if r is None: print("no lead", s); continue
                if v in ("case", "already_on_map"):
                    if cid not in ids: print("NOT ON MAP after merge:", cid, s); continue
                    r["already_on_map"] = cid
                    r[tag] = "converted in %s (batch %d): %s" % (label, b, "new case" if v == "case" else "attached to a case already on the map")
                elif v == "drop":
                    r[tag] = "dropped in %s (batch %d), fails %s: %s" % (label, b, e.get("fails") or "?", (e.get("why") or "").strip())
                else:
                    r[tag] = "unresolved in %s (batch %d), requeued: %s" % (label, b, (e.get("why") or "").strip())
                n[v] += 1
    print(dict(n))
    open_ = [r for r in leads if not r.get("already_on_map") and not any(
        r.get(k) and not str(r.get(k)).startswith("unresolved") for k in ("r48", "r49", "r51"))]
    print("open after this pass:", len(open_))
    if write:
        json.dump(leads, open(S + "docs/leads_oecdwatch.json", "w"), ensure_ascii=False, indent=1)
        print("wrote docs/leads_oecdwatch.json")

ap = argparse.ArgumentParser(); ap.add_argument("cmd"); ap.add_argument("--tag", required=True)
ap.add_argument("--kind", default="chk"); ap.add_argument("--label", default=""); ap.add_argument("--write", action="store_true")
a = ap.parse_args()
{"collide": lambda: collide(a.tag, a.kind), "audit": lambda: audit(a.tag, a.kind),
 "book": lambda: book(a.tag, a.label, a.write)}[a.cmd]()
