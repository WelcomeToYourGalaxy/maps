# -*- coding: utf-8 -*-
"""Sorts every drawn report into the types described in sorts.py and writes one small file for each type to ../uap-types/.
Run: python3 typepoints.py <folder of culprits-tiles-more>. A report can belong to several types, for example a
close encounter with a disc. Only what the catalogues recorded is used: the shape, the Hynek code, the date and the place."""
import glob, gzip, json, math, os, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"; OUT = HERE + "../uap-types/"
SHAPE = {"disc": "disc disk saucer domedisc saturn domeoval hat", "tri": "triangle triangular delta v-shape v-form v chevron boomerang", "cigar": "cigar cylinder torpedo rocket cigar-shaped",
         "orb": "sphere orb ball circle round circular globe", "fire": "fireball", "other": "rectangle rectangl diamond cone teardrop egg oval ovoid elliptic ellipse football oblong dome cross cube square crescent", "light": "light lights"}
SHAPE = {w: k for k, v in SHAPE.items() for w in v.split()}
CODE = {"NL": "light", "DD": "disc", "RV": "radar", "CE1": "ce1", "CE2": "ce2", "CE3": "ce3", "CE4": "taken"}
# places the encyclopedia and local reports name for recurring lights near the ground
EARTH = [(62.79, 11.19), (30.27, -103.95), (35.91, -81.76), (-22.91, 139.91)]
def km(a, b, c, d):
    r = math.radians; x = math.sin(r(c - a) / 2) ** 2 + math.cos(r(a)) * math.cos(r(c)) * math.sin(r(d - b) / 2) ** 2
    return 12742 * math.asin(math.sqrt(x))
def sort(la, lo, date, shapes, code):
    t = {SHAPE[s] for s in (str(x).strip().lower() for x in shapes if x) if s in SHAPE}
    if code == "DD" and not t and not any(shapes): t.add("disc")      # a daylight disc with no other shape given
    elif code in CODE and code != "DD": t.add(CODE[code])
    d = str(date or "")[:10]
    if "1896-10" <= d[:7] <= "1897-06" and len(d) >= 7: t.add("ship")
    if d[:4].isdigit() and int(d[:4]) < 1850: t.add("old")
    if len(d) >= 7 and "1941-09" <= d[:7] <= "1945-08": t.add("foo")
    if len(d) >= 7 and "1946-05" <= d[:7] <= "1946-12" and 54 < la < 71 and 4 < lo < 32: t.add("ghost")
    if any(abs(la - a) < .5 and km(la, lo, a, b) < 30 for a, b in EARTH): t.add("earth")
    return t
def read(p):
    o = []
    for i, r in json.load(gzip.open(p)).items():
        q = r["properties"]; o.append((i, q.get("lat"), q.get("lng"), q.get("date_event"), [q.get("standardized_shape"), q.get("shape")], q.get("hynek")))
    return o
if __name__ == "__main__":
    T = sys.argv[1].rstrip("/") + "/ufosint/"; C = json.load(open(T + "corrections.json")); off = {str(x) for x in C["off"]}; moved = C["moved"]
    spots, drawn, told = {}, 0, 0
    def add(i, la, lo, t):
        for k in t: spots.setdefault(k, {}).setdefault((round(la, 3), round(lo, 3)), []).append(i)
    with Pool(4) as po:
        for o in po.imap(read, sorted(glob.glob(T + "pieces/*.gz")), 4):
            for i, la, lo, d, sh, c in o:
                if i in off: continue
                if i in moved: la, lo = moved[i]
                if la is None or lo is None: continue
                drawn += 1; t = sort(la, lo, d, sh, c); told += bool(t); add(i, la, lo, t)
    for la, lo, rs in json.load(open(HERE + "data/recent.json"))["at"]:
        for r in rs: drawn += 1; t = sort(la, lo, r[1], [r[3]], None); told += bool(t); add(r[0], la, lo, t)
    os.makedirs(OUT, exist_ok=True); n = {}
    for k, s in sorted(spots.items()):
        rows = [[a, b, ",".join(map(str, i))] for (a, b), i in sorted(s.items())]; n[k] = sum(len(i) for i in s.values())
        with open(OUT + k + ".json.gz", "wb") as f: f.write(gzip.compress(json.dumps(rows, separators=(",", ":")).encode(), 9, mtime=0))
        print(k, n[k], "reports at", len(rows), "spots", os.path.getsize(OUT + k + ".json.gz") // 1000, "kB")
    json.dump({"drawn": drawn, "sorted": told, "n": n}, open(HERE + "data/types.json", "w"), separators=(",", ":")); print(drawn, told)
