"""Packs the Cliopatria polity borders (Seshat Global History Databank, CC BY 4.0) for the map and works out,
for every change of border, which state the land came from. Input: cliopatria.geojson run through mapshaper
(-filter 'Type=="POLITY"' -simplify visvalingam weighted interval=1500 keep-shapes -filter-islands min-area=120km2
 -o precision=0.01).

Round eighty-nine: corrected. The first version (rounds one to eighty-eight) counted any land in a state's new outline that
another state's outline covered the year before as land passing from that state. That made two kinds of false change:
  1. Overlapping outlines. Where the loser's own outline in the year of the change still covers the land, nothing passed.
     Now checked here (as rebuild_moves.py did after the fact in round eighty-two): the land still held by the loser in the
     year of the change is taken off. Under 400 km2 left: the change is kept with kind 'o' at index 7 (outlines overlap,
     nothing passed). Otherwise its area and point are worked out from what really passed. And one piece of land cannot be
     lost by two states at once: where two changes of one year to one gainer claim the same ground, the smaller is 'o'.
  2. Renamings read as conquests. A state that is new in the border data (no outline the year before), taking land from a
     state that ends that year, with the two outlines matching closely (overlap over union of 0.7 or more), is most likely
     the same state under a new name or ruling house. It gets kind 's'. In the hand review of round seventy-six, 259 of the
     307 changes of this shape were renamings and 48 were real takeovers (the British at the Cape, the Normans in England), so
     with --old the mark is only given to changes the old file did not have; changes that were already there keep the kind
     they had, and data/mvkind.js (hand decisions) still overrides it on the page.
It also swaps back the Qajar Dynasty and Dutch East Indies records of 1895 to 1897, which carry each other's names in the
source (what fix_qajar_dei.py did in round thirty-four; that script now finds nothing to do).

Keeping the notes. Every hand-written note, hand link and mark in data/ is keyed "year|gainer|loser". If the source has been
updated and a change now has another year or name, pass the old file with --old: each new change whose key is not in the old
file is matched to an unused old change between the same two states (names as in the old file) within 10 years and about
500 km; the matches are written to data/mvalias.js (WI.mvalias, new key -> old key), which app.js and mvaudit/build_mvkind.py
read, so the old note follows the change. Old keys left without a match, and new keys with none, are listed in
mvaudit/rebuild_report.txt: the first are notes with nothing to show on, the second changes that still need a note.

Order after a rebuild (see HANDOFF): build_borders.py -> retime.py (moves changes to the year they happened, data/mvyear.js)
-> build_places.py (country of each change) -> mvaudit/build_mvkind.py -> build.py.
Run: python3 build_borders.py clio_1500.geojson borders.json [--old borders_old.json]
"""
import json, sys, math, collections, os
import shapely
from shapely.geometry import shape
from shapely.strtree import STRtree

args = sys.argv[1:]
old_path = None
if "--old" in args:
    k = args.index("--old"); old_path = args[k + 1]; del args[k:k + 2]
src, out = args[0], args[1]
here = os.path.dirname(os.path.abspath(__file__))
# names in brackets are umbrella groupings drawn over their own members (the members carry MemberOf), so they are left out
feats = [f for f in json.load(open(src))["features"] if f["geometry"] and not f["properties"]["Name"].startswith("(")]

def enc(v):
    v = ~(v << 1) if v < 0 else (v << 1); o = ""
    while v >= 0x20: o += chr((0x20 | (v & 0x1f)) + 63); v >>= 5
    return o + chr(v + 63)
def ring(r):
    o = []; px = py = 0; first = True
    for x, y in r:
        ix, iy = round(x * 100), round(y * 100)
        if not first and ix == px and iy == py: continue
        o.append(enc(ix - px) + enc(iy - py)); px, py = ix, iy; first = False
    return "".join(o)
def km2(g):
    if g is None or g.is_empty: return 0.0
    return g.area * math.cos(math.radians(max(-85, min(85, g.centroid.y)))) * 12392.0
def poly_only(g):
    g = shapely.make_valid(g)
    if g.geom_type in ("Polygon", "MultiPolygon"): return g
    return shapely.unary_union([x for x in getattr(g, "geoms", [g]) if x.geom_type in ("Polygon", "MultiPolygon")])

# ---- the Qajar / Dutch East Indies swap of 1895 to 1897 in the source ----
swapped = 0
for f in feats:
    p = f["properties"]
    if p["FromYear"] == 1895 and p["ToYear"] == 1897 and p["Name"] in ("Qajar Dynasty", "Dutch East Indies"):
        c = shapely.make_valid(shape(f["geometry"])).centroid
        want = "Qajar Dynasty" if 40 < c.x < 65 else "Dutch East Indies"   # the middle of the outline is in Iran
        if p["Name"] != want:
            p["Name"] = want; swapped += 1
# the Indonesian outline of those years also carries one piece of Iran (about 13,000 km2 near Qom); it goes back to Iran
qd = {f["properties"]["Name"]: f for f in feats if f["properties"]["FromYear"] == 1895 and f["properties"]["ToYear"] == 1897
      and f["properties"]["Name"] in ("Qajar Dynasty", "Dutch East Indies")}
if len(qd) == 2:
    dg = shapely.make_valid(shape(qd["Dutch East Indies"]["geometry"]))
    stray = [x for x in getattr(dg, "geoms", [dg]) if x.geom_type == "Polygon" and 40 < x.centroid.x < 65]
    if stray:
        keep = [x for x in getattr(dg, "geoms", [dg]) if x.geom_type == "Polygon" and not (40 < x.centroid.x < 65)]
        qg = shapely.make_valid(shape(qd["Qajar Dynasty"]["geometry"]))
        qd["Dutch East Indies"]["geometry"] = shapely.geometry.mapping(shapely.geometry.MultiPolygon(keep))
        qd["Qajar Dynasty"]["geometry"] = shapely.geometry.mapping(poly_only(shapely.unary_union([qg] + stray)))
        swapped += len(stray)
feats.sort(key=lambda f: (f["properties"]["FromYear"], f["properties"]["Name"]))

names, nidx, meta = [], {}, []
rings, ridx = [], {}
recs, geoms = [], []
for f in feats:
    p = f["properties"]; n = p["Name"]
    if n not in nidx: nidx[n] = len(names); names.append(n); meta.append([(p.get("MemberOf") or "").strip("()"), p.get("Wikipedia") or ""])
    g = f["geometry"]; P = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    polys = []
    for poly in P:
        rr = []
        for r in poly:
            if len(r) < 4: continue
            s = ring(r)
            if s not in ridx: ridx[s] = len(rings); rings.append(s)
            rr.append(ridx[s])
        if rr: polys.append(rr)
    sg = poly_only(shape(g))
    big = max(getattr(sg, "geoms", [sg]), key=lambda x: x.area) if not sg.is_empty else sg
    c = big.centroid if not big.is_empty else None
    if c is not None and not big.contains(c): c = big.representative_point()
    recs.append([nidx[n], p["FromYear"], p["ToYear"], round(c.x, 2) if c else 0, round(c.y, 2) if c else 0, round(math.sqrt(max(km2(big), 0)) / 111, 1), polys])
    geoms.append(sg)

# ---- who the land came from ----
tree = STRtree(geoms)
byname = collections.defaultdict(list)
for i, r in enumerate(recs): byname[r[0]].append(i)
def at(name, y):
    for i in byname[name]:
        if recs[i][1] <= y <= recs[i][2]: return i
    return -1
def safe(fn):
    try: return fn()
    except Exception: return None

moves = []; parts = {}          # parts[(f, gainer, loser)] = the land said to have passed, for the double-count check
n_over = n_trim = 0
for i, r in enumerate(recs):
    a, f = r[0], r[1]
    if f <= -3400: continue
    pi = at(a, f - 1)
    gained = geoms[i] if pi < 0 else safe(lambda: geoms[i].difference(geoms[pi]))
    if gained is None or gained.is_empty or km2(gained) < 300: continue
    for j in tree.query(gained):
        b = recs[j]
        if b[0] == a or not (b[1] <= f - 1 <= b[2]): continue
        part = safe(lambda: gained.intersection(geoms[j]))
        if part is None or part.is_empty: continue
        ar = km2(part)
        if ar < 400: continue
        per = part.length * 111.0
        if per > 0 and ar / (per / 2) < 6 and ar < 0.25 * km2(geoms[j]): continue   # a thin sliver along a border: drawing noise, not a change
        jn = at(b[0], f)
        gone = jn < 0
        share = ar / max(1.0, km2(geoms[j]))
        kind = ""
        land = part
        if not gone:                                    # fix 1: does the loser still hold it in the year of the change?
            left = safe(lambda: part.difference(geoms[jn]))
            if left is not None:
                la = km2(left)
                if la < 400: kind = "o"; n_over += 1
                elif la < ar * 0.98: land, ar = left, la; n_trim += 1
        elif pi < 0:                                    # fix 2: a new name on the same land
            u = safe(lambda: km2(geoms[i].union(geoms[j])))
            x = safe(lambda: km2(geoms[i].intersection(geoms[j])))
            if u and x is not None and x / u >= 0.7: kind = "s"
        bigp = max(getattr(land, "geoms", [land]), key=lambda x: x.area if hasattr(x, "area") else 0)
        c = bigp.representative_point()
        m = [f, a, b[0], round(c.x, 2), round(c.y, 2), int(round(ar)), (1 if pi < 0 else 0) | (2 if gone else 0) | (4 if share > 0.6 else 0), kind]
        moves.append(m); parts[id(m)] = part

# one piece of land cannot be lost by two states at once
grp = collections.defaultdict(list)
for m in moves: grp[(m[0], m[1])].append(m)
n_dup = 0
for ms in grp.values():
    ms = [m for m in ms if m[7] != "o"]
    for x in range(len(ms)):
        for y in range(x + 1, len(ms)):
            ma, mb = ms[x], ms[y]
            if ma[7] == "o" or mb[7] == "o": continue
            pa, pb = parts[id(ma)], parts[id(mb)]
            inter = safe(lambda: km2(pa.intersection(pb)))
            aa, ab = km2(pa), km2(pb)
            if inter and inter > 400 and inter > 0.6 * min(aa, ab):
                (ma if aa < ab else mb)[7] = "o"; n_dup += 1
moves.sort(key=lambda m: (m[0], names[m[1]], names[m[2]]))
key = lambda m, N: f"{m[0]}|{N[m[1]]}|{N[m[2]]}"

# ---- keeping the notes: the old file's kinds, and a key map where keys changed ----
report = []; alias = {}
if old_path:
    O = json.load(open(old_path)); ON = O["names"]
    okey = lambda m: f"{m[8] if len(m) > 8 and m[8] not in ('', None) else m[0]}|{ON[m[1]]}|{ON[m[2]]}"
    old = {okey(m): m for m in O["moves"]}
    newk = {key(m, names): m for m in moves}
    n_s_old = 0
    for k, m in newk.items():
        if k in old and m[7] == "s":                    # reviewed by hand before: keep its old kind, mvkind.js decides
            m[7] = old[k][7] if len(old[k]) > 7 and old[k][7] in ("o",) else ""; n_s_old += 1
    unused = {k: m for k, m in old.items() if k not in newk}
    pairs = collections.defaultdict(list)
    for k, m in unused.items(): pairs[(ON[m[1]], ON[m[2]])].append((k, m))
    for k, m in newk.items():
        if k in old: continue
        best = None
        for ok, om in pairs.get((names[m[1]], names[m[2]]), []):
            if ok not in unused: continue
            oy = int(ok.split("|")[0]); d = math.hypot(om[3] - m[3], om[4] - m[4])
            if abs(oy - m[0]) <= 10 and d <= 4.5:
                sc = abs(oy - m[0]) + d
                if best is None or sc < best[0]: best = (sc, ok)
        if best: alias[k] = best[1]; del unused[best[1]]
        else: report.append("NEW, needs a note: " + k)
    report += ["OLD, its note has nothing to show on: " + k for k in sorted(unused)]
    with open(os.path.join(here, "data", "mvalias.js"), "w") as fh:
        fh.write("/* Round eighty-nine: written by build_borders.py --old. Where a rebuild of borders.json gave a border change a new\n"
                 "   year or name, its new key points to the old key, so the old note, hand link and mark follow it. Empty when no key changed. */\n"
                 "WI.mvalias = " + json.dumps(alias, ensure_ascii=False, indent=0) + ";\n")
    with open(os.path.join(here, "mvaudit", "rebuild_report.txt"), "w") as fh:
        fh.write("\n".join(report) + "\n")
    print("kept old kinds for", n_s_old, "| keys matched to old keys", len(alias), "| new without a note", sum(1 for x in report if x.startswith("NEW")),
          "| old notes left without a change", len(unused))

json.dump({"names": names, "meta": meta, "rings": rings, "recs": recs, "moves": moves}, open(out, "w"), ensure_ascii=False, separators=(",", ":"))
print("names", len(names), "rings", len(rings), "recs", len(recs), "moves", len(moves), "| Qajar records swapped back", swapped,
      "| loser still holds it (o)", n_over, "| trimmed to what passed", n_trim, "| double counts (o)", n_dup,
      "| new name on the same land (s)", sum(1 for m in moves if m[7] == "s"))
