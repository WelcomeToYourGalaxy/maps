# -*- coding: utf-8 -*-
# Round 2 changes to the shared engine, run by build.py after its own substitutions (uses its h, sub and re).
# 1. bodies stay at their exact head-office position at every zoom (no fanning around the city)
a = h.index("function playerFeatures() {"); b = h.index("function setPlayers()")
h = h[:a] + """function playerFeatures() {
  // each body is drawn at its own head office, at every zoom; bodies that share a building were set a few metres apart in the data
  const vis = PLAY.filter((p) => !S.off[p.t] && !(S.bigOnly && p.sm && !STORY.f) && !(((S.topOnly && !STORY.f) || TOPSTEP) && !p.top));
  return FC(vis.map((p) => ptF([p.lng, p.lat], { k: p.k, n: p.n, t: p.t, c: typeCol(p.t), fp: 0 })));
}
""" + h[b:]
sub("""  let fanT = 0; map.on("zoom", () => { const t = performance.now(); if (t - fanT > 90) { fanT = t; setPlayers(); } }); map.on("zoomend", setPlayers);""", "")
sub("""/* ---------- players: clustered at world scale, fanned around their city once zoomed in ---------- */""", """/* ---------- players: each at its head office ---------- */""")

# 2. a stronger highlight for the bodies a slide names: a soft glow, a white ring and a dark outer ring, visible on every basemap
sub("""  addL({ id: "players-hi", type: "circle", source: "players", filter: ["in", ["get", "k"], ["literal", []]],
    paint: { "circle-radius": 11, "circle-color": "rgba(0,0,0,0)", "circle-stroke-color": P.ln, "circle-stroke-width": 2 } });""",
"""  addL({ id: "players-glow", type: "circle", source: "players", filter: ["in", ["get", "k"], ["literal", []]],
    paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 15, 6, 19], "circle-color": "#ffffff", "circle-opacity": 0.22, "circle-blur": 0.55, "circle-pitch-alignment": "map" } });
  addL({ id: "players-hi2", type: "circle", source: "players", filter: ["in", ["get", "k"], ["literal", []]],
    paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 10.5, 6, 13], "circle-color": "rgba(0,0,0,0)", "circle-stroke-color": "rgba(10,12,10,0.75)", "circle-stroke-width": 1.6, "circle-pitch-alignment": "map" } });
  addL({ id: "players-hi", type: "circle", source: "players", filter: ["in", ["get", "k"], ["literal", []]],
    paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 8.6, 6, 11], "circle-color": "rgba(0,0,0,0)", "circle-stroke-color": "#ffffff", "circle-stroke-width": 2.6, "circle-pitch-alignment": "map" } });
  addL({ id: "players-top", type: "circle", source: "players", filter: ["in", ["get", "k"], ["literal", []]],
    paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 5.2, 6, 7.4, 10, 8.6], "circle-color": ["get", "c"], "circle-stroke-color": "#ffffff", "circle-stroke-width": 1.2, "circle-pitch-alignment": "map" } });""")
sub("""  map.setPaintProperty("players-hi", "circle-stroke-color", P.ln);""", """  map.setPaintProperty("players-hi", "circle-stroke-color", "#ffffff");""")
sub("""  map.setPaintProperty("pulse", "circle-stroke-color", P.ln);""", """  map.setPaintProperty("pulse", "circle-stroke-color", P.light ? "#ffffff" : P.ln);""")
sub(""""players", "players-fp", "players-hi", "players-lab", "pins",""", """"players", "players-fp", "players-glow", "players-hi2", "players-hi", "players-top", "players-lab", "pins",""")
h = re.sub(r'map\.setFilter\("players-hi", (.*?)\);', r'hiFilter(\1);', h)
sub("""function restyle() {""", """function hiFilter(f) { ["players-glow", "players-hi2", "players-hi", "players-top"].forEach((id) => { if (map.getLayer(id)) map.setFilter(id, f); }); }
const NAMEHID = new Set();
function applyNames() {
  // place names on or off, on every basemap; turning them back on re-applies the basemap so each shows its own names again
  const st = map.getStyle(); if (!st) return; const mine = new Set(MINE);
  if (S.noNames) {
    st.layers.forEach((l) => { if (mine.has(l.id)) return; if (l.type === "symbol" || l.id === "labels" || l.id.indexOf("outline-places") === 0) {
      if (map.getLayoutProperty(l.id, "visibility") !== "none") { NAMEHID.add(l.id); map.setLayoutProperty(l.id, "visibility", "none"); } } });
  } else {
    NAMEHID.forEach((id) => { if (id.indexOf("outline-places") === 0 && map.getLayer(id)) map.setLayoutProperty(id, "visibility", "visible"); }); NAMEHID.clear(); BM.set(BM.current());
  }
}
function restyle() {""")
sub("""  setPlayers(); paintOverview();
}
function vis(id, on) {""", """  setPlayers(); paintOverview(); if (S.noNames) applyNames();
}
function vis(id, on) {""")

# 3. the basemap box: a switch for place names
sub("""    '<div class="psec">View</div><div class="seg"><button type="button" class="btn on" data-proj="globe">Globe</button><button type="button" class="btn" data-proj="mercator">Flat map</button></div>';""",
    """    '<div class="psec">View</div><div class="seg"><button type="button" class="btn on" data-proj="globe">Globe</button><button type="button" class="btn" data-proj="mercator">Flat map</button></div>' +
    '<label class="chk" style="margin-top:8px"><input type="checkbox" id="namesChk"' + (S.noNames ? '' : ' checked') + '> Place names</label>';
  $("#namesChk").addEventListener("change", (e) => { S.noNames = !e.target.checked; applyNames(); });""")

# 4. the legend: the kinds of body directly under Organisations; the "largest of each kind" note indented under its box
a = h.index("""    '<div class="fchips">' + TYPES.map("""); b = h.index("""'</div>';""", a) + len("""'</div>';""")
chips = h[a:b]; pl_ = h.rindex("+", 0, a); h = h[:pl_] + ";" + h[pl_ + 1:a] + h[b:]   # the line before now ends the statement
chips = chips[:-1].rstrip() + " +"   # it now sits in the middle of the expression
k = h.index("""Click a kind to hide or show it; double-click to show only that kind.</div>' +""") + len("""Click a kind to hide or show it; double-click to show only that kind.</div>' +""")
h = h[:k] + "\n" + chips + h[k:]
sub("""    '<label class="chk sub2"><input type="checkbox" data-lay="bigOnly"' + (S.bigOnly ? " checked" : "") + '>Show only the largest of each kind <span class="n" style="margin-left:auto">hides ' + PLAY.filter((p) => p.sm).length + '</span></label>' +
    '<div class="desc">Ticked,""", """    '<label class="chk sub2"><input type="checkbox" data-lay="bigOnly"' + (S.bigOnly ? " checked" : "") + '>Show only the largest of each kind <span class="n" style="margin-left:auto">hides ' + PLAY.filter((p) => p.sm).length + '</span></label>' +
    '<div class="desc" style="margin:0 0 4px 22px">Ticked,""")
sub("""The About box explains how they were chosen. Each is its own point at every zoom; where several share a city they sit in a small ring around it. Click a kind to hide or show it; double-click to show only that kind.""",
    """The About box explains how they were chosen. Each is drawn at its head office and stays there at every zoom; where several share a city, zoom in to separate them. Click a kind below to hide or show it; double-click to show only that kind.""")

# 5. series with named classes (MSCI classes, bans, limits, schemes)
sub("""function fmtv(v, ser) {
  const u = ser.unit || "", f = ser.fmt;""", """function fmtv(v, ser) {
  if (ser.labs) return ser.labs[binOf(v, ser)] || "";
  const u = ser.unit || "", f = ser.fmt;""")
sub("""function binCol(i, ser) { const r = P.seq; return ser.invert ? r[r.length - 1 - i] : r[i]; }""", """function binCol(i, ser) { const r = P.seq; i = Math.min(r.length - 1, i + (ser.shift || 0)); return ser.invert ? r[r.length - 1 - i] : r[i]; }""")
sub("""  const b = ser.breaks, lab = (x) => fmtv(x, ser), out = [];""", """  if (ser.labs) return '<div class="dleg">' + ser.labs.map((l, i) => l ? '<span><i class="sw" style="background:' + binCol(i, ser) + '"></i>' + esc(l) + '</span>' : '').join("") +
    '<span><i class="sw" style="background:transparent;border:1px solid var(--line)"></i>' + esc(ser.none || "No figure published") + '</span></div>';
  const b = ser.breaks, lab = (x) => fmtv(x, ser), out = [];""")
sub("""    if (CEN[iso] && !ser.cat) labs.push(ptF(CEN[iso], { t: fmtv(vy[0], ser) }));""", """    if (CEN[iso] && !ser.cat && !ser.labs) labs.push(ptF(CEN[iso], { t: fmtv(vy[0], ser) }));""")
sub("""(ser.cat ? 'not in this source' : 'no figure published')""", """(ser.cat ? 'not in this source' : esc((ser.none || 'no figure published').toLowerCase()))""")

# 6. the reference library replaces the region finder, and joins the index, the search and the back-and-forward history
a = h.index("""  h += '<div class="psec">Find Your Region in the Story</div>"""); b = h.index("""  $("#keyBody").innerHTML = h;""")
h = h[:a] + """  h += '<div class="psec">Reference library: ' + ESS.length + ' long essays</div><div class="exp"><b>Not part of the story, and not needed to follow it.</b> Each essay takes one of the main criticisms of the stock market further than the story does: who it is rigged for, how it feeds inequality, where it is corrupt and how concentrated it has become. Each gives its evidence and sources. Click a title to read it.</div>' +
    '<div class="mlist">' + ESS.map((m) => '<div class="ml" data-mech="' + esc(m.id) + '"><span class="cnum">' + (m.i + 1) + '</span>' + esc(m.title) + '</div>').join("") + '</div>';
""" + h[b:]
a = h.index("""  $$("#keyBody .reg .rh").forEach((el) => el.addEventListener("click", (e) => {"""); b = h.index("""  }));""", a) + len("""  }));""")
h = h[:a] + """  $$("#keyBody .ml").forEach((el) => el.addEventListener("click", () => openEssay(el.dataset.mech)));""" + h[b:]
sub("""    '<details><summary>Documented Records (' + ixE.length + ')</summary>' + ixE.map(ixRow).join("") + '</details></details>';""",
    """    '<details><summary>Documented Records (' + ixE.length + ')</summary>' + ixE.map(ixRow).join("") + '</details>' +
    '<details><summary>Reference Essays (' + ESS.length + ')</summary>' + ESS.map((m) => ixRow([m.title, "m", m.id, "essay " + (m.i + 1)])).join("") + '</details></details>';""")
h = h.replace("""if (k === "p") openPlayer(v, true); else if (k === "c") openCountry(v, true); else openExample(+v, true);""", """if (k === "m") openEssay(v); else if (k === "p") openPlayer(v, true); else if (k === "c") openCountry(v, true); else openExample(+v, true);""")
sub("""  EX.forEach((e) => { if ((e.n + " " + e.c).toLowerCase().includes(q)) out.push(["e", e.i, e.n, "record · " + e.c + " · " + e.y]); });""",
    """  EX.forEach((e) => { if ((e.n + " " + e.c).toLowerCase().includes(q)) out.push(["e", e.i, e.n, "record · " + e.c + " · " + e.y]); });
  ESS.forEach((m) => { if ((m.title + " " + m.summary).toLowerCase().includes(q)) out.push(["m", m.id, m.title, "reference essay " + (m.i + 1)]); });""")
sub("""else if (s[0] === "e") openExample(s[1], false); }""", """else if (s[0] === "e") openExample(s[1], false); else if (s[0] === "m") openEssay(s[1]); }""")
sub("""const NAVNAME = { f: "chapter", p: "organisation", c: "country", e: "record" };""", """const NAVNAME = { f: "chapter", p: "organisation", c: "country", e: "record", m: "essay" };
const ESS = D.ess || [], EBY = {}; ESS.forEach((m) => { EBY[m.id] = m; });
function openEssay(id) {
  const m = EBY[id]; if (!m) return;
  let h = '<div class="hp-k">Reference library · essay ' + (m.i + 1) + ' of ' + ESS.length + '</div><h3>' + esc(m.title) + '</h3>';
  if (m.scale) h += '<div class="hp-sub">' + esc(m.scale) + '</div>';
  h += '<div class="hp-desc essay">' + m.summary + '</div>';
  if (m.why) h += '<div class="imp-box">' + esc(m.why) + '</div>';
  if (m.flows.length) h += '<div class="hp-h">Where it appears in the story</div><div class="desc" style="margin-top:0">Click a chapter to play the story from there.</div>' + m.flows.map((fid) => flowChip(fid)).join("");
  if (m.ents.length) h += '<div class="hp-h">Bodies in it</div><div class="chips">' + m.ents.map(plChip).join("") + '</div>';
  if (m.cases.length) h += '<div class="hp-h">Documented records</div>' + m.cases.map((i) => '<div class="rec stk" data-ex="' + i + '"><div class="rh"><b>' + esc(EX[i].n) + '</b><span class="n">' + EX[i].y + '</span></div></div>').join("");
  h += '<div class="hp-src"><b>Sources:</b> ' + m.src.map((s) => '<a href="' + esc(s[1]) + '" target="_blank" rel="noopener">' + esc(s[0]) + '</a>').join("; ") + '</div>';
  show('<div class="hp">' + h + '</div>', ["m", id]);
  map.getSource("plinks").setData(FC([]));
  if (!STORY.f) hiFilter(["in", ["get", "k"], ["literal", m.ents]]);
}""")
sub("""  $("#lede2").innerHTML = esc((PARTS.length) + " parts · " + FLOWS.length + " chapters · " + ns + " slides · " + PLAY.length + " organisations · " + EX.length + " documented records") +""",
    """  $("#lede2").innerHTML = esc((PARTS.length) + " parts · " + FLOWS.length + " chapters · " + ns + " slides · " + PLAY.length + " organisations · " + EX.length + " documented records · " + ESS.length + " reference essays") +""")

# 7. the bird's-eye diagram, bottom left, under the title box
sub("""<div id="tlc" class="card"></div>""", """<div id="dia" class="card"><div class="dia-h"><span class="dia-tabs" id="diaTabs"></span><button id="diaFit" class="tog" type="button" title="Show the whole chart">&#9635;</button><button id="diaMin" class="tog" type="button" title="Fold the diagram away or open it">−</button></div>
  <div class="dia-sub" id="diaSub"></div><svg id="diaSvg" xmlns="http://www.w3.org/2000/svg"></svg><div class="dia-hint">Scroll to zoom, drag to move. Hover a box to light its bodies on the map; click it to fly there.</div></div>
<div id="tlc" class="card"></div>""")
sub("""</style>""", """
/* round 2: the reference library */
.exp{font-size:11.6px;line-height:1.45;color:var(--mute);margin:0 0 6px}
.exp b{color:#e8e4dc;font-weight:500}
.mlist .ml{display:flex;gap:7px;padding:4px 5px;border-radius:4px;cursor:pointer;font-size:12.5px;line-height:1.3}
.mlist .ml:hover{background:rgba(255,255,255,.06)}
.mlist .ml .cnum{flex:none;opacity:.7;font-size:11px;min-width:15px;text-align:right}
.hp-desc.essay{font-size:13.4px;line-height:1.62}
.hp-desc.essay b{color:#f1ece2}
body.story-on #key:not(.min){max-height:50%}
/* round 2: the bird's-eye diagram */
#dia{position:absolute;z-index:820;left:12px;width:330px;bottom:14px;display:none;flex-direction:column;padding:7px 9px 5px;box-sizing:border-box;overflow:hidden}
body.story-on #dia.can{display:flex}
#dia.min{bottom:auto!important;height:auto!important}
#dia.min #diaSvg,#dia.min .dia-sub,#dia.min .dia-hint{display:none}
#dia .dia-h{display:flex;align-items:center;gap:5px}
#dia .dia-h .tog{position:static;margin:0;flex:none}
#dia .dia-tabs{display:flex;gap:4px;flex:1;min-width:0}
#dia .dia-tabs button{flex:1;background:transparent;border:1px solid var(--line);color:var(--mute);border-radius:4px;height:24px;padding:0 6px;font:11.5px 'Marcellus',Georgia,serif;cursor:pointer;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#dia .dia-tabs button.on{color:#f1ece2;border-color:var(--accent-hi);background:rgba(255,255,255,.06)}
#dia .dia-sub{font-size:11px;color:var(--mute);margin:4px 1px 5px;line-height:1.32}
#diaSvg{flex:1 1 auto;min-height:0;width:100%;display:block;cursor:grab;touch-action:none;border-radius:4px;background:rgba(255,255,255,.025);border:1px solid var(--line2)}
#diaSvg.drag{cursor:grabbing}
#dia .dia-hint{font-size:10.3px;color:var(--mute);margin:4px 1px 0;line-height:1.25}
.dn rect{fill:var(--bg);stroke:rgba(255,255,255,.24);stroke-width:1}
.dn .hl{fill:rgba(255,255,255,.035);stroke:none}
.dn text{pointer-events:none}
.dn .n{font:600 12.2px 'Jost','Helvetica Neue',Arial,sans-serif;fill:#ece7dd}
.dn .s{font:400 10.2px 'Jost','Helvetica Neue',Arial,sans-serif;fill:#b8b3a8}
.dn{cursor:pointer;transition:opacity .4s}
.dn:hover rect{stroke:#fff}
.dn.on rect{stroke:var(--accent-hi);stroke-width:2.4}
.dn.on .hl{fill:rgba(255,255,255,.14)}
.dn.on .n{fill:#fff}
.dn.on .s{fill:#e6e1d6}
#diaSvg.lit .dn:not(.on){opacity:.4}
.de{fill:none;stroke:rgba(255,255,255,.2);stroke-width:1.2;transition:opacity .4s}
#diaSvg.lit .de:not(.on){opacity:.35}
.de.on{stroke:var(--accent-hi);stroke-width:2.2}
.dcol{font:500 11px 'Marcellus',Georgia,serif;letter-spacing:1px;text-transform:uppercase;fill:#cfc9bd}
@media (max-width:820px){#dia{display:none!important}}
</style>""")
sub("""function panelRight() { const k = $("#key"); if (!k || k.classList.contains("min")) return 0; const r = k.getBoundingClientRect(); return (r.width && r.right < window.innerWidth * 0.6) ? r.right + 10 : 0; }""",
    """function panelRight() {
  let x = 0; const k = $("#key"), d = $("#dia");
  if (k && !k.classList.contains("min")) { const r = k.getBoundingClientRect(); if (r.width && r.right < window.innerWidth * 0.6) x = r.right + 10; }
  if (d && d.classList.contains("can") && document.body.classList.contains("story-on") && !d.classList.contains("min")) { const r = d.getBoundingClientRect(); if (r.width) x = Math.max(x, r.right + 10); }
  return x;
}""")
sub("""function enterSeg(k, ms) {
  TL.seg = k; const s = STORY.steps[k]; lastPaint = "";""", """function enterSeg(k, ms) {
  TL.seg = k; const s = STORY.steps[k]; lastPaint = ""; diaShow(s.dg, s.dgc);""")
sub("""  chapBox("intro"); drawTL(); TL.free = false; fitFlow(f);""", """  chapBox("intro"); diaShow(f.dg, null); drawTL(); TL.free = false; fitFlow(f);""")
sub("""    document.body.classList.add("story-on"); $("#tlc").classList.add("on"); $("#playBig").hidden = true;
    const k = $("#key"); k.classList.add("min"); $("#toggleKey").textContent = "+";""", """    document.body.classList.add("story-on"); $("#tlc").classList.add("on"); $("#playBig").hidden = true;
    const k = $("#key"); k.classList.add("min"); $("#toggleKey").textContent = "+"; requestAnimationFrame(diaPlace);""")
sub("""  addLayers(); buildKey(); buildTr(); buildLeg(); wireMap(); wireOverlays(); navDraw();""", """  addLayers(); buildKey(); buildTr(); buildLeg(); wireMap(); wireOverlays(); navDraw(); diaInit();""")
sub("""function init() {""", r"""/* ---------- the bird's-eye diagram ---------- */
const DIA = D.dia || [], DCH = {}; DIA.forEach((c) => { DCH[c.id] = c; c.by = {}; c.nodes.forEach((n) => { c.by[n.id] = n; }); });
const DG = { c: null, vb: null, lit: [], anim: 0, hov: null };
const svgNS = "http://www.w3.org/2000/svg";
function wrapTxt(s, n) { const w = s.split(" "), out = []; let l = ""; w.forEach((x) => { if ((l + " " + x).trim().length > n && l) { out.push(l); l = x; } else l = (l + " " + x).trim(); }); if (l) out.push(l); return out.slice(0, 3); }
function diaDraw(cid) {
  const c = DCH[cid], svg = $("#diaSvg"); DG.c = cid; let h = "";
  c.heads.forEach((t) => { h += '<text class="dcol" x="' + t.x + '" y="' + t.y + '" text-anchor="middle">' + esc(t.t) + '</text>'; });
  c.edges.forEach(([a, b]) => {
    const A = c.by[a], B = c.by[b]; let p;
    if (Math.abs(A.y - B.y) > c.bh) { const x1 = A.x + c.bw / 2, x2 = B.x + c.bw / 2, down = B.y > A.y, y1 = down ? A.y + c.bh : A.y, y2 = down ? B.y : B.y + c.bh, m = (y1 + y2) / 2;
      p = "M" + x1 + " " + y1 + " C" + x1 + " " + m + " " + x2 + " " + m + " " + x2 + " " + y2;
      if (Math.abs(A.x - B.x) > c.bw * 1.5) { const rt = B.x > A.x, X1 = rt ? A.x + c.bw : A.x, X2 = rt ? B.x : B.x + c.bw, mx = (X1 + X2) / 2;
        p = "M" + X1 + " " + (A.y + c.bh / 2) + " C" + mx + " " + (A.y + c.bh / 2) + " " + mx + " " + (B.y + c.bh / 2) + " " + X2 + " " + (B.y + c.bh / 2); } }
    else { const rt = B.x > A.x, x1 = rt ? A.x + c.bw : A.x, x2 = rt ? B.x : B.x + c.bw, y1 = A.y + c.bh / 2, y2 = B.y + c.bh / 2, m = (x1 + x2) / 2;
      p = "M" + x1 + " " + y1 + " C" + m + " " + y1 + " " + m + " " + y2 + " " + x2 + " " + y2; }
    h += '<path class="de" data-a="' + a + '" data-b="' + b + '" d="' + p + '"/>';
  });
  c.nodes.forEach((n) => {
    const ls = wrapTxt(n.s, 31);
    h += '<g class="dn" data-id="' + n.id + '"><rect x="' + n.x + '" y="' + n.y + '" width="' + c.bw + '" height="' + c.bh + '" rx="6"/><rect class="hl" x="' + n.x + '" y="' + n.y + '" width="' + c.bw + '" height="' + c.bh + '" rx="6"/>' +
      '<text class="n" x="' + (n.x + 9) + '" y="' + (n.y + 16) + '">' + esc(n.n) + '</text>' +
      ls.map((l, i) => '<text class="s" x="' + (n.x + 9) + '" y="' + (n.y + 30 + i * 12) + '">' + esc(l) + '</text>').join("") + '</g>';
  });
  svg.innerHTML = h;
  $$("#diaTabs button").forEach((b) => b.classList.toggle("on", b.dataset.c === cid));
  $("#diaSub").textContent = c.d;
  $$("#diaSvg .dn").forEach((g) => {
    const n = c.by[g.dataset.id];
    g.addEventListener("mouseenter", (e) => { DG.hov = n.id; tip('<b>' + esc(n.n) + '</b><br><span class="mute">' + esc(n.s) + '</span>' + (n.pl.length ? '<br><span class="mute">On the map: ' + esc(n.pl.map((k) => PBY[k].n).slice(0, 6).join(", ")) + (n.pl.length > 6 ? " and " + (n.pl.length - 6) + " more" : "") + '</span>' : ''), e.clientX, e.clientY); if (n.pl.length) hiFilter(["in", ["get", "k"], ["literal", n.pl]]); });
    g.addEventListener("mousemove", (e) => { if (tt.style.display === "block") tip(tt.innerHTML, e.clientX, e.clientY); });
    g.addEventListener("mouseleave", () => { DG.hov = null; tip(null); diaRestoreHi(); });
    g.addEventListener("click", (e) => { if (DG.moved) return; e.stopPropagation(); const ps = n.pl.map((k) => PBY[k]); if (!ps.length) return;
      if (TL.playing) pauseTL(); TL.free = true;
      if (ps.length === 1) map.flyTo({ center: [ps[0].lng, ps[0].lat], zoom: Math.max(map.getZoom(), 5.5), padding: pad(), duration: 1200 });
      else { const xs = ps.map((p) => p.lng), ys = ps.map((p) => p.lat); map.fitBounds([[Math.min(...xs), Math.min(...ys)], [Math.max(...xs), Math.max(...ys)]], { padding: pad(), maxZoom: 6, duration: 1200 }); }
      hiFilter(["in", ["get", "k"], ["literal", n.pl]]); DG.keep = n.pl; });
  });
  diaLight(DG.lit);
}
function diaRestoreHi() { const s = STORY.f && TL.seg >= 0 ? STORY.steps[TL.seg] : null; hiFilter(["in", ["get", "k"], ["literal", DG.keep || (s ? s.pl : [])]]); }
function diaLight(ids) {
  const c = DCH[DG.c], on = new Set(ids.filter((i) => c.by[i])), svg = $("#diaSvg");
  svg.classList.toggle("lit", on.size > 0);
  $$("#diaSvg .dn").forEach((g) => g.classList.toggle("on", on.has(g.dataset.id)));
  $$("#diaSvg .de").forEach((p) => p.classList.toggle("on", on.has(p.dataset.a) && on.has(p.dataset.b)));
  return on;
}
function diaSetVB(v) { DG.vb = v; $("#diaSvg").setAttribute("viewBox", v.map((x) => x.toFixed(1)).join(" ")); }
function diaAspect() { const r = $("#diaSvg").getBoundingClientRect(); return r.width > 10 && r.height > 10 ? r.height / r.width : 0.9; }
function diaTarget(on) {
  const c = DCH[DG.c], asp = diaAspect(), ns = on.size ? c.nodes.filter((n) => on.has(n.id)) : c.nodes;
  let x0 = Math.min(...ns.map((n) => n.x)) - 16, y0 = Math.min(...ns.map((n) => n.y)) - (on.size ? 16 : 28), x1 = Math.max(...ns.map((n) => n.x + c.bw)) + 16, y1 = Math.max(...ns.map((n) => n.y + c.bh)) + 16;
  if (!on.size) { x0 = 0; y0 = 0; x1 = c.w; y1 = c.h; }
  let w = x1 - x0, hh = y1 - y0; const minW = c.bw * 1.45;
  if (w < minW) { x0 -= (minW - w) / 2; w = minW; }
  if (hh / w > asp) { const nw = hh / asp; x0 -= (nw - w) / 2; w = nw; } else { const nh = w * asp; y0 -= (nh - hh) / 2; hh = nh; }
  return [x0, y0, w, hh];
}
function diaFly(to, ms) {
  const id = ++DG.anim; if (!DG.vb || !(ms > 0)) { diaSetVB(to); return; }
  const from = DG.vb, t0 = performance.now();
  const step = (now) => { if (id !== DG.anim) return; const k = Math.min(1, (now - t0) / ms), e = k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
    diaSetVB(from.map((v, i) => v + (to[i] - v) * e)); if (k < 1) requestAnimationFrame(step); };
  requestAnimationFrame(step);
}
function diaShow(ids, cid) {
  if (!DIA.length) return;
  ids = ids || []; DG.lit = ids; DG.keep = null;
  if (!cid) { const nS = ids.filter((i) => DCH.S.by[i]).length; cid = ids.length && nS * 2 > ids.length ? "S" : ids.length ? "W" : "S"; }
  if (DG.c !== cid) { diaDraw(cid); DG.vb = null; }
  const on = diaLight(ids); diaFly(diaTarget(on), DG.vb ? 800 : 0);
}
function diaPlace() {
  const d = $("#dia"), k = $("#key"); if (!d || !k) return;
  const kr = k.getBoundingClientRect(), top = kr.bottom + 10, room = window.innerHeight - top - 14;
  const tl = $("#tlc"), tr = tl && tl.classList.contains("on") ? tl.getBoundingClientRect() : null;
  const w = Math.min(330, tr ? tr.left - 22 : 330);
  const ok = room >= 150 && w >= 230 && window.innerWidth > 820;
  d.classList.toggle("can", ok);
  if (ok) { d.style.top = top + "px"; d.style.width = w + "px"; if (DG.vb && DG.c) diaFly(diaTarget(new Set(DG.lit.filter((i) => DCH[DG.c].by[i]))), 0); }
}
function diaInit() {
  if (!DIA.length) return;
  $("#diaTabs").innerHTML = DIA.map((c) => '<button type="button" data-c="' + c.id + '" title="' + esc(c.d) + '">' + esc(c.t) + '</button>').join("");
  $$("#diaTabs button").forEach((b) => b.addEventListener("click", () => { diaDraw(b.dataset.c); DG.vb = null; diaFly(diaTarget(diaLight(DG.lit)), 0); }));
  $("#diaMin").addEventListener("click", () => { const d = $("#dia"); d.classList.toggle("min"); $("#diaMin").textContent = d.classList.contains("min") ? "+" : "−"; requestAnimationFrame(() => { diaPlace(); if (!d.classList.contains("min")) { DG.vb = null; diaShow(DG.lit, DG.c); } map.easeTo({ padding: pad(), duration: 400 }); }); });
  $("#diaFit").addEventListener("click", () => diaFly(diaTarget(new Set()), 600));
  const svg = $("#diaSvg");
  svg.addEventListener("wheel", (e) => { e.preventDefault(); if (!DG.vb) return; DG.anim++; const r = svg.getBoundingClientRect(), f = Math.pow(1.0018, e.deltaY);
    const [x, y, w, hh] = DG.vb, px = x + (e.clientX - r.left) / r.width * w, py = y + (e.clientY - r.top) / r.height * hh, nw = Math.max(120, Math.min(2600, w * f)), k = nw / w;
    diaSetVB([px - (px - x) * k, py - (py - y) * k, nw, hh * k]); }, { passive: false });
  let drag = null;
  svg.addEventListener("pointerdown", (e) => { if (!DG.vb) return; drag = { x: e.clientX, y: e.clientY, vb: DG.vb.slice() }; DG.moved = false; DG.anim++; });
  window.addEventListener("pointermove", (e) => { if (!drag) return; const r = svg.getBoundingClientRect(), dx = e.clientX - drag.x, dy = e.clientY - drag.y;
    if (Math.abs(dx) + Math.abs(dy) > 3) { DG.moved = true; svg.classList.add("drag"); }
    diaSetVB([drag.vb[0] - dx / r.width * drag.vb[2], drag.vb[1] - dy / r.height * drag.vb[3], drag.vb[2], drag.vb[3]]); });
  window.addEventListener("pointerup", () => { if (drag) { drag = null; svg.classList.remove("drag"); setTimeout(() => { DG.moved = false; }, 0); } });
  if (window.ResizeObserver) new ResizeObserver(() => diaPlace()).observe($("#key"));
  window.addEventListener("resize", diaPlace);
  diaDraw("S"); diaPlace();
}
function init() {""")
# the toggles of the title box and the timeline move the diagram with them
sub("""  $("#toggleKey").addEventListener("click", () => { const k = $("#key"); k.classList.toggle("min"); $("#toggleKey").textContent = k.classList.contains("min") ? "+" : "−"; });""",
    """  $("#toggleKey").addEventListener("click", () => { const k = $("#key"); k.classList.toggle("min"); $("#toggleKey").textContent = k.classList.contains("min") ? "+" : "−"; requestAnimationFrame(diaPlace); });""")

# 9. read aloud, as on shadow_banks.html: chapter by chapter, slide by slide, essay by essay; Female or Male voice from the browser's own voices
RD_CSS = r"""#rd{position:fixed;z-index:960;top:12px;left:50%;transform:translateX(-50%);display:flex;align-items:center;gap:8px;padding:6px 8px}
#rd #rdBtn{font:inherit;font-size:13px;background:none;border:1px solid var(--line);color:var(--ink);border-radius:5px;padding:5px 11px;cursor:pointer;white-space:nowrap}
#rd #rdBtn.on{background:var(--accent);border-color:var(--accent-hi);color:#fff}
#rd .seg .btn{font-size:12px;padding:4px 9px}
#rd.none{display:none}
@media (max-width:1180px){#rd{top:58px}}
@media (max-width:820px){#rd{top:auto;bottom:74px}}
"""
sub("</style>", RD_CSS + "</style>")
sub('<div id="tlc" class="card"></div>', '<div id="rd" class="card"><button type="button" id="rdBtn" title="Read the story aloud, one chapter and slide after another">&#128266;&nbsp; Read aloud</button><span class="seg"><button type="button" class="btn on" data-rd="f">Female</button><button type="button" class="btn" data-rd="m">Male</button></span></div>\n<div id="tlc" class="card"></div>')

RD_JS = r"""/* ---------- reading the story aloud, with the voices built into the reader's browser ---------- */
const RD = { on: false, sex: "f", tok: 0 };
const RD_F = /female|samantha|victoria|karen|moira|tessa|fiona|susan|hazel|zira|jenny|aria|sonia|libby|serena|allison|ava\b|kate|catherine|emma|amy|joanna|salli|kendra|kimberly|ivy|google us english|google uk english female|michelle|natasha|clara|veena|sara/i;
const RD_M = /\bmale\b|daniel|alex\b|fred|david|mark\b|george|guy\b|ryan|tom\b|oliver|aaron|arthur|james|brian|matthew|joey|justin|russell|thomas|google uk english male|gordon|rishi|lee\b|christopher|eric\b|roger|william/i;
function rdVoice() {
  const all = speechSynthesis.getVoices(), en = all.filter((v) => /^en/i.test(v.lang)), pool = en.length ? en : all;
  const want = RD.sex === "f" ? RD_F : RD_M, not = RD.sex === "f" ? RD_M : RD_F;
  return pool.find((v) => want.test(v.name) && !(RD.sex === "f" && /\bmale\b/i.test(v.name) && !/female/i.test(v.name))) || pool.find((v) => !not.test(v.name)) || pool[0] || null;
}
function rdPlain(h) { const t = document.createElement("div"); t.innerHTML = String(h || "").replace(/<br\s*\/?>/gi, " "); return t.textContent.replace(/×/g, "close button").replace(/\s+/g, " ").trim(); }
function rdEssay() {
  const sel = S.sel; if (!sel || sel[0] !== "m" || !$("#det").classList.contains("open")) return null;
  return EBY[sel[1]] || null;
}
function rdText() {
  const m = rdEssay(); if (m) return "Reference library. " + m.title + ". " + (m.scale ? rdPlain(m.scale) + ". " : "") + rdPlain(m.summary) + (m.why ? " " + rdPlain(m.why) : "");
  const f = STORY.f; if (!f) return "";
  if (TL.phase === "intro" || TL.seg < 0) return "Chapter " + (f.i + 1) + ". " + f.title + ". " + rdPlain(f.sum) + (f.steps.length && f.bridge ? " " + rdPlain(f.bridge) : "");
  const s = STORY.steps[TL.seg]; return s ? rdPlain(s.cap) + ". " + rdPlain(s.t) : "";
}
function rdNext() {
  if (rdEssay()) { rdStop(); return; }
  const f = STORY.f; if (!RD.on || !f) return;
  if (TL.phase === "intro" || TL.seg < 0) { if (f.steps.length) { hideChap(); showStep(0); return; } }
  else if (TL.seg + 1 < STORY.steps.length) { showStep(TL.seg + 1); return; }
  const nx = FLOWS[f.i + 1]; if (nx) openFlow(nx.id, true, false); else rdStop();
}
function rdSpeak() {
  if (!RD.on) return; const txt = rdText(); if (!txt) return;
  if (TL.playing) pauseTL();
  const tok = ++RD.tok; speechSynthesis.cancel();
  const parts = txt.replace(/([.!?]["')\]]?)\s+(?=[A-Z"'(])/g, "$1\u0001").split("\u0001").filter((x) => x.trim()); const v = rdVoice(); let i = 0;
  const say = () => {
    if (tok !== RD.tok || !RD.on) return;
    if (i >= parts.length) { setTimeout(() => { if (tok === RD.tok) rdNext(); }, 700); return; }
    const u = new SpeechSynthesisUtterance(parts[i++].trim()); if (v) { u.voice = v; u.lang = v.lang; }
    u.rate = Math.max(0.8, Math.min(1.4, 0.98 * (STORY.speed || 1)));
    if (v && !(RD.sex === "f" ? RD_F : RD_M).test(v.name)) u.pitch = RD.sex === "f" ? 1.2 : 0.75;
    u.onend = say; u.onerror = (e) => { if (e.error !== "interrupted" && e.error !== "canceled") say(); };
    speechSynthesis.speak(u);
  };
  setTimeout(say, 350);
}
function rdStop() { RD.on = false; RD.tok++; try { speechSynthesis.cancel(); } catch (e) {} const b = $("#rdBtn"); if (b) { b.classList.remove("on"); b.innerHTML = "&#128266;&nbsp; Read aloud"; } }
function wireRD() {
  if (!("speechSynthesis" in window)) { $("#rd").classList.add("none"); return; }
  try { speechSynthesis.getVoices(); speechSynthesis.onvoiceschanged = () => {}; } catch (e) {}
  $("#rdBtn").addEventListener("click", () => {
    if (RD.on) { rdStop(); return; }
    RD.on = true; $("#rdBtn").classList.add("on"); $("#rdBtn").innerHTML = "&#9632;&nbsp; Stop reading";
    if (rdEssay()) rdSpeak(); else if (!STORY.f) openFlow(FLOWS[0].id, true, false); else rdSpeak();
  });
  $$("#rd [data-rd]").forEach((b) => b.addEventListener("click", () => { RD.sex = b.dataset.rd; $$("#rd [data-rd]").forEach((x) => x.classList.toggle("on", x === b)); if (RD.on) rdSpeak(); }));
  window.addEventListener("beforeunload", () => { try { speechSynthesis.cancel(); } catch (e) {} });
}
"""
sub("function init() {\n  addLayers();", RD_JS + "function init() {\n  addLayers();")
sub("navDraw(); diaInit();", "navDraw(); diaInit(); wireRD();")
# hooks: stop when a chapter or card closes, speak when a chapter intro, a slide or an essay opens
sub("function closeDet() { $(\"#det\").classList.remove(\"open\"); S.sel = null;",
    "function closeDet() { const wasEssay = !!rdEssay(); $(\"#det\").classList.remove(\"open\"); S.sel = null; if (wasEssay && RD.on) { if (STORY.f) setTimeout(rdSpeak, 120); else rdStop(); }")
sub("function closeFlow() {\n  pauseTL();", "function closeFlow() {\n  if (RD.on) rdStop(); pauseTL();")
sub("chapBox(\"intro\"); diaShow(f.dg, null); drawTL(); TL.free = false; fitFlow(f);", "chapBox(\"intro\"); diaShow(f.dg, null); drawTL(); TL.free = false; fitFlow(f); if (RD.on) setTimeout(rdSpeak, 0);")
sub("TL.seg = k; const s = STORY.steps[k]; lastPaint = \"\";", "TL.seg = k; const s = STORY.steps[k]; lastPaint = \"\"; if (RD.on) setTimeout(rdSpeak, 0);")
sub("  if (!STORY.f) hiFilter([\"in\", [\"get\", \"k\"], [\"literal\", m.ents]]);\n}\nfunction navDraw() {",
    "  if (!STORY.f) hiFilter([\"in\", [\"get\", \"k\"], [\"literal\", m.ents]]);\n  if (RD.on) setTimeout(rdSpeak, 120);\n}\nfunction navDraw() {")
