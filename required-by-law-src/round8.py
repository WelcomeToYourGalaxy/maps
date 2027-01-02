# -*- coding: utf-8 -*-
"""Round 8: the rest of the worklist of rules with worldwide reach, kept whole in round8_a.txt to round8_f.txt.

@ name | family | kind | year | place | country | where | mark | reach | reference [| sc]
account, one paragraph to a line
~ what it has to do with the rest of the field
+ person | role [| where | words for the place | who they are]     (the short form is for someone already on the map)

where: a place known to data/wiki.json or MANUAL, or lon,lat. mark: P H Q N for grey, letters of the tests A B C D for red.
reference: wp=Wikipedia article, or an address. sc: a red ruling of the United States Supreme Court, its votes in data/wiki.json."""
import os
from menu import I
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
WR, REACH, WHO, PLACES = {}, {}, {}, {}


def loc(s):
    try:
        a, b = s.split(","); return [float(a), float(b)]
    except ValueError: return s


for k in "abcdef":
    for part in ("\n" + open(HERE + "round8_%s.txt" % k, encoding="utf-8").read()).split("\n@ ")[1:]:
        L = [x.strip() for x in part.strip().split("\n") if x.strip()]
        h = [x.strip() for x in L[0].split("|")]; assert len(h) in (10, 11), h
        name, fam, kind, y, place, c, where, mark, reach, ref = h[:10]; red = mark[0] in "ABCD"; w = loc(where)
        txt = [x for x in L[1:] if x[0] not in "~+"]; rch = [x[1:].strip() for x in L[1:] if x[0] == "~"]; ppl = []
        assert txt and rch, name
        for x in L[1:]:
            if x[0] != "+": continue
            p = [q.strip() for q in x[1:].split("|")]; assert len(p) in (2, 5), (name, p); ppl.append((p[0], p[1]))
            if len(p) == 5:
                assert p[0] not in WHO, ("described twice", p[0]); WHO[p[0]] = p[4]; PLACES.setdefault((p[2], p[3]), []).append(p[0])
        assert not (red and not ppl and len(h) == 10), ("red without a person", name)
        I(fam, 1 if red else 0, kind, int(y), name, place, c, w if isinstance(w, str) else None, txt[0], "", "see the account" if red else "", mark if red else "",
          wp=ref[3:] if ref.startswith("wp=") else "", url="" if ref.startswith("wp=") else ref, ppl=ppl, ll=None if isinstance(w, str) else w, sc=len(h) == 11, g="" if red else mark)
        WR[name] = txt; REACH[name] = (int(reach), rch)


def places(P):
    """adds the people to the places already listed, and the places that are new"""
    P = [list(q) for q in P]
    for (w, lab), names in PLACES.items():
        k = loc(w); hit = [q for q in P if q[0] == k or (isinstance(k, str) and q[0] == k)]
        if hit: hit[0][2] += "|" + "|".join(names)
        else: P.append([k, lab, "|".join(names)])
    return [tuple(q) for q in P]
