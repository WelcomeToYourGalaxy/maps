(function () {
"use strict";
/* Who Invaded Whom: a world history told as invasions, each tied to what caused it and what it caused.
   Everything shown comes from the data inside this file; only the basemap tiles and the pictures are fetched. */
const D = window.WI, PL = D.P;
const $ = (s, r) => (r || document).querySelector(s);
const $$ = (s, r) => Array.from((r || document).querySelectorAll(s));
const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const FC = (f) => ({ type: "FeatureCollection", features: f });
const norm = (s) => String(s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9]+/g, " ").trim();

/* ---------- years ---------- */
const NOW = 2026;
function fy(y) {
  y = Math.round(y);
  if (y <= -10000) return Math.round(-y / 1000).toLocaleString("en-US") + ",000 years ago";
  if (y < 0) return -y + " BCE";
  return y < 1000 ? y + " CE" : String(y);
}
function fspan(a, b) {
  if (a === b) return fy(a);
  if (a <= -10000 && b <= -10000) return Math.round(-a / 1000) + ",000 to " + Math.round(-b / 1000) + ",000 years ago";
  if (a < 0 && b < 0) return -a + " to " + -b + " BCE";
  if (a < 0) return fy(a) + " to " + fy(b);
  if (b >= NOW) return a + " to the present";
  return a + " to " + b + (b < 1000 ? " CE" : "");
}

/* ---------- nodes: invasions, things, moments ---------- */
const EV = D.events, ERAS = D.eras, ENTS = D.ents, N = {};
const place = (k) => { const p = Array.isArray(k) ? k : PL[k]; if (!p) throw new Error("no place " + k); return p; };
EV.forEach((e) => {
  e.type = "ev"; N[e.id] = e;
  e.tracks = ["r", "r2", "r3", "r4", "r5", "r6"].filter((k) => e[k]).map((k) => e[k].map((w) => { const p = place(w[0]); return { lng: p[0], lat: p[1], y: w[1], note: w[2] || "", name: p[2] || "" }; }));
  const all = [].concat.apply([], e.tracks), noted = e.tracks[0].filter((w) => w.note);
  const a = noted.length ? noted[noted.length - 1] : e.tracks[0][e.tracks[0].length - 1];
  e.at = [a.lng, a.lat]; e.year = e.y[0]; e.title = e.t; e.nseg = e.tracks.reduce((s, t) => s + Math.max(1, t.length - 1), 0); e.pts = all;
});
EV.sort((a, b) => a.y[0] - b.y[0] || a.y[1] - b.y[1]);
EV.forEach((e, i) => { e.i = i; });
ENTS.forEach((n) => { n.type = "en"; N[n.id] = n; const p = place(n.at); n.at = [p[0], p[1]]; n.year = n.y; n.title = n.n; });
ERAS.forEach((r, i) => { r.type = "era"; r.i = i; r.title = r.t; r.year = r.at; N[r.id] = r; });
const KIND = { thing: "Goods, tools and diseases", idea: "Faiths, languages and ideas", org: "Organisations", event: "Other events", holiday: "Holidays", country: "Countries today", place: "Places" };
const KIND1 = { thing: "Goods, tools, diseases", idea: "Faith, language or idea", org: "Organisation", event: "Event", holiday: "Holiday", country: "Country today", place: "Place" };
const kindOf = (n) => (n.type === "ev" ? (n.kind === "consequence" ? "A consequence" : "Invasion") : n.type === "era" ? "The world at one moment" : KIND1[n.k] || "");

/* the links: who led to whom, with the sentence that says how */
const OUT = {}, INN = {};
function link(a, b, how) { if (!N[a] || !N[b]) throw new Error("bad link " + a + " > " + b); (OUT[a] = OUT[a] || []).push({ to: b, how }); (INN[b] = INN[b] || []).push({ from: a, how }); }
EV.forEach((e) => (e.to || []).forEach((t) => link(e.id, t[0], t[1])));
ENTS.forEach((n) => (n.ln || []).forEach((l) => (l[2] === "out" ? link(n.id, l[0], l[1]) : link(l[0], n.id, l[1]))));
const byYear = (a, b) => N[a.to || a.from || a].year - N[b.to || b.from || b].year;
Object.keys(OUT).forEach((k) => OUT[k].sort(byYear)); Object.keys(INN).forEach((k) => INN[k].sort(byYear));
const eraOf = (y) => ERAS.find((r) => y >= r.y[0] && y <= r.y[1]) || (y < ERAS[0].y[0] ? ERAS[0] : ERAS[ERAS.length - 1]);

/* ---------- colours: one set per basemap, drawn from that basemap's own family. No orange, yellow or neon. ---------- */
const PAL = {
  hell:      { ui: ["#8e3a3e", "#e8aaa4", "#14080a"], card: "rgba(22,9,11,.95)", edge: "#4a2226", rt: "#fdf0e8", rtp: "#d9a39a", halo: "#14080a", lab: "#f3dcd6", labh: "rgba(12,4,5,.85)", fo: 0.4,
               pol: ["#c4686e", "#9a7f8c", "#d9a39a", "#7d5560", "#b58a94", "#a3a3ad", "#8c4a52", "#cdb7b0"] },
  night:     { ui: ["#326c9f", "#95c6e4", "#06101c"], card: "rgba(8,16,26,.95)", edge: "#1d3147", rt: "#f1f8fc", rtp: "#8fc0dd", halo: "#04101c", lab: "#dcebf5", labh: "rgba(2,6,14,.85)", fo: 0.4,
               pol: ["#5b8fc0", "#7fb5b0", "#8a94c8", "#4f7a9c", "#a9bcd6", "#6a8f88", "#9c8fb8", "#c2d4de"] },
  outlines:  { ui: ["#4f6f8f", "#a9c4dc", "#0c1012"], card: "rgba(14,18,20,.95)", edge: "#2c3640", rt: "#f2f4f6", rtp: "#a9c4dc", halo: "#0a0c0e", lab: "#e8ecef", labh: "rgba(8,10,12,.85)", fo: 0.42,
               pol: ["#7098c4", "#93a8a0", "#a59ab8", "#6f8794", "#b4bcc8", "#8f6f78", "#7d9168", "#c9c2b4"] },
  satellite: { ui: ["#4f7a52", "#b3d39a", "#0a120c"], card: "rgba(10,18,12,.95)", edge: "#2a3d2c", rt: "#f6f3e6", rtp: "#b3d39a", halo: "#0a120c", lab: "#f0eedd", labh: "rgba(8,14,9,.85)", fo: 0.45,
               pol: ["#8fb07e", "#c9b49c", "#7fa8a0", "#a98f78", "#b9c8a0", "#8d8fa8", "#6f9478", "#d6cdb8"] },
  atlas:     { ui: ["#3f6b45", "#a9c79a", "#0c140e"], card: "rgba(12,20,14,.95)", edge: "#2f4632", rt: "#2a1e16", rtp: "#5c3e2a", halo: "#f6f0e0", lab: "#241a12", labh: "rgba(246,240,224,.85)", fo: 0.38,
               pol: ["#7c2a22", "#3e4a36", "#2f4a5c", "#6a4658", "#5c3e2a", "#55585c", "#44703f", "#8a5440"] },
};
PAL.none = PAL.night;
let C = PAL.hell, curBase = "hell";

/* ---------- state ---------- */
const S = { year: -70000, snap: -1, playing: false, speed: 1, pol: true, names: true, past: true, tab: "ev", free: false };
const A = { ev: null, el: 0, dur: 1, done: false, hold: 0, wp: -1, follow: false, last: 0 };
let map = null, proj = "globe", ready = false;

/* ---------- geometry ---------- */
const RAD = Math.PI / 180;
function gcPt(a, b, t) {
  const f1 = a[1] * RAD, l1 = a[0] * RAD, f2 = b[1] * RAD, l2 = b[0] * RAD;
  const d = 2 * Math.asin(Math.sqrt(Math.sin((f2 - f1) / 2) ** 2 + Math.cos(f1) * Math.cos(f2) * Math.sin((l2 - l1) / 2) ** 2));
  if (d < 1e-9) return [a[0], a[1]];
  const k1 = Math.sin((1 - t) * d) / Math.sin(d), k2 = Math.sin(t * d) / Math.sin(d);
  const x = k1 * Math.cos(f1) * Math.cos(l1) + k2 * Math.cos(f2) * Math.cos(l2), y = k1 * Math.cos(f1) * Math.sin(l1) + k2 * Math.cos(f2) * Math.sin(l2), z = k1 * Math.sin(f1) + k2 * Math.sin(f2);
  return [Math.atan2(y, x) / RAD, Math.atan2(z, Math.sqrt(x * x + y * y)) / RAD];
}
function gcDeg(a, b) { const f1 = a[1] * RAD, f2 = b[1] * RAD, dl = (b[0] - a[0]) * RAD; return 2 * Math.asin(Math.sqrt(Math.sin((f2 - f1) / 2) ** 2 + Math.cos(f1) * Math.cos(f2) * Math.sin(dl / 2) ** 2)) / RAD; }
function dense(a, b, upto) { const n = Math.max(2, Math.ceil(gcDeg(a, b) / 2)), out = [], m = upto == null ? 1 : upto; for (let i = 0; i <= n; i++) { const t = i / n; if (t >= m) { out.push(gcPt(a, b, m)); break; } out.push(gcPt(a, b, t)); } return out; }
/* a line that crosses the date line is cut in two there, so it never streaks across a flat map */
function cut(coords) { const lines = [[]]; coords.forEach((c, i) => { if (i && Math.abs(c[0] - coords[i - 1][0]) > 180) lines.push([]); lines[lines.length - 1].push(c); }); return lines.filter((l) => l.length > 1); }
function bearing(a, b) { const y = Math.sin((b[0] - a[0]) * RAD) * Math.cos(b[1] * RAD), x = Math.cos(a[1] * RAD) * Math.sin(b[1] * RAD) - Math.sin(a[1] * RAD) * Math.cos(b[1] * RAD) * Math.cos((b[0] - a[0]) * RAD); return Math.atan2(y, x) / RAD; }
function trackCoords(t, q) {           // the track drawn up to q segments (q may be fractional)
  const out = [[t[0].lng, t[0].lat]];
  for (let i = 0; i < t.length - 1 && i < q; i++) { const part = dense([t[i].lng, t[i].lat], [t[i + 1].lng, t[i + 1].lat], Math.min(1, q - i)); for (let j = 1; j < part.length; j++) out.push(part[j]); }
  return out;
}
const lineF = (coords, p) => { const ls = cut(coords); return ls.length ? { type: "Feature", properties: p || {}, geometry: ls.length === 1 ? { type: "LineString", coordinates: ls[0] } : { type: "MultiLineString", coordinates: ls } } : null; };
const ptF = (c, p) => ({ type: "Feature", properties: p || {}, geometry: { type: "Point", coordinates: c } });

const PAST = FC(EV.map((e) => { const ls = [].concat.apply([], e.tracks.map((t) => cut(trackCoords(t, 99)))); return { type: "Feature", properties: { id: e.id, y0: e.y[0], y1: e.y[1], t: e.t }, geometry: { type: "MultiLineString", coordinates: ls } }; }));
const DOTS = FC(EV.map((e) => ptF(e.at, { id: e.id, y0: e.y[0], t: e.t })));

/* ---------- borders: one picture of the world's states per date, unpacked when first needed ---------- */
const SN = D.snaps, SNC = {};
function unring(s) { const out = []; let i = 0, x = 0, y = 0; const rd = () => { let r = 0, sh = 0, b; do { b = s.charCodeAt(i++) - 63; r |= (b & 31) << sh; sh += 5; } while (b >= 32); return r & 1 ? ~(r >> 1) : r >> 1; }; while (i < s.length) { x += rd(); y += rd(); out.push([x / 100, y / 100]); } return out; }
function hash(s) { let h = 7; for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) >>> 0; return h; }
function ringArea(r) { let a = 0, cx = 0, cy = 0; for (let i = 0, j = r.length - 1; i < r.length; j = i++) { const f = r[j][0] * r[i][1] - r[i][0] * r[j][1]; a += f; cx += (r[j][0] + r[i][0]) * f; cy += (r[j][1] + r[i][1]) * f; } a /= 2; return a ? { a: Math.abs(a), c: [cx / (6 * a), cy / (6 * a)] } : { a: 0, c: r[0] }; }
function snap(i) {
  if (SNC[i]) return SNC[i];
  const polys = [], labs = [];
  SN[i][1].forEach((f) => {
    const name = f[0], subj = f[1] || "", P = f[2].map((p) => p.map(unring));
    let best = { a: -1 }; P.forEach((p) => { const r = ringArea(p[0]); r.a *= Math.cos(r.c[1] * RAD); if (r.a > best.a) best = r; });
    const props = { n: name, s: subj, c: hash(subj || name) % 8 };
    polys.push({ type: "Feature", properties: props, geometry: { type: "MultiPolygon", coordinates: P } });
    labs.push(ptF(best.c, { n: name, k: Math.sqrt(best.a) }));
  });
  return (SNC[i] = { polys: FC(polys), labs: FC(labs) });
}
function snapIdx(y) { let k = 0; for (let i = 0; i < SN.length; i++) if (SN[i][0] <= y) k = i; return k; }

/* ---------- layout helpers ---------- */
const wide = () => innerWidth > 900;
function pad() {
  const k = $("#key"), d = $("#dock");
  return { left: wide() && !k.classList.contains("min") ? k.getBoundingClientRect().right + 16 : 16,
           right: wide() ? (document.body.classList.contains("det-open") ? 464 : 324) : 16,
           top: d.classList.contains("on") && wide() ? d.getBoundingClientRect().bottom + 14 : 24, bottom: 176 };
}
function startZoom() {
  const pd = pad(), W = innerWidth - pd.left - pd.right, H = innerHeight - pd.top - pd.bottom;
  if (proj === "mercator") return Math.log2(Math.max(200, Math.min(W * 0.98, H / 0.66)) / 512);
  return Math.max(0.25, Math.log2(0.9 * Math.max(220, Math.min(H, W)) * Math.PI / 512));
}
function freeFlat() {
  try {
    if (proj === "mercator") { map.setTransformConstrain((ll, z) => ({ center: new maplibregl.LngLat(Math.max(-540, Math.min(540, ll.lng)), Math.max(-89.9, Math.min(89.9, ll.lat))), zoom: Math.max(-3, z) })); try { map.setMinZoom(-3); } catch (e) {} }
    else { map.setTransformConstrain(null); try { map.setMinZoom(0); } catch (e) {} }
  } catch (e) {}
}
function wholeWorld(lng) { map.flyTo({ center: [proj === "mercator" ? 0 : lng == null ? 15 : lng, proj === "mercator" ? 18 : 22], zoom: startZoom(), padding: pad(), duration: 1200 }); }
/* bring a set of points into view; a set wider than one face of the globe is followed instead */
function frameOn(pts, dur) {
  let w = 999, e = -999, s = 90, n = -90, prev = null;
  pts.forEach((p) => { let x = p[0]; if (prev != null) { while (x - prev > 180) x -= 360; while (x - prev < -180) x += 360; } prev = x; w = Math.min(w, x); e = Math.max(e, x); s = Math.min(s, p[1]); n = Math.max(n, p[1]); });
  if (e - w > 130) return false;
  const pd = pad(), W = Math.max(160, innerWidth - pd.left - pd.right), H = Math.max(160, innerHeight - pd.top - pd.bottom);
  const my = (la) => (1 - Math.log(Math.tan(Math.PI / 4 + clamp(la, -84, 84) * RAD / 2)) / Math.PI) / 2;
  const sx = Math.max(3, (e - w) * 1.3), sy = Math.max(0.012, (my(s) - my(n)) * 1.35);
  const z = clamp(Math.min(Math.log2(W * 360 / (sx * 512)), Math.log2(H / (sy * 512))), proj === "globe" ? 1.2 : 0.6, 5.4);
  const yc = (my(s) + my(n)) / 2, latc = (2 * Math.atan(Math.exp(Math.PI * (1 - 2 * yc))) - Math.PI / 2) / RAD;
  let lc = (w + e) / 2; while (lc > 180) lc -= 360; while (lc < -180) lc += 360;
  map.flyTo({ center: [lc, latc], zoom: z, padding: pd, duration: dur || 1500 });
  return true;
}

/* ---------- the map ---------- */
const MY = ["wi-pol-fill", "wi-pol-line", "wi-past", "wi-conn", "wi-cur-halo", "wi-cur", "wi-dots", "wi-wp", "wi-head", "wi-pol-lab", "wi-wp-lab", "wi-conn-pt", "wi-conn-lab"];
const BM = CulpritsBasemaps.create("map", {
  initial: "hell", projection: "globe", center: [25, 18], zoom: 1.3,
  onApply: (k) => {
    C = PAL[k] || PAL.night; curBase = k;
    const rs = document.documentElement.style;
    rs.setProperty("--accent", C.ui[0]); rs.setProperty("--accent-hi", C.ui[1]); rs.setProperty("--bg", C.ui[2]); rs.setProperty("--card", C.card); rs.setProperty("--line", C.edge);
    rs.setProperty("--rt", C.rt); rs.setProperty("--rtp", C.rtp); rs.setProperty("--halo", C.halo);
    if (ready) { paint(); MY.forEach((id) => { if (map.getLayer(id)) map.moveLayer(id); }); }
  },
  onReady: () => init(),
});
map = window.wiMap = BM.maplibre;
map.addControl(new maplibregl.NavigationControl({ showCompass: false }), "bottom-right");

function arrowImg() {
  const s = 44, c = document.createElement("canvas"); c.width = c.height = s; const g = c.getContext("2d");
  g.beginPath(); g.moveTo(s / 2, 5); g.lineTo(s - 9, s - 8); g.lineTo(s / 2, s - 15); g.lineTo(9, s - 8); g.closePath();
  g.lineJoin = "round"; g.lineWidth = 5; g.strokeStyle = C.halo; g.stroke(); g.fillStyle = C.rt; g.fill();
  const d = g.getImageData(0, 0, s, s); if (map.hasImage("wi-arrow")) map.removeImage("wi-arrow"); map.addImage("wi-arrow", { width: s, height: s, data: d.data }, { pixelRatio: 2 });
}
function addLayers() {
  const src = (id, data) => map.addSource(id, { type: "geojson", data: data || FC([]) });
  src("wi-pol"); src("wi-pollab"); src("wi-past", PAST); src("wi-dots", DOTS); src("wi-cur"); src("wi-wp"); src("wi-head"); src("wi-conn"); src("wi-connpt");
  const F = ["EBGaramond-SemiBold"];
  map.addLayer({ id: "wi-pol-fill", type: "fill", source: "wi-pol", paint: {} });
  map.addLayer({ id: "wi-pol-line", type: "line", source: "wi-pol", paint: { "line-width": ["interpolate", ["linear"], ["zoom"], 1, 0.5, 5, 1.2] } });
  map.addLayer({ id: "wi-past", type: "line", source: "wi-past", layout: { "line-cap": "round", "line-join": "round" }, paint: { "line-width": 1.3, "line-opacity": 0.5 } });
  map.addLayer({ id: "wi-conn", type: "line", source: "wi-conn", layout: { "line-cap": "round" }, paint: { "line-width": 2.2, "line-dasharray": [1.5, 1.6] } });
  map.addLayer({ id: "wi-cur-halo", type: "line", source: "wi-cur", layout: { "line-cap": "round", "line-join": "round" }, paint: { "line-width": 6.5, "line-opacity": 0.6 } });
  map.addLayer({ id: "wi-cur", type: "line", source: "wi-cur", layout: { "line-cap": "round", "line-join": "round" }, paint: { "line-width": 2.8 } });
  map.addLayer({ id: "wi-dots", type: "circle", source: "wi-dots", paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 2.6, 5, 4.5], "circle-stroke-width": 1.4, "circle-opacity": 0.95 } });
  map.addLayer({ id: "wi-wp", type: "circle", source: "wi-wp", paint: { "circle-radius": 4.2, "circle-stroke-width": 2 } });
  map.addLayer({ id: "wi-head", type: "symbol", source: "wi-head", layout: { "icon-image": "wi-arrow", "icon-rotate": ["get", "b"], "icon-rotation-alignment": "map", "icon-allow-overlap": true, "icon-ignore-placement": true, "icon-size": 0.9 } });
  map.addLayer({ id: "wi-pol-lab", type: "symbol", source: "wi-pollab", layout: { "text-field": ["get", "n"], "text-font": F, "text-size": ["interpolate", ["linear"], ["get", "k"], 1, 10, 8, 12.5, 30, 16], "symbol-sort-key": ["-", 0, ["get", "k"]], "text-max-width": 7, "text-letter-spacing": 0.04, "text-padding": 3 },
    paint: { "text-halo-width": 1.3, "text-halo-blur": 0.5, "text-opacity": ["interpolate", ["linear"], ["zoom"], 0.6, ["case", [">", ["get", "k"], 9], 0.95, 0], 2.4, ["case", [">", ["get", "k"], 3.5], 0.95, 0], 4, 0.95] } });
  map.addLayer({ id: "wi-wp-lab", type: "symbol", source: "wi-wp", layout: { "text-field": ["get", "n"], "text-font": F, "text-size": 13.5, "text-variable-anchor": ["left", "right", "top", "bottom"], "text-radial-offset": 0.7, "text-allow-overlap": false, "text-optional": true, "symbol-sort-key": ["-", 0, ["get", "o"]] }, paint: { "text-halo-width": 1.8 } });
  map.addLayer({ id: "wi-conn-pt", type: "circle", source: "wi-connpt", paint: { "circle-radius": 6, "circle-stroke-width": 2 } });
  map.addLayer({ id: "wi-conn-lab", type: "symbol", source: "wi-connpt", layout: { "text-field": ["get", "n"], "text-font": F, "text-size": 13.5, "text-variable-anchor": ["top", "bottom", "left", "right"], "text-radial-offset": 0.8, "text-allow-overlap": true, "text-max-width": 9 }, paint: { "text-halo-width": 2 } });
}
function paint() {
  arrowImg();
  const m = ["match", ["get", "c"]]; C.pol.forEach((c, i) => { if (i < 7) m.push(i, c); }); m.push(C.pol[7]);
  const P = (l, k, v) => map.setPaintProperty(l, k, v);
  P("wi-pol-fill", "fill-color", m); P("wi-pol-fill", "fill-opacity", C.fo);
  P("wi-pol-line", "line-color", m); P("wi-pol-line", "line-opacity", 0.9);
  P("wi-past", "line-color", C.rtp); P("wi-cur-halo", "line-color", C.halo); P("wi-cur", "line-color", C.rt); P("wi-conn", "line-color", C.ui[1]);
  P("wi-dots", "circle-color", C.rtp); P("wi-dots", "circle-stroke-color", C.halo);
  P("wi-wp", "circle-color", C.rt); P("wi-wp", "circle-stroke-color", C.halo);
  P("wi-conn-pt", "circle-color", C.ui[1]); P("wi-conn-pt", "circle-stroke-color", C.halo);
  ["wi-pol-lab", "wi-wp-lab", "wi-conn-lab"].forEach((l) => { P(l, "text-color", C.lab); P(l, "text-halo-color", C.labh); });
}
function vis() {
  const v = (id, on) => map.setLayoutProperty(id, "visibility", on ? "visible" : "none");
  v("wi-pol-fill", S.pol); v("wi-pol-line", S.pol); v("wi-pol-lab", S.pol && S.names); v("wi-past", S.past);
}
/* how far back earlier routes stay on screen: longer in the deep past, where little else is drawn */
const win = (y) => (y < -3000 ? 1e6 : y < 0 ? 900 : y < 1400 ? 350 : y < 1800 ? 180 : 90);
function filters() {
  const y = S.year, cur = A.ev ? A.ev.id : "";
  map.setFilter("wi-past", ["all", ["<=", ["get", "y0"], y], [">=", ["get", "y1"], y - win(y)], ["!=", ["get", "id"], cur]]);
  map.setFilter("wi-dots", ["all", ["<=", ["get", "y0"], y], ["!=", ["get", "id"], cur]]);
}

/* ---------- time ---------- */
const SEG = [[-300000, 0], [-10000, 0.045], [-3500, 0.08], [-500, 0.17], [500, 0.30], [1400, 0.45], [1800, 0.66], [1900, 0.78], [2030, 1]];
const TW = 6400;
function xOf(y) { y = clamp(y, SEG[0][0], 2030); for (let i = 1; i < SEG.length; i++) if (y <= SEG[i][0]) return TW * (SEG[i - 1][1] + (SEG[i][1] - SEG[i - 1][1]) * (y - SEG[i - 1][0]) / (SEG[i][0] - SEG[i - 1][0])); return TW; }
function yOf(x) { const f = clamp(x / TW, 0, 1); for (let i = 1; i < SEG.length; i++) if (f <= SEG[i][1]) return SEG[i - 1][0] + (SEG[i][0] - SEG[i - 1][0]) * (f - SEG[i - 1][1]) / (SEG[i][1] - SEG[i - 1][1]); return 2030; }
function setYear(y, keep) {
  S.year = Math.min(y, NOW);
  const i = snapIdx(S.year);
  if (i !== S.snap) { S.snap = i; const sn = snap(i); map.getSource("wi-pol").setData(sn.polys); map.getSource("wi-pollab").setData(sn.labs); }
  filters();
  $("#tlYear").textContent = fy(S.year);
  const r = eraOf(S.year); if (S.era !== r) { S.era = r; $("#tlEra").innerHTML = "The world at this time: <b>" + esc(r.t) + "</b>"; $$(".era").forEach((el) => el.classList.toggle("cur", el.dataset.id === r.id)); }
  const x = xOf(S.year), sc = $("#tlScroll"); $("#tlCur").style.left = x + "px";
  if (!keep && (x < sc.scrollLeft + 60 || x > sc.scrollLeft + sc.clientWidth - 60)) sc.scrollLeft = x - sc.clientWidth * 0.4;
}

/* ---------- playing one invasion: the route grows stop by stop ---------- */
const evDur = (e) => clamp(2400 + 1150 * e.nseg, 5200, 17000);
function drawCur(e, p) {
  const g = p * e.nseg; let acc = 0; const lines = [], wps = [], heads = []; let year = e.y[0], lastNote = null, reached = 0; const seen = {};
  e.tracks.forEach((t) => {
    const n = Math.max(1, t.length - 1), q = clamp(g - acc, 0, n); acc += n;
    if (g < acc - n) return;
    const co = trackCoords(t, q); const f = lineF(co, {}); if (f) lines.push(f);
    for (let i = 0; i < t.length && i <= q + 1e-6; i++) { const key = t[i].lng + "," + t[i].lat; if (!seen[key]) { seen[key] = 1; wps.push(ptF([t[i].lng, t[i].lat], { n: t[i].name, o: reached })); } reached++; lastNote = t[i]; }
    if (g < acc && g >= acc - n) { const i = Math.min(t.length - 2, Math.floor(q)), fr = q - i; if (t.length > 1) year = t[i].y + (t[i + 1].y - t[i].y) * fr; else year = t[0].y; }
    if (co.length > 1 && q > 0.02) heads.push(ptF(co[co.length - 1], { b: bearing(co[co.length - 2], co[co.length - 1]) }));
  });
  if (p >= 1) year = Math.max(year, Math.min(e.y[1], NOW));
  map.getSource("wi-cur").setData(FC(lines)); map.getSource("wi-wp").setData(FC(wps)); map.getSource("wi-head").setData(FC(heads));
  if (reached !== A.wp) {
    A.wp = reached;
    $("#dock .s-n").innerHTML = lastNote ? "<b>" + esc(fy(lastNote.y)) + " &middot; " + esc(lastNote.name) + (lastNote.note ? ".</b> " + esc(lastNote.note) : "</b>") : "";
    if (A.follow && !S.free && wps.length) { const c = wps[wps.length - 1].geometry.coordinates; map.easeTo({ center: c, zoom: Math.max(map.getZoom(), 2.2), padding: pad(), duration: 1300 }); }
  }
  if (Math.abs(year - S.year) >= 1 || p >= 1) setYear(Math.round(year));
}
function showDock(e) {
  const d = $("#dock");
  d.innerHTML = '<button class="bx" title="Close this note">&times;</button><div class="s-y">' + esc(fspan(e.y[0], e.y[1])) + " &middot; " + esc(e.a) + " &rarr; " + esc(e.d) + '</div><div class="s-h">' + esc(e.t) + '</div><div class="s-w"><b style="font-weight:400;color:var(--accent-hi)">Why:</b> ' + esc(e.why) + '</div><div class="s-n"></div><div class="s-m">Open the full account &rsaquo;</div>';
  d.classList.add("on"); d.onclick = (ev) => { if (ev.target.classList.contains("bx")) { d.classList.remove("on"); return; } pause(); openNode(e.id); };
}
function startEvent(e, o) {
  o = o || {}; clearConn();
  A.ev = e; A.el = 0; A.dur = evDur(e); A.done = false; A.hold = 0; A.wp = -1; A.fresh = true; S.free = false;
  showDock(e); setYear(e.y[0]); A.fresh = false;
  A.follow = !frameOn(e.pts.map((w) => [w.lng, w.lat]), 1500);
  if (A.follow) map.flyTo({ center: [e.tracks[0][0].lng, e.tracks[0][0].lat], zoom: 2.2, padding: pad(), duration: 1400 });
  $$(".ev").forEach((el) => el.classList.toggle("cur", el.dataset.id === e.id)); $$("#ilist .li").forEach((el) => el.classList.toggle("cur", el.dataset.id === e.id));
  const cur = $("#ilist .li.cur"), il = $("#ilist"); if (cur && S.playing) il.scrollTop = cur.offsetTop - il.offsetTop - il.clientHeight / 2 + 20;
  A.last = performance.now(); if (!A.raf) A.raf = requestAnimationFrame(frame);
}
function frame(now) {
  A.raf = 0; const dt = Math.min(100, now - A.last); A.last = now;
  if (A.ev && !A.paused) {
    if (!A.done) { A.el += dt * S.speed; const p = clamp(A.el / A.dur, 0, 1); drawCur(A.ev, p); if (p >= 1) { A.done = true; A.hold = 0; } }
    else if (S.playing) { A.hold += dt * S.speed; if (A.hold > 2200) { if (A.ev.i < EV.length - 1) startEvent(EV[A.ev.i + 1]); else pause(); } }
  }
  if (A.ev && (!A.done || S.playing)) A.raf = requestAnimationFrame(frame);
}
function kick() { A.last = performance.now(); if (!A.raf) A.raf = requestAnimationFrame(frame); }
function play() {
  S.playing = true; A.paused = false; $("#tlPlay").innerHTML = "&#10073;&#10073; Pause"; closeDet(true);
  if (!A.ev) { const nx = EV.find((e) => e.y[0] >= S.year) || EV[0]; startEvent(nx); } else if (A.done && A.ev.i < EV.length - 1) startEvent(EV[A.ev.i + 1]); else { showDock(A.ev); kick(); }
}
function pause() { S.playing = false; $("#tlPlay").innerHTML = "&#9654; Play"; }
function step(d) { const i = A.ev ? A.ev.i + d : Math.max(0, EV.findIndex((e) => e.y[0] >= S.year)); startEvent(EV[clamp(i, 0, EV.length - 1)]); kick(); }
function clearCur() { A.ev = null; ["wi-cur", "wi-wp", "wi-head"].forEach((s) => map.getSource(s).setData(FC([]))); $("#dock").classList.remove("on"); $$(".ev.cur").forEach((el) => el.classList.remove("cur")); }
function goYear(y, keep) { pause(); clearCur(); clearConn(); setYear(Math.round(y), keep); }

/* ---------- connections drawn on the map ---------- */
let connTimer = 0;
function clearConn() { clearInterval(connTimer); if (!ready) return; map.getSource("wi-conn").setData(FC([])); map.getSource("wi-connpt").setData(FC([])); }
/* pairs: [[fromId, toId]...]; the lines are drawn one after another, oldest first, with the year moving along */
function drawConn(ids, pairs) {
  pause(); clearCur(); clearConn();
  const pts = ids.map((id) => N[id].at);
  if (!frameOn(pts, 1400)) wholeWorld(pts[0][0]);
  const lines = [], shown = {}; let k = 0;
  const put = (id) => { shown[id] = 1; };
  const flush = () => { map.getSource("wi-conn").setData(FC(lines.filter(Boolean))); map.getSource("wi-connpt").setData(FC(ids.filter((id) => shown[id]).map((id, i) => ptF(N[id].at, { n: N[id].title })))); };
  put(pairs.length ? pairs[0][0] : ids[0]); flush(); setYear(Math.min(NOW, N[ids[0]].year));
  connTimer = setInterval(() => {
    if (k >= pairs.length) { clearInterval(connTimer); return; }
    const a = N[pairs[k][0]], b = N[pairs[k][1]];
    if (gcDeg(a.at, b.at) > 0.3) lines.push(lineF(dense(a.at, b.at), {}));
    put(a.id); put(b.id); flush(); setYear(Math.min(NOW, Math.max(a.year, b.year))); k++;
  }, pairs.length > 14 ? 420 : 1100);
}

/* ---------- finding the path between two things ---------- */
function bfs(a, b, mode) {     // mode: "out" follows cause to effect, "in" effect to cause, "any" either way
  const prev = {}; prev[a] = null; const q = [a];
  while (q.length) {
    const u = q.shift(); if (u === b) break;
    const nb = [];
    if (mode !== "in") (OUT[u] || []).forEach((l) => nb.push({ v: l.to, how: l.how, fwd: true }));
    if (mode !== "out") (INN[u] || []).forEach((l) => nb.push({ v: l.from, how: l.how, fwd: false }));
    nb.forEach((x) => { if (!(x.v in prev)) { prev[x.v] = { u, how: x.how, fwd: x.fwd }; q.push(x.v); } });
  }
  if (!(b in prev)) return null;
  const steps = []; let v = b; while (prev[v]) { steps.unshift({ from: prev[v].u, to: v, how: prev[v].how, fwd: prev[v].fwd }); v = prev[v].u; }
  return steps;
}
function tree(id, dir) {       // everything downstream (or upstream) of one node, with the link that reached it
  const seen = {}; seen[id] = 1; const out = []; let layer = [id], depth = 0;
  while (layer.length && depth < 12) { const next = []; depth++; layer.forEach((u) => ((dir === "out" ? OUT[u] : INN[u]) || []).forEach((l) => { const v = l.to || l.from; if (!seen[v]) { seen[v] = 1; out.push({ id: v, par: u, how: l.how, depth }); next.push(v); } })); layer = next; }
  return out;
}

/* ---------- search ---------- */
const ALIAS = [];
Object.keys(N).forEach((id) => { const n = N[id], t0 = n.title.replace(/\s*\(.*?\)/g, ""), names = [n.title, t0, t0.replace(/^the /i, "")].concat(n.al || []).filter((x, i, arr) => arr.indexOf(x) === i); names.forEach((s) => { const k = norm(s); if (k.length > 1) ALIAS.push({ k, id, pri: n.type === "en" ? 2 : n.type === "ev" ? 1 : 0, main: s === n.title }); }); });
ALIAS.sort((a, b) => b.k.length - a.k.length || b.pri - a.pri);
function mentions(q) {
  let s = " " + norm(q) + " "; const found = [];
  ALIAS.forEach((al) => { const i = s.indexOf(" " + al.k + " "); if (i < 0) return; if (!found.some((f) => f.id === al.id)) found.push({ id: al.id, i }); s = s.slice(0, i + 1) + "#".repeat(al.k.length) + s.slice(i + 1 + al.k.length); });
  return found.sort((a, b) => a.i - b.i).map((f) => f.id);
}
function suggest(q) {
  const k = norm(q); if (k.length < 2) return [];
  const seen = {}, out = [];
  ALIAS.forEach((al) => { if (seen[al.id]) return; const at = al.k.indexOf(k); if (at < 0) return; seen[al.id] = 1; out.push({ id: al.id, sc: (at === 0 ? 0 : 1) + (al.main ? 0 : 0.5) + al.k.length / 200 }); });
  return out.sort((a, b) => a.sc - b.sc).slice(0, 14).map((o) => o.id);
}
function ask(q) {
  const m = mentions(q), h = $("#hits");
  if (m.length >= 2) { h.innerHTML = ""; openConn(m[0], m[m.length - 1]); return; }
  if (m.length === 1) { h.innerHTML = ""; openNode(m[0]); return; }
  const words = norm(q).split(" ").filter((w) => w.length > 3), near = {}; words.forEach((w) => suggest(w).forEach((id) => { near[id] = 1; }));
  const ids = Object.keys(near).slice(0, 10);
  h.innerHTML = '<div class="qhelp">Nothing on the map goes by that name yet.' + (ids.length ? " Closest:" : " Try a person, place, country, holiday, crop or war.") + "</div>" + ids.map(hit).join(""); wireHits();
}
const hit = (id) => '<div class="h" data-id="' + id + '">' + esc(N[id].title) + "<small>" + esc(kindOf(N[id])) + (N[id].type === "era" ? "" : " &middot; " + esc(fy(N[id].year))) + "</small></div>";
function wireHits() { $$("#hits .h").forEach((el) => { el.onclick = () => openNode(el.dataset.id); }); }

/* ---------- pictures: the lead image of the reference article, fetched when a box is opened ---------- */
const PIC = {};
function picture(title, el) {
  if (!title || !el) return;
  const show = (d) => { if (!d || !d.src || !el.isConnected) return; el.innerHTML = '<img src="' + esc(d.src) + '" alt="" data-small="' + esc(d.small) + '" onerror="if(this.src!==this.dataset.small){this.src=this.dataset.small}else{this.parentNode.innerHTML=\'\'}"><figcaption>Picture from the Wikipedia article &ldquo;<a href="' + esc(d.page) + '" target="_blank" rel="noopener">' + esc(d.title) + "</a>&rdquo;, where its credit and licence are given.</figcaption>"; };
  if (title in PIC) return show(PIC[title]);
  fetch("https://en.wikipedia.org/api/rest_v1/page/summary/" + encodeURIComponent(title.replace(/ /g, "_"))).then((r) => (r.ok ? r.json() : null)).then((j) => {
    const th = j && j.thumbnail && j.thumbnail.source, big = th && j.originalimage && j.originalimage.width >= 500 && /\/\d+px-/.test(th) ? th.replace(/\/\d+px-/, "/500px-") : th;
    PIC[title] = th ? { src: big, small: th, page: (j.content_urls && j.content_urls.desktop && j.content_urls.desktop.page) || wikiUrl(title), title: j.title || title } : null; show(PIC[title]);
  }).catch(() => { PIC[title] = null; });
}
const wikiUrl = (t) => "https://en.wikipedia.org/wiki/" + encodeURIComponent(t.replace(/ /g, "_"));

/* ---------- the boxes ---------- */
const NAV = { st: [], i: -1 };
function show(html, key, fn) {
  if (key && !(NAV.st[NAV.i] && NAV.st[NAV.i].key === key)) { NAV.st = NAV.st.slice(0, NAV.i + 1); NAV.st.push({ key, fn }); NAV.i = NAV.st.length - 1; }
  const d = $("#det"); $("#detBody").innerHTML = html; d.classList.add("open"); d.scrollTop = 0; document.body.classList.add("det-open");
  $("#detBack").disabled = NAV.i <= 0; $("#detFwd").disabled = NAV.i >= NAV.st.length - 1;
  $$("#detBody [data-go]").forEach((el) => { el.onclick = () => openNode(el.dataset.go); });
  $$("#detBody [data-era]").forEach((el) => { el.onclick = () => openNode(el.dataset.era); });
}
function closeDet(quiet) { const was = $("#det").classList.contains("open"); $("#det").classList.remove("open"); document.body.classList.remove("det-open"); if (was && !quiet && !S.playing) { clearConn(); wholeWorld(map.getCenter().lng); } }
const lk = (id, how) => '<div class="lk" data-go="' + id + '"><b>' + esc(N[id].title) + "</b><i>" + esc(N[id].type === "ev" ? fspan(N[id].y[0], N[id].y[1]) : fy(N[id].year)) + "</i>" + (how ? "<span>" + esc(how) + "</span>" : "") + "</div>";
function linksHtml(id) {
  const inn = INN[id] || [], out = OUT[id] || []; let h = "";
  if (inn.length) h += '<div class="hp-h">What Led to This</div>' + inn.map((l) => lk(l.from, l.how)).join("");
  if (out.length) h += '<div class="hp-h">What This Led To</div>' + out.map((l) => lk(l.to, l.how)).join("");
  const dn = tree(id, "out").length, up = tree(id, "in").length;
  if (dn > out.length || up > inn.length) h += '<div class="acts">' + (dn ? '<button class="btn" data-thread="out">Everything this led to (' + dn + ")</button>" : "") + (up ? '<button class="btn" data-thread="in">Everything behind it (' + up + ")</button>" : "") + "</div>";
  return h;
}
function wireThread(id) { $$("#detBody [data-thread]").forEach((b) => { b.onclick = () => openThread(id, b.dataset.thread); }); }
function openNode(id) { const n = N[id]; if (!n) return; if (n.type === "ev") openEvent(n); else if (n.type === "era") openEra(n); else openEnt(n); }
function openEvent(e, noplay) {
  const era = eraOf(e.y[0]);
  let h = '<div class="hp"><div class="hp-k">' + esc(kindOf(e)) + " &middot; " + esc(fspan(e.y[0], e.y[1])) + "</div><h3>" + esc(e.t) + '</h3><p class="who"><b>' + esc(e.a) + "</b> &rarr; " + esc(e.d) + '</p><p class="why">' + esc(e.why) + '</p><figure id="pic"></figure>';
  h += '<div class="seq"><div class="sl">Before</div><p>' + esc(e.b) + '</p><div class="sl">' + (e.kind === "consequence" ? "What happened" : "The invasion") + "</div><p>" + esc(e.x) + '</p><div class="sl">After</div><p>' + esc(e.n) + "</p></div>";
  h += '<div class="acts"><button class="btn on" id="replay">&#9654; Watch it unfold on the map</button><button class="btn" data-era="' + era.id + '">The world at this time</button></div>';
  h += '<div class="hp-h">How It Unfolded, Place by Place</div>' + e.tracks.map((t, ti) => t.map((w, wi) => '<div class="wp" data-t="' + ti + '" data-w="' + wi + '"><i>' + esc(fy(w.y)) + "</i><span>" + esc(w.name) + (w.note ? ". " + esc(w.note) : "") + "</span></div>").join("")).join('<div style="height:6px"></div>');
  h += linksHtml(e.id);
  h += '<div class="hp-h">Around You Today</div><div class="now">' + esc(e.now) + "</div>";
  h += '<div class="src">Reference for this entry and its picture: <a href="' + esc(wikiUrl(e.w)) + '" target="_blank" rel="noopener">' + esc(e.w) + "</a> (Wikipedia), which lists the underlying books and papers. Borders shown are those of " + esc(fy(SN[snapIdx(e.y[0])][0])) + ", the nearest earlier date in the border set.</div></div>";
  show(h, e.id, () => openEvent(e, true)); picture(e.w, $("#pic")); wireThread(e.id);
  $("#replay").onclick = () => { pause(); startEvent(e); kick(); };
  $$("#detBody .wp").forEach((el) => { el.onclick = () => { const w = e.tracks[+el.dataset.t][+el.dataset.w]; S.free = true; map.flyTo({ center: [w.lng, w.lat], zoom: Math.max(4, map.getZoom()), padding: pad(), duration: 1000 }); }; });
  if (!noplay && !(A.ev === e && !A.done)) { pause(); startEvent(e); kick(); }
}
function openEra(r) {
  const evs = EV.filter((e) => e.y[0] <= r.y[1] && e.y[1] >= r.y[0]);
  let h = '<div class="hp"><div class="hp-k">The world at one moment &middot; ' + esc(fspan(r.y[0], r.y[1])) + "</div><h3>" + esc(r.t) + "</h3>";
  h += '<div class="seq" style="margin-top:12px"><div class="sl">How the world got here</div><p>' + esc(r.b) + '</p><div class="sl">The world at this moment</div><p>' + esc(r.x) + '</p><div class="sl">What it sets up</div><p>' + esc(r.n) + "</p></div>";
  h += '<div class="acts">' + (r.i ? '<button class="btn" data-era="' + ERAS[r.i - 1].id + '">&lsaquo; ' + esc(ERAS[r.i - 1].t) + "</button>" : "") + (r.i < ERAS.length - 1 ? '<button class="btn" data-era="' + ERAS[r.i + 1].id + '">' + esc(ERAS[r.i + 1].t) + " &rsaquo;</button>" : "") + "</div>";
  h += '<div class="hp-h">Invasions Under Way in These Years</div>' + (evs.length ? evs.map((e) => lk(e.id, e.why)).join("") : '<p class="mute">None on the map yet.</p>');
  h += '<div class="src">The map is showing the borders of ' + esc(fy(SN[snapIdx(r.at)][0])) + ". Click any coloured territory for its name.</div></div>";
  show(h, r.id, () => openEra(r)); pause(); clearCur(); clearConn(); setYear(r.at); if (!S.free) wholeWorld(map.getCenter().lng);
}
function openEnt(n) {
  let h = '<div class="hp"><div class="hp-k">' + esc(kindOf(n)) + " &middot; enters the story " + esc(fy(n.y)) + "</div><h3>" + esc(n.n) + '</h3><p class="why">' + esc(n.s) + "</p>";
  h += linksHtml(n.id);
  if (n.now) h += '<div class="hp-h">Around You Today</div><div class="now">' + esc(n.now) + "</div>";
  h += '<div class="acts"><button class="btn on" id="showln">&#9654; Draw these links on the map</button></div></div>';
  const go = () => { const pairs = (INN[n.id] || []).map((l) => [l.from, n.id]).concat((OUT[n.id] || []).map((l) => [n.id, l.to])).sort((a, b) => Math.max(N[a[0]].year, N[a[1]].year) - Math.max(N[b[0]].year, N[b[1]].year)); const ids = [n.id]; pairs.forEach((p) => p.forEach((x) => { if (ids.indexOf(x) < 0) ids.push(x); })); drawConn(ids, pairs); };
  show(h, n.id, () => openEnt(n)); wireThread(n.id); $("#showln").onclick = go; go();
}
function openThread(id, dir) {
  const t = tree(id, dir), n = N[id];
  let h = '<div class="hp"><div class="hp-k">' + (dir === "out" ? "Everything this led to" : "Everything behind it") + '</div><h3 data-go="' + id + '" style="cursor:pointer">' + esc(n.title) + '</h3><p class="why">' + (dir === "out" ? "Each line below came out of the one it is indented under. Read down to follow one event to the present." : "Each line below helped cause the one it is indented under. Read down to go further back.") + "</p>";
  const kids = {}; t.forEach((x) => (kids[x.par] = kids[x.par] || []).push(x));
  const walk = (u) => (kids[u] || []).sort((a, b) => N[a.id].year - N[b.id].year).map((x) => '<div class="thr" style="--d:' + (x.depth - 1) + '">' + lk(x.id, x.how) + "</div>" + walk(x.id)).join("");
  h += walk(id) + '<div class="acts"><button class="btn on" id="showln">&#9654; Draw it on the map again</button></div></div>';
  const go = () => { const s = t.slice().sort((a, b) => a.depth - b.depth || N[a.id].year - N[b.id].year); drawConn([id].concat(s.map((x) => x.id)), s.map((x) => (dir === "out" ? [x.par, x.id] : [x.id, x.par]))); };
  show(h, id + ":" + dir, () => openThread(id, dir)); $("#showln").onclick = go; go();
}
function openConn(a, b) {
  let steps = bfs(a, b, "out"), kind = "fwd";
  if (!steps) { const back = bfs(b, a, "out"); if (back) { steps = back; kind = "rev"; const t = a; a = b; b = t; } }
  if (!steps) { steps = bfs(a, b, "any"); kind = "any"; }
  const A1 = N[a], B1 = N[b];
  let h = '<div class="hp"><div class="hp-k">How two things are connected</div><h3>' + esc(A1.title) + " &rarr; " + esc(B1.title) + "</h3>";
  if (!steps) { h += '<p class="why">The map has no chain of links between these two yet. Open either one to see what it is tied to.</p>' + lk(a) + lk(b) + "</div>"; show(h, "c:" + a + ":" + b, () => openConn(a, b)); return; }
  h += '<p class="why">' + (kind === "any" ? "Neither one caused the other, but they share links. The chain below runs from the first to the second in " + steps.length + (steps.length === 1 ? " step" : " steps") + "; some steps go back in time to a shared cause." : (kind === "rev" ? "The second came first. " : "") + esc(B1.title) + " follows from " + esc(A1.title) + " in " + steps.length + (steps.length === 1 ? " step." : " steps.")) + "</p>";
  const nodeLine = (id, i) => '<div class="step"><div class="nn">' + i + '</div><div class="tt" data-go="' + id + '">' + esc(N[id].title) + "<i>" + esc(N[id].type === "ev" ? fspan(N[id].y[0], N[id].y[1]) : fy(N[id].year)) + "</i></div>";
  h += nodeLine(a, 1) + "</div>";
  steps.forEach((s, i) => { h += '<div class="step"><div></div><div class="how" style="grid-column:2">' + (s.fwd ? "" : "<span class=\"mute\">Going back to a cause: </span>") + esc(s.how) + "</div></div>" + nodeLine(s.to, i + 2) + "</div>"; });
  h += '<div class="hp-h">Around You Today</div>';
  [b, a].forEach((id) => { if (N[id].now) h += '<div class="now" style="margin-bottom:6px"><b style="font-weight:400;color:var(--accent-hi)">' + esc(N[id].title) + ".</b> " + esc(N[id].now) + "</div>"; });
  h += '<div class="acts"><button class="btn on" id="showln">&#9654; Draw it on the map again</button></div><div class="src">Built from the links stored in this map, not from a web search. Each sentence is the link recorded between the two entries on either side of it.</div></div>';
  const go = () => drawConn([a].concat(steps.map((s) => s.to)), steps.map((s) => [s.from, s.to]));
  show(h, "c:" + a + ":" + b, () => openConn(a, b)); $("#showln").onclick = go; go();
}

/* ---------- clicking the map ---------- */
const tt = $("#ttip");
function tip(html, x, y) { if (!html) { tt.style.display = "none"; return; } tt.innerHTML = html; tt.style.display = "block"; tt.style.left = Math.min(innerWidth - tt.offsetWidth - 8, x + 14) + "px"; tt.style.top = Math.min(innerHeight - tt.offsetHeight - 8, y + 14) + "px"; }
let pop = null;
function polityPopup(f, ll) {
  const name = f.properties.n, subj = f.properties.s, k = norm(name), k1 = k.split(" ").find((w) => w.length > 4) || k;
  const rel = EV.filter((e) => { const s = norm(e.a + " " + e.d + " " + e.t + " " + (e.al || []).join(" ")); return s.indexOf(k) >= 0 || s.indexOf(k1) >= 0 || e.pts.some((w) => Math.abs(w.lng - ll.lng) < 5 && Math.abs(w.lat - ll.lat) < 4 && Math.abs(w.y - S.year) < win(S.year) + 150); })
    .sort((a, b) => Math.abs(a.y[0] - S.year) - Math.abs(b.y[0] - S.year)).slice(0, 6).sort((a, b) => a.y[0] - b.y[0]);
  const ent = mentions(name).filter((id) => N[id].type === "en")[0], era = eraOf(S.year);
  let h = '<div class="pp"><h4>' + esc(name) + '</h4><div class="mute" style="font-size:11.6px;margin-bottom:6px">' + (subj ? "Under " + esc(subj) + " &middot; " : "") + "as of " + esc(fy(SN[S.snap][0])) + "</div>";
  if (ent) h += lk(ent, "What became of it");
  h += rel.map((e) => lk(e.id)).join("") + '<div class="lk" data-go="' + era.id + '"><b>The world at this time</b><span>' + esc(era.t) + "</span></div></div>";
  if (pop) pop.remove();
  pop = new maplibregl.Popup({ maxWidth: "300px" }).setLngLat(ll).setHTML(h).addTo(map);
  $$("[data-go]", pop.getElement()).forEach((el) => { el.onclick = () => { pop.remove(); openNode(el.dataset.go); }; });
}
function wireMap() {
  const hot = ["wi-dots", "wi-past", "wi-cur", "wi-conn-pt"];
  map.on("click", (ev) => {
    const b = [[ev.point.x - 5, ev.point.y - 5], [ev.point.x + 5, ev.point.y + 5]];
    let f = map.queryRenderedFeatures(b, { layers: ["wi-conn-pt"] })[0];
    if (f) { const id = Object.keys(N).find((k) => N[k].title === f.properties.n); if (id) return openNode(id); }
    if (map.queryRenderedFeatures(b, { layers: ["wi-cur"] })[0] && A.ev) { pause(); return openEvent(A.ev, true); }
    f = map.queryRenderedFeatures(b, { layers: ["wi-dots", "wi-past"] })[0];
    if (f) return openNode(f.properties.id);
    f = S.pol && map.queryRenderedFeatures(ev.point, { layers: ["wi-pol-fill"] })[0];
    if (f) polityPopup(f, ev.lngLat);
  });
  map.on("mousemove", (ev) => {
    const b = [[ev.point.x - 4, ev.point.y - 4], [ev.point.x + 4, ev.point.y + 4]];
    let f = map.queryRenderedFeatures(b, { layers: hot })[0], h = "";
    if (f) h = esc(f.properties.t || f.properties.n || (A.ev && A.ev.t) || "");
    else if (S.pol) { f = map.queryRenderedFeatures(ev.point, { layers: ["wi-pol-fill"] })[0]; if (f) h = esc(f.properties.n) + (f.properties.s ? ' <span class="mute">(' + esc(f.properties.s) + ")</span>" : ""); }
    map.getCanvas().style.cursor = f ? "pointer" : ""; tip(h, ev.originalEvent.clientX, ev.originalEvent.clientY);
  });
  map.on("mouseout", () => tip(""));
  ["dragstart", "wheel", "touchstart"].forEach((t) => map.on(t, (ev) => { if (ev.originalEvent) S.free = true; }));
}

/* ---------- timeline ---------- */
function buildTL() {
  let h = "";
  ERAS.forEach((r) => { const a = xOf(r.y[0]), b = xOf(Math.min(r.y[1] + 1, 2030)); h += '<div class="era" data-id="' + r.id + '" style="left:' + a + "px;width:" + (b - a) + 'px" title="' + esc(r.t + " (" + fspan(r.y[0], r.y[1]) + "): open the world at this time") + '">' + esc(r.t) + "</div>"; });
  const marks = [-200000, -70000, -10000, -6000];
  for (let y = -3000; y < -500; y += 500) marks.push(y); for (let y = -500; y < 1400; y += 100) marks.push(y || 1); for (let y = 1400; y < 1800; y += 50) marks.push(y); for (let y = 1800; y <= 2020; y += 10) marks.push(y);
  marks.forEach((y) => { h += '<div class="yl" style="left:' + xOf(y) + 'px">' + esc(y <= -10000 ? Math.round(-y / 1000) + "k yrs ago" : fy(y).replace(" CE", "")) + "</div>"; });
  const lanes = [0, 0, 0, 0];
  EV.forEach((e) => { const a = xOf(e.y[0]), w = Math.max(6, xOf(Math.min(e.y[1], NOW)) - a); let l = lanes.findIndex((end) => end <= a); if (l < 0) l = lanes.indexOf(Math.min.apply(null, lanes)); lanes[l] = a + w + 3; h += '<div class="ev' + (e.kind ? " cq" : "") + '" data-id="' + e.id + '" style="left:' + a + "px;width:" + w + "px;top:" + (26 + l * 10) + 'px"></div>'; });
  h += '<div id="tlCur"></div>';
  const tr = $("#tlTrack"); tr.style.width = TW + "px"; tr.innerHTML = h;
  const sc = $("#tlScroll"); let drag = null, moved = false;
  sc.addEventListener("pointerdown", (ev) => { drag = { x: ev.clientX, s: sc.scrollLeft }; moved = false; });
  addEventListener("pointermove", (ev) => { if (!drag) return; if (Math.abs(ev.clientX - drag.x) > 4) { moved = true; sc.classList.add("drag"); } if (moved) sc.scrollLeft = drag.s - (ev.clientX - drag.x); });
  addEventListener("pointerup", () => { drag = null; sc.classList.remove("drag"); });
  sc.addEventListener("wheel", (ev) => { if (Math.abs(ev.deltaY) > Math.abs(ev.deltaX)) { sc.scrollLeft += ev.deltaY; ev.preventDefault(); } }, { passive: false });
  tr.addEventListener("click", (ev) => {
    if (moved) return;
    const el = ev.target;
    if (el.classList.contains("era")) return openNode(el.dataset.id);
    if (el.classList.contains("ev")) return openNode(el.dataset.id);
    goYear(yOf(ev.clientX - tr.getBoundingClientRect().left), true);
  });
  tr.addEventListener("mousemove", (ev) => { const el = ev.target; let s = ""; if (el.classList.contains("ev")) { const e = N[el.dataset.id]; s = "<b style='font-weight:400'>" + esc(e.t) + "</b><br><span class='mute'>" + esc(fspan(e.y[0], e.y[1])) + "</span>"; } else if (!el.classList.contains("era")) s = esc(fy(yOf(ev.clientX - tr.getBoundingClientRect().left))); tip(s, ev.clientX, ev.clientY - 60); });
  tr.addEventListener("mouseleave", () => tip(""));
  $("#tlPlay").onclick = () => (S.playing ? pause() : play());
  $("#tlPrev").onclick = () => step(-1); $("#tlNext").onclick = () => step(1);
  $("#tlStart").onclick = () => { pause(); startEvent(EV[0]); S.playing = true; $("#tlPlay").innerHTML = "&#10073;&#10073; Pause"; kick(); };
  $("#tlSpeed").onchange = (ev) => { S.speed = +ev.target.value; };
  $("#tlEra").onclick = () => openNode(eraOf(S.year).id);
}

/* ---------- left panel ---------- */
const SAMPLES = [["Genghis Khan", "the Black Death"], ["sugar", "Haiti"], ["Alexander the Great", "Hanukkah"], ["smallpox", "Thanksgiving"], ["silver", "Hong Kong"], ["Vikings", "the war in Ukraine"], ["the horse", "English"], ["Seven Years' War", "Bastille Day"]];
function buildKey() {
  let h = '<div class="psec" style="margin-top:6px">Ask How Two Things Are Connected</div><input id="q" class="inp" type="search" placeholder="e.g. potato and New York" autocomplete="off"><div class="qhelp">Type two names (a person, place, country, holiday, crop, war) to see the chain between them drawn on the map. Type one name to open it.</div>';
  h += '<div class="chipsx">' + SAMPLES.map((s, i) => '<span data-s="' + i + '">' + esc(s[0]) + " &rarr; " + esc(s[1]) + "</span>").join("") + '</div><div id="hits"></div>';
  h += '<div class="psec">Everything on the Map</div><div class="tabs"><button class="btn" data-tab="ev">Invasions</button><button class="btn" data-tab="era">Moments</button><button class="btn" data-tab="en">Things</button></div><div id="ilist" class="scroll"></div>';
  $("#keyBody").innerHTML = h;
  const q = $("#q");
  q.oninput = () => { const m = mentions(q.value), s = suggest(q.value); let t = ""; if (m.length >= 2) t += '<div class="h" data-conn="1">Connect <b style="font-weight:400;color:var(--accent-hi)">' + esc(N[m[0]].title) + "</b> and <b style='font-weight:400;color:var(--accent-hi)'>" + esc(N[m[m.length - 1]].title) + "</b> &crarr;</div>"; $("#hits").innerHTML = t + s.map(hit).join(""); wireHits(); const c = $("#hits [data-conn]"); if (c) c.onclick = () => ask(q.value); };
  q.onkeydown = (ev) => { if (ev.key === "Enter") ask(q.value); ev.stopPropagation(); };
  $$("#keyBody [data-s]").forEach((el) => { el.onclick = () => { const s = SAMPLES[+el.dataset.s]; q.value = s[0] + " and " + s[1]; ask(q.value); }; });
  $$("#keyBody [data-tab]").forEach((b) => { b.onclick = () => { S.tab = b.dataset.tab; drawIndex(); }; });
  drawIndex();
}
function drawIndex() {
  $$("#keyBody [data-tab]").forEach((b) => b.classList.toggle("on", b.dataset.tab === S.tab));
  let h = "";
  if (S.tab === "ev") ERAS.forEach((r) => { const evs = EV.filter((e) => e.y[0] >= r.y[0] && e.y[0] <= r.y[1]); if (!evs.length) return; h += '<div class="g" data-id="' + r.id + '">' + esc(r.t) + "</div>" + evs.map((e) => '<div class="li" data-id="' + e.id + '"><i>' + esc(e.y[0] <= -10000 ? Math.round(-e.y[0] / 1000) + "k ago" : fy(e.y[0]).replace(" CE", "")) + "</i><span>" + esc(e.t) + "</span></div>").join(""); });
  else if (S.tab === "era") h = ERAS.map((r) => '<div class="li" data-id="' + r.id + '"><i>' + esc(r.y[0] <= -10000 ? Math.round(-r.y[0] / 1000) + "k ago" : fy(r.y[0]).replace(" CE", "")) + "</i><span>" + esc(r.t) + "</span></div>").join("");
  else Object.keys(KIND).forEach((k) => { const es = ENTS.filter((n) => n.k === k).sort((a, b) => a.n.localeCompare(b.n)); if (es.length) h += '<div class="g">' + esc(KIND[k]) + "</div>" + es.map((n) => '<div class="li" data-id="' + n.id + '"><span>' + esc(n.n) + "</span></div>").join(""); });
  $("#ilist").innerHTML = h; $$("#ilist [data-id]").forEach((el) => { el.onclick = () => openNode(el.dataset.id); });
}

/* ---------- right panel ---------- */
function buildTr() {
  let h = '<div class="psec" style="margin-top:0">Basemap</div><div class="bases">' + CulpritsBasemaps.list.map((b) => '<label><input type="radio" name="bm" value="' + b[0] + '"' + (BM.current() === b[0] ? " checked" : "") + "> " + esc(b[1]) + "</label>").join("") + "</div>";
  h += '<div class="psec">Globe</div><div class="seg"><button class="btn' + (proj === "globe" ? " on" : "") + '" data-proj="globe">Round</button><button class="btn' + (proj === "mercator" ? " on" : "") + '" data-proj="mercator">Flat</button></div>';
  h += '<div class="psec">On the Map</div>' + [["pol", "States and peoples of the time"], ["names", "Their names"], ["past", "Routes of earlier invasions"]].map((c) => '<label class="chk"><input type="checkbox" data-c="' + c[0] + '"' + (S[c[0]] ? " checked" : "") + "> " + c[1] + "</label>").join("");
  h += '<div class="lg"><div><i class="l1"></i>The invasion being shown, growing along its route</div><div><i class="l2"></i>Earlier invasions; they fade out with time</div><div><i class="d1"></i>An invasion: click for the full account</div><div><i class="l3"></i>A link found by the search box</div><div style="margin-top:4px">Territories ruled by the same power share a colour.</div></div>';
  $("#trBody").innerHTML = h;
  $$("#trBody input[name=bm]").forEach((r) => { r.onchange = () => BM.set(r.value); });
  $$("#trBody [data-proj]").forEach((b) => { b.onclick = () => { proj = b.dataset.proj; try { map.setProjection({ type: proj }); } catch (e) {} freeFlat(); buildTr(); setTimeout(() => { if (A.ev && !A.done) frameOn(A.ev.pts.map((w) => [w.lng, w.lat]), 800); else wholeWorld(map.getCenter().lng); }, 80); }; });
  $$("#trBody [data-c]").forEach((c) => { c.onchange = () => { S[c.dataset.c] = c.checked; vis(); }; });
}

/* ---------- sky ---------- */
function drawSky() {
  const c = $("#skyc"); if (!c) return; const w = c.clientWidth || innerWidth, h = c.clientHeight || innerHeight, dpr = Math.min(devicePixelRatio || 1, 2);
  c.width = Math.round(w * dpr); c.height = Math.round(h * dpr); const g = c.getContext("2d"); if (!g) return; g.setTransform(dpr, 0, 0, dpr, 0, 0);
  const bg = g.createLinearGradient(0, 0, 0, h); bg.addColorStop(0, "#05070e"); bg.addColorStop(0.55, "#070b14"); bg.addColorStop(1, "#04060c"); g.fillStyle = bg; g.fillRect(0, 0, w, h);
  let seed = 20261128; const rnd = () => { seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 4294967296; };
  const n = Math.round((w * h) / 5200);
  for (let i = 0; i < n; i++) { const x = rnd() * w, y = rnd() * h, r = rnd(); g.beginPath(); g.arc(x, y, r > 0.985 ? 1.5 : r > 0.9 ? 1 : 0.65, 0, 6.2832); g.fillStyle = "rgba(226,232,240," + (0.16 + rnd() * (r > 0.96 ? 0.62 : 0.34)).toFixed(3) + ")"; g.fill(); }
}
drawSky(); addEventListener("resize", drawSky);

/* ---------- about and method ---------- */
function buildInfo() {
  const nE = EV.filter((e) => !e.kind).length, nL = Object.keys(OUT).reduce((s, k) => s + OUT[k].length, 0);
  $("#about").innerHTML = "<h2>About This Map</h2>" +
    "<p>History is usually handed over in pieces: a war here, a king there, a date to memorise. The pieces are rarely joined, so it is hard to see what any of them has to do with the street you live on. This map joins them. It follows one thread, who invaded whom, from the first humans to this year, and for each invasion it says three things in order: what came before and why it happened, what was done, and what it set up next.</p>" +
    "<p>Invasions are the thread because they are how most of today's borders, languages, religions and populations came to be where they are. Following them brings in the rest of world history along the way: the trade routes that made a place worth taking, the diseases that travelled with armies, the treaties and organisations built afterwards to stop the next war.</p>" +
    "<h3>How to Use It</h3><ul><li><b>Play.</b> The button at the bottom runs through every invasion in order. Each route grows across the map stop by stop while a card at the top says who, whom and why. Change the speed beside it.</li><li><b>Scroll the timeline.</b> Drag the strip along the bottom, or click any point on it, to see the states of that year. The top row of the strip names each period; click a name for a description of the whole world at that time.</li><li><b>Click anything.</b> A dot or route opens the full account of that invasion. A coloured territory gives its name and the invasions that touched it.</li><li><b>Ask.</b> Type two names in the box on the left, such as &ldquo;sugar and Haiti&rdquo;, and the map draws the chain between them and explains each step. Every answer ends with what the two have to do with the present.</li><li><b>Follow a thread.</b> Inside any account, &ldquo;Everything this led to&rdquo; lays out all the later events that grew from it.</li></ul>" +
    "<h3>What Is on It So Far</h3><p>" + nE + " invasions, " + ERAS.length + " descriptions of the world at one moment, " + ENTS.length + " connected things (goods, diseases, faiths, languages, organisations, holidays, countries and places), and " + nL + " written links between them. The borders come from " + SN.length + " dated pictures of the world's states. This is a first round. Many invasions are still missing, among them most wars inside Africa, Southeast Asia and the Americas before 1500, the English conquest of Ireland, and many twentieth-century wars. They will be added in later rounds.</p>";
  $("#method").innerHTML = "<h2>Method and Sources</h2>" +
    "<h3>What Counts as an Invasion</h3><p>An armed or forced move by one people or state into land held by another, with the aim of ruling it, settling it or taking from it. The earliest entries (the spread of modern humans, of farmers, of steppe herders, of Bantu-speaking and Austronesian peoples) were slow movements of families, not armies. They are included because they decided who lived where before states existed. Two entries are marked as consequences, not invasions: the Black Death and the founding of the United Nations. They are included because the events on either side of them cannot be explained without them.</p>" +
    "<h3>How Each Account Is Written</h3><p>Every account has the same three parts: before, the invasion, after. The links under it are single sentences stating how one entry led to another. The search box and the &ldquo;everything this led to&rdquo; view are built only from those stored links. Nothing is fetched from the internet to answer a question, and the search cannot find a connection that has not been written into the map.</p>" +
    "<h3>Sources and Their Limits</h3><ul><li><b>Text.</b> Written for this map from standard reference histories. Each account names a reference article that lists the books and papers behind it. Dates and figures follow the mainstream scholarly account; where historians give a range (deaths in a war, the size of a population) the range is given. The accounts have not yet been checked line by line against primary sources. That check is planned as its own round, and any figure should be treated as provisional until then.</li><li><b>Borders.</b> From the open Historical Basemaps project (A. Ourednik and contributors, github.com/aourednik/historical-basemaps, GPL-3.0), simplified for this map. It gives the world at " + SN.length + " dates between 123,000 BCE and 2010. Between two dates the map shows the earlier one, so a border can lag behind the year shown by up to a century in older periods. Borders before about 1500 are approximate everywhere, and many peoples without a state are missing from the source or drawn only roughly.</li><li><b>Routes.</b> Each route joins the places named in the account with straight lines in date order. The lines show the order and direction of events, not the roads or sea lanes actually used.</li><li><b>Pictures.</b> Each picture is the lead image of the reference article, loaded from Wikipedia when a box is opened. Its credit and licence are on the linked page. A box with no picture means none was available.</li><li><b>Recent events.</b> The entries on Ukraine and Gaza describe wars that were unresolved in November 2026 and will need updating.</li></ul>" +
    "<h3>Basemaps</h3><p>The six basemaps are the same ones used on the other maps of this site. Colours of the territories, routes and dots change with the basemap so that they stay readable on it.</p>";
}

/* ---------- go ---------- */
function init() {
  addLayers(); paint(); vis(); buildTL(); buildKey(); buildTr(); buildInfo(); wireMap(); freeFlat(); ready = true;
  setYear(-70000, true); $("#tlScroll").scrollLeft = 0;
  const mini = (box, btn) => { btn.onclick = () => { box.classList.toggle("min"); btn.textContent = box.classList.contains("min") ? "+" : "−"; }; };
  mini($("#key"), $("#toggleKey")); mini($("#tr"), $("#toggleTr"));
  $("#detX").onclick = () => closeDet();
  $("#detBack").onclick = () => { if (NAV.i > 0) { NAV.i--; NAV.st[NAV.i].fn(); } };
  $("#detFwd").onclick = () => { if (NAV.i < NAV.st.length - 1) { NAV.i++; NAV.st[NAV.i].fn(); } };
  $("#worldBtn").onclick = () => { S.free = true; wholeWorld(map.getCenter().lng); };
  const full = (btn, box, x) => { $(btn).onclick = () => { $(box).classList.add("open"); $(box).scrollTop = 0; }; $(x).onclick = () => $(box).classList.remove("open"); };
  full("#aboutBtn", "#about", "#aboutX"); full("#methodBtn", "#method", "#methodX");
  const closeIntro = () => { $("#intro").classList.remove("on"); $("#veil").classList.remove("on"); };
  $("#goPlay").onclick = () => { closeIntro(); play(); };
  $("#go1492").onclick = () => { closeIntro(); S.playing = true; $("#tlPlay").innerHTML = "&#10073;&#10073; Pause"; startEvent(N.columbus_caribbean); kick(); };
  $("#goFree").onclick = () => { closeIntro(); goYear(1492); wholeWorld(); };
  addEventListener("keydown", (ev) => { if (ev.target.tagName === "INPUT" || ev.target.tagName === "SELECT") return; if (ev.key === " ") { ev.preventDefault(); S.playing ? pause() : play(); } else if (ev.key === "ArrowRight") step(1); else if (ev.key === "ArrowLeft") step(-1); else if (ev.key === "Escape") closeDet(); });
  addEventListener("resize", () => { if (A.ev && !A.done && !S.free) frameOn(A.ev.pts.map((w) => [w.lng, w.lat]), 400); });
  if (!wide()) { $("#key").classList.add("min"); $("#toggleKey").textContent = "+"; }
  $("#intro").classList.add("on"); $("#veil").classList.add("on");
  window.wi = { N, EV, ERAS, ENTS, OUT, INN, S, A, openNode, openConn, openThread, ask, play, pause, step, goYear, mentions, bfs, tree, startEvent, setYear };
  setTimeout(() => wholeWorld(25), 150);
}
})();
