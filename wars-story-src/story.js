/* story.js -- the story "Chain of Command", played on the Wars, Militaries and Weapons map.

   The text, slides, organisations and glossary are in window.STORY_DATA (written into the page by
   wars-story-src/build_story.py from story_text.py). This file draws them: the chapter list on the
   left, the slide on the right, the bar along the bottom, the chapter introduction in the middle,
   the outlines, lines and marks on the map, and reading aloud.

   The story plays on the map's globe view (MapLibre), laid flat so a slide about the whole world
   shows the whole world. The map's own layers are switched off while it plays and put back when it
   closes; a slide can ask for some of them by row id. The page's own names used here are GLOBE,
   map, BOUNDS, ROW, SHADES, STORES, LOADING, tick, setGlobe and globeBase. */
(function () {
"use strict";
var S = window.STORY_DATA; if (!S || typeof document === "undefined") return;
var FLOWS = S.flows, PARTS = S.parts, PLAYERS = S.players, GLOSS = S.gloss;
var PBY = {}; PLAYERS.forEach(function (p) { PBY[p.k] = p; });
var TYPE = {}; S.types.forEach(function (t, i) { TYPE[t[0]] = { k: t[0], label: t[1], d: t[2], i: i }; });
var FBY = {}; FLOWS.forEach(function (f, i) { f.i = i; FBY[f.id] = f; });
function esc(t) { return String(t == null ? "" : t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
function host(u) { try { return new URL(u).hostname.replace(/^www\./, ""); } catch (e) { return u; } }
function strip(h) { var d = document.createElement("div"); d.innerHTML = String(h || "").replace(/<br\s*\/?>/g, " "); return d.textContent.replace(/\s+/g, " ").trim(); }
function $(id) { return document.getElementById(id); }
function paras(h) { return "<p>" + String(h || "").split(/<br\s*\/?>\s*<br\s*\/?>/).join("</p><p>") + "</p>"; }
function G() { try { return GLOBE; } catch (e) { return null; } }
function M() { var g = G(); return g && g.ready ? g.map : null; }

/* ---------------------------------------------------------------- state */
var ST = { on: false, fi: 0, si: -1, playing: false, timer: null, speed: 1, panelShut: false };
var ORG_ON = false, ORG_TOP_ONLY = false;
var ART = { add: null, pins: [], arcs: [], hl: [], rows: [] };
var READY = false, MARKS = [], POP = null, SAVED = null, LORG = null, LEGT = null;

/* ---------------------------------------------------------------- colours: one muted set for each basemap */
var PAL = {
  atlas:    ["#5f7f8f", "#7a5c74", "#4f7a5e", "#8a4b52", "#56708f", "#6f6a8c", "#7d7f6a"],
  jurassic: ["#4f8078", "#7b5a6a", "#5f7d4e", "#8c5560", "#4d6f8a", "#6b6690", "#87826e"],
  night:    ["#7fb3c4", "#b08aa8", "#8fb59a", "#c08a94", "#8aa4cf", "#a59fd0", "#b4b6a6"],
  relief:   ["#3f6f80", "#6d4c68", "#3f6b52", "#7d3f48", "#44608a", "#5c5884", "#6d6f5c"]
};
function baseKey() { try { return globeBase; } catch (e) { return "atlas"; } }
function typeCol(k) { var b = PAL[baseKey()] || PAL.atlas, t = TYPE[k]; return b[(t ? t.i : 0) % b.length]; }
var INK = "#f3f1ea", EDGE = "#0d130f";      /* marks are light with a dark edge, so they read on every ground */

/* ---------------------------------------------------------------- the story's own layers on the map */
function FC(f) { return { type: "FeatureCollection", features: f || [] }; }
function pt(lng, lat, p) { return { type: "Feature", geometry: { type: "Point", coordinates: [lng, lat] }, properties: p || {} }; }
function countryFeatures() {
  var out = [], b = null; try { b = BOUNDS; } catch (e) {}
  if (!b || !b.features) return out;
  b.features.forEach(function (f) { var iso = f.properties && f.properties.iso3; if (iso && f.geometry) out.push({ type: "Feature", properties: { iso: iso, n: f.properties.name || iso }, geometry: f.geometry }); });
  return out;
}
function setup() {
  var m = M(); if (READY || !m) return false;
  var feats = countryFeatures(); if (!feats.length) return false;
  try {
    m.addSource("st-cty", { type: "geojson", data: FC(feats), tolerance: 0.3 });
    ["st-arcs", "st-orgs", "st-hl"].forEach(function (id) { m.addSource(id, { type: "geojson", data: FC() }); });
    var under = m.getLayer("ucdpov") ? "ucdpov" : undefined;      /* the wash sits over the map's shading and under its dots */
    m.addLayer({ id: "st-cty-fill", type: "fill", source: "st-cty", layout: { visibility: "none" }, paint: { "fill-color": "rgba(0,0,0,0)", "fill-opacity": 0.4 } }, under);
    m.addLayer({ id: "st-cty-case", type: "line", source: "st-cty", filter: ["==", ["get", "iso"], "-"], layout: { "line-join": "round" }, paint: { "line-color": EDGE, "line-width": 3.6, "line-opacity": 0.45 } }, under);
    m.addLayer({ id: "st-cty-line", type: "line", source: "st-cty", filter: ["==", ["get", "iso"], "-"], layout: { "line-join": "round" }, paint: { "line-color": INK, "line-width": 1.5, "line-opacity": 0.95 } }, under);
    m.addLayer({ id: "st-arcs-case", type: "line", source: "st-arcs", layout: { "line-cap": "round" }, paint: { "line-color": EDGE, "line-width": 4.6, "line-opacity": 0.5 } });
    m.addLayer({ id: "st-arcs", type: "line", source: "st-arcs", layout: { "line-cap": "round" }, paint: { "line-color": INK, "line-width": 2, "line-dasharray": [2, 1.6], "line-opacity": 0.95 } });
    m.addLayer({ id: "st-orgs", type: "circle", source: "st-orgs", paint: { "circle-radius": ["case", ["==", ["get", "top"], 1], 6.5, 5], "circle-color": ["get", "col"], "circle-stroke-color": INK, "circle-stroke-width": 1.6, "circle-opacity": 0.98 } });
    m.addLayer({ id: "st-hl-case", type: "circle", source: "st-hl", paint: { "circle-radius": 11, "circle-color": "rgba(0,0,0,0)", "circle-stroke-color": EDGE, "circle-stroke-width": 4.4, "circle-stroke-opacity": 0.5 } });
    m.addLayer({ id: "st-hl", type: "circle", source: "st-hl", paint: { "circle-radius": 11, "circle-color": "rgba(0,0,0,0)", "circle-stroke-color": INK, "circle-stroke-width": 1.8, "circle-stroke-opacity": 0.95 } });
    m.on("mousemove", onMove);
  } catch (e) { console.warn("[story] layers", e); return false; }
  READY = true;
  var bm = $("bm"); if (bm) bm.addEventListener("click", function () { setTimeout(repaint, 60); });   /* the organisations take the new basemap's colours */
  repaint();
  return true;
}
function paintCountries() {
  var m = M(); if (!READY || !m) return;
  var keys = ST.on && ART.add ? Object.keys(ART.add) : [];
  try {
    var pick = keys.length ? ["in", ["get", "iso"], ["literal", keys]] : ["==", ["get", "iso"], "-"];
    m.setFilter("st-cty-case", pick); m.setFilter("st-cty-line", pick);
    if (!keys.length) { m.setLayoutProperty("st-cty-fill", "visibility", "none"); return; }
    var ex = ["match", ["get", "iso"]]; keys.forEach(function (iso) { ex.push(iso, "#efe9d6"); }); ex.push("rgba(0,0,0,0)");   /* a pale wash */
    m.setPaintProperty("st-cty-fill", "fill-color", ex);
    m.setPaintProperty("st-cty-fill", "fill-opacity", ART.rows && ART.rows.length ? 0.16 : 0.4);
    m.setLayoutProperty("st-cty-fill", "visibility", "visible");
  } catch (e) { console.warn("[story] outlines", e); }
}
function arcCoords(a) {                                    /* a great-circle line between two points, kept in one piece */
  var r = Math.PI / 180, la1 = a[0][1] * r, lo1 = a[0][0] * r, la2 = a[1][1] * r, lo2 = a[1][0] * r;
  var d = 2 * Math.asin(Math.sqrt(Math.pow(Math.sin((la2 - la1) / 2), 2) + Math.cos(la1) * Math.cos(la2) * Math.pow(Math.sin((lo2 - lo1) / 2), 2)));
  if (!d) return [a[0], a[1]];
  var out = [], prev = null;
  for (var i = 0; i <= 48; i++) { var f = i / 48, A = Math.sin((1 - f) * d) / Math.sin(d), B = Math.sin(f * d) / Math.sin(d);
    var x = A * Math.cos(la1) * Math.cos(lo1) + B * Math.cos(la2) * Math.cos(lo2), y = A * Math.cos(la1) * Math.sin(lo1) + B * Math.cos(la2) * Math.sin(lo2), z = A * Math.sin(la1) + B * Math.sin(la2);
    var lng = Math.atan2(y, x) / r, lat = Math.atan2(z, Math.sqrt(x * x + y * y)) / r;
    if (prev != null) { while (lng - prev > 180) lng -= 360; while (lng - prev < -180) lng += 360; }
    prev = lng; out.push([lng, lat]); }
  return out;
}
function shownOrgs() {
  var out = [];
  if (!ST.on && ORG_ON) PLAYERS.forEach(function (p) { if (!ORG_TOP_ONLY || p.top) out.push(p); });
  if (ST.on) ART.hl.forEach(function (k) { if (PBY[k]) out.push(PBY[k]); });
  return out;
}
function repaint() {
  var m = M(), orgs = shownOrgs();
  leafOrgs(orgs);
  if (!READY || !m) return;
  try {
    m.getSource("st-orgs").setData(FC(orgs.map(function (p) { return pt(p.lng, p.lat, { k: p.k, col: typeCol(p.t), top: p.top ? 1 : 0 }); })));
    m.getSource("st-hl").setData(FC(ST.on ? orgs.map(function (p) { return pt(p.lng, p.lat); }) : []));
    m.getSource("st-arcs").setData(FC(ST.on ? ART.arcs.map(function (a) { return { type: "Feature", properties: {}, geometry: { type: "LineString", coordinates: arcCoords(a) } }; }) : []));
  } catch (e) {}
  MARKS.forEach(function (x) { try { x.remove(); } catch (e) {} }); MARKS = [];
  if (ST.on && window.maplibregl) ART.pins.forEach(function (p) {
    var el = document.createElement("div"); el.className = "st-pin"; el.innerHTML = "<i></i><span>" + esc(p[2]) + "</span>";
    try { MARKS.push(new window.maplibregl.Marker({ element: el, anchor: "top", offset: [0, -6] }).setLngLat([p[0], p[1]]).addTo(m)); } catch (e) {}
  });
  paintCountries();
}
/* On the flat map (outside the story) the organisations are drawn as ordinary circle markers. */
function leafOrgs(orgs) {
  var lm = null; try { lm = map; } catch (e) {}
  if (!lm || !window.L) return;
  if (LORG) { try { lm.removeLayer(LORG); } catch (e) {} LORG = null; }
  if (ST.on || !orgs.length) return;
  LORG = window.L.layerGroup(orgs.map(function (p) {
    var c = window.L.circleMarker([p.lat, p.lng], { radius: p.top ? 6.5 : 5, color: INK, weight: 1.6, fillColor: typeCol(p.t), fillOpacity: 0.98 });
    c.bindPopup(orgHtml(p), { maxWidth: 360, className: "st-lpop" }); c.bindTooltip(p.n);
    return c;
  })).addTo(lm);
}

/* ---------------------------------------------------------------- the map's own layers: off for the story, back afterwards */
function rowInputs() { return Array.prototype.slice.call(document.querySelectorAll("input[data-row]")); }
function setRows(ids) {
  var want = {}; (ids || []).forEach(function (i) { want[i] = 1; });
  rowInputs().forEach(function (x) { x.checked = !!want[x.getAttribute("data-row")]; });
  try { tick(); } catch (e) { console.warn("[story] rows", e); }
}
function saveMap() {
  if (SAVED) return;
  SAVED = { rows: rowInputs().filter(function (x) { return x.checked; }).map(function (x) { return x.getAttribute("data-row"); }) };
  try { map.closePopup(); } catch (e) {}
  document.querySelectorAll(".maplibregl-popup").forEach(function (p) { p.remove(); });
  try { $("warcard").hidden = true; } catch (e) {}
  setRows([]);
}
function restoreMap() { if (!SAVED) return; var s = SAVED; SAVED = null; setRows(s.rows); }
/* the key of the map's layers a slide has switched on, as the map itself draws it */
function rowsHtml(rows) {
  if (!rows || !rows.length) return "";
  var h = '<div class="st-mh">Switched on from the map\u2019s own layers</div>';
  rows.forEach(function (id) {
    var r = null, sh = null, busy = false; try { r = ROW[id]; sh = SHADES[id]; busy = !!LOADING[id]; } catch (e) {}
    if (!r) return;
    h += '<div class="st-row"><i class="' + (r.shape === "area" ? "sq" : "") + '" style="background:' + esc(r.col) + '"></i><span>' + esc(r.title) + (busy ? " <em>(reading\u2026)</em>" : "") + "</span></div>";
    if (sh && sh.key && sh.key.length) h += '<div class="st-leg">' + sh.key.map(function (k) { return '<span><i style="background:' + esc(k[0]) + '"></i>' + esc(k[1]) + "</span>"; }).join("") + "</div>";
  });
  return h;
}
function watchRows() {                                      /* a layer reads its data when it is switched on; its key is filled in when it arrives */
  clearInterval(LEGT); var n = 0, fi = ST.fi, si = ST.si;
  if (!ART.rows.length) return;
  LEGT = setInterval(function () {
    if (!ST.on || ST.fi !== fi || ST.si !== si || ++n > 40) { clearInterval(LEGT); return; }
    var el = $("stRows"); if (el) el.innerHTML = rowsHtml(ART.rows);
  }, 700);
}

/* ---------------------------------------------------------------- the camera */
function setProj(k) { var m = M(); if (m) { try { m.setProjection({ type: k }); } catch (e) {} } }
function pad() {
  var w = window.innerWidth, h = window.innerHeight;
  if (w < 900) return { left: 16, right: 16, top: 70, bottom: Math.round(h * 0.4) + 130 };
  var pw = ($("stPanel") && $("stPanel").classList.contains("on")) ? $("stPanel").getBoundingClientRect().width + 28 : 24;
  return { left: 84, right: pw, top: 64, bottom: 96 };      /* the chapter list is a narrow rail until the pointer is on it */
}
/* The whole world, drawn once, as large as the open space between the boxes allows; when it is taller than that space the far south is what is cut. */
function worldView(p) {
  var c = M().getContainer(), W = Math.max(200, c.clientWidth - p.left - p.right), H = Math.max(160, c.clientHeight - p.top - p.bottom);
  var size = Math.min(W * 0.98, H * 1.3), y = Math.min(0.5, H / 2 / size + 0.02);
  return { zoom: Math.log2(size / 512), center: [0, Math.atan(Math.sinh(Math.PI * (1 - 2 * y))) * 180 / Math.PI] };
}
var LOWZ = -2;
function camera(st) {
  var m = M(); if (!m) return;
  var p = pad(), w = worldView(p), all = !st || st.z < 1.45;
  var z = all ? w.zoom : Math.max(w.zoom, st.z + Math.log2(Math.min(1, Math.max(0.45, (m.getContainer().clientWidth - p.left - p.right) / 760))));
  LOWZ = Math.max(-2, w.zoom - 0.4);      /* zooming out stops a little past the whole world */
  try { m.easeTo({ center: all ? w.center : st.ll, zoom: z, padding: p, bearing: 0, pitch: 0, duration: 1400 }); } catch (e) {}
}
/* While the story plays the flat world is drawn once, with the page's stars around it. The library would otherwise zoom in until
   the map filled the window, so its limit on the camera is replaced by one that only keeps the centre on the map. */
function flatWorld(on) {
  var m = M(); if (!m) return;
  try {
    m.setRenderWorldCopies(false);
    m.setTransformConstrain(on ? function (c, z) {
      return { center: new window.maplibregl.LngLat(Math.max(-180, Math.min(180, c.lng)), Math.max(-84, Math.min(84, c.lat))), zoom: Math.max(LOWZ, Math.min(17, +z)) };
    } : null);
    if (m.getLayer("space")) m.setLayoutProperty("space", "visibility", on ? "none" : "visible");      /* the plain ground behind the tiles would hide the stars */
    var at = m.getContainer().querySelector(".maplibregl-ctrl-attrib"); if (at && on) { at.classList.remove("maplibregl-compact-show"); at.removeAttribute("open"); }
  } catch (e) { console.warn("[story] flat world", e); }
}

/* ---------------------------------------------------------------- glossary: a dotted underline, explained on hover */
var GKEYS = Object.keys(GLOSS).sort(function (a, b) { return b.length - a.length; });
function glossify(root) {
  if (!root || !document.createTreeWalker) return;
  var used = {}, walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null), nodes = [], n;
  while ((n = walker.nextNode())) { if (n.parentNode && n.parentNode.closest && !n.parentNode.closest("a,.gl,h2,h3,h4,button,.st-chip,.st-src,.st-meta,.st-in-rd,.st-row,.st-leg")) nodes.push(n); }
  nodes.forEach(function (tn) {
    var txt = tn.nodeValue, hit = null;
    for (var i = 0; i < GKEYS.length && !hit; i++) {
      var k = GKEYS[i]; if (used[k.toLowerCase()]) continue;
      var m = new RegExp("(^|[^A-Za-z])(" + k.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")(?![A-Za-z])").exec(txt);
      if (m) hit = { k: k, at: m.index + m[1].length, len: m[2].length };
    }
    if (!hit) return;
    used[hit.k.toLowerCase()] = 1;
    var span = document.createElement("span"); span.className = "gl"; span.setAttribute("data-g", hit.k); span.textContent = txt.substr(hit.at, hit.len);
    var after = tn.splitText(hit.at); after.nodeValue = after.nodeValue.slice(hit.len);
    tn.parentNode.insertBefore(span, after);
  });
}
function placeTip(tip, x, y, below) {
  tip.style.display = "block";
  tip.style.left = Math.max(8, Math.min(x, window.innerWidth - tip.offsetWidth - 8)) + "px";
  tip.style.top = (y > tip.offsetHeight + 14 ? y - tip.offsetHeight - 8 : below + 8) + "px";
}

/* ---------------------------------------------------------------- playing the story */
function words(h) { return strip(h).split(" ").length; }
function stepMs(txt) { return Math.max(9000, words(txt) / 3.2 * 1000) / ST.speed; }
function clearTimer() { if (ST.timer) { clearTimeout(ST.timer); ST.timer = null; } }
function schedule(txt) { clearTimer(); if (!ST.playing || RD.on) return; ST.timer = setTimeout(next, stepMs(txt)); }   /* with the voice on, the voice moves the story on */
function blank() { return { add: null, pins: [], arcs: [], hl: [], rows: [] }; }
function startStory(fi) {
  var g = G(); if (!g || !window.maplibregl) return;
  closePop(); closeReader();
  try { INFO.hidden = true; } catch (e) {}
  ST.wasFlat = !g.on; if (ST.wasFlat) { try { setGlobe(true); } catch (e) {} }
  if (!M()) { setTimeout(function () { startStory(fi); }, 400); return; }       /* the globe is still loading its style */
  if (!READY && !setup()) { setTimeout(function () { startStory(fi); }, 400); return; }
  ST.on = true; document.body.classList.add("story");
  var b = $("playStory"); if (b) b.querySelector(".ps-l").textContent = "Close the story";
  saveMap();
  var m = M(); setProj("mercator");                     /* flat, so that a slide about the whole world shows the whole world */
  try { ST.minZ = m.getMinZoom(); m.setMinZoom(-2); } catch (e) {}
  flatWorld(true);
  try { m.resize(); } catch (e) {}
  ST.playing = true; ST.panelShut = false; updPlay();
  buildChapters();
  goChapter(fi || 0);
}
function exitStory() {
  clearTimer(); clearInterval(LEGT); rdStop(); ST.on = false; ST.playing = false; closePop();
  document.body.classList.remove("story");
  var b = $("playStory"); if (b) b.querySelector(".ps-l").textContent = "Play the story";
  $("stIntro").classList.remove("open"); $("stPanel").classList.remove("on"); $("stTab").classList.remove("on"); $("stChap").classList.remove("open");
  ART = blank();
  repaint();
  var m = M();
  if (m) {
    flatWorld(false); setProj("globe");
    try { if (ST.minZ != null) m.setMinZoom(ST.minZ); m.jumpTo({ center: [10, 22], zoom: 1.7, bearing: 0, pitch: 0, padding: { left: 0, right: 0, top: 0, bottom: 0 } }); G().lastPad = 0; } catch (e) {}
  }
  restoreMap();
  if (ST.wasFlat) { try { setGlobe(false); } catch (e) {} ST.wasFlat = false; }
  repaint();
}
function progHtml() { return FLOWS.map(function (g, i) { return '<i class="' + (i < ST.fi ? "done" : i === ST.fi ? "now" : "") + '" data-fi="' + i + '" title="Chapter ' + (i + 1) + ": " + esc(g.title) + '"></i>'; }).join(""); }
function goChapter(fi) {
  ST.fi = fi; ST.si = -1; ST.panelShut = false; closePop(); clearInterval(LEGT);
  var f = FLOWS[fi], prev = FLOWS[fi - 1];
  ART = blank();
  setRows([]); repaint();
  $("stPanel").classList.remove("on"); $("stTab").classList.remove("on");     /* during an introduction only the middle box shows */
  camera(null);
  $("stIntro").innerHTML =
    (prev && prev.rec ? '<div class="st-in-rec"><b>Recap.</b> ' + esc(prev.rec) + "</div>" : "") +
    '<div class="st-in-part">Part ' + (f.part + 1) + " &middot; " + esc(PARTS[f.part].t) + "</div>" +
    '<div class="st-in-n">Chapter ' + (fi + 1) + " of " + FLOWS.length + "</div><h2>" + esc(f.title) + "</h2>" +
    '<div class="st-in-sum">' + paras(f.sum) + "</div>" +
    ((f.src && f.src.length) ? '<div class="st-in-rd"><b>Further reading:</b> ' + f.src.map(function (x) { return '<a href="' + esc(x.u) + '" target="_blank" rel="noopener">' + esc(x.t) + "</a>"; }).join("; ") + "</div>" : "") +
    '<div class="st-in-go"><button type="button" data-st="begin">Begin the chapter &rarr;</button></div>';
  glossify($("stIntro"));
  $("stIntro").classList.add("open"); $("stIntro").scrollTop = 0;
  $("stProg").innerHTML = progHtml();
  $("stPos").textContent = "Part " + (f.part + 1) + " \u00b7 Chapter " + (fi + 1) + " of " + FLOWS.length + " \u00b7 Introduction";
  markChapters();
  if (RD.on) rdSpeakCurrent(); else schedule(f.sum);
}
function goStep(si) {
  var f = FLOWS[ST.fi], st = f.steps[si]; if (!st) return;
  ST.si = si; $("stIntro").classList.remove("open"); closePop();
  var add = null; if (st.add.length) { add = {}; st.add.forEach(function (i) { add[i] = 1; }); }
  ART = { add: add, pins: st.pins, arcs: st.arcs, hl: st.pl, rows: st.rows };
  setRows(st.rows);
  renderPanel();
  repaint(); camera(st); watchRows();
  markChapters();
  if (RD.on) rdSpeakCurrent(); else schedule(st.t);
}
function next() {
  var f = FLOWS[ST.fi];
  if (ST.si < f.steps.length - 1) return goStep(ST.si + 1);
  if (ST.fi < FLOWS.length - 1) return goChapter(ST.fi + 1);
  ST.playing = false; updPlay(); clearTimer();
}
function prev() {
  if (ST.si > 0) return goStep(ST.si - 1);
  if (ST.si === 0) return goChapter(ST.fi);
  if (ST.fi > 0) { goChapter(ST.fi - 1); goStep(FLOWS[ST.fi].steps.length - 1); }
}
function updPlay() { var b = $("stPlay"); if (b) { b.innerHTML = ST.playing ? "&#10074;&#10074;" : "&#9654;"; b.title = ST.playing ? "Pause" : "Play"; } }
function togglePlay() {
  ST.playing = !ST.playing; updPlay();
  if (ST.playing) { var f = FLOWS[ST.fi]; if (RD.on) rdSpeakCurrent(); else schedule(ST.si < 0 ? f.sum : f.steps[ST.si].t); }
  else { clearTimer(); if (RD.on) rdStop(); }
}

/* ---------------------------------------------------------------- the slide and the chapter list */
function srcHtml(list) { return '<div class="st-src">' + (list.length > 1 ? "Sources: " : "Source: ") + list.map(function (x) { return '<a href="' + esc(x.u) + '" target="_blank" rel="noopener" title="' + esc(host(x.u)) + '">' + esc(x.t) + "</a>"; }).join("; ") + "</div>"; }
function renderPanel() {
  var f = FLOWS[ST.fi], st = f.steps[ST.si]; if (!st) return;
  var orgs = st.pl.length ? '<div class="st-mh">Ringed on the map</div><div class="st-chips">' + st.pl.map(function (k) { var p = PBY[k]; return p ? '<a href="#" class="st-chip" data-org="' + k + '">' + esc(p.n) + "</a>" : ""; }).join("") + "</div>" : "";
  $("stPBody").innerHTML =
    '<div class="st-meta">Chapter ' + (ST.fi + 1) + " of " + FLOWS.length + " &middot; Slide " + (ST.si + 1) + " of " + f.steps.length + " &middot; " + esc(st.y) + " &middot; " + esc(st.p) + "</div>" +
    "<h2>" + esc(st.cap) + '</h2><div class="st-text">' + paras(st.t) + "</div>" +
    (st.m ? '<div class="st-note"><b>On the map.</b> ' + esc(st.m) + "</div>" : "") + '<div id="stRows">' + rowsHtml(st.rows) + "</div>" + orgs + srcHtml(st.src);
  glossify($("stPBody")); $("stPBody").scrollTop = 0;
  $("stPanel").classList.toggle("on", !ST.panelShut); $("stTab").classList.toggle("on", ST.panelShut);
  $("stProg").innerHTML = progHtml();
  $("stPos").textContent = "Part " + (f.part + 1) + " \u00b7 Chapter " + (ST.fi + 1) + " of " + FLOWS.length + " \u00b7 Slide " + (ST.si + 1) + " of " + f.steps.length;
}
function buildChapters() {
  var h = "", last = -1;
  FLOWS.forEach(function (f, i) {
    if (f.part !== last) { last = f.part; h += '<div class="st-ch-part"><span>Part ' + (f.part + 1) + " &middot; " + esc(PARTS[f.part].t) + "</span></div>"; }
    h += '<a href="#" class="st-ch" data-fi="' + i + '" title="Chapter ' + (i + 1) + ": " + esc(f.title) + '"><span class="n">' + (i + 1) + "</span><span><b>" + esc(f.title) + "</b><em>" + f.steps.length + " slides</em></span></a>";
  });
  $("stChList").innerHTML = h;
}
function markChapters() {
  var now = null;
  document.querySelectorAll("#stChList .st-ch").forEach(function (a) { var on = +a.getAttribute("data-fi") === ST.fi; a.classList.toggle("now", on); if (on) now = a; });
  if (now && now.scrollIntoView) { try { now.scrollIntoView({ block: "nearest" }); } catch (e) {} }
}

/* ---------------------------------------------------------------- organisations */
function closePop() { if (POP) { try { POP.remove(); } catch (e) {} POP = null; } var c = $("stOrg"); if (c) c.classList.remove("on"); }
function flowChips(ids) { return (ids || []).map(function (id) { var f = FBY[id]; return f ? '<a href="#" class="st-chip" data-flow="' + f.id + '">Chapter ' + (f.i + 1) + ": " + esc(f.title) + "</a>" : ""; }).join(""); }
function orgHtml(p) {
  var t = TYPE[p.t];
  return '<div class="st-org"><h4>' + esc(p.n) + '</h4><div class="k">' + esc(t ? t.label : "") + " &middot; " + esc(p.city) + ", " + esc(p.c) + (p.top ? " &middot; among the bodies with the most weight" : "") + "</div>" +
    "<div>" + esc(p.d) + "</div>" +
    (p.flows && p.flows.length ? '<div class="st-mh">In these chapters</div>' + flowChips(p.flows) : "") +
    (p.url ? '<div class="st-src"><a href="' + esc(p.url) + '" target="_blank" rel="noopener">' + esc(host(p.url)) + "</a></div>" : "") +
    '<div class="st-plc">Placed at ' + esc(p.seat || p.city) + ", to within a few kilometres.</div></div>";
}
function openOrg(k) {
  var p = PBY[k], m = M(), g = G(); if (!p) return;
  closePop();
  if (ST.on) { $("stOrgBody").innerHTML = orgHtml(p); $("stOrg").classList.add("on"); $("stOrgBody").scrollTop = 0; return; }   /* beside the slide, where the boxes cannot cover it */
  if (!m || !window.maplibregl || !g || !g.on) return;
  try { POP = new window.maplibregl.Popup({ closeButton: true, maxWidth: "360px", className: "st-pop", offset: 12 }).setLngLat([p.lng, p.lat]).setHTML(orgHtml(p)).addTo(m); } catch (e) {}
}
function orgAt(e) {
  var m = M(); if (!READY || !m || !e || !e.point) return null;
  try { var f = m.queryRenderedFeatures([[e.point.x - 6, e.point.y - 6], [e.point.x + 6, e.point.y + 6]], { layers: ["st-orgs"] })[0]; return f ? f.properties.k : null; } catch (x) { return null; }
}
/* The map asks the story first about each click on the globe. A click on one of the story's organisations opens
   its card; while the story plays every other click is kept too, so no box of the map opens under the slide. */
function claim(e) { var k = orgAt(e); if (k) { openOrg(k); return true; } return ST.on; }
function onMove(e) {
  var tip = $("stTip"); if (!tip) return;
  var k = orgAt(e), oe = e.originalEvent || {};
  if (k) { var o = PBY[k]; tip.innerHTML = "<b>" + esc(o.n) + "</b><br><span>" + esc((TYPE[o.t] || {}).label || "") + " \u00b7 click for a description</span>"; placeTip(tip, (oe.clientX || 0) + 12, (oe.clientY || 0) - 6, (oe.clientY || 0) + 10); }
  else tip.style.display = "none";
}

/* ---------------------------------------------------------------- reading aloud */
var RD = { on: false, gender: "female", tok: 0 };
var FEMALE = /female|samantha|victoria|karen|moira|tessa|fiona|serena|zira|susan|hazel|kate|libby|sonia|aria|jenny|emma|ava|allison|joanna|salli|kimberly|nicole|olivia|google us english/i;
var MALE = /\bmale|daniel|alex\b|fred|oliver|arthur|david|mark|george|guy|ryan|thomas|rishi|aaron|matthew|brian/i;
function pickVoice() {
  var vs = (window.speechSynthesis && speechSynthesis.getVoices()) || [], en = vs.filter(function (v) { return /^en/i.test(v.lang); });
  var want = RD.gender === "male" ? MALE : FEMALE, not = RD.gender === "male" ? FEMALE : MALE;
  return en.filter(function (v) { return want.test(v.name) && !(RD.gender === "male" && /female/i.test(v.name)); })[0] || en.filter(function (v) { return !not.test(v.name); })[0] || en[0] || vs[0] || null;
}
function rdStop() { RD.tok++; try { if (window.speechSynthesis) speechSynthesis.cancel(); } catch (e) {} }
function rdSay(text, done) {
  rdStop(); var tok = RD.tok, parts = strip(text).match(/[^.!?]+[.!?]+["')\]]*|\S[^.!?]*$/g) || [], v = pickVoice();
  (function go(i) {
    if (tok !== RD.tok) return;
    if (i >= parts.length) { if (done) done(); return; }
    var u = new SpeechSynthesisUtterance(parts[i].trim()); if (v) { u.voice = v; u.lang = v.lang; }
    u.rate = Math.min(1.6, 0.98 * (ST.speed > 1 ? 1.15 : 1));
    u.onend = function () { go(i + 1); }; u.onerror = function () { go(i + 1); };
    speechSynthesis.speak(u);
  })(0);
}
function rdSpeakCurrent() {
  if (!RD.on || !ST.on) return;
  var f = FLOWS[ST.fi], txt = ST.si < 0 ? (f.title + ". " + f.sum) : (f.steps[ST.si].cap + ". " + f.steps[ST.si].t);
  rdSay(txt, function () { if (ST.playing && RD.on) next(); });
}
function setRead(on) {
  RD.on = !!on && !!window.speechSynthesis && !!window.SpeechSynthesisUtterance;
  var b = $("rdBtn"); if (b) { b.classList.toggle("on", RD.on); b.textContent = RD.on ? "Stop reading" : "Read aloud"; }
  if (!RD.on) { rdStop(); if (ST.on && ST.playing) { var f = FLOWS[ST.fi]; schedule(ST.si < 0 ? f.sum : f.steps[ST.si].t); } return; }
  clearTimer(); if (ST.on) rdSpeakCurrent();
}

/* ---------------------------------------------------------------- the reader: about the story */
function openReader() { try { INFO.hidden = true; } catch (e) {} $("stRdBody").innerHTML = "<h2>About the Story</h2>" + S.about; $("stRead").classList.add("open"); $("stRdBody").scrollTop = 0; }
function closeReader() { var r = $("stRead"); if (r) r.classList.remove("open"); }

/* ---------------------------------------------------------------- the boxes */
function el(html) { var d = document.createElement("div"); d.innerHTML = html.trim(); return d.firstChild; }
function build() {
  if ($("stChap")) return;
  var b = document.body;
  b.appendChild(el('<div id="stChap" class="st-box" aria-label="Chapters of the story"><div class="st-hd"><button type="button" class="st-rail" data-st="chaps" title="Show or hide the list of chapters">&#9776;</button><span>' + esc(S.title) + ' &middot; chapters</span><a href="#" data-st="about">About the story</a></div><div class="st-scroll"><div id="stChList"></div></div></div>'));
  b.appendChild(el('<div id="stPanel" class="st-box" aria-live="polite"><div class="st-hd"><span>' + esc(S.title) + '</span><button type="button" class="st-x" data-st="shut" title="Hide the slide text">&times;</button></div><div id="stPBody"></div></div>'));
  b.appendChild(el('<button type="button" id="stTab" data-st="unshut" title="Show the slide text again">Show the slide text</button>'));
  b.appendChild(el('<div id="stBar" class="st-box">' +
    '<button type="button" data-st="chaps" class="st-chap-btn">Chapters</button>' +
    '<button type="button" data-st="prevch" title="Previous chapter">&laquo;</button><button type="button" data-st="prev" title="Back one slide">&lsaquo;</button>' +
    '<button type="button" data-st="play" id="stPlay" title="Pause">&#10074;&#10074;</button>' +
    '<button type="button" data-st="next" title="Forward one slide">&rsaquo;</button><button type="button" data-st="nextch" title="Next chapter">&raquo;</button>' +
    '<span id="stProg"></span><span id="stPos"></span>' +
    '<select id="stSpeed" title="Reading speed"><option value="0.75">Slower</option><option value="1" selected>Normal speed</option><option value="1.4">Faster</option></select>' +
    '<button type="button" id="rdBtn" title="Read the story aloud">Read aloud</button><button type="button" class="rd-g on" data-g="female" title="Female voice">Female</button><button type="button" class="rd-g" data-g="male" title="Male voice">Male</button>' +
    '<button type="button" data-st="exit" class="st-exit">Close the story</button></div>'));
  b.appendChild(el('<div id="stIntro" role="dialog" aria-label="Chapter introduction"></div>'));
  b.appendChild(el('<div id="stRead" role="dialog" aria-label="About the story"><div class="st-rd-card"><button type="button" class="st-x" data-st="closeread" title="Close">&times;</button><div id="stRdBody"></div></div></div>'));
  b.appendChild(el('<div id="stOrg" class="st-box"><div class="st-hd"><span>Named in the story</span><button type="button" class="st-x" data-st="closeorg" title="Close">&times;</button></div><div id="stOrgBody"></div></div>'));
  b.appendChild(el('<div id="glTip"></div>')); b.appendChild(el('<div id="stTip"></div>'));
}
/* the button in the panel's heading, the two rows under the map's layers, and a paragraph in About */
function mount() {
  var ab = $("aboutbtn");
  if (ab && !$("playStory")) ab.parentNode.insertBefore(el('<button type="button" id="playStory" title="Play the story of how the world\u2019s armed forces are organised, from the top down, here on this map"><span class="tri"></span><span class="ps-l">Play the story</span><span class="ps-s">' + esc(S.title) + "</span></button>"), ab);
  var gr = $("groups");
  if (gr && !$("stKey")) {
    var box = el('<div id="stKey"><h2>The story</h2><label class="row"><input type="checkbox" id="stOrgChk"><span class="t">Bodies named in the story (' + PLAYERS.length + ')</span></label>' +
      '<label class="row"><input type="checkbox" id="stTopChk"><span class="t">Only the bodies with the most weight (' + S.counts.top + ')</span></label>' +
      '<div class="d">Councils, courts, alliances, ministries, commands, arms makers and auditors from the story <i>' + esc(S.title) + "</i>, each at its seat. Click one for a short description.</div></div>");
    gr.parentNode.insertBefore(box, gr.nextSibling);
  }
  var about = $("about");
  if (about && about.children.length && !about.querySelector(".st-about")) about.appendChild(el('<div class="st-about"><p><b>The story.</b> <i>' + esc(S.title) + "</i> explains how the world\u2019s armed forces are organised, from the rules agreed by all states down to a squad of ten soldiers, in " + S.counts.chapters + " chapters and " + S.counts.slides + " slides played on this map. It is written for a reader new to the subject. <b>Play the story</b> is at the top of the panel. The chapters are listed on the left and the slide is on the right; the bar along the bottom plays or pauses, moves by one slide or one chapter, changes the speed, reads aloud and closes the story. The arrow keys move between slides, the space bar pauses and Escape closes. While it plays, the map\u2019s own layers are switched off, except where a slide shows one; they come back when the story is closed.</p>" +
    '<button type="button" data-st="playfrom">Play the story</button><button type="button" data-st="about">About the story and its sources</button></div>'));
  return !!($("playStory") && $("stKey") && about && about.querySelector(".st-about"));
}

/* ---------------------------------------------------------------- clicks, keys and changes anywhere in the page */
document.addEventListener("click", function (e) {
  var a = e.target && e.target.closest && e.target.closest("[data-flow],[data-org],[data-st],#stChList [data-fi],#stProg [data-fi],#playStory,#rdBtn,.rd-g");
  if (!a) { if (e.target && e.target.id === "stRead") closeReader(); return; }
  if (a.id === "playStory") { e.preventDefault(); return ST.on ? exitStory() : startStory(0); }
  if (a.id === "rdBtn") { e.preventDefault(); return setRead(!RD.on); }
  if (a.classList.contains("rd-g")) { e.preventDefault(); RD.gender = a.getAttribute("data-g"); document.querySelectorAll(".rd-g").forEach(function (x) { x.classList.toggle("on", x === a); }); if (RD.on) rdSpeakCurrent(); return; }
  e.preventDefault();
  if (a.getAttribute("data-flow")) { closeReader(); try { map.closePopup(); } catch (x) {} return startOrGo(FBY[a.getAttribute("data-flow")].i); }
  if (a.getAttribute("data-org")) return openOrg(a.getAttribute("data-org"));
  if (a.getAttribute("data-fi") != null) return startOrGo(+a.getAttribute("data-fi"));
  var c = a.getAttribute("data-st");
  if (c === "begin") return goStep(0);
  if (c === "next") return ST.si < 0 ? goStep(0) : next();
  if (c === "prev") return prev();
  if (c === "play") return togglePlay();
  if (c === "nextch") return ST.fi < FLOWS.length - 1 ? goChapter(ST.fi + 1) : null;
  if (c === "prevch") return goChapter(Math.max(0, ST.si >= 0 ? ST.fi : ST.fi - 1));
  if (c === "exit") return exitStory();
  if (c === "chaps") return $("stChap").classList.toggle("open");
  if (c === "shut") { ST.panelShut = true; $("stPanel").classList.remove("on"); $("stTab").classList.add("on"); return; }
  if (c === "unshut") { ST.panelShut = false; $("stTab").classList.remove("on"); if (ST.si >= 0) $("stPanel").classList.add("on"); return; }
  if (c === "about") return openReader();
  if (c === "closeread") return closeReader();
  if (c === "closeorg") return closePop();
  if (c === "playfrom") return startStory(0);
}, false);
function startOrGo(fi) { if (!ST.on) return startStory(fi); $("stChap").classList.remove("open"); goChapter(fi); }
document.addEventListener("keydown", function (e) {
  if (e.key === "Escape" && $("stRead") && $("stRead").classList.contains("open")) { closeReader(); return; }
  if (!ST.on) return; var t = e.target; if (t && /INPUT|TEXTAREA|SELECT/.test(t.tagName)) return;
  if (e.key === "ArrowRight") { e.preventDefault(); if (ST.si < 0) goStep(0); else next(); }
  else if (e.key === "ArrowLeft") { e.preventDefault(); prev(); }
  else if (e.key === " ") { e.preventDefault(); togglePlay(); }
  else if (e.key === "Escape") exitStory();
});
document.addEventListener("change", function (e) {
  var t = e.target; if (!t) return;
  if (t.id === "stSpeed") { ST.speed = +t.value; if (ST.playing && !RD.on) { var f = FLOWS[ST.fi]; schedule(ST.si < 0 ? f.sum : f.steps[ST.si].t); } }
  if (t.id === "stOrgChk") { ORG_ON = t.checked; if (!ORG_ON) { ORG_TOP_ONLY = false; if ($("stTopChk")) $("stTopChk").checked = false; closePop(); } if (!READY) setup(); repaint(); }
  if (t.id === "stTopChk") { ORG_TOP_ONLY = t.checked; if (ORG_TOP_ONLY) { ORG_ON = true; if ($("stOrgChk")) $("stOrgChk").checked = true; } if (!READY) setup(); repaint(); }
});
document.addEventListener("mouseover", function (e) {
  var g = e.target && e.target.closest && e.target.closest(".gl"), tip = $("glTip"); if (!tip) return;
  if (!g) { tip.style.display = "none"; return; }
  var k = g.getAttribute("data-g"); tip.innerHTML = "<b>" + esc(k) + "</b><br>" + esc(GLOSS[k] || "");
  var r = g.getBoundingClientRect(); placeTip(tip, r.left, r.top, r.bottom);
});
var vs = $("viewsw"); if (vs) vs.addEventListener("click", function () { setTimeout(repaint, 80); });    /* globe or flat: the organisations follow */
if (window.speechSynthesis) { try { speechSynthesis.onvoiceschanged = function () {}; } catch (e) {} }

/* ---------------------------------------------------------------- start */
try { build(); } catch (e) { console.warn("[story] boxes", e); }
(function wait(n) {
  var ok = false; try { ok = mount(); } catch (e) {}
  try { if (!READY) setup(); } catch (e) {}
  if ((!ok || !READY) && n < 240) setTimeout(function () { wait(n + 1); }, 500);
})(0);
window.STORYX = { start: startStory, exit: exitStory, go: startOrGo, step: function (i) { if (ST.on) goStep(i); }, next: next, prev: prev, state: ST, openOrg: openOrg, about: openReader, claim: claim, ready: function () { return READY; } };
})();
