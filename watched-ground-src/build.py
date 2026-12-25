#!/usr/bin/env python3
"""Build ../watched-ground.html from template.html, content.py, records.json.gz, surveillance_watch.json.gz and basemaps_inline.js.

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

# Plain notes on each dataset behind the dots, shown in Method and Sources. Matched on a fragment of the dataset's name.
DSNOTES = [
 ("ShotSpotter", "A ShotSpotter document obtained by WIRED and published in February 2024: 22,471 gunshot-detection microphones at 304 sites, with WIRED's table of 84 metro areas. WIRED says it held back some locations. Points are shown as published. Marked live because alerts reach police in real time."),
 ("EFF Atlas of Surveillance", "The Electronic Frontier Foundation's Atlas of Surveillance: which US agencies use which technology, each row with a source link. Every row is included, also for technologies that are not cameras, such as cell-site simulators, predictive policing and fusion centers."),
 ("Neighbors by Ring", "Police, fire and local-government agencies that joined Ring's Neighbors app, with the date each joined, from Ring's own partner map."),
 ("Public Safety Drones", "Bard College's Center for the Study of the Drone list of police, fire and emergency agencies with drones."),
 ("Carnegie", "The source library behind Steven Feldstein's AI Global Surveillance Index. Each source is mapped to every country it is tagged with."),
 ("Individually sourced", "Records drawn one at a time from official reports, court opinions, grant pages, council records and news: covert camera cases, camera registries outside the US, official covert-surveillance statistics from 15 countries and territories, and spending. Each carries its own source link."),
 ("NJ Attorney General", "Camera counts for all 537 agencies in New Jersey's state survey, including those with none."),
 ("FAA aircraft registry", "Aircraft registered to owners whose names identify them as police, sheriffs, highway patrols, customs and border agencies, Homeland Security or the Justice Department. Aircraft registered to a city or county in general cannot be told apart, and federal surveillance planes often fly under front-company names, so this undercounts. Points are the registration address."),
 ("BJA body-camera grants", "US federal body-worn camera program awards by recipient and year, with links to the award fact sheets."),
 ("California State Auditor", "Each responding agency's answer on whether it operates or accesses plate readers, who it shares with and which system it uses. Agencies that did not respond are not mapped."),
 ("Wiretap Report", "Every reporting jurisdiction in tables 2 and 6 of the 2024 Wiretap Report: orders, extensions, days in operation, type of interception, arrests and convictions. These count phone, microphone and electronic interception; silent video surveillance is not reported."),
 ("EFF/MuckRock ALPR", "200 agencies' plate-scan and hot-list hit counts, and how many other agencies each shares data with, from public records requests."),
 ("Facial recognition world map", "Each country's status (in use, approved, considering, no evidence) with its sources."),
 ("micro-grants", "Each small, rural or tribal agency's award and the number of cameras it asked for."),
 ("Comparitech", "Camera counts, population and cameras per 1,000 people for 142 cities, from the data behind Comparitech's charts. Chinese city figures are a single national rate applied to population, not counts."),
 ("border counties", "An earlier slice of the Atlas of Surveillance covering US border counties; only rows that are not in the current Atlas are included."),
 ("Stingray", "107 police agencies known to own cell-site simulators, with device counts and models where known."),
 ("Data Driven 2", "Plate scans and hits per California agency for 2018 to 2020, and Flock 30-day counts."),
 ("IPCO", "Year-by-year counts from the charts in the UK Investigatory Powers Commissioner's 2022 report: informants, directed and intrusive surveillance, property interference and equipment interference."),
 ("Scholars Under Surveillance", "An earlier slice of the Atlas of Surveillance covering university campuses; only rows that are not in the current Atlas are included."),
 ("Surveillance Camera Commissioner", "The Biometrics and Surveillance Camera Commissioner's 2022 survey of police in England and Wales, and its freedom-of-information release naming forces that use or plan to use facial recognition. The survey gives national counts only, so those sit at one point."),
 ("GAO-21-526", "Which of the 24 largest US federal agencies used facial recognition in fiscal 2020 and which accessed Clearview AI or Vigilant Solutions. Placed in Washington."),
 ("BuzzFeed", "The totals from BuzzFeed News's 2021 investigation: 1,803 publicly funded entities had used Clearview AI, and 337 of them confirmed it."),
]
DSRENAME = {"EFF Atlas of Surveillance (Oct 2026 download)": "EFF Atlas of Surveillance (October 2026)",
            "Researched for this map": "Individually sourced cases and official figures"}

def main():
    # records.json.gz is records_v8.json.gz with non-device records re-placed by placement/place_records.py
    D = json.loads(gzip.decompress((HERE / "records.json.gz").read_bytes()))
    D["dict"] = [DSRENAME.get(x, x) if isinstance(x, str) else x for x in D["dict"]]
    used = sorted({D["dict"][r[16]] for r in D["records"]})
    dsnotes = {}
    for name in used:
        hit = [n for frag, n in DSNOTES if frag in name]
        assert len(hit) == 1, (name, len(hit))
        dsnotes[name] = hit[0]
    nopos = [r for r in D["records"] if not isinstance(r[4], (int, float)) or not isinstance(r[5], (int, float)) or abs(r[4]) > 90 or abs(r[5]) > 180 or (r[4] == 0 and r[5] == 0)]
    nopos_note = "%d records have no usable coordinates in their source, %d of them sensors in the leaked ShotSpotter list. They are counted and can be found by searching, but are not drawn." % (len(nopos), sum(1 for r in nopos if D["dict"][r[0]] == "acoustic"))
    sw = json.loads(gzip.decompress((HERE / "surveillance_watch.json.gz").read_bytes()))
    slugs = {e[0] for e in sw["ents"]}
    for k, v in C.SWLINK.items():
        assert any(e[0] == k for e in C.ENTITIES), k
        for s in v:
            assert s in slugs, (k, s)
    data = base64.b64encode(gzip.compress(json.dumps({"dict": D["dict"], "records": D["records"], "sw": sw}, ensure_ascii=False, separators=(",", ":")).encode("utf8"), 9)).decode("ascii")
    content = {
        "sources": C.SOURCES, "cats": C.CATS, "status": C.STATUS, "front": C.FRONT, "ents": C.ENTITIES, "ekinds": C.EKINDS, "swlink": C.SWLINK,
        "guide": C.GUIDE, "gcases": C.GUIDE_CASES, "wtitle": C.WRITEUP_TITLE, "wsub": C.WRITEUP_SUB, "writeup": C.WRITEUP, "numbers": C.NUMBERS, "wfigs": getattr(C, "WRITEUP_FIGS", {}), "fed": json.loads((HERE / "extra" / "raw" / "fed_contracts.json").read_text()),
        "pics": {f[0]: PICS[f[0]] for f in C.FRONT}, "dsnotes": dsnotes, "nopos": nopos_note, "built": datetime.date.today().strftime("%-d %B %Y"),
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
    print("wrote", out, "%.2f MB" % (out.stat().st_size / 1e6), "| records", len(D["records"]), "| no position", len(nopos), "| frontline", len(C.FRONT), "| organisations", len(C.ENTITIES), "| Surveillance Watch", len(sw["ents"]), "+", len(sw["funders"]))

if __name__ == "__main__":
    main()
