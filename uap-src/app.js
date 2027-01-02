"use strict";
const D = window.UAP, $ = (s) => document.querySelector(s), $$ = (s) => [...document.querySelectorAll(s)];
const esc = (s) => String(s == null ? "" : s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const nf = (n) => Number(n).toLocaleString("en"), NOW = new Date().getFullYear(), START = D.start;
const FAM = { gov: "gov", old: "gov", sec: "gov", mil: "gov", vol: "civ", sci: "civ", biz: "biz", per: "biz" };
const COL = { gov: "#a9c9e6", civ: "#e3c98f", biz: "#dba3b4" };
/* One small drawn mark for each family: square for government, circle for volunteers and science, diamond for companies and people.
   Solid is running, outline is closed, outline with a centre was secret. The same drawing serves the map and the lists. */
const MARK = { gov: "M4.6 4.6h6.8v6.8h-6.8z", civ: "M8 4.1a3.9 3.9 0 1 0 0 7.8a3.9 3.9 0 1 0 0-7.8z", biz: "M8 3.1l4.9 4.9l-4.9 4.9l-4.9-4.9z" }, CORE = { gov: "M7 7h2v2h-2z" };
// Several colours share one mark as stripes from left to right, in the order of the measures. SPAN is where the stripes start and end.
let GN = 0; const SPAN = { gov: [4.6, 11.4], civ: [4.1, 11.9], biz: [3.1, 12.9] }, stops = (a) => a.flatMap((c, i) => [[i / a.length, c], [(i + 1) / a.length, c]]);
const mark = (f, s, c) => { const a = [].concat(c || COL[f]), id = "gr" + ++GN, k = a.length > 1 ? "url(#" + id + ")" : a[0];
  return '<svg class="sw" viewBox="0 0 16 16" aria-hidden="true">' + (a.length > 1 ? '<defs><linearGradient id="' + id + '" gradientUnits="userSpaceOnUse" x1="' + SPAN[f][0] + '" y1="0" x2="' + SPAN[f][1] + '" y2="0">' + stops(a).map((q) => '<stop offset="' + q[0] + '" stop-color="' + q[1] + '"/>').join("") + "</linearGradient></defs>" : "") + '<path d="' + MARK[f] + '" fill="' + (s === "open" ? k : "none") + '" stroke="' + k + '" stroke-width="1.1"/>' + (s === "hidden" ? '<path d="' + CORE.gov + '" fill="' + k + '"/>' : "") + "</svg>"; };
const KN = Object.fromEntries(D.kinds.map((k) => [k[0], k[1]])), KN1 = { gov: "Official UFO office", old: "Closed government programme", sec: "Hidden programme, documented", mil: "Military, intelligence or lawmaker", vol: "Volunteer or civilian group", sci: "Science or policy group", biz: "Company, media or tourism", per: "Person" }, RN = Object.fromEntries(D.roles.map((r) => [r[0], r[1]]));
const LN = Object.fromEntries(D.levels.map((l) => [l[0], l[1]])), E = D.e, BY = Object.fromEntries(E.map((x) => [x.k, x]));
const shape = (x) => x.t === "sec" ? "hidden" : x.t === "old" || x.z || x.u ? "closed" : "open";
const age = (x) => x.a == null || x.u ? null : (x.z == null ? NOW : x.z) - x.a;
const yrs = (n) => n < 1 ? "under 1 year" : n + (n === 1 ? " year" : " years");
const span = (x) => x.a == null ? (x.z ? "Ended " + x.z : "Dates not found") : x.u ? "From " + x.a + ", end not found" : x.a + (x.z == null ? " to now" : x.z === x.a ? "" : " to " + x.z);
/* What is switched on. types, cols and sizes can hold several. hide holds colours as "measure:band". kc and ks leave out entries without a figure. */
const START_S = () => ({ off: {}, role: null, all: true, ufo: "home", now: true, subs: new Set(), tie: false, cols: [], hide: new Set(), kc: false, sizes: [], ks: false, lv: null, sel: null }), S = START_S();
/* Colour the markers by. Each choice has bands from low to high, and grey always means that nothing is known. */
const RAMP = ["#7d5a3c", "#a8763f", "#d09a4c", "#eec377", "#fff3d0"], GREY = "#7d848d", band = (v, s) => v == null ? -1 : s.filter((b) => v >= b).length;
const ROLE4 = ["false", "block", "gain", "promo"], LV4 = ["loc", "sub", "nat", "int"], R4 = RAMP.slice(1);
const COLS = {
  role: { l: "Part played", of: (x) => ROLE4.findIndex((r) => x.role.includes(r)), b: ROLE4.map((r, i) => [RN[r], ["#d9482f", "#3987e5", "#bd8f0a", "#3fa98c"][i]]), un: "None of these", all: true },
  lv: { l: "Reach", of: (x) => LV4.indexOf(x.lv), b: [["Local", R4[0]], ["State or regional", R4[1]], ["National", R4[2]], ["International", R4[3]]] },
  age: { l: "Age", of: (x) => x.t === "per" ? -1 : band(age(x), [5, 15, 30, 50]), b: ["Under 5 years", "5 to 14", "15 to 29", "30 to 49", "50 or more"].map((t, i) => [t, RAMP[i]]), un: "Not known, or a person" },
  ppl: { l: "Number of people", of: (x) => band(x.ppl || null, [10, 50, 250, 1000]), b: ["Under 10", "10 to 49", "50 to 249", "250 to 999", "1,000 or more"].map((t, i) => [t, RAMP[i]]), un: "No figure found" },
  files: { l: "Released files", of: (x) => x.files.length ? 1 : x.t === "per" ? -1 : 0, b: [["No page found", R4[0]], ["Page found", R4[3]]], un: "A person" },
  sz: { l: "Size score", of: (x) => band(x.sz, [6, 9, 12]), b: ["3 to 5", "6 to 8", "9 to 11", "12 to 15"].map((t, i) => [t, R4[i]]), un: "Size not known" },
  inf: { l: "Influence score", of: (x) => band(x.inf[0], [5, 7, 9]), b: ["3 or 4", "5 or 6", "7 or 8", "9 to 15"].map((t, i) => [t, R4[i]]) } };
/* With several measures on, each has its own hue, so that two scales from dark to light are not mixed up. */
const HUES = [RAMP, ["#2f5787", "#3f78b5", "#62a0dc", "#9fcbf2", "#e6f2ff"], ["#2f6644", "#458c5c", "#6ab67d", "#a4dbad", "#e4f8e4"]], hue = (c, k) => { const i = RAMP.indexOf(c), j = S.cols.indexOf(k); return i < 0 || j < 1 ? c : HUES[j][i]; };
const colour1 = (x, k) => { const i = COLS[k].of(x); return i < 0 ? GREY : hue(COLS[k].b[i][1], k); }, tint = (x) => S.cols.length ? S.cols.map((k) => colour1(x, k)) : [COL[FAM[x.t]]];
/* Size the markers by. The radius in pixels for a figure, and how the figure reads. */
const dollars = (v) => v >= 1e6 ? "$" + (v / 1e6).toFixed(1).replace(/\.0$/, "") + " million" : "$" + nf(v);
const SIZES = { ppl: { l: "People", v: (x) => x.ppl, r: (v) => 3.6 + 3.8 * Math.log10(v + 1), s: (v) => nf(v) + (v === 1 ? " person" : " people") }, cash: { l: "Yearly money", v: (x) => x.cash, r: (v) => 4 + 3.6 * (Math.log10(v) - 4), s: (v) => dollars(v) + " a year" },
  age: { l: "Age", v: (x) => x.t === "per" ? null : age(x), r: (v) => 3.4 + .13 * Math.min(v, 95), s: (v) => yrs(v) }, sz: { l: "Size score", v: (x) => x.sz, r: (v) => 1.6 + .85 * v, s: (v) => "Size score " + v }, inf: { l: "Influence score", v: (x) => x.inf[0], r: (v) => 1.2 + .9 * v, s: (v) => "Influence score " + v } };
const figs = (x) => S.sizes.filter((k) => SIZES[k].v(x) != null), sized = (x) => figs(x).length > 0;
const say1 = (x, k) => k === "cash" && x.ct || SIZES[k].s(SIZES[k].v(x)), folk = (x) => figs(x).map((k) => say1(x, k)).join(", ");
const sw = (t) => mark(FAM[t], shape({ t: t }), S.cols.length ? "#aeb6bf" : null);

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
  if (S.sizes.length) a.sort((x, y) => rad(y) - rad(x)); const px = (x) => sized(x) ? rad(x) * (z < 3 ? .8 : z < 6 ? .95 : 1.15) : 6.5;
  a.forEach((x) => { if (had.has(x.k)) return; had.add(x.k); const p = pxy(x), g = G.find((q) => Math.hypot(q.p[0] - p[0], q.p[1] - p[1]) * w < Math.max(13, px(q.a[0]) + px(x))); if (g) g.a.push(x); else G.push({ p: p, a: [x] }); }); return G; }
const blank = (x, k) => !COLS[k].all && COLS[k].of(x) < 0;
const kept = (x) => (S.role ? x.role.includes(S.role) : !S.off[x.t]) && (!S.lv || x.lv === S.lv) && !(S.kc && S.cols.some((k) => blank(x, k))) && !(S.ks && figs(x).length < S.sizes.length);
const shown = (x) => kept(x) && !S.cols.some((k) => S.hide.has(k + ":" + COLS[k].of(x)));
const rad = (x) => { if (!S.sizes.length) return 5.5; const a = figs(x); return a.length ? a.reduce((n, k) => n + SIZES[k].r(SIZES[k].v(x)), 0) / a.length : 2.8; };   // several measures are averaged
function feats() { return FC(groups(map.getZoom()).map((g) => { const x = g.a[0], n = g.a.length; const sz = sized(x);
  return pt(x.lng, x.lat, { ks: g.a.map((q) => q.k).join(), n: sz ? x.n + "\n" + folk(x) + (n > 1 && map.getZoom() > 4 ? "\n" + (n - 1) + " more here" : "") : S.sizes.length && map.getZoom() < 9 ? "" : n > 1 ? x.city : x.n, m: n > 1 && !S.sizes.length ? String(n) : "", i: icon(x), z: rad(x) / 5.5, p: sz ? -rad(x) : 0, sel: g.a.some((q) => q.k === S.sel) ? 1 : 0 }); })); }
// The marker picture for an entry, drawn the first time a colour is needed.
function icon(x) { const f = FAM[x.t], q = shape(x), t = tint(x), id = f + "-" + q + "-" + t.join("-"); if (map.hasImage(id)) return id; const v = document.createElement("canvas"), k = 4; v.width = v.height = 16 * k; const g = v.getContext("2d"), m = new Path2D(MARK[f]); g.scale(k, k); g.lineJoin = "miter"; const c = g.createLinearGradient(SPAN[f][0], 0, SPAN[f][1], 0); stops(t).forEach((s) => c.addColorStop(s[0], s[1]));
  g.strokeStyle = "rgba(4,7,11,.9)"; g.lineWidth = 2.9; g.stroke(m); g.fillStyle = q === "open" ? c : "rgba(4,7,11,.88)"; g.fill(m); g.strokeStyle = c; g.lineWidth = 1.1; g.stroke(m); if (q === "hidden") { g.fillStyle = c; g.fill(new Path2D(CORE.gov)); }
  map.addImage(id, g.getImageData(0, 0, v.width, v.height), { pixelRatio: k }); return id; }
const BM = CulpritsBasemaps.create("map", { initial: "atlas", projection: "globe", plate: window.PLATE_IMG, center: [-62, 30], zoom: innerWidth > 820 ? 2 : .7, onApply: (k) => { P = PAL[k] || PAL.night; names(); if (ready) paint(); }, onReady: init });
map = window.uapMap = BM.maplibre;
map.addControl(new maplibregl.NavigationControl({ showCompass: false }), "bottom-right");
// A third button under the two zoom buttons shows the whole world again.
const WORLD = () => $("#flat")?.checked ? { center: [0, 25], zoom: Math.max(0, Math.log2(innerWidth / 512)) } : { center: [map.getCenter().lng, 20], zoom: Math.log2(Math.min(innerWidth, innerHeight) * .8 * Math.PI / 512) };
{ const b = document.createElement("button"); b.type = "button"; b.id = "world"; b.title = "Whole world"; b.setAttribute("aria-label", "Show the whole world");
  b.innerHTML = '<svg viewBox="0 0 29 29" width="29" height="29" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><circle cx="14.5" cy="14.5" r="7"/><ellipse cx="14.5" cy="14.5" rx="3" ry="7"/><path d="M7.5 14.5h14"/></svg>'; b.onclick = () => map.flyTo({ ...WORLD(), pitch: 0, bearing: 0, duration: 1100 }); $(".maplibregl-ctrl-bottom-right .maplibregl-ctrl-group").append(b); }
const Z = (a, b, c, d) => ["interpolate", ["linear"], ["zoom"], 0, a, 3, b, 6, c, 10, d];
/* Place names. The basemap shows its own names each time it is chosen, so they are hidden again here when they are switched off. */
let NAMES_ON = true, HID = new Set(); const isName = (l) => l.id === "labels" || (l.source === "osm" && (l.type === "symbol" || /^outline-places/.test(l.id)));
function names() { if (!map || !map.getStyle()) return; const a = map.getStyle().layers.filter(isName), on = (l) => (l.layout || {}).visibility !== "none";
  if (!NAMES_ON) a.filter(on).forEach((l) => { HID.add(l.id); map.setLayoutProperty(l.id, "visibility", "none"); }); }
function setNames(v) { NAMES_ON = v; if (v) { const keep = [...HID].filter((id) => /^outline-places/.test(id)); HID = new Set(); keep.forEach((id) => map.setLayoutProperty(id, "visibility", "visible")); BM.set(BM.current()); } else names(); }
/* A circle of so many kilometres around a point. */
function disk(la, lo, km) { const o = []; for (let i = 0; i <= 48; i++) { const a = i / 24 * Math.PI, y = la + km / 111.2 * Math.cos(a); o.push([lo + km / 111.2 / Math.max(.15, Math.cos(la * Math.PI / 180)) * Math.sin(a), Math.max(-89, Math.min(89, y))]); } return o; }
/* Connections between entries, drawn along the shortest way round the globe. */
const AQ = "#22c3b0", VI = "#b48cff", TIES = D.ties, TIED = {}; TIES.forEach((t, i) => { [t[0], t[1]].forEach((k) => (TIED[k] = TIED[k] || []).push(i)); });
function arc(a, b) { const r = Math.PI / 180, v = (p) => [Math.cos(p[1] * r) * Math.cos(p[0] * r), Math.cos(p[1] * r) * Math.sin(p[0] * r), Math.sin(p[1] * r)], p = v(a), q = v(b), w = Math.acos(Math.max(-1, Math.min(1, p[0] * q[0] + p[1] * q[1] + p[2] * q[2]))); if (w < 1e-6) return [a, b]; const n = Math.max(2, Math.ceil(w * 30)), o = []; let last = a[0];
  for (let i = 0; i <= n; i++) { const s = Math.sin((1 - i / n) * w) / Math.sin(w), t = Math.sin(i / n * w) / Math.sin(w), c = [0, 1, 2].map((j) => s * p[j] + t * q[j]); let x = Math.atan2(c[1], c[0]) / r; while (x - last > 180) x -= 360; while (x - last < -180) x += 360; last = x; o.push([x, Math.asin(Math.max(-1, Math.min(1, c[2]))) / r]); } return o; }
const ties = () => FC(TIES.map((t, i) => [t, i]).filter(([t]) => (S.tie && shown(BY[t[0]]) && shown(BY[t[1]])) || t[0] === S.sel || t[1] === S.sel).map(([t, i]) => ({ type: "Feature", properties: { i: i, s: t[0] === S.sel || t[1] === S.sel ? 1 : 0 }, geometry: { type: "LineString", coordinates: arc(POS[t[0]], POS[t[1]]) } })));
/* The reports of one type, read when it is first asked for. Each type keeps its own colour and its own layer. */
const TN2 = Object.fromEntries(D.types.map((t) => [t[0], t])), TF = {}, TC = { light: "#f2e04b", disc: VI, orb: "#5aa2ff", cigar: "#ff9a3c", tri: "#7bd65a", fire: "#ff5fa8", other: "#ffcf9e", radar: "#c3f53c", ce1: "#a6f2cf", ce2: "#e07be8", ce3: "#ffc2d4", taken: "#25e0ff", uso: AQ };
/* With nothing picked under it, the first row shows every report. Picking kinds of sighting shows those and nothing else. */
const lay = (k) => k === "all" ? S.all && !S.subs.size : S.subs.size ? S.subs.has(k) : S.all && (k === "pre" || k === "uso");
/* The accounts from before 1900, the underwater cases and the government-file cases belong to types as well. Each row ends with its types. */
const ROWS = { pre: D.pre, uso: D.uso.at, war: D.war.at }, seen1 = (k, i) => lay(k === "war" ? "all" : k) || ROWS[k][i].at(-1).split(" ").some((t) => S.subs.has(t)), seen3 = (k) => lay(k === "war" ? "all" : k) ? null : ["in", ["get", "i"], ["literal", ROWS[k].map((r, i) => i).filter((i) => seen1(k, i))]];
const need = (k, i) => { if (i != null && seen1(k === "all" ? "war" : k, i)) return; if (lay(k)) return; if (k === "all") { S.all = true; S.subs.clear(); } else S.subs.add(k); panel(); if (ready) paint(); };
const typeOn = (k) => S.subs.has(k), tid = (k) => "typ-" + k, isT = (f) => f.layer.id.slice(0, 4) === "typ-", BYN = D.types.filter((t) => t[8]).sort((a, b) => b[8] - a[8]).map((t) => t[0]);
async function typed(k) { if (TF[k]) return; const r = await fetch("uap-types/" + k + ".json.gz"); if (!r.ok) throw new Error(r.status); const q = new Uint8Array(await r.arrayBuffer()), a = JSON.parse(q[0] === 31 ? await new Response(new Blob([q]).stream().pipeThrough(new DecompressionStream("gzip"))).text() : new TextDecoder().decode(q)); if (TF[k]) return; TF[k] = a;
  map.addSource(tid(k), { type: "geojson", data: FC(a.map((p) => pt(p[1], p[0], { ids: p[2], n: p[2].split(",").length }))) });
  map.addLayer({ id: tid(k), type: "circle", source: tid(k), paint: { "circle-color": TC[k], "circle-stroke-color": "#0a0e14" } }); paint(); }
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
  map.addLayer({ id: "war", type: "circle", source: "war", paint: { "circle-radius": Z(1.1, 1.6, 2.8, 4.4), "circle-color": P[0], "circle-stroke-color": P[2], "circle-stroke-width": .6 } });
  /* Objects in the water. An area is drawn where only a sea or a stretch of coast is named, and its centre is a ring. */
  const U = D.uso.at.map((r, i) => [r, i]).filter((q) => q[0][3] != null);
  map.addSource("usoa", { type: "geojson", data: FC(U.filter((q) => q[0][5] > 0).map(([r, i]) => ({ type: "Feature", properties: { i: i }, geometry: { type: "Polygon", coordinates: [disk(r[3], r[4], r[5])] } }))) });
  map.addLayer({ id: "uso-a", type: "fill", source: "usoa", paint: { "fill-color": AQ, "fill-opacity": .09 } }); map.addLayer({ id: "uso-l", type: "line", source: "usoa", paint: { "line-color": AQ, "line-opacity": .45, "line-width": .7 } });
  map.addSource("uso", { type: "geojson", data: FC(U.map(([r, i]) => pt(r[4], r[3], { i: i, r: r[5] > 0 ? 1 : 0 }))) });
  map.addLayer({ id: "uso", type: "circle", source: "uso", paint: { "circle-radius": Z(1.9, 2.6, 3.8, 5.2), "circle-color": AQ, "circle-opacity": ["case", ["==", ["get", "r"], 1], 0, 1], "circle-stroke-color": ["case", ["==", ["get", "r"], 1], AQ, "#0a0e14"], "circle-stroke-width": ["case", ["==", ["get", "r"], 1], 1.1, .8] } });
  map.addSource("tie", { type: "geojson", data: FC([]) }); map.addLayer({ id: "tie", type: "line", source: "tie", layout: { "line-cap": "round" }, paint: { "line-color": ["case", ["==", ["get", "s"], 1], "#fff", "#c9d3de"], "line-opacity": ["case", ["==", ["get", "s"], 1], .85, .34], "line-width": ["case", ["==", ["get", "s"], 1], 1.3, .8] } });
  map.addSource("e", { type: "geojson", data: feats() });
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
function paint() { const R0 = isRate() ? "#ffffff" : P[0];        // white dots, small and faint from afar, so that the coloured areas show through
  const lg = ["log10", UFN], rt = isRate(), size = rt ? Z(["+", .35, ["*", .25, lg]], ["+", .5, ["*", .4, lg]], ["+", 1.2, ["*", 1, lg]], ["+", 2.6, ["*", 1.7, lg]]) : Z(["+", .9, ["*", .55, lg]], ["+", 1.1, ["*", .8, lg]], ["+", 1.6, ["*", 1.2, lg]], ["+", 2.8, ["*", 1.8, lg]]), seen = (f) => rt ? Z(.3, .32, f(.6), f(.8)) : Z(.75, .62, f(.68), f(.8));
  UFO.forEach((u) => { if (map.getLayer(u[0])) { map.setPaintProperty(u[0], "circle-radius", size); map.setPaintProperty(u[0], "circle-opacity", seen(UNS)); } }); if (map.getLayer("town")) { map.setPaintProperty("town", "circle-radius", size); map.setPaintProperty("town", "circle-opacity", seen((v) => v)); }
  if (map.getLayer("town")) { map.setPaintProperty("town", "circle-color", R0); map.setLayoutProperty("town", "visibility", lay("all") ? "visible" : "none"); }
  UFO.forEach((u) => { if (map.getLayer(u[0])) { map.setPaintProperty(u[0], "circle-color", R0); map.setPaintProperty(u[0], "circle-stroke-color", R0); map.setLayoutProperty(u[0], "visibility", lay("all") ? "visible" : "none"); } });
  map.setPaintProperty("pre", "circle-color", P[1]); map.setPaintProperty("pre", "circle-stroke-color", P[2]); [["pre", "pre"], ["war", "war"], ["uso", "uso"], ["uso", "uso-a"], ["uso", "uso-l"]].forEach((q) => map.setFilter(q[1], seen3(q[0])));
  map.setPaintProperty("war", "circle-color", R0); map.setPaintProperty("war", "circle-stroke-color", P[2]);
  rates();
  ["now", "now-line"].forEach((id) => { map.setLayoutProperty(id, "visibility", S.now ? "visible" : "none"); map.moveLayer(id); });
  map.setPaintProperty("now", "fill-opacity", isRate() ? 0 : .34);
  [...UFO.map((u) => u[0]), "town"].forEach((id) => { if (map.getLayer(id)) map.moveLayer(id); });
  BYN.forEach((k) => { if (map.getLayer(tid(k))) { const b = TF[k].length < 12e3 ? 1.5 : 1.1;   // rarer types get slightly larger dots, and over the coloured areas all are small from afar
    map.setLayoutProperty(tid(k), "visibility", S.subs.has(k) ? "visible" : "none"); map.setPaintProperty(tid(k), "circle-radius", rt ? Z(["+", b - .35, ["*", .3, lg]], ["+", b - .1, ["*", .55, lg]], ["+", b + .5, ["*", 1.1, lg]], ["+", 3, ["*", 1.8, lg]]) : Z(["+", b, ["*", .6, lg]], ["+", b + .4, ["*", .9, lg]], ["+", b + 1, ["*", 1.3, lg]], ["+", 3.2, ["*", 1.9, lg]]));
    map.setPaintProperty(tid(k), "circle-opacity", rt ? Z(.75, .85, .9, .92) : Z(.9, .85, .88, .92)); map.setPaintProperty(tid(k), "circle-stroke-width", rt ? Z(0, 0, .4, .7) : Z(.3, .4, .5, .7)); } });
  ["uso-a", "uso-l", ...BYN.map(tid).filter((id) => map.getLayer(id)), "pre", "war", "uso", "tie", "e-hit", "e-sel", "e-mark", "e-lab", "e-num"].forEach((id) => map.moveLayer(id)); draw();
}
/* Sightings against people or ships. Six corners and four numbers for each hexagon, packed by build.py. */
const RC = ["#2f6fb0", "#5f8cb4", "#8b929b", "#c79a5a", "#e08a3c", "#f2643d"], RB = [.1, .5, 2, 5, 15]; const RH = [.33, .67, 1.5, 2.5, 4]; let Q = null, QP = null;
/* R holds what is being compared: the reports in and around each hexagon, and how many its people or ships would normally mean. T is the count of each mix of kinds. */
let R = null, T = null, RNOTE = "";
const isRate = () => S.ufo === "pop" || S.ufo === "tech" || S.ufo === "home", home = (i) => (R.o[i] + 3) / (R.h[i] + 3);
const rate = (i, tech) => (R.o[i] + 1) / ((Q.k[i] ? R.s : tech ? R.c : R.p)[i] + 1);
function loadRates() { return QP || (QP = (async () => { const un = (b, t) => new t(Uint8Array.from(atob(b), (c) => c.charCodeAt(0)).buffer), j = await unpack(window.RATES), t = j.by;
  Q = { ...j, k: un(j.k, Uint8Array), o: un(j.o, Int32Array), p: un(j.p, Int32Array), c: un(j.c, Int32Array), s: un(j.s, Float32Array), h: un(j.h, Float32Array) }; const xy = un(j.xy, Int16Array);
  T = { ...t, nb: un(t.nb, Uint16Array), main: un(t.main, Uint8Array), pc: un(t.pc, Uint16Array), pm: un(t.pm, Uint16Array), pn: un(t.pn, Int32Array), hi: un(t.hi, Uint16Array), hk: un(t.hk, Uint8Array), hv: un(t.hv, Float32Array), tk: un(t.tk, Uint8Array), tm: un(t.tm, Uint16Array), tn: un(t.tn, Int32Array) };
  T.xy = [...Q.k].map((k, i) => { const c = []; for (let v = 0; v < 6; v++) c.push([xy[i * 12 + v * 2 + 1] / 90, xy[i * 12 + v * 2] / 180]); c.push(c[0]); return [c]; });
  map.addSource("rate", { type: "geojson", data: FC([]) }); map.addLayer({ id: "rate", type: "fill", source: "rate", paint: { "fill-opacity": .78, "fill-antialias": false } }); })()); }
/* Counts only the kinds of report picked, or all of them when none is. The people and ships stay the same, and the average is that of the same kinds. */
function tally(key) { const N = Q.k.length, p = [...Q.p].map((v) => v * Q.perM[0] / 1e6), c = [...Q.c].map((v) => v * Q.perM[1] / 1e6), ok = new Uint8Array(N).fill(1);
  if (key === "") R = { o: Q.o, h: Q.h, p: p, c: c, s: Q.s, ok: ok }; else {
    const want = key.split(" ").reduce((b, k) => b | 1 << T.bits.indexOf(k), 0), on = T.mix.map((m) => (m & want) !== 0), add = (a) => a.reduce((n, v, i) => n + (on[i] ? v : 0), 0), land = add(T.land), sea = add(T.sea), raw = new Float32Array(65536), all = new Float32Array(256), o = new Float32Array(N), h = new Float32Array(N);
    T.pc.forEach((i, n) => { if (on[T.pm[n]]) raw[i] += T.pn[n] / 10; }); T.tk.forEach((k, n) => { if (on[T.tm[n]]) all[k] += T.tn[n] / 10; });
    for (let i = 0; i < N; i++) { o[i] = raw[i]; for (let v = 0; v < 6; v++) { const j = T.nb[i * 6 + v]; if (j !== 65535) o[i] += raw[j]; } }
    T.hi.forEach((i, n) => { h[i] += T.hv[n] * all[T.hk[n]]; });
    const gl = land / Q.land, gs = sea / Q.sea; R = { o: o, p: p.map((v) => v * gl), c: c.map((v) => v * gl), s: Q.s.map((v) => v * gs), ok: ok, h: h.map((v, i) => Q.h[i] < 0 || T.main[i] === 255 || all[T.main[i]] < 50 || v + o[i] < 3 ? -1 : v) };
    for (let i = 0; i < N; i++) ok[i] = Q.k[i] ? sea >= 20 && o[i] + R.s[i] >= 1.5 : land >= 50 && o[i] + R.p[i] >= 3; }
  R.key = key; map.getSource("rate").setData(FC(T.xy.map((c, i) => ({ type: "Feature", properties: { i: i, a: R.ok[i] ? rate(i, false) : -1, b: R.ok[i] ? rate(i, true) : -1, c: Q.k[i] || R.h[i] < 0 ? -1 : home(i) }, geometry: { type: "Polygon", coordinates: c } })))); }
function rates() { const on = isRate(); if (on && !Q) { loadRates().then(paint).catch((e) => console.warn("rates unavailable", e)); return; } if (!Q) return;
  const a = [...S.subs].sort(), show = on, key = a.join(" "), h = S.ufo === "home"; RNOTE = "";
  if (show) { if (!R || R.key !== key) tally(key); if (!T.xy.some((c, i) => h ? !Q.k[i] && R.h[i] >= 0 : R.ok[i])) RNOTE = "There are too few of these reports to compare areas" + (h ? " within a country." : "."); }
  if (show && lay("pre") && !RNOTE) RNOTE = "Accounts from before 1900 are compared with today's population too, because that is the only figure used.";
  const n = $("#rn"); if (n) n.textContent = RNOTE;
  map.setLayoutProperty("rate", "visibility", show ? "visible" : "none"); if (show) { const f = h ? "c" : S.ufo === "tech" ? "b" : "a"; map.setFilter("rate", [">=", ["get", f], 0]); map.setPaintProperty("rate", "fill-color", ["step", ["get", f], RC[0], ...(h ? RH : RB).flatMap((b, i) => [b, RC[i + 1]])]); map.setPaintProperty("rate", "fill-opacity", S.subs.size ? .6 : .78); map.moveLayer("rate"); } }
const draw = () => { if (ready) { map.setLayerZoomRange("e-lab", S.sizes.includes("ppl") || S.sizes.includes("cash") ? 0 : S.sizes.length ? 3.5 : 5, 24); map.getSource("e").setData(feats()); map.getSource("tie").setData(ties()); } };

/* ---------- hover and click ---------- */
const tip = $("#tip");
function showTip(h, x, y) { tip.innerHTML = h; tip.style.display = "block"; const r = tip.getBoundingClientRect(); tip.style.left = Math.min(x + 14, innerWidth - r.width - 8) + "px"; tip.style.top = Math.min(y + 14, innerHeight - r.height - 8) + "px"; }
const hideTip = () => { tip.style.display = "none"; };
const LAY = () => ["e-hit", "war", "pre", "uso", ...BYN.map(tid), "tie", "uso-a", "rate", "town", ...UFO.map((u) => u[0]), "now"].filter((l) => map.getLayer(l));
const pick = (p) => map.queryRenderedFeatures([[p.x - 3, p.y - 3], [p.x + 3, p.y + 3]], { layers: LAY() });
const yearOf = (y) => y < 0 ? "about " + nf(-y) + " BCE" : "year " + y;
const big = (n) => n >= 1e6 ? (n / 1e6).toFixed(1) + " million" : nf(Number(Number(n).toPrecision(2)));
const mult = (v) => v >= 10 ? Math.round(v) : v >= 1 ? v.toFixed(1) : v.toFixed(2);
// how an area compares, in words: "3.2 times as many", "40 per cent more", "70 per cent fewer"
const cmp = (v, of) => v >= 1.95 ? mult(v) + " times as many reports as " + of : v > 1.05 ? Math.round((v - 1) * 100) + " per cent more reports than " + of : v >= .95 ? "About as many reports as " + of : Math.max(1, Math.round((1 - v) * 100)) + " per cent fewer reports than " + of;
function rateTip(i) { const few = (v) => v < 1 ? "fewer than one" : v < 10 ? "about " + Math.round(v) : "about " + nf(Math.round(v)), n0 = Math.round(R.o[i]), got = (n0 ? nf(n0) : "No") + (n0 === 1 ? " report" : " reports") + (S.subs.size ? " of the kinds picked" : "") + " here and in the areas around it";
  if (S.ufo === "home") return "<b>" + cmp(home(i), "is normal for this country") + '</b><br><span class="mute">' + got + ". The number of people living there would normally mean " + few(R.h[i]) + ".</span>";
  const t = S.ufo === "tech", sea = Q.k[i];
  return "<b>" + cmp(rate(i, t), sea ? "the average for all seas" : "the world average") + '</b><br><span class="mute">' + got + ". " + (sea ? (R.s[i] < .05 ? "Almost no ships pass through." : "The number of ships that pass would normally mean " + few(R.s[i]) + ".") : big(t ? Q.c[i] : Q.p[i]) + " people" + (t ? " who are online or have a phone" : "") + " live there.") + "</span>"; }
const isU = (f) => f.layer.id === "town" || isT(f) || UFO.some((u) => u[0] === f.layer.id);
const bandOf = (x) => S.cols.map((k) => { const c = COLS[k], i = c.of(x); return "<br>" + c.l + ": " + (i < 0 ? c.un : c.b[i][0]).toLowerCase(); }).join("");
const warAt = (f) => uniq(f.filter((x) => x.layer.id === "war").map((x) => x.properties.i)).sort((a, b) => a - b);
/* Under the pointer: a dot first, and an area only where there is no dot. The smallest area comes first. */
const WET = { i: "Went into the water", o: "Came out of the water", b: "Went in and came out", u: "Seen in or under the water" };
const usoAt = (f) => { const d = uniq(f.filter((x) => x.layer.id === "uso").map((x) => x.properties.i)); return d.length ? d : f.some(isU) ? [] : uniq(f.filter((x) => x.layer.id === "uso-a").map((x) => x.properties.i)).sort((a, b) => D.uso.at[a][5] - D.uso.at[b][5]); };
const MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
const said = (d) => { const m = /^(\d{3,4})-(\d\d)(?:-(\d\d))?$/.exec(d); return !d ? "Date not recorded" : m ? (m[3] ? +m[3] + " " : "") + MON[m[2] - 1] + " " + m[1] : d; };
const UNK = new Set(), uniq = (a) => [...new Set(a)];
function sum(fs) { let n = 0; const ids = [], seen = new Set(), only = fs.filter(isT); UNK.clear(); (only.length ? only : fs.filter(isU)).forEach((f) => { const p = f.properties, k = p.y + "|" + (p.ids || f.geometry.coordinates.map((c) => c.toFixed(2)).join()); if (seen.has(k)) return; seen.add(k); n += +p.n || 1; if (p.ids) { const a = String(p.ids).split(",").filter(Boolean); ids.push(...a); if (p.unsure) a.forEach((i) => UNK.add(i)); } }); const u = uniq(ids); return { n: only.length ? u.length : n, ids: u }; }
map.on("mousemove", (e) => { if (!ready) return; const f = pick(e.point); map.getCanvas().style.cursor = f.length ? "pointer" : ""; if (!f.length) return hideTip();
  const g = f.filter((x) => x.layer.id === "e-hit"), p = f.filter((x) => x.layer.id === "pre"), w = warAt(f); let h;
  if (g.length) { const ks = uniq(g.flatMap((x) => x.properties.ks.split(","))); const who = (k, i) => sized(BY[k]) ? (i ? "" : "<b>") + esc(BY[k].n) + ", " + folk(BY[k]) + (i ? "" : "</b>") : esc(BY[k].n); h = ks.slice(0, 5).map(who).join("<br>") + (ks.length > 5 ? '<br><span class="mute">and ' + (ks.length - 5) + " more</span>" : "") + '<br><span class="mute">' + (w.length ? w.length + (w.length > 1 ? " cases" : " case") + " in the 2026 government files<br>" : "") + (sized(BY[ks[0]]) && ks.length > 1 ? "The size shown is for the first name<br>" : S.sizes.length && !ks.some((k) => sized(BY[k])) ? "No figure was found for the size<br>" : "") + (ks.length + w.length > 1 ? "Click to choose" : esc(KN[BY[ks[0]].t]) + bandOf(BY[ks[0]]) + " · " + span(BY[ks[0]]) + ({ c: "<br>Only the city is known", n: "<br>Only the country is known" }[BY[ks[0]].at] || "")) + "</span>"; }
  else if (w.length) { const q = D.war.at[w[0]]; h = esc(q[3]) + "<br>" + esc(q[2]) + '<br><span class="mute">' + (w.length > 1 ? "and " + (w.length - 1) + " more here. Click to choose" : "Sighting with released government files") + "</span>"; }
  else if (p.length) { const q = D.pre[p[0].properties.i]; h = esc(q[3]) + '<br><span class="mute">Account from ' + yearOf(q[2]) + "</span>"; }
  else if (usoAt(f).length) { const u = usoAt(f), r = D.uso.at[u[0]]; h = esc(r[2]) + "<br>" + esc(said(r[0])) + '<br><span class="mute">' + WET[r[6]] + (r[5] ? "<br>Somewhere inside this circle" : "") + (u.length > 1 ? "<br>and " + (u.length - 1) + " more here" : "") + "</span>"; }
  else if (f.some(isT)) { const u = sum(f), a = uniq(f.filter(isT).map((x) => x.layer.id.slice(4))); h = nf(u.n) + (u.n === 1 ? " report" : " reports") + a.map((k) => '<br><span class="sw dot" style="--c:' + TC[k] + '"></span> ' + esc(TN2[k][1]) + (a.length > 1 ? ", " + nf(sum(f.filter((x) => x.layer.id === tid(k))).n) : "")).join("") + '<br><span class="mute">Click to read</span>'; }
  else if (f.some((x) => x.layer.id === "tie")) h = esc(TIES[f.find((x) => x.layer.id === "tie").properties.i][3]);
  else if (f.some((x) => x.layer.id === "rate")) h = (f.some(isU) ? (() => { const u = sum(f); return "<b>" + nf(u.n) + (u.n === 1 ? " sighting report" : " sighting reports") + '</b><br><span class="mute">' + (u.ids.length ? "Click to read" : "Zoom in to separate them") + "</span><br>"; })() : "") + rateTip(f.find((x) => x.layer.id === "rate").properties.i) + f.filter((x) => x.layer.id === "now").slice(0, 1).map((x) => '<br><span class="mute">Click for the official UFO work of ' + the(x.properties.c) + "</span>").join("");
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
  const wet = usoAt(f); if (wet.length) return wet.length > 1 ? openUsos(wet) : openUso(wet[0]);
  const tied = f.find((x) => x.layer.id === "tie"); if (tied && !f.some(isT)) { const t = TIES[tied.properties.i]; return open(t[1] === S.sel ? t[0] : S.sel === t[0] ? t[1] : t[0], true); }
  const land = f.find((x) => x.layer.id === "now"), cell = f.find((x) => x.layer.id === "rate");
  if (land && !f.some(isU)) return open(official(land.properties.c).k);
  if (cell && !f.some(isU)) return showTip(rateTip(cell.properties.i), e.originalEvent.clientX, e.originalEvent.clientY);
  const u = sum(f); if (u.ids.length) openUfo(u.ids, e.lngLat); else map.easeTo({ center: e.lngLat, zoom: map.getZoom() + 2 }); });

/* ---------- details ---------- */
/* Every box has Back and Forward. They retrace the boxes that were opened, in order, as a browser does. */
const HIST = []; let HI = -1, moving = false;
function visit(key, go) { if (moving || (HIST[HI] && HIST[HI].key === key)) return; HIST.splice(HI + 1); HIST.push({ key: key, go: go }); HI++; }
function retrace(d) { const h = HIST[HI + d]; if (!h) return; HI += d; moving = true; try { if (h.key[0] !== "w") narrow(); h.go(); } finally { moving = false; } }
const steps = () => '<div class="step"><button type="button" data-step="-1"' + (HI > 0 ? "" : " disabled") + '>← Back</button><button type="button" data-step="1"' + (HI < HIST.length - 1 ? "" : " disabled") + ">Forward →</button></div>";
const wire = (r) => r.querySelectorAll("[data-step]").forEach((b) => b.onclick = () => retrace(+b.dataset.step));
/* What an entry is, where and when go on one line under its title. */
const head = (t, a) => "<h2>" + t + "</h2>" + (a.filter(Boolean).length ? '<div class="sub">' + a.filter(Boolean).join(" · ") + "</div>" : "");
function det(h) { const d = $("#det"); d.innerHTML = '<button class="x" type="button" aria-label="Close">×</button>' + steps() + h; wire(d); d.classList.add("open"); document.body.classList.add("det"); if (innerWidth < 1000) fold(true); if (innerWidth <= 820) views(false); $(".maplibregl-ctrl-attrib")?.classList.remove("maplibregl-compact-show"); d.scrollTop = 0; d.querySelector(".x").onclick = closeDet; bind(d); }
function closeDet() { $("#det").classList.remove("open"); document.body.classList.remove("det"); S.sel = null; draw(); }
function bind(r) { r.querySelectorAll("[data-w]").forEach((b) => b.onclick = () => { narrow(); openWar(+b.dataset.w, true); }); r.querySelectorAll("[data-k]").forEach((b) => b.onclick = () => { narrow(); open(b.dataset.k, true); }); r.querySelectorAll("[data-o]").forEach((b) => b.onclick = () => openUso(+b.dataset.o, true)); r.querySelectorAll("[data-y]").forEach((b) => b.onclick = () => openType(b.dataset.y, b.dataset.from)); }
const rows = (a) => a.map((x) => '<button class="fc" type="button" data-k="' + x.k + '">' + swx(x) + "<span>" + esc(x.n) + '</span><span class="n">' + (S.sizes.length ? folk(x) : x.a || "") + "</span></button>").join("");
const swx = (x) => mark(FAM[x.t], shape(x), tint(x));
const links = (a, t) => '<p class="src">' + (t ? '<span class="mute">' + t + ":</span> " : "") + a.map((l) => '<a href="' + esc(l[1]) + '" target="_blank" rel="noopener">' + esc(l[0]) + "</a>").join('<span class="mute"> · </span>') + "</p>";
const upOf = (x) => (x.up || []).map((u) => u[1] ? '<button type="button" data-k="' + u[1] + '">' + esc(u[0]) + "</button>" : esc(u[0])).join('<span class="mute"> › </span>');
// A strip with one cell for each year from 1930, filled for the years something was running.
const T0 = 1930, TN = NOW - T0 + 1;
const strip = (on, c) => '<div class="yrs" style="--c:' + c + '">' + Array.from({ length: TN }, (_, i) => on(T0 + i) ? '<i class="on"></i>' : "<i></i>").join("") + "</div>";
const axis = () => '<div class="ax">' + [1940, 1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020].map((y) => '<span style="left:' + (y - T0) / TN * 100 + '%">' + y + "</span>").join("") + "</div>";
const ran = (x) => (y) => x.a != null && y >= x.a && y <= (x.u ? x.a : x.z == null ? NOW : x.z);
const line = (x) => x.a == null || x.t === "per" ? "" : '<div class="tl"><div class="h"><span>' + span(x) + "</span><span>" + (x.u ? "" : yrs(age(x))) + "</span></div>" + strip(ran(x), COL[FAM[x.t]]) + axis() + "</div>";
// Who paid for, founded, worked for or looked into whom. Each line has the other entry, what happened and the source.
const bond = (i, me) => { const t = TIES[i], o = (k, e) => '<button type="button" data-k="' + k + '">' + esc(BY[k].n) + e + "</button>"; return '<p class="run">' + (me ? swx(BY[t[0] === me ? t[1] : t[0]]) + o(t[0] === me ? t[1] : t[0], "") : o(t[0], "") + '<span class="mute"> and </span>' + o(t[1], "")) + '<span class="mute"> · </span>' + esc(t[3]) + ' <a href="' + esc(t[5]) + '" target="_blank" rel="noopener" title="' + esc(t[4]) + '">Source</a></p>'; };
const bonds = (k) => !TIED[k] ? "" : '<div class="sec">Connections</div>' + D.tiek.map((g) => TIED[k].filter((i) => TIES[i][2] === g[0]).map((i) => bond(i, k)).join("")).join("");
function open(k, fly) { const x = BY[k]; visit("e" + k, () => open(k, true)); S.sel = k; if (!shown(x)) { S.role = null; S.hide.clear(); S.kc = S.ks = false; S.off[x.t] = false; if (x.lv !== S.lv) S.lv = null; panel(); } draw(); const per = x.t === "per";
  det(head(esc(x.n), [swx(x) + (x.t === "gov" ? "Official UFO work of " + the(x.c) : esc(KN1[x.t])), esc(x.city === x.c ? x.c : x.city + ", " + x.c), !per && x.a == null ? (x.ay ? x.ay : x.z ? "ended " + x.z + ", start not found" : "dates not found") : ""]) + "<p>" + esc(x.tx || x.d) + (x.t === "gov" ? ' <span class="mute">' + the(x.c).replace(/^t/, "T") + " is highlighted on the map because its government handles UFO reports, and this is the part that does it.</span>" : "") + "</p>" + line(x) + bonds(k) +
    (TIED[k] ? '<div class="gap"></div>' : "") + (per ? "" : x.files.length ? links(x.files, "Released files") : '<p class="src mute">No page of released files was found.</p>') + links(x.src.concat(x.site ? [["Website", x.site]] : []), "Sources") +
    '<p class="src mute">' + (x.pn ? esc(x.pn) + " " : "") + "Influence score " + x.inf[0] + " of 15, from reach " + x.inf[1] + ", powers " + x.inf[2] + " and attention " + x.inf[3] + ". " + (x.sz ? "Size score " + x.sz + " of 15." : per ? "" : "No size score, because neither its people nor its yearly money is known.") + "</p>");
  if (fly) map.flyTo({ center: POS[k], zoom: Math.max(map.getZoom(), 5.5), duration: 1100 }); }
const ALT = ["", "very unlikely", "unlikely", "possible", "likely", "very likely"], TRU = ["", "highly dubious", "questionable", "uncertain", "credible", "well documented"];
// several entries under one marker
function openSpot(ks) { visit("s" + ks.join(), () => { openSpot(ks); map.flyTo({ center: POS[ks[0]], zoom: Math.max(map.getZoom(), 4), duration: 1100 }); }); S.sel = null; draw(); const a = ks.map((k) => BY[k]), cs = uniq(a.map((x) => x.city)), same = a.every((x) => Math.hypot(x.lat - a[0].lat, x.lng - a[0].lng) < .002), B = a.reduce((b, x) => b.extend([x.lng, x.lat]), new maplibregl.LngLatBounds());
  det(head(esc(cs.length > 1 ? cs.slice(0, 2).join(", ") + (cs.length > 2 ? " and " + (cs.length - 2) + " more" : "") : cs[0]), [ks.length + (same ? " at this spot" : " close together")]) + (same ? "" : '<p class="btns"><button class="btn" id="zs" type="button">Zoom in to separate them</button></p>') + rows(a)); if ($("#zs")) $("#zs").onclick = () => map.fitBounds(B, { padding: 120, maxZoom: 15, duration: 1100 }); }
function openPre(i, fly) { need("pre", i); const p = D.pre[i]; visit("p" + i, () => openPre(i, true)); S.sel = null; draw(); det(head(esc(p[3]), ["Account from before 1900", yearOf(p[2]), p[8] ? "first-hand account" : "later retelling"]) + "<p>" + esc(p[4]) + '</p><p><span class="mute">Possible ordinary explanation, rated ' + ALT[p[6]] + ":</span> " + esc(p[5]) + "</p>" + links(p[9].map((u) => [u.replace(/^https?:\/\/(www\.)?/, "").split("/")[0], u]), "Sources, rated " + TRU[p[7]])); if (fly) map.flyTo({ center: [p[0], p[1]], zoom: Math.max(map.getZoom(), 4), duration: 1100 }); }
/* One underwater case, several at one spot, and the cases that name no place. */
function openUso(i, fly) { need("uso", i); const r = D.uso.at[i]; visit("o" + i, () => openUso(i, true)); S.sel = null; draw();
  det(head(esc(r[2]), ['<span class="sw dot" style="--c:' + AQ + '"></span>' + WET[r[6]], esc(said(r[0])), esc(r[1] || "")]) + "<p>" + esc(r[7]) + "</p>" + '<p class="src mute">' + (r[3] == null ? "No place was recorded, so this one is not on the map. " : r[5] ? "It happened somewhere inside the circle on the map, which is " + nf(r[5] * 2) + " km across. " : "") + "Unverified. " + (r[8] === "b" ? "It was added from the book and was not found in the catalogues." : "It is one of the catalogue reports already counted under Sightings.") + " Source: " + esc(D.uso.src[r[8]]) + "</p>"); if (fly && r[3] != null) map.flyTo({ center: [r[4], r[3]], zoom: r[5] > 60 ? 4 : 6, duration: 1100 }); }
const wets = (a) => a.map((i) => { const r = D.uso.at[i]; return '<button class="fc" type="button" data-o="' + i + '"><span class="sw dot" style="--c:' + AQ + '"></span><span>' + esc(r[2]) + '</span><span class="n">' + esc(said(r[0])) + "</span></button>"; }).join("");
function openUsos(a) { visit("os" + a.join(), () => openUsos(a)); S.sel = null; draw(); det(head(a.length + " underwater reports here", []) + wets(a)); }
function usoList() { visit("ol", usoList); S.sel = null; draw(); const n = D.uso.at.map((r, i) => i), un = n.filter((i) => D.uso.at[i][3] == null); det(head(n.length + " underwater reports", ["Oldest first"]) + '<div class="sec">Without a position</div>' + wets(un) + '<div class="sec">On the map</div>' + wets(n.filter((i) => D.uso.at[i][3] != null))); }
/* One type of UFO: a picture, what it is, and its reports on the map in its own colour. */
const DRAW = {
  fire: '<path d="M96 30L262 82Q276 92 262 100Q250 104 240 94z" fill="url(#tail)"/><circle cx="260" cy="91" r="10" fill="#c9ffd0"/><circle cx="260" cy="91" r="20" fill="#7df08a" opacity=".22"/>',
  taken: '<path d="M176 170L189 132h4l15 38z" fill="#1b2433"/><path d="M190 168v-9M190.6 153v-6M191 142v-4" stroke="#c9b26a" stroke-width="1.4"/><path d="M262 52L214 134h74z" fill="#dfeaff" opacity=".13"/><ellipse cx="262" cy="46" rx="32" ry="8" fill="#0a0f18" stroke="#8fa3bd" stroke-width="1"/><g fill="#fff"><circle cx="242" cy="47" r="1.8"/><circle cx="255" cy="49.5" r="1.8"/><circle cx="269" cy="49.5" r="1.8"/><circle cx="282" cy="47" r="1.8"/></g><g fill="#ffe9a8"><circle cx="187.5" cy="140" r="1.3"/><circle cx="194.5" cy="140" r="1.3"/></g>' };
const drawing = (k) => '<svg viewBox="0 0 380 170" role="img" aria-label="Drawing"><defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1526"/><stop offset="1" stop-color="#24344c"/></linearGradient><linearGradient id="tail"><stop offset="0" stop-color="#7df08a" stop-opacity="0"/><stop offset="1" stop-color="#c9ffd0" stop-opacity=".85"/></linearGradient></defs><rect width="380" height="170" fill="url(#sky)"/>' + (k === "taken" ? "" : DRAW[k]) + '<path d="M0 150L52 132L96 146L150 126L214 148L268 130L330 145L380 134V170H0z" fill="#070b12"/>' + (k === "taken" ? DRAW[k] : "") + "</svg>";
const lower = (t) => t[0].toLowerCase() + t.slice(1);
function typeSet(k, v) { if (v) S.subs.add(k); else S.subs.delete(k); panel(); if (ready) { paint(); if (v && TN2[k] && k !== "uso") typed(k).catch((e) => { console.warn(e); const n = $("#tw"); if (n) n.textContent = "These reports could not be loaded just now."; }); } }
/* from is the type whose box was open. Previous and Next swap it for the one beside it. */
function openType(k, from) { const t = TN2[k], i = D.types.indexOf(t), p = t[7]; visit("y" + k, () => openType(k)); if (from && from !== k) S.subs.delete(from); S.sel = null; typeSet(k, true);
  const near = (d) => D.types[(i + d + D.types.length) % D.types.length], uso = k === "uso", num = uso ? D.uso.at.length : t[8];
  det(head(esc(t[1]), []) + "<figure>" + (p ? '<a href="' + esc(p[1]) + '" target="_blank" rel="noopener"><img src="' + esc(p[0]) + '" alt="' + esc(p[4]) + '" referrerpolicy="no-referrer"></a><figcaption>' + esc(p[4]) + " " + esc(p[2]) + ', <a href="' + esc(p[1]) + '" target="_blank" rel="noopener">Wikimedia Commons</a>, ' + esc(lower(p[3]).replace(/^cC/, "CC")) + ".</figcaption>" : drawing(k) + "<figcaption>A drawing made for this map.</figcaption>") + "</figure><p>" + esc(t[4]) + "</p>" + links(t[5], "Sources") +
    '<p class="src mute" id="tw"><span class="sw dot" style="--c:' + TC[k] + '"></span> ' + nf(num) + (uso ? " reports. " + D.uso.at.filter((r) => r[3] == null).length + ' have no recorded place and are not on the map. <button type="button" id="ul">List them all</button>' : " reports of this type are on the map. " + esc(t[6]) + " Accounts from before 1900, underwater cases and government files are counted where their text fits. Of all " + nf(D.stats.mapped) + " sighting reports with a place on this map, " + Math.round(100 - D.sorted[0] / D.sorted[1] * 100) + " per cent record neither a shape nor how close the object came. They are in none of these types, so the real number is likely higher.") + "</p>" +
 '<div class="step two"><button type="button" data-y="' + near(-1)[0] + '" data-from="' + k + '">← ' + esc(near(-1)[1]) + '</button><button type="button" data-y="' + near(1)[0] + '" data-from="' + k + '">' + esc(near(1)[1]) + " →</button></div>");
  if (uso) $("#ul").onclick = usoList;
  const im = $("#det figure img"); if (im) im.onerror = () => { const a = im.parentNode; a.textContent = "The picture could not be loaded. Open it at Wikimedia Commons."; a.className = "lost"; }; }
// a case in the files published at war.gov from May 2026
function openWar(i, fly) { need("all", i); const p = D.war.at[i]; visit("w" + i, () => openWar(i, true)); S.sel = null; draw(); det(head(esc(p[3]), ["Sighting with released government files", esc(p[2])]) + "<p>" + esc(p[4]) + "</p>" + (p[5] ? '<p><span class="mute">What the file concludes:</span> ' + esc(p[5]) + "</p>" : "") + links(p[7], "Released files") + '<p class="src mute">' + esc(p[6]) + (p[8] ? " The catalogues also hold a report from within a day and 30 km. It is often the same event, so the two are counted once." : "") + "</p>"); if (fly) map.flyTo({ center: [p[1], p[0]], zoom: Math.max(map.getZoom(), 6), duration: 1100 }); }
function openWars(w, ks) { visit("v" + w.join() + "|" + ks.join(), () => { openWars(w, ks); const p = D.war.at[w[0]]; map.flyTo({ center: [p[1], p[0]], zoom: Math.max(map.getZoom(), 6), duration: 1100 }); }); S.sel = null; draw(); const a = w.map((i) => [i, D.war.at[i]]), one = uniq(a.map((x) => x[1][3]));
  det(head(esc(one[0]), [w.length + ks.length + " close together"]) + '<div class="sec">Sightings with released government files</div>' + a.map((x) => '<button class="fc" type="button" data-w="' + x[0] + '"><span class="sw dot" style="--c:' + P[0] + '"></span><span>' + esc(one.length > 1 ? x[1][3] : x[1][2]) + '</span><span class="n">' + (one.length > 1 ? esc(x[1][2]) : "") + "</span></button>").join("") + (ks.length ? '<div class="sec">Infrastructure</div>' + rows(ks.map((k) => BY[k])) : "")); }
const PC = {};
// a report from data/recent.json, in the shape of a UFOSINT record
const official = (c) => E.find((x) => x.t === "gov" && x.c === c), the = (c) => (/^(United|Netherlands|Philippines)/.test(c) ? "the " : "") + esc(c);
const late = (r) => ({ date_event: r[1], location_raw_text: r[2], shape: r[3], said: r[4], source_database: r[0][0] === "n" ? "National UFO Reporting Center" : "GEIPAN, " + r[0].slice(1), url: r[0][0] === "n" ? "https://nuforc.org/sighting/?id=" + r[0].slice(1) : "https://geipan.fr/en/search/cas" });
function piece(id) { let x = 0x811C9DC5; for (const c of new TextEncoder().encode(String(id))) x = Math.imul(x ^ c, 0x01000193) >>> 0; const h = (x % 256).toString(16).padStart(2, "0");
  if (!PC[h]) PC[h] = fetch(UFO_AT + "ufosint/pieces/" + h + ".json.gz").then((r) => { if (!r.ok) throw new Error(r.status); return new Response(r.body.pipeThrough(new DecompressionStream("gzip"))).json(); }).catch((e) => { delete PC[h]; throw e; });
  return PC[h].then((o) => (o[id] || {}).properties); }
let UT = 0;
/* Every report at one spot, in one list. The records are read ten at a time as the list is scrolled, since a city can have thousands. */
function openUfo(ids, at) { const t = ++UT, unk = new Set(UNK), un = [...unk]; visit("u" + ids.join(), () => { UNK.clear(); un.forEach((i) => UNK.add(i)); openUfo(ids, at); map.easeTo({ center: at, duration: 700 }); });
  S.sel = null; draw(); det(head(nf(ids.length) + (ids.length === 1 ? " sighting report" : " sighting reports") + " at this spot", ["Unverified", ids.length > 1 && "the same event can be listed more than once"]) + '<div id="ul2"></div><p class="src mute" id="um">Reading the records.</p>');
  const box = $("#det"), live = () => t === UT && box.contains($("#ul2")); let n = 0, busy = false;
  const one = (r) => '<p class="run"><b>' + esc(String(r.date_event || r.date_event_raw || "No date").replace("T", ", ")) + '</b><span class="mute"> · </span>' + esc(r.location_raw_text || r.location_city || "Place not named") + (r.vague ? ' <span class="mute">(several towns have this name, and it is shown at the likeliest one)</span>' : "") + [["shape", r.standardized_shape || r.shape], ["colour", r.color], ["lasted", r.duration_seconds ? (r.duration_seconds >= 120 ? Math.round(r.duration_seconds / 60) + " minutes" : r.duration_seconds + " seconds") : ""], ["judged", r.said], ["listed by", [r.source_database, r.upstream_source].filter(Boolean).join(", from ")]].filter((q) => q[1]).map((q) => '<span class="mute"> · ' + q[0] + "</span> " + esc(q[1])).join("") + (r.url ? ' <a href="' + esc(r.url) + '" target="_blank" rel="noopener">' + (r.url.includes("nuforc") ? "Read the report" : "GEIPAN case search") + "</a>" : "") + "</p>";
  async function more() { if (busy || n >= ids.length || !live()) return; busy = true; const a = ids.slice(n, n + 10), rs = await Promise.all(a.map((i) => LATE[i] ? late(LATE[i]) : piece(i).catch(() => null))); if (!live()) return;
    $("#ul2").insertAdjacentHTML("beforeend", rs.map((r, i) => r ? one(unk.has(String(a[i])) ? { ...r, vague: 1 } : r) : '<p class="run mute">This record could not be read just now.</p>').join("")); n += a.length; busy = false;
    $("#um").textContent = n < ids.length ? nf(n) + " of " + nf(ids.length) + " read. Scroll for more." : ""; near(); }
  const near = () => { if (live() && box.scrollHeight - box.scrollTop - box.clientHeight < 500) more(); }; box.onscroll = near; more(); }

/* ---------- left panel ---------- */
/* What each switch does, shown when the pointer rests on it. */
const ABOUT = {
  all: "Every sighting report whose place could be worked out, one dot for each spot. They come from public catalogues and have not been verified. " + D.war.n + " of them are cases in the files the United States government published in 2026, and those open with links to the documents. The researched accounts from before 1900 and the underwater objects are included. A ring is a report whose town name exists in several places, set at the likeliest one.",
  home: "Where people report more UFOs than is normal for their own country. Some countries collect far more reports than others, so comparing an area with its own country is the fairest way to find the real hot spots.",
  pop: "How many reports each area has for the number of people who live there. Orange areas have more than the world average and blue areas have fewer.",
  tech: "The same, but counting only people who are likely to be online or own a phone, because they are the ones who can send a report.",
  pre: "Click to show only these. Accounts from about 8000 BCE to 1897 that were researched one at a time. Each opens with a possible ordinary explanation and a rating of how good its source is. Ordinary catalogue reports from before 1900 are in the row above.",
  every: "Shows or hides every office, programme, group, company and person at once.",
  uso: "Click to show only these. Objects seen in the water, going into it or coming out of it. Something that only flew over the sea is left out. " + nf(D.uso.at.filter((r) => r[8] !== "b").length) + " come from the same catalogues and " + D.uso.at.filter((r) => r[8] === "b").length + " were added from a book on the subject. A large circle means that it happened somewhere inside it.",
  tie: "Lines between bodies and people where a source says that one paid for, founded, worked for, investigated or dealt with the other. Open any entry to read its own connections, whether or not this is on.",
  now: "The ten countries whose government handles UFO reports today. Click one to see which office does it.",
  "c-kind": "Blue squares are government, yellow circles are volunteers and scientists, and pink diamonds are companies and people. An outline has closed, and an outline with a centre was secret.",
  "c-role": "Entries named in published reporting or official findings for one of the four parts listed under Influence and interests. An entry with several takes the first that applies, in the order shown. The rest are grey.",
  "c-lv": "How far each entry reaches, from one town to many countries.",
  "c-age": "How many years it has run. For something that has closed, how many years it ran. People and entries without dates are grey.",
  "c-ppl": "The latest headcount found, whether staff, volunteers or members. Most groups publish none, and those are grey.",
  "c-files": "Whether a public page with its released UFO files was found.",
  "c-sz": "How big the body itself is, from 3 to 15. People earn 1 point under 10, 2 from 10, 3 from 50, 4 from 250 and 5 from 1,000. Yearly money earns 1 point under $50,000, 2 from $50,000, 3 from $500,000, 4 from $5 million and 5 from $50 million. The two are averaged and multiplied by three. If only one is known it is used alone.",
  "c-inf": "How much pull it has on the subject, from 3 to 15, worked out for this map. Reach earns 1 point for local, 2 regional, 3 national and 5 international. Powers earn 5 for bodies that hold the files, set secrecy or make the law, 4 for an official UFO office, 3 for a closed or secret programme, a lawmaker, a minister or a programme head, and 1 for everyone else. Attention earns 3 to 5 points for the parts it is named for, its size or a large audience. It doesn't measure how many people were persuaded.",
  "s-": "Every marker is the same size. When a size is chosen and several entries share a place, the marker shows the largest.", "s-ppl": "Larger markers have more people. The smallest have no headcount, which does not mean nobody works there.",
  "s-cash": "Larger markers have more money a year. Only " + E.filter((x) => x.cash).length + " bodies have a yearly figure of their own. Whole-agency budgets are left out. The smallest markers have no figure.",
  "s-age": "Larger markers have run for longer. The smallest have no dates, or are people.",
  "s-sz": "Larger markers have a higher size score, which joins people and yearly money. The smallest have neither figure.", "s-inf": "Larger markers have a higher influence score, which joins reach, powers and attention.",
  "w-live": "New reports as they arrive, on UFO Stalker's own map.", "w-table": "Every organisation and programme in one list that can be sorted.", "w-ages": "When each government and group worked on the subject, year by year.", "w-money": "UFO budgets and headcounts beside other military and government spending.", "w-method": "Where everything comes from, how it was placed and what is missing.",
  few: "Under 350 is an estimate. Five of the ten countries publish a figure, and together they have 110 people, volunteers and advisers included: 40 in the United States, 23 each in France and Uruguay, and 12 each in Peru and Argentina. If each of the other five had as many as the United States, the total would be 310.",
  ramph: "Orange means more UFO reports than is normal for that country, and blue means fewer. If an area has 2 per cent of a country's people but 8 per cent of its reports, that is four times the normal number. Land without colour is in countries with too few reports to tell.",
  rampp: "Orange means more UFO reports than the world average for the number of people living there, and blue means fewer. At sea the comparison is with the number of ships that pass.", rampt: "Orange means more UFO reports than the world average for the number of people online or with a phone, and blue means fewer. At sea the comparison is with the number of ships that pass.",
  reset: "Goes back to how the map looked when it opened. The background map stays as it is.",
  kc: "Leaves out every entry that has no figure for a chosen colour. Pick a colour first.", ks: "Leaves out every entry that has no figure for a chosen size. Pick a size first.", names: "Show or hide the names of countries, towns, seas and streets on the background map.",
  band: "Click to hide or show the entries with this colour. The width is their share of the entries shown.",
  view: "Change the background map, or switch between globe and flat map.", flat: "A flat map that can be dragged past its edges." };
D.types.forEach((t) => { ABOUT["y-" + t[0]] = t[0] === "uso" ? ABOUT.uso : t[3] + " Click to show only these and read about them. Several can be picked together."; }); D.kinds.forEach((k) => { ABOUT["t-" + k[0]] = k[2] + " Click to hide or show."; }); D.levels.forEach((l) => { ABOUT["l-" + l[0]] = l[2] + " Click to show only these."; });
D.roles.forEach((r) => { ABOUT["r-" + r[0]] = r[2] + " Being listed does not make a sighting report true or false. Click to see who is named and why."; });
/* One set of hover rules for the whole page. A finger has no hover, so a tap shows the same words until the next touch. */
const about = (el) => { const r = el.getBoundingClientRect(), k = el.closest("#key") && $("#key").getBoundingClientRect().right; /* beside the panel, so the next switch stays in view */ k && innerWidth - k > 310 ? showTip(ABOUT[el.dataset.about], k - 6, r.top - 20) : showTip(ABOUT[el.dataset.about], r.left + 6, r.bottom - 8); };
document.addEventListener("pointerover", (e) => { const l = e.target.closest?.("[data-about]"); if (l && e.pointerType === "mouse") about(l); });
document.addEventListener("pointerout", (e) => { const l = e.target.closest?.("[data-about]"); if (l && e.pointerType === "mouse" && !l.contains(e.relatedTarget)) hideTip(); });
document.addEventListener("pointerdown", (e) => { if (e.pointerType !== "mouse") hideTip(); });
document.addEventListener("click", (e) => { const l = e.target.closest?.("#key [data-about]"), a = l && l.dataset.about; if (a && e.pointerType === "touch") setTimeout(() => { const n = $('#key [data-about="' + a + '"]'); if (n) about(n); }, 60); }, true);
document.addEventListener("focusin", (e) => { const l = e.target.closest?.("[data-about]"); if (l && e.target.matches(":focus-visible")) about(l); });
document.addEventListener("focusout", hideTip);
$("#key").addEventListener("scroll", hideTip);
const NOINT = 'No formal international body investigates UFOs. Grenada asked the <button type="button" data-k="un">United Nations</button> to set one up in 1977 and 1978, and the General Assembly only invited countries to do their own research. The groups shown here are voluntary associations, religions and bodies with other main tasks.';
// The colours in use, each with its count. Clicking one hides or shows those entries.
const SIDE = [[""], ["left half", "right half"], ["left", "middle", "right"]];
/* The horizontal bar under a measure in use. A piece is as wide as its share of the entries, but never too narrow to click. */
function bar(k) { const m = S.cols.length, j = S.cols.indexOf(k), c = COLS[k], n = {}; if (j < 0) return ""; E.forEach((x) => { if (kept(x)) { const i = c.of(x); n[i] = (n[i] || 0) + 1; } });
  return '<div class="bar" role="group" aria-label="' + c.l + '">' + (m > 1 ? '<div class="note">Shown on the ' + SIDE[m - 1][j] + " of each marker.</div>" : "") + '<div class="bands">' + [...c.b.map((b, i) => [i, b[0], b[1]]), ...(c.un && !(S.kc && !c.all) ? [[-1, c.un, GREY]] : [])].map((b) => { const id = k + ":" + b[0]; return '<button type="button" style="--c:' + hue(b[2], k) + ";flex-grow:" + (n[b[0]] || 0) + '" data-band="' + id + '" data-about="band" aria-pressed="' + !S.hide.has(id) + '"><i></i>' + b[1] + '<span class="n">' + nf(n[b[0]] || 0) + "</span></button>"; }).join("") + "</div></div>"; }
function openFiles() { visit("wf", openFiles); S.sel = null; draw(); det(head(D.war.n + " cases in the 2026 files", []) + '<p class="src mute">From documents and videos published at war.gov between May and December 2026. Oldest first.</p>' + D.war.at.map((p, i) => '<button class="fc" type="button" data-w="' + i + '"><span>' + esc(p[3]) + '</span><span class="n">' + esc(p[2]) + "</span></button>").join("")); }
/* Every row in the panel is built the same way: a mark that is filled when on, a name, and a count on the right. */
function panel() { hideTip(); const num = (n) => n === "" || n == null ? "" : '<span class="n">' + n + "</span>", s = D.stats, on = isRate(), hm = S.ufo === "home", on1 = D.types.map((t) => t[0]).filter(typeOn);
  const ck = (id, a, v, l, n, c) => '<label class="row' + (v === null ? " dim" : "") + '" data-about="' + a + '" style="--c:' + (c || "var(--hi)") + '"><input type="checkbox" id="' + id + '"' + (v ? " checked" : "") + (v === null ? " disabled" : "") + "><span>" + l + "</span>" + num(n) + "</label>";
  const ra = (v, l) => '<label class="row" data-about="' + v + '" style="--c:var(--hi)"><input type="radio" name="uf" value="' + v + '"' + (S.ufo === v ? " checked" : "") + "><span>" + l + "</span></label>";
  /* Every group is a title, a line on what it does, and one row for each switch. */
  const sub = (t) => '<div class="sub"><span>' + t + "</span></div>", sec = (t, d, x) => '<div class="sec"><span>' + t + "</span>" + (x || "") + '</div><div class="note">' + d + "</div>";
  const bt = (at, v, l, n, o) => '<button class="row' + (o ? " off" : "") + '" type="button" ' + at + ' aria-pressed="' + v + '"><i class="o"></i><span>' + l + "</span>" + num(n) + "</button>", lvl = (x) => !S.lv || x.lv === S.lv;
  const hid = (id, a, v) => '<label class="hid" data-about="' + a + '"><input type="checkbox" id="' + id + '"' + (v ? " checked" : "") + (v === null ? " disabled" : "") + ">Hide unmeasured</label>";
  const kn = D.kinds.map((k) => k[0]), up = kn.filter((k) => !S.off[k]).length, every = S.role || !up ? "false" : up === kn.length ? "true" : "mixed";
  const c = {}; E.forEach((x) => { if (!S.lv || x.lv === S.lv) c[x.t] = (c[x.t] || 0) + 1; });
  $("#body").innerHTML = '<div class="stats"><div><b>' + nf(s.entries) + "</b>reports on record</div><div><b>" + (NOW - START) + " years</b>of government research</div><div><b>" + s.open + ' countries</b>with official work now</div><div data-about="few" tabindex="0"><b>Under 350</b>people on it, estimated</div></div>' +
    '<div class="find"><input id="q" type="search" placeholder="Find a name, country or city" aria-label="Find an entry"><button class="rst" id="reset" type="button" data-about="reset">Reset filters</button></div><div id="hits"></div>' +
    sec("Sightings", "Every report is shown until you pick from the list under it. Then only the kinds picked are shown.") + ck("cA", "all", lay("all"), "Every report with a position", nf(s.mapped), P[0]) + '<div class="in1">' +
    ck("cP", "pre", S.subs.has("pre"), "Researched accounts before 1900", D.pre.length, "#f6ecd4") + ck("cY-uso", "uso", S.subs.has("uso"), "Underwater objects", nf(D.uso.at.length), AQ) +
    D.typeg.map((g) => sub(g[1]) + D.types.filter((t) => t[2] === g[0]).map((t) => ck("cY-" + t[0], "y-" + t[0], S.subs.has(t[0]), t[1], nf(t[8]), TC[t[0]])).join("")).join("") +
    (innerWidth < 1000 && on1.length ? '<div class="note">Read about ' + on1.map((k) => '<button type="button" data-y="' + k + '">' + lower(TN2[k][1]) + "</button>").join(", ").replace(/, (?=[^,]*$)/, " and ") + ".</div>" : "") +
    (lay("all") ? '<div class="note">' + D.war.n + ' reports come with released government files. <button type="button" id="wl">List them</button></div>' : "") + "</div>" +
    '<button class="row" type="button" id="cV" data-about="w-live"><i class="o"></i><span>Live reports from UFO Stalker</span><span class="n">Open</span></button>' +
    sec("Compared with the number of people", "Where the sightings picked above are more or less common than the number of people would suggest. One at a time.") + ra("home", "Hot spots within each country") + ra("pop", "Reports per person") + ra("tech", "Reports per person online") +
    (on ? '<div data-about="' + (hm ? "ramph" : S.ufo === "tech" ? "rampt" : "rampp") + '" tabindex="0"><div class="ramp">' + RC.map((c) => '<i style="background:' + c + '"></i>').join("") + '</div><div class="rl"><span>Far fewer reports</span><span>' + (hm ? "Normal" : "Average") + "</span><span>" + (hm ? "4" : "15") + ' times as many</span></div></div><div class="note" id="rn">' + RNOTE + "</div>" : "") +
    sec("Infrastructure", "The offices, groups, companies and people around the subject.") + bt('id="cT" data-about="every"', every, "All bodies and people", E.filter(lvl).length) + '<div class="in1">' +
    D.kinds.map((k) => '<button class="row' + (S.off[k[0]] || S.role ? " off" : "") + '" type="button" data-t="' + k[0] + '" data-about="t-' + k[0] + '" aria-pressed="' + !S.off[k[0]] + '">' + sw(k[0]) + "<span>" + esc(k[1]) + "</span>" + num(c[k[0]] || 0) + "</button>").join("") + "</div>" +
    ck("cN", "now", S.now, "Countries with official work now", s.open, COL.gov) + ck("cL", "tie", S.tie, "Connections between entries", TIES.length, "#c9d3de") + (S.tie ? '<div class="in1 note">Point at a line to read it. <button type="button" id="tl">List them all</button></div>' : "") +
    sec("Level", "How far the work of each entry reaches. Pick one to see only those.") + D.levels.map((l) => bt('data-lv="' + l[0] + '" data-about="l-' + l[0] + '"', S.lv === l[0], l[1], E.filter((x) => x.lv === l[0]).length, S.lv && S.lv !== l[0])).join("") + (S.lv === "int" ? '<div class="note">' + NOINT + "</div>" : "") +
    sec("Influence and interests", "Who is named in published reporting for shaping what the public hears, keeping records back or earning from the subject.") + D.roles.map((r) => bt('data-r="' + r[0] + '" data-about="r-' + r[0] + '" style="--c:' + COLS.role.b[ROLE4.indexOf(r[0])][1] + '"', S.role === r[0], esc(r[1]), E.filter((x) => x.role.includes(r[0]) && lvl(x)).length, S.role && S.role !== r[0])).join("") +
    sec("Colour the markers by", "For the infrastructure only, not the sightings. Up to three at once. The number is how many entries were measured.", hid("cKC", "kc", S.cols.length ? S.kc : null)) + [["", "What they are", E.length], ...Object.entries(COLS).map((c) => [c[0], c[1].l, E.filter((x) => c[0] === "files" ? x.files.length : c[1].of(x) >= 0).length])].map((c) => bt('data-col="' + c[0] + '" data-about="c-' + (c[0] || "kind") + '"', c[0] ? S.cols.includes(c[0]) : !S.cols.length, c[1], c[2]) + bar(c[0])).join("") +
    sec("Size the markers by", "For the infrastructure only, not the sightings. Any number at once, averaged into one size.", hid("cKS", "ks", S.sizes.length ? S.ks : null)) + [["", "Same size", E.length], ...Object.entries(SIZES).map((c) => [c[0], c[1].l, E.filter((x) => c[1].v(x) != null).length])].map((c) => bt('data-size="' + c[0] + '" data-about="s-' + c[0] + '"', c[0] ? S.sizes.includes(c[0]) : !S.sizes.length, c[1], c[2])).join("") +
    (S.cols.length || S.sizes.length || S.lv || S.role ? '<div class="note">' + nf(E.filter(shown).length) + " of " + E.length + " entries are on the map" + (S.sizes.length ? ", and " + nf(E.filter((x) => figs(x).length === S.sizes.length).length) + " have " + (S.sizes.length > 1 ? "every figure" : "the figure") + " chosen for size" : "") + ".</div>" : "");
  $$("[name=uf]").forEach((b) => b.onclick = () => { S.ufo = S.ufo === b.value ? "none" : b.value; panel(); if (ready) paint(); $('[name=uf][value="' + b.value + '"]').focus(); });
  $$("#body [data-lv]").forEach((b) => b.onclick = () => { S.lv = S.lv === b.dataset.lv ? null : b.dataset.lv; panel(); draw(); $('[data-lv="' + b.dataset.lv + '"]').focus(); }); $("#cN").onchange = (e) => { S.now = e.target.checked; if (ready) paint(); }; $("#cP").onchange = (e) => { typeSet("pre", e.target.checked); $("#cP").focus({ preventScroll: true }); }; $("#cT").onclick = () => { const off = every === "true"; S.role = null; kn.forEach((k) => { S.off[k] = off; }); panel(); draw(); $("#cT").focus(); }; $("#cA").onchange = (e) => { S.all = e.target.checked; S.subs.clear(); panel(); if (ready) paint(); $("#cA").focus(); }; if ($("#wl")) $("#wl").onclick = openFiles; $("#cV").onclick = () => wide("live");
  const flip = (a, k, max) => { const i = a.indexOf(k); if (!k) a.length = 0; else if (i >= 0) a.splice(i, 1); else { a.push(k); if (a.length > max) a.shift(); } };
  $$("#body [data-col]").forEach((b) => b.onclick = () => { const k = b.dataset.col; flip(S.cols, k, 3); [...S.hide].forEach((h) => { if (!S.cols.includes(h.split(":")[0])) S.hide.delete(h); }); panel(); draw(); $('[data-col="' + k + '"]').focus(); }); $$("#body [data-size]").forEach((b) => b.onclick = () => { const k = b.dataset.size; flip(S.sizes, k, 9); panel(); draw(); $('[data-size="' + k + '"]').focus(); });
  $$("#body [data-band]").forEach((b) => b.onclick = () => { const i = b.dataset.band; S.hide.has(i) ? S.hide.delete(i) : S.hide.add(i); panel(); draw(); $('[data-band="' + i + '"]').focus(); });
  [["#cKC", "kc"], ["#cKS", "ks"]].forEach((q) => { $(q[0]).onchange = (e) => { S[q[1]] = e.target.checked; panel(); draw(); $(q[0]).focus(); }; });
  $("#reset").onclick = () => { Object.assign(S, START_S()); closeDet(); panel(); if (ready) paint(); $("#reset").focus(); };
  $("#cL").onchange = (e) => { S.tie = e.target.checked; panel(); draw(); $("#cL").focus(); }; if ($("#tl")) $("#tl").onclick = () => wide("ties");
  /* Turning a type on also opens its text, except on a small screen, where the text would close this list. */
  $$("#body [id^=cY-]").forEach((b) => b.onchange = () => { const k = b.id.slice(3); if (!b.checked) { const mine = $("#det").classList.contains("open") && HIST[HI] && HIST[HI].key === "y" + k; typeSet(k, false); if (mine) closeDet(); } else if (innerWidth < 1000) typeSet(k, true); else openType(k); $("#cY-" + k).focus({ preventScroll: true }); });
  $$("#body .note [data-y]").forEach((b) => b.onclick = () => openType(b.dataset.y));
  $$("#body .note [data-k]").forEach((b) => b.onclick = () => open(b.dataset.k, true));
  $$("#body [data-t]").forEach((b) => b.onclick = () => { if (S.role) S.role = null; else S.off[b.dataset.t] = !S.off[b.dataset.t]; panel(); draw(); });
  $$("#body [data-r]").forEach((b) => b.onclick = () => { const r = b.dataset.r; S.role = S.role === r ? null : r; panel(); draw(); if (S.role) roleList(r); else closeDet(); });
  $("#q").oninput = (e) => { const v = e.target.value.trim().toLowerCase(); $("#hits").innerHTML = v.length < 2 ? "" : E.filter((x) => (x.n + " " + x.c + " " + x.city).toLowerCase().includes(v)).slice(0, 12).map((x) => '<button type="button" data-k="' + x.k + '">' + esc(x.n) + '<span class="mute">' + esc(x.c) + "</span></button>").join("") + D.war.at.map((p, i) => [p, i]).filter((q) => q[0].slice(2, 5).join(" ").toLowerCase().includes(v)).slice(0, 8).map((q) => '<button type="button" data-w="' + q[1] + '">' + esc(q[0][3]) + '<span class="mute">' + esc(q[0][2]) + "</span></button>").join("") || '<div class="note">Nothing found.</div>'; bind($("#hits")); }; }
function roleList(r) { visit("r" + r, () => { S.role = r; panel(); draw(); roleList(r); }); const d = D.roles.find((x) => x[0] === r); det(head(esc(d[1]), []) + '<p class="src mute">' + esc(d[2]) + " The list is grouped by kind and is not a ranking.</p>" + ["mil", "per", "biz", "vol", "sci", "gov", "old", "sec"].flatMap((t) => E.filter((x) => x.t === t && x.role.includes(r))).map((x) => '<p class="run"><button type="button" data-k="' + x.k + '">' + esc(x.n) + '</button><span class="mute"> · </span>' + esc(x.why[r]) + "</p>").join("")); }

/* ---------- full views ---------- */
const money = (v) => v >= 1e9 ? "$" + (v / 1e9).toFixed(1) + " billion" : v >= 1e6 ? "$" + (v / 1e6).toFixed(1).replace(/\.0$/, "") + " million" : "$" + nf(v);
const KC = { uap: COL.gov, biz: COL.biz, cmp: "#8d968b" };
function wide(k) { visit("w" + k, () => wide(k)); const w = $("#wide"); w.innerHTML = '<button class="x" type="button" aria-label="Close">×</button>' + steps() + VIEW[k](); wire(w); w.classList.add("open"); document.body.classList.add("full"); w.scrollTop = 0; w.querySelector(".x").onclick = narrow; bind(w);
  w.querySelectorAll("[data-tip]").forEach((r) => { r.onmousemove = (e) => showTip(r.dataset.tip, e.clientX, e.clientY); r.onmouseleave = hideTip; });
  w.querySelectorAll("[data-s]").forEach((b) => b.onclick = () => { SORT = [b.dataset.s, SORT[0] === b.dataset.s ? -SORT[1] : (b.dataset.s === "n" || b.dataset.s === "t" || b.dataset.s === "c" || b.dataset.s === "lv" || b.dataset.s === "up" ? 1 : -1)]; wide("table"); }); }
function narrow() { $("#wide iframe")?.remove(); $("#wide").classList.remove("open"); document.body.classList.remove("full"); hideTip(); }
let SORT = ["t", 1];
const dots = (a, lo, hi, fmt) => { const L = (v) => (Math.log10(v) - lo) / (hi - lo) * 78; return '<div class="plot">' + a.map((m) => '<div class="r" data-tip="' + esc(m.l + ": " + fmt(m.v) + ". " + (m.d || "")) + '">' + (m.u ? '<a href="' + esc(m.u) + '" target="_blank" rel="noopener">' + esc(m.l) + "</a>" : "<span>" + esc(m.l) + "</span>") + '<div class="t" style="--g:' + 78 / (hi - lo) + '%"><span class="d" style="--c:' + KC[m.k] + ";left:" + L(m.v) + '%"></span><span class="v" style="left:' + L(m.v) + '%">' + fmt(m.v) + "</span></div></div>").join("") + "</div>"; };
/* UFO Stalker's own page in a frame. Nothing is copied from it. To take it out, delete this view and the row with the id cV. */
const LIVE = "https://ufostalker.com/";
const VIEW = {
  live() { return '<h2>Live reports</h2><p>This is the live map of <a href="' + LIVE + '" target="_blank" rel="noopener">UFO Stalker</a>, which shows cases of the Mutual UFO Network soon after they are filed. It loads straight from that site, so its reports are not part of the counts, types or hot spots on this map. They are unverified.</p><iframe class="live" src="' + LIVE + '" title="UFO Stalker live map" referrerpolicy="no-referrer" sandbox="allow-scripts allow-same-origin allow-popups allow-forms"></iframe>'; },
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
  ties() { const n = Object.entries(TIED).map(([k, a]) => [k, a.length]).sort((a, b) => b[1] - a[1]); return "<h2>Connections between entries</h2><p>" + TIES.length + " connections join " + n.length + " of the " + E.length + " entries. The most connected are " + n.slice(0, 5).map((q) => '<button class="in" type="button" data-k="' + q[0] + '">' + esc(BY[q[0]].n) + "</button> with " + q[1]).join(", ").replace(/, (?=[^,]*$)/, " and ") + '.</p><p class="note">Only connections that a source states are listed. The rest have none found yet, which doesn\'t mean that they have none.</p>' + D.tiek.map((g) => "<h3>" + g[1] + '</h3><div class="cols">' + TIES.map((t, i) => t[2] === g[0] ? bond(i) : "").join("") + "</div>").join(""); },
  method() { return $("#methodT").innerHTML; },
};
$$("[data-w]").forEach((b) => { b.onclick = () => wide(b.dataset.w); b.dataset.about = "w-" + b.dataset.w; }); $("#optb").dataset.about = "view";
function fold(m) { $("#key").classList.toggle("min", m); $("#fold").textContent = m ? "+" : "−"; }
$("#fold").onclick = () => { const m = !$("#key").classList.contains("min"); fold(m); if (!m && innerWidth < 1000) closeDet(); };
function views(o) { $("#opt").classList.toggle("open", o); $("#optb").classList.toggle("on", o); $("#optb").setAttribute("aria-expanded", o); }
$("#optb").onclick = () => { const o = !$("#opt").classList.contains("open"); if (o && innerWidth <= 820) closeDet(); views(o); };
$("#bases").innerHTML = CulpritsBasemaps.list.map((b) => '<label><input type="radio" name="bm" value="' + b[0] + '"' + (b[0] === "atlas" ? " checked" : "") + ">" + esc(b[1]) + "</label>").join("") + '<label data-about="flat"><input type="checkbox" id="flat">Flat map</label><label class="two" data-about="names"><input type="checkbox" id="names" checked>Place names</label>'; $("#names").onchange = (e) => setNames(e.target.checked);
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
