# -*- coding: utf-8 -*-
"""Reports from April 2023 on, which UFOSINT does not have. Writes data/recent.json.
NUFORC: the list of reports to 7 March 2026 collected by github.com/christopherrobin/nuforc-scraper (MIT). Only the date, place, shape and number of each
report are used, not the witness's words. Placed by town name with the rules of locate.py.
GEIPAN: the French space agency's own export of its published cases, which has coordinates.
Run: python3 recent.py <nuforc-results.json> <export_cas.xlsx> <cities500.json> <zips.json>, before rates.py"""
import collections as C, json, os, re, sys
import openpyxl
from regions import region, key
from locate import load, find, nuforc
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"; A = sys.argv; FROM = "2023-04-01"
CLASS = {"A": "Identified", "B": "Probably identified", "C": "Too little information", "D": "Not identified after inquiry"}
load(A[3], A[4]); nuforc(A[1]); T = C.defaultdict(list); N = C.Counter(); why = C.Counter(); miss = C.Counter()
def spot(x):
    c = {y for y in region(x["country"]) if not y[1]}; g = {y for y in region(x["state"]) if y[1] and y[0] in {z[0] for z in c}} or c
    t, far = find(re.sub(r"\(.*?\)|;.*", " ", x["city"] or ""), g) if g else ([], 0)
    return t[0] if t and t[0][0] >= .9 and far <= 50 else None
for x in json.load(open(A[1])):
    m = re.match(r"(\d\d)/(\d\d)/(\d{4})", x["occurredAt"] or "")
    if not m: continue
    d = m[3] + "-" + m[1] + "-" + m[2]
    if not FROM <= d <= "2026-03-07": continue
    N["nuforc"] += 1; t = spot(x)
    if not t: why[x["country"]] += 1; miss[x["city"], x["state"], x["country"]] += 1; continue
    N["nuforc placed"] += 1; name = ", ".join(str(v).strip() for v in (x["city"], x["state"], x["country"]) if v)
    T[round(t[1], 4), round(t[2], 4)].append(["n" + x["id"], d, name, x["shape"] or "", x["explanation"] or ""])
w = openpyxl.load_workbook(A[2], read_only=True).active.iter_rows(values_only=True); h = next(w)
for r in w:
    r = dict(zip(h, r)); m = re.match(r"(\d\d)/(\d\d)/(\d{4})", str(r["Date d'observation"] or ""))
    if not m or m[3] + "-" + m[2] + "-" + m[1] < FROM: continue
    N["geipan"] += 1; la, lo = r["Latitude"], r["Longitude"]
    if not la and not lo: continue
    N["geipan placed"] += 1
    T[round(float(la), 4), round(float(lo), 4)].append(["g" + r["ID Etude de Cas"], m[3] + "-" + m[2] + "-" + m[1], re.sub(r"\s*\d\d\.\d\d\.\d{4}.*$", "", r["Titre du Cas"]), "", CLASS.get(str(r["Classification"])[:1], "")])
print({str(k): v for k, v in N.items()}, "spots", len(T), why.most_common(12)); print(miss.most_common(40))
json.dump({"n": N["nuforc placed"] + N["geipan placed"], "nuforc": N["nuforc"], "geipan": N["geipan"], "last": max(q[1] for v in T.values() for q in v), "at": [[a, b, sorted(v, key=lambda q: q[1], reverse=True)] for (a, b), v in sorted(T.items())]}, open(HERE + "data/recent.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
