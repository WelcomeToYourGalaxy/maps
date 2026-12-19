#!/usr/bin/env python3
"""Cut the batch files for one pass of the OECD Watch wide rounds.

Usage: python3 build_oecdw_batches.py --rounds 49 50 --tag r49 --batches 12

Takes the events from docs/oecdw_wide_plan.json whose round is in --rounds and whose leads are
still open in docs/leads_oecdwatch.json (no already_on_map, no r48 verdict, no verdict under
--tag), keeps every event whole, groups events by country so a writer sees neighbouring events
together, and writes rounds/<tag>_batch_<N>.json in round 48's shape. Pre-extracts the deciding
sentences the way round 48's batches carried them. Ranks and removes nothing.
"""
import json, re, os, argparse, collections

S = os.path.dirname(os.path.abspath(__file__)) + "/"
ap = argparse.ArgumentParser()
ap.add_argument("--rounds", nargs="+", type=int, required=True)
ap.add_argument("--tag", required=True)
ap.add_argument("--batches", type=int, required=True)
ap.add_argument("--hints", default=None, help="json file: slug -> note for the writer")
a = ap.parse_args()

plan = json.load(open(S + "docs/oecdw_wide_plan.json"))
leads = {r["slug"]: r for r in json.load(open(S + "docs/leads_oecdwatch.json"))}
hints = json.load(open(a.hints)) if a.hints else {}
VERDICT_KEYS = ("r48", "r49", "r50", "r51", "r52", a.tag)

def is_open(r):
    return not r.get("already_on_map") and not any(r.get(k) for k in VERDICT_KEYS)

MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
PICK = [
    ("a date", re.compile(r"\b(\d{1,2} (%s) \d{4}|(%s) \d{4}|(%s) \d{1,2}, \d{4})\b" % (MONTHS, MONTHS, MONTHS))),
    ("whether it was accepted", re.compile(r"\b(accept|reject|admissib|initial assessment|merit further|"
                                           r"declin|dismiss|closed the|not to (take|pursue))", re.I)),
    ("the contact point's own finding", re.compile(r"\b(NCP|contact point)\b.{0,120}\b(found|find|conclud|determin|"
                                                   r"consider|recommend|final statement|noted|observ|stated)", re.I)),
    ("the respondent's stated role", re.compile(r"\b(subsidiar|sharehold|stake|owns?\b|owner|parent|contractor|"
                                                r"supplier|suppl(y|ied)|buyer|purchas|financ|loan|lend|invest|"
                                                r"joint venture|insur|guarant|operat(or|es|ed) the)", re.I)),
]

def sentences(text):
    text = re.sub(r"\s+", " ", text or "").strip()
    return [s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z“\"(])", text) if len(s) > 20]

def pick(text):
    out = []
    for i, s in enumerate(sentences(text)):
        why = [w for w, rx in PICK if rx.search(s)]
        if why:
            out.append({"i": i, "why": why, "sentence": s})
    return out

events = []
for e in plan["queue"]:
    if e["round"] not in a.rounds:
        continue
    open_slugs = [s for s in e["slugs"] if s in leads and is_open(leads[s])]
    if not open_slugs:
        continue
    events.append((e, open_slugs))

# group by first country, then fill batches greedily on lead count, largest groups first
groups = collections.defaultdict(list)
for e, sl in events:
    groups[(e["countries"] or ["?"])[0]].append((e, sl))
order = sorted(groups.values(), key=lambda g: -sum(len(sl) for _, sl in g))
total_leads = sum(len(sl) for _, sl in events)
# effort is per event: one research job, plus a little per extra complaint record to write
def w(item): return 1 + 0.25 * (len(item[1]) - 1)
cap_load = sum(w(x) for x in events) / a.batches + 1.5
cap_events = -(-len(events) // a.batches) + 2
cap_leads = cap_load  # name kept for the test below
bins = [[] for _ in range(a.batches)]
def load(b): return sum(w(x) for x in b)
for g in order:
    for item in sorted(g, key=lambda x: -len(x[1])):
        # keep a country's events together where the bin has room
        cand = [b for b in bins if b and (b[0][0]["countries"] or ["?"])[0] == (item[0]["countries"] or ["?"])[0]
                and load(b) + w(item) <= cap_load and len(b) < cap_events]
        if not cand:
            cand = sorted(bins, key=lambda b: (load(b), len(b)))
            cand = [b for b in cand if len(b) < cap_events] or cand
        cand[0].append(item)

TIER = plan["tier_key"]
for n, b in enumerate(bins, 1):
    el = []
    for e, sl in b:
        rec = {
            "event_key": e["event_key"], "subtitle": e["subtitle"], "countries": e["countries"],
            "year_filed": e["year_filed"], "tier": e["tier"], "tier_means": TIER[str(e["tier"])],
            "n_leads": len(sl), "these_leads_are_one_event": sl, "respondents": e["respondents"],
            "contact_points": e["ncps"], "statuses": e["statuses"], "r47_false_match": e.get("r47_false_match"),
            "leads": [],
        }
        notes = [hints[s] for s in sl if s in hints]
        if notes:
            rec["desk_notes"] = notes
        for s in sl:
            r = dict(leads[s])
            r["deciding_sentences_in_outcome"] = pick(r.get("outcome"))
            r["deciding_sentences_in_allegations"] = pick(r.get("allegations"))
            rec["leads"].append(r)
        el.append(rec)
    out = {
        "round": a.tag, "rounds_covered": a.rounds, "batch": n, "of": a.batches,
        "what": ("One batch of the OECD Watch wide rounds. Each entry below is ONE EVENT. Where it carries "
                 "more than one lead, those leads are the same event filed against different respondents - "
                 "research the event once and write ONE case, naming every complaint in cx."),
        "events": len(el), "leads": sum(x["n_leads"] for x in el),
        "countries": sorted({c for x in el for c in x["countries"]}),
        "event_list": el,
    }
    json.dump(out, open(S + "rounds/%s_batch_%d.json" % (a.tag, n), "w"), ensure_ascii=False, indent=1)
    print("batch %d: %d events, %d leads, %s" % (n, out["events"], out["leads"], ", ".join(out["countries"])[:150]))
print("total: %d events, %d leads" % (len(events), total_leads))
