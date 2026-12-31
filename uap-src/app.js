"use strict";
const D = window.UAP, $ = (s) => document.querySelector(s), $$ = (s) => [...document.querySelectorAll(s)];
const esc = (s) => String(s == null ? "" : s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const nf = (n) => Number(n).toLocaleString("en"), NOW = new Date().getFullYear(), START = D.start;
const FAM = { gov: "gov", old: "gov", sec: "gov", mil: "gov", vol: "civ", sci: "civ", biz: "biz", per: "biz" };
const COL = { gov: "#4a8fd0", civ: "#c9861f", biz: "#b0578d" };
const KN = Object.fromEntries(D.kinds.map((k) => [k[0], k[1]])), RN = Object.fromEntries(D.roles.map((r) => [r[0], r[1]]));
const E = D.e, BY = Object.fromEntries(E.map((x) => [x.k, x]));
const shape = (x) => x.t === "sec" ? "hidden" : x.t === "old" || x.z ? "closed" : "open";
const age = (x) => x.a == null ? null : (x.z == null ? NOW : x.z) - x.a;
const yrs = (n) => n < 1 ? "under 1 year" : n + (n === 1 ? " year" : " years");
const span = (x) => x.a == null ? "Dates not found" : x.a + (x.z == null ? " to now" : x.z === x.a ? "" : " to " + x.z);
const S = { off: {}, role: null, ufo: true, pre: true, size: false, sel: null };
const sw = (t) => '<span class="sw ' + shape({ t: t }) + '" style="--c:' + COL[FAM[t]] + '"></span>';

/* ---------- map ---------- */
const PAL = { atlas: ["#7d3030", "#2a2a26", "#f3ead2"], satellite: ["#f0c0b8", "#f5efdc", "#0a120c"], night: ["#9fe0ec", "#f0e2b8", "#06101c"], hell: ["#f6dcd6", "#ffd98a", "#14080a"], outlines: ["#d49c9c", "#f0e2b8", "#0c1012"] };
let P = PAL.atlas, map, ready = false;
const UFO_AT = "https://welcometoyourgalaxy.github.io/culprits-tiles-more/", UFN = ["coalesce", ["get", "n"], 1];
const UFO = [["u0", "ufo_sightings", 0, 2], ["u2", "ufo_sightings_z2", 2, 4], ["u4", "ufo_sightings_z4", 4, 6], ["u6", "ufo_sightings_z6", 6, 24]];
const FC = (f) => ({ type: "FeatureCollection", features: f }), pt = (a, b, p) => ({ type: "Feature", properties: p, geometry: { type: "Point", coordinates: [a, b] } });
// entries close together are fanned out in a small fixed spiral
const POS = {}, near = [];
E.forEach((x) => { let g = near.find((n) => Math.hypot(n.lat - x.lat, (n.lng - x.lng) * Math.cos(x.lat * Math.PI / 180)) < 0.35); if (!g) near.push(g = { lat: x.lat, lng: x.lng, n: 0 });
  const i = g.n++, r = i ? 0.09 * Math.sqrt(i) : 0, th = i * 2.39996; POS[x.k] = [g.lng + r * Math.cos(th) / Math.cos(g.lat * Math.PI / 180), g.lat + r * Math.sin(th)]; });
const shown = (x) => S.role ? x.role.includes(S.role) : !S.off[x.t];
const rad = (x) => S.size ? (x.ppl ? 4 + 2.6 * Math.log10(x.ppl + 1) * 1.6 : 3.2) : 6;
function feats() { return FC(E.filter(shown).map((x) => pt(POS[x.k][0], POS[x.k][1], { k: x.k, n: x.n, c: COL[FAM[x.t]], s: shape(x), r: rad(x), sel: x.k === S.sel ? 1 : 0 }))); }
function icon() { const s = 40, c = document.createElement("canvas"); c.width = c.height = s; const g = c.getContext("2d"); g.fillStyle = "#fff"; g.beginPath(); g.moveTo(20, 3); g.lineTo(37, 20); g.lineTo(20, 37); g.lineTo(3, 20); g.fill(); return g.getImageData(0, 0, s, s); }
const BM = CulpritsBasemaps.create("map", { initial: "atlas", projection: "globe", plate: window.PLATE_IMG, center: [-62, 30], zoom: innerWidth > 820 ? 2 : 1, onApply: (k) => { P = PAL[k] || PAL.night; if (ready) paint(); }, onReady: init });
map = window.uapMap = BM.maplibre;
map.addControl(new maplibregl.NavigationControl({ showCompass: false }), "bottom-right");
const Z = (a, b, c, d) => ["interpolate", ["linear"], ["zoom"], 0, a, 3, b, 6, c, 10, d];
function init() {
  try { const pr = new pmtiles.Protocol(); maplibregl.addProtocol("pmtiles", pr.tile);
    UFO.forEach(([id, f, z0, z1]) => { map.addSource(id, { type: "vector", url: "pmtiles://" + UFO_AT + "tiles/" + f + ".pmtiles", attribution: 'Sightings: <a href="https://ufosint.com/" target="_blank" rel="noopener">UFOSINT</a>' });
      const l = ["log10", UFN]; map.addLayer({ id: id, type: "circle", source: id, "source-layer": "ufo_sightings", minzoom: z0, maxzoom: z1, paint: { "circle-radius": Z(["+", .7, ["*", .5, l]], ["+", 1, ["*", .8, l]], ["+", 1.6, ["*", 1.2, l]], ["+", 2.8, ["*", 1.8, l]]), "circle-color": P[0], "circle-opacity": Z(.5, .5, .65, .8), "circle-pitch-alignment": "map" } }); });
  } catch (e) { console.warn("sightings unavailable", e); }
  map.addSource("pre", { type: "geojson", data: FC(D.pre.map((p, i) => pt(p[0], p[1], { i: i }))) });
  map.addLayer({ id: "pre", type: "circle", source: "pre", paint: { "circle-radius": Z(2.6, 3.4, 4.6, 6), "circle-color": P[1], "circle-stroke-color": P[2], "circle-stroke-width": 1.2 } });
  map.addImage("dia", icon(), { sdf: true });
  map.addSource("e", { type: "geojson", data: feats() });
  const is = (s) => ["==", ["get", "s"], s];
  map.addLayer({ id: "e-hit", type: "circle", source: "e", paint: { "circle-radius": 13, "circle-opacity": .001 } });
  map.addLayer({ id: "e-sel", type: "circle", source: "e", filter: ["==", ["get", "sel"], 1], paint: { "circle-radius": 14, "circle-color": "rgba(255,255,255,.25)", "circle-stroke-color": "#fff", "circle-stroke-width": 2.5 } });
  map.addLayer({ id: "e-open", type: "circle", source: "e", filter: is("open"), paint: { "circle-radius": ["get", "r"], "circle-color": ["get", "c"], "circle-stroke-color": "#fff", "circle-stroke-width": 1.5 } });
  map.addLayer({ id: "e-ring", type: "circle", source: "e", filter: is("closed"), paint: { "circle-radius": ["get", "r"], "circle-color": "rgba(255,255,255,.9)", "circle-stroke-color": ["get", "c"], "circle-stroke-width": 3 } });
  map.addLayer({ id: "e-dia", type: "symbol", source: "e", filter: is("hidden"), layout: { "icon-image": "dia", "icon-size": .52, "icon-allow-overlap": true, "icon-ignore-placement": true }, paint: { "icon-color": ["get", "c"], "icon-halo-color": "#fff", "icon-halo-width": 1.5 } });
  map.addLayer({ id: "e-lab", type: "symbol", source: "e", minzoom: 5, layout: { "text-field": ["get", "n"], "text-font": ["Jost-Regular"], "text-size": 11.5, "text-offset": [0, 1.1], "text-anchor": "top", "text-max-width": 11, "text-optional": true }, paint: { "text-color": "#fff", "text-halo-color": "#0c1012", "text-halo-width": 1.5 } });
  ready = true; paint();
}
function paint() {
  UFO.forEach((u) => { if (map.getLayer(u[0])) { map.setPaintProperty(u[0], "circle-color", P[0]); map.setLayoutProperty(u[0], "visibility", S.ufo ? "visible" : "none"); map.moveLayer(u[0]); } });
  map.setPaintProperty("pre", "circle-color", P[1]); map.setPaintProperty("pre", "circle-stroke-color", P[2]); map.setLayoutProperty("pre", "visibility", S.pre ? "visible" : "none");
  ["pre", "e-hit", "e-sel", "e-open", "e-ring", "e-dia", "e-lab"].forEach((id) => map.moveLayer(id)); draw();
}
const draw = () => { if (ready) map.getSource("e").setData(feats()); };

/* ---------- hover and click ---------- */
const tip = $("#tip");
function showTip(h, x, y) { tip.innerHTML = h; tip.style.display = "block"; const r = tip.getBoundingClientRect(); tip.style.left = Math.min(x + 14, innerWidth - r.width - 8) + "px"; tip.style.top = Math.min(y + 14, innerHeight - r.height - 8) + "px"; }
const hideTip = () => { tip.style.display = "none"; };
const LAY = () => ["e-hit", "pre", ...UFO.map((u) => u[0])].filter((l) => map.getLayer(l));
const pick = (p) => map.queryRenderedFeatures([[p.x - 3, p.y - 3], [p.x + 3, p.y + 3]], { layers: LAY() });
const yearOf = (y) => y < 0 ? "about " + nf(-y) + " BCE" : "year " + y;
const isU = (f) => UFO.some((u) => u[0] === f.layer.id);
const uniq = (a) => [...new Set(a)];
function sum(fs) { let n = 0; const ids = [], seen = new Set(); fs.filter(isU).forEach((f) => { const p = f.properties, k = p.y + "|" + (p.ids || f.geometry.coordinates.map((c) => c.toFixed(2)).join()); if (seen.has(k)) return; seen.add(k); n += +p.n || 1; if (p.ids) ids.push(...String(p.ids).split(",").filter(Boolean)); }); return { n: n, ids: uniq(ids) }; }
map.on("mousemove", (e) => { if (!ready) return; const f = pick(e.point); map.getCanvas().style.cursor = f.length ? "pointer" : ""; if (!f.length) return hideTip();
  const g = f.filter((x) => x.layer.id === "e-hit"), p = f.filter((x) => x.layer.id === "pre"); let h;
  if (g.length) { const ks = uniq(g.map((x) => x.properties.k)); h = ks.slice(0, 5).map((k) => esc(BY[k].n)).join("<br>") + (ks.length > 5 ? '<br><span class="mute">and ' + (ks.length - 5) + " more</span>" : "") + '<br><span class="mute">' + (ks.length > 1 ? "Click to choose" : esc(KN[BY[ks[0]].t]) + " · " + span(BY[ks[0]])) + "</span>"; }
  else if (p.length) { const q = D.pre[p[0].properties.i]; h = esc(q[3]) + '<br><span class="mute">Account from ' + yearOf(q[2]) + "</span>"; }
  else { const u = sum(f); h = nf(u.n) + (u.n === 1 ? " sighting report" : " sighting reports") + '<br><span class="mute">' + (u.ids.length ? "Click to read" : "Zoom in to separate them") + "</span>"; }
  showTip(h, e.originalEvent.clientX, e.originalEvent.clientY); });
map.on("mouseout", hideTip);
map.on("click", (e) => { if (!ready) return; hideTip(); const f = pick(e.point); if (!f.length) return;
  const ks = uniq(f.filter((x) => x.layer.id === "e-hit").map((x) => x.properties.k)), p = f.find((x) => x.layer.id === "pre");
  if (ks.length === 1) return open(ks[0]);
  if (ks.length) return det('<div class="kick">' + ks.length + " at this spot</div><h2>" + esc(BY[ks[0]].city) + "</h2>" + rows(ks.map((k) => BY[k])));
  if (p) return openPre(p.properties.i);
  const u = sum(f); if (u.ids.length) openUfo(u.ids, 0); else map.easeTo({ center: e.lngLat, zoom: map.getZoom() + 2 }); });

/* ---------- details ---------- */
function det(h) { const d = $("#det"); d.innerHTML = '<button class="x" type="button" aria-label="Close">×</button>' + h; d.classList.add("open"); d.scrollTop = 0; d.querySelector(".x").onclick = closeDet; bind(d); }
function closeDet() { $("#det").classList.remove("open"); S.sel = null; draw(); }
function bind(r) { r.querySelectorAll("[data-k]").forEach((b) => b.onclick = () => { $("#wide").classList.remove("open"); open(b.dataset.k, true); }); }
const rows = (a) => a.map((x) => '<button class="fc" type="button" data-k="' + x.k + '">' + swx(x) + "<span>" + esc(x.n) + '</span><span class="n">' + (x.a || "") + "</span></button>").join("");
const swx = (x) => '<span class="sw ' + shape(x) + '" style="--c:' + COL[FAM[x.t]] + '"></span>';
const links = (a) => '<div class="links">' + a.map((l) => '<a href="' + esc(l[1]) + '" target="_blank" rel="noopener">' + esc(l[0]) + "</a>").join("") + "</div>";
function ageBars(x) { const g = NOW - START, a = age(x), m = Math.max(g, a || 0); if (a == null || x.t === "per") return "";
  const b = (l, v, c) => '<div class="r"><span>' + l + '</span><i style="--c:' + c + ";width:" + Math.max(1.5, v / m * 100) + '%"></i><span>' + yrs(v) + "</span></div>";
  return '<div class="age">' + b(x.z == null ? "Age" : "Ran for", a, COL[FAM[x.t]]) + b("Government research", g, "#8d968b") + '<div class="mute">' + (x.a < START ? "It existed " + yrs(START - x.a) + " before the first government study found, in " + START + "." : x.a === START ? "It began in the same year as the first government study found." : "It began " + yrs(x.a - START) + " after the first government study found, in " + START + ".") + (x.z == null ? "" : NOW - x.z < 1 ? "" : " It ended " + yrs(NOW - x.z) + " ago.") + "</div></div>"; }
function open(k, fly) { const x = BY[k]; S.sel = k; if (!shown(x)) { S.role = null; S.off[x.t] = false; panel(); } draw();
  det('<div class="kick">' + esc(KN[x.t]) + "</div><h2>" + esc(x.n) + '</h2><div class="sub">' + esc(x.city === x.c ? x.c : x.city + ", " + x.c) + (x.t === "per" ? "" : " · " + span(x)) + '</div><div>' + esc(x.d) + "</div>" + ageBars(x) +
    x.role.map((r) => '<div class="why"><b>' + esc(RN[r]) + "</b>" + esc(x.why[r]) + "</div>").join("") +
    "<dl>" + (x.t === "per" ? "" : "<dt>People</dt><dd>" + esc(x.pt) + "</dd>") + (x.cases ? "<dt>Scale</dt><dd>" + esc(x.cases) + "</dd>" : "") + "<dt>Money</dt><dd>" + esc(x.money) + "</dd></dl>" +
    (x.t === "per" ? "" : '<div class="sec">Released files</div>' + (x.files.length ? links(x.files) : '<div class="note">No page of released files was found.</div>')) +
    '<div class="sec">Sources</div>' + links(x.src.concat(x.site ? [["Website", x.site]] : [])) + (x.pn ? '<div class="note">' + esc(x.pn) + "</div>" : ""));
  if (fly) map.flyTo({ center: POS[k], zoom: Math.max(map.getZoom(), 5.5), duration: 1100 }); }
const ALT = ["", "very unlikely", "unlikely", "possible", "likely", "very likely"], TRU = ["", "highly dubious", "questionable", "uncertain", "credible", "well documented"];
function openPre(i) { const p = D.pre[i]; S.sel = null; draw(); det('<div class="kick">Account from before 1900</div><h2>' + esc(p[3]) + '</h2><div class="sub">' + yearOf(p[2]) + " · " + (p[8] ? "first-hand account" : "later retelling") + "</div><div>" + esc(p[4]) + '</div><div class="sec">Possible ordinary explanation</div><div>' + esc(p[5]) + '</div><div class="note">Rated ' + ALT[p[6]] + ". Source rated " + TRU[p[7]] + '.</div><div class="sec">Sources</div>' + links(p[9].map((u) => [u.replace(/^https?:\/\/(www\.)?/, "").split("/")[0], u]))); }
const PC = {};
function piece(id) { let x = 0x811C9DC5; for (const c of new TextEncoder().encode(String(id))) x = Math.imul(x ^ c, 0x01000193) >>> 0; const h = (x % 256).toString(16).padStart(2, "0");
  if (!PC[h]) PC[h] = fetch(UFO_AT + "ufosint/pieces/" + h + ".json.gz").then((r) => { if (!r.ok) throw new Error(r.status); return new Response(r.body.pipeThrough(new DecompressionStream("gzip"))).json(); }).catch((e) => { delete PC[h]; throw e; });
  return PC[h].then((o) => (o[id] || {}).properties); }
let UT = 0;
function openUfo(ids, from) { const t = ++UT, end = Math.min(ids.length, from + 5), head = '<div class="kick">Sighting reports, UFOSINT</div><h2>' + nf(ids.length) + (ids.length === 1 ? " report" : " reports") + " at this spot</h2>"; S.sel = null; draw(); det(head + '<div class="note">Reading the records.</div>');
  Promise.all(ids.slice(from, end).map((i) => piece(i).catch(() => null))).then((rs) => { if (t !== UT || !$("#det").classList.contains("open")) return; const ok = rs.filter(Boolean);
    det(head + (ok.length ? '<div class="note">Unverified. The same event can be listed more than once.</div>' : "<div>The records could not be read just now.</div>") + ok.map((r) => '<div class="sec">' + esc(String(r.date_event || r.date_event_raw || "No date").replace("T", ", ")) + "</div><div>" + esc(r.location_raw_text || r.location_city || "Place not named") + "<br>" + [["Shape", r.standardized_shape || r.shape], ["Colour", r.color], ["Duration", r.duration_seconds ? (r.duration_seconds >= 120 ? Math.round(r.duration_seconds / 60) + " minutes" : r.duration_seconds + " seconds") : ""], ["Listed by", [r.source_database, r.upstream_source].filter(Boolean).join(", from ")]].filter((q) => q[1]).map((q) => '<span class="mute">' + q[0] + ":</span> " + esc(q[1])).join("<br>") + "</div>").join("") +
      (ids.length > 5 ? '<p class="btns">' + (from ? '<button class="btn" id="pv" type="button">Previous</button>' : "") + (end < ids.length ? '<button class="btn" id="nx" type="button">Next</button>' : "") + '</p><div class="note">' + (from + 1) + " to " + end + " of " + nf(ids.length) + "</div>" : ""));
    if ($("#pv")) $("#pv").onclick = () => openUfo(ids, Math.max(0, from - 5)); if ($("#nx")) $("#nx").onclick = () => openUfo(ids, end); }); }

/* ---------- left panel ---------- */
function panel() { const c = {}; E.forEach((x) => c[x.t] = (c[x.t] || 0) + 1); const s = D.stats;
  $("#body").innerHTML = '<div class="stats"><div><b>' + nf(s.entries) + "</b>sighting reports on record</div><div><b>" + (NOW - START) + " years</b>since the first government study found</div><div><b>" + s.open + " countries</b>with official work on reports now</div><div><b>40+ people</b>in the Pentagon's UFO office (2023)</div></div>" +
    '<div class="sec">Find</div><input id="q" type="search" placeholder="Name, country or city" aria-label="Find an entry"><div id="hits"></div>' +
    '<div class="sec">Sightings</div><label class="chk"><input type="checkbox" id="cU"' + (S.ufo ? " checked" : "") + '><span class="sw dot" style="--c:' + P[0] + '"></span>All reports with a position<span class="n">' + nf(s.mapped) + '</span></label><label class="chk"><input type="checkbox" id="cP"' + (S.pre ? " checked" : "") + '><span class="sw dot" style="--c:#cfc4a0"></span>Researched accounts before 1900<span class="n">' + D.pre.length + "</span></label>" +
    '<div class="sec">Infrastructure</div>' + D.kinds.map((k) => '<button class="fc' + (S.off[k[0]] || S.role ? " off" : "") + '" type="button" data-t="' + k[0] + '" title="' + esc(k[2]) + '" aria-pressed="' + !S.off[k[0]] + '">' + sw(k[0]) + esc(k[1]) + '<span class="n">' + c[k[0]] + "</span></button>").join("") +
    '<div class="note">Hollow circles have closed. Diamonds were secret.</div><label class="chk"><input type="checkbox" id="cS"' + (S.size ? " checked" : "") + ">Size circles by number of people</label>" +
    '<div class="sec">Who is behind it</div>' + D.roles.map((r) => '<button class="btn' + (S.role === r[0] ? " on" : "") + '" style="margin:0 4px 5px 0" type="button" data-r="' + r[0] + '">' + esc(r[1]) + " " + E.filter((x) => x.role.includes(r[0])).length + "</button>").join("");
  $("#cU").onchange = (e) => { S.ufo = e.target.checked; paint(); }; $("#cP").onchange = (e) => { S.pre = e.target.checked; paint(); }; $("#cS").onchange = (e) => { S.size = e.target.checked; draw(); };
  $$("#body [data-t]").forEach((b) => b.onclick = () => { if (S.role) S.role = null; else S.off[b.dataset.t] = !S.off[b.dataset.t]; panel(); draw(); });
  $$("#body [data-r]").forEach((b) => b.onclick = () => { const r = b.dataset.r; S.role = S.role === r ? null : r; panel(); draw(); if (S.role) roleList(r); else closeDet(); });
  $("#q").oninput = (e) => { const v = e.target.value.trim().toLowerCase(); $("#hits").innerHTML = v.length < 2 ? "" : E.filter((x) => (x.n + " " + x.c + " " + x.city).toLowerCase().includes(v)).slice(0, 12).map((x) => '<button type="button" data-k="' + x.k + '">' + esc(x.n) + ' <span class="mute">' + esc(x.c) + "</span></button>").join("") || '<div class="note">Nothing found.</div>'; bind($("#hits")); }; }
function roleList(r) { const d = D.roles.find((x) => x[0] === r); det('<div class="kick">Who is behind it</div><h2>' + esc(d[1]) + '</h2><div class="note">' + esc(d[2]) + " The list is grouped by kind and is not a ranking.</div>" + ["mil", "per", "biz", "vol", "sci", "gov", "old", "sec"].flatMap((t) => E.filter((x) => x.t === t && x.role.includes(r))).map((x) => '<div class="why"><button class="btn" type="button" data-k="' + x.k + '" style="margin-bottom:3px">' + esc(x.n) + "</button><br>" + esc(x.why[r]) + "</div>").join("")); }

/* ---------- full views ---------- */
const money = (v) => v >= 1e9 ? "$" + (v / 1e9).toFixed(1) + " billion" : v >= 1e6 ? "$" + (v / 1e6).toFixed(1).replace(/\.0$/, "") + " million" : "$" + nf(v);
const KC = { uap: COL.gov, biz: COL.biz, cmp: "#8d968b" };
function wide(k) { const w = $("#wide"); w.innerHTML = '<button class="x" type="button" aria-label="Close">×</button>' + VIEW[k](); w.classList.add("open"); w.scrollTop = 0; w.querySelector(".x").onclick = () => w.classList.remove("open"); bind(w);
  w.querySelectorAll("[data-tip]").forEach((r) => { r.onmousemove = (e) => showTip(r.dataset.tip, e.clientX, e.clientY); r.onmouseleave = hideTip; });
  w.querySelectorAll("[data-s]").forEach((b) => b.onclick = () => { SORT = [b.dataset.s, SORT[0] === b.dataset.s ? -SORT[1] : (b.dataset.s === "n" || b.dataset.s === "t" || b.dataset.s === "c" ? 1 : -1)]; wide("table"); }); }
let SORT = ["t", 1];
const dots = (a, lo, hi, fmt) => { const L = (v) => (Math.log10(v) - lo) / (hi - lo) * 78; return '<div class="plot">' + a.map((m) => '<div class="r" data-tip="' + esc(m.l + ": " + fmt(m.v) + ". " + (m.d || "")) + '"><a href="' + esc(m.u) + '" target="_blank" rel="noopener">' + esc(m.l) + '</a><div class="t" style="--g:' + 78 / (hi - lo) + '%"><span class="d" style="--c:' + KC[m.k] + ";left:" + L(m.v) + '%"></span><span class="v" style="left:' + L(m.v) + '%">' + fmt(m.v) + "</span></div></div>").join("") + "</div>"; };
const VIEW = {
  table() { const val = (x) => SORT[0] === "age" ? age(x) : SORT[0] === "t" ? D.kinds.findIndex((k) => k[0] === x.t) : x[SORT[0]]; const a = E.filter((x) => x.t !== "per").sort((p, q) => { const u = val(p), v = val(q); if (u == null) return 1; if (v == null) return -1; return (typeof u === "string" ? u.localeCompare(v) : u - v) * SORT[1]; });
    const h = (k, l) => '<th><button type="button" data-s="' + k + '">' + l + (SORT[0] === k ? (SORT[1] > 0 ? " ↑" : " ↓") : "") + "</button></th>";
    return '<h2>Every organisation and programme</h2><p class="note">Click a heading to sort. Government research is ' + (NOW - START) + ' years old, counted from ' + START + '. For closed bodies, age is how long they ran.</p><div class="tw"><table><tr>' + h("n", "Name") + h("t", "Kind") + h("c", "Country") + h("a", "Years") + h("age", "Age") + h("ppl", "People") + "<th>Money</th><th>Released files</th></tr>" +
      a.map((x) => '<tr><td><button type="button" data-k="' + x.k + '">' + esc(x.n) + "</button></td><td>" + esc(KN[x.t]) + "</td><td>" + esc(x.c) + '</td><td class="num">' + span(x) + '</td><td class="num">' + (age(x) == null ? "" : age(x) < 1 ? "under 1" : age(x)) + "</td><td>" + esc(x.pt) + "</td><td>" + esc(x.money) + "</td><td>" + x.files.map((f) => '<a href="' + esc(f[1]) + '" target="_blank" rel="noopener">' + esc(f[0]) + "</a>").join("<br>") + "</td></tr>").join("") + "</table></div>"; },
  ages() { const g = (t, ks) => { const a = E.filter((x) => ks.includes(x.t) && x.a != null).sort((p, q) => p.a - q.a), lo = 1945, w = NOW + 1 - lo; return "<h3>" + t + '</h3><div class="plot">' + a.map((x) => { const s = Math.max(lo, x.a), z = x.z == null ? NOW + 1 : x.z + 1; return '<div class="r" data-tip="' + esc(x.n + ": " + span(x) + ", " + yrs(age(x))) + '"><button type="button" class="fc" style="border:0;padding:0" data-k="' + x.k + '">' + esc(x.n) + '</button><div class="t" style="--g:' + 1000 / w + '%"><span class="b ' + (x.z == null ? "" : "closed") + '" style="--c:' + COL[FAM[x.t]] + ";left:" + (s - lo) / w * 100 + "%;width:" + (z - s) / w * 100 + '%"></span></div></div>'; }).join("") + '<div class="r"><span></span><div class="t" style="background:none">' + [1955, 1975, 1995, 2015].map((y) => '<span class="mute" style="position:absolute;transform:translateX(-50%);left:' + (y - lo) / w * 100 + '%">' + y + "</span>").join("") + "</div></div></div>"; };
    return "<h2>Ages, from " + START + ' to now</h2><p>The first government investigation found began in Sweden in 1946, and the United States followed at the end of 1947. Official work in the world is therefore ' + (NOW - START) + ' years old. Three American volunteer groups, MUFON, CUFOS and the National UFO Reporting Center, are older than every government office open today.</p><div class="leg"><span>Filled bars are still running.</span><span>Hollow bars have ended.</span><span>Each gridline is ten years, from 1945.</span></div>' + g("Government offices and programmes", ["gov", "old", "sec"]) + g("Volunteer and science groups", ["vol", "sci"]); },
  money() { const m = D.money.map((x) => ({ l: x[0], v: x[1], d: x[2], u: x[3], k: x[4] })), pp = D.people.map((x) => ({ l: x[0], v: x[1], u: x[2], k: x[3] }));
    return '<h2>Money and size</h2><p>Only one modern government UFO programme has a published price: 22 million dollars, spread over five years. The budget of the Pentagon\'s present office is classified, and no other government\'s UFO budget was found.</p><div class="facts"><div><b>14 minutes</b>of the 2026 United States defence bill would pay for that whole five-year programme</div><div><b>18 days</b>of spending on US military bands would pay for it</div><div><b>One quarter</b>of an F-35A fighter is what it cost in all</div><div><b>166 to 1</b>is the ratio of military band personnel in 2016 to the 40 staff the Pentagon\'s UFO office reported in 2023</div><div><b>4.5 times</b>its whole cost is the yearly revenue of Gaia, a streaming company that carries UFO series among other subjects</div></div>' +
      '<h3>Budgets compared</h3><div class="leg"><span><span class="sw" style="--c:' + KC.uap + '"></span>UFO work</span><span><span class="sw" style="--c:' + KC.biz + '"></span>Companies</span><span><span class="sw" style="--c:' + KC.cmp + '"></span>Rest of government</span></div><p class="note">Each gridline is ten times the one before it. The scale starts at 10,000 dollars. Years differ, and nothing is adjusted for inflation. Hover for what each figure covers.</p>' + dots(m, 4, 12, money) +
      '<h3>People compared</h3><p class="note">Each gridline is ten times the one before it, starting at one person.</p>' + dots(pp, 0, 4, nf) +
      '<h3>Defence money and the 2023 Disclosure Act</h3><p>The two House chairs named in reporting as opponents of the act both received defence industry donations. The reports do not show that donations affected what they did.</p><div class="tw"><table><tr><th>Who</th><th>Years</th><th>Donations</th></tr><tr><td>Mike Rogers</td><td class="num">2021 to 2022</td><td>$282,350 from miscellaneous defence donors. Lockheed Martin was the largest contributor, at $60,750.</td></tr><tr><td>Mike Rogers</td><td class="num">2023 to 2024</td><td>$121,200 from miscellaneous defence donors</td></tr><tr><td>Mike Turner</td><td class="num">2023 to 2024</td><td>$62,350 from miscellaneous defence donors and $46,300 from defence aerospace</td></tr></table></div><p class="note">OpenSecrets figures, as reported by <a href="' + BY.p_rogers.src[0][1] + '" target="_blank" rel="noopener">The Debrief</a>.</p>'; },
  method() { return $("#methodT").innerHTML; },
};
$$("[data-w]").forEach((b) => b.onclick = () => wide(b.dataset.w));
$("#fold").onclick = () => { const m = $("#key").classList.toggle("min"); $("#fold").textContent = m ? "+" : "−"; };
$("#bases").innerHTML = CulpritsBasemaps.list.map((b) => '<label><input type="radio" name="bm" value="' + b[0] + '"' + (b[0] === "atlas" ? " checked" : "") + ">" + esc(b[1]) + "</label>").join("") + '<label><input type="checkbox" id="flat">Flat map</label>';
$$("[name=bm]").forEach((r) => r.onchange = () => BM.set(r.value)); $("#flat").onchange = (e) => map.setProjection({ type: e.target.checked ? "mercator" : "globe" });
addEventListener("keydown", (e) => { if (e.key === "Escape") { if ($("#wide").classList.contains("open")) $("#wide").classList.remove("open"); else closeDet(); } });
if (innerWidth <= 820) { $("#key").classList.add("min"); $("#fold").textContent = "+"; }
panel();
