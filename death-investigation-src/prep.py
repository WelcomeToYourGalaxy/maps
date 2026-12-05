# Prepares data/series.json and data/mm.json from the downloaded source files in data/raw/.
import json, csv, sys, os, collections
RAW = sys.argv[1]; OUT = os.path.dirname(os.path.abspath(__file__)) + "/data/"
def wb(k):
    d = json.load(open(RAW + "wb_%s.json" % k))[1]
    return {r["countryiso3code"]: [r["value"], int(r["date"])] for r in d if r["value"] is not None and r["countryiso3code"]}
def gho(k):
    d = json.load(open(RAW + "gho_%s.json" % k))["value"]; out = {}; reg = {}
    for x in d:
        if x["NumericValue"] is None: continue
        if x["SpatialDimType"] == "COUNTRY":
            if x["SpatialDim"] not in out or x["TimeDim"] > out[x["SpatialDim"]][1]: out[x["SpatialDim"]] = [x["NumericValue"], x["TimeDim"]]
        else: reg[x["SpatialDim"]] = [x["NumericValue"], x["TimeDim"]]
    return out, reg
cod, codreg = gho("SDGCODCOMPLETENESS"); ill, _ = gho("WHS10_9")
S = {"codwb": wb("SP.REG.DTHS.ZS"), "cod": cod, "codreg": codreg, "ill": ill, "birth": wb("SP.REG.BRTH.ZS"), "hom": wb("VC.IHR.PSRC.P5")}
json.dump(S, open(OUT + "series.json", "w"))
for k, v in S.items(): print(k, len(v), {i: v[i] for i in list(v)[:3]})
rows = list(csv.DictReader(open(RAW + "mm.csv", encoding="utf-8-sig")))
print(len(rows), rows[0].keys())
pts = []; tot = 0; bad = 0; yrs = collections.Counter()
for r in rows:
    try:
        la, lo = [float(x) for x in r["Coordinates"].split(",")]
        n = int(float(r["Total Number of Dead and Missing"] or 0))
    except Exception: bad += 1; continue
    tot += n; yrs[r["Incident Year"]] += n
    pts.append([round(lo, 3), round(la, 3), (r["Location of Incident"] or "")[:90], "|".join([r["Incident Date"][:10], r["Number of Dead"] or "0", r["Minimum Estimated Number of Missing"] or "0", r["Cause of Death"][:60], r["Migration Route"][:50], r["Country of Incident"][:40]]), n])
json.dump({"pts": pts, "total": tot, "n": len(pts), "bad": bad, "years": dict(yrs)}, open(OUT + "mm.json", "w"), ensure_ascii=False)
print(len(pts), tot, bad, sorted(yrs.items()))
