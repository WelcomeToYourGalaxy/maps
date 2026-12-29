# -*- coding: utf-8 -*-
"""Adds five country series to data/series3.json (27 December 2026).
 - wjp81, wjp85: World Justice Project Rule of Law Index 2025, sub-factors 8.1 (criminal investigation system is effective) and
   8.5 (criminal system is free of corruption), as extracted for the death-investigation map (../death-investigation-src/data/extra2.json).
 - tort, theft, just: V-Dem Dataset version 16, expert codings for 2025 of v2cltort (freedom from torture by state officials),
   v2exthftps (public sector theft) and v2clacjstm (access to justice for men), extracted from the vdemdata package's vdem.RData
   into data/vdem_police_2025.csv. Stored as 5 minus the V-Dem category plus... see below: 1 is the best category and 5 the worst."""
import json, csv, os
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
x = json.load(open(HERE + "../death-investigation-src/data/extra2.json"))
out = {"wjp81": {k: [round(v[0] * 100), v[1]] for k, v in x["wjp81"].items()}, "wjp85": {k: [round(v[0] * 100), v[1]] for k, v in x["wjp85"].items()}}
rows = list(csv.DictReader(open(HERE + "data/vdem_police_2025.csv")))
for key, var in [("tort", "v2cltort_ord"), ("theft", "v2exthftps_ord"), ("just", "v2clacjstm_ord"), ("rspct", "v2clrspct_ord"), ("trnslw", "v2cltrnslw_ord"), ("excrpt", "v2excrptps_ord"), ("jucomp", "v2jucomp_ord"),
                 ("harjrn", "v2meharjrn_ord"), ("acjstw", "v2clacjstw_ord"), ("csrep", "v2csreprss_ord"), ("lginv", "v2lginvstp_ord"), ("exbribe", "v2exbribe_ord"), ("juacc", "v2juaccnt_ord")]:
    out[key] = {r["country_text_id"]: [5 - int(float(r[var])), 2025] for r in rows if r[var] not in ("", "NA", "nan") and r["country_text_id"] not in ("PSG", "SML", "ZZB")}
json.dump(out, open(HERE + "data/series3.json", "w"), separators=(",", ":"))
print({k: len(v) for k, v in out.items()})
