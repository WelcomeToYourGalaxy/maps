"""Turns wars_militaries_weapons.html into a map of the present: keeps only wars still being fought or ended since 2020 (the rest moved to who_invaded_whom.html),
and adds UNHCR refugee figures and the organisations governments list as terrorist (Wikidata). Inputs: the saved query results in ../ext. Run: python3 build_today.py <path to wars_militaries_weapons.html>"""
import json, re, sys, os, collections, math, datetime
ext = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ext"); J = lambda n: json.load(open(os.path.join(ext, n)))
READ = "29 November 2026"
# ---------- refugees (UNHCR Refugee Data Finder API) ----------
num = lambda v: 0 if v in ("-", None, "") else int(v)
by = {}
def C(iso, name):
    return by.setdefault(iso, {"name": name, "out": {}, "in": {}, "to": [], "frm": []})
for r in J("u_coo_2024.json")["items"]:
    if r["coo_iso"] in ("-", None): continue
    C(r["coo_iso"], r["coo_name"])["out"] = {k: num(r[k]) for k in ("refugees", "asylum_seekers", "oip", "idps", "returned_refugees", "returned_idps", "stateless", "ooc")}
for r in J("u_coa_2024.json")["items"]:
    if r["coa_iso"] in ("-", None): continue
    C(r["coa_iso"], r["coa_name"])["in"] = {k: num(r[k]) for k in ("refugees", "asylum_seekers", "oip", "idps", "stateless", "ooc", "hst")}
fl = collections.defaultdict(list); fr = collections.defaultdict(list)
for p in range(1, 8):
    for r in J("u_flow_%d.json" % p)["items"]:
        n = num(r["refugees"]) + num(r["asylum_seekers"]) + num(r["oip"])
        if n <= 0 or r["coo_iso"] in ("-", None) or r["coa_iso"] in ("-", None) or r["coo_iso"] == r["coa_iso"]: continue
        fl[r["coo_iso"]].append([r["coa_name"], n]); fr[r["coa_iso"]].append([r["coo_name"], n])
for iso, c in by.items():
    c["to"] = sorted(fl.get(iso, []), key=lambda x: -x[1])[:10]; c["nto"] = len(fl.get(iso, []))
    c["frm"] = sorted(fr.get(iso, []), key=lambda x: -x[1])[:10]; c["nfrm"] = len(fr.get(iso, []))
import subprocess
def api(path):
    r = subprocess.run(["curl", "-s", "-m", "60", "https://api.unhcr.org/population/v1/" + path], capture_output=True, text=True); return json.loads(r.stdout)["items"]
for r in api("unrwa/?limit=1000&yearFrom=2024&yearTo=2024&coa_all=true"):
    if r["coa_iso"] not in ("-", None): C(r["coa_iso"], r["coa_name"])["unrwa"] = num(r["total"])
for r in api("idmc/?limit=1000&yearFrom=2024&yearTo=2024&coo_all=true"):
    if r["coo_iso"] not in ("-", None): C(r["coo_iso"], r["coo_name"])["idmc"] = num(r["total"])
world = api("population/?limit=10&yearFrom=2024&yearTo=2024")[0]
REF = {"year": 2024, "read": READ, "world": {k: num(v) for k, v in world.items() if k not in ("year",) and not k.startswith("co")}, "by": by}
print("refugee countries", len(by), "world", REF["world"])
# ---------- organisations listed as terrorist (Wikidata) ----------
core = {}
for r in J("t_core.json")["results"]["bindings"]:
    q = r["o"]["value"]; c = core.setdefault(q, {"q": q, "props": collections.defaultdict(list)})
    for k in ("l", "d", "inc", "dis", "art"):
        if k in r and k not in c: c[k] = r[k]["value"]
PN = {"P159": "hq", "P17": "country", "P1142": "ideology", "P3461": "listed", "P2541": "area", "P112": "founder", "P361": "partof", "P488": "leader", "P1813": "short", "P740": "formed_at"}
for r in J("t_props.json")["results"]["bindings"]:
    c = core.get(r["o"]["value"]);
    if not c: continue
    k = PN[r["p"]["value"].rsplit("/", 1)[1]]; v = r.get("vl", {}).get("value") or (r["v"]["value"] if r["v"]["type"] == "literal" else None)
    if v is None: continue
    pt = None
    if "c" in r:
        m = re.match(r"Point\(([-\d.eE]+) ([-\d.eE]+)\)", r["c"]["value"]);
        if m: pt = [float(m.group(1)), float(m.group(2))]
    if not any(x[0] == v for x in c["props"][k]): c["props"][k].append([v, pt])
def yr(s):
    m = re.match(r"^(-?\d+)-", s or ""); return int(m.group(1)) if m else None
# organisations with no English name in Wikidata: the name it has in another language, said to be so
LANG = {"fr": "French", "it": "Italian", "ca": "Catalan", "ru": "Russian", "fi": "Finnish", "he": "Hebrew", "id": "Indonesian", "bg": "Bulgarian", "nl": "Dutch", "cs": "Czech", "ro": "Romanian", "es": "Spanish", "de": "German", "ar": "Arabic", "pt": "Portuguese", "tr": "Turkish"}
other = collections.defaultdict(dict)
for r in J("t_labels.json")["results"]["bindings"]:
    o = other[r["o"]["value"]]; lg = r["l"]["xml:lang"]; o.setdefault("l", {}).setdefault(lg, r["l"]["value"])
    if "d" in r and r["d"].get("xml:lang") == lg: o.setdefault("d", {})[lg] = r["d"]["value"]
for q, c in core.items():
    if "l" in c or q not in other: continue
    L = other[q]["l"]; lg = next((x for x in ("fr", "es", "it", "de", "pt", "ca", "nl") if x in L), sorted(L)[0])
    c["l"] = L[lg]; c["lang"] = LANG.get(lg, lg)
    if other[q].get("d", {}).get(lg): c["d"] = other[q]["d"][lg]
feats = []; unplaced = []; old = []; oldrec = []; nolabel = 0; seen_at = collections.Counter()
for c in sorted(core.values(), key=lambda c: c.get("l", "")):
    if "l" not in c: nolabel += 1; continue
    P = c["props"]; names = lambda k: [x[0] for x in P.get(k, [])]
    at = how = None
    for k, txt in (("hq", "at its headquarters as Wikidata gives them, {}"), ("formed_at", "where Wikidata says it was formed, {}"), ("area", "at the middle of {}, where Wikidata says it operates; not a base"), ("country", "at the middle of {}, the country Wikidata gives for it; not a base")):
        hit = next((x for x in P.get(k, []) if x[1]), None)
        if hit: at, how = hit[1], txt.format(hit[0]); break
    inc, dis = yr(c.get("inc")), yr(c.get("dis"))
    parts = []
    if c.get("lang"): parts.append("Wikidata has no English name for it; this is its name in %s." % c["lang"])
    if c.get("d"): parts.append(c["d"][0].upper() + c["d"][1:] + ".")
    if inc: parts.append("Founded in %d%s." % (inc, (", dissolved in %d" % dis) if dis else ""))
    elif dis: parts.append("Dissolved in %d." % dis)
    for k, lab in (("hq", "Headquarters"), ("country", "Country"), ("area", "Active in"), ("ideology", "Ideology"), ("founder", "Founded by"), ("leader", "Led by"), ("partof", "Part of")):
        if names(k): parts.append(lab + ": " + ", ".join(names(k)[:12]) + ".")
    listed = names("listed")
    parts.append(("Listed as a terrorist organisation by: " + ", ".join(sorted(listed)) + ".") if listed else "Wikidata classes it as a terrorist organisation and records no government that lists it.")
    p = {"name": c["l"], "group": "dissolved" if dis else ("listed by a government" if listed else "classed in Wikidata, no listing recorded"), "what": c.get("d", ""), "description": " ".join(parts), "listed": ", ".join(sorted(listed)), "founded": inc, "dissolved": dis, "short": ", ".join(names("short")[:3]), "wikidata": c["q"].replace("http://", "https://"), "wikipedia": c.get("art", ""), "position": ("Placed " + how + ".") if how else ""}
    if dis and dis < 2020:
        old.append(c["l"])
        if at: oldrec.append([round(at[0], 3), round(at[1], 3), inc or dis, dis, c["l"], " ".join(parts), c["q"].replace("http://", "https://")])
        continue
    if not at: unplaced.append(c["l"]); continue
    key = (round(at[0], 3), round(at[1], 3)); n = seen_at[key]; seen_at[key] += 1
    if n:  # fan out the ones that share a point (a country's middle, a capital), so each can be clicked
        a = n * 2.39996; rad = 0.18 * math.sqrt(n); at = [at[0] + rad * math.cos(a), at[1] + rad * math.sin(a) * 0.8]
        p["position"] += " Moved a little aside so that it does not sit under others placed at the same point."
    feats.append({"type": "Feature", "properties": {k: v for k, v in p.items() if v not in (None, "")}, "geometry": {"type": "Point", "coordinates": [round(at[0], 4), round(at[1], 4)]}})
json.dump(oldrec, open(os.path.join(ext, "terr_old.json"), "w"))
TERR = {"type": "FeatureCollection", "source": "Wikidata (CC0)", "made": READ, "unplaced": sorted(unplaced), "features": feats}
print("organisations", len(core), "no name in any language", nolabel, "placed", len(feats), "no place", len(unplaced), "dissolved before 2020 (left off)", len(old), collections.Counter(f["properties"]["group"] for f in feats))
# ---------- patch the page ----------
path = sys.argv[1]; s = open(path, encoding="utf8").read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
if "const REFUGEES =" not in s:
    assert "const GROUPS = [" in s
    i = s.index('const WARS = {"wars":'); j = s.index("\n", i); W = json.loads(s[i + 13:j].rstrip().rstrip(";"))
    keep = [w for w in W["wars"] if w.get("y1") in (None, "") or float(w["y1"]) >= 2020]
    print("wars kept", len(keep), "of", len(W["wars"]), [w["n"] for w in keep])
    W["wars"] = keep
    s = s[:i] + "const WARS = " + json.dumps(W, ensure_ascii=False, separators=(",", ":")) + ";" + s[j:]
    rep("const GROUPS = [", "const REFUGEES = /*REF*/null/*REF*/;\nconst TERR = /*TERR*/null/*TERR*/;\nconst GROUPS = [")
    rep("Where the fighting is and was, where the armies sit,", "Where the fighting is now, who has fled it, where the armies sit,")
    rep("<p>Built ${esc(BUILT)}.</p>", "<p>This map covers the present and the last few years. The wars that ended before 2020, with the battles and invasions of the past, are on the <a href='https://welcometoyourgalaxy.github.io/maps/who_invaded_whom.html' target='_blank' rel='noopener'>Who Invaded Whom</a> map.</p><p>Organisations listed as terrorist: ${TERR.features.length} are on the map. ${TERR.unplaced.length} more are in Wikidata's list with no headquarters, country or area recorded, so they cannot be placed: ${esc(TERR.unplaced.join(\"; \"))}.</p><p>Built ${esc(BUILT)}.</p>")
    rep('["history", "Wars through history", ""],', '["history", "Wars being fought now", ""],')
    rep('title: "The deadliest wars in history, with a timeline (Wikipedia, List of wars by death toll)"', 'title: "Wars still being fought, or ended since 2020, with a timeline (Wikipedia, List of wars by death toll)"')
    rep('''sub: "Every war on Wikipedia's List of wars by death toll, and the Cold War:''', '''sub: "The wars on Wikipedia's List of wars by death toll that are still being fought or ended in 2020 or later; the wars of the past are on the Who Invaded Whom map (the next row). For each:''')
    rep('<span class="tlt">The deadliest wars in history: a timeline</span>', '<span class="tlt">Wars still being fought, or ended since 2020: a timeline</span>')
    rep('''  { id: "news7", g: "fight",''', '''  { id: "pastwars", g: "history", title: "Wars, battles and invasions of the past: the Who Invaded Whom map", col: "#86354f", kind: "link", url: "https://welcometoyourgalaxy.github.io/maps/who_invaded_whom.html",
    sub: "Opens the history map in a new tab. Every war on Wikipedia's List of wars by death toll, about 11,600 battles, and the written accounts of invasions from the first humans to this year are there; the wars that ended before 2020 were moved to it from this map." },
  { id: "news7", g: "fight",''')
    rep('''  { id: "minefields", g: "fight",''', '''  { id: "terror", g: "fight", title: "Organisations that governments list as terrorist, or that Wikidata classes so, each with who lists it (Wikidata)", col: "#b07a8a",
    sub: "Every organisation Wikidata records as listed as terrorist by a government or international body, or classes as a terrorist organisation, with a short description put together from its record: what it is, when it was founded, where it is based and active, its ideology, and which governments list it. Governments disagree about who belongs on such a list, so each box names who does the listing. Dissolved organisations are rings. Wikidata is edited by anyone and is not complete.",
    kind: "points", url: URL.createObjectURL(new Blob([JSON.stringify(TERR)], { type: "application/json" })), source: "Wikidata (CC0), read " + TERR.made, link: "https://www.wikidata.org/wiki/Property:P3461", on: true,
    year: (p) => [p.founded || null, p.dissolved || null], ring: (p) => p.dissolved != null, box: "terror" },
  { id: "minefields", g: "fight",''')
    rep('''  ["forces", "Forces and alliances now", ""],''', '''  ["refugees", "Refugees and displaced people", ""],
  ["forces", "Forces and alliances now", ""],''')
    UN = 'kind: "unhcr", shape: "area", col: "#6e5f52", source: "UNHCR Refugee Data Finder (CC BY 4.0), with UNRWA and IDMC figures as UNHCR republishes them; end of " + REFUGEES.year + ", read " + REFUGEES.read, link: "https://www.unhcr.org/refugee-statistics/"'
    rep('''  { id: "aircraft", g: "forces",''', '''  { id: "ref_from", g: "refugees", title: "Refugees and asylum seekers who have fled each country (UNHCR)", field: "from", on: true, %s,
    sub: "Each country shaded by the people from it living abroad as refugees, as asylum seekers, or as others UNHCR counts as needing international protection. The box gives each figure, the ten countries most of them are in, and the people displaced inside the country." },
  { id: "ref_host", g: "refugees", title: "Refugees and asylum seekers each country hosts (UNHCR, UNRWA)", field: "host", on: false, %s,
    sub: "Each country shaded by the refugees, asylum seekers and others needing international protection living in it, with Palestine refugees registered with UNRWA added where there are any. The box gives each figure and the ten countries most of them came from." },
  { id: "ref_idp", g: "refugees", title: "People displaced inside their own country by conflict and violence (IDMC, UNHCR)", field: "idp", on: false, %s,
    sub: "Each country shaded by the Internal Displacement Monitoring Centre's count of people forced from their homes who have not crossed a border; where IDMC has no figure, UNHCR's count of displaced people it protects or assists." },
  { id: "ref_stateless", g: "refugees", title: "People with no nationality, by the country they live in (UNHCR)", field: "stateless", on: false, %s,
    sub: "Each country shaded by the people living in it whom no state counts as its citizen, as reported to UNHCR. Many countries report no figure, so the true number is higher." },
  { id: "aircraft", g: "forces",''' % (UN, UN, UN, UN))
    rep(''': r.kind === "owid" ? loadOwid(r)''', ''': r.kind === "unhcr" ? loadUnhcr(r) : r.kind === "owid" ? loadOwid(r)''')
    rep('''async function loadAlliances(r) {''', '''/* refugees: UNHCR's end-of-year figures, kept in the page */
async function loadUnhcr(r) {
  const N = (v) => Number(v || 0).toLocaleString("en"), by = REFUGEES.by, rows = [];
  const val = { from: (c) => (c.out.refugees || 0) + (c.out.asylum_seekers || 0) + (c.out.oip || 0), host: (c) => (c.in.refugees || 0) + (c.in.asylum_seekers || 0) + (c.in.oip || 0) + (c.unrwa || 0), idp: (c) => (c.idmc != null ? c.idmc : c.out.idps || 0), stateless: (c) => c.in.stateless || 0 }[r.field];
  for (const iso3 of Object.keys(by)) { const v = val(by[iso3]); if (v > 0) rows.push({ iso3, c: by[iso3], v }); }
  const rp = rampOf(rows.map((x) => x.v), OWID_RAMP), feats = [];
  const li = (t, v) => (v ? `<li>${esc(t)}: ${N(v)}</li>` : ""), top = (a, n, w) => (a.length ? `<p class="where">${esc(w)}${n > a.length ? ` (the ${a.length} largest of ${n})` : ""}:</p><ul>${a.map(([nm, k]) => `<li>${esc(nm)}: ${N(k)}</li>`).join("")}</ul>` : "");
  for (const { iso3, c, v } of rows) {
    const o = c.out, h = c.in;
    feats.push({ iso3, name: c.name, v, col: rp.colourOf(v), box: `<div class="ch-pop"><h3>${esc(c.name)}</h3><div class="meta">${esc(r.title)}</div><div class="big">${N(v)}</div><div class="meta">at the end of ${REFUGEES.year}</div>` +
      `<p class="where">People from ${esc(c.name)}:</p><ul>${li("Refugees abroad", o.refugees)}${li("Asylum seekers abroad, waiting for a decision", o.asylum_seekers)}${li("Others abroad needing international protection", o.oip)}${li("Displaced inside the country by conflict or violence (IDMC)", c.idmc)}${li("Displaced inside the country and protected or assisted by UNHCR", o.idps)}${li("Refugees who went home during the year", o.returned_refugees)}</ul>${top(c.to, c.nto, "Where those abroad are")}` +
      `<p class="where">People living in ${esc(c.name)}:</p><ul>${li("Refugees", h.refugees)}${li("Asylum seekers waiting for a decision", h.asylum_seekers)}${li("Others needing international protection", h.oip)}${li("Palestine refugees registered with UNRWA", c.unrwa)}${li("People with no nationality", h.stateless)}</ul>${top(c.frm, c.nfrm, "Where they came from")}` +
      `<div class="src">Sources<ul><li><a href="https://www.unhcr.org/refugee-statistics/" target="_blank" rel="noopener">UNHCR Refugee Data Finder</a> (CC BY 4.0), figures for the end of ${REFUGEES.year}, read ${esc(REFUGEES.read)}</li><li>Palestine refugees: UNRWA; internal displacement: Internal Displacement Monitoring Centre; both as UNHCR republishes them</li></ul></div></div>` });
  }
  shade(r, feats, rp.key.map(([c, t]) => [c, `${t} people`]));
  const w = REFUGEES.world;
  return { n: feats.length, made: `end of ${REFUGEES.year}: ${N(w.refugees)} refugees, ${N(w.asylum_seekers)} asylum seekers and ${N(w.idps)} displaced inside their own country worldwide, by UNHCR's count` };
}
async function loadAlliances(r) {''')
    rep('''  if (row.id === "storage") return''', '''  if (row.box === "terror") return `<div class="ch-pop"><h3>${esc(p.name)}</h3>${p.short ? `<div class="meta">${esc(p.short)}</div>` : ""}${tag(p.group)}<p>${esc(p.description)}</p>${p.position ? `<p class="where">${esc(p.position)}</p>` : ""}<div class="src">Sources<ul><li><a href="${esc(p.wikidata)}" target="_blank" rel="noopener">Wikidata</a> (CC0), read ${esc(TERR.made)}</li>${p.wikipedia ? `<li>${linkify(p.wikipedia)}</li>` : ""}</ul></div></div>`;
  if (row.id === "storage") return''')
if "/*TODAY2*/" not in s:   # the past moved out: closed bases, disbanded units and former alliance memberships are on who_invaded_whom.html
    rep("async function loadKinds(r) {", "/*TODAY2*/\nasync function loadKinds(r) {")
    rep("    const c = coordsOf(f); if (!c) continue; const p = f.properties || {};\n    const yr = r.year(p);", "    const c = coordsOf(f); if (!c) continue; const p = f.properties || {};\n    if (/^k_(bases|air|naval)$/.test(r.id) && (p.closed || /closed|no longer in use/i.test(String(p.status || \"\")))) continue;\n    const yr = r.year(p);")
    for t in ("Army bases, barracks, garrisons, armouries and depots", "Air bases and military airfields", "Naval bases and stations"):
        rep('title: "%s, in use and closed"' % t, 'title: "%s, in use"' % t)
    rep("    const c = coordsOf(f); if (!c) continue; const p = f.properties || {};\n    const yr = r.year ? r.year(p) : [null, null];", "    const c = coordsOf(f); if (!c) continue; const p = f.properties || {};\n    if (r.keep && !r.keep(p)) continue;\n    const yr = r.year ? r.year(p) : [null, null];")
    rep('title: "Military units at their headquarters, active and disbanded (Wikidata)", col: "#7fa0e0",', 'title: "Military units at their headquarters, active or with no end recorded (Wikidata)", col: "#7fa0e0", keep: (p) => p.disbanded == null || p.disbanded === "",')
    rep("Disbanded units are rings.", "Disbanded units, closed bases and past alliance memberships are on the Who Invaded Whom map.")
    rep('title: "Military alliances each state belongs to, now and in the past (Wikidata)"', 'title: "Military alliances each state belongs to now (Wikidata)"')
    rep('if (v == null || v === "never a member" || v === 0 || v === "0") continue;', 'if (v == null || v === "never a member" || v === "former member" || v === 0 || v === "0") continue;')
    rep('const list = String(p.list || "").split("\\n").filter(Boolean);', 'const list = String(p.list || "").split("\\n").filter((l) => l && /to now/.test(l));')
    rep("<p>Memberships Wikidata records, with the years:</p>", "<p>Memberships Wikidata records as current, with the year each began:</p>")
    rep('[[BLUE_RAMP[3], "member now"], [BLUE_RAMP[1], "former member"]]', '[[BLUE_RAMP[3], "member now"]]')
if "/*TODAY3*/" not in s:   # castles and forts are historic sites, not places in military use: they are on who_invaded_whom.html
    rep('  { id: "k_forts", g: "bases", title: "Castles, forts and other fortifications, mostly historic (Wikidata)", col: "#6d6a8a", kind: "kinds", file: "forts", on: true },', '  /*TODAY3*/ { id: "k_forts_link", g: "bases", title: "Castles, forts and other fortifications of the past: on the Who Invaded Whom map", col: "#6d6a8a", kind: "link", url: "https://welcometoyourgalaxy.github.io/maps/who_invaded_whom.html", sub: "Opens the history map in a new tab. The 84,000 castles, hillforts, city gates and ruins that Wikidata lists were moved there, since almost none is in military use today." },')
if "/*TODAY4*/" not in s:   # events dated before 2020 are on who_invaded_whom.html; the captured-officials layers are on infiltration.html
    rep("const ROW = Object.fromEntries(ROWS.map((r) => [r.id, r]));", "/*TODAY4*/ for (let i = ROWS.length - 1; i >= 0; i--) if (ROWS[i].g === \"capture\") ROWS.splice(i, 1);\nfor (let i = GROUPS.length - 1; i >= 0; i--) if (GROUPS[i][0] === \"capture\") GROUPS.splice(i, 1);\nconst ROW = Object.fromEntries(ROWS.map((r) => [r.id, r]));")
    rep('''  { id: "news7", g: "fight",''', '''  { id: "capmoved", g: "history", title: "Planted, bought or captured officials and companies: on the Infiltration map", col: "#7a1f3d", kind: "link", url: "https://welcometoyourgalaxy.github.io/maps/infiltration.html",
    sub: "Opens the Infiltration map in a new tab. The case-by-case layers (court convictions, opened secret-police files, bribery settlements, foreign-agent registrations, debarments, the UK sanctions list) were moved there." },
  { id: "news7", g: "fight",''')
    rep('title: "Terrorist attacks recorded in Wikidata, by decade", col: "#8fb8cf",', 'title: "Terrorist attacks since 2020 recorded in Wikidata", col: "#8fb8cf", keep: (p) => (yearOf(p.date) || 0) >= 2020,')
    rep('title: "Armed clashes since 1989 in which at least one person died (UCDP)", col: "#9fb3c8",\n    sub:', 'title: "Armed clashes since 2020 in which at least one person died (UCDP)", col: "#9fb3c8",\n    sub:')
    rep('const y = +String(p.x_date || "").slice(0, 4); if (y && (y < f.a || y > f.b)) return false;', 'const y = +String(p.x_date || "").slice(0, 4); if (y && (y < 2020 || y < f.a || y > f.b)) return false;')
    rep("for (const [ci, yr, k, n, d] of U.e) {", "for (const [ci, yr, k, n, d] of U.e) { if (yr < 2020) continue;")
    rep("    if (/^k_(bases|air|naval)$/.test(r.id)", "    if (r.id === \"k_nuclear\" && p[\"nuclear_explosion:date:utc\"] && (yearOf(p[\"nuclear_explosion:date:utc\"]) || 0) < 2020) continue;\n    if (/^k_(bases|air|naval)$/.test(r.id)")
    rep('title: "Nuclear explosion and test sites, and missile launch sites (OpenStreetMap, Wikidata)"', 'title: "Nuclear test sites and missile launch sites (OpenStreetMap, Wikidata)"')
    rep('        <button type="button" data-t="cold">Cold War (1945 to 1991)</button>\n', '')
    rep('        <button type="button" data-t="before">Before 1945</button>\n', '')
    rep("where the nuclear weapons are kept and tested, what each state spends on its forces, and the officials and companies found working for someone other than the people they answer to.", "where the nuclear weapons are kept and tested, and what each state spends on its forces.")
s = re.sub(r"/\*REF\*/.*?/\*REF\*/", lambda m: "/*REF*/" + json.dumps(REF, ensure_ascii=False, separators=(",", ":")) + "/*REF*/", s, count=1, flags=re.S)
s = re.sub(r"/\*TERR\*/.*?/\*TERR\*/", lambda m: "/*TERR*/" + json.dumps(TERR, ensure_ascii=False, separators=(",", ":")) + "/*TERR*/", s, count=1, flags=re.S)
open(path, "w", encoding="utf8").write(s); print("wrote", path, round(len(s.encode()) / 1e6, 2), "MB")
