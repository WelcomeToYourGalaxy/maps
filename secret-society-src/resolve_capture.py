#!/usr/bin/env python3
"""Second pass over the staged 'Planted, bought or captured' leads.

Three jobs, all mechanical and all recorded in each lead's note:

1. Derive bk from the office text the record actually carries ('offices held',
   'offices held (Wikidata)', 'offices held (IPN)', 'who they are') instead of
   its unreliable 'branch' field.
2. Derive inf from the record's own 'part' and source line where 'working for
   or tied to' was empty — a Venona or Stasi file record names a state service
   whether or not that field was filled.
3. Set status to 'rejected', with the reason recorded, for leads that fail the
   map's test on the face of the source record: a Wikipedia category membership
   in a secret-police collaborator list, naming no office and no body reached.
   The lead stays in the file; nothing is deleted.

Run: python3 resolve_capture.py <cases.geojson> <data/candidates.json>
"""
import json, sys, re, hashlib, collections

src, dest = sys.argv[1], sys.argv[2]

# office text -> body this map codes
OFFICE = [
    ("legis", r"\bmp\b|member of parliament|congress|senator|senate|deputy\b|bundestag|sejm|duma|assembly|councillor|council member|alderman|legislat|knesset|riksdag|parliament"),
    ("court", r"\bjudge\b|justice of|magistrat|prosecutor|attorney general|supreme court|constitutional court|tribunal"),
    ("exec", r"president of|prime minister|head of state|chancellor\b|monarch|\bking\b|\bemir\b"),
    ("cabinet", r"minister|secretary of state|deputy minister|state secretary|department head|director[- ]general|permanent secretary|governor of|mayor\b|prefect|regierungs|oberregierungs"),
    ("security", r"police|\bgarda\b|gendarm|interior ministry|army|military|general staff|colonel|\bmajor\b|sturmbannf|kriminalrat|border guard|customs"),
    ("company", r"\bceo\b|chief executive|board of directors|chairman of|managing director|company|corporation"),
]
INF_FROM_PART = {"venona": "state", "stb": "state", "mitrokhin": "state", "ipn": "state",
                 "secret_police_categories": "state"}
COLLAB_CATEGORY = re.compile(
    r"Inoffizieller Mitarbeiter|Tajni wsp|Spolupracovn|Сътрудници|Colaboratori|Agenti ŠtB|"
    r"Kettős ügynökök|współpracownicy", re.I)

gj = json.load(open(src, encoding="utf8"))
by_id = {}
for f in gj["features"]:
    p = f["properties"]
    by_id.setdefault("capture-" + hashlib.sha1((str(p.get("name")) + str(p.get("group"))).encode("utf8")).hexdigest()[:12], p)

def office_text(p):
    return " ".join(str(p.get(k) or "") for k in
                    ("offices held", "offices held (Wikidata)", "offices held (IPN)", "who they are", "rank")).lower()

d = json.load(open(dest, encoding="utf8"))
stats = collections.Counter()

for c in d["candidates"]:
    cid = str(c.get("id") or "")
    if not cid.startswith("capture-"): continue
    p = by_id.get(cid)
    if not p: stats["no source record"] += 1; continue

    # 1. bk from the office text
    if not c.get("bk"):
        ot = office_text(p)
        for val, pat in OFFICE:
            if re.search(pat, ot):
                c["bk"] = val
                c["note"] += (" Second pass, 29 November: bk derived as %s from the office text the record "
                              "carries, not from its branch field; still unverified." % val)
                stats["bk filled from office text"] += 1
                break

    # 2. inf from the record's own part
    if not c.get("inf"):
        val = INF_FROM_PART.get(p.get("part"))
        if not val and "Securities and Exchange" in str(p.get("source") or ""): val = "corp"
        if val:
            c["inf"] = val
            c["note"] += (" Second pass, 29 November: inf derived as %s from the record's own source and part, "
                          "not from its 'working for or tied to' field; still unverified." % val)
            stats["inf filled from part/source"] += 1

    # 3. structural failure on the face of the record
    if (c.get("status") == "discovered" and p.get("branch") == "no office recorded"
            and COLLAB_CATEGORY.search(str(p.get("category") or "") + str(p.get("section") or ""))):
        c["status"] = "rejected"
        c["note"] += (" Second pass, 29 November: REJECTED mechanically, not by reading. The record is a "
                      "Wikipedia category membership in a secret-police collaborator list. It names no office "
                      "and no body reached, and it describes a person informing TO a state's own secret police "
                      "rather than an outside party reaching into a body, so it fails both limbs of the test on "
                      "the face of the source. Kept here with the reason recorded; set it back to 'discovered' "
                      "if the person turns out to have held office.")
        stats["rejected: collaborator category, no office"] += 1

json.dump(d, open(dest, "w", encoding="utf8"), ensure_ascii=False, indent=1)

new = [c for c in d["candidates"] if str(c.get("id") or "").startswith("capture-")]
for k, v in sorted(stats.items()): print("  %-44s %d" % (k, v))
print()
print("staged leads:", len(new))
print("  status discovered        ", sum(1 for c in new if c["status"] == "discovered"))
print("  status duplicate_suspect ", sum(1 for c in new if c["status"] == "duplicate_suspect"))
print("  status rejected          ", sum(1 for c in new if c["status"] == "rejected"))
print("  still null inf           ", sum(1 for c in new if not c["inf"]))
print("  still null bk            ", sum(1 for c in new if not c["bk"]))
print("  null on either, and live ", sum(1 for c in new if c["status"] != "rejected" and (not c["inf"] or not c["bk"])))
