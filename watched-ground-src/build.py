#!/usr/bin/env python3
"""Build ../watched-ground.html from template.html, content.py, records_v8.json.gz and basemaps_inline.js.

    python3 watched-ground-src/build.py

records_v8.json.gz is the Watched Ground version 8 record set (48,276 records) exactly as exported from the
original page. records.json.gz is the same set with non-device records re-placed (placement/place_records.py).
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

PLACED = ("Most datasets give a town, county or state, not coordinates. Since version 11 (December 2026) a record is placed, "
          "in this order: at the street address the source publishes (US Census geocoder, used for 580 Ring partner addresses); "
          "at the town the source names, or the town in the agency's own name, checked against the county where the source gives one "
          "(GeoNames town centres, then US Census place points); at the county seat when only a county is known, so a sheriff or county "
          "program sits in the town the county is run from; at the state capital for statewide records and the national capital for "
          "national ones; and federal court districts at the city where the district court sits. Earlier versions put county, state "
          "and national records at the middle of the area, which often fell in forest, desert or open land, and put some agencies in a "
          "same-name town elsewhere in the state; 4,750 records were moved. Device-level points, such as the leaked ShotSpotter sensors, "
          "were not touched. One source error was corrected: an EFF Atlas row lists the Cobb County Sheriff in Florida; it is placed in "
          "Marietta, Georgia. Each popup says which kind of placement a record has. The scripts are in watched-ground-src/placement.")

def main():
    # records.json.gz is records_v8.json.gz with non-device records re-placed by placement/place_records.py
    raw = gzip.decompress((HERE / "records.json.gz").read_bytes())
    D = json.loads(raw)
    methods = []
    for m in D["methods"]:
        if m["h"].startswith("How the map avoids overlap"):
            continue
        fix = lambda s: s.replace("(your October 2026 download)", "(October 2026 download)").replace("your 2026 Atlas download", "the 2026 Atlas download").replace("your October 2026 download", "the October 2026 download")
        if m["h"] == "How places were located":
            m = {"h": m["h"], "p": PLACED}
        methods.append({"h": fix(m["h"]), "p": fix(m["p"])})
    nopos = [r for r in D["records"] if not isinstance(r[4], (int, float)) or not isinstance(r[5], (int, float)) or abs(r[4]) > 90 or abs(r[5]) > 180 or (r[4] == 0 and r[5] == 0)]
    methods.insert(0, {"h": "Records with no map position", "p": "%d records have no usable coordinates in their source, %d of them sensors in the leaked ShotSpotter list (blank or 0,0 in the leak). They are counted and searchable but not drawn. One ShotSpotter point with a flipped longitude is drawn where the leak puts it." % (len(nopos), sum(1 for r in nopos if D["dict"][r[0]] == "acoustic"))})
    data = base64.b64encode(gzip.compress(json.dumps({"dict": D["dict"], "records": D["records"]}, ensure_ascii=False, separators=(",", ":")).encode("utf8"), 9)).decode("ascii")
    content = {
        "sources": C.SOURCES, "cats": C.CATS, "status": C.STATUS, "front": C.FRONT, "ents": C.ENTITIES, "ekinds": C.EKINDS,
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
    print("wrote", out, "%.2f MB" % (out.stat().st_size / 1e6), "| records", len(D["records"]), "| no position", len(nopos), "| frontline", len(C.FRONT), "| organisations", len(C.ENTITIES))

if __name__ == "__main__":
    main()
