"""Adds the "Patterns behind the scenes" group to hate_violence.html.
Usage: python3 add_patterns.py <maps repo folder> <pattern json files ...>
Each json is {"patterns": [...]} or a list; patterns with "remove": true are skipped.
Writes discrimination_data/hate_patterns.json and patches hate_violence.html between
/* PATTERNS-... */ markers, so it can be run again."""
import json, re, sys
REPO, FILES = sys.argv[1], sys.argv[2:]
pats = []
for f in FILES:
    D = json.load(open(f)); L = D if isinstance(D, list) else D.get('patterns', [])
    pats += [p for p in L if not p.get('remove')]
for p in pats:
    p.pop('check_note', None)
json.dump({'_meta': {'title': 'Patterns behind the scenes of hate violence', 'what': "Researched patterns (every fact from a source listed in its timeline or 'confirmed by'; one source's word and what is unproven kept apart) and patterns counted from the map's own layers."}, 'patterns': pats},
          open(REPO + '/discrimination_data/hate_patterns.json', 'w'), ensure_ascii=False, separators=(',', ':'))
rows = []
for p in pats:
    sub = (p.get('hook') or '') + ' <a href="#" class="storybtn" data-story="pat_' + p['id'] + '">Open the story</a>'
    src = "Counted from this map's own layers" if p['id'] in ('overlap', 'peaks') else 'Court rulings, official inquiries, government designations and reports, peer-reviewed studies and reputable reporting; every source is listed in the story'
    rows.append('  { id: %s, g: "patterns", kind: "pattern", shape: "area", sw: RAMP.rose[4], pid: %s, unitWord: "countries", title: %s, sub: %s, source: %s, link: "" },' % (
        json.dumps('pat_' + p['id']), json.dumps(p['id']), json.dumps(p['title']), json.dumps(sub), json.dumps(src)))
RENDER = r'''/* PATTERNS-CODE-START: patterns behind the scenes: countries coloured by role, documented links as arcs, key places as dots */
const PAT_PAL = () => [RAMP.rose[4], RAMP.teal[3], RAMP.plum[2], RAMP.slate[3]];
function gcArc(a, b, n = 40) {
  const r = Math.PI / 180, l1 = a[0] * r, p1 = a[1] * r, l2 = b[0] * r, p2 = b[1] * r;
  const d = 2 * Math.asin(Math.sqrt(Math.sin((p2 - p1) / 2) ** 2 + Math.cos(p1) * Math.cos(p2) * Math.sin((l2 - l1) / 2) ** 2)); if (!d) return [a, b];
  const out = []; for (let i = 0; i <= n; i++) { const f = i / n, A1 = Math.sin((1 - f) * d) / Math.sin(d), B1 = Math.sin(f * d) / Math.sin(d);
    const x = A1 * Math.cos(p1) * Math.cos(l1) + B1 * Math.cos(p2) * Math.cos(l2), y = A1 * Math.cos(p1) * Math.sin(l1) + B1 * Math.cos(p2) * Math.sin(l2), z = A1 * Math.sin(p1) + B1 * Math.sin(p2);
    out.push([Math.atan2(y, x) / r, Math.atan2(z, Math.hypot(x, y)) / r]); }
  for (let i = 1; i < out.length; i++) { while (out[i][0] - out[i - 1][0] > 180) out[i][0] -= 360; while (out[i][0] - out[i - 1][0] < -180) out[i][0] += 360; }
  return out;
}
const linkOrSrc = (u, t) => u ? A(u, t) : esc(t);
function patternStory(P) {
  const sec = (t, h) => h ? `<details><summary>${esc(t)}</summary>${h}</details>` : "";
  return `<p class="hook"><i>${esc(P.hook || "")}</i></p>` + String(P.summary || "").split(/\n\n+/).map((x) => `<p>${esc(x)}</p>`).join("") +
    sec(`Timeline (${(P.timeline || []).length})`, (P.timeline || []).length ? tbl(["Year", "What happened"], P.timeline.map((t) => [esc(t.year), t.source_url ? `${esc(t.event)} ${A(t.source_url, "source")}` : esc(t.event)])) : "") +
    sec(`Confirmed by (${(P.confirmed_by || []).length})`, (P.confirmed_by || []).length ? `<ul>${P.confirmed_by.map((c) => `<li>${linkOrSrc(c.url, c.title)}</li>`).join("")}</ul>` : "") +
    sec(`One source's word only (${(P.claims_per_author || []).length})`, (P.claims_per_author || []).length ? `<ul>${P.claims_per_author.map((c) => `<li><b>${esc(c.author)}</b>${c.work ? `, ${esc(c.work)}` : ""}: ${esc(c.claim)}${c.status ? ` <span class="where">${esc(c.status)}</span>` : ""}</li>`).join("")}</ul>` : "") +
    sec(`Not proven (${(P.uncertain || []).length})`, (P.uncertain || []).length ? `<ul>${P.uncertain.map((u) => `<li>${esc(u)}</li>`).join("")}</ul>` : "");
}
const PATTERNS = {};
async function loadPattern(r) {
  const D = await dataFile("hate_patterns.json"); const P = D.patterns.find((p) => p.id === r.pid); if (!P) throw new Error("pattern not found");
  PATTERNS[r.id] = P;
  const roles = [...new Set((P.countries || []).map((c) => c.role))], pal = PAT_PAL(), story = patternStory(P);
  const feats = (P.countries || []).map((c) => { const nm = BOUNDS_NAME[c.iso3] || c.iso3; return { iso3: c.iso3, name: nm, col: pal[roles.indexOf(c.role) % 4],
    box: `<div class="ch-pop"><h3>${esc(nm)}</h3><div class="meta">${esc(P.title)} · ${esc(c.role)}</div><p>${esc(c.note || "")}</p><details><summary>The whole pattern</summary>${story}</details></div>` }; });
  shade(r, feats, roles.map((t, i) => [pal[i % 4], t]));
  const dark = BASE === "night" || BASE === "jurassic" || BASE === "hell", lc = dark ? "#f0c8d0" : "#5a1f33";
  const g = L.layerGroup(), lines = [], places = [];
  for (const l of P.links || []) { if (!l.a || !l.b) continue; const arc = gcArc(l.a, l.b); lines.push({ arc, l });
    const pop = `<div class="ch-pop"><h3>${esc(l.from)} → ${esc(l.to)}</h3><div class="meta">${esc(l.years || "")}</div><p>${esc(l.label || "")}</p><p class="where">Part of: ${esc(P.title)}</p></div>`;
    const shifts = [0]; if (arc.some(([x]) => x > 180)) shifts.push(-360); if (arc.some(([x]) => x < -180)) shifts.push(360);   // an arc across the date line is drawn on both sides
    for (const sh of shifts) L.polyline(arc.map(([x, y]) => [y, x + sh]), { color: lc, weight: 1.6, opacity: 0.85, dashArray: "4 3", bubblingMouseEvents: false }).bindPopup(pop, { maxWidth: 360 }).addTo(g); }
  for (const p of P.places || []) { if (p.lat == null || p.lon == null) continue; places.push(p);
    L.circleMarker([p.lat, p.lon], { radius: 5.5, color: dark ? "#1a1216" : "#f6f0f4", weight: 1, fillColor: lc, fillOpacity: 0.95, bubblingMouseEvents: false }).bindPopup(`<div class="ch-pop"><h3>${esc(p.name)}</h3><div class="meta">${esc(p.year || "")}</div><p>${esc(p.note || "")}</p>${p.source_url ? `<p>${A(p.source_url, "Source")}</p>` : ""}<p class="where">Part of: ${esc(P.title)}</p></div>`, { maxWidth: 360 }).addTo(g); }
  Object.assign(SHADES[r.id], { extra: g, lines, places, story });
  return { n: feats.length, made: `${lines.length} links, ${places.length} places` };
}
function showStory(id) {
  const P = PATTERNS[id]; if (!P) return;
  const html = `<div class="ch-pop"><h3>${esc(P.title)}</h3>${patternStory(P)}</div>`;
  if (GLOBE.on && GLOBE.map) new maplibregl.Popup({ maxWidth: "420px", className: "gpop" }).setLngLat(GLOBE.map.getCenter()).setHTML(html).addTo(GLOBE.map);
  else L.popup({ maxWidth: 420 }).setLatLng(map.getCenter()).setContent(html).openOn(map);
}
document.addEventListener("click", (e) => { const b = e.target.closest("[data-story]"); if (!b) return; e.preventDefault(); const id = b.dataset.story;
  const inp = ROW_EL[id] && ROW_EL[id].lab.querySelector("input"); if (inp && !inp.checked) { inp.checked = true; tick(); }
  let n = 0; const go = () => PATTERNS[id] ? showStory(id) : n++ < 60 && setTimeout(go, 200); go(); });
/* PATTERNS-CODE-END */
'''
p = REPO + '/hate_violence.html'; s = open(p).read()
def strip(s, a, b):
    i = s.find(a)
    if i < 0: return s
    j = s.index(b, i) + len(b); return s[:i] + s[j:]
s = strip(s, '/* PATTERNS-CODE-START', '/* PATTERNS-CODE-END */\n')
s = strip(s, '  /* PATTERNS-ROWS-START */', '/* PATTERNS-ROWS-END */\n')
# group
G = '  ["patterns", "Patterns behind the scenes", "Who organises, inspires, funds, shelters and protects the people behind hate violence, and what may grow next. Each pattern colours the countries by their part in it and draws its documented links; click a country, a line or a dot, or open the story. Only what records confirm is stated as fact; one source\'s word and what is unproven are kept apart in each story."],\n'
if '["patterns", "Patterns behind the scenes"' not in s:
    s = s.replace('const GROUPS = [\n', 'const GROUPS = [\n' + G, 1)
# rows before the end of ROWS
i = s.index('const ROWS = ['); j = s.index('\n];', i)
s = s[:j] + '\n  /* PATTERNS-ROWS-START */\n' + '\n'.join(rows) + '\n  /* PATTERNS-ROWS-END */' + s[j:]
# keep pattern rows on this map
a = 'if (!both && (MAP_KIND === "viol") !== VIOLENCE.has(r.id)) ROWS.splice(i, 1);'
if a in s: s = s.replace(a, 'if (!both && (MAP_KIND === "viol") !== (VIOLENCE.has(r.id) || r.g === "patterns")) ROWS.splice(i, 1);')
# renderer and loader
s = s.replace('const LOADERS = {', RENDER + 'const LOADERS = {', 1)
if 'pattern: loadPattern' not in s: s = s.replace('const LOADERS = { geo: loadGeo,', 'const LOADERS = { geo: loadGeo, pattern: loadPattern,', 1)
# flat map: lines and places follow the row
a = '    if (on && !map.hasLayer(sh.layer)) sh.layer.addTo(map); else if (!on && map.hasLayer(sh.layer)) map.removeLayer(sh.layer);\n'
if a + '    if (sh.extra)' not in s:
    s = s.replace(a, a + '    if (sh.extra) { if (on && !map.hasLayer(sh.extra)) sh.extra.addTo(map); else if (!on && map.hasLayer(sh.extra)) map.removeLayer(sh.extra); }\n', 1)
# globe: lines and places
a = '  (GLOBE.labels || []).forEach((mk) => mk.remove()); GLOBE.labels = [];'
g = '''  for (const row of ROWS) { const sh = SHADES[row.id]; if (!sh || !ON.has(row.id) || !sh.lines) continue;   /* pattern lines and places */
    const lc = (BASE === "night" || BASE === "jurassic" || BASE === "hell") ? "#f0c8d0" : "#5a1f33";
    for (const { arc } of sh.lines) areas.push({ type: "Feature", geometry: { type: "LineString", coordinates: arc }, properties: { c: lc, lc, o: 0 } });
    for (const p of sh.places) pts.push({ type: "Feature", geometry: { type: "Point", coordinates: [p.lon, p.lat] }, properties: { r: 5, c: lc, fo: 0.95, sc: "#1a1216", sw: 1 } }); }
'''
if '/* pattern lines and places */' not in s: s = s.replace(a, g + a, 1)
if '.storybtn{' not in s:
    s = s.replace('</style>', '.hook{color:var(--ink);margin:2px 0 8px}.storybtn{display:inline-block;margin-top:4px;color:var(--ink);text-decoration:underline;cursor:pointer}\n</style>', 1)
open(p, 'w').write(s)
print('patterns', len(pats))
