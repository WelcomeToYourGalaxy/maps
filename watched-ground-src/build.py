#!/usr/bin/env python3
"""Build ../watched-ground.html from template.html, content.py, records_v8.json.gz and basemaps_inline.js.

    python3 watched-ground-src/build.py

The records file is the Watched Ground version 8 record set (48,276 records, 23 datasets) exactly as
exported from the original page. To add records, extend that file and rebuild.
"""
import base64, gzip, json, random, re, sys, datetime, pathlib

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import content as C
from pics import PICS

def stars(n=46, seed=7):
    rnd = random.Random(seed); parts = []; sizes = []
    for _ in range(n):
        r = rnd.choice([0.9, 1.0, 1.2, 1.3, 1.5]); x = rnd.uniform(3, 97); y = rnd.uniform(3, 97)
        col = rnd.choice(["226,232,240", "214,222,233", "203,213,225", "241,245,249"]); a = rnd.uniform(.36, .68)
        parts.append("radial-gradient(%.1fpx %.1fpx at %.1f%% %.1f%%, rgba(%s,%.2f), transparent 62%%)" % (r, r, x, y, col, a))
        sizes.append("%dpx %dpx" % (rnd.randint(390, 730), rnd.randint(300, 600)))
    return ",".join(parts) + ";background-size:" + ",".join(sizes) + ";background-repeat:repeat"

def main():
    raw = gzip.decompress((HERE / "records_v8.json.gz").read_bytes())
    D = json.loads(raw)
    methods = []
    for m in D["methods"]:
        if m["h"].startswith("How the map avoids overlap"):
            continue
        fix = lambda s: s.replace("(your October 2026 download)", "(October 2026 download)").replace("your 2026 Atlas download", "the 2026 Atlas download").replace("your October 2026 download", "the October 2026 download")
        methods.append({"h": fix(m["h"]), "p": fix(m["p"])})
    nopos = [r for r in D["records"] if not isinstance(r[4], (int, float)) or not isinstance(r[5], (int, float)) or abs(r[4]) > 90 or abs(r[5]) > 180 or (r[4] == 0 and r[5] == 0)]
    methods.insert(0, {"h": "Records with no map position", "p": "%d records have no usable coordinates in their source, %d of them sensors in the leaked ShotSpotter list (blank or 0,0 in the leak). They are counted and searchable but not drawn. One ShotSpotter point with a flipped longitude is drawn where the leak puts it." % (len(nopos), sum(1 for r in nopos if D["dict"][r[0]] == "acoustic"))})
    data = base64.b64encode(gzip.compress(json.dumps({"dict": D["dict"], "records": D["records"]}, ensure_ascii=False, separators=(",", ":")).encode("utf8"), 9)).decode("ascii")
    content = {
        "sources": C.SOURCES, "cats": C.CATS, "status": C.STATUS, "front": C.FRONT,
        "wtitle": C.WRITEUP_TITLE, "wsub": C.WRITEUP_SUB, "writeup": C.WRITEUP, "numbers": C.NUMBERS,
        "pics": {f[0]: PICS[f[0]] for f in C.FRONT}, "methods": methods, "built": datetime.date.today().strftime("%-d %B %Y"),
    }
    cj = json.dumps(content, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    bm = (HERE / "basemaps_inline.js").read_text(encoding="utf8")
    bm = re.sub(r"^\s*<script>\s*", "", bm)
    t = (HERE / "template.html").read_text(encoding="utf8")
    for token, val in (("/*STARS*/", stars()), ("/*BASEMAPS_JS*/", bm), ("/*CONTENT_JSON*/", cj), ("/*DATA_B64*/", data)):
        assert t.count(token) == 1, token
        t = t.replace(token, val)
    out = HERE.parent / "watched-ground.html"
    out.write_text(t, encoding="utf8")
    print("wrote", out, "%.2f MB" % (out.stat().st_size / 1e6), "| records", len(D["records"]), "| no position", len(nopos), "| frontline", len(C.FRONT))

if __name__ == "__main__":
    main()
