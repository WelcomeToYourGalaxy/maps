"""Merge the U.S. records (Worth Rises database, with addresses gathered for the map) into the worldwide payload,
so one map holds every company. A Worth Rises company whose name and country match a company already found in the
contract records becomes one record carrying both."""
import json, re, sys, unicodedata
import pycountry

src = open("/home/claude/glob/prep_global.py").read()
ns = {"re": re}
def grab(start, end):
    a = src.index(start); b = src.index(end, a); return src[a:b]
exec(grab("def norm(s):", "def pnorm"), ns)
ns["unicodedata"] = unicodedata
exec(grab("SUFFIX = ", "GROUPS = "), ns)
exec(grab("GROUPS = ", "\nCO = {}"), ns)
key, group_of = ns["key"], ns["group_of"]

G = json.load(open("/home/claude/glob/payload.json"))
W = json.load(open("/home/claude/wr/payload.json"))
SECT = G["SECT"] + ["Investors"]
WRMAP = {"Equipment": 3, "Architecture & Construction": 2, "Data & Information Systems": 4, "Programs & Labor": 7, "Healthcare": 1,
         "Food & Commissary": 0, "Investors": 15, "Personnel": 9, "Operations & Management": 8, "Transportation": 6,
         "Community Corrections": 13, "Telecom": 4, "Financial Services": 10, "Other": 14}
US_STATES = {nm for nm, g in W["REG"].items() if g.get("k") == "state"}

def cc_of(region):
    if not region: return ""
    if region in US_STATES: return "US"
    iso3 = (W["REG"].get(region) or {}).get("iso")
    if iso3:
        c = pycountry.countries.get(alpha_3=iso3)
        if c: return c.alpha_2
    return ""

WN = {w['i']: w['n'] for w in W['R']}
R = G["R"]
idx = {}
for i, r in enumerate(R):
    idx.setdefault((key(r["n"]), r["cc"]), i)

wr2c = {}
merged = 0
for wi, w in enumerate(W["R"]):
    region = w.get("r", "")
    cc = cc_of(region)
    ad = w.get("ad")
    if ad: lo = "street" if ad[6] == "street" else "zip"
    elif region in US_STATES: lo = "state"
    elif cc: lo = "country"
    else: lo = "none"
    extra = {k: w[k] for k in ("i", "h", "hs", "dv", "lb", "dt", "ac", "t", "fy", "aq", "em", "rv", "ry", "ro", "ex", "ps", "no", "w", "tk",
                                 "pa", "ch", "iv", "ow", "sc", "sd", "sl", "sf", "so", "sub", "hq", "ad") if k in w}
    extra["ac"] = w.get("ac", 0); extra["t"] = w.get("t", 4); extra["h"] = w.get("h", 0)
    wsec = [WRMAP[W["SECT"][s]] for s in w.get("sec", [])] or [14]
    k = (key(w["n"]), cc)
    if cc and k in idx:
        ci = idx[k]; r = R[ci]
        r["s"] = sorted(set(r.get("s", [])) | {"WR"})
        r["sec"] = list(dict.fromkeys(wsec + r.get("sec", [])))
        r["w"] = extra
        if ad or r.get("lo") == "country":
            r["x"], r["y"], r["lo"] = w["x"], w["y"], lo
        if region in US_STATES: r["st"] = region
        merged += 1
    else:
        ci = len(R)
        rec = {"n": w["n"], "cc": cc, "x": w["x"], "y": w["y"], "lo": lo, "s": ["WR"], "sec": wsec, "nC": 0, "w": extra}
        if ad and ad[1]: rec["ci"] = ad[1]
        if region in US_STATES: rec["st"] = region
        g = group_of(w["n"])
        if g: rec["g"] = g
        R.append(rec)
    wr2c[wi] = ci

# ownership links point at Worth Rises indices; move them onto the combined list
for r in R:
    w = r.get("w")
    if not w: continue
    for f in ("pa", "ch", "iv"):
        if f in w: w[f] = [[wr2c.get(x[0], -1) if x[0] >= 0 else -1, x[1]] for x in w[f]]
    for f in ("sc", "sd", "sl", "sf", "so"):
        if isinstance(w.get(f), dict) and "see" in w[f]: w[f] = {"see": wr2c[w[f]["see"]]}

out = dict(G)
out.update({"R": R, "SECT": SECT, "WSUBS": W["SUBS"], "TIERS": W["TIERS"], "US": W["US"], "STATES": sorted(US_STATES)})
out["CN"]["US"] = "United States"
for r in R:
    w = r.get("w")
    if w and len(r["s"]) > 1:
        r["n2"], r["n"] = r["n"], WN[w["i"]]
json.dump(out, open(sys.argv[1], "w"), separators=(",", ":"), ensure_ascii=False)
print("records", len(R), "Worth Rises", len(W["R"]), "merged into existing", merged)
