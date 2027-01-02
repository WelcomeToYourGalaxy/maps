# -*- coding: utf-8 -*-
"""Sorts every drawn report into the types described in sorts.py and writes one small file for each type to ../uap-types/.
Run: python3 typepoints.py <folder of culprits-tiles-more>. A report can belong to several types, for example a
close encounter with a disc. Only what the catalogues recorded is used: the shape and the Hynek code."""
import collections, glob, gzip, json, os, sys
from multiprocessing import Pool
import hand
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"; OUT = HERE + "../uap-types/"
SHAPE = {"disc": "disc disk saucer domedisc saturn domeoval hat", "tri": "triangle triangular delta v-shape v-form v chevron boomerang", "cigar": "cigar cylinder torpedo rocket cigar-shaped",
         "orb": "sphere orb ball circle round circular globe", "fire": "fireball", "other": "rectangle rectangl diamond cone teardrop egg oval ovoid elliptic ellipse football oblong dome cross cube square crescent", "light": "light lights"}
SHAPE = {w: k for k, v in SHAPE.items() for w in v.split()}
CODE = {"NL": "light", "DD": "disc", "RV": "radar", "CE1": "ce1", "CE2": "ce2", "CE3": "ce3", "CE4": "taken"}
def sort(shapes, code):
    t = {SHAPE[s] for s in (str(x).strip().lower() for x in shapes if x) if s in SHAPE}
    if code == "DD" and not t and not any(shapes): t.add("disc")      # a daylight disc with no other shape given
    elif code in CODE and code != "DD": t.add(CODE[code])
    return t
def read(p):
    o = []
    for i, r in json.load(gzip.open(p)).items():
        q = r["properties"]; o.append((i, q.get("lat"), q.get("lng"), [q.get("standardized_shape"), q.get("shape")], q.get("hynek"), str(q.get("date_event") or "")[:10]))
    return o
if __name__ == "__main__":
    T = sys.argv[1].rstrip("/") + "/ufosint/"; C = json.load(open(T + "corrections.json")); off = {str(x) for x in C["off"]}; moved = C["moved"]
    spots, drawn, told = {}, 0, 0
    H = hand.add(); days = {q[5] for q in H if q[5]}; same = {}
    def add(i, la, lo, t):
        for k in t: spots.setdefault(k, {}).setdefault((round(la, 3), round(lo, 3)), []).append(i)
    with Pool(4) as po:
        for o in po.imap(read, sorted(glob.glob(T + "pieces/*.gz")), 4):
            for i, la, lo, sh, c, d in o:
                if i in off: continue
                if i in moved: la, lo = moved[i]
                if la is None or lo is None: continue
                drawn += 1; t = sort(sh, c); told += bool(t); add(i, la, lo, t)
                if d in days: same.setdefault(d, []).append((la, lo, t))
    for la, lo, rs in json.load(open(HERE + "data/recent.json"))["at"]:
        for r in rs: drawn += 1; t = sort([r[3]], None); told += bool(t); add(r[0], la, lo, t)
    os.makedirs(OUT, exist_ok=True); n = {}; [os.remove(f) for f in glob.glob(OUT + "*.json.gz")]
    for k, s in sorted(spots.items()):
        rows = [[a, b, ",".join(map(str, i))] for (a, b), i in sorted(s.items())]; n[k] = sum(len(i) for i in s.values())
        with open(OUT + k + ".json.gz", "wb") as f: f.write(gzip.compress(json.dumps(rows, separators=(",", ":")).encode(), 9, mtime=0))
        print(k, n[k], "reports at", len(rows), "spots", os.path.getsize(OUT + k + ".json.gz") // 1000, "kB")
    # The cases sorted by hand are drawn by the page itself. Here they are only counted, each once, and not again where the catalogues already have them under the same type.
    more = collections.Counter()
    for s, i, la, lo, km, d, known, t in H:
        if la is None or s == "pre" and i in hand.TWICE or s == "war" and known: continue
        had = [x[2] for x in same.get(d, []) if la is not None and hand.close(x, (la, lo))] if known else []
        if la is not None and not known: drawn += 1; told += bool(t)
        elif t and had and not any(had): told += 1
        for k in t:
            if not any(k in x for x in had): more[k] += 1
    print("sorted by hand, not in the catalogues under that type", dict(more))
    json.dump({"more": dict(more), "drawn": drawn, "sorted": told, "n": n}, open(HERE + "data/types.json", "w"), separators=(",", ":")); print(drawn, told)
