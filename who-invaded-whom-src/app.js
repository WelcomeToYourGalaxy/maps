(function () {
"use strict";
/* Who Invaded Whom: a world history told as invasions, each tied to what caused it and what it caused.
   Everything shown comes from the data inside this file; only the basemap tiles and the pictures are fetched. */
const D = window.WI, PL = D.P, B = D.B;
const $ = (s, r) => (r || document).querySelector(s);
const $$ = (s, r) => Array.from((r || document).querySelectorAll(s));
const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const FC = (f) => ({ type: "FeatureCollection", features: f });
const norm = (s) => String(s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9]+/g, " ").trim();
const num = (n) => Math.round(n).toLocaleString("en-US");

/* ---------- years ---------- */
const NOW = 2026, STATES_FROM = -3400;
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
  if (b >= 2024) return a + " to the present";
  return a + " to " + b + (b < 1000 ? " CE" : "");
}
const fshort = (y) => (y <= -10000 ? Math.round(-y / 1000) + "k ago" : fy(y).replace(" CE", ""));

/* ---------- nodes: invasions, things, people, moments, states ---------- */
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
/* wars (Wikipedia's list of wars by death toll), battles (DBpedia and Wikidata) and pirate attacks (International Maritime Bureau) */
const X = WI.X || { battles: [], wars: [], pirates: [] }, WARS = [], BT = [], PI = X.pirates;
X.wars.forEach((w, i) => { const n = { type: "war", id: "w" + i, title: w.n, n: w.n, y: [w.y0, w.y1 == null ? NOW : w.y1], year: w.y0, at: [w.lon, w.lat], d: w }; WARS.push(n); N[n.id] = n; });
X.battles.forEach((b, i) => { const n = { type: "bt", id: "b" + i, bi: i, title: b[4], n: b[4], y: [b[2], b[3]], year: b[2], at: [b[0], b[1]], d: b }; BT.push(n); N[n.id] = n; });
const KIND = { thing: "Goods, tools and diseases", idea: "Faiths, languages and ideas", org: "Organisations", event: "Other events", holiday: "Holidays", country: "Countries today", place: "Places" };
const KIND1 = { thing: "Goods, tools, diseases", idea: "Faith, language or idea", org: "Organisation", event: "Event", holiday: "Holiday", country: "Country today", place: "Place", person: "Person" };
const kindOf = (n) => (n.type === "ev" ? (n.kind === "consequence" ? "A consequence" : "Invasion") : n.type === "era" ? "The world at one moment" : n.type === "st" ? "State" : n.type === "war" ? "War" : n.type === "bt" ? "Battle" : KIND1[n.k] || "");

/* states: every polity in the border set becomes something the search can find */
const RC = B.recs, MV = B.moves, SNAMES = B.names, SMETA = B.meta, ST = [];
SNAMES.forEach((name, i) => { const s = { type: "st", id: "s" + i, si: i, title: name, n: name, recs: [], gain: [], lose: [], member: SMETA[i][0], wiki: SMETA[i][1] }; ST.push(s); N[s.id] = s; });
RC.forEach((r, i) => ST[r[0]].recs.push(i));
ST.forEach((s) => { const rs = s.recs.map((i) => RC[i]); s.y = [rs[0][1], rs[rs.length - 1][2]]; s.year = s.y[0]; const big = rs.reduce((a, b) => (b[5] > a[5] ? b : a)); s.at = [big[3], big[4]]; s.peak = big[1]; s.size = big[5]; });
MV.forEach((m, i) => { ST[m[1]].gain.push(i); ST[m[2]].lose.push(i); });

/* the links: who led to whom, with the sentence that says how */
const OUT = {}, INN = {};
function link(a, b, how) { if (!N[a] || !N[b]) throw new Error("bad link " + a + " > " + b); (OUT[a] = OUT[a] || []).push({ to: b, how }); (INN[b] = INN[b] || []).push({ from: a, how }); }
EV.forEach((e) => { (e.to || []).forEach((t) => link(e.id, t[0], t[1])); (e.from || []).forEach((f) => link(f[0], e.id, f[1])); });
ENTS.forEach((n) => (n.ln || []).forEach((l) => (l[2] === "out" ? link(n.id, l[0], l[1]) : link(l[0], n.id, l[1]))));
/* a battle is tied to a war or an account only when its own record names that war */
const WBY = {}, EBW = {}; WARS.forEach((w) => { WBY[norm(w.n)] = w; }); EV.forEach((e) => { (e.al || []).forEach((x) => { const k = norm(x); if (k.length > 8 && !EBW[k]) EBW[k] = e; }); }); EV.forEach((e) => { if (e.w) EBW[norm(e.w)] = e; });
WARS.forEach((w) => { const e = EBW[norm(w.n)]; if (e) link(e.id, w.id, "The same war, as Wikipedia's list of wars by death toll records it."); });
BT.forEach((b) => { if (!b.d[5]) return; const seen = {}; b.d[5].split("; ").forEach((nm) => { const k = norm(nm), w = WBY[k], e = EBW[k]; if (w && !seen[w.id]) { seen[w.id] = 1; link(w.id, b.id, "Fought as part of this war."); } if (e && !seen[e.id]) { seen[e.id] = 1; link(e.id, b.id, "Fought as part of this."); } }); });
/* a state is tied to a written account only when the account names it as one of its two sides */
const SBY = {}; ST.forEach((s) => { SBY[norm(s.n)] = s; });
EV.forEach((e) => { const seen = {}; [e.a, e.d].forEach((side, k) => side.split(/,|;| and | with | then /).forEach((part) => { const s = SBY[norm(part)]; if (s && !seen[s.id] && s.y[0] <= e.y[1] + 30 && s.y[1] >= e.y[0] - 30) { seen[s.id] = 1; if (k === 0) link(s.id, e.id, s.n + " is the invading side in this account."); else link(e.id, s.id, s.n + " is the side invaded in this account."); } })); });
const moveText = (m) => "In " + fy(m[0]) + ", about " + num(m[5]) + " km² passed from " + SNAMES[m[2]] + " to " + SNAMES[m[1]] + ((m[6] & 4) && (m[6] & 2) ? ", which took its place" : "") + ".";
const big1 = {}; MV.forEach((m) => { const k = m[2] + ">" + m[1]; if (!big1[k] || m[5] > big1[k][5]) big1[k] = m; });
Object.keys(big1).forEach((k) => { const m = big1[k]; link("s" + m[2], "s" + m[1], moveText(m)); });
const yr = (id) => N[id].year;
Object.keys(OUT).forEach((k) => OUT[k].sort((a, b) => yr(a.to) - yr(b.to))); Object.keys(INN).forEach((k) => INN[k].sort((a, b) => yr(a.from) - yr(b.from)));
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
const S = { year: -70000, mode: "all", playing: false, speed: 1, pol: true, names: true, past: true, mv: true, bt: true, pi: true, tab: "ev", free: false, bkey: "" };
const A = { ev: null, el: 0, dur: 1, done: false, hold: 0, wp: -1, follow: false, last: 0 };
const H = { year: -70000, act: {}, fin: {}, lastB: 0 };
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
function dense(a, b) { const n = Math.max(2, Math.ceil(gcDeg(a, b) / 2)), out = []; for (let i = 0; i <= n; i++) out.push(gcPt(a, b, i / n)); return out; }
/* a line that crosses the date line is cut in two there, so it never streaks across a flat map */
function cut(coords) { const lines = [[]]; coords.forEach((c, i) => { if (i && Math.abs(c[0] - coords[i - 1][0]) > 180) lines.push([]); lines[lines.length - 1].push(c); }); return lines.filter((l) => l.length > 1); }
function bearing(a, b) { const y = Math.sin((b[0] - a[0]) * RAD) * Math.cos(b[1] * RAD), x = Math.cos(a[1] * RAD) * Math.sin(b[1] * RAD) - Math.sin(a[1] * RAD) * Math.cos(b[1] * RAD) * Math.cos((b[0] - a[0]) * RAD); return Math.atan2(y, x) / RAD; }
/* a route is one smooth curve through its stops (a Catmull-Rom spline), sampled once per track */
const SPS = 14;
function spline(t) {
  if (t.sp) return t.sp;
  const p = []; let prev = null;
  t.forEach((w) => { let x = w.lng; if (prev != null) { while (x - prev > 180) x -= 360; while (x - prev < -180) x += 360; } prev = x; p.push([x, w.lat]); });
  const segs = [];
  for (let i = 0; i < p.length - 1; i++) {
    const p0 = p[Math.max(0, i - 1)], p1 = p[i], p2 = p[i + 1], p3 = p[Math.min(p.length - 1, i + 2)], seg = [];
    const d = Math.hypot(p2[0] - p1[0], p2[1] - p1[1]), k = d < 0.01 ? 0 : 0.5;
    for (let j = 0; j <= SPS; j++) {
      const u = j / SPS, u2 = u * u, u3 = u2 * u; const pt = [0, 1].map((c) => { const m1 = k * (p2[c] - p0[c]), m2 = k * (p3[c] - p1[c]); return (2 * u3 - 3 * u2 + 1) * p1[c] + (u3 - 2 * u2 + u) * m1 + (-2 * u3 + 3 * u2) * p2[c] + (u3 - u2) * m2; });
      let x = pt[0]; while (x > 180) x -= 360; while (x < -180) x += 360; seg.push([x, clamp(pt[1], -84, 84)]);
    }
    segs.push(seg);
  }
  return (t.sp = segs);
}
function trackCoords(t, q) {           // the track drawn up to q segments (q may be fractional)
  const sp = spline(t), out = [[t[0].lng, t[0].lat]];
  for (let i = 0; i < sp.length && i < q; i++) { const f = Math.min(1, q - i), n = f * SPS, full = Math.floor(n + 1e-9); for (let j = 1; j <= full; j++) out.push(sp[i][j]); if (full < SPS && n - full > 0.02) { const a = sp[i][full], b = sp[i][full + 1], r = n - full; if (Math.abs(b[0] - a[0]) < 180) out.push([a[0] + (b[0] - a[0]) * r, a[1] + (b[1] - a[1]) * r]); } }
  return out;
}
const lineF = (coords, p) => { const ls = cut(coords); return ls.length ? { type: "Feature", properties: p || {}, geometry: ls.length === 1 ? { type: "LineString", coordinates: ls[0] } : { type: "MultiLineString", coordinates: ls } } : null; };
const ptF = (c, p) => ({ type: "Feature", properties: p || {}, geometry: { type: "Point", coordinates: c } });

const PAST = FC(EV.map((e) => { const ls = [].concat.apply([], e.tracks.map((t) => cut(trackCoords(t, 99)))); return { type: "Feature", properties: { id: e.id, y0: e.y[0], y1: e.y[1], t: e.t }, geometry: { type: "MultiLineString", coordinates: ls } }; }));
const DOTS = FC(EV.map((e) => ptF(e.at, { id: e.id, y0: e.y[0], t: e.t })));

/* ---------- borders ----------
   From 3400 BCE on: the Cliopatria set, one outline per state per stretch of years, so the map can show any single year.
   Before that there are no states; five pictures of the peoples of the time are used instead. */
function unring(s, close) { const out = []; let i = 0, x = 0, y = 0; const rd = () => { let r = 0, sh = 0, b; do { b = s.charCodeAt(i++) - 63; r |= (b & 31) << sh; sh += 5; } while (b >= 32); return r & 1 ? ~(r >> 1) : r >> 1; }; while (i < s.length) { x += rd(); y += rd(); out.push([x / 100, y / 100]); } if (close && out.length) out.push(out[0]); return out; }
function hash(s) { let h = 7; for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) >>> 0; return h; }
let RINGS = {}, nRing = 0;
const ringOf = (i) => { if (!RINGS[i]) { if (nRing > 7000) { RINGS = {}; nRing = 0; } RINGS[i] = unring(B.rings[i], true); nRing++; } return RINGS[i]; };
function recFeat(i) {
  const r = RC[i], name = SNAMES[r[0]], mem = SMETA[r[0]][0];
  return { type: "Feature", properties: { n: name, s: mem, c: hash(mem || name) % 8, si: r[0] }, geometry: { type: "MultiPolygon", coordinates: r[6].map((p) => p.map(ringOf)) } };
}
function ringArea(r) { let a = 0, cx = 0, cy = 0; for (let i = 0, j = r.length - 1; i < r.length; j = i++) { const f = r[j][0] * r[i][1] - r[i][0] * r[j][1]; a += f; cx += (r[j][0] + r[i][0]) * f; cy += (r[j][1] + r[i][1]) * f; } a /= 2; return a ? { a: Math.abs(a), c: [cx / (6 * a), cy / (6 * a)] } : { a: 0, c: r[0] }; }
const SN = D.snaps, SNC = {};
function snap(i) {
  if (SNC[i]) return SNC[i];
  const polys = [], labs = [];
  SN[i][1].forEach((f) => {
    const name = f[0], subj = f[1] || "", P = f[2].map((p) => p.map((s) => unring(s)));
    let best = { a: -1 }; P.forEach((p) => { const r = ringArea(p[0]); r.a *= Math.cos(r.c[1] * RAD); if (r.a > best.a) best = r; });
    polys.push({ type: "Feature", properties: { n: name, s: subj, c: hash(subj || name) % 8, si: -1 }, geometry: { type: "MultiPolygon", coordinates: P } });
    labs.push(ptF(best.c, { n: name, k: Math.sqrt(best.a) }));
  });
  return (SNC[i] = { polys: FC(polys), labs: FC(labs) });
}
function recsAt(y) { const out = []; for (let i = 0; i < RC.length; i++) { const r = RC[i]; if (r[1] > y) break; if (r[2] >= y) out.push(i); } return out; }
function borders(y) {
  if (y < STATES_FROM) { let k = 0; for (let i = 0; i < SN.length; i++) if (SN[i][0] <= y) k = i; const key = "e" + k; if (key === S.bkey) return; S.bkey = key; const sn = snap(k); map.getSource("wi-pol").setData(sn.polys); map.getSource("wi-pollab").setData(sn.labs); return; }
  const ids = recsAt(Math.min(y, 2024)), key = ids.join(","); if (key === S.bkey) return; S.bkey = key;
  map.getSource("wi-pol").setData(FC(ids.map(recFeat)));
  map.getSource("wi-pollab").setData(FC(ids.map((i) => ptF([RC[i][3], RC[i][4]], { n: SNAMES[RC[i][0]], k: RC[i][5] }))));
}
/* land that changed hands: a ring where it happened, kept on screen for a while after */
function mvLo(y) { let a = 0, b = MV.length; while (a < b) { const m = (a + b) >> 1; if (MV[m][0] < y) a = m + 1; else b = m; } return a; }
const mvWin = (y) => (y < -500 ? 60 : y < 1400 ? 25 : y < 1800 ? 10 : 5);
function moves(y) {
  const from = mvLo(y - mvWin(y)), to = mvLo(y + 1), f = [];
  for (let i = from; i < to; i++) { const m = MV[i]; f.push(ptF([m[3], m[4]], { i, r: Math.sqrt(m[5]) / 1000 * 9, age: (y - m[0]) / mvWin(y), t: SNAMES[m[1]] + " gains from " + SNAMES[m[2]] })); }
  map.getSource("wi-mv").setData(FC(f)); return [from, to];
}

/* ---------- layout helpers ---------- */
const wide = () => innerWidth > 900;
function pad() {
  const k = $("#key"), d = $("#dock");
  return { left: wide() && !k.classList.contains("min") ? k.getBoundingClientRect().right + 16 : 16,
           right: wide() ? (document.body.classList.contains("det-open") ? 464 : 324) : 16,
           top: d.classList.contains("on") && wide() ? d.getBoundingClientRect().bottom + 14 : 24, bottom: 176 };
}
function startZoom() {
  const pd = pad(), W = innerWidth - pd.left - pd.right, H2 = innerHeight - pd.top - pd.bottom;
  if (proj === "mercator") return Math.log2(Math.max(200, Math.min(W * 0.98, H2 / 0.66)) / 512);
  return Math.max(0.25, Math.log2(0.9 * Math.max(220, Math.min(H2, W)) * Math.PI / 512));
}
function freeFlat() {
  try {
    if (proj === "mercator") { map.setTransformConstrain((ll, z) => ({ center: new maplibregl.LngLat(Math.max(-540, Math.min(540, ll.lng)), Math.max(-89.9, Math.min(89.9, ll.lat))), zoom: Math.max(-3, z) })); try { map.setMinZoom(-3); } catch (e) {} }
    else { map.setTransformConstrain(null); try { map.setMinZoom(0); } catch (e) {} }
  } catch (e) {}
}
function wholeWorld(lng) { map.flyTo({ center: [proj === "mercator" ? 0 : lng == null ? 15 : lng, proj === "mercator" ? 18 : 22], zoom: startZoom(), padding: pad(), duration: 1200 }); }
function setProj(p) { if (proj === p) return; proj = p; try { map.setProjection({ type: p }); } catch (e) {} freeFlat(); buildTr(); }
/* bring a set of points into view; a set wider than one face of the globe is followed instead */
function frameOn(pts, dur) {
  let w = 999, e = -999, s = 90, n = -90, prev = null;
  pts.forEach((p) => { let x = p[0]; if (prev != null) { while (x - prev > 180) x -= 360; while (x - prev < -180) x += 360; } prev = x; w = Math.min(w, x); e = Math.max(e, x); s = Math.min(s, p[1]); n = Math.max(n, p[1]); });
  if (e - w > 130) return false;
  const pd = pad(), W = Math.max(160, innerWidth - pd.left - pd.right), H2 = Math.max(160, innerHeight - pd.top - pd.bottom);
  const my = (la) => (1 - Math.log(Math.tan(Math.PI / 4 + clamp(la, -84, 84) * RAD / 2)) / Math.PI) / 2;
  const sx = Math.max(3, (e - w) * 1.3), sy = Math.max(0.012, (my(s) - my(n)) * 1.35);
  const z = clamp(Math.min(Math.log2(W * 360 / (sx * 512)), Math.log2(H2 / (sy * 512))), proj === "globe" ? 1.2 : 0.6, 5.4);
  const yc = (my(s) + my(n)) / 2, latc = (2 * Math.atan(Math.exp(Math.PI * (1 - 2 * yc))) - Math.PI / 2) / RAD;
  let lc = (w + e) / 2; while (lc > 180) lc -= 360; while (lc < -180) lc += 360;
  map.flyTo({ center: [lc, latc], zoom: z, padding: pd, duration: dur || 1500 });
  return true;
}

/* ---------- the map ---------- */
const MY = ["wi-pol-fill", "wi-pol-line", "wi-past", "wi-conn", "wi-mv", "wi-pi", "wi-bt", "wi-cur-halo", "wi-cur", "wi-dots", "wi-wp", "wi-head", "wi-pol-lab", "wi-mv-lab", "wi-wp-lab", "wi-tag", "wi-conn-pt", "wi-conn-lab"];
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
  const src = (id, data) => map.addSource(id, { type: "geojson", data: data || FC([]), tolerance: 0.2 });
  src("wi-pol"); src("wi-pollab"); src("wi-past", PAST); src("wi-dots", DOTS); src("wi-cur"); src("wi-wp"); src("wi-head"); src("wi-conn"); src("wi-connpt"); src("wi-mv"); src("wi-tag");
  src("wi-bt", FC(BT.map((b) => ptF(b.at, { i: b.bi, y0: b.y[0], y1: b.y[1], n: b.n })))); src("wi-pi", FC(PI.map((r, i) => ptF([r[0], r[1]], { i, y: +r[2].slice(0, 4), t: "Pirate attack, " + r[2] }))));
  const F = ["EBGaramond-SemiBold"];
  map.addLayer({ id: "wi-pol-fill", type: "fill", source: "wi-pol", paint: {} });
  map.addLayer({ id: "wi-pol-line", type: "line", source: "wi-pol", layout: { "line-join": "round" }, paint: { "line-width": ["interpolate", ["linear"], ["zoom"], 1, 0.5, 5, 1.2] } });
  map.addLayer({ id: "wi-past", type: "line", source: "wi-past", layout: { "line-cap": "round", "line-join": "round" }, paint: { "line-width": 1.3, "line-opacity": 0.5 } });
  map.addLayer({ id: "wi-conn", type: "line", source: "wi-conn", layout: { "line-cap": "round" }, paint: { "line-width": 2.2, "line-dasharray": [1.5, 1.6] } });
  map.addLayer({ id: "wi-mv", type: "circle", source: "wi-mv", paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 0, ["max", 3, ["min", 9, ["get", "r"]]], 5, ["max", 5, ["min", 22, ["*", 2.4, ["get", "r"]]]]], "circle-color": "rgba(0,0,0,0)", "circle-stroke-width": 1.5, "circle-stroke-opacity": ["-", 1, ["*", 0.75, ["get", "age"]]] } });
  map.addLayer({ id: "wi-pi", type: "circle", source: "wi-pi", paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 1.5, 5, 3.4], "circle-color": "#7fa3b5", "circle-opacity": 0.8, "circle-stroke-width": 0.5, "circle-stroke-color": "rgba(0,0,0,.55)" } });
  map.addLayer({ id: "wi-bt", type: "circle", source: "wi-bt", paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 1.7, 5, 3.6, 8, 5.5], "circle-opacity": 0.9, "circle-stroke-width": 0.8 } });
  map.addLayer({ id: "wi-cur-halo", type: "line", source: "wi-cur", layout: { "line-cap": "round", "line-join": "round" }, paint: { "line-width": 6.5, "line-opacity": 0.6 } });
  map.addLayer({ id: "wi-cur", type: "line", source: "wi-cur", layout: { "line-cap": "round", "line-join": "round" }, paint: { "line-width": 2.8 } });
  map.addLayer({ id: "wi-dots", type: "circle", source: "wi-dots", paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 2.6, 5, 4.5], "circle-stroke-width": 1.4, "circle-opacity": 0.95 } });
  map.addLayer({ id: "wi-wp", type: "circle", source: "wi-wp", paint: { "circle-radius": 4.2, "circle-stroke-width": 2 } });
  map.addLayer({ id: "wi-head", type: "symbol", source: "wi-head", layout: { "icon-image": "wi-arrow", "icon-rotate": ["get", "b"], "icon-rotation-alignment": "map", "icon-allow-overlap": true, "icon-ignore-placement": true, "icon-size": 0.9 } });
  map.addLayer({ id: "wi-pol-lab", type: "symbol", source: "wi-pollab", layout: { "text-field": ["get", "n"], "text-font": F, "text-size": ["interpolate", ["linear"], ["get", "k"], 1, 10, 8, 12.5, 30, 16], "symbol-sort-key": ["-", 0, ["get", "k"]], "text-max-width": 7, "text-letter-spacing": 0.04, "text-padding": 3 },
    paint: { "text-halo-width": 1.3, "text-halo-blur": 0.5, "text-opacity": ["interpolate", ["linear"], ["zoom"], 0.6, ["case", [">", ["get", "k"], 9], 0.95, 0], 2.4, ["case", [">", ["get", "k"], 3.5], 0.95, 0], 4, ["case", [">", ["get", "k"], 1.2], 0.95, 0], 5.5, 0.95] } });
  map.addLayer({ id: "wi-mv-lab", type: "symbol", source: "wi-mv", minzoom: 3.2, layout: { "text-field": ["get", "t"], "text-font": ["EBGaramond-Italic"], "text-size": 11.5, "text-offset": [0, 1.1], "text-anchor": "top", "text-max-width": 9, "symbol-sort-key": ["get", "age"] }, paint: { "text-halo-width": 1.2, "text-opacity": ["-", 1, ["*", 0.6, ["get", "age"]]] } });
  map.addLayer({ id: "wi-wp-lab", type: "symbol", source: "wi-wp", layout: { "text-field": ["get", "n"], "text-font": F, "text-size": 13.5, "text-variable-anchor": ["left", "right", "top", "bottom"], "text-radial-offset": 0.7, "text-allow-overlap": false, "text-optional": true, "symbol-sort-key": ["-", 0, ["get", "o"]] }, paint: { "text-halo-width": 1.8 } });
  map.addLayer({ id: "wi-tag", type: "symbol", source: "wi-tag", layout: { "text-field": ["get", "t"], "text-font": F, "text-size": 13, "text-variable-anchor": ["left", "right", "top", "bottom"], "text-radial-offset": 0.9, "text-max-width": 11, "text-allow-overlap": false, "symbol-sort-key": ["-", 0, ["get", "o"]] }, paint: { "text-halo-width": 2 } });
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
  P("wi-bt", "circle-color", C.lab); P("wi-bt", "circle-stroke-color", C.halo); P("wi-dots", "circle-color", C.rtp); P("wi-dots", "circle-stroke-color", C.halo);
  P("wi-wp", "circle-color", C.rt); P("wi-wp", "circle-stroke-color", C.halo); P("wi-mv", "circle-stroke-color", C.rt);
  P("wi-conn-pt", "circle-color", C.ui[1]); P("wi-conn-pt", "circle-stroke-color", C.halo);
  ["wi-pol-lab", "wi-wp-lab", "wi-conn-lab", "wi-mv-lab", "wi-tag"].forEach((l) => { P(l, "text-color", C.lab); P(l, "text-halo-color", C.labh); });
}
function vis() {
  const v = (id, on) => map.setLayoutProperty(id, "visibility", on ? "visible" : "none");
  v("wi-pol-fill", S.pol); v("wi-pol-line", S.pol); v("wi-pol-lab", S.pol && S.names); v("wi-past", S.past); v("wi-mv", S.mv); v("wi-mv-lab", S.mv); v("wi-bt", S.bt); v("wi-pi", S.pi);
}
/* how far back earlier routes stay on screen: longer in the deep past, where little else is drawn */
const win = (y) => (y < -3000 ? 1e6 : y < 0 ? 900 : y < 1400 ? 350 : y < 1800 ? 180 : 90);
/* how long a battle's dot stays on the map after its year */
const btWin = (y) => (y < -500 ? 40 : y < 1400 ? 15 : y < 1800 ? 5 : 2);
function btLo(y) { let a = 0, b = BT.length; while (a < b) { const m = (a + b) >> 1; if (BT[m].y[0] < y) a = m + 1; else b = m; } return a; }
function filters() {
  const y = S.year, all = S.mode === "all" && !A.ev, cur = all ? Object.keys(H.act).filter((id) => H.act[id].el < H.act[id].dur) : A.ev ? [A.ev.id] : [];
  const not = ["!", ["in", ["get", "id"], ["literal", cur]]], tagged = ["!", ["in", ["get", "id"], ["literal", all ? Object.keys(H.act) : cur]]];
  map.setFilter("wi-past", ["all", ["<=", ["get", "y0"], y], [">=", ["get", "y1"], y - win(y)], not]);
  map.setFilter("wi-dots", ["all", ["<=", ["get", "y0"], y], tagged]);
  const by = Math.floor(y); if (by !== S.btY) { S.btY = by; map.setFilter("wi-bt", ["all", ["<=", ["get", "y0"], by], [">=", ["get", "y1"], by - btWin(by)]]); map.setFilter("wi-pi", ["all", ["<=", ["get", "y"], by], [">=", ["get", "y"], by - 1]]); }
}

/* ---------- time ---------- */
const SEG = [[-300000, 0], [-10000, 0.045], [-3500, 0.08], [-500, 0.17], [500, 0.30], [1400, 0.45], [1800, 0.66], [1900, 0.78], [2030, 1]];
const TW = 6400;
function xOf(y) { y = clamp(y, SEG[0][0], 2030); for (let i = 1; i < SEG.length; i++) if (y <= SEG[i][0]) return TW * (SEG[i - 1][1] + (SEG[i][1] - SEG[i - 1][1]) * (y - SEG[i - 1][0]) / (SEG[i][0] - SEG[i - 1][0])); return TW; }
function yOf(x) { const f = clamp(x / TW, 0, 1); for (let i = 1; i < SEG.length; i++) if (f <= SEG[i][1]) return SEG[i - 1][0] + (SEG[i][0] - SEG[i - 1][0]) * (f - SEG[i - 1][1]) / (SEG[i][1] - SEG[i - 1][1]); return 2030; }
function setYear(y, keep) {
  S.year = Math.min(y, NOW);
  const t = performance.now();
  if (!S.playing || t - H.lastB > 240) { H.lastB = t; borders(S.year); S.mvr = moves(S.year); }
  filters();
  $("#tlYear").textContent = fy(S.year);
  const r = eraOf(S.year); if (S.era !== r) { S.era = r; $("#tlEra").innerHTML = "The world at this time: <b>" + esc(r.t) + "</b>"; $$(".era").forEach((el) => el.classList.toggle("cur", el.dataset.id === r.id)); }
  const x = xOf(S.year), sc = $("#tlScroll"); $("#tlCur").style.left = x + "px";
  if (!keep && (x < sc.scrollLeft + 60 || x > sc.scrollLeft + sc.clientWidth - 60)) sc.scrollLeft = x - sc.clientWidth * 0.4;
}

/* ---------- one invasion at a time: the route grows stop by stop ---------- */
const evDur = (e) => clamp(4200 + 1900 * e.nseg, 9000, 30000);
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
/* show one invasion by itself (used by the one-by-one mode, and whenever an account is opened) */
function startEvent(e) {
  clearConn(); clearAll();
  A.ev = e; A.el = 0; A.dur = evDur(e); A.done = false; A.hold = 0; A.wp = -1; S.free = false;
  showDock(e); setYear(e.y[0]);
  A.follow = !frameOn(e.pts.map((w) => [w.lng, w.lat]), 1500);
  if (A.follow) map.flyTo({ center: [e.tracks[0][0].lng, e.tracks[0][0].lat], zoom: 2.2, padding: pad(), duration: 1400 });
  $$(".ev").forEach((el) => el.classList.toggle("cur", el.dataset.id === e.id)); $$("#ilist .li").forEach((el) => el.classList.toggle("cur", el.dataset.id === e.id));
  const cur = $("#ilist .li.cur"), il = $("#ilist"); if (cur && S.playing) il.scrollTop = cur.offsetTop - il.offsetTop - il.clientHeight / 2 + 20;
  kick();
}
function clearCur() { A.ev = null; ["wi-cur", "wi-wp", "wi-head"].forEach((s) => map.getSource(s).setData(FC([]))); $("#dock").classList.remove("on"); $$(".ev.cur").forEach((el) => el.classList.remove("cur")); }

/* ---------- all of history: the years run forward and every invasion under way is drawn together ---------- */
const PACE = [[-10000, 6000], [STATES_FROM, 660], [-800, 40], [500, 14], [1400, 10], [1800, 4], [1900, 2], [1e9, 1.2]];   // years per second at normal speed
const pace = (y) => PACE.find((p) => y < p[0])[1];
const allDur = (e) => clamp((e.y[1] - e.y[0] + 1) / pace(e.y[0]) * 1000, 6000, 24000);
const linger = (y) => Math.max(2, pace(y) * 5);
function clearAll() { H.act = {}; H.fin = {}; if (ready) map.getSource("wi-tag").setData(FC([])); $("#feed").innerHTML = ""; }
function seekAll(y) {       // put the all-at-once view at a year: whatever began before it is treated as already drawn
  clearCur(); clearAll(); H.year = y;
  EV.forEach((e) => { if (e.y[0] < y) { if (e.y[1] + linger(y) >= y) H.act[e.id] = { el: 1e9, dur: 1 }; else H.fin[e.id] = 1; } });
  setYear(Math.floor(y), true); drawAll(0); feed();
}
function drawAll(dt) {
  const y = H.year, lines = [], heads = [], tags = []; let changed = false;
  EV.forEach((e) => { if (e.y[0] <= y && !H.act[e.id] && !H.fin[e.id]) { H.act[e.id] = { el: 0, dur: allDur(e) }; changed = true; } });
  Object.keys(H.act).forEach((id) => {
    const e = N[id], a = H.act[id]; const was = a.el < a.dur; a.el += dt * S.speed; const p = clamp(a.el / a.dur, 0, 1); if (was && p >= 1) changed = true;
    if (p >= 1 && y > e.y[1] + linger(y)) { delete H.act[id]; H.fin[id] = 1; changed = true; return; }
    let head = null;
    if (p >= 1) { tags.push(ptF(e.at, { t: e.t, o: e.y[0], id })); return; }     // once drawn, a route settles into the thin line of earlier invasions; its name stays while it lasts
    e.tracks.forEach((t) => { const co = trackCoords(t, p * Math.max(1, t.length - 1)); const f = lineF(co, {}); if (f) lines.push(f); if (co.length > 1) { heads.push(ptF(co[co.length - 1], { b: bearing(co[co.length - 2], co[co.length - 1]) })); if (!head) head = co[co.length - 1]; } else if (!head) head = co[0]; });
    tags.push(ptF(head || e.at, { t: e.t, o: e.y[0], id }));
  });
  map.getSource("wi-cur").setData(FC(lines)); map.getSource("wi-head").setData(FC(heads)); map.getSource("wi-tag").setData(FC(tags));
  if (changed) { filters(); feed(); }
}
function feed() {
  const f = $("#feed"); if (S.mode !== "all" || A.ev) { f.classList.remove("on"); return; }
  const act = Object.keys(H.act).map((id) => N[id]).sort((a, b) => b.y[0] - a.y[0]);
  let h = '<div class="fh">Under way in ' + esc(fy(S.year)) + "</div>";
  h += act.length ? act.map((e) => '<div class="fe' + (H.act[e.id].el >= H.act[e.id].dur ? " old" : "") + '" data-id="' + e.id + '"><i>' + esc(fspan(e.y[0], e.y[1])) + "</i><b>" + esc(e.t) + "</b><span>" + esc(e.why) + "</span></div>").join("") : '<div class="mute" style="font-size:12.4px;margin-bottom:8px">No invasion with a written account in these years yet.</div>';
  if (S.mvr && S.year >= STATES_FROM) { const rows = []; for (let i = S.mvr[1] - 1; i >= S.mvr[0] && rows.length < 7; i--) { const m = MV[i]; rows.push('<div class="fm" data-m="' + i + '"><i>' + esc(fy(m[0])) + "</i>" + esc(SNAMES[m[1]]) + " gains about " + num(m[5]) + " km&sup2; from " + esc(SNAMES[m[2]]) + "</div>"); } if (rows.length) h += '<div class="fh" style="margin-top:10px">Land Changing Hands</div>' + rows.join(""); }
  if (S.bt) { const y = Math.round(S.year), a = btLo(y - (y < 1400 ? 5 : 1)), b = btLo(y + 1); if (b > a) { h += '<div class="fh" style="margin-top:10px">Battles ' + (y < 1400 ? "in the Five Years to " : "in ") + esc(fy(y)) + (b - a > 8 ? " (8 of " + (b - a) + ")" : "") + "</div>"; for (let i = b - 1; i >= a && i > b - 9; i--) h += '<div class="fm" data-b="' + i + '">' + esc(BT[i].n) + (BT[i].d[5] ? ' <span class="mute">' + esc(BT[i].d[5].split("; ")[0]) + "</span>" : "") + "</div>"; } }
  f.innerHTML = h; f.classList.add("on");
  $$("#feed [data-b]").forEach((el) => { el.onclick = () => { const n = BT[+el.dataset.b]; pause(); S.free = true; map.flyTo({ center: n.at, zoom: Math.max(map.getZoom(), 4.2), duration: 1000 }); battlePopup(n.bi); }; });
  $$("#feed .fe").forEach((el) => { el.onclick = () => { pause(); openEvent(N[el.dataset.id], true); }; });
  $$("#feed .fm[data-m]").forEach((el) => { el.onclick = () => { const m = MV[+el.dataset.m]; pause(); S.free = true; map.flyTo({ center: [m[3], m[4]], zoom: Math.max(map.getZoom(), 3.6), duration: 1000 }); movePopup(+el.dataset.m); }; });
}

/* ---------- the clock ---------- */
function frame(now) {
  A.raf = 0; const dt = Math.min(100, now - A.last); A.last = now;
  if (S.mode === "all" && !A.ev) {
    if (S.playing) { H.year += pace(H.year) * dt / 1000 * S.speed; if (H.year >= NOW) { H.year = NOW; pause(); } const fl = Math.floor(H.year); if (fl !== S.year) { const before = S.mvr && S.mvr.join(); setYear(fl); if (S.mvr && S.mvr.join() !== before) feed(); else { const fh = $("#feed .fh"); if (fh) fh.textContent = "Under way in " + fy(S.year); } } }
    drawAll(S.playing ? dt : 0);
    if (S.playing) A.raf = requestAnimationFrame(frame);
    return;
  }
  if (A.ev) {
    if (!A.done) { A.el += dt * S.speed; const p = clamp(A.el / A.dur, 0, 1); drawCur(A.ev, p); if (p >= 1) { A.done = true; A.hold = 0; } }
    else if (S.playing && S.mode === "major") { A.hold += dt * S.speed; if (A.hold > 3500) { if (A.ev.i < EV.length - 1) startEvent(EV[A.ev.i + 1]); else pause(); } }
  }
  if (A.ev && (!A.done || (S.playing && S.mode === "major"))) A.raf = requestAnimationFrame(frame);
}
function kick() { A.last = performance.now(); if (!A.raf) A.raf = requestAnimationFrame(frame); }
function play() {
  S.playing = true; $("#tlPlay").innerHTML = "&#10073;&#10073; Pause"; closeDet(true); clearConn(); if (pop) pop.remove();
  if (S.mode === "all") { const y = A.ev ? A.ev.y[0] : S.year >= NOW ? -70000 : S.year; if (A.ev || !Object.keys(H.act).length && !Object.keys(H.fin).length || S.year >= NOW) seekAll(y); H.year = Math.max(H.year, S.year); kick(); return; }
  if (!A.ev) startEvent(EV.find((e) => e.y[0] >= S.year) || EV[0]); else if (A.done && A.ev.i < EV.length - 1) startEvent(EV[A.ev.i + 1]); else { showDock(A.ev); kick(); }
}
function pause() { S.playing = false; $("#tlPlay").innerHTML = "&#9654; Play"; if (ready) { H.lastB = 0; borders(S.year); S.mvr = moves(S.year); } }
function step(d) {
  if (S.mode === "all") { const y = S.year; const e = d > 0 ? EV.find((x) => x.y[0] > y) : EV.slice().reverse().find((x) => x.y[0] < y - 1); if (e) { const was = S.playing; seekAll(e.y[0]); setYear(e.y[0]); if (was) kick(); else { H.year = e.y[0] + 0.01; drawAll(0); } } return; }
  const i = A.ev ? A.ev.i + d : Math.max(0, EV.findIndex((e) => e.y[0] >= S.year)); startEvent(EV[clamp(i, 0, EV.length - 1)]);
}
function goYear(y, keep) { pause(); clearConn(); y = clamp(Math.round(y), -70000, NOW); if (S.mode === "all") { seekAll(y); if (!keep) setYear(y); } else { clearCur(); setYear(y, keep); } }
function setMode(m, quiet) {
  if (S.mode === m && !quiet) return; const y = S.year; pause(); S.mode = m;
  $("#mAll").classList.toggle("on", m === "all"); $("#mMajor").classList.toggle("on", m === "major");
  clearCur(); clearAll();
  if (m === "all") { setProj("mercator"); seekAll(y); setTimeout(() => wholeWorld(), 80); } else { $("#feed").classList.remove("on"); setYear(y, true); }
  filters();
}

/* ---------- connections drawn on the map ---------- */
let connTimer = 0;
function clearConn() { clearInterval(connTimer); if (!ready) return; map.getSource("wi-conn").setData(FC([])); map.getSource("wi-connpt").setData(FC([])); }
/* pairs: [[fromId, toId]...]; the lines are drawn one after another, oldest first, with the year moving along */
function drawConn(ids, pairs) {
  pause(); clearCur(); clearAll(); $("#feed").classList.remove("on"); clearConn();
  const pts = ids.map((id) => N[id].at);
  if (!frameOn(pts, 1400)) wholeWorld(pts[0][0]);
  const lines = [], shown = {}; let k = 0;
  const flush = () => { map.getSource("wi-conn").setData(FC(lines.filter(Boolean))); map.getSource("wi-connpt").setData(FC(ids.filter((id) => shown[id]).map((id) => ptF(N[id].at, { n: N[id].title, id })))); };
  shown[pairs.length ? pairs[0][0] : ids[0]] = 1; flush(); setYear(clamp(N[ids[0]].year, -70000, NOW));
  connTimer = setInterval(() => {
    if (k >= pairs.length) { clearInterval(connTimer); return; }
    const a = N[pairs[k][0]], b = N[pairs[k][1]];
    if (gcDeg(a.at, b.at) > 0.3) lines.push(lineF(dense(a.at, b.at), {}));
    shown[a.id] = shown[b.id] = 1; flush(); setYear(clamp(Math.max(a.year, b.year), -70000, NOW)); k++;
  }, pairs.length > 14 ? 500 : 1500);
}

/* ---------- finding the path between two things ---------- */
function bfs(a, b, mode) {     // mode: "out" follows cause to effect, "any" either way
  const prev = {}; prev[a] = null; const q = [a];
  while (q.length) {
    const u = q.shift(); if (u === b) break;
    const nb = [];
    (OUT[u] || []).forEach((l) => nb.push({ v: l.to, how: l.how, fwd: true }));
    if (mode !== "out") (INN[u] || []).forEach((l) => nb.push({ v: l.from, how: l.how, fwd: false }));
    nb.forEach((x) => { if (!(x.v in prev)) { prev[x.v] = { u, how: x.how, fwd: x.fwd }; q.push(x.v); } });
  }
  if (!(b in prev)) return null;
  const steps = []; let v = b; while (prev[v]) { steps.unshift({ from: prev[v].u, to: v, how: prev[v].how, fwd: prev[v].fwd }); v = prev[v].u; }
  return steps;
}
function tree(id, dir) {       // everything downstream (or upstream) of one node; states are left out so the thread stays readable
  const seen = {}; seen[id] = 1; const out = []; let layer = [id], depth = 0;
  while (layer.length && depth < 12) { const next = []; depth++; layer.forEach((u) => ((dir === "out" ? OUT[u] : INN[u]) || []).forEach((l) => { const v = l.to || l.from; if (!seen[v] && N[v].type !== "st" && N[v].type !== "bt") { seen[v] = 1; out.push({ id: v, par: u, how: l.how, depth }); next.push(v); } })); layer = next; }
  return out;
}

/* ---------- search ---------- */
const ALIAS = [];
Object.keys(N).forEach((id) => { const n = N[id], t0 = n.title.replace(/\s*\(.*?\)/g, ""), names = [n.title, t0, t0.replace(/^the /i, "")].concat(n.al || []).filter((x, i, arr) => arr.indexOf(x) === i); names.forEach((s) => { const k = norm(s); if (k.length > 1) ALIAS.push({ k, id, pri: n.type === "en" ? 3 : n.type === "ev" ? 2 : n.type === "war" ? 1.5 : n.type === "era" ? 1 : n.type === "bt" ? -1 : 0, main: s === n.title }); }); });
ALIAS.sort((a, b) => b.k.length - a.k.length || b.pri - a.pri);
function mentions(q) {
  let s = " " + norm(q) + " "; const found = [];
  ALIAS.forEach((al) => { const i = s.indexOf(" " + al.k + " "); if (i < 0) return; if (!found.some((f) => f.id === al.id)) found.push({ id: al.id, i }); s = s.slice(0, i + 1) + "#".repeat(al.k.length) + s.slice(i + 1 + al.k.length); });
  return found.sort((a, b) => a.i - b.i).map((f) => f.id);
}
function suggest(q, max) {
  const k = norm(q); if (k.length < 2) return [];
  const seen = {}, out = [];
  ALIAS.forEach((al) => { if (seen[al.id]) return; const at = al.k.indexOf(k); if (at < 0) return; seen[al.id] = 1; out.push({ id: al.id, sc: (at === 0 ? 0 : 1) + (al.main ? 0 : 0.5) - al.pri * 0.2 + al.k.length / 200 }); });
  return out.sort((a, b) => a.sc - b.sc).slice(0, max || 16).map((o) => o.id);
}
function ask(q) {
  const m = mentions(q), h = $("#hits");
  if (m.length >= 2) { h.innerHTML = ""; openConn(m[0], m[m.length - 1]); return; }
  if (m.length === 1) { h.innerHTML = ""; openNode(m[0]); return; }
  const words = norm(q).split(" ").filter((w) => w.length > 3), near = {}; words.forEach((w) => suggest(w, 6).forEach((id) => { near[id] = 1; }));
  const ids = Object.keys(near).slice(0, 12);
  h.innerHTML = '<div class="qhelp">Nothing on the map goes by that name yet.' + (ids.length ? " Closest:" : " Try a person, state, place, country, holiday, crop or war.") + "</div>" + ids.map(hit).join(""); wireHits();
}
const when = (n) => (n.type === "ev" || n.type === "st" || n.type === "war" || n.type === "bt" ? fspan(n.y[0], n.y[1]) : n.type === "era" ? "" : n.k === "person" ? n.life : fy(n.year));
const hit = (id) => '<div class="h" data-id="' + id + '">' + esc(N[id].title) + "<small>" + esc(kindOf(N[id])) + (when(N[id]) ? " &middot; " + esc(when(N[id])) : "") + "</small></div>";
function wireHits() { $$("#hits .h").forEach((el) => { el.onclick = () => openNode(el.dataset.id); }); }

/* ---------- pictures: the lead image of the reference article, fetched when a box is opened ---------- */
const PIC = {};
const wikiUrl = (t) => "https://en.wikipedia.org/wiki/" + encodeURIComponent(t.replace(/ /g, "_"));
function picture(title, el) {
  if (!title || !el) return;
  const show = (d) => { if (!d || !d.src || !el.isConnected) return; el.innerHTML = '<img src="' + esc(d.src) + '" alt="" data-small="' + esc(d.small) + '" onerror="if(this.src!==this.dataset.small){this.src=this.dataset.small}else{this.parentNode.innerHTML=\'\'}"><figcaption>Picture from the Wikipedia article &ldquo;<a href="' + esc(d.page) + '" target="_blank" rel="noopener">' + esc(d.title) + "</a>&rdquo;, where its credit and licence are given.</figcaption>"; };
  if (title in PIC) return show(PIC[title]);
  fetch("https://en.wikipedia.org/api/rest_v1/page/summary/" + encodeURIComponent(title.replace(/ /g, "_"))).then((r) => (r.ok ? r.json() : null)).then((j) => {
    const th = j && j.thumbnail && j.thumbnail.source, big = th && j.originalimage && j.originalimage.width >= 500 && /\/\d+px-/.test(th) ? th.replace(/\/\d+px-/, "/500px-") : th;
    PIC[title] = th ? { src: big, small: th, page: (j.content_urls && j.content_urls.desktop && j.content_urls.desktop.page) || wikiUrl(title), title: j.title || title } : null; show(PIC[title]);
  }).catch(() => { PIC[title] = null; });
}

/* ---------- the boxes ---------- */
/* The back button retraces only what was opened from inside the box. A box opened from the map, the timeline, the index
   or the search starts a new trail, and going back from its first page returns to where it was opened from. */
const NAV = { st: [], i: -1, origin: null };
let inDet = false, navving = false, originNext = null;
const fromDet = (fn) => { inDet = true; try { fn(); } finally { inDet = false; } };
function show(html, key, fn) {
  if (key && !navving && !(NAV.st[NAV.i] && NAV.st[NAV.i].key === key)) {
    if (!inDet) { NAV.st = []; NAV.i = -1; NAV.origin = originNext; }
    NAV.st = NAV.st.slice(0, NAV.i + 1); NAV.st.push({ key, fn }); NAV.i = NAV.st.length - 1;
  }
  originNext = null;
  const d = $("#det"); $("#detBody").innerHTML = html; d.classList.add("open"); d.scrollTop = 0; document.body.classList.add("det-open");
  $("#detBack").disabled = false; $("#detBack").title = NAV.i <= 0 ? "Back to the map" : "Back"; $("#detFwd").disabled = NAV.i >= NAV.st.length - 1;
  $$("#detBody [data-go]").forEach((el) => { el.onclick = () => fromDet(() => openNode(el.dataset.go)); });
  $$("#detBody [data-m]").forEach((el) => { el.onclick = () => { const m = MV[+el.dataset.m]; goYear(m[0]); S.free = true; map.flyTo({ center: [m[3], m[4]], zoom: Math.max(3.4, map.getZoom()), padding: pad(), duration: 1100 }); }; });
}
function closeDet(quiet) { const was = $("#det").classList.contains("open"); $("#det").classList.remove("open"); document.body.classList.remove("det-open"); if (was && !quiet && !S.playing) { clearConn(); if (S.mode === "all") { seekAll(S.year); } wholeWorld(map.getCenter().lng); } }
const lk = (id, how) => '<div class="lk" data-go="' + id + '"><b>' + esc(N[id].title) + "</b><i>" + esc(when(N[id])) + "</i>" + (how ? "<span>" + esc(how) + "</span>" : "") + "</div>";
/* is this linked thing part of the invasion itself (a state on one side, a person active in it) or does it come before or after? */
function partOf(e, other, incoming) { const o = N[other]; if (o.type === "bt") return true; if (e.type !== "ev") return false; if (o.type === "st") return true; return o.k === "person" && incoming && o.y >= e.y[0] - 45 && o.y <= e.y[1]; }
function linksHtml(id) {
  const n = N[id], inn = INN[id] || [], out = OUT[id] || [], bef = [], mid = [], aft = []; let h = "";
  inn.forEach((l) => (partOf(n, l.from, true) ? mid : bef).push(lk(l.from, l.how)));
  out.forEach((l) => (partOf(n, l.to, false) ? mid : aft).push(lk(l.to, l.how)));
  if (n.type === "ev") { const r = eraOf(n.y[0]), r2 = eraOf(Math.min(n.y[1], NOW)); if (r.i > 0) bef.push(lk(ERAS[r.i - 1].id, "The period before: " + ERAS[r.i - 1].t)); mid.push(lk(r.id, "The world while this was happening")); if (r2.i < ERAS.length - 1) aft.push(lk(ERAS[r2.i + 1].id, "The period that followed")); }
  const what = "Invasions, Moments, People and Things ";
  const sec = (t, a) => (a.length ? '<details class="dd"><summary>' + t + "<i>" + a.length + "</i></summary>" + a.slice(0, 120).join("") + (a.length > 120 ? '<div class="mute" style="font-size:11.4px;margin:4px 0">The first 120 of ' + a.length + " are listed. The rest are on the map as battle dots.</div>" : "") + "</details>" : "");
  h += '<div class="hp-h">Everything on the Map Connected to This</div>' + sec(what + "That Led to This", bef) + sec(what + (n.type === "ev" || n.type === "war" ? "That Were Part of It" : "Tied to It"), mid) + sec(what + "That It Led To", aft);
  const dn = tree(id, "out").length, up = tree(id, "in").length;
  if (dn > out.length || up > inn.length) h += '<div class="acts">' + (dn ? '<button class="btn" data-thread="out">Everything this led to (' + dn + ")</button>" : "") + (up ? '<button class="btn" data-thread="in">Everything behind it (' + up + ")</button>" : "") + "</div>";
  return h;
}
function wireThread(id) { $$("#detBody [data-thread]").forEach((b) => { b.onclick = () => fromDet(() => openThread(id, b.dataset.thread)); }); }
function openNode(id) { const n = N[id]; if (!n) return; if (n.type === "ev") openEvent(n); else if (n.type === "era") openEra(n); else if (n.type === "st") openState(n); else if (n.type === "war") openWar(n); else if (n.type === "bt") openBattle(n); else openEnt(n); }
function openEvent(e, noplay) {
  const era = eraOf(e.y[0]);
  let h = '<div class="hp"><div class="hp-k">' + esc(kindOf(e)) + " &middot; " + esc(fspan(e.y[0], e.y[1])) + "</div><h3>" + esc(e.t) + '</h3><p class="who"><b>' + esc(e.a) + "</b> &rarr; " + esc(e.d) + '</p><p class="why">' + esc(e.why) + '</p><figure id="pic"></figure>';
  h += '<div class="seq"><div class="sl">Before</div><p>' + esc(e.b) + '</p><div class="sl">' + (e.kind === "consequence" ? "What happened" : "The invasion") + "</div><p>" + esc(e.x) + '</p><div class="sl">After</div><p>' + esc(e.n) + "</p></div>";
  h += '<div class="acts"><button class="btn on" id="replay">&#9654; Watch it unfold on the map</button><button class="btn" data-go="' + era.id + '">The world at this time</button></div>';
  h += '<div class="hp-h">How It Unfolded, Place by Place</div>' + e.tracks.map((t, ti) => t.map((w, wi) => '<div class="wp" data-t="' + ti + '" data-w="' + wi + '"><i>' + esc(fy(w.y)) + "</i><span>" + esc(w.name) + (w.note ? ". " + esc(w.note) : "") + "</span></div>").join("")).join('<div style="height:6px"></div>');
  h += linksHtml(e.id);
  h += '<div class="hp-h">Around You Today</div><div class="now">' + esc(e.now) + "</div>";
  h += '<div class="src">Reference for this entry and its picture: <a href="' + esc(wikiUrl(e.w)) + '" target="_blank" rel="noopener">' + esc(e.w) + "</a> (Wikipedia), which lists the underlying books and papers. The route is a smooth line through the places named, in date order; it shows direction, not the exact road or sea lane.</div></div>";
  show(h, e.id, () => openEvent(e, true)); picture(e.w, $("#pic")); wireThread(e.id);
  $("#replay").onclick = () => { pause(); startEvent(e); };
  $$("#detBody .wp").forEach((el) => { el.onclick = () => { const w = e.tracks[+el.dataset.t][+el.dataset.w]; S.free = true; map.flyTo({ center: [w.lng, w.lat], zoom: Math.max(4, map.getZoom()), padding: pad(), duration: 1000 }); }; });
  if (!noplay && !(A.ev === e && !A.done)) { pause(); startEvent(e); }
}
function openEra(r) {
  const evs = EV.filter((e) => e.y[0] <= r.y[1] && e.y[1] >= r.y[0]);
  let h = '<div class="hp"><div class="hp-k">The world at one moment &middot; ' + esc(fspan(r.y[0], r.y[1])) + "</div><h3>" + esc(r.t) + "</h3>";
  h += '<div class="seq" style="margin-top:12px"><div class="sl">What set the stage</div><p>' + esc(r.b) + '</p><div class="sl">The world at this moment</div><p>' + esc(r.x) + '</p><div class="sl">What it sets up</div><p>' + esc(r.n) + "</p></div>";
  h += '<div class="acts">' + (r.i ? '<button class="btn" data-go="' + ERAS[r.i - 1].id + '">&lsaquo; ' + esc(ERAS[r.i - 1].t) + "</button>" : "") + (r.i < ERAS.length - 1 ? '<button class="btn" data-go="' + ERAS[r.i + 1].id + '">' + esc(ERAS[r.i + 1].t) + " &rsaquo;</button>" : "") + "</div>";
  h += '<div class="hp-h">Invasions Under Way in These Years</div>' + (evs.length ? evs.map((e) => lk(e.id, e.why)).join("") : '<p class="mute">None on the map yet.</p>');
  h += '<div class="src">The map is showing the borders of ' + esc(fy(clamp(r.at, -123000, 2024))) + ". Click any coloured territory for its name.</div></div>";
  show(h, r.id, () => openEra(r)); goYear(r.at); if (!S.free) wholeWorld(map.getCenter().lng);
}
function entLinks(n) { const pairs = (INN[n.id] || []).map((l) => [l.from, n.id]).concat((OUT[n.id] || []).map((l) => [n.id, l.to])).sort((a, b) => Math.max(yr(a[0]), yr(a[1])) - Math.max(yr(b[0]), yr(b[1]))); const ids = [n.id]; pairs.forEach((p) => p.forEach((x) => { if (ids.indexOf(x) < 0) ids.push(x); })); drawConn(ids, pairs); }
function openEnt(n) {
  const person = n.k === "person", wt = n.n.replace(/\s*\(.*?\)/, "");
  let h = '<div class="hp"><div class="hp-k">' + esc(kindOf(n)) + " &middot; " + esc(person ? n.life : "enters the story " + fy(n.y)) + "</div><h3>" + esc(n.n) + "</h3>" + (person ? '<figure id="pic"></figure>' : "") + '<p class="why">' + esc(n.s) + "</p>";
  h += linksHtml(n.id);
  if (n.now) h += '<div class="hp-h">Around You Today</div><div class="now">' + esc(n.now) + "</div>";
  if (n.src) h += '<div class="src">' + n.src + "</div>";
  h += '<div class="acts"><button class="btn on" id="showln">&#9654; Draw these links on the map</button></div>' + (person ? '<div class="src">Reference and picture: <a href="' + esc(wikiUrl(wt)) + '" target="_blank" rel="noopener">' + esc(wt) + "</a> (Wikipedia).</div>" : "") + "</div>";
  show(h, n.id, () => openEnt(n)); wireThread(n.id); $("#showln").onclick = () => entLinks(n); entLinks(n); if (person) picture(wt, $("#pic"));
}
function mvRows(list, max) { const rows = list.slice().sort((a, b) => MV[b][5] - MV[a][5]).slice(0, max).sort((a, b) => MV[a][0] - MV[b][0]); return rows.map((i) => { const m = MV[i]; return '<div class="mvl" data-m="' + i + '"><i>' + esc(fy(m[0])) + "</i>" + esc(SNAMES[m[1]]) + " gains about " + num(m[5]) + " km&sup2; from " + esc(SNAMES[m[2]]) + "</div>"; }).join("") + (list.length > max ? '<div class="mute" style="font-size:11.4px;margin-top:4px">The ' + max + " largest of " + list.length + " are listed.</div>" : ""); }
function openState(s) {
  const named = (INN[s.id] || []).concat(OUT[s.id] || []).map((l) => l.from || l.to).filter((id, i, a) => N[id].type === "ev" && a.indexOf(id) === i);
  let h = '<div class="hp"><div class="hp-k">State &middot; on the map ' + esc(fspan(s.y[0], s.y[1])) + "</div><h3>" + esc(s.n) + '</h3><figure id="pic"></figure>';
  h += '<p class="kv">' + (s.member ? "Counted as part of " + esc(s.member) + ". " : "") + "Its outline changes " + (s.recs.length - 1) + (s.recs.length === 2 ? " time" : " times") + " in the border set. It was largest around " + esc(fy(s.peak)) + ".</p>";
  h += '<div class="acts"><button class="btn on" id="showst">Show it at its largest</button></div>';
  if (named.length) h += '<div class="hp-h">Accounts That Name It</div>' + named.map((id) => lk(id, N[id].why)).join("");
  if (s.gain.length) h += '<div class="hp-h">Land It Gained</div>' + mvRows(s.gain, 14);
  if (s.lose.length) h += '<div class="hp-h">Land It Lost</div>' + mvRows(s.lose, 14);
  h += '<div class="src">Outline and dates from the Cliopatria border set. Gains and losses are worked out by comparing each outline with the outlines of the year before; they say which state the land was drawn under, not how or why it changed. ' + (s.wiki ? 'Reference: <a href="' + esc(wikiUrl(s.wiki)) + '" target="_blank" rel="noopener">' + esc(s.wiki.replace(/_/g, " ")) + "</a> (Wikipedia)." : "") + "</div></div>";
  const go = () => { goYear(s.peak); S.free = true; map.flyTo({ center: s.at, zoom: clamp(5.4 - Math.log2(Math.max(1, s.size)), 1.6, 6), padding: pad(), duration: 1300 }); };
  show(h, s.id, () => openState(s)); $("#showst").onclick = go; go(); if (s.wiki) picture(s.wiki, $("#pic"));
}
function openThread(id, dir) {
  const t = tree(id, dir), n = N[id];
  let h = '<div class="hp"><div class="hp-k">' + (dir === "out" ? "Everything this led to" : "Everything behind it") + '</div><h3 data-go="' + id + '" style="cursor:pointer">' + esc(n.title) + '</h3><p class="why">' + (dir === "out" ? "Each line below came out of the one it is indented under. Read down to follow one event to the present." : "Each line below helped cause the one it is indented under. Read down to go further back.") + "</p>";
  const kids = {}; t.forEach((x) => (kids[x.par] = kids[x.par] || []).push(x));
  const walk = (u) => (kids[u] || []).sort((a, b) => yr(a.id) - yr(b.id)).map((x) => '<div class="thr" style="--d:' + (x.depth - 1) + '">' + lk(x.id, x.how) + "</div>" + walk(x.id)).join("");
  h += walk(id) + '<div class="acts"><button class="btn on" id="showln">&#9654; Draw it on the map again</button></div></div>';
  const go = () => { const s = t.slice().sort((a, b) => a.depth - b.depth || yr(a.id) - yr(b.id)); drawConn([id].concat(s.map((x) => x.id)), s.map((x) => (dir === "out" ? [x.par, x.id] : [x.id, x.par]))); };
  show(h, id + ":" + dir, () => openThread(id, dir)); $("#showln").onclick = go; go();
}
/* how two things are connected, written out as one account: each paragraph is one link in the chain, and ends with the sentence that leads to the next */
const sents = (t, n) => ((t || "").match(/[^.!?]+[.!?]+(?=\s|$)/g) || [t || ""]).slice(0, n).join("").trim();
function tell(id, bridge) {
  const n = N[id], w = when(n); let body;
  if (n.type === "ev") body = esc(n.why) + " " + esc(sents(n.x, 3));
  else if (n.type === "st") body = "A state drawn on the map from " + esc(fy(n.y[0])) + " to " + esc(fy(n.y[1])) + (n.member ? ", counted as part of " + esc(n.member) : "") + ".";
  else if (n.type === "era") body = esc(sents(n.x, 2));
  else body = esc(n.s);
  return '<p class="tell"><b data-go="' + id + '">' + esc(n.title) + "</b>" + (w ? ", " + esc(w) : "") + ". " + body + (bridge ? " " + bridge : "") + "</p>";
}
function openConn(a, b) {
  let steps = bfs(a, b, "out"), kind = "fwd";
  if (!steps) { const back = bfs(b, a, "out"); if (back) { steps = back; kind = "rev"; const t = a; a = b; b = t; } }
  if (!steps) { steps = bfs(a, b, "any"); kind = "any"; }
  const A1 = N[a], B1 = N[b];
  let h = '<div class="hp"><div class="hp-k">How two things are connected</div><h3>' + esc(A1.title) + " and " + esc(B1.title) + "</h3>";
  if (!steps) { h += '<p class="why">The map has no chain of links between these two yet. Open either one to see what it is tied to.</p>' + lk(a) + lk(b) + "</div>"; show(h, "c:" + a + ":" + b, () => openConn(a, b)); return; }
  const chain = [a].concat(steps.map((s) => s.to));
  h += '<p class="why">' + (kind === "any" ? "Neither led to the other. They are joined through things they share: " : kind === "rev" ? esc(A1.title) + " came first and led to the other: " : "The first led to the second: ") + chain.map((id) => esc(N[id].title)).join(" &rarr; ") + ".</p>";
  chain.forEach((id, i) => { const s = steps[i]; h += tell(id, s ? (s.fwd ? "" : "<span class=\"mute\">The link here runs back to an earlier cause.</span> ") + "<span class=\"br\">" + esc(s.how) + "</span>" : ""); });
  const nows = [b, a].filter((id) => N[id].now).concat(chain.slice().reverse().filter((id) => N[id].now && id !== a && id !== b)).slice(0, 2);
  h += '<p class="tell"><b>Today.</b> ' + (nows.length ? nows.map((id) => esc(N[id].now)).join(" ") : "No note on the present has been written for these two yet.") + "</p>";
  h += '<div class="acts"><button class="btn on" id="showln">&#9654; Draw it on the map again</button></div><div class="src">Put together from the accounts and links stored in this map, not from a web search. Click a name in bold for its full account.</div></div>';
  const go = () => drawConn(chain, steps.map((s) => [s.from, s.to]));
  show(h, "c:" + a + ":" + b, () => openConn(a, b)); $("#showln").onclick = go; go();
}

/* ---------- clicking the map ---------- */
const tt = $("#ttip");
function tip(html, x, y) { if (!html) { tt.style.display = "none"; return; } tt.innerHTML = html; tt.style.display = "block"; tt.style.left = Math.min(innerWidth - tt.offsetWidth - 8, x + 14) + "px"; tt.style.top = Math.min(innerHeight - tt.offsetHeight - 8, y + 14) + "px"; }
let pop = null;
function popup(ll, h, again) {
  if (pop) pop.remove(); pop = new maplibregl.Popup({ maxWidth: "310px" }).setLngLat(ll).setHTML(h).addTo(map);
  $$("[data-go]", pop.getElement()).forEach((el) => { el.onclick = () => {
    const year = S.year, cam = { center: map.getCenter(), zoom: map.getZoom() };
    originNext = () => { pause(); clearConn(); goYear(year); map.jumpTo(cam); if (again) again(); };      // back from the box returns to this popup, this year, this view
    pop.remove(); openNode(el.dataset.go);
  }; });
}
/* the written accounts that cover a place and year */
function accountsNear(lng, lat, y, names) {
  const ks = (names || []).map(norm);
  return EV.filter((e) => e.y[0] - 15 <= y && e.y[1] + 15 >= y && (e.pts.some((w) => Math.abs(w.lng - lng) < 9 && Math.abs(w.lat - lat) < 7) || ks.some((k) => norm(e.a + " " + e.d).indexOf(k) >= 0))).slice(0, 4);
}
const frow = (k, v) => (v ? '<div class="frow"><i>' + k + "</i><span>" + esc(v) + "</span></div>" : "");
const btFacts = (d) => frow("Part of", d[5]) + frow("Sides", d[7]) + frow("Result", d[6]);
const btWiki = (d) => (d[8] === 0 ? "" : d[8] || d[4]);
const btSrc = (d) => (d[9] === 1 ? "DBpedia" : d[9] === 2 ? "Wikidata" : "DBpedia and Wikidata");
function battlePopup(i) {
  const n = BT[i], d = n.d, tied = (INN[n.id] || []).map((l) => l.from), acc = tied.length ? [] : accountsNear(d[0], d[1], d[2], []);
  let h = '<div class="pp"><h4>' + esc(n.n) + '</h4><div class="mute" style="font-size:11.6px;margin-bottom:5px">Battle or other armed clash &middot; ' + esc(fspan(d[2], d[3])) + "</div>" + btFacts(d);
  h += lk(n.id, "Open this battle's page");
  if (tied.length) h += tied.map((id) => lk(id)).join("");
  else if (acc.length) h += '<div class="mute" style="font-size:11.4px">Accounts covering this place and time (the record does not say which, if any, it belongs to):</div>' + acc.map((e) => lk(e.id)).join("");
  popup([d[0], d[1]], h + "</div>", () => battlePopup(i));
}
const PTYPE = ["Attack (kind not recorded)", "Attempted attack", "Ship boarded", "Ship hijacked"];
function piratePopup(i) {
  const r = PI[i];
  let h = '<div class="pp"><h4>Pirate attack, ' + esc(r[2]) + '</h4><div class="mute" style="font-size:11.6px;margin-bottom:5px">' + esc(PTYPE[r[3]]) + "</div>" + frow("Ship", [r[4], r[5]].filter(Boolean).join(", ")) + frow("Where", r[6]) + frow("Nearest coast", r[8]);
  if (r[7]) h += '<div style="font-size:12.2px;margin:5px 0">' + esc(r[7]) + "</div>";
  h += (N.piracy ? lk("piracy", "Piracy and the law of the sea") : "") + '<div class="mute" style="font-size:11px;margin-top:4px">International Maritime Bureau reports, as compiled by Benden, Feng and Wang (2021).</div></div>';
  popup([r[0], r[1]], h, () => piratePopup(i));
}
function showAt(n, z) { goYear(n.y[0] + (n.type === "bt" ? 0 : 0)); S.free = true; map.flyTo({ center: n.at, zoom: z, padding: pad(), duration: 1100 }); }
function openBattle(n) {
  const d = n.d, wt = btWiki(d), tied = (INN[n.id] || []), acc = accountsNear(d[0], d[1], d[2], []).filter((e) => !tied.some((l) => l.from === e.id));
  let h = '<div class="hp"><div class="hp-k">Battle or other armed clash &middot; ' + esc(fspan(d[2], d[3])) + "</div><h3>" + esc(n.n) + '</h3><figure id="pic"></figure>' + btFacts(d);
  if (tied.length) h += '<div class="hp-h">What It Was Part Of</div>' + tied.map((l) => lk(l.from, l.how)).join("");
  if (acc.length) h += '<div class="hp-h">Accounts Covering This Place and Time</div><p class="kv">Chosen by place and year. The battle\'s own record does not name them.</p>' + acc.map((e) => lk(e.id)).join("");
  h += lk(eraOf(d[2]).id, "The world at this time");
  h += '<div class="acts"><button class="btn on" id="showbt">Show it on the map</button></div><div class="src">Record from ' + btSrc(d) + ", which take it from Wikipedia" + (wt ? ': <a href="' + esc(wikiUrl(wt)) + '" target="_blank" rel="noopener">' + esc(wt) + "</a>" : "") + ". This map has not written its own account of this battle.</div></div>";
  show(h, n.id, () => openBattle(n)); $("#showbt").onclick = () => showAt(n, 5); if (wt) picture(wt, $("#pic"));
}
function openWar(n) {
  const w = n.d, wt = w.u ? decodeURIComponent(w.u.split("/wiki/")[1] || "").replace(/_/g, " ") : n.n;
  let h = '<div class="hp"><div class="hp-k">War &middot; ' + esc(w.date || fspan(n.y[0], n.y[1])) + "</div><h3>" + esc(n.n) + '</h3><figure id="pic"></figure>';
  h += frow("Fought by", w.comb) + frow("Where", w.loc) + frow("Deaths", w.deaths) + frow("Share of the world's people then", w.share);
  if (w.ext) h += '<p class="why">' + esc(w.ext) + "</p>";
  h += linksHtml(n.id) + lk(eraOf(n.y[0]).id, "The world when it began");
  h += '<div class="acts"><button class="btn on" id="showbt">Show it on the map</button></div>';
  h += '<div class="src">Death toll from Wikipedia\'s <a href="https://en.wikipedia.org/wiki/List_of_wars_by_death_toll" target="_blank" rel="noopener">List of wars by death toll</a> (CC BY-SA 4.0), as read ' + esc(X.warsRead || "") + '. The account is the opening of the Wikipedia article <a href="' + esc(w.u || wikiUrl(wt)) + '" target="_blank" rel="noopener">' + esc(wt) + "</a>." + (w.dotHow ? " " + esc(w.dotHow) : "") + ((w.refs || []).length ? "<br>Sources the list cites for the toll: " + w.refs.map((r) => '<a href="' + esc(r.u) + '" target="_blank" rel="noopener">' + esc(r.t) + "</a>").join("; ") + "." : "") + "</div></div>";
  show(h, n.id, () => openWar(n)); wireThread(n.id); $("#showbt").onclick = () => showAt(n, 3.2); picture(wt, $("#pic"));
}
function movePopup(i) {
  const m = MV[i], acc = accountsNear(m[3], m[4], m[0], [SNAMES[m[1]], SNAMES[m[2]]]);
  let h = '<div class="pp"><h4>Land changes hands, ' + esc(fy(m[0])) + '</h4><div style="margin:4px 0 8px">' + esc(moveText(m)) + (m[6] & 1 ? " " + esc(SNAMES[m[1]]) + " first appears on the map this year." : "") + (m[6] & 2 ? " " + esc(SNAMES[m[2]]) + " is gone from the map after it." : "") + "</div>";
  h += acc.length ? '<div class="mute" style="font-size:11.4px">Accounts covering this place and time:</div>' + acc.map((e) => lk(e.id)).join("") : '<div class="mute" style="font-size:11.4px">No written account covers this change yet. The border set records that it happened, not why.</div>';
  h += lk("s" + m[1]) + lk("s" + m[2]) + "</div>";
  popup([m[3], m[4]], h, () => movePopup(i));
}
function polityPopup(f, ll) {
  const name = f.properties.n, si = f.properties.si, era = eraOf(S.year);
  let h = '<div class="pp"><h4>' + esc(name) + "</h4>";
  if (si >= 0) {
    const s = ST[si], near = s.gain.concat(s.lose).filter((i) => Math.abs(MV[i][0] - S.year) <= Math.max(30, mvWin(S.year) * 3)).sort((a, b) => MV[b][5] - MV[a][5]).slice(0, 4).sort((a, b) => MV[a][0] - MV[b][0]);
    const acc = accountsNear(ll.lng, ll.lat, S.year, [name]);
    h += '<div class="mute" style="font-size:11.6px;margin-bottom:6px">' + (f.properties.s ? "Part of " + esc(f.properties.s) + " &middot; " : "") + "on the map " + esc(fspan(s.y[0], s.y[1])) + "</div>";
    h += near.map((i) => '<div style="font-size:12px;margin:3px 0">' + esc(moveText(MV[i])) + "</div>").join("");
    h += acc.map((e) => lk(e.id)).join("") + '<div class="lk" data-go="' + s.id + '"><b>Everything about ' + esc(name) + "</b><span>Its gains, losses and the accounts that name it</span></div>";
  } else {
    const k = norm(name), rel = EV.filter((e) => norm(e.a + " " + e.d + " " + e.t + " " + (e.al || []).join(" ")).indexOf(k) >= 0 || e.pts.some((w) => Math.abs(w.lng - ll.lng) < 5 && Math.abs(w.lat - ll.lat) < 4 && w.y < STATES_FROM)).slice(0, 5);
    h += '<div class="mute" style="font-size:11.6px;margin-bottom:6px">' + (f.properties.s ? "Under " + esc(f.properties.s) + " &middot; " : "") + "a people or culture of the time, before states</div>" + rel.map((e) => lk(e.id)).join("");
  }
  h += '<div class="lk" data-go="' + era.id + '"><b>The world at this time</b><span>' + esc(era.t) + "</span></div></div>";
  popup(ll, h, () => polityPopup(f, ll));
}
function wireMap() {
  const hot = ["wi-dots", "wi-past", "wi-cur", "wi-conn-pt", "wi-tag", "wi-bt", "wi-pi", "wi-mv"];
  map.on("click", (ev) => {
    const b = [[ev.point.x - 5, ev.point.y - 5], [ev.point.x + 5, ev.point.y + 5]];
    let f = map.queryRenderedFeatures(b, { layers: ["wi-conn-pt", "wi-tag"] })[0];
    if (f && f.properties.id) { pause(); return f.layer.id === "wi-tag" ? openEvent(N[f.properties.id], true) : openNode(f.properties.id); }
    if (map.queryRenderedFeatures(b, { layers: ["wi-cur"] })[0] && A.ev) { pause(); return openEvent(A.ev, true); }
    f = map.queryRenderedFeatures(b, { layers: ["wi-dots", "wi-past"] })[0];
    if (f) return openNode(f.properties.id);
    f = S.bt && map.queryRenderedFeatures(b, { layers: ["wi-bt"] })[0];
    if (f) { pause(); return battlePopup(f.properties.i); }
    f = S.pi && map.queryRenderedFeatures(b, { layers: ["wi-pi"] })[0];
    if (f) { pause(); return piratePopup(f.properties.i); }
    f = S.mv && map.queryRenderedFeatures(b, { layers: ["wi-mv"] })[0];
    if (f) { pause(); return movePopup(f.properties.i); }
    f = S.pol && map.queryRenderedFeatures(ev.point, { layers: ["wi-pol-fill"] })[0];
    if (f) { pause(); polityPopup(f, ev.lngLat); }
  });
  map.on("mousemove", (ev) => {
    const b = [[ev.point.x - 4, ev.point.y - 4], [ev.point.x + 4, ev.point.y + 4]];
    let f = map.queryRenderedFeatures(b, { layers: hot })[0], h = "";
    if (f) h = f.layer.id === "wi-mv" ? esc(moveText(MV[f.properties.i])) : esc(f.properties.t || f.properties.n || (A.ev && A.ev.t) || "");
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
  const wl = [0, 0, 0];
  WARS.slice().sort((a, b) => a.y[0] - b.y[0]).forEach((w) => { const a = xOf(w.y[0]), wd = Math.max(5, xOf(Math.min(w.y[1], NOW)) - a); let l = wl.findIndex((end) => end <= a); if (l < 0) l = wl.indexOf(Math.min.apply(null, wl)); wl[l] = a + wd + 2; h += '<div class="ev wr" data-id="' + w.id + '" style="left:' + a + "px;width:" + wd + "px;top:" + (86 + l * 8) + 'px"></div>'; });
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
  tr.addEventListener("mousemove", (ev) => { const el = ev.target; let s = ""; if (el.classList.contains("ev")) { const e = N[el.dataset.id]; s = "<b style='font-weight:400'>" + esc(e.title) + (e.type === "war" && e.d.deaths ? " &middot; " + esc(e.d.deaths) + " dead" : "") + "</b><br><span class='mute'>" + esc(fspan(e.y[0], e.y[1])) + "</span>"; } else if (!el.classList.contains("era")) s = esc(fy(yOf(ev.clientX - tr.getBoundingClientRect().left))); tip(s, ev.clientX, ev.clientY - 60); });
  tr.addEventListener("mouseleave", () => tip(""));
  $("#tlPlay").onclick = () => (S.playing ? pause() : play());
  $("#tlPrev").onclick = () => step(-1); $("#tlNext").onclick = () => step(1);
  $("#tlStart").onclick = () => { pause(); if (S.mode === "all") { seekAll(-70000); play(); } else { S.playing = true; $("#tlPlay").innerHTML = "&#10073;&#10073; Pause"; startEvent(EV[0]); } };
  $("#tlSpeed").onchange = (ev) => { S.speed = +ev.target.value; };
  $("#tlEra").onclick = () => openNode(eraOf(S.year).id);
  $("#mAll").onclick = () => setMode("all"); $("#mMajor").onclick = () => { setProj("globe"); setMode("major"); };
}
function speedBy(d) { const sel = $("#tlSpeed"); sel.selectedIndex = clamp(sel.selectedIndex + d, 0, sel.options.length - 1); S.speed = +sel.value; }

/* ---------- left panel ---------- */
const TABS = [["ev", "Invasions"], ["era", "Moments"], ["pe", "People"], ["en", "Things"], ["st", "States"], ["war", "Wars"], ["bt", "Battles"]];
function buildKey() {
  let h = '<div class="psec" style="margin-top:6px">Ask How Two Things Are Connected</div><input id="q" class="inp" type="search" placeholder="Type one or two names" autocomplete="off"><div class="qhelp">Two names (a person, state, place, country, holiday, crop, war) give the chain between them, drawn on the map. One name opens it.</div><div id="hits"></div>';
  h += '<div class="psec">Everything on the Map</div><div class="tabs">' + TABS.map((t) => '<button class="btn" data-tab="' + t[0] + '">' + t[1] + "</button>").join("") + '</div><div id="ilist" class="scroll"></div>';
  $("#keyBody").innerHTML = h;
  const q = $("#q");
  q.oninput = () => { const m = mentions(q.value), s = suggest(q.value); let t = ""; if (m.length >= 2) t += '<div class="h" data-conn="1">Connect <b style="font-weight:400;color:var(--accent-hi)">' + esc(N[m[0]].title) + "</b> and <b style='font-weight:400;color:var(--accent-hi)'>" + esc(N[m[m.length - 1]].title) + "</b> &crarr;</div>"; $("#hits").innerHTML = t + s.map(hit).join(""); wireHits(); const c = $("#hits [data-conn]"); if (c) c.onclick = () => ask(q.value); };
  q.onkeydown = (ev) => { if (ev.key === "Enter") ask(q.value); ev.stopPropagation(); };
  $$("#keyBody [data-tab]").forEach((b) => { b.onclick = () => { S.tab = b.dataset.tab; drawIndex(); }; });
  drawIndex();
}
function drawIndex() {
  $$("#keyBody [data-tab]").forEach((b) => b.classList.toggle("on", b.dataset.tab === S.tab));
  const li = (id, yy, t) => '<div class="li" data-id="' + id + '">' + (yy == null ? "" : "<i>" + esc(yy) + "</i>") + "<span>" + esc(t) + "</span></div>";
  let h = "";
  if (S.tab === "ev") ERAS.forEach((r) => { const evs = EV.filter((e) => e.y[0] >= r.y[0] && e.y[0] <= r.y[1]); if (!evs.length) return; h += '<div class="g" data-id="' + r.id + '">' + esc(r.t) + "</div>" + evs.map((e) => li(e.id, fshort(e.y[0]), e.t)).join(""); });
  else if (S.tab === "era") h = ERAS.map((r) => li(r.id, fshort(r.y[0]), r.t)).join("");
  else if (S.tab === "pe") h = ENTS.filter((n) => n.k === "person").sort((a, b) => a.y - b.y).map((n) => li(n.id, fshort(n.y), n.n)).join("");
  else if (S.tab === "en") Object.keys(KIND).forEach((k) => { const es = ENTS.filter((n) => n.k === k).sort((a, b) => a.n.localeCompare(b.n)); if (es.length) h += '<div class="g">' + esc(KIND[k]) + "</div>" + es.map((n) => li(n.id, null, n.n)).join(""); });
  else if (S.tab === "war") h = '<div class="g">' + WARS.length + " wars from Wikipedia's list by death toll, oldest first</div>" + WARS.slice().sort((a, b) => a.y[0] - b.y[0]).map((w) => li(w.id, fshort(w.y[0]), w.n + (w.d.deaths ? " (" + w.d.deaths + " dead)" : ""))).join("");
  else if (S.tab === "bt") { const y = Math.round(S.year), i0 = btLo(y), a = Math.max(0, i0 - 150), b = Math.min(BT.length, i0 + 250); h = '<div class="g">' + num(BT.length) + " battles on the map. Listed: those nearest " + esc(fy(y)) + '. Move the timeline for others, or search a name.</div>' + BT.slice(a, b).map((n) => li(n.id, fshort(n.y[0]), n.n)).join(""); }
  else h = '<div class="g">' + ST.length + " states, A to Z</div>" + ST.slice().sort((a, b) => a.n.localeCompare(b.n)).map((s) => li(s.id, fshort(s.y[0]), s.n)).join("");
  $("#ilist").innerHTML = h; $$("#ilist [data-id]").forEach((el) => { el.onclick = () => openNode(el.dataset.id); });
}

/* ---------- right panel ---------- */
function buildTr() {
  let h = '<div class="psec" style="margin-top:0">Basemap</div><div class="bases">' + CulpritsBasemaps.list.map((b) => '<label><input type="radio" name="bm" value="' + b[0] + '"' + (BM.current() === b[0] ? " checked" : "") + "> " + esc(b[1]) + "</label>").join("") + "</div>";
  h += '<div class="psec">Globe</div><div class="seg"><button class="btn' + (proj === "globe" ? " on" : "") + '" data-proj="globe">Round</button><button class="btn' + (proj === "mercator" ? " on" : "") + '" data-proj="mercator">Flat</button></div>';
  h += '<div class="psec">On the Map</div>' + [["pol", "States and peoples of the time"], ["names", "Their names"], ["mv", "Land changing hands"], ["bt", "Battles (" + num(BT.length) + ")"], ["pi", "Pirate attacks at sea, 1993 to 2020"], ["past", "Routes of earlier invasions"]].map((c) => '<label class="chk"><input type="checkbox" data-c="' + c[0] + '"' + (S[c[0]] ? " checked" : "") + "> " + c[1] + "</label>").join("");
  h += '<div class="lg"><div><i class="l1"></i>An invasion under way, growing along its route</div><div><i class="l2"></i>Earlier invasions; they fade out with time</div><div><i class="d1"></i>An invasion: click for the full account</div><div><i class="d2"></i>Land that changed hands: click for who gained and who lost</div><div><i class="d3"></i>A battle, shown for a few years after it was fought</div><div><i class="d4"></i>A pirate attack on a ship</div><div><i class="l3"></i>A link found by the search box</div></div>';
  $("#trBody").innerHTML = h;
  $$("#trBody input[name=bm]").forEach((r) => { r.onchange = () => BM.set(r.value); });
  $$("#trBody [data-proj]").forEach((b) => { b.onclick = () => { setProj(b.dataset.proj); setTimeout(() => { if (A.ev && !A.done) frameOn(A.ev.pts.map((w) => [w.lng, w.lat]), 800); else wholeWorld(map.getCenter().lng); }, 80); }; });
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

function buildMore() {
  $("#about").innerHTML += "<h3>Wars, Battles and Pirate Attacks</h3><p>Three sets of records made by others are on the map beside its own accounts. <b>Battles:</b> " + num(BT.length) + " battles, sieges and other armed clashes that DBpedia and Wikidata give both a place and a year, shown as small dots for a few years after each was fought. <b>Wars:</b> the " + WARS.length + " wars on Wikipedia's list of wars by death toll, each with its toll, its sides and the opening of its Wikipedia article, drawn as the lower row of bars on the timeline. These were moved here from the Wars, Militaries and Weapons map, which now covers the present. <b>Pirate attacks:</b> " + num(PI.length) + " attacks on ships from 1993 to 2020. All three can be searched by name and switched off in the panel on the right.</p>";
  $("#method").innerHTML += "<h3>Battles</h3><p>From DBpedia (every military conflict with coordinates) and Wikidata (every item that is a battle, or a kind of battle, with coordinates), joined on the Wikipedia article they share. These are the two sources behind the <a href='https://battles.nodegoat.net/' target='_blank' rel='noopener'>nodegoat map of battles</a>, read directly; nodegoat's own file is not offered for download. " + num(X.battlesNoDate || 0) + " records with a place but no year could not be put on a timeline and are left off. A battle is tied to a war or an account only where its record names that war. Both sources are built from Wikipedia, so they share its gaps: Europe and North America since 1500 are covered far more thickly than anywhere else.</p><h3>Wars by Death Toll</h3><p>Wikipedia, List of wars by death toll (CC BY-SA 4.0), as read " + esc(X.warsRead || "") + ", with the sources the list cites for each toll. Each war's dot is a handle for the war, not a battle site.</p><h3>Pirate Attacks</h3><p>Benden, Feng and Wang, Crime at Sea: A Global Database of Maritime Pirate Attacks (1993&ndash;2020), Journal of Open Humanities Data, 2021 (CC BY 4.0), from International Maritime Bureau reports.</p><h3>Deaths in War</h3><p>The range of 150 million to 1 billion is from Chris Hedges, What Every Person Should Know About War (2003).</p>";
}

/* ---------- the figures in the opening box ---------- */
function buildStat() {
  const el = $("#istat"); if (!el) return;
  const Y0 = 1500, Y1 = 2020, n = Y1 - Y0 + 1, bt = new Array(n).fill(0), wr = new Array(n).fill(0);
  BT.forEach((b) => { const y = b.y[0]; if (y >= Y0 && y <= Y1) bt[y - Y0]++; });
  WARS.forEach((w) => { for (let y = Math.max(Y0, w.y[0]); y <= Math.min(Y1, w.y[1]); y++) wr[y - Y0]++; });
  const W = 660, Hh = 74, mb = Math.max.apply(null, bt), mw = Math.max.apply(null, wr), x = (i) => (i / (n - 1)) * W;
  let bars = ""; bt.forEach((v, i) => { if (v) bars += '<rect x="' + x(i).toFixed(1) + '" y="' + (Hh - 12 - (v / mb) * (Hh - 16)).toFixed(1) + '" width="1.1" height="' + ((v / mb) * (Hh - 16)).toFixed(1) + '" fill="#c4686e"/>'; });
  const line = wr.map((v, i) => (i ? "L" : "M") + x(i).toFixed(1) + " " + (Hh - 12 - (v / mw) * (Hh - 16)).toFixed(1)).join("");
  let ticks = ""; for (let y = 1500; y <= 2000; y += 100) ticks += '<text x="' + x(y - Y0).toFixed(1) + '" y="' + (Hh - 1) + '" font-size="9.5" fill="#a9a3ad">' + y + "</text>";
  const top = bt.map((v, i) => [v, i + Y0]).sort((a, b) => b[0] - a[0]).slice(0, 3);
  el.innerHTML = '<p class="big">Estimates of the number of people killed in wars through all of human history run from 150 million to 1 billion. <span class="mute" style="font-size:12px">Chris Hedges, <a href="https://www.nytimes.com/2003/07/06/books/chapters/what-every-person-should-know-about-war.html" target="_blank" rel="noopener">What Every Person Should Know About War</a>, 2003.</span></p>' +
    '<svg viewBox="0 0 ' + W + " " + Hh + '" preserveAspectRatio="none" role="img" aria-label="Battles recorded per year and wars under way per year, 1500 to 2020">' + bars + '<path d="' + line + '" fill="none" stroke="#e6e2ea" stroke-width="1.1"/>' + ticks + "</svg>" +
    '<p class="cap"><b style="font-weight:400;color:#d9a39a">Bars:</b> battles and other armed clashes recorded for each year from 1500 to 2020, out of the ' + num(BT.length) + " on this map (most in " + top.map((t) => t[1] + " with " + t[0]).join(", ") + '). <b style="font-weight:400;color:#e6e2ea">Line:</b> how many of the ' + WARS.length + ' wars on Wikipedia\'s list by death toll were under way (at most ' + mw + ' at once). Both are counts of what has been recorded, and recent centuries are far better recorded. A fuller count of this kind, of every pair of sides at war in each year from 1500 to 2020, is in Bajpai and Singh, <a href="https://www.researchgate.net/publication/353053943_Temporal_Analysis_of_Worldwide_War" target="_blank" rel="noopener">Temporal Analysis of Worldwide War</a> (2021), whose curve peaks in 1914, in 1945 and, highest of all, after 2001.</p>';
}

/* ---------- about and method ---------- */
function buildInfo() {
  const nE = EV.filter((e) => !e.kind).length, nP = ENTS.filter((n) => n.k === "person").length, nT = ENTS.length - nP, nL = EV.reduce((s, e) => s + (e.to || []).length, 0) + ENTS.reduce((s, n) => s + (n.ln || []).length, 0);
  $("#about").innerHTML = "<h2>About This Map</h2>" +
    "<p>History is usually handed over in pieces: a war here, a king there, a date to memorise. The pieces are rarely joined, so it is hard to see what any of them has to do with the street you live on. This map joins them. It follows one thread, who invaded whom, from the first humans to this year, and for each invasion it says three things in order: what came before and why it happened, what was done, and what it set up next.</p>" +
    "<p>Invasions are the thread because they are how most of today's borders, languages, religions and populations came to be where they are. Following them brings in the rest of world history along the way: the trade routes that made a place worth taking, the diseases that travelled with armies, the treaties and organisations built afterwards to stop the next war.</p>" +
    "<h3>Two Ways to Watch</h3><ul><li><b>All of history.</b> The years run forward on a flat map of the whole world. Borders move year by year. Every invasion under way is drawn at the same moment, and the list on the right names each one and gives its reason. A ring marks each place where land passed from one state to another; click it to see who gained and who lost.</li><li><b>Major events, one by one.</b> The invasions with a full written account, followed in order, with the map moving to each.</li></ul>" +
    "<h3>How to Use It</h3><ul><li><b>Scroll the timeline.</b> Drag the strip along the bottom, or click any point on it, to see the states of that year. The top row of the strip names each period; click a name for a description of the whole world at that time.</li><li><b>Click anything.</b> A dot or route opens the full account of that invasion. A coloured territory gives its name, its recent gains and losses, and a page of its whole history. A ring gives a change of border.</li><li><b>Ask.</b> Type two names in the box on the left and the map draws the chain between them and explains each step, ending with what they have to do with the present.</li><li><b>Follow a thread.</b> Inside any account, &ldquo;Everything this led to&rdquo; lays out all the later events that grew from it.</li><li><b>Keys.</b> Space plays and pauses. Left and right arrows go to the previous or next invasion. Plus and minus change the speed. Escape closes the open box.</li></ul>" +
    "<h3>What Is on It So Far</h3><p>" + nE + " invasions with a full account, " + ERAS.length + " descriptions of the world at one moment, " + nP + " people, " + nT + " connected things (goods, diseases, faiths, languages, organisations, holidays, countries and places) and " + nL + " written links between them. From the border set: " + num(ST.length) + " states with " + num(RC.length) + " dated outlines, and " + num(MV.length) + " changes of land from one state to another. The written accounts still cover only a small share of those changes. Most wars inside Africa, Southeast Asia and the Americas before 1500, the wars among India's regional kingdoms, and many civil wars of the twentieth century have no account yet. A change of border with no account near it is often a change of dynasty or of name inside the same country, which the border set records as one state replacing another.</p>";
  $("#method").innerHTML = "<h2>Method and Sources</h2>" +
    "<h3>What Counts as an Invasion</h3><p>An armed or forced move by one people or state into land held by another, with the aim of ruling it, settling it or taking from it. The earliest entries (the spread of modern humans, of farmers, of steppe herders, of Bantu-speaking and Austronesian peoples) were slow movements of families, not armies. They are included because they decided who lived where before states existed. Two entries are marked as consequences, not invasions: the Black Death and the founding of the United Nations. They are included because the events on either side of them cannot be explained without them.</p>" +
    "<h3>How Each Account Is Written</h3><p>Every account has the same three parts: before, the invasion, after. The links under it are single sentences stating how one entry led to another. The search box and the &ldquo;everything this led to&rdquo; view are built only from stored links. Nothing is fetched from the internet to answer a question, and the search cannot find a connection that has not been written into the map or worked out from the border set.</p>" +
    "<h3>Sources and Their Limits</h3><ul><li><b>Text.</b> Written for this map from standard reference histories. Each account names a reference article that lists the books and papers behind it. Where historians give a range (deaths in a war, the size of a population) the range is given. The accounts have not yet been checked line by line against primary sources; any figure should be treated as provisional until that check is done.</li>" +
    "<li><b>Borders from 3400 BCE.</b> Cliopatria, the polity border set of the Seshat Global History Databank (Bennett and colleagues, 2025, Scientific Data, doi.org/10.1038/s41597-025-04516-9; github.com/Seshat-Global-History-Databank/cliopatria; CC BY 4.0). It gives each state's outline for each stretch of years in which it did not change, so the map can show any single year. Coordinates were rounded to a hundredth of a degree for this map. Its umbrella groupings (names in brackets in the source) are not drawn, because they sit on top of their own members. It records states only: peoples who lived without a state are not drawn, and empty space on the map does not mean empty land. Its authors note that each outline is one reading of the evidence and that dates of change are approximate, more so the further back.</li>" +
    "<li><b>Before 3400 BCE.</b> Five pictures of the world's peoples and cultures from the Historical Basemaps project (A. Ourednik and contributors, GPL-3.0). These are rough areas, not borders.</li>" +
    "<li><b>Land changing hands.</b> Worked out for this map, not taken from a source. Each new outline of a state was compared with the outlines of the year before. Where it covers ground that was drawn under another state, a change is recorded: the year, the two states, the place and the approximate area. Thin strips along a border (under about 6 km wide on average) and patches under 400 km&sup2; are left out as drawing differences between one outline and the next. A change says which state the land was drawn under. It does not say whether it was conquered, inherited, sold, united or renamed; for that, see the written account where there is one.</li>" +
    "<li><b>States in the search.</b> Every state in the border set can be searched and opened. A state is tied to a written account only when the account names it as one of its two sides, and to another state by the largest recorded change of land between them.</li>" +
    "<li><b>Routes.</b> Each route is a smooth curve through the places named in the account, in date order. It shows the order and direction of events, not the roads or sea lanes used.</li>" +
    "<li><b>Pictures.</b> Each picture is the lead image of the reference article, loaded from Wikipedia when a box is opened. Its credit and licence are on the linked page. A box with no picture means none was available.</li>" +
    "<li><b>Recent events.</b> The entries on Ukraine and Gaza describe wars that were unresolved in November 2026 and will need updating.</li></ul>" +
    "<h3>Basemaps</h3><p>The six basemaps are the same ones used on the other maps of this site. Colours of the territories, routes and dots change with the basemap so that they stay readable on it. Territories that the border set counts as parts of one larger power share a colour.</p>";
}

/* ---------- go ---------- */
function init() {
  addLayers(); paint(); vis(); buildTL(); buildKey(); buildTr(); buildInfo(); buildStat(); buildMore(); wireMap(); freeFlat(); ready = true;
  setYear(-70000, true); $("#tlScroll").scrollLeft = 0;
  const mini = (box, btn) => { btn.onclick = () => { box.classList.toggle("min"); btn.textContent = box.classList.contains("min") ? "+" : "−"; }; };
  mini($("#key"), $("#toggleKey")); mini($("#tr"), $("#toggleTr"));
  $("#detX").onclick = () => closeDet();
  const nav = (fn) => { navving = true; try { fn(); } finally { navving = false; } };
  $("#detBack").onclick = () => { if (NAV.i > 0) { NAV.i--; nav(NAV.st[NAV.i].fn); } else { const o = NAV.origin; NAV.st = []; NAV.i = -1; NAV.origin = null; if (o) { closeDet(true); o(); } else closeDet(); } };
  $("#detFwd").onclick = () => { if (NAV.i < NAV.st.length - 1) { NAV.i++; nav(NAV.st[NAV.i].fn); } };
  $("#worldBtn").onclick = () => { S.free = true; wholeWorld(map.getCenter().lng); };
  const full = (btn, box, x) => { $(btn).onclick = () => { $(box).classList.add("open"); $(box).scrollTop = 0; }; $(x).onclick = () => $(box).classList.remove("open"); };
  full("#aboutBtn", "#about", "#aboutX"); full("#methodBtn", "#method", "#methodX");
  const closeIntro = () => { $("#intro").classList.remove("on"); $("#veil").classList.remove("on"); };
  const foldTr = () => { if (!$("#tr").classList.contains("min")) $("#toggleTr").click(); };
  $("#goPlay").onclick = () => { closeIntro(); foldTr(); setMode("all", true); setTimeout(play, 500); };
  $("#goMajor").onclick = () => { closeIntro(); setProj("globe"); setMode("major", true); play(); };
  $("#goFree").onclick = () => { closeIntro(); foldTr(); setMode("all", true); goYear(1500); };
  addEventListener("keydown", (ev) => { if (ev.target.tagName === "INPUT" || ev.target.tagName === "SELECT") return; if ($("#intro").classList.contains("on")) return; if (ev.key === " ") { ev.preventDefault(); S.playing ? pause() : play(); } else if (ev.key === "ArrowRight") step(1); else if (ev.key === "ArrowLeft") step(-1); else if (ev.key === "+" || ev.key === "=") speedBy(1); else if (ev.key === "-" || ev.key === "_") speedBy(-1); else if (ev.key === "Escape") closeDet(); });
  addEventListener("resize", () => { if (A.ev && !A.done && !S.free) frameOn(A.ev.pts.map((w) => [w.lng, w.lat]), 400); });
  if (!wide()) { $("#key").classList.add("min"); $("#toggleKey").textContent = "+"; }
  $("#intro").classList.add("on"); $("#veil").classList.add("on");
  window.wi = { N, EV, ERAS, ENTS, ST, MV, OUT, INN, S, A, H, openNode, openConn, openThread, ask, play, pause, step, goYear, setMode, mentions, bfs, tree, startEvent, setYear, seekAll };
  setTimeout(() => wholeWorld(25), 150);
}
})();
