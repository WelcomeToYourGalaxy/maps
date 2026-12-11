#!/usr/bin/env python3
"""Round 83: remove records filed twice for the same episode or the same career move.

Each pair below was read in full by hand. The dropped record's source is kept on the
surviving record as an extra source (`more_src`), so no source is lost. parties.json
pointers are remapped by position (dropped -> the record kept), and every later pointer
is shifted down, the way fix_record_index.py would after a removal.

Each entry carries `check`, a phrase that must appear in the dropped record, so this
refuses to run against an array that has moved since it was written. Idempotent: a
second run finds the checks no longer match and stops without changing anything.
"""
import json, sys
CB = "/root/cb/agents/"
C = json.load(open(CB + "corruption.json")); E = json.load(open(CB + "events_gold.json")); PJ = json.load(open(CB + "parties.json"))
ARR = {"revolving_door": C["revolving_door"], "case": C["cases"], "event": E["events"]}
PAIRS = {
  "revolving_door": [
    {"drop": 60, "keep": 192, "check": "Ferguson", "why": "Roger Ferguson's move to Swiss Re and TIAA-CREF, filed twice from the same Federal Reserve History page"},
    {"drop": 262, "keep": 246, "check": "Stevens", "why": "Ibrahim Stevens's Bank of England secondment, filed twice from the same GWU profile"},
    {"drop": 218, "keep": 263, "check": "Sejko", "why": "Gent Sejko's move from Societe Generale Albania, filed twice from the Bank of Albania's own page"},
  ],
  "event": [
    {"drop": 13, "keep": 108, "check": "al-Kabir", "why": "the August 2024 decree firing Sadiq al-Kabir, filed twice from two news reports"},
    {"drop": 109, "keep": 91, "check": "Dragutanu", "why": "Dorin Dragutanu's resignation on 21 September 2015, filed twice from two news reports"},
  ],
  "case": [
    {"drop": 165, "keep": 231, "check": "Official Cash Rate", "add": "The Reserve Bank then ended embargoed lock-ups for news media and analysts.", "why": "the March 2016 cash-rate leak, filed once from the bank's statement and once from Deloitte's report"},
    {"drop": 202, "keep": 225, "check": "Farmers Bank", "why": "the Farmers Bank licence, filed once from ICIJ and once from Financial Mail"},
    {"drop": 149, "keep": 217, "check": "Global Witness", "why": "the same Global Witness investigation of the governor's London chairmanship, filed from its press release and its report"},
    {"drop": 187, "keep": 196, "check": "Future Bank", "prepend": True, "years": "2020-2021", "why": "the Bahraini money-laundering conviction of the Central Bank of Iran, filed once at first instance and once when it was upheld"},
  ],
}
for t, ps in PAIRS.items():
    for p in ps:
        if p["check"] not in json.dumps(ARR[t][p["drop"]], ensure_ascii=False) or p["check"] not in json.dumps(ARR[t][p["keep"]], ensure_ascii=False):
            sys.exit("check failed for %s %s; the arrays have moved (or this already ran). Nothing changed." % (t, p))
for t, ps in PAIRS.items():
    a = ARR[t]; n = len(a)
    for p in ps:
        d, k = a[p["drop"]], a[p["keep"]]
        ms = k.setdefault("more_src", [])
        for x in [{"t": d.get("source_title") or "source", "u": d.get("source_url")}] + d.get("more_src", []):
            if x["u"] and x["u"] != k.get("source_url") and x["u"] not in [m["u"] for m in ms]: ms.append(x)
        if p.get("add"): k["summary"] = k["summary"].rstrip() + " " + p["add"]
        if p.get("prepend"): k["summary"] = d["summary"].rstrip() + " On appeal: " + k["summary"]
        if p.get("years"): k["years"] = p["years"]
        k.setdefault("merged_from", []).append(p["why"])
    drop = {p["drop"]: p["keep"] for p in ps}
    keep_new = {}; new = []; old2new = {}
    for i, r in enumerate(a):
        if i in drop: continue
        old2new[i] = len(new); new.append(r)
    for i, kk in drop.items(): old2new[i] = old2new[kk]
    moved = 0
    for l in PJ["links"]:
        if l["record_type"] == t and l.get("record_index") is not None and l["record_index"] in old2new:
            if old2new[l["record_index"]] != l["record_index"]: moved += 1
            l["record_index"] = old2new[l["record_index"]]
    a[:] = new
    print(t, n, "->", len(a), "records;", moved, "party pointers moved")
json.dump(C, open(CB + "corruption.json", "w"), ensure_ascii=False, indent=1)
json.dump(E, open(CB + "events_gold.json", "w"), ensure_ascii=False, indent=1)
json.dump(PJ, open(CB + "parties.json", "w"), ensure_ascii=False, indent=1)
