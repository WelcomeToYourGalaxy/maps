(function () {
"use strict";
const $ = (s) => document.querySelector(s);
const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const D = DATA, R = D.R, SECT = D.SECT, BUY = D.B, FAC = D.F, CN = D.CN, TT = D.T;
const fmt = (n) => Number(n).toLocaleString("en-US");
const money = (v, cur) => (cur ? cur + " " : "") + Number(v).toLocaleString("en-US", { maximumFractionDigits: 0 });
const SRC = { EU: ["EU tender awards", "Contract awards published in the EU's Tenders Electronic Daily by prison and probation services, 2016 to December 2026. Until 2020 this includes the United Kingdom's prisons."],
  UK: ["UK contract awards", "Contract awards on the UK government's Contracts Finder linked to prisons, probation, youth custody and immigration detention, 2015 to 2026."],
  CA: ["Canada contract disclosures", "Contracts over C$10,000 disclosed by the Correctional Service of Canada and the Parole Board of Canada."],
  AU: ["Australian contract records", "Contracts over A$10,000 disclosed by Queensland Corrective Services, and Australian federal contracts on AusTender tied to immigration detention or corrections, 2016 to 2026."],
  OP: ["Runs, built or financed a facility", "Companies named in official or press sources as running, building or financing a prison or immigration detention centre."] };
const SRCK = ["EU", "UK", "CA", "AU", "OP"];
const KIND = { prison: "Prison", immigration: "Immigration detention" };
const STAT = { current: "Running now", former: "Returned to the state", unknown: "Current status not checked" };
R.forEach((r, i) => { r.k = i; r.sec = r.sec || [14]; r.s = r.s || []; r.lc = r.n.toLowerCase(); r.b = r.b || []; r.C = r.C || []; r.op = r.op || []; });
const GRP = {}; R.forEach((r) => { if (r.g) (GRP[r.g] = GRP[r.g] || []).push(r.k); });
FAC.forEach((f, i) => { f.k = i; f.ck = f.co.map((nm) => { const r = R.find((x) => x.n === nm && (x.op || []).some((o) => o[0] === i)); return r ? r.k : -1; }); });
const SECT_TIP = {
  "Food & Commissary": "Food for prison kitchens, catering, and goods sold to people held inside.",
  "Healthcare": "Medicines, medical equipment and health or social-care services.",
  "Construction & Maintenance": "Building, design, engineering, repair and upkeep of prisons.",
  "Equipment & Supplies": "Furniture, clothing, bedding, tools, metal, paper and other goods.",
  "Technology & Telecom": "Computers, software, phones, radios and communication services.",
  "Security & Surveillance": "Security equipment and guarding, scanners, cameras and alarms.",
  "Transport": "Vehicles, fleet services, freight and couriers, and moving people in custody.",
  "Programmes, Education & Work": "Education, training, work, chaplaincy and resettlement services for people held.",
  "Prison & Detention Operators": "Companies that run, build or finance prisons or immigration detention centres, or hold contracts to operate them.",
  "Staffing & Business Services": "Staff agencies, consultants, translation and other business services.",
  "Financial Services": "Banking, payments, fleet leasing and insurance.",
  "Energy & Utilities": "Fuel, electricity, gas and heating.",
  "Cleaning & Waste": "Cleaning, laundry, pest control and waste.",
  "Community Supervision": "Halfway houses, electronic monitoring and other supervision outside prison walls.",
  "Other": "Contracts whose subject fits none of the other groups.",
};

/* ---------- colours matched to each basemap ---------- */
const PAL = {
  satellite: { ui: ["#4f7a52", "#b3d39a", "#0a120c"], card: "rgba(10,18,12,.94)", edge: "#2a3d2c", tint: "#e3ecd8", shade: ["#3c5e38", "#5c8452", "#80a86c", "#a8c78f", "#d3e2c0"], dot: "#0b130d", ln: "#e8efe0" },
  night:     { ui: ["#326c9f", "#95c6e4", "#06101c"], card: "rgba(8,16,26,.94)", edge: "#1d3147", tint: "#b9c8da", shade: ["#2c4466", "#4a6690", "#6d8bb8", "#8fa9cc", "#c2d2e6"], dot: "#06101c", ln: "#cfdbea" },
  outlines:  { ui: ["#4f6f8f", "#a9c4dc", "#0c1012"], card: "rgba(14,18,20,.94)", edge: "#2c3640", tint: "#e2e5e8", shade: ["#3a5168", "#56708a", "#7a90a8", "#9eb0c2", "#c9d3dc"], dot: "#0c1012", ln: "#e2e5e8" },
  atlas:     { ui: ["#3f6b45", "#a9c79a", "#0c140e"], card: "rgba(12,20,14,.94)", edge: "#2f4632", tint: null, shade: ["#c7cfb6", "#a3ae8a", "#7f8c66", "#5d6a48", "#3e4a30"], dot: "#f1e7d0", ln: "#2b2a24", light: true },
  hell:      { ui: ["#8e3a3e", "#e8aaa4", "#14080a"], card: "rgba(22,9,11,.94)", edge: "#4a2226", tint: "#efc4bd", shade: ["#7a1f26", "#a3393c", "#c4615f", "#dc928c", "#efc4bd"], dot: "#14080a", ln: "#f2dcd6" },
};
// fifteen sector colours, muted and earthy; no orange, yellow or neon
const SC_DARK = ["#bba590", "#9fcfbc", "#c2a79a", "#a9b8c9", "#8ea6d4", "#c6b6da", "#b4c69a", "#d79b97", "#c47f7f", "#88bfd1", "#cfb0c4", "#a3a08a", "#7fb8a4", "#a68bb5", "#958f84"];
const SC_LIGHT = ["#6e5644", "#2f6e5c", "#6a4a3e", "#4f5f72", "#34507f", "#5e4e7c", "#4c5b39", "#873a3a", "#7a2e2e", "#2a6178", "#7a4b64", "#5b5a40", "#1f5e4e", "#5a3f6a", "#5a5348"];
const SR_DARK = { EU: "#8ea6d4", UK: "#c6b6da", CA: "#9fcfbc", AU: "#b4c69a", OP: "#c47f7f" }, SR_LIGHT = { EU: "#34507f", UK: "#5e4e7c", CA: "#2f6e5c", AU: "#4c5b39", OP: "#7a2e2e" };
const hex = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
const mix = (a, b, t) => { if (!b) return a; const x = hex(a), y = hex(b); return "#" + x.map((v, i) => Math.round(v + (y[i] - v) * t).toString(16).padStart(2, "0")).join(""); };
let curBase = "satellite", P = PAL.satellite;
const tintT = { satellite: 0.12, night: 0.16, outlines: 0.1, hell: 0.2 };
const secCol = (i) => P.light ? SC_LIGHT[i] : mix(SC_DARK[i], P.tint, tintT[curBase] || 0);
const secSw = (i) => mix(SC_DARK[i], P.light ? null : P.tint, P.light ? 0 : (tintT[curBase] || 0));
const mainSrc = (r) => r.s.indexOf("OP") >= 0 ? "OP" : r.s[0];
const srcCol = (s, sw) => (P.light && !sw) ? SR_LIGHT[s] : SR_DARK[s];

/* ---------- state ---------- */
const allSec = () => new Set(SECT.map((_, i) => i));
const S = { sec: allSec(), src: new Set(SRCK), cc: "", q: "", ops: false, grp: false, sort: "nC", colour: "sector", shade: true, buyLines: true, grpLines: true, facLines: true, showFac: true, sel: null, selF: null, region: null, limit: 150 };
function pass(r) {
  if (!r.sec.some((s) => S.sec.has(s))) return false;
  if (!r.s.some((s) => S.src.has(s))) return false;
  if (S.cc && r.cc !== S.cc) return false;
  if (S.ops && r.s.indexOf("OP") < 0) return false;
  if (S.grp && !r.g) return false;
  if (S.q && r.lc.indexOf(S.q) < 0) return false;
  return true;
}
let SHOWN = R.slice();
const colOf = (r) => S.colour === "source" ? srcCol(mainSrc(r)) : secCol(r.sec[0]);
const swatchOf = (r) => S.colour === "source" ? srcCol(mainSrc(r), 1) : secSw(r.sec[0]);
const radOf = (r) => 2.1 + 1.45 * Math.log10(1 + r.nC);

/* ---------- map ---------- */
let map = null, ready = false, proj = "globe";
const FC = (f) => ({ type: "FeatureCollection", features: f });
function panelRight() { try { const r = $("#key").getBoundingClientRect(); if (r.width && r.right < innerWidth * 0.6) return r.right + 10; } catch (e) {} return 0; }
function rightBox() { try { const r = $("#rcol").getBoundingClientRect(); if (r.width && r.left > innerWidth * 0.5) return innerWidth - r.left + 10; } catch (e) {} return 0; }
const BM = CulpritsBasemaps.create("map", { initial: "satellite", projection: "globe", center: [8, 40], zoom: 1.6,
  onApply: (k) => { curBase = k; P = PAL[k] || PAL.satellite; const rs = document.documentElement.style; rs.setProperty("--accent", P.ui[0]); rs.setProperty("--accent-hi", P.ui[1]); rs.setProperty("--bg", P.ui[2]); rs.setProperty("--card", P.card); rs.setProperty("--line", P.edge);
    if (ready) { order(); paint(); buildKey(); buildLeg(); if (S.sel != null) openCo(S.sel); else if (S.selF != null) openFac(S.selF); else if (S.region) openRegion(S.region); } },
  onReady: () => init() });
map = BM.maplibre; window._map = map;
map.addControl(new maplibregl.NavigationControl({ showCompass: false }), "bottom-right");
map.once("idle", () => { const a = map.getContainer().querySelector(".maplibregl-ctrl-attrib"); if (a) { a.classList.remove("maplibregl-compact-show"); a.removeAttribute("open"); } });
function home(dur) {
  const L = panelRight(), Rr = rightBox();
  map.flyTo({ center: [-28, 47], zoom: proj === "globe" ? 2.05 : 1.7, padding: { left: L, right: Rr, top: 0, bottom: 0 }, duration: dur == null ? 1200 : dur });
}
const FREE = (ll, z) => ({ center: new maplibregl.LngLat(Math.max(-540, Math.min(540, ll.lng)), Math.max(-89, Math.min(89, ll.lat))), zoom: z });
function freeFlat() { try { map.setTransformConstrain(proj === "mercator" ? FREE : null); } catch (e) {} }
const IDS = [];
function order() { const st = map.getStyle(); if (!st) return; const mine = new Set(IDS); const first = st.layers.find((l) => !mine.has(l.id) && (l.type === "symbol" || l.id === "labels")); IDS.forEach((id) => { if (map.getLayer(id)) map.moveLayer(id, first ? first.id : undefined); }); }
const BOUND_URL = "https://welcometoyourgalaxy.github.io/culprits/data/boundaries.geojson";
const SHADE_EXPR = () => ["match", ["coalesce", ["feature-state", "b"], -1], 0, P.shade[0], 1, P.shade[1], 2, P.shade[2], 3, P.shade[3], 4, P.shade[4], "rgba(0,0,0,0)"];
const STROKE = () => ["case", ["==", ["get", "p"], 1], P.dot, ["get", "c"]];
const ZR = (plus) => ["interpolate", ["linear"], ["zoom"]].concat([[1, 0.55], [2.5, 0.75], [4, 0.95], [6, 1.25], [9, 1.7]].flatMap(([z, m]) => [z, ["+", plus, ["*", ["get", "r"], m]]]));
function addLayers() {
  const T = (spec) => { map.addLayer(spec); IDS.push(spec.id); };
  map.addSource("cty", { type: "geojson", data: BOUND_URL, promoteId: "iso3" });
  T({ id: "cty-fill", type: "fill", source: "cty", paint: { "fill-color": SHADE_EXPR(), "fill-opacity": 0.34 } });
  T({ id: "cty-hi", type: "line", source: "cty", filter: ["==", ["get", "iso3"], ""], paint: { "line-color": "#f0ece4", "line-width": 1.4 } });
  map.addSource("lines", { type: "geojson", data: FC([]) });
  T({ id: "lines", type: "line", source: "lines", layout: { "line-cap": "round" }, paint: { "line-color": ["get", "c"], "line-width": ["get", "w"], "line-opacity": ["get", "o"], "line-dasharray": [2, 1.2] } });
  map.addSource("buy", { type: "geojson", data: FC([]) });
  T({ id: "buy", type: "circle", source: "buy", paint: { "circle-radius": 3.2, "circle-color": "rgba(0,0,0,0)", "circle-stroke-color": P.ln, "circle-stroke-width": 1.2, "circle-stroke-opacity": 0.9 } });
  map.addSource("co", { type: "geojson", data: FC([]) });
  T({ id: "co", type: "circle", source: "co", paint: { "circle-color": ["case", ["==", ["get", "p"], 1], ["get", "c"], "rgba(0,0,0,0)"], "circle-radius": ZR(0), "circle-opacity": 0.9,
      "circle-stroke-color": STROKE(), "circle-stroke-width": ["interpolate", ["linear"], ["zoom"], 2, ["case", ["==", ["get", "p"], 1], 0.3, 1.0], 6, ["case", ["==", ["get", "p"], 1], 0.8, 1.6]], "circle-stroke-opacity": ["case", ["==", ["get", "p"], 1], 0.85, 0.6] } });
  map.addSource("fac", { type: "geojson", data: FC([]) });
  T({ id: "fac", type: "circle", source: "fac", paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 4, 5, 7, 9, 10], "circle-color": P.dot, "circle-opacity": 0.85,
      "circle-stroke-color": ["get", "c"], "circle-stroke-width": ["interpolate", ["linear"], ["zoom"], 1, 1.6, 6, 2.6] } });
  T({ id: "fac-core", type: "circle", source: "fac", paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 1.3, 5, 2.2, 9, 3.2], "circle-color": ["get", "c"] } });
  map.addSource("sel", { type: "geojson", data: FC([]) });
  T({ id: "sel-ring", type: "circle", source: "sel", paint: { "circle-color": "rgba(0,0,0,0)", "circle-radius": ZR(5), "circle-stroke-color": P.ln, "circle-stroke-width": 1.6 } });
}
const facCol = (f) => f.k === "immigration" ? (P.light ? "#5e4e7c" : mix("#c6b6da", P.tint, 0.1)) : (P.light ? "#7a2e2e" : mix("#d79b97", P.tint, 0.1));
function paint() {
  if (!ready) return;
  const f = SHOWN.map((r) => ({ type: "Feature", properties: { k: r.k, c: colOf(r), r: radOf(r), p: r.lo === "country" ? 0 : 1 }, geometry: { type: "Point", coordinates: [r.x, r.y] } }));
  f.sort((a, b) => a.properties.r - b.properties.r);
  map.getSource("co").setData(FC(f));
  map.getSource("fac").setData(FC(S.showFac && S.src.has("OP") ? FAC.map((x) => ({ type: "Feature", properties: { k: x.k, c: facCol(x) }, geometry: { type: "Point", coordinates: [x.x, x.y] } })) : []));
  map.setPaintProperty("co", "circle-stroke-color", STROKE()); map.setPaintProperty("fac", "circle-color", P.dot);
  map.setPaintProperty("sel-ring", "circle-stroke-color", P.ln); map.setPaintProperty("buy", "circle-stroke-color", P.ln);
  map.setPaintProperty("cty-fill", "fill-color", SHADE_EXPR()); map.setLayoutProperty("cty-fill", "visibility", S.shade ? "visible" : "none");
  shadeRegions(); drawLines();
}
const bandOf = (n) => n >= 500 ? 4 : n >= 100 ? 3 : n >= 30 ? 2 : n >= 5 ? 1 : n >= 1 ? 0 : -1;
let REGN = {};
const ISO3 = {}; // ISO2 -> ISO3 filled from the boundary file once loaded
function shadeRegions() {
  REGN = {}; SHOWN.forEach((r) => { REGN[r.cc] = (REGN[r.cc] || 0) + 1; });
  Object.keys(ISO3).forEach((c2) => { try { map.setFeatureState({ source: "cty", id: ISO3[c2] }, { b: bandOf(REGN[c2] || 0) }); } catch (e) {} });
}
function arc(a, b) {
  let l1 = a[0], l2 = b[0]; while (l2 - l1 > 180) l2 -= 360; while (l2 - l1 < -180) l2 += 360;
  const dx = l2 - l1, dy = b[1] - a[1], d = Math.hypot(dx, dy);
  if (d < 0.02) return null;
  const mx = (l1 + l2) / 2, my = (a[1] + b[1]) / 2, k = Math.min(0.25, 0.1 + d / 900), cx = mx - dy * k, cy = my + dx * k;
  const n = Math.max(8, Math.min(60, Math.round(d * 1.5))), out = [];
  for (let i = 0; i <= n; i++) { const t = i / n, u = 1 - t; out.push([u * u * l1 + 2 * u * t * cx + t * t * l2, Math.max(-84, Math.min(84, u * u * a[1] + 2 * u * t * cy + t * t * b[1]))]); }
  return out;
}
function drawLines() {
  if (!ready) return;
  const f = [], bpts = [], vis = new Set(SHOWN.map((r) => r.k));
  const add = (a, b, strong) => { const g = arc(a, b); if (g) f.push({ type: "Feature", properties: { c: P.ln, w: strong ? 1.4 : 0.6, o: strong ? 0.8 : 0.3 }, geometry: { type: "LineString", coordinates: g } }); };
  if (S.grpLines) Object.values(GRP).forEach((ks) => { const v = ks.filter((k) => vis.has(k)); for (let i = 1; i < v.length; i++) add([R[v[0]].x, R[v[0]].y], [R[v[i]].x, R[v[i]].y], S.sel != null && (v[0] === S.sel || v[i] === S.sel)); });
  if (S.facLines && S.showFac && S.src.has("OP")) FAC.forEach((x) => x.ck.forEach((k) => { if (k >= 0 && vis.has(k)) add([R[k].x, R[k].y], [x.x, x.y], S.sel === k || S.selF === x.k); }));
  if (S.buyLines && S.sel != null) { const r = R[S.sel]; r.b.forEach(([bi]) => { const b = BUY[bi]; if (b && b[2] != null) { add([r.x, r.y], [b[2], b[3]], true); bpts.push({ type: "Feature", properties: {}, geometry: { type: "Point", coordinates: [b[2], b[3]] } }); } }); }
  map.getSource("lines").setData(FC(f)); map.getSource("buy").setData(FC(bpts));
}
function setSel(k, fk) {
  S.sel = k == null ? null : k; S.selF = fk == null ? null : fk;
  const pts = [];
  if (S.sel != null) pts.push({ type: "Feature", properties: { r: radOf(R[S.sel]) }, geometry: { type: "Point", coordinates: [R[S.sel].x, R[S.sel].y] } });
  if (S.selF != null) pts.push({ type: "Feature", properties: { r: 3 }, geometry: { type: "Point", coordinates: [FAC[S.selF].x, FAC[S.selF].y] } });
  map.getSource("sel").setData(FC(pts)); drawLines();
}

/* ---------- tooltip ---------- */
const tt = $("#ttip");
function tip(html, x, y) { if (!html) { tt.style.display = "none"; return; } tt.innerHTML = html; tt.style.display = "block"; const r = tt.getBoundingClientRect(); let L = x + 14, T = y + 12; if (L + r.width > innerWidth - 6) L = x - r.width - 12; if (T + r.height > innerHeight - 6) T = y - r.height - 10; tt.style.left = L + "px"; tt.style.top = T + "px"; }
const QM = (t) => '<span class="qm" data-tip="' + esc(t) + '">?</span>';
document.addEventListener("mouseover", (e) => { const q = e.target.closest && e.target.closest("[data-tip]"); if (q) tip('<span class="mute">' + esc(q.dataset.tip) + "</span>", e.clientX, e.clientY); });
document.addEventListener("mouseout", (e) => { if (e.target.closest && e.target.closest("[data-tip]")) tip(null); });

/* ---------- filtering and panel ---------- */
function apply(noPaint) { SHOWN = R.filter(pass); if (!noPaint) paint(); buildList(); buildCounts(); lede2(); }
function lede2() {
  $("#lede2").innerHTML = (SHOWN.length === R.length ? "Showing all " + fmt(R.length) + " companies" : "Showing <b style='color:#f0ece4;font-weight:400'>" + fmt(SHOWN.length) + "</b> of " + fmt(R.length) + " companies") + " and " + FAC.length + " privately run facilities. " +
    "Coverage: the prison systems searched here hold roughly 5% of the world's prisoners, and even there only contracts large enough to be published appear. China, Brazil, India, Russia and Turkey, among the largest prison systems, publish nothing that could be collected in bulk. " + fmt(R.filter((r) => r.lo === "country" && r.cc === "CA").length) + " of the " + fmt(R.filter((r) => r.cc === "CA").length) + " Canadian companies have no address in the records, so they appear as rings spread across Canada. For the United States see <a href='prison_industry.html' target='_blank' rel='noopener'>The Captive Market</a>.";
}
const VIEWS = [
  ["Everything", () => {}],
  ["Prison and detention operators", () => { S.ops = true; }, "Companies named as running, building or financing a prison or detention centre."],
  ["Multinational groups", () => { S.grp = true; }, "Companies that belong to a group with entities in more than one place on the map, such as Sodexo, Serco or G4S."],
  ["Healthcare", () => { S.sec = new Set([1]); }], ["Food", () => { S.sec = new Set([0]); }], ["Technology & Telecom", () => { S.sec = new Set([4]); }],
  ["Security & Surveillance", () => { S.sec = new Set([5]); }], ["Programmes & Work", () => { S.sec = new Set([7]); }],
];
function resetF() { S.sec = allSec(); S.src = new Set(SRCK); S.cc = ""; S.q = ""; S.ops = false; S.grp = false; S.limit = 150; }
const cnt = (fn) => R.reduce((n, r) => n + (fn(r) ? 1 : 0), 0);
const TOT = { sec: SECT.map((_, i) => cnt((r) => r.sec.indexOf(i) >= 0)), src: Object.fromEntries(SRCK.map((s) => [s, cnt((r) => r.s.indexOf(s) >= 0)])), ops: cnt((r) => r.s.indexOf("OP") >= 0), grp: cnt((r) => !!r.g) };
const CCOUNT = {}; R.forEach((r) => { CCOUNT[r.cc] = (CCOUNT[r.cc] || 0) + 1; });
function buildKey() {
  const ccs = Object.keys(CCOUNT).sort((a, b) => (CN[a] || a).localeCompare(CN[b] || b));
  $("#keyBody").innerHTML =
    '<div class="psec">Quick views' + QM("Each button clears the filters and shows one slice of the map.") + "</div>" +
    '<div class="views">' + VIEWS.map((v, i) => '<button class="btn" data-view="' + i + '"' + (v[2] ? ' data-tip="' + esc(v[2]) + '"' : "") + ">" + esc(v[0]) + "</button>").join("") + "</div>" +
    '<div class="psec">Find a company</div><input id="q" class="inp" type="search" placeholder="Type a name, e.g. Sodexo" value="' + esc(S.q) + '">' +
    '<div class="shown" id="shownLine"></div><div id="flist" class="scroll"></div>' +
    '<div class="psec">Where it is based</div><select id="ccSel" class="subsel"><option value="">Every country (' + Object.keys(CCOUNT).length + ")</option>" + ccs.map((c) => '<option value="' + c + '"' + (S.cc === c ? " selected" : "") + ">" + esc(CN[c] || c) + " (" + fmt(CCOUNT[c]) + ")</option>").join("") + "</select>" +
    '<div class="psec">What they sell' + QM("Worked out from each contract's subject code or description. A company's dot takes the colour of the group most of its contracts fall in; it shows when any of its groups is on.") + '<span class="lnk" data-all="1">all</span><span class="lnk" data-none="1">none</span></div><div class="fchips" id="secChips"></div>' +
    '<div class="psec">Found in' + QM("Which public record names the company. Some appear in more than one.") + '</div><div id="srcBox"></div>' +
    '<div class="psec">Only…</div><div id="flagBox"></div>' +
    '<div style="margin:14px 0 6px"><button class="btn" id="resetBtn">Clear all filters</button></div>';
  $("#q").addEventListener("input", (e) => { S.q = e.target.value.trim().toLowerCase(); S.limit = 150; apply(); });
  $("#ccSel").addEventListener("change", (e) => { S.cc = e.target.value; S.limit = 150; apply(); });
  $("#resetBtn").onclick = () => { resetF(); buildKey(); apply(); };
  document.querySelectorAll("[data-view]").forEach((b) => b.onclick = () => { resetF(); VIEWS[+b.dataset.view][1](); buildKey(); apply(); });
  document.querySelector("[data-all]").onclick = () => { S.sec = allSec(); apply(); };
  document.querySelector("[data-none]").onclick = () => { S.sec = new Set(); apply(); };
  buildCounts(); buildList();
}
function chip(on, label, n, sw, data, tipTxt) { return '<span class="fc' + (on ? " on" : "") + '" ' + data + (tipTxt ? ' data-tip="' + esc(tipTxt) + '"' : "") + ">" + (sw ? '<span class="sw" style="background:' + sw + '"></span>' : "") + esc(label) + ' <span class="n">' + fmt(n) + "</span></span>"; }
const tg = (set, v) => { if (set.has(v)) set.delete(v); else set.add(v); };
function buildCounts() {
  if (!$("#secChips")) return;
  $("#secChips").innerHTML = SECT.map((s, i) => chip(S.sec.has(i), s, TOT.sec[i], secSw(i), 'data-sec="' + i + '"', SECT_TIP[s])).join("");
  $("#srcBox").innerHTML = SRCK.map((s) => '<label class="chk" data-tip="' + esc(SRC[s][1]) + '"><input type="checkbox" data-src="' + s + '"' + (S.src.has(s) ? " checked" : "") + "> " + esc(SRC[s][0]) + ' <span class="n">' + fmt(TOT.src[s]) + "</span></label>").join("");
  $("#flagBox").innerHTML = '<label class="chk"><input type="checkbox" data-flag="ops"' + (S.ops ? " checked" : "") + '> Companies that run, built or financed a facility <span class="n">' + TOT.ops + "</span></label>" +
    '<label class="chk"><input type="checkbox" data-flag="grp"' + (S.grp ? " checked" : "") + '> Members of a multinational group <span class="n">' + TOT.grp + "</span></label>";
  document.querySelectorAll("[data-sec]").forEach((e) => e.onclick = () => { tg(S.sec, +e.dataset.sec); apply(); });
  document.querySelectorAll("[data-src]").forEach((e) => e.onchange = () => { tg(S.src, e.dataset.src); apply(); });
  document.querySelectorAll("[data-flag]").forEach((e) => e.onchange = () => { S[e.dataset.flag] = e.checked; apply(); });
  buildLeg();
}
const MXEUR = { EUR: 1, GBP: 1.17, CAD: 0.68, AUD: 0.61, HUF: 0.0025, PLN: 0.23, RON: 0.2, SEK: 0.088, CZK: 0.04, DKK: 0.134, NOK: 0.085, BGN: 0.51, CHF: 1.05, ISK: 0.0067, USD: 0.92 }; // rough rates, used only to sort
const mxv = (r) => r.mx ? r.mx[0] * (MXEUR[r.mx[1]] || 0) : 0;
const SORTS = { nC: ["Number of contracts", (a, b) => b.nC - a.nC || a.n.localeCompare(b.n)], mx: ["Largest contract (rough euros)", (a, b) => mxv(b) - mxv(a) || b.nC - a.nC], az: ["Name", (a, b) => a.n.localeCompare(b.n)], cc: ["Country", (a, b) => (CN[a.cc] || "").localeCompare(CN[b.cc] || "") || b.nC - a.nC] };
const rowVal = (r) => S.sort === "mx" ? (r.mx ? money(r.mx[0], r.mx[1]) : "") : S.sort === "cc" ? esc(CN[r.cc] || r.cc) : r.s.indexOf("OP") >= 0 && !r.nC ? "runs a facility" : fmt(r.nC) + (r.nC === 1 ? " contract" : " contracts");
const rowsHtml = (list) => list.map((r) => '<div class="fi" data-co="' + r.k + '"><span class="sw" style="background:' + swatchOf(r) + '"></span><span class="nm">' + esc(r.n) + '</span><span class="v">' + rowVal(r) + "</span></div>").join("");
function buildList() {
  if (!$("#flist")) return;
  const list = SHOWN.slice().sort(SORTS[S.sort][1]);
  $("#shownLine").innerHTML = "<b>" + fmt(list.length) + "</b> shown, sorted by <select id='sortSel'>" + Object.keys(SORTS).map((k) => '<option value="' + k + '"' + (k === S.sort ? " selected" : "") + ">" + SORTS[k][0] + "</option>").join("") + "</select>";
  $("#sortSel").onchange = (e) => { S.sort = e.target.value; buildList(); };
  $("#flist").innerHTML = rowsHtml(list.slice(0, S.limit)) + (list.length > S.limit ? '<div class="more" id="moreBtn">Show ' + Math.min(300, list.length - S.limit) + " more of " + fmt(list.length - S.limit) + "</div>" : "");
  const m = $("#moreBtn"); if (m) m.onclick = () => { S.limit += 300; buildList(); };
}
document.addEventListener("click", (e) => {
  const c = e.target.closest && e.target.closest("[data-co]"); if (c) { e.preventDefault(); openCo(+c.dataset.co); fly([R[+c.dataset.co].x, R[+c.dataset.co].y]); return; }
  const f = e.target.closest && e.target.closest("[data-fac]"); if (f) { e.preventDefault(); openFac(+f.dataset.fac); fly([FAC[+f.dataset.fac].x, FAC[+f.dataset.fac].y]); }
});
function fly(ll) { map.flyTo({ center: ll, zoom: Math.max(map.getZoom(), 4.5), padding: { left: panelRight(), right: 0, top: 0, bottom: 0 }, duration: 900 }); }

/* ---------- right column and legend ---------- */
function buildTr() {
  $("#trBody").innerHTML = '<div class="bases" style="margin-top:6px">' + CulpritsBasemaps.list.map((b) => '<label><input type="radio" name="bm" value="' + b[0] + '"' + (b[0] === BM.current() ? " checked" : "") + "> " + esc(b[1]) + "</label>").join("") + "</div>" +
    '<div class="psec">View</div><div class="seg"><button class="btn' + (proj === "globe" ? " on" : "") + '" data-proj="globe">Globe</button><button class="btn' + (proj === "mercator" ? " on" : "") + '" data-proj="mercator">Flat</button></div>' +
    '<div class="psec">Colour the dots by</div><div class="seg">' + [["sector", "What they sell"], ["source", "Where they were found"]].map(([k, l]) => '<button class="btn' + (S.colour === k ? " on" : "") + '" data-colour="' + k + '">' + l + "</button>").join("") + "</div>";
  document.querySelectorAll("input[name=bm]").forEach((i) => i.onchange = () => BM.set(i.value));
  document.querySelectorAll("[data-proj]").forEach((b) => b.onclick = () => { proj = b.dataset.proj; map.setProjection({ type: proj }); freeFlat(); buildTr(); });
  document.querySelectorAll("[data-colour]").forEach((b) => b.onclick = () => { S.colour = b.dataset.colour; buildTr(); paint(); buildLeg(); buildList(); });
}
function buildLeg() {
  let h = "";
  if (S.colour === "sector") h += '<div class="mute" style="font-size:11.4px;margin:2px 0 3px">Dot colour: what the company sells. Click to hide or show.</div>' + SECT.map((s, i) => '<div class="li' + (S.sec.has(i) ? "" : " off") + '" data-lsec="' + i + '" data-tip="' + esc(SECT_TIP[s]) + '"><span class="sw" style="background:' + secSw(i) + '"></span>' + esc(s) + '<span class="n">' + fmt(TOT.sec[i]) + "</span></div>").join("");
  else h += '<div class="mute" style="font-size:11.4px;margin:2px 0 3px">Dot colour: the record the company was found in.</div>' + SRCK.map((s) => '<div class="li' + (S.src.has(s) ? "" : " off") + '" data-lsrc="' + s + '" data-tip="' + esc(SRC[s][1]) + '"><span class="sw" style="background:' + srcCol(s, 1) + '"></span>' + esc(SRC[s][0]) + '<span class="n">' + fmt(TOT.src[s]) + "</span></div>").join("");
  h += '<div class="psec" style="margin-top:10px">Ringed points: privately run facilities</div>' +
    '<div class="li"><span class="sw" style="background:transparent;box-shadow:0 0 0 2px ' + facCol({ k: "prison" }) + '"></span>Prison<span class="n">' + FAC.filter((f) => f.k === "prison").length + "</span></div>" +
    '<div class="li"><span class="sw" style="background:transparent;box-shadow:0 0 0 2px ' + facCol({ k: "immigration" }) + '"></span>Immigration detention<span class="n">' + FAC.filter((f) => f.k === "immigration").length + "</span></div>";
  const sz = [[1, "1"], [10, "10"], [100, "100"], [1000, "1,000"]];
  h += '<div class="psec" style="margin-top:10px">Dot size: number of contracts' + QM("Contracts or award notices that name the company. Values are not compared, because the records use different currencies and some give only a notice total shared by several winners.") + "</div>" +
    '<div class="sizes">' + sz.map(([v, l]) => { const d = 2 * (2.1 + 1.45 * Math.log10(1 + v)) * 1.05; return "<span><i style='width:" + d + "px;height:" + d + "px'></i>" + l + "</span>"; }).join("") + "</div>" +
    '<div class="psec" style="margin-top:10px">Layers</div>' +
    '<label class="chk" data-tip="Shades each country by how many of the companies now shown are based there."><input type="checkbox" id="shadeChk"' + (S.shade ? " checked" : "") + "> Shade by number of companies</label>" +
    '<div class="ramp">' + P.shade.map((c) => '<span style="background:' + c + ';opacity:.8"></span>').join("") + '</div><div class="rlab"><span>1–4</span><span>5–29</span><span>30–99</span><span>100–499</span><span>500+</span></div>' +
    '<label class="chk"><input type="checkbox" id="facChk"' + (S.showFac ? " checked" : "") + "> Privately run facilities</label>" +
    '<label class="chk" data-tip="Joins each facility to the companies that run, built or financed it."><input type="checkbox" id="facLnChk"' + (S.facLines ? " checked" : "") + "> Lines from companies to their facilities</label>" +
    '<label class="chk" data-tip="Joins companies that belong to the same multinational group, such as the Sodexo or Serco companies in different countries."><input type="checkbox" id="grpChk"' + (S.grpLines ? " checked" : "") + "> Lines within multinational groups</label>" +
    '<label class="chk" data-tip="When a company box is open, lines run to the prison services that bought from it, ringed at the town of each buyer."><input type="checkbox" id="buyChk"' + (S.buyLines ? " checked" : "") + "> Lines to the open company's buyers</label>" +
    '<div class="psec" style="margin-top:10px">Where the dot sits</div>' +
    '<div class="li"><span class="sw" style="background:' + secSw(3) + '"></span>Solid: at the postcode or town in the record<span class="n">' + fmt(R.filter((r) => r.lo !== "country").length) + '</span></div>' +
    '<div class="li"><span class="sw" style="background:transparent;box-shadow:0 0 0 1.5px ' + secSw(3) + '"></span>Ring: no address in the record<span class="n">' + fmt(R.filter((r) => r.lo === "country").length) + '</span></div>' +
    '<p class="mute" style="font-size:11.2px;margin:6px 0 0;line-height:1.45">Rings are spread across their country for counting; a ring is not an address. Most are Canadian: ' + fmt(R.filter((r) => r.lo === "country" && r.cc === "CA").length) + ' of the ' + fmt(R.filter((r) => r.cc === "CA").length) + ' Canadian companies have no postal code in the federal contract records or in Canada\'s federal corporations registry. Facilities sit at their town.</p>';
  $("#legBody").innerHTML = h;
  document.querySelectorAll("[data-lsec]").forEach((e) => e.onclick = () => { tg(S.sec, +e.dataset.lsec); apply(); });
  document.querySelectorAll("[data-lsrc]").forEach((e) => e.onclick = () => { tg(S.src, e.dataset.lsrc); apply(); });
  $("#shadeChk").onchange = (e) => { S.shade = e.target.checked; paint(); };
  $("#facChk").onchange = (e) => { S.showFac = e.target.checked; paint(); };
  $("#facLnChk").onchange = (e) => { S.facLines = e.target.checked; drawLines(); };
  $("#grpChk").onchange = (e) => { S.grpLines = e.target.checked; drawLines(); };
  $("#buyChk").onchange = (e) => { S.buyLines = e.target.checked; drawLines(); };
}

/* ---------- boxes ---------- */
const shortUrl = (u) => { try { const x = new URL(u); return x.hostname.replace(/^www\./, ""); } catch (e) { return u; } };
const link = (u, l) => '<a href="' + esc(u) + '" target="_blank" rel="noopener">' + esc(l || shortUrl(u)) + "</a>";
const cLink = (src, id) => src === "EU" ? "https://ted.europa.eu/en/notice/-/detail/" + id : src === "UK" ? "https://www.contractsfinder.service.gov.uk/Notice/" + id : src === "AU" ? (String(id).indexOf("CN:") === 0 ? "https://api.tenders.gov.au/ocds/findById/" + String(id).slice(3) : "https://www.data.qld.gov.au/dataset/contract-disclosure-for-queensland-corrective-services") : "https://search.open.canada.ca/contracts/record/" + id;
function dragable() {
  const det = $("#det"), grip = $("#detGrip"); let sx, sy, ox, oy, on = false;
  grip.addEventListener("pointerdown", (e) => { on = true; const r = det.getBoundingClientRect(); sx = e.clientX; sy = e.clientY; ox = r.left; oy = r.top; det.style.transform = "none"; det.style.left = ox + "px"; det.style.top = oy + "px"; e.preventDefault(); });
  document.addEventListener("pointermove", (e) => { if (!on) return; det.style.left = ox + e.clientX - sx + "px"; det.style.top = oy + e.clientY - sy + "px"; });
  document.addEventListener("pointerup", () => { on = false; });
}
function showDet(html) { const d = $("#det"); $("#detBody").innerHTML = html; d.classList.add("open"); d.scrollTop = 0; }
function closeDet() { const d = $("#det"); d.classList.remove("open"); d.style.transform = ""; d.style.left = ""; d.style.top = ""; S.region = null; setSel(null, null); hiRegion(null); }
$("#detX").onclick = closeDet;
document.addEventListener("keydown", (e) => { if (e.key === "Escape") { if ($(".page.open")) document.querySelectorAll(".page").forEach((p) => p.classList.remove("open")); else closeDet(); } });
const LOC = { registry: "placed at the postal code of its registered office in Canada's federal corporations registry", postcode: "placed at its postcode", town: "placed at its town", facility: "placed at the facility it runs", country: "no address in the record, so placed in its country for counting" };
function facRow(f, role) { return '<div class="fi" data-fac="' + f.k + '"><span class="sw" style="background:transparent;box-shadow:0 0 0 2px ' + facCol(f) + '"></span><span class="nm">' + esc(f.n) + (role ? '<br><span class="mute" style="font-size:11.5px">' + esc(role) + "</span>" : "") + '</span><span class="v">' + esc(CN[f.cc] || f.cc) + "</span></div>"; }
function openCo(k) {
  const r = R[k]; S.region = null; setSel(k, null); hiRegion(null);
  const place = [r.ci, CN[r.cc] || r.cc].filter(Boolean).join(", ");
  let h = '<div class="hp-k">' + esc(r.sec.map((i) => SECT[i]).join(" · ")) + "</div><h3>" + esc(r.n) + '</h3><div class="hp-sub">' + esc(place) + ' · <span class="mute">' + esc(LOC[r.lo] || "") + "</span></div>";
  h += '<div class="flags">' + r.s.map((s) => '<span class="flag' + (s === "OP" ? " hot" : "") + '" data-tip="' + esc(SRC[s][1]) + '">' + esc(SRC[s][0]) + "</span>").join("") + (r.g ? '<span class="flag" data-tip="Grouped by name with other companies of the same multinational on this map.">' + esc(r.g) + " group</span>" : "") + "</div>";
  if (r.op.length) h += '<div class="hp-h">Facilities it runs, built or financed</div><div class="rlist scroll" style="max-height:none">' + r.op.map(([fi, role]) => facRow(FAC[fi], role)).join("") + "</div>";
  if (r.nC) {
    const yrs = r.y0 ? (r.y0 === r.y1 ? r.y0 : r.y0 + "–" + r.y1) : "";
    h += '<div class="hp-h">Contracts with prison and detention services</div><p>' + fmt(r.nC) + (r.nC === 1 ? " contract or award notice" : " contracts or award notices") + (yrs ? ", " + yrs : "") + ".";
    if (r.mx) h += " Largest single contract in the records: " + money(r.mx[0], r.mx[1]) + ".";
    h += "</p>";
    if (r.b.length) h += '<p class="m" style="margin-bottom:2px">Bought by</p><div class="chips">' + r.b.slice(0, 12).map(([bi, n]) => '<span class="nolink" data-tip="' + esc(CN[BUY[bi][1]] || "") + '">' + esc(BUY[bi][0].length > 70 ? BUY[bi][0].slice(0, 68) + "…" : BUY[bi][0]) + (n > 1 ? " (" + n + ")" : "") + "</span>").join("") + (r.b.length > 12 ? '<span class="nolink">and ' + (r.b.length - 12) + " more</span>" : "") + "</div>";
    h += '<p class="m" style="margin-bottom:2px">' + (r.nC > r.C.length ? "The " + r.C.length + " most recent" : "Each one") + '</p><table class="kv">' + r.C.map((c) => {
      const val = c[3] ? (c[7] > 1 ? "notice total " : "") + money(c[3], c[4]) : "";
      return "<tr><th>" + esc(c[0]) + "</th><td>" + link(cLink(c[6], c[5]), TT[c[1]] || "(no title)") + '<div class="mute" style="font-size:11.6px">' + esc(BUY[c[2]] ? BUY[c[2]][0] : "") + (val ? " · " + esc(val) : "") + (c[7] > 1 ? " · " + c[7] + " winners named" : "") + "</div></td></tr>";
    }).join("") + "</table>";
  }
  if (r.g && GRP[r.g] && GRP[r.g].length > 1) h += '<div class="hp-h">Other ' + esc(r.g) + ' companies on the map</div><div class="chips">' + GRP[r.g].filter((x) => x !== k).map((x) => '<span data-co="' + x + '">' + esc(R[x].n) + " · " + esc(CN[R[x].cc] || R[x].cc) + "</span>").join("") + "</div>";
  h += '<div class="foot">' + r.s.filter((s) => s !== "OP").map((s) => SRC[s][0]).join(", ") + (r.s.indexOf("OP") >= 0 ? (r.s.length > 1 ? "; " : "") + "facility sources are listed in each facility's box" : "") + ". Click a contract title to open the official record.</div>";
  showDet(h);
}
function openFac(fi) {
  const f = FAC[fi]; S.region = null; setSel(null, fi); hiRegion(null);
  let h = '<div class="hp-k">' + esc(KIND[f.k]) + " · " + esc(STAT[f.s]) + "</div><h3>" + esc(f.n) + '</h3><div class="hp-sub">' + esc(f.t) + ", " + esc(CN[f.cc] || f.cc) + ' · <span class="mute">placed at its town</span></div>';
  h += "<p>" + esc(f.no) + "</p>";
  h += '<div class="hp-h">Companies involved</div><div class="rlist scroll" style="max-height:none">' + f.co.map((nm, i) => { const k = f.ck[i]; const role = k >= 0 ? (R[k].op.find((o) => o[0] === fi) || [0, ""])[1] : ""; return '<div class="fi"' + (k >= 0 ? ' data-co="' + k + '"' : "") + '><span class="nm">' + esc(nm) + '<br><span class="mute" style="font-size:11.5px">' + esc(role) + "</span></span></div>"; }).join("") + "</div>";
  h += '<div class="hp-h">Sources</div>' + f.src.map((u) => '<div class="src">' + link(u, shortUrl(u)) + "</div>").join("");
  showDet(h);
}
function hiRegion(c2) { map.setFilter("cty-hi", ["==", ["get", "iso3"], c2 && ISO3[c2] ? ISO3[c2] : ""]); }
function openRegion(c2) {
  setSel(null, null); S.region = c2; hiRegion(c2);
  const all = R.filter((r) => r.cc === c2), sh = all.filter(pass).sort(SORTS.nC[1]), facs = FAC.filter((f) => f.cc === c2), buys = BUY.map((b, i) => [b, i]).filter(([b]) => b[1] === c2);
  let h = '<div class="hp-k">Country</div><h3>' + esc(CN[c2] || c2) + '</h3><div class="hp-sub">' + fmt(all.length) + " " + (all.length === 1 ? "company is" : "companies are") + " based here" + (sh.length !== all.length ? "; " + fmt(sh.length) + " match the current filters" : "") + (buys.length ? " · " + buys.length + " prison or probation " + (buys.length === 1 ? "service" : "services") + " here published awards" : "") + ".</div>";
  if (sh.length < all.length) h += '<p class="m"><a href="#" id="regAll">Clear the filters to list all ' + fmt(all.length) + "</a></p>";
  if (facs.length) h += '<div class="hp-h">Privately run facilities</div><div class="rlist scroll" style="max-height:none">' + facs.map((f) => facRow(f, f.co.join(", "))).join("") + "</div>";
  if (sh.length) {
    const bySec = SECT.map((_, i) => sh.filter((r) => r.sec[0] === i).length);
    h += '<div class="secbar">' + bySec.map((n, i) => n ? '<span style="flex:' + n + ";background:" + secSw(i) + '" data-tip="' + esc(SECT[i]) + ": " + n + '"></span>' : "").join("") + "</div>";
    h += '<div class="hp-h">Companies, most contracts first</div><div class="rlist scroll">' + rowsHtml(sh.slice(0, 400)) + (sh.length > 400 ? '<div class="fi mute">and ' + fmt(sh.length - 400) + " more: use the country filter in the left panel to list them all</div>" : "") + "</div>";
  }
  if (!sh.length && !facs.length) h += '<p class="m">No company based here is in the records gathered for this map.</p>';
  showDet(h);
  const ra = $("#regAll"); if (ra) ra.onclick = (e) => { e.preventDefault(); resetF(); buildKey(); apply(); openRegion(c2); };
}

/* ---------- pages ---------- */
function pages() {
  const by = (fn) => { const m = {}; R.forEach((r) => { const k = fn(r); if (k) m[k] = (m[k] || 0) + 1; }); return Object.entries(m).sort((a, b) => b[1] - a[1]); };
  const topC = by((r) => r.cc).slice(0, 8).map(([c, n]) => esc(CN[c] || c) + " (" + fmt(n) + ")").join(", ");
  const mostEU = R.filter((r) => r.s.indexOf("EU") >= 0).sort((a, b) => b.nC - a.nC).slice(0, 5);
  const grpN = Object.keys(GRP).filter((g) => GRP[g].length > 1);
  const facCountries = [...new Set(FAC.map((f) => CN[f.cc] || f.cc))];
  const secTop = SECT.map((s, i) => [s, cnt((r) => r.sec[0] === i)]).filter((x) => x[0] !== "Other").sort((a, b) => b[1] - a[1]).slice(0, 4).map(([s, n]) => esc(s.toLowerCase()) + " (" + fmt(n) + ")").join(", ");
  const euB = {}; R.forEach((r) => r.b.forEach(([bi, n]) => { const c = BUY[bi] && BUY[bi][1]; if (c && c !== "GB" && c !== "CA") euB[c] = (euB[c] || 0) + n; }));
  const euTop = Object.entries(euB).sort((a, b) => b[1] - a[1]).slice(0, 5).map(([c]) => esc(CN[c] || c)).join(", ");
  $("#about").innerHTML = "<h2>About this map</h2>" +
    "<p>This is the worldwide companion to <a href='prison_industry.html'>The Captive Market</a>, which maps the companies Worth Rises has found doing business with prisons, jails and immigration detention in the United States. Worth Rises' database stops at the U.S. border. This map builds a comparable list for other countries from the public records that can be gathered in bulk: the contracts prison services publish when they buy something, and the official and press records of prisons and detention centres run by companies.</p>" +
    "<h3>What is on it</h3>" +
    "<p>" + fmt(R.length) + " companies based in " + Object.keys(CCOUNT).length + " countries, most of them in " + topC + ". They come from four sets of contract records and one hand-checked list:</p><ul>" +
    "<li><b style='font-weight:400;color:#f0ece4'>European Union.</b> " + fmt(TOT.src.EU) + " companies named as winners in award notices that prison and probation services published in the EU's official tenders journal from 2016 to December 2026. Until 2020 the United Kingdom's prisons published there too. The prison services publishing the most awards are in " + euTop + ".</li>" +
    "<li><b style='font-weight:400;color:#f0ece4'>United Kingdom.</b> " + fmt(TOT.src.UK) + " companies named in contract awards on the government's Contracts Finder site that concern prisons, probation, youth custody or immigration removal centres, 2015 to 2026.</li>" +
    "<li><b style='font-weight:400;color:#f0ece4'>Canada.</b> " + fmt(TOT.src.CA) + " companies in the contracts over C$10,000 that the Correctional Service of Canada and the Parole Board of Canada disclose. These cover the federal prisons only, not the provincial jails.</li>" +
    "<li><b style='font-weight:400;color:#f0ece4'>Australia.</b> " + fmt(TOT.src.AU || 0) + " companies in the contracts over A$10,000 that Queensland Corrective Services discloses, and in Australian federal contracts on AusTender tied to immigration detention or corrections. Prisons in the other Australian states are not yet included.</li>" +
    "<li><b style='font-weight:400;color:#f0ece4'>Privately run facilities.</b> " + FAC.length + " prisons and immigration detention centres in " + facCountries.length + " countries (" + facCountries.join(", ") + ") that companies run, built or financed, each checked against the government, audit, inspection, company or press sources linked in its box.</li></ul>" +
    "<h3>What the contracts show</h3>" +
    "<p>Sorted by what they sell, the largest groups are " + secTop + ". In Canada the single largest name is McKesson Canada, a drug distributor, with " + fmt((R.find((r) => r.n === "MCKESSON CANADA") || { nC: 0 }).nC) + " disclosed contracts. Among European suppliers the most frequent winners are " + mostEU.map((r) => '<a href="#" data-co="' + r.k + '">' + esc(r.n) + "</a> (" + esc(CN[r.cc]) + ", " + r.nC + ")").join(", ") + ".</p>" +
    "<p>The companies that run whole prisons are few and mostly the same names in every country. Serco, Sodexo, G4S, GEO Group, Mitie and MTC between them run, or until recently ran, the privately operated prisons and removal centres of the United Kingdom, Australia, New Zealand and South Africa, and Sodexo holds prison concessions in Chile. The <i>Lines within multinational groups</i> layer joins the " + grpN.length + " groups that appear in more than one place.</p>" +
    "<h3>How to read the map</h3><ul>" +
    "<li>Each dot is one company. Its colour shows what it sells, worked out from the subject of its contracts; switch to <i>Where they were found</i> to colour by record. Bigger dots appear in more contracts.</li>" +
    "<li>Ringed points are facilities that a company runs, built or financed. Lines join them to those companies.</li>" +
    "<li>Click a company to see its contracts, each linked to the official notice, with lines to the prison services that bought from it. Click a country for everything based there.</li>" +
    "<li>A solid dot sits at the company's postcode or town as the record gives it. A ring means the record gives no address: the ring is spread across the company's country for counting and is not an address. Most rings are Canadian, because most of the Canadian federal records give no postal code.</li></ul>" +
    "<h3>How much of the world is here</h3>" +
    "<p>Roughly 5%. The United Nations estimates that 11.5 million people were held in prisons worldwide in 2022. The systems searched here hold roughly 600,000 of them: about 509,000 in the EU's members in 2024, and roughly another 100,000 in the United Kingdom and Canada's federal prisons together. Even inside those systems only purchases above the publishing thresholds appear, and EU prisons that buy through a central ministry show up under that ministry. Large prison systems outside the United States, such as those of China, Brazil, India, Russia and Turkey, publish nothing this map can gather in bulk: Brazil appears through one hand-checked facility, and the others not at all.</p>";
  $("#method").innerHTML = "<h2>Method and sources</h2>" +
    "<h3>EU tender awards</h3><p>Notices from 2016 to October 2022 come from the EU's <a href='https://data.europa.eu/data/datasets/ted-csv' target='_blank' rel='noopener'>yearly bulk files of contract award notices</a>, kept when the buyer's name or the contract title named a prison, probation or correctional service; one company winning several lots of one notice counts once. From November 2022 they come from the <a href='https://ted.europa.eu' target='_blank' rel='noopener'>Tenders Electronic Daily</a> search service: every result notice published from 1 November 2022 to 18 December 2026 whose buyer's name contains a prison, probation or correctional term in one of the EU's languages, about 60 terms in all (for example Justizvollzugsanstalt, pénitentiaire, Służba Więzienna, Penitenciarul, Kriminalvården). Notices were kept only if the buyer's name or the notice title matched a strict list of those terms, which removed about 2,100 matches on unrelated bodies. 236 notices that named no winner were left out. Each named winner is a company here, with the postcode and town from the notice. A notice's total value is shown as a notice total, because it is shared between all winners and lots.</p>" +
    "<h3>UK contract awards</h3><p>From the <a href='https://www.contractsfinder.service.gov.uk' target='_blank' rel='noopener'>Contracts Finder</a> service: awarded contracts from 2015 to 2026 found by keywords such as prison, HMP, HMPPS, probation, young offender, immigration removal centre, electronic monitoring and prisoner escort, kept when the buyer was the Ministry of Justice, the prison and probation service, the Youth Custody Service or the Home Office and the subject concerned custody. Supplier addresses come from each notice. UK contracts above the higher thresholds published on Find a Tender since 2021 are not yet included.</p>" +
    "<h3>Canada contract disclosures</h3><p>Where a company's records give no postal code, its name was looked up in <a href='https://open.canada.ca/data/en/dataset/0032ce54-c5dd-4b66-99a0-320a7b5e99f2' target='_blank' rel='noopener'>Canada's federal corporations registry</a> and the registered office's postal code was used when exactly one corporation matched (" + fmt(R.filter((r) => r.lo === "registry").length) + " companies). From the Government of Canada's <a href='https://open.canada.ca/data/en/dataset/d8f85d91-7dec-4fd1-8055-483b77225d8b' target='_blank' rel='noopener'>proactive disclosure of contracts</a>, all records of the Correctional Service of Canada and the Parole Board of Canada. " + "Records whose vendor is written as a person's name (Surname, First name) were left out, 190 in all, because they are individual people such as contracted psychologists or elders rather than companies. Vendor names were merged when they differ only in punctuation or legal endings (Inc, Ltd, Corporation).</p>" +
    "<h3>Australian contract records</h3><p>Queensland Corrective Services' <a href='https://www.data.qld.gov.au/dataset/contract-disclosure-for-queensland-corrective-services' target='_blank' rel='noopener'>contract disclosure files</a> for 2018–19 to 2026–27, with each supplier's postcode taken from its address. Australian federal contracts come from the <a href='https://www.tenders.gov.au' target='_blank' rel='noopener'>AusTender</a> open-data service, 2016 to 2026, kept when the contract or the buying agency concerned immigration detention, corrections or prisons.</p>" +
    "<h3>Privately run facilities</h3><p>Checked one by one against the sources linked in each box: UK Ministry of Justice and Home Office answers and notices, the Migration Observatory, state audit offices, operators' own pages, parliamentary records and national press. A facility is marked <i>Current status not checked</i> where the contract term in the source has ended or no recent source was found.</p>" +
    "<h3>Sectors</h3><p>EU and UK contracts are sorted by their Common Procurement Vocabulary code (for example 15 food, 33 medical equipment, 45 construction, 7523 prison services). Canadian contracts are sorted by keywords in their description. A company takes the colour of the sector most of its contracts fall in.</p>" +
    "<h3>Placement</h3><p>Postcodes and towns were matched to GeoNames postal-code and place tables. Companies with neither are drawn as rings spread across their country; for Canada, Australia, the Nordic countries and a few others the spread is kept to the populated south. Where several companies share a postcode they are set on a small spiral around it so each can be clicked. Multinational groups are matched by name (Sodexo, Serco, G4S, GEO, Mitie, MTC and others), which can miss companies trading under unrelated names.</p>" +
    "<h3>Coverage figure</h3><p>World prison population: <a href='https://unodc.org/documents/data-and-analysis/briefs/Prison_brief_2024.pdf' target='_blank' rel='noopener'>UNODC, Prison Matters 2024</a> (11.5 million in 2022); the World Prison Population List (14th edition, 2024) gives a similar total. EU prisoners: <a href='https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20260507-1' target='_blank' rel='noopener'>Eurostat</a> (508,746 in 2024). The UK and Canadian figure is a rounded estimate. The 5% figure is a rough ratio of those totals and should be read as an order of magnitude.</p>" +
    "<h3>Basemaps</h3><p>The house basemaps: imagery © Esri, Maxar; hillshade © Esri; labels © CARTO and OpenStreetMap contributors; vector tiles from OpenFreeMap. Place and postal tables © GeoNames (CC BY 4.0).</p>";
}
const openPage = (id) => { $("#" + id).classList.add("open"); $("#" + id).scrollTop = 0; };
$("#aboutBtn").onclick = () => openPage("about"); $("#methodBtn").onclick = () => openPage("method");
$("#aboutClose").onclick = () => $("#about").classList.remove("open"); $("#methodClose").onclick = () => $("#method").classList.remove("open");
document.addEventListener("click", (e) => { if (e.target.closest(".page [data-co]")) document.querySelectorAll(".page").forEach((p) => p.classList.remove("open")); }, true);
$("#toggleKey").onclick = () => { $("#key").classList.toggle("min"); $("#toggleKey").textContent = $("#key").classList.contains("min") ? "+" : "−"; };
$("#toggleTr").onclick = () => { $("#tr").classList.toggle("min"); $("#toggleTr").textContent = $("#tr").classList.contains("min") ? "+" : "−"; };
$("#toggleLeg").onclick = () => { $("#legBox").classList.toggle("min"); $("#toggleLeg").textContent = $("#legBox").classList.contains("min") ? "+" : "−"; };
$("#worldBtn").onclick = () => home();

/* ---------- map interaction ---------- */
let hovReg = null;
function regionAt(pt) { const c = map.queryRenderedFeatures(pt, { layers: ["cty-fill"] }); if (!c.length) return null; const i3 = c[0].properties.iso3; const c2 = Object.keys(ISO3).find((k) => ISO3[k] === i3); return c2 || null; }
const hit = (pt, layers) => map.queryRenderedFeatures([[pt.x - 3, pt.y - 3], [pt.x + 3, pt.y + 3]], { layers });
function init() {
  addLayers(); ready = true; order();
  $("#lede").textContent = "Companies that sell to prisons, probation and immigration detention outside the United States, gathered from public contract records in Europe, the United Kingdom, Canada and Australia, and prisons and detention centres run by companies worldwide. Each dot is one company: solid where the record gives its postcode or town, a ring where it gives none.";
  buildTr(); buildKey(); buildLeg(); pages(); apply(); dragable();
  Object.assign(ISO3, D.I3 || {}); shadeRegions();
  let ctyDone = false; map.on("sourcedata", (e) => { if (!ctyDone && e.sourceId === "cty" && map.isSourceLoaded("cty")) { ctyDone = true; shadeRegions(); } });
  setTimeout(() => home(0), 50);
  map.on("mousemove", (e) => {
    const ff = hit(e.point, ["fac"]); const f = ff.length ? null : hit(e.point, ["co"]);
    if (ff.length || (f && f.length)) {
      map.getCanvas().style.cursor = "pointer"; if (hovReg && hovReg !== S.region) hiRegion(S.region); hovReg = null;
      if (ff.length) { const x = FAC[ff[0].properties.k]; tip("<b style='font-weight:400;color:#f0ece4'>" + esc(x.n) + "</b><br><span class='mute'>" + esc(KIND[x.k]) + " · " + esc(x.co.join(", ")) + "</span>", e.originalEvent.clientX, e.originalEvent.clientY); }
      else { const r = R[f[f.length - 1].properties.k]; tip("<b style='font-weight:400;color:#f0ece4'>" + esc(r.n) + "</b><br><span class='mute'>" + esc(CN[r.cc] || r.cc) + " · " + esc(SECT[r.sec[0]]) + (r.nC ? " · " + fmt(r.nC) + (r.nC === 1 ? " contract" : " contracts") : "") + "</span>", e.originalEvent.clientX, e.originalEvent.clientY); }
      return;
    }
    const c2 = regionAt(e.point);
    if (c2) { map.getCanvas().style.cursor = "pointer"; if (c2 !== hovReg) { hovReg = c2; hiRegion(c2); } tip("<b style='font-weight:400;color:#f0ece4'>" + esc(CN[c2] || c2) + "</b><br><span class='mute'>" + fmt(REGN[c2] || 0) + " of " + fmt(CCOUNT[c2] || 0) + " companies shown · click for the list</span>", e.originalEvent.clientX, e.originalEvent.clientY); }
    else { map.getCanvas().style.cursor = ""; if (hovReg) { hovReg = null; hiRegion(S.region); } tip(null); }
  });
  map.on("mouseout", () => tip(null));
  map.on("click", (e) => {
    const ff = hit(e.point, ["fac"]); if (ff.length) { openFac(ff[0].properties.k); return; }
    const f = hit(e.point, ["co"]); if (f.length) { openCo(f[f.length - 1].properties.k); return; }
    const c2 = regionAt(e.point); if (c2) openRegion(c2);
  });
}
})();
