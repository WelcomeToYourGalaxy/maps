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
h = h[:a] + """  h += '<div class="psec">Reference library: ' + ESS.length + ' long essays</div><div class="exp">Each essay takes one of the main criticisms of the stock market further than the story does: who it is rigged for, how it feeds inequality, where it is corrupt and how concentrated it has become. Each gives its evidence and sources. Click a title to read it.</div>' +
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

# 7. "How the parts connect": one line through the bodies and things in the story, bottom left, under the title box
sub("""<div id="tlc" class="card"></div>""", """<div id="thr" class="card"><div class="thr-h"><span class="psec">How the Parts Connect</span><button id="thrMin" class="tog" type="button" title="Fold this box away or open it">−</button></div>
  <div class="thr-sub">One share, followed from the company that sells it to the people who end up holding it. The lit stops are the ones this chapter is about. Hover a stop to ring its bodies on the map; click it to open its chapter.</div><div id="thrBody" class="scroll"></div></div>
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
/* round 3: how the parts connect */
#thr{position:absolute;z-index:820;left:12px;width:330px;bottom:14px;display:none;flex-direction:column;padding:9px 12px 8px;box-sizing:border-box;overflow:hidden}
body.story-on #thr.can{display:flex}
#thr.min{bottom:auto!important;height:auto!important}
#thr.min #thrBody,#thr.min .thr-sub{display:none}
#thr .thr-h{display:flex;align-items:center;gap:6px}
#thr .thr-h .psec{flex:1;margin:0}
#thr .thr-h .tog{position:static;margin:0;flex:none;float:none}
#thr .thr-sub{font-size:11.2px;color:var(--mute);margin:5px 0 7px;line-height:1.38}
#thrBody{flex:1 1 auto;min-height:0;overflow:auto;position:relative;padding:2px 4px 4px 0}
.ts{position:relative;padding:4px 8px 5px 22px;border-radius:5px;cursor:pointer;transition:opacity .4s,background .3s}
.ts:hover{background:rgba(255,255,255,.06)}
.ts .td{position:absolute;left:5px;top:9px;width:9px;height:9px;border-radius:50%;border:1.5px solid rgba(255,255,255,.45);background:var(--bg);box-sizing:border-box}
.ts .tt{font-size:13px;line-height:1.25;color:#e3ded3}
.ts .tx{font-size:11.3px;line-height:1.35;color:var(--mute)}
.ts.on{background:rgba(255,255,255,.07)}
.ts.on .tt{color:#fff}
.ts.on .tx{color:#d9d4c8}
.ts.on .td{background:var(--accent-hi);border-color:#fff}
.tk{position:relative;padding:1px 8px 1px 22px;font-size:10.8px;font-style:italic;color:var(--mute);line-height:1.3;opacity:.85}
.tk:before{content:"";position:absolute;left:9px;top:-12px;bottom:-12px;width:1px;background:rgba(255,255,255,.22)}
#thrBody.lit .ts:not(.on){opacity:.72}
@media (max-width:820px){#thr{display:none!important}}
</style>""")
sub("""function panelRight() { const k = $("#key"); if (!k || k.classList.contains("min")) return 0; const r = k.getBoundingClientRect(); return (r.width && r.right < window.innerWidth * 0.6) ? r.right + 10 : 0; }""",
    """function panelRight() {
  let x = 0; const k = $("#key"), d = $("#thr");
  if (k && !k.classList.contains("min")) { const r = k.getBoundingClientRect(); if (r.width && r.right < window.innerWidth * 0.6) x = r.right + 10; }
  if (d && d.classList.contains("can") && document.body.classList.contains("story-on") && !d.classList.contains("min")) { const r = d.getBoundingClientRect(); if (r.width) x = Math.max(x, r.right + 10); }
  return x;
}""")
sub("""function enterSeg(k, ms) {
  TL.seg = k; const s = STORY.steps[k]; lastPaint = "";""", """function enterSeg(k, ms) {
  TL.seg = k; const s = STORY.steps[k]; lastPaint = ""; thrShow();""")
sub("""  chapBox("intro"); drawTL(); TL.free = false; fitFlow(f);""", """  chapBox("intro"); thrShow(); drawTL(); TL.free = false; fitFlow(f);""")
sub("""    document.body.classList.add("story-on"); $("#tlc").classList.add("on"); $("#playBig").hidden = true;
    const k = $("#key"); k.classList.add("min"); $("#toggleKey").textContent = "+";""", """    document.body.classList.add("story-on"); $("#tlc").classList.add("on"); $("#playBig").hidden = true;
    const k = $("#key"); k.classList.add("min"); $("#toggleKey").textContent = "+"; requestAnimationFrame(thrPlace);""")
sub("""  addLayers(); buildKey(); buildTr(); buildLeg(); wireMap(); wireOverlays(); navDraw();""", """  addLayers(); buildKey(); buildTr(); buildLeg(); wireMap(); wireOverlays(); navDraw(); thrInit();""")
sub("""function init() {""", r"""/* ---------- how the parts connect: one line through the story's bodies ---------- */
const THR = D.thr || [];
function thrRestoreHi() { const s = STORY.f && TL.seg >= 0 ? STORY.steps[TL.seg] : null; hiFilter(["in", ["get", "k"], ["literal", s ? s.pl : []]]); }
function thrShow() {
  const f = STORY.f, body = $("#thrBody"); if (!body || !f) return; let first = null;
  $$("#thrBody .ts").forEach((el, i) => { const on = THR[i].ch.includes(f.id); el.classList.toggle("on", on); if (on && !first) first = el; });
  body.classList.toggle("lit", !!first);
  if (first) { const top = first.offsetTop - 30; if (top < body.scrollTop || first.offsetTop + first.offsetHeight > body.scrollTop + body.clientHeight) body.scrollTo({ top: Math.max(0, top), behavior: "smooth" }); }
}
function thrPlace() {
  const d = $("#thr"), k = $("#key"); if (!d || !k) return;
  const kr = k.getBoundingClientRect(), top = kr.bottom + 10, room = window.innerHeight - top - 14;
  const tl = $("#tlc"), tr = tl && tl.classList.contains("on") ? tl.getBoundingClientRect() : null;
  const w = Math.min(330, tr ? tr.left - 22 : 330);
  const ok = room >= 150 && w >= 230 && window.innerWidth > 820;
  d.classList.toggle("can", ok);
  if (ok) { d.style.top = top + "px"; d.style.width = w + "px"; }
}
function thrInit() {
  if (!THR.length) return;
  $("#thrBody").innerHTML = THR.map((s, i) => '<div class="ts" data-i="' + i + '"><i class="td"></i><div class="tt">' + esc(s.t) + '</div><div class="tx">' + esc(s.d) + '</div></div>' + (s.link ? '<div class="tk">' + esc(s.link) + '</div>' : '')).join("");
  $$("#thrBody .ts").forEach((el) => {
    const s = THR[+el.dataset.i];
    el.addEventListener("mouseenter", () => { if (s.pl.length) hiFilter(["in", ["get", "k"], ["literal", s.pl]]); });
    el.addEventListener("mouseleave", thrRestoreHi);
    el.addEventListener("click", () => { const cur = STORY.f ? STORY.f.id : null; const to = s.ch.includes(cur) ? null : s.ch[0]; if (to) openFlow(to, true, false); });
  });
  $("#thrMin").addEventListener("click", () => { const d = $("#thr"); d.classList.toggle("min"); $("#thrMin").textContent = d.classList.contains("min") ? "+" : "−"; });
  if (window.ResizeObserver) new ResizeObserver(() => thrPlace()).observe($("#key"));
  window.addEventListener("resize", thrPlace);
  thrPlace();
}
function init() {""")
# the toggle of the title box moves the box under it
sub("""  $("#toggleKey").addEventListener("click", () => { const k = $("#key"); k.classList.toggle("min"); $("#toggleKey").textContent = k.classList.contains("min") ? "+" : "−"; });""",
    """  $("#toggleKey").addEventListener("click", () => { const k = $("#key"); k.classList.toggle("min"); $("#toggleKey").textContent = k.classList.contains("min") ? "+" : "−"; requestAnimationFrame(thrPlace); });""")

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
sub("navDraw(); thrInit();", "navDraw(); thrInit(); wireRD();")
# hooks: stop when a chapter or card closes, speak when a chapter intro, a slide or an essay opens
sub("function closeDet() { $(\"#det\").classList.remove(\"open\"); S.sel = null;",
    "function closeDet() { const wasEssay = !!rdEssay(); $(\"#det\").classList.remove(\"open\"); S.sel = null; if (wasEssay && RD.on) { if (STORY.f) setTimeout(rdSpeak, 120); else rdStop(); }")
sub("function closeFlow() {\n  pauseTL();", "function closeFlow() {\n  if (RD.on) rdStop(); pauseTL();")
sub("chapBox(\"intro\"); thrShow(); drawTL(); TL.free = false; fitFlow(f);", "chapBox(\"intro\"); thrShow(); drawTL(); TL.free = false; fitFlow(f); if (RD.on) setTimeout(rdSpeak, 0);")
sub("TL.seg = k; const s = STORY.steps[k]; lastPaint = \"\";", "TL.seg = k; const s = STORY.steps[k]; lastPaint = \"\"; if (RD.on) setTimeout(rdSpeak, 0);")
sub("  if (!STORY.f) hiFilter([\"in\", [\"get\", \"k\"], [\"literal\", m.ents]]);\n}\nfunction navDraw() {",
    "  if (!STORY.f) hiFilter([\"in\", [\"get\", \"k\"], [\"literal\", m.ents]]);\n  if (RD.on) setTimeout(rdSpeak, 120);\n}\nfunction navDraw() {")


# 10. no expanding ring in open water: the camera's ring is drawn only where the slide's own place is a named point or a country, never on a mid-ocean view between two places
sub("""  map.getSource("pulse").setData(FC(s.data || s.net || s.w ? [] : [ptF(s.ll)]));""",
    """  const atPlace = s.pins.length ? s.pins.some((p) => Math.abs(p[0] - s.ll[0]) < 1.2 && Math.abs(p[1] - s.ll[1]) < 1.2) : !s.sea;
  map.getSource("pulse").setData(FC(s.data || s.net || s.w || !atPlace ? [] : [ptF(s.ll)]));""")
sub("""  if (s.p && !s.w && !s.data && !s.net && !s.pins.some(""", """  if (s.p && !s.w && !s.data && !s.net && !s.sea && !s.pins.some(""")

# 11. a record's one-line finding sits above its write-up, as a subtitle
sub("""    '<div class="hp-desc">' + e.d + '</div>' + (e.inside ? '<div class="imp-box">' + esc(e.inside) + '</div>' : '');""",
    """    (e.inside ? '<div class="hp-lead">' + esc(e.inside) + '</div>' : '') + '<div class="hp-desc">' + e.d + '</div>';""")
sub("</style>", ".hp-lead{margin:9px 0 2px;font-size:14.6px;line-height:1.45;color:#efeae0;font-style:italic}\n</style>")

# 12. stars in the space behind the globe and the flat map
import random as _rnd
_r = _rnd.Random(11)
_sv = ['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1000" viewBox="0 0 1600 1000"><rect width="1600" height="1000" fill="#040a12"/>']
for _i in range(340):
    _x, _y = round(_r.uniform(0, 1600), 1), round(_r.uniform(0, 1000), 1)
    _rr = round(_r.choice([0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.3, 1.6]) * (1.5 if _r.random() < 0.05 else 1), 2)
    _o = round(_r.uniform(0.18, 0.5) + (0.3 if _rr > 1.2 else 0), 2)
    _c = _r.choice(["#e9eef4", "#e9eef4", "#dfe8f2", "#f0ece2", "#cdd9e6"])
    _sv.append('<circle cx="%s" cy="%s" r="%s" fill="%s" opacity="%s"/>' % (_x, _y, _rr, _c, min(_o, 0.82)))
_sv.append("</svg>")
sub("#map{position:absolute;inset:0;background:#040a12}", "#map{position:absolute;inset:0;background:#040a12 url(\"data:image/svg+xml;base64," + base64.b64encode("".join(_sv).encode()).decode() + "\") center/cover no-repeat}")
