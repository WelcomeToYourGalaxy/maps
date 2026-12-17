# -*- coding: utf-8 -*-
# Run by build.py (exec) after the basic text substitutions. Changes to the story engine for this map:
# fixed headquarters positions, highlighting of the bodies a slide names, no automatic pins, the hierarchy diagram,
# the reference library of essays, a place-name switch, and the country and record boxes.

# ---- organisations stay at their own coordinates at every zoom (no fanning around the city)
a = h.index("function playerFeatures() {"); b = h.index("function setPlayers()")
h = h[:a] + '''function playerFeatures() {
  const vis = PLAY.filter((p) => !S.off[p.t] && !(S.bigOnly && p.sm && !STORY.f) && !(((S.topOnly && !STORY.f) || TOPSTEP) && !p.top));
  return FC(vis.map((p) => ptF([p.lng, p.lat], { k: p.k, n: p.n, t: p.t, c: typeCol(p.t), fp: 0 })));
}
''' + h[b:]
sub('''function setPlayers() { if (map.getSource("players")) map.getSource("players").setData(S.players ? playerFeatures() : FC([])); }''',
    '''function setPlayers() { if (map.getSource("players")) map.getSource("players").setData(S.players ? playerFeatures() : FC([])); }
/* ---------- the bodies a slide is about: ringed, glowing and labelled, with every other body dimmed ---------- */
let HL = [];
function setHL(keys, hideOthers) {
  HL = (keys || []).filter((k) => PBY[k]);
  if (!map || !map.getLayer("players")) return;
  const f = ["in", ["get", "k"], ["literal", HL]];
  ["players-hi", "players-glow", "players-hl-lab"].forEach((id) => { if (map.getLayer(id)) map.setFilter(id, f); });
  const op = HL.length ? ["case", f, 1, hideOthers ? 0 : 0.2] : 1;
  map.setPaintProperty("players", "circle-opacity", op); map.setPaintProperty("players", "circle-stroke-opacity", op);
  if (map.getLayer("players-lab")) map.setPaintProperty("players-lab", "text-opacity", HL.length ? ["case", f, 0, hideOthers ? 0 : 0.5] : 1);
  map.getSource("pulse").setData(FC(HL.map((k) => ptF([PBY[k].lng, PBY[k].lat]))));
}''')
sub('''  let fanT = 0; map.on("zoom", () => { const t = performance.now(); if (t - fanT > 90) { fanT = t; setPlayers(); } }); map.on("zoomend", setPlayers);\n''', "")
sub('''  addL({ id: "players-lab", type: "symbol", source: "players", minzoom: 5.2,''',
    '''  addL({ id: "players-glow", type: "circle", source: "players", filter: ["in", ["get", "k"], ["literal", []]],
    paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 10, 6, 14, 10, 17], "circle-color": P.ln, "circle-opacity": 0.5, "circle-blur": 0.6, "circle-pitch-alignment": "map" } });
  addL({ id: "players-hl-lab", type: "symbol", source: "players", filter: ["in", ["get", "k"], ["literal", []]],
    layout: { "text-field": ["get", "n"], "text-font": ["Jost-Regular"], "text-size": 11.5, "text-offset": [0, 1.05], "text-anchor": "top", "text-max-width": 10, "text-optional": true },
    paint: { "text-color": P.ink, "text-halo-color": P.halo, "text-halo-width": 1.6 } });
  addL({ id: "players-lab", type: "symbol", source: "players", minzoom: 5.2,''')
sub('''"ex", "ex-story", "players", "players-fp", "players-hi", "players-lab", "pins"''', '''"ex", "ex-story", "players-glow", "players", "players-fp", "players-hi", "players-lab", "players-hl-lab", "pins"''')

# ---- a slide marks only what it names: no automatic pin or pulse at the camera's centre
sub('''  // the step's own place is always labelled, so it is clear what the camera is looking at
  const pins = s.pins.map((p) => ptF([p[0], p[1]], { n: p[2] }));
  if (s.p && !s.w && !s.data && !s.net && !s.pins.some((p) => Math.abs(p[0] - s.ll[0]) < 0.4 && Math.abs(p[1] - s.ll[1]) < 0.4)) pins.push(ptF(s.ll, { n: s.p }));
  map.getSource("pins").setData(FC(pins));
  map.getSource("pulse").setData(FC(s.data || s.net || s.w ? [] : [ptF(s.ll)]));
  map.setFilter("ex-story", ["in", ["get", "i"], ["literal", s.ex]]);
  map.setFilter("players-hi", ["in", ["get", "k"], ["literal", s.pl]]);''',
    '''  // only what the slide names is marked: its organisations at their own addresses, and any labelled points
  map.getSource("pins").setData(FC(s.pins.map((p) => ptF([p[0], p[1]], { n: p[2] }))));
  map.setFilter("ex-story", ["in", ["get", "i"], ["literal", s.ex]]);
  setHL(s.pl, !!s.data);
  if (window.DG) DG.light(s.dg || []);''')
sub('''  ["players", "players-fp", "players-lab"].forEach((id) => vis(id, S.players && !s.data && !s.net));''', '''  ["players", "players-fp", "players-lab"].forEach((id) => vis(id, S.players && !s.net && (!s.data || s.pl.length > 0)));''')
# ---- the camera frames the bodies the slide names
sub('''  let xs = [s.ll[0]], ys = [s.ll[1]];
  s.arcs.forEach((a) => { xs.push(a[0][0], a[1][0]); ys.push(a[0][1], a[1][1]); });''',
    '''  const pls = (s.pl || []).map((k) => PBY[k]).filter(Boolean);
  let xs = pls.length ? [] : [s.ll[0]], ys = pls.length ? [] : [s.ll[1]];
  pls.forEach((p) => { xs.push(p.lng); ys.push(p.lat); });
  s.arcs.forEach((a) => { xs.push(a[0][0], a[1][0]); ys.push(a[0][1], a[1][1]); });''')
sub('''  if (x1 - x0 < 1 && y1 - y0 < 1) { moveCam({ center: s.ll, zoom: zc, padding: pad(), duration: ms }); return; }''',
    '''  if (x1 - x0 < 1 && y1 - y0 < 1) { moveCam({ center: [(x0 + x1) / 2, (y0 + y1) / 2], zoom: zc, padding: pad(), duration: ms }); return; }''')
sub('''  hideChap(); clearStepArt(); map.getSource("arcsPast").setData(FC([]));''',
    '''  hideChap(); clearStepArt(); map.getSource("arcsPast").setData(FC([])); setHL([]); if (window.DG) DG.light([]);''')
# ---- the left padding of the camera allows for the diagram as well as the main box
sub('''function panelRight() { const k = $("#key"); if (!k || k.classList.contains("min")) return 0; const r = k.getBoundingClientRect(); return (r.width && r.right < window.innerWidth * 0.6) ? r.right + 10 : 0; }''',
    '''function panelRight() { let best = 0; ["#key", "#dg"].forEach((sel) => { const k = $(sel); if (!k || k.classList.contains("min") || !k.offsetParent) return; const r = k.getBoundingClientRect(); if (r.width && r.height > 60 && r.right < window.innerWidth * 0.6) best = Math.max(best, r.right + 10); }); return best; }''')

# ---- country box: no list of chapters; record box: the one-line summary introduces the write-up
sub('''  if (c.flows.length) {
    h += '<div class="hp-h">Chapters that reach here</div><div class="desc" style="margin-top:0">With the part this country plays in each. Click one to play the story from there.</div>';
    h += c.flows.map(([id, role]) => flowChip(id, FBY[id].roles[role] || "")).join("");
  } else h += '<div class="desc">No chapter of the story reaches here by name yet. That is a gap in the research, not a sign that nothing is happening.</div>';
''', "")
sub('''    '<div class="hp-desc">' + e.d + '</div>' + (e.inside ? '<div class="imp-box">' + esc(e.inside) + '</div>' : '');''',
    '''    (e.inside ? '<p class="lead-in">' + esc(e.inside) + '</p>' : '') + '<div class="hp-desc">' + e.d + '</div>';''')

# ---- back and forward know about essays
sub('''else if (s[0] === "e") openExample(s[1], false); }''', '''else if (s[0] === "e") openExample(s[1], false); else if (s[0] === "m") openEssay(s[1], false); }''')
sub('''const NAVNAME = { f: "chapter", p: "organisation", c: "country", e: "record" };''', '''const NAVNAME = { f: "chapter", p: "organisation", c: "country", e: "record", m: "essay" };''')

# ---- the region list gives way to the reference library
a = h.index('''  h += '<div class="psec">Find Your Region in the Story</div>''')
b = h.index('''  $("#keyBody").innerHTML = h;''', a)
h = h[:a] + '''  h += '<div class="psec">Reference library: ' + MECH.length + ' long essays</div><div class="desc" style="margin-top:0"><b>Not part of the story, and not needed to follow it.</b> Each essay takes one of the main criticisms of the financial system, from rigging and laundering to fees and bailouts, and sets out the evidence on file: how it works, the bodies involved and every documented record behind it, followed by what the evidence does not show and the strongest arguments on the other side.</div><div class="mlist">' +
    MECH.map((m) => '<div class="ml" data-mech="' + esc(m.id) + '">' + esc(m.title) + '</div>').join("") + '</div>';
''' + h[b:]
sub('''  $$("#keyBody .reg .rh").forEach((el) => el.addEventListener("click", (e) => {
    const k = el.parentNode.dataset.r;
    if (e.target.closest("[data-go]")) { selectRegion(k); return; }
    OPEN_REG[k] = !el.parentNode.classList.contains("open"); buildKey();
  }));''', '''  $$("#keyBody .ml").forEach((el) => el.addEventListener("click", () => openEssay(el.dataset.mech, true)));''')
sub('''EX.length + " documented records")''', '''EX.length + " documented records · " + MECH.length + " essays")''')

# ---- basemap box: a switch for place names
sub('''    '<div class="psec">View</div><div class="seg"><button type="button" class="btn on" data-proj="globe">Globe</button><button type="button" class="btn" data-proj="mercator">Flat map</button></div>';''',
    '''    '<div class="psec">View</div><div class="seg"><button type="button" class="btn on" data-proj="globe">Globe</button><button type="button" class="btn" data-proj="mercator">Flat map</button></div>' +
    '<div class="psec">Place names</div><label class="chk" style="font-size:12.5px"><input type="checkbox" id="pnames"' + (S.pn === false ? '' : ' checked') + '> Show place names on the basemap</label>';
  $("#pnames").addEventListener("change", (e) => setPlaceNames(e.target.checked));''')

# ---- the essays, the place-name switch and the hierarchy diagram
sub('''/* ---------- published figures: format, classes, legend ---------- */''', r'''/* ---------- reference library ---------- */
const MECH = D.mechs || [], MBY = {}; MECH.forEach((m) => { MBY[m.id] = m; });
function openEssay(id, fly) {
  const m = MBY[id]; if (!m) return;
  let h = '<div class="hp-k">Reference library · essay</div><h3>' + esc(m.title) + '</h3>';
  if (m.scale) h += '<p class="hp-sub">The evidence: ' + esc(m.scale) + '</p>';
  h += '<div class="hp-desc">' + m.summary + '</div>';
  if (m.why) h += '<div class="hp-h">What the evidence does not show, and the other side</div><div class="bts"><p>' + m.why + '</p></div>';
  if (m.ch.length) h += '<div class="hp-h">Where it appears in the story</div>' + m.ch.map((x) => flowChip(x)).join("");
  const ents = m.ents.filter((k) => PBY[k]);
  if (ents.length) h += '<div class="hp-h">Bodies in it</div><div class="chips">' + ents.map(plChip).join("") + '</div>';
  if (m.cases.length) h += '<div class="hp-h">Documented records (' + m.cases.length + ')</div><div class="desc" style="margin-top:0">Each is one piece of evidence for this essay, with its source.</div>' +
    m.cases.map((i) => '<div class="rec stk" data-ex="' + i + '"><div class="rh"><b>' + esc(EX[i].n) + '</b><span class="n">' + EX[i].y + '</span></div></div>').join("");
  show('<div class="hp">' + h + '</div>', ["m", id]);
  if (!STORY.f) map.setFilter("players-hi", ["in", ["get", "k"], ["literal", ents]]);
}

/* ---------- place names on the basemap ---------- */
let PN_W = false;
function setPlaceNames(on) {
  S.pn = on; if (!map || !map.getStyle()) return;
  if (!PN_W) { PN_W = true; map.on("styledata", () => { if (S.pn === false) hideNames(); }); }
  if (on) {
    BM.set(BM.current());
    // layers the basemap switch does not manage are put back as they were on this basemap
    const k = BM.current(); PN_HID.forEach((b, id) => { if (b === k && map.getLayer(id)) map.setLayoutProperty(id, "visibility", "visible"); }); PN_HID.clear();
  } else hideNames();
}
const PN_HID = new Map();
function hideNames() {
  const mine = new Set(MINE), k = BM.current();
  map.getStyle().layers.forEach((l) => {
    if (mine.has(l.id) || !(l.type === "symbol" || /label|name|place/i.test(l.id))) return;
    if (map.getLayoutProperty(l.id, "visibility") !== "none") { map.setLayoutProperty(l.id, "visibility", "none"); if (!PN_HID.has(l.id)) PN_HID.set(l.id, k); }
  });
}

/* ---------- the hierarchy diagram: every kind of body in the story, top to bottom ---------- */
window.DG = (function () {
  const G = D.dg; if (!G) return null;
  const NB = {}; G.nodes.forEach((n) => { NB[n.id] = n; });
  let ready = false, cur = [];
  const body = () => $("#dgBody");
  const q = (x) => String(x).replace(/"/g, "#quot;");
  function code() {
    // one box per layer, listing every kind of body in it; the arrows between layers say what each layer does to the next
    let c = "flowchart TB\n";
    G.tiers.forEach((t) => {
      const ns = G.nodes.filter((n) => n.t === t[0]);
      c += "  " + t[0] + '["<div class=dgtt>' + q(t[1]) + "</div>" + ns.map((n) => "<div class=dge data-n=" + n.id + (n.ext || n.out ? " data-x=1" : "") + "><b>" + q(n.n) + (n.ext ? " ↗" : "") + "</b><span class=dgs>" + q(n.s) + "</span></div>").join("") + '"]\n';
      c += "  class " + t[0] + " tier\n";
    });
    G.edges.forEach((e) => { c += "  " + e[0] + (e[2] ? ' -->|"' + q(e[2]) + '"| ' : " --> ") + e[1] + "\n"; });
    c += "  classDef tier fill:#0a1420,stroke:#22384f\n";
    return c;
  }
  function nodeEl(id) { const el = body(); return el ? el.querySelector('[data-n="' + id + '"]') : null; }
  function go(n) {
    if (n.out) return;
    if (n.ext) { window.open(n.ext, "_blank", "noopener"); return; }
    if (n.go) openFlow(n.go[0], true, false, false, n.go[1]);
  }
  function wire() {
    G.nodes.forEach((n) => { const g = nodeEl(n.id); if (!g) return;
      g.addEventListener("click", (e) => { e.preventDefault(); e.stopPropagation(); go(n); });
      if (n.out) g.style.cursor = "default";
      g.setAttribute("title", n.out ? "Not covered on this map" : n.ext ? "Opens a separate map in a new tab" : "Go to its slide"); });
  }
  function fallback() {
    body().innerHTML = G.tiers.map((t) => '<div class="dgt"><div class="dgtt">' + esc(t[1]) + '</div>' +
      G.nodes.filter((n) => n.t === t[0]).map((n) => '<div class="dge" data-n="' + n.id + '"' + (n.ext || n.out ? ' data-x="1"' : '') + '><b>' + esc(n.n) + (n.ext ? " ↗" : "") + '</b><span class="dgs">' + esc(n.s) + '</span></div>').join("") + '</div>').join('<div class="dga">↓</div>');
    wire(); ready = true; light(cur);
  }
  async function render() {
    const el = body(); if (!el) return;
    if (!window.mermaid) { fallback(); return; }
    try {
      mermaid.initialize({ startOnLoad: false, securityLevel: "loose", theme: "base", fontFamily: "Marcellus, Georgia, serif",
        themeVariables: { fontSize: "12.5px", primaryColor: "#0e1b2a", primaryBorderColor: "#2a4560", primaryTextColor: "#e8e6e1", lineColor: "#5a7792",
          clusterBkg: "#0a1420", clusterBorder: "#22384f", titleColor: "#8fc0dd", edgeLabelBackground: "#08111c", tertiaryColor: "#08111c" },
        flowchart: { htmlLabels: true, useMaxWidth: true, nodeSpacing: 8, rankSpacing: 12, padding: 7, diagramPadding: 4, curve: "basis" } });
      const out = await mermaid.render("dgsvg", code());
      el.innerHTML = out.svg;
      const svg = el.querySelector("svg"), vb = svg && svg.viewBox && svg.viewBox.baseVal;
      if (vb && vb.width) { svg.setAttribute("width", vb.width); svg.setAttribute("height", vb.height); svg.style.width = vb.width + "px"; svg.style.height = vb.height + "px"; svg.style.maxWidth = "none"; }
      wire(); ready = true; light(cur);
    } catch (e) { console.warn("diagram fell back to a list", e); fallback(); }
  }
  function light(ids) {
    cur = ids || []; const el = body(); if (!el || !ready) return;
    el.classList.toggle("has-lit", cur.length > 0);
    G.nodes.forEach((n) => { const g = nodeEl(n.id); if (!g) return; g.classList.toggle("lit", cur.indexOf(n.id) >= 0); g.classList.toggle("cur", cur[0] === n.id); });
    center(true); clearTimeout(ctT); ctT = setTimeout(() => center(true), 600);
  }
  let ctT = 0;
  function center(smooth) {
    const el = body(); if (!el || !cur.length) return;
    const g = nodeEl(cur[0]); if (!g) return;
    // positions inside the diagram's foreignObject are measured against the foreignObject itself, which the browser places reliably
    const fo = g.closest("foreignObject"); let y, hh;
    if (fo && fo.firstElementChild) {
      const fr = fo.getBoundingClientRect(), sc = fr.height / ((+fo.getAttribute("height")) || fr.height);
      y = fr.top + (g.getBoundingClientRect().top - fo.firstElementChild.getBoundingClientRect().top) * sc; hh = g.offsetHeight * sc;
    } else { const r = g.getBoundingClientRect(); y = r.top; hh = r.height; }
    const b = el.getBoundingClientRect();
    const top = Math.max(0, el.scrollTop + y - b.top - (el.clientHeight - hh) / 2);
    if (Math.abs(top - el.scrollTop) > 4) scrollY(el, top, smooth);
  }
  let anim = 0;
  function scrollY(el, top, smooth) {
    // the diagram's own easing, so that a resize mid-scroll cannot stack two browser scrolls on top of each other
    cancelAnimationFrame(anim);
    if (!smooth) { el.scrollTop = top; return; }
    const from = el.scrollTop, t0 = performance.now(), d = 450;
    const step = (t) => { const k = Math.min(1, (t - t0) / d), w = k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; el.scrollTop = from + (top - from) * w; if (k < 1) anim = requestAnimationFrame(step); };
    anim = requestAnimationFrame(step);
  }
  function place() {
    const d = $("#dg"), k = $("#key"); if (!d || !k) return;
    const r = k.getBoundingClientRect(); d.style.top = Math.round(r.bottom + 10) + "px"; d.style.width = Math.round(r.width) + "px";
    clearTimeout(ctT); ctT = setTimeout(() => center(false), 120);
  }
  function start() {
    place(); render();
    if (window.ResizeObserver) new ResizeObserver(place).observe($("#key"));
    window.addEventListener("resize", place);
    $("#dgMin").addEventListener("click", () => { const d = $("#dg"); d.classList.toggle("min"); $("#dgMin").textContent = d.classList.contains("min") ? "+" : "−"; place(); });
  }
  return { start, light, place, code };
})();

/* ---------- published figures: format, classes, legend ---------- */''')
sub('''  addLayers(); buildKey(); buildTr(); buildLeg(); wireMap(); wireOverlays(); navDraw();''', '''  addLayers(); buildKey(); buildTr(); buildLeg(); wireMap(); wireOverlays(); navDraw(); if (window.DG) DG.start();''')

# ---- markup, styles and the diagram library
sub('''<div id="rcol">''', '''<div id="dg" class="card"><div class="dgh"><span class="psec">The hierarchy, top to bottom</span><button id="dgMin" class="tog" type="button" title="Fold the diagram away or open it">−</button></div>
<div class="dgd">Every kind of body in the story, with what it does for the rest. The one each slide is about lights up. Click a box to go to its slide. Shaded boxes are left aside on this map; the one with an arrow opens the stock market map.</div><div id="dgBody" class="scroll"></div></div>
<div id="rcol">''')
sub('''<script src="https://unpkg.com/maplibre-gl@5.24.0/dist/maplibre-gl.js"></script>''', '''<script src="https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js"></script>
<script src="https://unpkg.com/maplibre-gl@5.24.0/dist/maplibre-gl.js"></script>''')
sub('''#ttip{z-index:5000!important}''', '''#ttip{z-index:5000!important}
@media (min-width:821px){body #key{max-height:calc(58% - 24px)}}
#dg{left:12px;bottom:12px;width:346px;display:flex;flex-direction:column;padding:8px 10px 6px;box-sizing:border-box;z-index:790}
#dg .dgh{display:flex;align-items:center;justify-content:space-between}
#dg .dgh .psec{margin:0}
#dg .dgd{font-size:11px;color:var(--mute);margin:2px 0 5px;line-height:1.35}
#dgBody{flex:1;overflow:auto;min-height:0;overflow-anchor:none}
#dg.min{bottom:auto}
#dg.min #dgBody,#dg.min .dgd{display:none}
.dgtt{font-size:10.5px;letter-spacing:1.1px;text-transform:uppercase;color:#8fc0dd;margin:0 0 3px;text-align:center}
.dge{display:block;width:236px;box-sizing:border-box;margin:5px 0 0;padding:4px 7px 5px;border:1px solid #2a4560;border-radius:4px;background:#0f1d2d;text-align:center;line-height:1.3;white-space:normal;cursor:pointer;transition:opacity .35s,background .35s}
.dge b{display:block;font-weight:normal;color:#f0ece4;font-size:12.3px}
.dgs{display:block;font-size:10.6px;color:#a7b0bd;line-height:1.25;margin-top:1px}
.dge[data-x]{border-style:dashed;background:#12161b}
.dge[data-x] b,.dge[data-x] .dgs{color:#8c96a3}
#dgBody svg{display:block;margin:0 auto}
#dgBody .edgeLabel,#dgBody .edgeLabel p{font-size:10.5px;color:#8b98a8;background:#08111c}
#dgBody.has-lit .dge:not(.lit){opacity:.38}
#dgBody .dge.lit{border-color:#8fc0dd;opacity:1}
#dgBody .dge.cur{background:#2f5f86;border-color:#d5ebf7;box-shadow:0 0 0 1px #d5ebf7}
#dgBody .dge.cur .dgs{color:#eef4f8}
#dgBody .dge:hover{border-color:#8fc0dd}
#dgBody .dgt{border:1px solid var(--line);border-radius:5px;padding:5px 6px;margin:2px 0}
#dgBody .dgt .dge{width:auto}
#dgBody .dga{text-align:center;color:var(--mute);font-size:11px}
.lead-in{margin:6px 0 4px;font-size:13.4px;color:#f2eee6;font-style:italic;line-height:1.5}
.mlist .ml{padding:4px 5px;border-radius:4px;cursor:pointer;font-size:12.5px;line-height:1.3}
.mlist .ml:hover{background:rgba(255,255,255,.06)}
.bts{margin:10px 0;padding:9px 11px;border-left:3px solid var(--accent);background:rgba(255,255,255,.035);border-radius:0 5px 5px 0}
.bts p{margin:0 0 7px;font-size:13px;color:#e2dfe8;line-height:1.55}
@media (max-width:820px){#dg{display:none}}''')

# ---- reading the story aloud (as on shadow_banks.html): the browser's own voices read each chapter
# introduction, each slide and each reference essay in turn. Pressing Play, or the reader's own stop,
# ends reading; closing an essay goes back to the story.
RD_JS = open(HERE + "read_aloud.js", encoding="utf-8").read()
sub('function init() {', RD_JS + 'function init() {')
sub('chapBox("intro"); drawTL(); TL.free = false; fitFlow(f);',
    'chapBox("intro"); drawTL(); TL.free = false; fitFlow(f); if (RD.on) setTimeout(rdSpeak, 0);')
sub('TL.t = k; enterSeg(k, 1500); paintStory(k, 1);',
    'TL.t = k; enterSeg(k, 1500); paintStory(k, 1); if (RD.on) setTimeout(rdSpeak, 0);')
sub('  if (!STORY.f) map.setFilter("players-hi", ["in", ["get", "k"], ["literal", ents]]);',
    '  if (!STORY.f) map.setFilter("players-hi", ["in", ["get", "k"], ["literal", ents]]);\n  if (RD.on) setTimeout(rdSpeak, 0);')
sub('function closeDet() { $("#det").classList.remove("open"); S.sel = null; map.getSource("plinks").setData(FC([])); if (!STORY.f) map.setFilter("players-hi", ["in", ["get", "k"], ["literal", []]]); paintOverview(); }',
    'function closeDet() { const wasE = !!(S.sel && S.sel[0] === "m"); $("#det").classList.remove("open"); S.sel = null; map.getSource("plinks").setData(FC([])); if (!STORY.f) map.setFilter("players-hi", ["in", ["get", "k"], ["literal", []]]); paintOverview(); if (wasE && RD.on) { if (STORY.f) setTimeout(rdSpeak, 120); else setTimeout(() => { if (!STORY.f && RD.on) rdStop(); }, 0); } }')
sub('function playTL() {', 'function playTL() {\n  if (RD.on) rdStop();')
sub('wireOverlays(); navDraw(); if (window.DG) DG.start();', 'wireOverlays(); wireRD(); navDraw(); if (window.DG) DG.start();')
sub('<div id="infoBtn" class="card" role="button" tabindex="0">Method and sources</div></div>',
    '<div id="infoBtn" class="card" role="button" tabindex="0">Method and sources</div></div>\n'
    '<div id="rd" class="card"><button type="button" id="rdBtn" title="Read the story aloud, one chapter and slide after another">&#128266;&nbsp; Read aloud</button>'
    '<span class="seg"><button type="button" class="btn on" data-rd="f">Female</button><button type="button" class="btn" data-rd="m">Male</button></span></div>')
sub('@media (max-width:820px){#dg{display:none}}',
    '@media (max-width:820px){#dg{display:none}}\n'
    '#rd{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-top:6px;padding:6px 8px;box-sizing:border-box;align-self:flex-end}\n'
    '#rd.none{display:none}\n'
    '#rdBtn{font:inherit;font-size:13px;background:none;border:0;color:inherit;cursor:pointer;padding:2px 4px;white-space:nowrap}\n'
    '#rdBtn:hover,#rdBtn.on{color:#fff}\n'
    '#rdBtn.on{text-decoration:underline}\n'
    '#rd .seg{display:flex}\n'
    '#rd .seg .btn{padding:3px 8px;font-size:12px}')

# ---- round 3
exec(open(HERE + "patch_round3.py", encoding="utf-8").read())
