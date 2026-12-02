#!/usr/bin/env python3
"""Reads the element tables in Kalač (2019), Mineral Composition and Radioactivity of Edible Mushrooms.

    python3 make_mushroom_minerals.py book.pdf

Each table is a grid: one row per species, one column per content range (for copper: <10, 10-30, ...
mg per kg of dry matter), with an X where a study's mean fell. Turned to plain text the marks drift
between columns, so this reads each mark's position on the page and gives it to the nearest column heading.
Only plain X marks are kept (unpolluted sites); marks for geologically unusual or polluted sites are left out.
Writes mushroom_minerals.json: for each species and element, the lowest and highest range marked.
These are ranges per dried weight.

NOT YET IN USE. The first run read 58 species and missed the copper and chromium tables. Its output has not
been checked against the page images, so nothing from it is on the page."""
import json, os, re, sys, collections
import pdfplumber
HERE = os.path.dirname(os.path.abspath(__file__))
WANT = {"calcium": ("ca", 1000 * 0.1), "magnesium": ("mg", 100.0), "phosphorus": ("p", 100.0), "potassium": ("k", 100.0),
        "sodium": ("na", 100.0), "copper": ("cu", 0.1), "chromium": ("cr", 100.0), "iron": ("fe", 0.1),
        "manganese": ("mn", 0.1), "molybdenum": ("mo", 100.0), "selenium": ("se", 100.0), "zinc": ("zn", 0.1)}
# factor: printed unit (g/kg for the first five, mg/kg for the rest) to the page's unit per 100 g dried
RNG = re.compile(r"^[<>]?\d[\d.,]*(?:[–-]\d[\d.,]*)?[–-]?$")
out = collections.defaultdict(dict)
stats = collections.Counter()
with pdfplumber.open(sys.argv[1]) as pdf:
    element, cols, base_x, refgap, genus = None, None, None, None, {}
    for page in pdf.pages:
        words = page.extract_words(keep_blank_chars=False, x_tolerance=1.5, y_tolerance=2)
        if not words:
            continue
        flat = " ".join(w["text"] for w in words)
        lines = collections.defaultdict(list)
        for w in words:
            lines[round(w["top"] / 3)].append(w)
        rows = [sorted(v, key=lambda w: w["x0"]) for k, v in sorted(lines.items())]
        start = 0
        m = re.search(r"content \(m?g kg\S* ?\S* dry matter\) of (?:total )?([a-z]+)", flat)
        if m and re.search(r"Table \d\.\d+", flat):
            element, cols = m.group(1), None
            hi = next((i for i, r in enumerate(rows) if r and r[0]["text"] == "Species"), None)
            if element in WANT and hi is not None:
                cs = []
                for r in rows[max(0, hi - 1):hi + 3]:
                    for w in r:
                        if RNG.match(w["text"]) and w["x0"] > rows[hi][0]["x1"] + 20:
                            cx = (w["x0"] + w["x1"]) / 2
                            near = next((c for c in cs if abs(c[0] - cx) < 14), None)
                            if near:
                                near[1] += w["text"]
                            else:
                                cs.append([cx, w["text"]])
                cs.sort()
                if len(cs) >= 3:
                    cols, base_x = cs, rows[hi][0]["x0"]
                    rx = next((w["x0"] for w in rows[hi] if w["text"].startswith("Reference")), cs[-1][0] + 40)
                    refgap = rx - base_x
                    start = hi + 1
        if element not in WANT or not cols:
            continue
        # A page of the same table may sit a little to the left or right of the first one.
        lefts = [r[0]["x0"] for r in rows[start:] if r and re.match(r"^[A-Z][a-z]+$|^[A-Z]\.$", r[0]["text"]) and any(w["text"] == "X" for w in r)]
        if not lefts:
            continue
        shift = min(lefts) - base_x
        first, refx, cur = cols[0][0] + shift - 25, base_x + shift + refgap - 6, None
        for r in rows[start:]:
            left = [w["text"] for w in r if w["x1"] < first]
            if left and abs(r[0]["x0"] - (base_x + shift)) < 30:
                t = " ".join(left)
                ab = re.match(r"^([A-Z])\. ([a-z-]+)$", t)
                if ab and ab.group(1) in genus:
                    cur = genus[ab.group(1)] + " " + ab.group(2)
                elif re.match(r"^[A-Z][a-z]+( [a-z-]+)?$", t) and left[0] not in ("Wild", "Cultivated", "Species", "Table", "Data", "The", "Source"):
                    cur = t.rstrip("-"); genus[t[0]] = left[0]
                elif cur and " " not in cur and re.match(r"^[a-z-]+$", left[0]):
                    cur = cur + " " + left[0]
            if not cur:
                continue
            for w in r:
                if first <= w["x0"] and w["x1"] < refx and re.match(r"^X[,;]?$", w["text"]):
                    cx = (w["x0"] + w["x1"]) / 2 - shift
                    c = min(cols, key=lambda c: abs(c[0] - cx))
                    if abs(c[0] - cx) < 22:
                        out[cur].setdefault(element, set()).add(c[1]); stats[element] += 1

def bounds(label):
    label = label.replace(",", "").replace("-", "–").rstrip("–")
    if label.startswith("<"):
        return 0.0, float(label[1:])
    if label.startswith(">"):
        return float(label[1:]), None
    a, _, b = label.partition("–")
    return float(a), float(b) if b else None

res = {}
for sp, els in out.items():
    if " " not in sp:
        continue
    d = {}
    for el, labels in els.items():
        code, fac = WANT[el]
        try:
            bs = [bounds(l) for l in labels]
        except ValueError:
            continue
        lo = min(b[0] for b in bs); his = [b[1] for b in bs]
        d[code] = [round(lo * fac, 4), None if any(h is None for h in his) else round(max(his) * fac, 4)]
    if d:
        res[sp] = d
json.dump({"about": "Ranges per 100 g of DRIED mushroom, read from the range tables in Kalač (2019). [low, high]; a high of null means 'more than low'. Shown on the page as recorded, not counted.", "species": res},
          open(os.path.join(HERE, "mushroom_minerals.json"), "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"), sort_keys=True)
print(len(res), "species;", dict(stats))
for s in ("Agaricus arvensis", "Agaricus bisporus", "Agaricus bitorquis", "Agaricus campestris", "Boletus edulis"):
    print(s, res.get(s))
