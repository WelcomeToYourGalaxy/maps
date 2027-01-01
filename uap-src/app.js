"use strict";
const D = window.UAP, $ = (s) => document.querySelector(s), $$ = (s) => [...document.querySelectorAll(s)];
const esc = (s) => String(s == null ? "" : s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const nf = (n) => Number(n).toLocaleString("en"), NOW = new Date().getFullYear(), START = D.start;
const FAM = { gov: "gov", old: "gov", sec: "gov", mil: "gov", vol: "civ", sci: "civ", biz: "biz", per: "biz" };
const COL = { gov: "#a9c9e6", civ: "#e3c98f", biz: "#dba3b4" };
/* One small drawn mark for each family: square for government, circle for volunteers and science, diamond for companies and people.
   Solid is running, outline is closed, outline with a centre was secret. The same drawing serves the map and the lists. */
const MARK = { gov: "M4.6 4.6h6.8v6.8h-6.8z", civ: "M8 4.1a3.9 3.9 0 1 0 0 7.8a3.9 3.9 0 1 0 0-7.8z", biz: "M8 3.1l4.9 4.9l-4.9 4.9l-4.9-4.9z" }, CORE = { gov: "M7 7h2v2h-2z" };
const mark = (f, s) => '<svg class="sw" viewBox="0 0 16 16" aria-hidden="true"><path d="' + MARK[f] + '" fill="' + (s === "open" ? COL[f] : "none") + '" stroke="' + COL[f] + '" stroke-width="1.1"/>' + (s === "hidden" ? '<path d="' + CORE.gov + '" fill="' + COL[f] + '"/>' : "") + "</svg>";
const KN = Object.fromEntries(D.kinds.map((k) => [k[0], k[1]])), RN = Object.fromEntries(D.roles.map((r) => [r[0], r[1]]));
const LN = Object.fromEntries(D.levels.map((l) => [l[0], l[1]])), E = D.e, BY = Object.fromEntries(E.map((x) => [x.k, x]));
const shape = (x) => x.t === "sec" ? "hidden" : x.t === "old" || x.z || x.u ? "closed" : "open";
const age = (x) => x.a == null || x.u ? null : (x.z == null ? NOW : x.z) - x.a;
const yrs = (n) => n < 1 ? "under 1 year" : n + (n === 1 ? " year" : " years");
const span = (x) => x.a == null ? (x.z ? "Ended " + x.z : "Dates not found") : x.u ? "From " + x.a + ", end not found" : x.a + (x.z == null ? " to now" : x.z === x.a ? "" : " to " + x.z);
const WAR = "#7fe0bf";
const S = { off: {}, role: null, ufo: "home", pre: true, war: true, now: true, size: false, lv: null, sel: null };
const sw = (t) => mark(FAM[t], shape({ t: t }));

/* ---------- map ---------- */
const PAL = { atlas: ["#ff6a52", "#f6ecd4", "#0a0e14"], satellite: ["#ff7a62", "#f6ecd4", "#0a0e14"], night: ["#ff7a62", "#f6ecd4", "#06101c"], hell: ["#f6dcd6", "#ffd98a", "#14080a"], outlines: ["#ff7a62", "#f6ecd4", "#0c1012"] };
let P = PAL.atlas, map, ready = false;
const UFO_AT = "https://welcometoyourgalaxy.github.io/culprits-tiles-more/", UFN = ["coalesce", ["get", "n"], 1];
const UFO = [["u0", "ufo_sightings", 0, 2], ["u2", "ufo_sightings_z2", 2, 4], ["u4", "ufo_sightings_z4", 4, 6], ["u6", "ufo_sightings_z6", 6, 24]];
// a report whose town name exists in several places is drawn as a ring
const UNS = (v) => ["case", ["has", "unsure"], 0, v];
const FC = (f) => ({ type: "FeatureCollection", features: f }), pt = (a, b, p) => ({ type: "Feature", properties: p, geometry: { type: "Point", coordinates: [a, b] } });
// Every marker is at its real position. Where several would cover each other at this zoom, one is drawn with their number beside it.
const POS = {}, KO = D.kinds.map((k) => k[0]); E.forEach((x) => { POS[x.k] = [x.lng, x.lat]; });
const ONE = E.slice().sort((a, b) => KO.indexOf(a.t) - KO.indexOf(b.t)), pxy = (x) => [x.lng / 360, Math.log(Math.tan(Math.PI / 4 + x.lat * Math.PI / 360)) / -2 / Math.PI];
function groups(z) { const w = 512 * 2 ** z, G = [], a = ONE.filter(shown); if (S.sel && shown(BY[S.sel])) a.unshift(BY[S.sel]); const had = new Set();
  // With sizes on, the largest body takes the marker and takes in everything its marker would touch, so no two sized markers overlap.
  if (S.size) a.sort((x, y) => (y.ppl || 0) - (x.ppl || 0)); const px = (x) => S.size && x.ppl ? rad(x) * (z < 3 ? .8 : z < 6 ? .95 : 1.15) : 6.5;
  a.forEach((x) => { if (had.has(x.k)) return; had.add(x.k); const p = pxy(x), g = G.find((q) => Math.hypot(q.p[0] - p[0], q.p[1] - p[1]) * w < Math.max(13, px(q.a[0]) + px(x))); if (g) g.a.push(x); else G.push({ p: p, a: [x] }); }); return G; }
const shown = (x) => (S.role ? x.role.includes(S.role) : !S.off[x.t]) && (!S.lv || x.lv === S.lv);
const rad = (x) => S.size ? (x.ppl ? 3.6 + 3.8 * Math.log10(x.ppl + 1) : 2.8) : 5.5;
function feats() { return FC(groups(map.getZoom()).map((g) => { const x = g.a[0], n = g.a.length; const sz = S.size && x.ppl;
  return pt(x.lng, x.lat, { ks: g.a.map((q) => q.k).join(), n: sz ? x.n + "\n" + folk(x) + (n > 1 && map.getZoom() > 4 ? "\n" + (n - 1) + " more here" : "") : S.size && map.getZoom() < 9 ? "" : n > 1 ? x.city : x.n, m: n > 1 && !S.size ? String(n) : "", i: FAM[x.t] + "-" + shape(x), z: rad(x) / 5.5, p: -(sz || 0), sel: g.a.some((q) => q.k === S.sel) ? 1 : 0 }); })); }
const folk = (x) => nf(x.ppl) + (x.ppl === 1 ? " person" : " people");
const BM = CulpritsBasemaps.create("map", { initial: "atlas", projection: "globe", plate: window.PLATE_IMG, center: [-62, 30], zoom: innerWidth > 820 ? 2 : .7, onApply: (k) => { P = PAL[k] || PAL.night; if (ready) paint(); }, onReady: init });
map = window.uapMap = BM.maplibre;
map.addControl(new maplibregl.NavigationControl({ showCompass: false }), "bottom-right");
// A third button under the two zoom buttons shows the whole world again.
const WORLD = () => $("#flat")?.checked ? { center: [0, 25], zoom: Math.max(0, Math.log2(innerWidth / 512)) } : { center: [map.getCenter().lng, 20], zoom: Math.log2(Math.min(innerWidth, innerHeight) * .8 * Math.PI / 512) };
{ const b = document.createElement("button"); b.type = "button"; b.id = "world"; b.title = "Whole world"; b.setAttribute("aria-label", "Show the whole world");
  b.innerHTML = '<svg viewBox="0 0 29 29" width="29" height="29" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><circle cx="14.5" cy="14.5" r="7"/><ellipse cx="14.5" cy="14.5" rx="3" ry="7"/><path d="M7.5 14.5h14"/></svg>'; b.onclick = () => map.flyTo({ ...WORLD(), pitch: 0, bearing: 0, duration: 1100 }); $(".maplibregl-ctrl-bottom-right .maplibregl-ctrl-group").append(b); }
const Z = (a, b, c, d) => ["interpolate", ["linear"], ["zoom"], 0, a, 3, b, 6, c, 10, d];
function init() {
  try { const pr = new pmtiles.Protocol(); maplibregl.addProtocol("pmtiles", pr.tile);
    UFO.forEach(([id, f, z0, z1]) => { map.addSource(id, { type: "vector", url: "pmtiles://" + UFO_AT + "tiles/" + f + ".pmtiles", attribution: 'Sightings: <a href="https://ufosint.com/" target="_blank" rel="noopener">UFOSINT</a>' });
      const l = ["log10", UFN]; map.addLayer({ id: id, type: "circle", source: id, "source-layer": "ufo_sightings", ...(z0 ? { minzoom: z0 } : {}), maxzoom: z1, paint: { "circle-radius": Z(["+", .9, ["*", .55, l]], ["+", 1.1, ["*", .8, l]], ["+", 1.6, ["*", 1.2, l]], ["+", 2.8, ["*", 1.8, l]]), "circle-color": P[0], "circle-opacity": Z(.75, .62, UNS(.68), UNS(.8)), "circle-stroke-width": ["case", ["has", "unsure"], 1, 0], "circle-stroke-color": P[0], "circle-pitch-alignment": "map" } }); });
  } catch (e) { console.warn("sightings unavailable", e); }
  map.addSource("now", { type: "geojson", data: FC(D.official.map((c) => ({ type: "Feature", properties: { c: c[0] }, geometry: { type: "MultiPolygon", coordinates: c[1] } }))) });
  map.addLayer({ id: "now", type: "fill", source: "now", paint: { "fill-color": "#a9c9e6", "fill-opacity": .3 } });
  map.addLayer({ id: "now-line", type: "line", source: "now", paint: { "line-color": "#d6e8f8", "line-width": 1.1, "line-opacity": .95 } });
  towns().catch((e) => console.warn("town reports unavailable", e));
  map.addSource("pre", { type: "geojson", data: FC(D.pre.map((p, i) => pt(p[0], p[1], { i: i }))) });
  map.addLayer({ id: "pre", type: "circle", source: "pre", paint: { "circle-radius": Z(1.7, 2.4, 3.6, 5), "circle-color": P[1], "circle-stroke-color": P[2], "circle-stroke-width": 1 } });
  map.addSource("war", { type: "geojson", data: FC(D.war.at.map((p, i) => pt(p[1], p[0], { i: i }))) });
  map.addLayer({ id: "war", type: "circle", source: "war", paint: { "circle-radius": Z(1.9, 2.7, 4, 5.5), "circle-color": WAR, "circle-stroke-color": P[2], "circle-stroke-width": 1 } });
  map.addSource("e", { type: "geojson", data: feats() });
  for (const f in MARK) for (const q of ["open", "closed", "hidden"]) { const c = document.createElement("canvas"), k = 4; c.width = c.height = 16 * k; const g = c.getContext("2d"), m = new Path2D(MARK[f]); g.scale(k, k); g.lineJoin = "miter";
    g.strokeStyle = "rgba(4,7,11,.9)"; g.lineWidth = 2.9; g.stroke(m); g.fillStyle = q === "open" ? COL[f] : "rgba(4,7,11,.88)"; g.fill(m); g.strokeStyle = COL[f]; g.lineWidth = 1.1; g.stroke(m); if (q === "hidden") { g.fillStyle = COL[f]; g.fill(new Path2D(CORE.gov)); }
    map.addImage(f + "-" + q, g.getImageData(0, 0, c.width, c.height), { pixelRatio: k }); }
  const SZ = (m) => Z(["*", .72 * m, ["get", "z"]], ["*", .86 * m, ["get", "z"]], ["*", m, ["get", "z"]], ["*", 1.2 * m, ["get", "z"]]);
  map.addLayer({ id: "e-hit", type: "circle", source: "e", paint: { "circle-radius": ["max", 11, ["*", 5.5, ["get", "z"]]], "circle-opacity": .001 } });
  map.addLayer({ id: "e-sel", type: "circle", source: "e", filter: ["==", ["get", "sel"], 1], paint: { "circle-radius": ["+", 8, ["*", 3, ["get", "z"]]], "circle-opacity": 0, "circle-stroke-color": "#fff", "circle-stroke-width": 1 } });
  map.addLayer({ id: "e-mark", type: "symbol", source: "e", layout: { "icon-image": ["get", "i"], "icon-size": SZ(1), "icon-allow-overlap": true, "icon-ignore-placement": true } });
  map.addLayer({ id: "e-lab", type: "symbol", source: "e", minzoom: 5, layout: { "text-field": ["get", "n"], "text-font": ["Jost-Regular"], "text-size": 11.5, "symbol-sort-key": ["get", "p"], "text-variable-anchor": ["top", "bottom", "left", "right"], "text-radial-offset": ["interpolate", ["linear"], ["get", "z"], 1, 1, 4, 2], "text-max-width": 11, "text-optional": true }, paint: { "text-color": "#fff", "text-halo-color": "#0c1012", "text-halo-width": 1.5 } });
  map.addLayer({ id: "e-num", type: "symbol", source: "e", filter: ["!=", ["get", "m"], ""], layout: { "text-field": ["get", "m"], "text-font": ["Jost-Regular"], "text-size": 11.5, "text-offset": [.75, -.55], "text-anchor": "left", "text-allow-overlap": true, "text-ignore-placement": true }, paint: { "text-color": "#fff", "text-halo-color": "#0c1012", "text-halo-width": 1.5 } });
  let zq = 0; map.on("zoom", () => { const q = Math.round(map.getZoom() * 4); if (q !== zq) { zq = q; draw(); } });
  ready = true; paint();
}
// The reports from April 2023 on. Packed by build.py from data/recent.json.
const LATE = {}, unpack = async (b) => JSON.parse(await new Response(new Blob([Uint8Array.from(atob(b), (c) => c.charCodeAt(0))]).stream().pipeThrough(new DecompressionStream("gzip"))).text());
async function towns() { const q = await unpack(window.LATE); q.forEach((t) => t[2].forEach((r) => LATE[r[0]] = r));
  map.addSource("town", { type: "geojson", data: FC(q.map((t) => pt(t[1], t[0], { n: t[2].length, ids: t[2].map((r) => r[0]).join() }))) });
  const l = ["log10", UFN]; map.addLayer({ id: "town", type: "circle", source: "town", paint: { "circle-radius": Z(["+", .7, ["*", .5, l]], ["+", .9, ["*", .8, l]], ["+", 1.6, ["*", 1.2, l]], ["+", 2.8, ["*", 1.8, l]]), "circle-color": P[0], "circle-opacity": Z(.6, .55, .68, .8), "circle-pitch-alignment": "map" } }); if (ready) paint(); }
function paint() {
  if (map.getLayer("town")) { map.setPaintProperty("town", "circle-color", P[0]); map.setLayoutProperty("town", "visibility", S.ufo === "all" ? "visible" : "none"); }
  UFO.forEach((u) => { if (map.getLayer(u[0])) { map.setPaintProperty(u[0], "circle-color", P[0]); map.setPaintProperty(u[0], "circle-stroke-color", P[0]); map.setLayoutProperty(u[0], "visibility", S.ufo === "all" ? "visible" : "none"); } });
  map.setPaintProperty("pre", "circle-color", P[1]); map.setPaintProperty("pre", "circle-stroke-color", P[2]); map.setLayoutProperty("pre", "visibility", S.pre ? "visible" : "none");
  map.setPaintProperty("war", "circle-stroke-color", P[2]); map.setLayoutProperty("war", "visibility", S.war ? "visible" : "none");
  rates();
  ["now", "now-line"].forEach((id) => { map.setLayoutProperty(id, "visibility", S.now ? "visible" : "none"); map.moveLayer(id); });
  map.setPaintProperty("now", "fill-opacity", isRate() ? 0 : .34);
  [...UFO.map((u) => u[0]), "town"].forEach((id) => { if (map.getLayer(id)) map.moveLayer(id); });
  ["pre", "war", "e-hit", "e-sel", "e-mark", "e-lab", "e-num"].forEach((id) => map.moveLayer(id)); draw();
}
/* Sightings against people or ships. Six corners and four numbers for each hexagon, packed by build.py. */
const RC = ["#2f6fb0", "#5f8cb4", "#8b929b", "#c79a5a", "#e08a3c", "#f2643d"], RB = [.1, .5, 2, 5, 15]; const RH = [.33, .67, 1.5, 2.5, 4]; let Q = null, QP = null;
const isRate = () => S.ufo === "pop" || S.ufo === "tech" || S.ufo === "home", home = (i) => (Q.o[i] + 3) / (Q.h[i] + 3);
const rate = (i, tech) => (Q.o[i] + 1) / ((Q.k[i] ? Q.s[i] : tech ? Q.c[i] * Q.perM[1] / 1e6 : Q.p[i] * Q.perM[0] / 1e6) + 1);
function loadRates() { return QP || (QP = (async () => { const un = (b, T) => new T(Uint8Array.from(atob(b), (c) => c.charCodeAt(0)).buffer);
  const j = JSON.parse(await new Response(new Blob([un(window.RATES, Uint8Array)]).stream().pipeThrough(new DecompressionStream("gzip"))).text());
  Q = { ...j, k: un(j.k, Uint8Array), o: un(j.o, Int32Array), p: un(j.p, Int32Array), c: un(j.c, Int32Array), s: un(j.s, Float32Array), h: un(j.h, Float32Array) }; const xy = un(j.xy, Int16Array);
  map.addSource("rate", { type: "geojson", data: FC([...Q.k].map((k, i) => { const c = []; for (let v = 0; v < 6; v++) c.push([xy[i * 12 + v * 2 + 1] / 90, xy[i * 12 + v * 2] / 180]); c.push(c[0]); return { type: "Feature", properties: { i: i, a: rate(i, false), b: rate(i, true), c: k || Q.h[i] < 0 ? -1 : home(i) }, geometry: { type: "Polygon", coordinates: [c] } }; })) });
  map.addLayer({ id: "rate", type: "fill", source: "rate", paint: { "fill-opacity": .78, "fill-antialias": false } }); })()); }
function rates() { const on = isRate(); if (on && !Q) { loadRates().then(paint).catch((e) => console.warn("rates unavailable", e)); return; } if (!Q) return;
  map.setLayoutProperty("rate", "visibility", on ? "visible" : "none"); if (on) { const h = S.ufo === "home"; map.setFilter("rate", h ? [">=", ["get", "c"], 0] : null); map.setPaintProperty("rate", "fill-color", ["step", ["get", h ? "c" : S.ufo === "tech" ? "b" : "a"], RC[0], ...(h ? RH : RB).flatMap((b, i) => [b, RC[i + 1]])]); map.moveLayer("rate"); } }
const draw = () => { if (ready) { map.setLayerZoomRange("e-lab", S.size ? 0 : 5, 24); map.getSource("e").setData(feats()); } };

/* ---------- hover and click ---------- */
const tip = $("#tip");
function showTip(h, x, y) { tip.innerHTML = h; tip.style.display = "block"; const r = tip.getBoundingClientRect(); tip.style.left = Math.min(x + 14, innerWidth - r.width - 8) + "px"; tip.style.top = Math.min(y + 14, innerHeight - r.height - 8) + "px"; }
const hideTip = () => { tip.style.display = "none"; };
const LAY = () => ["e-hit", "war", "pre", "rate", "town", ...UFO.map((u) => u[0]), "now"].filter((l) => map.getLayer(l));
const pick = (p) => map.queryRenderedFeatures([[p.x - 3, p.y - 3], [p.x + 3, p.y + 3]], { layers: LAY() });
const yearOf = (y) => y < 0 ? "about " + nf(-y) + " BCE" : "year " + y;
const big = (n) => n >= 1e6 ? (n / 1e6).toFixed(1) + " million" : nf(Number(Number(n).toPrecision(2)));
const mult = (v) => v >= 10 ? Math.round(v) : v >= 1 ? v.toFixed(1) : v.toFixed(2);
// how an area compares, in words: "3.2 times as many", "40 per cent more", "70 per cent fewer"
const cmp = (v, of) => v >= 1.95 ? mult(v) + " times as many reports as " + of : v > 1.05 ? Math.round((v - 1) * 100) + " per cent more reports than " + of : v >= .95 ? "About as many reports as " + of : Math.max(1, Math.round((1 - v) * 100)) + " per cent fewer reports than " + of;
function rateTip(i) { const few = (v) => v < 1 ? "fewer than one" : v < 10 ? "about " + Math.round(v) : "about " + nf(Math.round(v)), got = nf(Q.o[i]) + (Q.o[i] === 1 ? " report" : " reports") + " here and in the areas around it";
  if (S.ufo === "home") return "<b>" + cmp(home(i), "is normal for this country") + '</b><br><span class="mute">' + got + ". The number of people living there would normally mean " + few(Q.h[i]) + ".</span>";
  const t = S.ufo === "tech", sea = Q.k[i];
  return "<b>" + cmp(rate(i, t), sea ? "the average for all seas" : "the world average") + '</b><br><span class="mute">' + got + ". " + (sea ? (Q.s[i] < .05 ? "Almost no ships pass through." : "The number of ships that pass would normally mean " + few(Q.s[i]) + ".") : big(t ? Q.c[i] : Q.p[i]) + " people" + (t ? " who are online or have a phone" : "") + " live there.") + "</span>"; }
const isU = (f) => f.layer.id === "town" || UFO.some((u) => u[0] === f.layer.id);
const warAt = (f) => uniq(f.filter((x) => x.layer.id === "war").map((x) => x.properties.i)).sort((a, b) => a - b);
const UNK = new Set(), uniq = (a) => [...new Set(a)];
function sum(fs) { let n = 0; const ids = [], seen = new Set(); UNK.clear(); fs.filter(isU).forEach((f) => { const p = f.properties, k = p.y + "|" + (p.ids || f.geometry.coordinates.map((c) => c.toFixed(2)).join()); if (seen.has(k)) return; seen.add(k); n += +p.n || 1; if (p.ids) { const a = String(p.ids).split(",").filter(Boolean); ids.push(...a); if (p.unsure) a.forEach((i) => UNK.add(i)); } }); return { n: n, ids: uniq(ids) }; }
map.on("mousemove", (e) => { if (!ready) return; const f = pick(e.point); map.getCanvas().style.cursor = f.length ? "pointer" : ""; if (!f.length) return hideTip();
  const g = f.filter((x) => x.layer.id === "e-hit"), p = f.filter((x) => x.layer.id === "pre"), w = warAt(f); let h;
  if (g.length) { const ks = uniq(g.flatMap((x) => x.properties.ks.split(","))); const who = (k, i) => S.size && BY[k].ppl ? (i ? "" : "<b>") + esc(BY[k].n) + ", " + folk(BY[k]) + (i ? "" : "</b>") : esc(BY[k].n); h = ks.slice(0, 5).map(who).join("<br>") + (ks.length > 5 ? '<br><span class="mute">and ' + (ks.length - 5) + " more</span>" : "") + '<br><span class="mute">' + (w.length ? w.length + (w.length > 1 ? " cases" : " case") + " in the 2026 government files<br>" : "") + (S.size && BY[ks[0]].ppl && ks.length > 1 ? "The size shown is for the first name<br>" : S.size && ks.every((k) => !BY[k].ppl) ? "No headcount was found<br>" : "") + (ks.length + w.length > 1 ? "Click to choose" : esc(KN[BY[ks[0]].t]) + " · " + span(BY[ks[0]]) + ({ c: "<br>Only the city is known", n: "<br>Only the country is known" }[BY[ks[0]].at] || "")) + "</span>"; }
  else if (w.length) { const q = D.war.at[w[0]]; h = esc(q[3]) + "<br>" + esc(q[2]) + '<br><span class="mute">' + (w.length > 1 ? "and " + (w.length - 1) + " more here. Click to choose" : "Case in the 2026 government files") + "</span>"; }
  else if (p.length) { const q = D.pre[p[0].properties.i]; h = esc(q[3]) + '<br><span class="mute">Account from ' + yearOf(q[2]) + "</span>"; }
  else if (f.some((x) => x.layer.id === "rate")) h = rateTip(f.find((x) => x.layer.id === "rate").properties.i) + f.filter((x) => x.layer.id === "now").slice(0, 1).map((x) => '<br><span class="mute">Click for the official UFO work of ' + the(x.properties.c) + "</span>").join("");
  else if (!f.some(isU)) { const c = f[0].properties.c; h = "<b>" + esc(c) + '</b><br><span class="mute">Official UFO work: ' + esc(official(c).n) + "</span>"; }
  else { const u = sum(f); h = nf(u.n) + (u.n === 1 ? " sighting report" : " sighting reports") + '<br><span class="mute">' + (u.ids.length ? "Click to read" : "Zoom in to separate them") + "</span>"; }
  showTip(h, e.originalEvent.clientX, e.originalEvent.clientY); });
map.on("mouseout", hideTip);
map.on("click", (e) => { if (!ready) return; hideTip(); const f = pick(e.point); if (!f.length) return;
  const ks = uniq(f.filter((x) => x.layer.id === "e-hit").flatMap((x) => x.properties.ks.split(","))), p = f.find((x) => x.layer.id === "pre"), w = warAt(f);
  if (w.length && w.length + ks.length > 1) return openWars(w, ks);
  if (ks.length === 1) return open(ks[0]);
  if (ks.length) return openSpot(ks);
  if (w.length) return openWar(w[0]);
  if (p) return openPre(p.properties.i);
  const land = f.find((x) => x.layer.id === "now"), cell = f.find((x) => x.layer.id === "rate");
  if (land && !f.some(isU)) return open(official(land.properties.c).k);
  if (cell) return showTip(rateTip(cell.properties.i), e.originalEvent.clientX, e.originalEvent.clientY);
  const u = sum(f); if (u.ids.length) openUfo(u.ids, 0, e.lngLat); else map.easeTo({ center: e.lngLat, zoom: map.getZoom() + 2 }); });

/* ---------- details ---------- */
/* Every box has Back and Forward. They retrace the boxes that were opened, in order, as a browser does. */
const HIST = []; let HI = -1, moving = false;
function visit(key, go) { if (moving || (HIST[HI] && HIST[HI].key === key)) return; HIST.splice(HI + 1); HIST.push({ key: key, go: go }); HI++; }
function retrace(d) { const h = HIST[HI + d]; if (!h) return; HI += d; moving = true; try { if (h.key[0] !== "w") narrow(); h.go(); } finally { moving = false; } }
const steps = () => '<div class="step"><button type="button" data-step="-1"' + (HI > 0 ? "" : " disabled") + '>← Back</button><button type="button" data-step="1"' + (HI < HIST.length - 1 ? "" : " disabled") + ">Forward →</button></div>";
const wire = (r) => r.querySelectorAll("[data-step]").forEach((b) => b.onclick = () => retrace(+b.dataset.step));
function det(h) { const d = $("#det"); d.innerHTML = '<button class="x" type="button" aria-label="Close">×</button>' + steps() + h; wire(d); d.classList.add("open"); document.body.classList.add("det"); if (innerWidth < 1000) fold(true); if (innerWidth < 1200) views(false); $(".maplibregl-ctrl-attrib")?.classList.remove("maplibregl-compact-show"); d.scrollTop = 0; d.querySelector(".x").onclick = closeDet; bind(d); }
function closeDet() { $("#det").classList.remove("open"); document.body.classList.remove("det"); S.sel = null; draw(); }
function bind(r) { r.querySelectorAll("[data-w]").forEach((b) => b.onclick = () => { narrow(); openWar(+b.dataset.w, true); }); r.querySelectorAll("[data-k]").forEach((b) => b.onclick = () => { narrow(); open(b.dataset.k, true); }); }
const rows = (a) => a.map((x) => '<button class="fc" type="button" data-k="' + x.k + '">' + swx(x) + "<span>" + esc(x.n) + '</span><span class="n">' + (S.size ? (x.ppl ? folk(x) : "") : x.a || "") + "</span></button>").join("");
const swx = (x) => mark(FAM[x.t], shape(x));
const links = (a) => '<div class="links">' + a.map((l) => '<a href="' + esc(l[1]) + '" target="_blank" rel="noopener">' + esc(l[0]) + "</a>").join("") + "</div>";
const upOf = (x) => (x.up || []).map((u) => u[1] ? '<button type="button" data-k="' + u[1] + '">' + esc(u[0]) + "</button>" : esc(u[0])).join('<span class="mute"> › </span>');
// A strip with one cell for each year from 1930, filled for the years something was running.
const T0 = 1930, TN = NOW - T0 + 1;
const strip = (on, c) => '<div class="yrs" style="--c:' + c + '">' + Array.from({ length: TN }, (_, i) => on(T0 + i) ? '<i class="on"></i>' : "<i></i>").join("") + "</div>";
const axis = () => '<div class="ax">' + [1940, 1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020].map((y) => '<span style="left:' + (y - T0) / TN * 100 + '%">' + y + "</span>").join("") + "</div>";
const ran = (x) => (y) => x.a != null && y >= x.a && y <= (x.u ? x.a : x.z == null ? NOW : x.z);
const line = (x) => x.a == null || x.t === "per" ? "" : '<div class="tl"><div class="h"><span>' + span(x) + "</span><span>" + (x.u ? "" : yrs(age(x))) + "</span></div>" + strip(ran(x), COL[FAM[x.t]]) + axis() + "</div>";
function open(k, fly) { const x = BY[k]; visit("e" + k, () => open(k, true)); S.sel = k; if (!shown(x)) { S.role = null; S.off[x.t] = false; if (x.lv !== S.lv) S.lv = null; panel(); } draw(); const per = x.t === "per";
  det('<div class="kick">' + swx(x) + (x.t === "gov" ? "Official UFO work of " + the(x.c) : esc(KN[x.t])) + "</div><h2>" + esc(x.n) + '</h2><div class="sub">' + esc(x.city === x.c ? x.c : x.city + ", " + x.c) + (!per && x.a == null ? " · " + (x.ay ? x.ay : x.z ? "ended " + x.z + ", start not found" : "dates not found") : "") + "</div>" + (x.t === "gov" ? '<p class="off">' + the(x.c).replace(/^t/, "T") + " is highlighted on the map because its government handles UFO reports. This is the part of the government that does it.</p>" : "") + "<p>" + esc(x.tx || x.d) + "</p>" + line(x) +
    (per ? "" : '<div class="sec">Released files</div>' + (x.files.length ? links(x.files) : '<div class="note">No page of released files was found.</div>')) +
    '<div class="sec">Sources</div>' + links(x.src.concat(x.site ? [["Website", x.site]] : [])) + (x.pn ? '<div class="note">' + esc(x.pn) + "</div>" : ""));
  if (fly) map.flyTo({ center: POS[k], zoom: Math.max(map.getZoom(), 5.5), duration: 1100 }); }
const ALT = ["", "very unlikely", "unlikely", "possible", "likely", "very likely"], TRU = ["", "highly dubious", "questionable", "uncertain", "credible", "well documented"];
// several entries under one marker
function openSpot(ks) { visit("s" + ks.join(), () => { openSpot(ks); map.flyTo({ center: POS[ks[0]], zoom: Math.max(map.getZoom(), 4), duration: 1100 }); }); S.sel = null; draw(); const a = ks.map((k) => BY[k]), cs = uniq(a.map((x) => x.city)), same = a.every((x) => Math.hypot(x.lat - a[0].lat, x.lng - a[0].lng) < .002), B = a.reduce((b, x) => b.extend([x.lng, x.lat]), new maplibregl.LngLatBounds());
  det('<div class="kick">' + ks.length + (same ? " at this spot" : " close together") + "</div><h2>" + esc(cs.length > 1 ? cs.slice(0, 2).join(", ") + (cs.length > 2 ? " and " + (cs.length - 2) + " more" : "") : cs[0]) + "</h2>" + (same ? "" : '<p class="btns"><button class="btn" id="zs" type="button">Zoom in to separate them</button></p>') + rows(a)); if ($("#zs")) $("#zs").onclick = () => map.fitBounds(B, { padding: 120, maxZoom: 15, duration: 1100 }); }
function openPre(i, fly) { const p = D.pre[i]; visit("p" + i, () => openPre(i, true)); S.sel = null; draw(); det('<div class="kick">Account from before 1900</div><h2>' + esc(p[3]) + '</h2><div class="sub">' + yearOf(p[2]) + " · " + (p[8] ? "first-hand account" : "later retelling") + "</div><div>" + esc(p[4]) + '</div><div class="sec">Possible ordinary explanation</div><div>' + esc(p[5]) + '</div><div class="note">Rated ' + ALT[p[6]] + ". Source rated " + TRU[p[7]] + '.</div><div class="sec">Sources</div>' + links(p[9].map((u) => [u.replace(/^https?:\/\/(www\.)?/, "").split("/")[0], u]))); if (fly) map.flyTo({ center: [p[0], p[1]], zoom: Math.max(map.getZoom(), 4), duration: 1100 }); }
// a case in the files published at war.gov from May 2026
function openWar(i, fly) { const p = D.war.at[i]; visit("w" + i, () => openWar(i, true)); S.sel = null; draw(); det('<div class="kick">Case in the 2026 government files</div><h2>' + esc(p[3]) + '</h2><div class="sub">' + esc(p[2]) + "</div><div>" + esc(p[4]) + "</div>" + (p[5] ? '<div class="sec">What the file concludes</div><div>' + esc(p[5]) + "</div>" : "") + '<div class="sec">Released files</div>' + links(p[7]) + '<div class="note">' + esc(p[6]) + "</div>"); if (fly) map.flyTo({ center: [p[1], p[0]], zoom: Math.max(map.getZoom(), 6), duration: 1100 }); }
function openWars(w, ks) { visit("v" + w.join() + "|" + ks.join(), () => { openWars(w, ks); const p = D.war.at[w[0]]; map.flyTo({ center: [p[1], p[0]], zoom: Math.max(map.getZoom(), 6), duration: 1100 }); }); S.sel = null; draw(); const a = w.map((i) => [i, D.war.at[i]]), one = uniq(a.map((x) => x[1][3]));
  det('<div class="kick">' + (w.length + ks.length) + " close together</div><h2>" + esc(one[0]) + '</h2><div class="sec">Cases in the 2026 government files</div>' + a.map((x) => '<button class="fc" type="button" data-w="' + x[0] + '"><span class="sw dot" style="--c:' + WAR + '"></span><span>' + esc(one.length > 1 ? x[1][3] : x[1][2]) + '</span><span class="n">' + (one.length > 1 ? esc(x[1][2]) : "") + "</span></button>").join("") + (ks.length ? '<div class="sec">Infrastructure</div>' + rows(ks.map((k) => BY[k])) : "")); }
const PC = {};
// a report from data/recent.json, in the shape of a UFOSINT record
const official = (c) => E.find((x) => x.t === "gov" && x.c === c), the = (c) => (/^(United|Netherlands|Philippines)/.test(c) ? "the " : "") + esc(c);
const late = (r) => ({ date_event: r[1], location_raw_text: r[2], shape: r[3], said: r[4], source_database: r[0][0] === "n" ? "National UFO Reporting Center" : "GEIPAN, " + r[0].slice(1), url: r[0][0] === "n" ? "https://nuforc.org/sighting/?id=" + r[0].slice(1) : "https://geipan.fr/en/search/cas" });
function piece(id) { let x = 0x811C9DC5; for (const c of new TextEncoder().encode(String(id))) x = Math.imul(x ^ c, 0x01000193) >>> 0; const h = (x % 256).toString(16).padStart(2, "0");
  if (!PC[h]) PC[h] = fetch(UFO_AT + "ufosint/pieces/" + h + ".json.gz").then((r) => { if (!r.ok) throw new Error(r.status); return new Response(r.body.pipeThrough(new DecompressionStream("gzip"))).json(); }).catch((e) => { delete PC[h]; throw e; });
  return PC[h].then((o) => (o[id] || {}).properties); }
let UT = 0;
function openUfo(ids, from, at) { const t = ++UT, unk = from && openUfo.u || new Set(UNK), un = [...unk]; visit("u" + ids.join(), () => { UNK.clear(); un.forEach((i) => UNK.add(i)); openUfo(ids, 0, at); map.easeTo({ center: at, duration: 700 }); }); const end = Math.min(ids.length, from + 5), head = '<div class="kick">Sighting reports</div><h2>' + nf(ids.length) + (ids.length === 1 ? " report" : " reports") + " at this spot</h2>"; openUfo.u = unk; S.sel = null; draw(); det(head + '<div class="note">Reading the records.</div>');
  Promise.all(ids.slice(from, end).map((i) => LATE[i] ? late(LATE[i]) : piece(i).catch(() => null))).then((rs) => { rs.forEach((r, i) => { if (r && unk.has(String(ids[from + i]))) r = rs[i] = { ...r, vague: 1 }; }); if (t !== UT || !$("#det").classList.contains("open")) return; const ok = rs.filter(Boolean);
    det(head + (ok.length ? '<div class="note">Unverified. The same event can be listed more than once.</div>' : "<div>The records could not be read just now.</div>") + ok.map((r) => '<div class="sec">' + esc(String(r.date_event || r.date_event_raw || "No date").replace("T", ", ")) + "</div><div>" + esc(r.location_raw_text || r.location_city || "Place not named") + (r.vague ? '<br><span class="mute">Several towns have this name. It is shown at the likeliest one.</span>' : "") + "<br>" + [["Shape", r.standardized_shape || r.shape], ["Colour", r.color], ["Duration", r.duration_seconds ? (r.duration_seconds >= 120 ? Math.round(r.duration_seconds / 60) + " minutes" : r.duration_seconds + " seconds") : ""], ["Judged", r.said], ["Listed by", [r.source_database, r.upstream_source].filter(Boolean).join(", from ")]].filter((q) => q[1]).map((q) => '<span class="mute">' + q[0] + ":</span> " + esc(q[1])).join("<br>") + "</div>" + (r.url ? links([[r.url.includes("nuforc") ? "Read the report" : "GEIPAN case search", r.url]]) : "")).join("") +
      (ids.length > 5 ? '<p class="btns">' + (from ? '<button class="btn" id="pv" type="button">Earlier in this list</button>' : "") + (end < ids.length ? '<button class="btn" id="nx" type="button">More from this spot</button>' : "") + '</p><div class="note">' + (from + 1) + " to " + end + " of " + nf(ids.length) + "</div>" : ""));
    if ($("#pv")) $("#pv").onclick = () => openUfo(ids, Math.max(0, from - 5), at); if ($("#nx")) $("#nx").onclick = () => openUfo(ids, end, at); }); }

/* ---------- left panel ---------- */
const ABOUT = {
  pop: "How many reports each area has for the number of people who live there. Orange areas have more than the world average and blue areas have fewer.",
  tech: "The same, but counting only people who are likely to be online or own a phone, because they are the ones who can send a report.",
  home: "Where people report more UFOs than is normal for their own country. Some countries collect far more reports than others, so comparing an area with its own country is the fairest way to find the real hot spots." };
const NOINT = 'No formal international body investigates UFOs. Grenada asked the <button type="button" data-k="un">United Nations</button> to set one up in 1977 and 1978, and the General Assembly only invited countries to do their own research. The groups shown here are voluntary associations, religions and bodies with other main tasks.';
function panel() { const c = {}; E.forEach((x) => { if (!S.lv || x.lv === S.lv) c[x.t] = (c[x.t] || 0) + 1; }); const s = D.stats;
  const ra = (v, l, n) => '<label class="chk"' + (ABOUT[v] ? ' data-about="' + v + '"' : "") + '><input type="radio" name="uf" value="' + v + '"' + (S.ufo === v ? " checked" : "") + ">" + l + (n ? '<span class="n">' + n + "</span>" : "") + "</label>", on = isRate(), hm = S.ufo === "home";
  $("#body").innerHTML = '<div class="stats"><div><b>' + nf(s.entries) + "</b>sighting reports on record</div><div><b>" + (NOW - START) + " years</b>of government research</div><div><b>" + s.open + " countries</b>with official work now</div><div><b>Under 350</b>people doing it in those " + s.open + ' countries</div></div><div class="note">Under 350 is an estimate. Five of the ten countries publish a figure, and together they have 110 people, volunteers and advisers included: 40 in the United States, 23 each in France and Uruguay, and 12 each in Peru and Argentina. If each of the other five had as many as the United States, the total would be 310.</div>' +
    '<input id="q" type="search" placeholder="Find a name, country or city" aria-label="Find an entry"><div id="hits"></div>' +
    '<div class="sec">Sightings</div>' + ra("all", '<span class="sw dot" style="--c:' + P[0] + '"></span>Every report with a position', nf(s.mapped)) + (S.ufo === "all" ? '<div class="note">A ring is a report whose town name exists in several places, set at the likeliest one.</div>' : "") + ra("home", "Hot spots within each country") + ra("pop", "Reports per person") + ra("tech", "Reports per person online") + '<div class="note">Click the chosen one again to turn it off.</div>' +
    (on ? '<div class="ramp">' + RC.map((c) => '<i style="background:' + c + '"></i>').join("") + '</div><div class="rl">' + (hm ? ["Far fewer", "", "Normal", "", "", "4 times"] : ["Far fewer", "", "Average", "", "", "15 times"]).map((t) => "<span>" + t + "</span>").join("") + '</div><div class="note">' + (hm ? "Orange means more UFO reports than is normal for that country, and blue means fewer. If an area has 2 per cent of a country's people but 8 per cent of its reports, that is four times the normal number. Land without colour is in countries with too few reports to tell." : "Orange means more UFO reports than the world average for the number of " + (S.ufo === "tech" ? "people online or with a phone" : "people living there") + ", and blue means fewer. At sea the comparison is with the number of ships that pass.") + "</div>" : "") +
    '<label class="chk" style="margin-top:4px"><input type="checkbox" id="cP"' + (S.pre ? " checked" : "") + '><span class="sw dot" style="--c:#f6ecd4"></span>Researched accounts before 1900<span class="n">' + D.pre.length + "</span></label>" +
    '<label class="chk"><input type="checkbox" id="cW"' + (S.war ? " checked" : "") + '><span class="sw dot" style="--c:' + WAR + '"></span>Cases in the 2026 government files<span class="n">' + D.war.n + "</span></label>" +
    '<div class="sec">Infrastructure</div><label class="chk"><input type="checkbox" id="cN"' + (S.now ? " checked" : "") + '><span class="sw land"></span>Countries with official work now<span class="n">' + s.open + "</span></label>" + '<div class="lv" role="group" aria-label="Show only one level">' + D.levels.map((l) => '<button type="button" data-lv="' + l[0] + '" title="' + esc(l[2]) + '" aria-pressed="' + (S.lv === l[0]) + '">' + l[1] + '<span class="mute">' + E.filter((x) => x.lv === l[0]).length + "</span></button>").join("") + "</div>" + (S.lv ? '<div class="note">' + (S.lv === "int" ? NOINT : "Only " + { nat: "national", sub: "state and regional", loc: "local" }[S.lv] + " entries are shown.") + " Click again to show all levels.</div>" : "") + D.kinds.map((k) => '<button class="fc' + (S.off[k[0]] || S.role ? " off" : "") + '" type="button" data-t="' + k[0] + '" title="' + esc(k[2]) + '" aria-pressed="' + !S.off[k[0]] + '">' + sw(k[0]) + esc(k[1]) + '<span class="n">' + (c[k[0]] || 0) + "</span></button>").join("") +
    '<div class="note">Squares are government, circles are volunteers and scientists, and diamonds are companies and people. An outline has closed. An outline with a centre was secret.</div><label class="chk"><input type="checkbox" id="cS"' + (S.size ? " checked" : "") + ">Size by number of people</label>" + (S.size ? '<div class="note">The name beside a marker is the body its size belongs to, with its headcount. Where several share a place, that is the largest of them, and the rest are listed when you point at it. The smallest markers have no headcount.</div>' : "") +
    '<div class="sec">Who is behind it</div>' + D.roles.map((r) => '<button class="fc' + (S.role && S.role !== r[0] ? " off" : "") + '" type="button" data-r="' + r[0] + '" aria-pressed="' + (S.role === r[0]) + '">' + esc(r[1]) + '<span class="n">' + E.filter((x) => x.role.includes(r[0]) && (!S.lv || x.lv === S.lv)).length + "</span></button>").join("");
  $$("#body [data-about]").forEach((l) => { const at = () => { const r = l.getBoundingClientRect(); showTip(ABOUT[l.dataset.about], r.left + 6, r.bottom - 8); }; l.onmouseenter = at; l.onmouseleave = hideTip; l.querySelector("input").onfocus = (e) => { if (e.target.matches(":focus-visible")) at(); }; l.querySelector("input").onblur = hideTip; });
  $$("[name=uf]").forEach((b) => b.onclick = () => { S.ufo = S.ufo === b.value ? "none" : b.value; panel(); if (ready) paint(); $('[name=uf][value="' + b.value + '"]').focus(); });
  $$("#body [data-lv]").forEach((b) => b.onclick = () => { S.lv = S.lv === b.dataset.lv ? null : b.dataset.lv; panel(); draw(); $('[data-lv="' + b.dataset.lv + '"]').focus(); }); $("#cN").onchange = (e) => { S.now = e.target.checked; if (ready) paint(); }; $("#cP").onchange = (e) => { S.pre = e.target.checked; paint(); }; $("#cW").onchange = (e) => { S.war = e.target.checked; paint(); }; $("#cS").onchange = (e) => { S.size = e.target.checked; panel(); draw(); $("#cS").focus(); };
  $$("#body .note [data-k]").forEach((b) => b.onclick = () => open(b.dataset.k, true));
  $$("#body [data-t]").forEach((b) => b.onclick = () => { if (S.role) S.role = null; else S.off[b.dataset.t] = !S.off[b.dataset.t]; panel(); draw(); });
  $$("#body [data-r]").forEach((b) => b.onclick = () => { const r = b.dataset.r; S.role = S.role === r ? null : r; panel(); draw(); if (S.role) roleList(r); else closeDet(); });
  $("#q").oninput = (e) => { const v = e.target.value.trim().toLowerCase(); $("#hits").innerHTML = v.length < 2 ? "" : E.filter((x) => (x.n + " " + x.c + " " + x.city).toLowerCase().includes(v)).slice(0, 12).map((x) => '<button type="button" data-k="' + x.k + '">' + esc(x.n) + '<span class="mute">' + esc(x.c) + "</span></button>").join("") + D.war.at.map((p, i) => [p, i]).filter((q) => q[0].slice(2, 5).join(" ").toLowerCase().includes(v)).slice(0, 8).map((q) => '<button type="button" data-w="' + q[1] + '">' + esc(q[0][3]) + '<span class="mute">' + esc(q[0][2]) + "</span></button>").join("") || '<div class="note">Nothing found.</div>'; bind($("#hits")); }; }
function roleList(r) { visit("r" + r, () => { S.role = r; panel(); draw(); roleList(r); }); const d = D.roles.find((x) => x[0] === r); det('<div class="kick">Who is behind it</div><h2>' + esc(d[1]) + '</h2><div class="note">' + esc(d[2]) + " The list is grouped by kind and is not a ranking.</div>" + ["mil", "per", "biz", "vol", "sci", "gov", "old", "sec"].flatMap((t) => E.filter((x) => x.t === t && x.role.includes(r))).map((x) => '<p class="run"><button type="button" data-k="' + x.k + '">' + esc(x.n) + ".</button> " + esc(x.why[r]) + "</p>").join("")); }

/* ---------- full views ---------- */
const money = (v) => v >= 1e9 ? "$" + (v / 1e9).toFixed(1) + " billion" : v >= 1e6 ? "$" + (v / 1e6).toFixed(1).replace(/\.0$/, "") + " million" : "$" + nf(v);
const KC = { uap: COL.gov, biz: COL.biz, cmp: "#8d968b" };
function wide(k) { visit("w" + k, () => wide(k)); const w = $("#wide"); w.innerHTML = '<button class="x" type="button" aria-label="Close">×</button>' + steps() + VIEW[k](); wire(w); w.classList.add("open"); document.body.classList.add("full"); w.scrollTop = 0; w.querySelector(".x").onclick = narrow; bind(w);
  w.querySelectorAll("[data-tip]").forEach((r) => { r.onmousemove = (e) => showTip(r.dataset.tip, e.clientX, e.clientY); r.onmouseleave = hideTip; });
  w.querySelectorAll("[data-s]").forEach((b) => b.onclick = () => { SORT = [b.dataset.s, SORT[0] === b.dataset.s ? -SORT[1] : (b.dataset.s === "n" || b.dataset.s === "t" || b.dataset.s === "c" || b.dataset.s === "lv" || b.dataset.s === "up" ? 1 : -1)]; wide("table"); }); }
function narrow() { $("#wide").classList.remove("open"); document.body.classList.remove("full"); hideTip(); }
let SORT = ["t", 1];
const dots = (a, lo, hi, fmt) => { const L = (v) => (Math.log10(v) - lo) / (hi - lo) * 78; return '<div class="plot">' + a.map((m) => '<div class="r" data-tip="' + esc(m.l + ": " + fmt(m.v) + ". " + (m.d || "")) + '">' + (m.u ? '<a href="' + esc(m.u) + '" target="_blank" rel="noopener">' + esc(m.l) + "</a>" : "<span>" + esc(m.l) + "</span>") + '<div class="t" style="--g:' + 78 / (hi - lo) + '%"><span class="d" style="--c:' + KC[m.k] + ";left:" + L(m.v) + '%"></span><span class="v" style="left:' + L(m.v) + '%">' + fmt(m.v) + "</span></div></div>").join("") + "</div>"; };
const VIEW = {
  table() { const val = (x) => SORT[0] === "age" ? age(x) : SORT[0] === "t" ? D.kinds.findIndex((k) => k[0] === x.t) : SORT[0] === "lv" ? D.levels.findIndex((l) => l[0] === x.lv)   : SORT[0] === "up" ? [...x.up].reverse().map((u) => u[0]).join(" ") : x[SORT[0]]; const a = E.filter((x) => x.t !== "per").sort((p, q) => { const u = val(p), v = val(q); if (u == null) return 1; if (v == null) return -1; return (typeof u === "string" ? u.localeCompare(v) : u - v) * SORT[1]; });
    const h = (k, l) => '<th><button type="button" data-s="' + k + '">' + l + (SORT[0] === k ? (SORT[1] > 0 ? " ↑" : " ↓") : "") + "</button></th>";
    return '<h2>Every organisation and programme</h2><p class="note">Click a heading to sort. For closed bodies, age is how long they ran. Falls under lists the office, agency or owner above each entry, nearest first, up to its country.</p><div class="tw"><table><tr>' + h("n", "Name") + h("t", "Kind") + h("up", "Falls under") + h("c", "Country") + h("lv", "Level") + h("a", "Years") + h("age", "Age") + h("ppl", "People") + "<th>Money</th><th>Released files</th></tr>" +
      a.map((x) => '<tr><td><button type="button" data-k="' + x.k + '">' + esc(x.n) + "</button></td><td>" + esc(KN[x.t]) + '</td><td class="up">' + upOf(x) + "</td><td>" + esc(x.c) + "</td><td>" + LN[x.lv] + '</td><td class="num">' + span(x) + '</td><td class="num">' + (age(x) == null ? "" : age(x) < 1 ? "under 1" : age(x)) + "</td><td>" + esc(x.pt) + "</td><td>" + esc(x.money) + "</td><td>" + x.files.map((f) => '<a href="' + esc(f[1]) + '" target="_blank" rel="noopener">' + esc(f[0]) + "</a>").join("<br>") + "</td></tr>").join("") + "</table></div>"; },
  ages() { const row = (x) => '<div class="r" data-tip="' + esc(x.n + ": " + span(x) + (x.u ? "" : ", " + yrs(age(x)))) + '"><button type="button" data-k="' + x.k + '">' + esc(x.n) + "</button>" + strip(ran(x), COL[FAM[x.t]]) + "</div>", ax = '<div class="r"><span></span>' + axis() + "</div>";
    const g = (t, ks) => "<h3>" + t + '</h3><div class="plot">' + ax + E.filter((x) => ks.includes(x.t) && x.a != null).sort((p, q) => p.a - q.a).map(row).join("") + "</div>";
    const R = E.filter((x) => (x.t === "gov" || x.t === "old" || D.study.includes(x.k)) && x.a != null), cs = uniq(R.map((x) => x.c)).map((c) => { const a = R.filter((x) => x.c === c).sort((p, q) => p.a - q.a), on = (y) => a.some((x) => ran(x)(y)); let n = 0; for (let y = T0; y <= NOW; y++) n += on(y); return { c: c, a: a, on: on, n: n, f: a[0].a, now: a.some((x) => x.t === "gov" && x.z == null) }; }).sort((p, q) => p.f - q.f);
    return "<h2>Timeline</h2><p>Each cell is one year, and a filled cell is a year of work. Where only released files were found, the filled years are those of the records.</p><h3>Government research, country by country</h3><p>The earliest found began in Finland in " + START + ". Sweden followed in 1934, and the United States in 1947. " + cs.filter((c) => c.now).length + " of these " + cs.length + ' countries still have official work with a known starting year. China also has official work, but no dates were found for it.</p><div class="plot">' + ax + cs.map((c) => '<div class="r" data-tip="' + esc(c.c + ": " + c.n + (c.n === 1 ? " year" : " years") + " with a known programme. " + c.a.map((x) => x.n + " (" + span(x) + ")").join(", ")) + '"><span>' + esc(c.c) + ' <span class="mute">from ' + c.f + "</span></span>" + strip(c.on, COL.gov) + "</div>").join("") + "</div>" + g("Government offices and programmes", ["gov", "old", "sec"]) + g("Volunteer and science groups", ["vol", "sci"]); },
  money() { const m = D.money.map((x) => ({ l: x[0], v: x[1], d: x[2], u: x[3], k: x[4] })), pp = D.people.map((x) => ({ l: x[0], v: x[1], u: x[2], k: x[3] }));
    return '<h2>Money and size</h2><p>Only one modern government UFO programme has a published price: 22 million dollars, spread over five years. The budget of the Pentagon\'s present office is classified, and no other government\'s UFO budget was found.</p><div class="stats four"><div><b>14 minutes</b>of the 2026 United States defence bill would pay for that whole five-year programme</div><div><b>18 days</b>of spending on US military bands would pay for it</div><div><b>One quarter</b>of an F-35A fighter is what it cost in all</div><div><b>166 to 1</b>is the ratio of military band personnel in 2016 to the 40 staff the Pentagon\'s UFO office reported in 2023</div></div>' +
      '<h3>Budgets compared</h3><div class="leg"><span><span class="sw" style="--c:' + KC.uap + '"></span>UFO work</span><span><span class="sw" style="--c:' + KC.biz + '"></span>Companies</span><span><span class="sw" style="--c:' + KC.cmp + '"></span>Rest of government</span></div><p class="note">Each gridline is ten times the one before it. The scale starts at 10,000 dollars. Years differ, and nothing is adjusted for inflation. Hover for what each figure covers.</p>' + dots(m, 4, 12, money) +
      '<h3>People compared</h3><p class="note">Each gridline is ten times the one before it, starting at one person.</p>' + dots(pp, 0, 5, nf) +
      '<h3>Defence money and the 2023 Disclosure Act</h3><p>The two House chairs named in reporting as opponents of the act both received defence industry donations. The reports do not show that donations affected what they did.</p><div class="tw"><table><tr><th>Who</th><th>Years</th><th>Donations</th></tr><tr><td>Mike Rogers</td><td class="num">2021 to 2022</td><td>$282,350 from miscellaneous defence donors. Lockheed Martin was the largest contributor, at $60,750.</td></tr><tr><td>Mike Rogers</td><td class="num">2023 to 2024</td><td>$121,200 from miscellaneous defence donors</td></tr><tr><td>Mike Turner</td><td class="num">2023 to 2024</td><td>$62,350 from miscellaneous defence donors and $46,300 from defence aerospace</td></tr></table></div><p class="note">OpenSecrets figures, as reported by <a href="' + BY.p_rogers.src[0][1] + '" target="_blank" rel="noopener">The Debrief</a>.</p>'; },
  method() { return $("#methodT").innerHTML; },
};
$$("[data-w]").forEach((b) => b.onclick = () => wide(b.dataset.w));
function fold(m) { $("#key").classList.toggle("min", m); $("#fold").textContent = m ? "+" : "−"; }
$("#fold").onclick = () => { const m = !$("#key").classList.contains("min"); fold(m); if (!m && innerWidth < 1000) closeDet(); };
function views(o) { $("#opt").classList.toggle("open", o); $("#optb").classList.toggle("on", o); $("#optb").setAttribute("aria-expanded", o); }
$("#optb").onclick = () => { const o = !$("#opt").classList.contains("open"); if (o && innerWidth < 1200) closeDet(); views(o); };
$("#bases").innerHTML = CulpritsBasemaps.list.map((b) => '<label><input type="radio" name="bm" value="' + b[0] + '"' + (b[0] === "atlas" ? " checked" : "") + ">" + esc(b[1]) + "</label>").join("") + '<label><input type="checkbox" id="flat">Flat map</label>';
$$("[name=bm]").forEach((r) => r.onchange = () => BM.set(r.value)); // The flat map can be dragged past its edges and zoomed out until it floats among the stars. The globe keeps its own limits.
let flat = false;
function freeFlat() { try { if (flat) { map.setMinZoom(-2); map.setTransformConstrain((ll, z) => ({ center: new maplibregl.LngLat(Math.max(-540, Math.min(540, ll.lng)), Math.max(-88, Math.min(88, ll.lat))), zoom: Math.max(-2, z) })); } else { map.setTransformConstrain(null); map.setMinZoom(0); } } catch (e) { console.warn(e); } }
$("#flat").onchange = (e) => { flat = e.target.checked; map.setProjection({ type: flat ? "mercator" : "globe" }); freeFlat(); setTimeout(freeFlat, 60); setTimeout(freeFlat, 600); };
/* Stars: fixed pattern, redrawn only when the window changes size. */
function stars() { const c = $("#stars"), d = Math.min(2, devicePixelRatio || 1), w = innerWidth, h = innerHeight, g = c.getContext("2d"); c.width = w * d; c.height = h * d; g.scale(d, d); let s = 7; const r = () => (s = s * 16807 % 2147483647) / 2147483647;
  for (let i = 0, n = w * h / 1500; i < n; i++) { const m = Math.pow(r(), 5), x = r() * w, y = r() * h, t = r(); g.globalAlpha = .22 + .7 * m + .12 * r(); g.fillStyle = t < .12 ? "#ffd9b8" : t < .35 ? "#bcd4ff" : "#fff"; g.beginPath(); g.arc(x, y, .35 + 1.05 * m, 0, 7); g.fill(); } }
stars(); addEventListener("resize", stars);
addEventListener("keydown", (e) => { if (e.key === "Escape") { if (document.body.classList.contains("full")) narrow(); else closeDet(); } });
if (innerWidth <= 820) fold(true);
panel();
