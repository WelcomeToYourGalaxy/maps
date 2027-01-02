# -*- coding: utf-8 -*-
"""Figures for "Colour the markers by" and "Size the markers by". Every number here is already in the entry it belongs to, with its source there.
cash: dollars a year, only for bodies whose own yearly money is known. A whole agency's budget is left out, as is money spent by visitors.
sz:   size score, 3 to 15, from people and yearly money. Missing when neither is known.
inf:  influence score, 3 to 15, the sum of reach, powers and attention, each 1 to 5."""
CASH = {"nuforc": 60000, "mufon": 529278, "cufos": 49999, "scu": 49999, "galileo": 1e6, "sol": 1650027, "aawsap": 4.4e6, "gaia": 99e6, "roswellmus": 2496139, "condon": 250000, "fufor": 22000, "aether": 857139, "unarius": 175758, "csi": 1333904, "asa": 59000}
TEXT = {"nuforc": "At most $60,000 a year", "cufos": "Under $50,000 a year", "scu": "Under $50,000 a year", "galileo": "About $1 million a year", "aawsap": "$4.4 million a year on average", "condon": "About $250,000 a year", "fufor": "About $22,000 a year", "aether": "$857,139 in about 2019", "csi": "$1.3 million in about 2014", "asa": "About $59,000 a year"}
AUD = {"c2c", "gaia", "newsnation", "history"}                 # a published audience of 500,000 or more
LAW = {"p_rogers", "p_turner", "p_reid", "p_luna", "p_burchett", "p_schumer", "p_rounds", "p_burlison", "p_gillibrand", "p_hellyer", "p_gairy", "p_hamada", "p_kirkpatrick", "p_stratton", "p_ruppelt"}   # lawmakers, ministers and heads of official programmes, serving or former
step = lambda v, s: 1 + sum(v >= x for x in s)
def add(E):
    D = {q["k"]: q for q in E}; miss = (set(CASH) | AUD | LAW) - set(D); assert not miss, miss
    for q in E:
        q["cash"] = CASH.get(q["k"])
        if q["k"] in TEXT: q["ct"] = TEXT[q["k"]]
        p = [step(q["ppl"], (10, 50, 250, 1000))] if q["ppl"] else []; m = [step(q["cash"], (5e4, 5e5, 5e6, 5e7))] if q["cash"] else []
        q["sz"] = int(sum(p + m) / len(p + m) * 3 + .5) if p + m else None
        r = {"loc": 1, "sub": 2, "nat": 3, "int": 5}[q["lv"]]
        w = {"mil": 5, "gov": 4, "old": 3, "sec": 3}.get(q["t"], 3 if q["k"] in LAW else 1)
        a = max([1, 3, 4, 5][min(3, len(q["role"]))], 5 if q["k"] in AUD else 1, 4 if (q["ppl"] or 0) >= 10000 else 3 if (q["ppl"] or 0) >= 1000 else 1)
        q["inf"] = [r + w + a, r, w, a]
if __name__ == "__main__":
    import json, collections as C
    E = json.load(open("/tmp/E.json")); add(E)
    print(C.Counter(q["sz"] for q in E), C.Counter(q["inf"][0] for q in E)); print([q["n"] for q in sorted(E, key=lambda q: -q["inf"][0])[:25]])
