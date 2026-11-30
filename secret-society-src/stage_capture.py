#!/usr/bin/env python3
"""Stage the 'Planted, bought or captured' records as leads in this map's own format.

Source: the cases layer the capture bolt-on read from the culprits-tiles-more repo.
Destination: data/candidates.json, as leads at status 'discovered' — found
mechanically, locator and verbatim excerpt captured, nobody has read them.
build.py does not read that file, so nothing here reaches the map until it has
been written up as a full record and merged.

Nothing is filtered. inf and bk are derived mechanically from each record's own
'working for or tied to' and 'branch' fields and are marked unverified; where the
record carries nothing to derive from, the field is left null and flagged so the
owner can set it. No record's text is rewritten.

Run: python3 stage_capture.py <cases.geojson> <data/candidates.json>
"""
import json, sys, re, hashlib, collections

src, dest = sys.argv[1], sys.argv[2]

TIER_SHORT = {
    "Convicted, or found by a court": "court conviction or finding",
    "Found by an official inquiry": "official inquiry finding",
    "Named in opened secret-police or spy-service files": "named in opened secret-police or spy-service files",
    "Admitted by the person, or by the side that paid or ran them": "admitted",
    "Held office and worked for a spy service or secret police (Wikidata)": "held office and worked for a spy service (Wikidata join)",
    "Documented ties, funding, or laws written for them": "documented ties, funding or laws written",
    "Settled bribery charges with a regulator (often without admitting or denying)": "settled bribery charges with a regulator",
    "Charged or alleged, not proven": "charged or alleged, not proven",
}

# who is infiltrating — matched against the record's own 'working for or tied to' / 'spy service or role' / 'part'
INF = [
    ("crime", r"paramilitar|death squad|\bauc\b|cartel|mafia|mafios|camorra|'?ndranghet|cosa nostra|clan\b|organised crime|organized crime|traffick|\bgang\b|yakuza|triad|bratva|sinaloa|comando vermelho|pcc\b"),
    ("state", r"stasi|secret police|spy service|intelligence|\bkgb\b|\bgru\b|\bsvr\b|\bcia\b|\boss\b|\bfbi\b|mossad|\bmi5\b|\bmi6\b|secret intelligence service|gestapo|securitate|\bstb\b|\bsb\b\b|\bavh\b|darzhavna sigurnost|state security|foreign (?:state|government)|embassy|consulate|\bspy\b|informant|informer|agent of"),
    ("corp", r"\bcompany|companies|\bfirm\b|corporat|contractor|bribery|\bfcpa\b|supplier|concession|\bbank\b.*\bltd|industry"),
    ("movement", r"armed group|militant|insurgent|guerrill|political party|\bparty\b|movement|militia|rebel"),
    ("money", r"\bbank\b|banking|financ|lender|creditor"),
    ("faith", r"church|religio|evangel|islamist|\bsect\b|mission"),
    ("lodge", r"masonic|freemason|lodge\b|\bp2\b|propaganda due|opus dei"),
    ("elite", r"elite network|club\b|fraternit|old boys"),
]
BK = {"lawmaking": "legis", "courts": "court", "company": "company", "ruling and running": "cabinet"}
# 'other office' and 'no office recorded' map to nothing: left null and flagged.

def derive_inf(p):
    hay = " ".join(str(p.get(k) or "") for k in
                   ("working for or tied to", "spy service or role", "part", "category", "section")).lower()
    if not hay.strip():
        return None, "no field to derive the infiltrator from"
    for val, pat in INF:
        if re.search(pat, hay):
            return val, None
    return None, "the record's own wording matched no infiltrator class"

def derive_bk(p):
    br = p.get("branch")
    if br in BK:
        note = None
        if br == "ruling and running":
            note = "branch 'ruling and running' derived to cabinet; may be exec or security instead"
        return BK[br], note
    if br == "other office":
        return None, "branch 'other office' names no body this map codes"
    return None, "the record names no infiltrated body (branch 'no office recorded')"

def locator(p):
    bits = []
    for k in ("sources", "Wikipedia", "Wikidata", "IPN entry", "SEC release", "DOJ list"):
        v = p.get(k)
        if v: bits.append(str(v).strip())
    if p.get("source"): bits.insert(0, str(p["source"]).strip())
    if p.get("years"): bits.append("years as the record gives them: " + str(p["years"]))
    elif p.get("year"): bits.append("year as the record gives it: " + str(p["year"]))
    if p.get("placed at"): bits.append("placed at " + str(p["placed at"]))
    return " | ".join(bits) or "no locator in the source record"

def excerpt(p):
    for k in ("what the record says", "summary", "what the records say (IPN)", "note"):
        v = p.get(k)
        if v and str(v).strip(): return str(v).strip()
    return ""

# --- the map's held cases, for a mechanical duplicate flag only ---
held = json.load(open("/home/claude/maps/secret-society-src/data/cases.json", encoding="utf8"))
STOP = set("the a an of and in for to on at by with de la el los las von van der den il le les".split())
def toks(s): return set(w for w in re.findall(r"[a-z0-9']+", (s or "").lower()) if len(w) > 2 and w not in STOP)
heldidx = [toks(h.get("n")) | toks(h.get("rank")) | toks(h.get("who")) for h in held]

gj = json.load(open(src, encoding="utf8"))
feats = gj["features"]
out, stats = [], collections.Counter()

for f in feats:
    p = f["properties"]
    tier = p.get("group")
    inf, infnote = derive_inf(p)
    bk, bknote = derive_bk(p)
    ex = excerpt(p)
    t = toks(p.get("name")) | toks(p.get("working for or tied to"))
    best = max((len(t & h) / max(1, len(t | h)) for h in heldidx), default=0) if t else 0
    dup = best >= 0.30

    flags = [x for x in (infnote, bknote) if x]
    if not ex: flags.append("the source record carries no text to quote")
    note = ("Staged from the 'Planted, bought or captured' layer on 2026-11-29. Proof tier as that "
            "layer recorded it: " + TIER_SHORT.get(tier, str(tier)) + ". "
            "inf and bk below were derived mechanically from the record's own fields and are "
            "unverified; the record has not been read against its sources and no narrative has been "
            "written. Not a case.")
    if flags: note += " Needs a decision: " + "; ".join(flags) + "."
    if dup: note += " Mechanical name overlap with a held record (%.2f) — read before believing it." % best

    rec = {
        "id": "capture-" + hashlib.sha1((str(p.get("name")) + str(tier)).encode("utf8")).hexdigest()[:12],
        "sha": hashlib.sha1(json.dumps(p, sort_keys=True, ensure_ascii=False).encode("utf8")).hexdigest()[:12],
        "symbol": locator(p),
        "excerpt": ex,
        "title": str(p.get("name") or "").strip(),
        "country": str(p.get("citizenship") or p.get("country") or "").split(";")[0].strip(),
        "inf": inf,
        "bk": bk,
        "status": "duplicate_suspect" if dup else "discovered",
        "note": note,
    }
    out.append(rec)
    stats[tier] += 1
    stats["_inf_" + str(inf)] += 1
    stats["_bk_" + str(bk)] += 1
    if dup: stats["_dup"] += 1

d = json.load(open(dest, encoding="utf8"))
have = {c.get("id") for c in d["candidates"]}
added = [r for r in out if r["id"] not in have]
# keep one row per distinct id within the new batch too
seen, batch = set(), []
for r in added:
    if r["id"] in seen: stats["_collapsed_identical_id"] += 1; continue
    seen.add(r["id"]); batch.append(r)
d["candidates"].extend(batch)
json.dump(d, open(dest, "w", encoding="utf8"), ensure_ascii=False, indent=1)

print("source records:", len(feats))
print("staged as leads:", len(batch))
for k, v in sorted(stats.items()):
    print("  %-78s %d" % (k, v))
print("candidates.json now holds:", len(d["candidates"]))
