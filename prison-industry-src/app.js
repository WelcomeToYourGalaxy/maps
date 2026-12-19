(function () {
"use strict";
const $ = (s) => document.querySelector(s);
const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const D = DATA, R = D.R, SECT = D.SECT, SUBS = D.SUBS, REG = D.REG;
const fmt = (n) => Number(n).toLocaleString("en-US");
const money = (m) => m >= 1000 ? "$" + (m / 1000).toLocaleString("en-US", { maximumFractionDigits: 1 }) + " billion" : "$" + m.toLocaleString("en-US", { maximumFractionDigits: 1 }) + " million";
R.forEach((r, i) => { r.k = i; r.reg = r.r || "Not recorded"; r.sec = r.sec || []; r.sub = r.sub || []; r.lc = r.n.toLowerCase(); });

/* ---------- words ---------- */
const TIER = [
  ["Public, aimed at prisons", "Tier 1a", "A company traded on a stock exchange that has a business unit, sales staff or marketing aimed at prisons and jails."],
  ["Public, other", "Tier 1b", "A company traded on a stock exchange whose prison business Worth Rises judges to be unintended or unknowing."],
  ["Owned by investment firms", "Tier 2", "Owned by, or heavily invested in by, a private-equity firm, hedge fund or other investment firm."],
  ["Large private", "Tier 3", "Privately owned, with an estimated $200 million or more in yearly revenue."],
  ["Small private", "Tier 4", "Privately owned, with under $200 million in estimated yearly revenue."],
];
const SECT_TIP = {
  "Equipment": "Furniture, bedding, clothing, locks, cameras, restraints, weapons, kitchen gear, energy and other supplies bought for prisons, jails and detention centres.",
  "Architecture & Construction": "Firms that design, build, maintain and finance prisons and jails.",
  "Data & Information Systems": "Software and data systems for prisons, courts, probation, immigration, medical records and staff.",
  "Programs & Labor": "Education, training, rehab and religious programmes, and companies that use or sell the work of incarcerated people.",
  "Healthcare": "Medical, mental-health, pharmacy, ambulance and lab services and equipment for people held in custody.",
  "Food & Commissary": "Prison meals, and the stores (commissaries) and care packages that incarcerated people and their families pay for.",
  "Investors": "Banks, private-equity firms and other investors that own or finance prison companies.",
  "Personnel": "Staffing agencies and staff training.",
  "Operations & Management": "Companies that run prisons, jails and detention centres, or manage their purchasing and services.",
  "Transportation": "Moving people in custody, deportation flights, and transport for prison staff and visitors.",
  "Community Corrections": "Bail bonds, private probation, electronic monitoring, halfway houses and day-reporting centres outside prison walls.",
  "Telecom": "Phone calls, video calls, tablets and messaging sold to people in custody and their families, and surveillance of those calls.",
  "Financial Services": "Money transfers to people in custody, release debit cards, and payment processing for prison agencies.",
  "Other": "Companies that fit none of the other groups.",
};
const CORR = {
  "TDCJ Spending": "Texas prison system (TDCJ) spending records, fiscal year 2016",
  "NYS DOCCS Spending": "New York State prison system (DOCCS) spending records, fiscal year 2017",
  "California Spending Data - 2018": "California state spending records, 2018",
  "California Spending Data": "California state spending records",
  "OH DRC Spending": "Ohio prison system (Department of Rehabilitation and Correction) spending records, fiscal year 2017",
  "FL DOC Spending": "Florida prison system (Department of Corrections) spending records, fiscal year 2017",
  "FBOP Spending": "Federal Bureau of Prisons spending records",
  "Oklahoma State Contracts": "Oklahoma state contracts",
  "Texas State Contracts": "Texas state contracts",
  "Florida State Contracts": "Florida state contracts",
  "New Jersey State Contracts": "New Jersey state contracts",
  "NYS DOCCS Securus Contract": "New York State prison system's contract with Securus",
  "See website": "The company's own website",
  "See other source": "The other source listed below",
  "See corrections source": "The corrections source listed above",
  "GovSpend": "GovSpend government purchasing records",
  "PrivCo": "PrivCo (private-company financial data)",
  "Bloomberg": "Bloomberg",
  "FactSet": "FactSet",
  "Adult private facility operator": "Runs private adult prisons, where incarcerated people work",
  "Adult prison food service provider": "Runs food service in adult prisons, where incarcerated people work",
};

/* ---------- colours, matched to each basemap ---------- */
const PAL = {
  satellite: { ui: ["#4f7a52", "#b3d39a", "#0a120c"], card: "rgba(10,18,12,.94)", edge: "#2a3d2c", tint: "#e3ecd8", shade: ["#3c5e38", "#5c8452", "#80a86c", "#a8c78f", "#d3e2c0"], dot: "#0b130d", ln: "#e8efe0" },
  night:     { ui: ["#326c9f", "#95c6e4", "#06101c"], card: "rgba(8,16,26,.94)", edge: "#1d3147", tint: "#b9c8da", shade: ["#2c4466", "#4a6690", "#6d8bb8", "#8fa9cc", "#c2d2e6"], dot: "#06101c", ln: "#cfdbea" },
  outlines:  { ui: ["#4f6f8f", "#a9c4dc", "#0c1012"], card: "rgba(14,18,20,.94)", edge: "#2c3640", tint: "#e2e5e8", shade: ["#3a5168", "#56708a", "#7a90a8", "#9eb0c2", "#c9d3dc"], dot: "#0c1012", ln: "#e2e5e8" },
  atlas:     { ui: ["#3f6b45", "#a9c79a", "#0c140e"], card: "rgba(12,20,14,.94)", edge: "#2f4632", tint: null, shade: ["#c7cfb6", "#a3ae8a", "#7f8c66", "#5d6a48", "#3e4a30"], dot: "#f1e7d0", ln: "#2b2a24", light: true },
  hell:      { ui: ["#8e3a3e", "#e8aaa4", "#14080a"], card: "rgba(22,9,11,.94)", edge: "#4a2226", tint: "#efc4bd", shade: ["#7a1f26", "#a3393c", "#c4615f", "#dc928c", "#efc4bd"], dot: "#14080a", ln: "#f2dcd6" },
};
// fourteen sector colours, muted and earthy; no orange, yellow or neon
const SC_DARK = ["#a9b8c9", "#bba590", "#8ea6d4", "#d79b97", "#9fcfbc", "#c6b6da", "#ece6d8", "#88bfd1", "#c47f7f", "#b4c69a", "#a68bb5", "#7fb8a4", "#cfb0c4", "#958f84"];
const SC_LIGHT = ["#4f5f72", "#6e5644", "#34507f", "#873a3a", "#2f6e5c", "#5e4e7c", "#2b2620", "#2a6178", "#7a2e2e", "#4c5b39", "#5a3f6a", "#1f5e4e", "#7a4b64", "#5a5348"];
const TC_DARK = ["#c47f7f", "#d79b97", "#c6b6da", "#8ea6d4", "#a9b8c9"], TC_LIGHT = ["#7a2e2e", "#873a3a", "#5e4e7c", "#34507f", "#4f5f72"];
const HR_DARK = ["#cdc3d6", "#c9a7b8", "#c4899a", "#b86b7b", "#a24d5e", "#8a3446"], HR_LIGHT = ["#8c7d9c", "#8a6178", "#87485c", "#7d3446", "#6e2434", "#5a1626"];
const UNSC = ["#7d7a72", "#8a857a"];
const hex = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
const mix = (a, b, t) => { if (!b) return a; const x = hex(a), y = hex(b); return "#" + x.map((v, i) => Math.round(v + (y[i] - v) * t).toString(16).padStart(2, "0")).join(""); };
let curBase = "satellite", P = PAL.satellite;
const tintT = { satellite: 0.12, night: 0.16, outlines: 0.1, hell: 0.2 };
const secCol = (i) => P.light ? SC_LIGHT[i] : mix(SC_DARK[i], P.tint, tintT[curBase] || 0);
const secSw = (i) => mix(SC_DARK[i], P.light ? null : P.tint, P.light ? 0 : (tintT[curBase] || 0));   // panel swatches sit on dark cards
const tierCol = (i, sw) => (P.light && !sw) ? TC_LIGHT[i] : TC_DARK[i];
const harmBand = (h) => h <= 0 ? -1 : h <= 7 ? 0 : h <= 9 ? 1 : h <= 10 ? 2 : h <= 12 ? 3 : h <= 13 ? 4 : 5;
const harmCol = (h, sw) => { const b = harmBand(h); if (b < 0) return UNSC[(P.light && !sw) ? 0 : 1]; return ((P.light && !sw) ? HR_LIGHT : HR_DARK)[b]; };
const HARM_BANDS = [["6–7"], ["8–9"], ["10"], ["11–12"], ["13"], ["14–15"]];

/* ---------- state ---------- */
const S = {
  sec: new Set(SECT.map((_, i) => i)), sub: -1, harm: new Set([-1, 0, 1, 2, 3, 4, 5]), tier: new Set([0, 1, 2, 3, 4]),
  act: new Set([1, 0]), dv: false, lb: false, dt: false, ps: false, ro: false, q: "", sort: "harm",
  colour: "sector", shade: true, own: true, allOwn: true, sel: null, region: null, limit: 150,
};
function pass(r) {
  if (!r.sec.some((s) => S.sec.has(s))) return false;
  if (S.sub >= 0 && r.sub.indexOf(S.sub) < 0) return false;
  if (!S.harm.has(harmBand(r.h))) return false;
  if (!S.tier.has(r.t)) return false;
  if (!S.act.has(r.ac ? 1 : 0)) return false;
  if (S.dv && !r.dv) return false;
  if (S.lb && !r.lb) return false;
  if (S.dt && !r.dt) return false;
  if (S.ps && !r.ps) return false;
  if (S.ro && !r.ro) return false;
  if (S.q && r.lc.indexOf(S.q) < 0) return false;
  return true;
}
let SHOWN = R.slice();
const colOf = (r) => S.colour === "harm" ? harmCol(r.h) : S.colour === "tier" ? tierCol(r.t) : secCol(r.sec[0] != null ? r.sec[0] : 13);
const radOf = (r) => r.rv ? 2.4 + 1.25 * Math.log10(1 + r.rv) : 2.2;

/* ---------- map ---------- */
let map = null, ready = false, proj = "globe";
const FC = (f) => ({ type: "FeatureCollection", features: f });
function panelRight() { try { const r = $("#key").getBoundingClientRect(); if (r.width && r.right < innerWidth * 0.6) return r.right + 10; } catch (e) {} return 0; }
function rightBox() { try { const r = $("#rcol").getBoundingClientRect(); if (r.width && r.left > innerWidth * 0.5) return innerWidth - r.left + 10; } catch (e) {} return 0; }
const BM = CulpritsBasemaps.create("map", { initial: "satellite", projection: "globe", center: [-96, 38], zoom: 2.2,
  onApply: (k) => { curBase = k; P = PAL[k] || PAL.satellite; const rs = document.documentElement.style; rs.setProperty("--accent", P.ui[0]); rs.setProperty("--accent-hi", P.ui[1]); rs.setProperty("--bg", P.ui[2]); rs.setProperty("--card", P.card); rs.setProperty("--line", P.edge);
    if (ready) { order(); paint(); buildKey(); buildLeg(); if (S.sel != null) openCo(S.sel, true); else if (S.region) openRegion(S.region, true); } },
  onReady: () => init() });
map = BM.maplibre; window._map = map;
map.addControl(new maplibregl.NavigationControl({ showCompass: false }), "bottom-right");
map.once("idle", () => { const a = map.getContainer().querySelector(".maplibregl-ctrl-attrib"); if (a) { a.classList.remove("maplibregl-compact-show"); a.removeAttribute("open"); } });
function home(dur) {
  const L = panelRight(), Rr = rightBox(), W = innerWidth - L - Rr;
  const z = Math.max(1.2, Math.log2(Math.max(300, W) * 0.9 / 512 * 360 / 62));
  map.flyTo({ center: [-97, 38.5], zoom: proj === "globe" ? Math.min(z, 3.1) : Math.min(z, 3.3), padding: { left: L, right: Rr, top: 0, bottom: 0 }, duration: dur == null ? 1200 : dur });
}
const IDS = [];
function order() { const st = map.getStyle(); if (!st) return; const mine = new Set(IDS); const first = st.layers.find((l) => !mine.has(l.id) && (l.type === "symbol" || l.id === "labels")); IDS.forEach((id) => { if (map.getLayer(id)) map.moveLayer(id, first ? first.id : undefined); }); }
const BOUND_URL = "https://welcometoyourgalaxy.github.io/culprits/data/boundaries.geojson";
const SHADE_EXPR = () => ["match", ["coalesce", ["feature-state", "b"], -1], 0, P.shade[0], 1, P.shade[1], 2, P.shade[2], 3, P.shade[3], 4, P.shade[4], "rgba(0,0,0,0)"];
const STROKE = () => ["case", ["==", ["get", "p"], 1], P.dot, ["get", "c"]];
const ZR = (plus) => ["interpolate", ["linear"], ["zoom"]].concat([[1, 0.5], [2.5, 0.72], [4, 0.95], [6, 1.25], [9, 1.7]].flatMap(([z, m]) => [z, ["+", plus, ["*", ["get", "r"], m]]]));
function addLayers() {
  const T = (spec) => { map.addLayer(spec); IDS.push(spec.id); };
  map.addSource("cty", { type: "geojson", data: BOUND_URL, promoteId: "iso3" });
  map.addSource("us", { type: "geojson", data: D.US, promoteId: "name" });
  T({ id: "cty-fill", type: "fill", source: "cty", paint: { "fill-color": SHADE_EXPR(), "fill-opacity": 0.36 } });
  T({ id: "us-fill", type: "fill", source: "us", paint: { "fill-color": SHADE_EXPR(), "fill-opacity": 0.36 } });
  T({ id: "us-line", type: "line", source: "us", paint: { "line-color": "rgba(240,236,228,0.28)", "line-width": ["interpolate", ["linear"], ["zoom"], 2, 0.3, 6, 0.9] } });
  T({ id: "cty-hi", type: "line", source: "cty", filter: ["==", ["get", "iso3"], ""], paint: { "line-color": "#f0ece4", "line-width": 1.4 } });
  T({ id: "us-hi", type: "line", source: "us", filter: ["==", ["get", "name"], ""], paint: { "line-color": "#f0ece4", "line-width": 1.4 } });
  map.addSource("own", { type: "geojson", data: FC([]) });
  T({ id: "own-line", type: "line", source: "own", layout: { "line-cap": "round" },
      paint: { "line-color": ["get", "c"], "line-width": ["get", "w"], "line-opacity": ["get", "o"], "line-dasharray": [2, 1.2] } });
  map.addSource("co", { type: "geojson", data: FC([]) });
  T({ id: "co", type: "circle", source: "co", paint: {
      "circle-color": ["case", ["==", ["get", "p"], 1], ["get", "c"], "rgba(0,0,0,0)"],
      "circle-radius": ZR(0),
      "circle-opacity": ["case", ["==", ["get", "a"], 1], 0.92, 0.5],
      "circle-stroke-color": STROKE(), "circle-stroke-width": ["interpolate", ["linear"], ["zoom"], 2, ["case", ["==", ["get", "p"], 1], 0.35, 1.1], 6, ["case", ["==", ["get", "p"], 1], 0.8, 1.7]],
      "circle-stroke-opacity": ["case", ["==", ["get", "a"], 1], 0.9, 0.5] } });
  map.addSource("sel", { type: "geojson", data: FC([]) });
  T({ id: "sel-ring", type: "circle", source: "sel", paint: { "circle-color": "rgba(0,0,0,0)", "circle-radius": ZR(5), "circle-stroke-color": P.ln, "circle-stroke-width": 1.6 } });
  // the 45 companies whose headquarters Worth Rises did not record sit in a labelled block in the Atlantic
  const nr = R.filter((r) => !r.r); if (nr.length) {
    const el = document.createElement("div"); el.className = "nrlab"; el.textContent = "Headquarters not recorded (" + nr.length + ")";
    new maplibregl.Marker({ element: el, anchor: "bottom" }).setLngLat([-59.4, 32.4]).addTo(map);
  }
}
function paint() {
  if (!ready) return;
  const f = [];
  SHOWN.forEach((r) => { f.push({ type: "Feature", id: r.k, properties: { k: r.k, c: colOf(r), r: radOf(r), a: r.ac ? 1 : 0, p: r.ad ? 1 : 0 }, geometry: { type: "Point", coordinates: [r.x, r.y] } }); });
  // larger dots drawn last so the small ones are not hidden beneath them
  f.sort((a, b) => a.properties.r - b.properties.r);
  map.getSource("co").setData(FC(f));
  map.setPaintProperty("co", "circle-stroke-color", STROKE());
  map.setPaintProperty("sel-ring", "circle-stroke-color", P.ln);
  ["cty-fill", "us-fill"].forEach((id) => { map.setPaintProperty(id, "fill-color", SHADE_EXPR()); map.setLayoutProperty(id, "visibility", S.shade ? "visible" : "none"); });
  shadeRegions();
  drawOwn();
}
const BANDS = [150, 50, 20, 5, 1];
const bandOf = (n) => n >= 150 ? 4 : n >= 50 ? 3 : n >= 20 ? 2 : n >= 5 ? 1 : n >= 1 ? 0 : -1;
let REGN = {};
function shadeRegions() {
  REGN = {}; SHOWN.forEach((r) => { REGN[r.reg] = (REGN[r.reg] || 0) + 1; });
  Object.keys(REG).forEach((nm) => {
    const g = REG[nm], b = bandOf(REGN[nm] || 0);
    try {
      if (g.k === "state") map.setFeatureState({ source: "us", id: nm }, { b });
      else if (g.k === "country" && g.iso && g.iso !== "USA") map.setFeatureState({ source: "cty", id: g.iso }, { b });
    } catch (e) {}
  });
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
function links(r) {   // [other record index, kind]
  const out = [];
  (r.pa || []).forEach((x) => { if (x[0] >= 0) out.push([x[0], "pa"]); });
  (r.ch || []).forEach((x) => { if (x[0] >= 0) out.push([x[0], "ch"]); });
  (r.iv || []).forEach((x) => { if (x[0] >= 0) out.push([x[0], "iv"]); });
  return out;
}
function drawOwn() {
  if (!ready) return;
  const f = [], seen = new Set();
  const add = (a, b, kind, strong) => {
    const key = Math.min(a.k, b.k) + "|" + Math.max(a.k, b.k) + kind; if (seen.has(key)) return; seen.add(key);
    const g = arc([a.x, a.y], [b.x, b.y]); if (!g) return;
    f.push({ type: "Feature", properties: { c: P.ln, w: strong ? 1.5 : 0.6, o: strong ? 0.85 : 0.28 }, geometry: { type: "LineString", coordinates: g } });
  };
  if (S.allOwn) {
    const vis = new Set(SHOWN.map((r) => r.k));
    R.forEach((r) => { if (!vis.has(r.k)) return; (r.pa || []).concat(r.iv || []).forEach((x) => { if (x[0] >= 0 && vis.has(x[0])) add(r, R[x[0]], "o", false); }); });
  }
  if (S.own && S.sel != null) { const r = R[S.sel]; links(r).forEach(([j, kind]) => add(r, R[j], kind, true)); }
  map.getSource("own").setData(FC(f));
}
function setSel(k) {
  S.sel = k;
  map.getSource("sel").setData(FC(k == null ? [] : [{ type: "Feature", properties: { r: radOf(R[k]) }, geometry: { type: "Point", coordinates: [R[k].x, R[k].y] } }]));
  drawOwn();
}

/* ---------- tooltip ---------- */
const tt = $("#ttip");
function tip(html, x, y) { if (!html) { tt.style.display = "none"; return; } tt.innerHTML = html; tt.style.display = "block"; const r = tt.getBoundingClientRect(); let L = x + 14, T = y + 12; if (L + r.width > innerWidth - 6) L = x - r.width - 12; if (T + r.height > innerHeight - 6) T = y - r.height - 10; tt.style.left = L + "px"; tt.style.top = T + "px"; }
const QM = (t) => '<span class="qm" data-tip="' + esc(t) + '">?</span>';
document.addEventListener("mouseover", (e) => { const q = e.target.closest && e.target.closest("[data-tip]"); if (q) tip('<span class="mute">' + esc(q.dataset.tip) + "</span>", e.clientX, e.clientY); });
document.addEventListener("mouseout", (e) => { if (e.target.closest && e.target.closest("[data-tip]")) tip(null); });

/* ---------- filtering ---------- */
function apply(noPaint) {
  SHOWN = R.filter(pass);
  if (!noPaint) paint();
  buildList(); buildCounts(); lede2();
}
function lede2() {
  const nf = SHOWN.length, all = R.length;
  $("#lede2").innerHTML = (nf === all ? "Showing all " + fmt(all) + " companies." : "Showing <b style='color:#f0ece4;font-weight:400'>" + fmt(nf) + "</b> of " + fmt(all) + " companies.") +
    " Coverage: every record Worth Rises publishes (" + fmt(all) + " of " + fmt(all) + "), " + fmt(R.filter((r) => r.ad).length) + " with an address. Its purchase records come from five states and the federal prison system, so companies selling mostly to other states are likely under-counted. For other countries see <a href='prison_industry_world.html' target='_blank' rel='noopener'>The Captive Market, Worldwide</a>.";
}

/* ---------- left panel ---------- */
const VIEWS = [
  ["All companies", () => {}],
  ["Prison and detention operators", () => { S.sub = SUBS.indexOf("Private Prison Operator"); }, "Companies that run prisons; detention-centre operators are a separate choice under What they sell."],
  ["Highest harm scores (14–15)", () => { S.harm = new Set([5]); }],
  ["Divestment targets", () => { S.dv = true; }],
  ["Prison labour", () => { S.lb = true; }],
  ["Immigration detention", () => { S.dt = true; }],
  ["Political spending", () => { S.ps = true; }],
  ["Investors", () => { S.sec = new Set([SECT.indexOf("Investors")]); }],
  ["Telecom", () => { S.sec = new Set([SECT.indexOf("Telecom")]); }],
];
let SUBSNAP = null;
const snap = () => ({ sec: new Set(S.sec), sub: S.sub, harm: new Set(S.harm), tier: new Set(S.tier), act: new Set(S.act), dv: S.dv, lb: S.lb, dt: S.dt, ps: S.ps, ro: S.ro, q: S.q });
function resetF() { SUBSNAP = null; S.sec = new Set(SECT.map((_, i) => i)); S.sub = -1; S.harm = new Set([-1, 0, 1, 2, 3, 4, 5]); S.tier = new Set([0, 1, 2, 3, 4]); S.act = new Set([1, 0]); S.dv = S.lb = S.dt = S.ps = S.ro = false; S.q = ""; S.limit = 150; }
function cnt(fn) { let n = 0; for (const r of R) if (fn(r)) n++; return n; }
const TOT = {
  sec: SECT.map((_, i) => cnt((r) => r.sec.indexOf(i) >= 0)), harm: [-1, 0, 1, 2, 3, 4, 5].map((b) => cnt((r) => harmBand(r.h) === b)),
  tier: [0, 1, 2, 3, 4].map((t) => cnt((r) => r.t === t)), act: [cnt((r) => !r.ac), cnt((r) => r.ac)],
  dv: cnt((r) => r.dv), lb: cnt((r) => r.lb), dt: cnt((r) => r.dt), ps: cnt((r) => r.ps), ro: cnt((r) => r.ro), sub: SUBS.map((_, i) => cnt((r) => r.sub.indexOf(i) >= 0)),
};
function buildKey() {
  const subOpts = SUBS.map((s, i) => [s, i]).sort((a, b) => a[0].localeCompare(b[0])).map(([s, i]) => '<option value="' + i + '"' + (S.sub === i ? " selected" : "") + ">" + esc(s) + " (" + TOT.sub[i] + ")</option>").join("");
  $("#keyBody").innerHTML =
    '<div class="psec">Quick views' + QM("Each button resets the filters and shows one slice of the database.") + "</div>" +
    '<div class="views">' + VIEWS.map((v, i) => '<button class="btn" data-view="' + i + '"' + (v[2] ? ' data-tip="' + esc(v[2]) + '"' : "") + ">" + esc(v[0]) + "</button>").join("") + "</div>" +
    '<div class="psec">Find a company</div><input id="q" class="inp" type="search" placeholder="Type a name, e.g. Aramark" value="' + esc(S.q) + '">' +
    '<div class="shown" id="shownLine"></div><div id="flist" class="scroll"></div>' +
    '<div class="psec">What they do' + QM("Worth Rises puts each company in one or more of thirteen industry sectors, plus investors. A company in two sectors shows when either is on; its dot takes the colour of the first.") + '<span class="lnk" data-all="sec">all</span><span class="lnk" data-none="sec">none</span></div>' +
    '<div class="fchips" id="secChips"></div>' +
    '<div class="psec">What they sell' + QM("The narrower subsector, such as commissary, electronic monitoring or private prison operator.") + "</div>" +
    '<select id="subSel" class="subsel"><option value="-1">Any of the ' + SUBS.length + " subsectors</option>" + subOpts + "</select>" +
    '<div class="psec">Harm score' + QM("Worth Rises scores companies 1 to 5 on three things: how serious the human-rights harm is, how responsible the company is for it, and how it has answered campaigners. Totals run from 3 to 15; above 10 means Worth Rises recommends selling off (divesting) shares. Most small companies have no score.") + "</div>" +
    '<div class="fchips" id="harmChips"></div>' +
    '<div class="psec">Who owns them' + QM("Worth Rises' ownership tiers: how exposed each company is to shareholders and investors, which decides who can put pressure on it.") + "</div>" +
    '<div class="fchips" id="tierChips"></div>' +
    '<div class="psec">Only those marked for…</div><div id="flagBox"></div>' +
    '<div class="psec">Still in business?</div><div class="fchips" id="actChips"></div>' +
    '<div style="margin:14px 0 6px"><button class="btn" id="resetBtn">Clear all filters</button></div>';
  $("#q").addEventListener("input", (e) => { S.q = e.target.value.trim().toLowerCase(); S.limit = 150; apply(); });
  $("#subSel").addEventListener("change", (e) => { SUBSNAP = null; S.sub = +e.target.value; S.limit = 150; apply(); });
  $("#resetBtn").onclick = () => { resetF(); buildKey(); apply(); };
  document.querySelectorAll("[data-view]").forEach((b) => b.onclick = () => { resetF(); VIEWS[+b.dataset.view][1](); buildKey(); apply(); });
  document.querySelectorAll("[data-all]").forEach((b) => b.onclick = () => { S.sec = new Set(SECT.map((_, i) => i)); apply(); });
  document.querySelectorAll("[data-none]").forEach((b) => b.onclick = () => { S.sec = new Set(); apply(); });
  buildCounts(); buildList();
}
function chip(on, label, n, sw, data, tipTxt) {
  return '<span class="fc' + (on ? " on" : "") + '" ' + data + (tipTxt ? ' data-tip="' + esc(tipTxt) + '"' : "") + ">" + (sw ? '<span class="sw" style="background:' + sw + '"></span>' : "") + esc(label) + ' <span class="n">' + fmt(n) + "</span></span>";
}
function buildCounts() {
  if (!$("#secChips")) return;
  $("#secChips").innerHTML = SECT.map((s, i) => chip(S.sec.has(i), s, TOT.sec[i], secSw(i), 'data-sec="' + i + '"', SECT_TIP[s])).join("");
  $("#harmChips").innerHTML = chip(S.harm.has(-1), "Not scored", TOT.harm[0], harmCol(0, 1), 'data-harm="-1"') + HARM_BANDS.map((b, i) => chip(S.harm.has(i), b[0], TOT.harm[i + 1], harmCol([7, 9, 10, 12, 13, 15][i], 1), 'data-harm="' + i + '"')).join("");
  $("#tierChips").innerHTML = TIER.map((t, i) => chip(S.tier.has(i), t[0], TOT.tier[i], tierCol(i, 1), 'data-tier="' + i + '"', t[1] + ": " + t[2])).join("");
  $("#actChips").innerHTML = chip(S.act.has(1), "Active", TOT.act[1], null, 'data-act="1"') + chip(S.act.has(0), "No longer active", TOT.act[0], null, 'data-act="0"', "Closed, merged or acquired. Faded on the map.");
  const fl = [["dv", "Divestment target", "Harm score above 10: Worth Rises recommends investors sell their shares."], ["lb", "Using or selling prison labour", "The company uses the work of incarcerated people, or sells goods they made."],
    ["dt", "Immigration detention business", "The company holds contracts tied to immigration detention."], ["ps", "Political spending recorded", "Political spending since 2010 recorded by the National Institute on Money in Politics."],
    ["ro", "Prison industry revenue only", "Worth Rises' flag 'Prison Industry Revenue Only'. The database does not define it further; it appears to mark companies whose business is prisons and detention alone."]];
  $("#flagBox").innerHTML = fl.map(([k, l, t]) => '<label class="chk" data-tip="' + esc(t) + '"><input type="checkbox" data-flag="' + k + '"' + (S[k] ? " checked" : "") + "> " + esc(l) + ' <span class="n">' + fmt(TOT[k]) + "</span></label>").join("");
  const tg = (set, v) => { if (set.has(v)) set.delete(v); else set.add(v); };
  document.querySelectorAll("[data-sec]").forEach((e) => e.onclick = (ev) => { const i = +e.dataset.sec; if (ev.altKey || ev.metaKey) S.sec = new Set([i]); else tg(S.sec, i); apply(); });
  document.querySelectorAll("[data-harm]").forEach((e) => e.onclick = () => { tg(S.harm, +e.dataset.harm); apply(); });
  document.querySelectorAll("[data-tier]").forEach((e) => e.onclick = () => { tg(S.tier, +e.dataset.tier); apply(); });
  document.querySelectorAll("[data-act]").forEach((e) => e.onclick = () => { tg(S.act, +e.dataset.act); apply(); });
  document.querySelectorAll("[data-flag]").forEach((e) => e.onchange = () => { S[e.dataset.flag] = e.checked; apply(); });
  buildLeg();
}
const SORTS = { harm: ["Harm score", (a, b) => b.h - a.h || (b.rv || 0) - (a.rv || 0) || a.n.localeCompare(b.n)], az: ["Name", (a, b) => a.n.localeCompare(b.n)],
  rv: ["Revenue", (a, b) => (b.rv || 0) - (a.rv || 0) || a.n.localeCompare(b.n)], ps: ["Political spending", (a, b) => (b.ps || 0) - (a.ps || 0) || b.h - a.h || a.n.localeCompare(b.n)] };
function rowVal(r) { return S.sort === "rv" ? (r.rv ? money(r.rv) : "") : S.sort === "ps" ? (r.ps ? "$" + fmt(r.ps) : "") : S.sort === "az" ? esc(r.reg) : (r.h ? "harm " + r.h : ""); }
function rowsHtml(list) { return list.map((r) => '<div class="fi" data-co="' + r.k + '"><span class="sw" style="background:' + swatchOf(r) + '"></span><span class="nm">' + esc(r.n) + '</span><span class="v">' + rowVal(r) + "</span></div>").join(""); }
const swatchOf = (r) => S.colour === "harm" ? harmCol(r.h, 1) : S.colour === "tier" ? tierCol(r.t, 1) : secSw(r.sec[0] != null ? r.sec[0] : 13);
function buildList() {
  if (!$("#flist")) return;
  const list = SHOWN.slice().sort(SORTS[S.sort][1]);
  $("#shownLine").innerHTML = "<b>" + fmt(list.length) + "</b> shown, sorted by <select id='sortSel'>" + Object.keys(SORTS).map((k) => '<option value="' + k + '"' + (k === S.sort ? " selected" : "") + ">" + SORTS[k][0] + "</option>").join("") + "</select>";
  $("#sortSel").onchange = (e) => { S.sort = e.target.value; buildList(); };
  $("#flist").innerHTML = rowsHtml(list.slice(0, S.limit)) + (list.length > S.limit ? '<div class="more" id="moreBtn">Show ' + Math.min(300, list.length - S.limit) + " more of " + fmt(list.length - S.limit) + "</div>" : "");
  const m = $("#moreBtn"); if (m) m.onclick = () => { S.limit += 300; buildList(); };
}
document.addEventListener("click", (e) => { const c = e.target.closest && e.target.closest("[data-co]"); if (c) { openCo(+c.dataset.co); fly(R[+c.dataset.co]); } });
function fly(r) { const z = Math.max(map.getZoom(), r.r && REG[r.r] && REG[r.r].k === "country" ? 4 : 5.2); map.flyTo({ center: [r.x, r.y], zoom: z, padding: { left: panelRight(), right: 0, top: 0, bottom: 0 }, duration: 900 }); }

/* ---------- right column and legend ---------- */
// in the flat view the map can be dragged past its edges and zoomed out until the world is small
const FREE = (ll, z) => ({ center: new maplibregl.LngLat(Math.max(-540, Math.min(540, ll.lng)), Math.max(-89, Math.min(89, ll.lat))), zoom: z });
function freeFlat() { try { map.setTransformConstrain(proj === "mercator" ? FREE : null); } catch (e) {} }
function buildTr() {
  $("#trBody").innerHTML = '<div class="bases" style="margin-top:6px">' + CulpritsBasemaps.list.map((b) => '<label><input type="radio" name="bm" value="' + b[0] + '"' + (b[0] === BM.current() ? " checked" : "") + "> " + esc(b[1]) + "</label>").join("") + "</div>" +
    '<div class="psec">View</div><div class="seg"><button class="btn' + (proj === "globe" ? " on" : "") + '" data-proj="globe">Globe</button><button class="btn' + (proj === "mercator" ? " on" : "") + '" data-proj="mercator">Flat</button></div>' +
    '<div class="psec">Colour the dots by</div><div class="seg">' + [["sector", "What they do"], ["harm", "Harm score"], ["tier", "Who owns them"]].map(([k, l]) => '<button class="btn' + (S.colour === k ? " on" : "") + '" data-colour="' + k + '">' + l + "</button>").join("") + "</div>";
  document.querySelectorAll("input[name=bm]").forEach((i) => i.onchange = () => BM.set(i.value));
  document.querySelectorAll("[data-proj]").forEach((b) => b.onclick = () => { proj = b.dataset.proj; map.setProjection({ type: proj }); freeFlat(); buildTr(); });
  document.querySelectorAll("[data-colour]").forEach((b) => b.onclick = () => { S.colour = b.dataset.colour; buildTr(); paint(); buildLeg(); buildList(); });
}
function buildLeg() {
  let h = "";
  if (S.colour === "sector") {
    h += '<div class="mute" style="font-size:11.4px;margin:2px 0 3px">Dot colour: what the company does. Click to hide or show.</div>' + SECT.map((s, i) => '<div class="li' + (S.sec.has(i) ? "" : " off") + '" data-lsec="' + i + '" data-tip="' + esc(SECT_TIP[s]) + '"><span class="sw" style="background:' + secSw(i) + '"></span>' + esc(s) + '<span class="n">' + fmt(TOT.sec[i]) + "</span></div>").join("");
  } else if (S.colour === "harm") {
    h += '<div class="mute" style="font-size:11.4px;margin:2px 0 3px">Dot colour: Worth Rises\' harm score, 3 to 15.</div><div class="li' + (S.harm.has(-1) ? "" : " off") + '" data-lharm="-1"><span class="sw" style="background:' + harmCol(0, 1) + '"></span>Not scored<span class="n">' + fmt(TOT.harm[0]) + "</span></div>" +
      HARM_BANDS.map((b, i) => '<div class="li' + (S.harm.has(i) ? "" : " off") + '" data-lharm="' + i + '"><span class="sw" style="background:' + harmCol([7, 9, 10, 12, 13, 15][i], 1) + '"></span>' + b[0] + (i >= 3 ? " · divestment target" : "") + '<span class="n">' + fmt(TOT.harm[i + 1]) + "</span></div>").join("");
  } else {
    h += '<div class="mute" style="font-size:11.4px;margin:2px 0 3px">Dot colour: who owns the company.</div>' + TIER.map((t, i) => '<div class="li' + (S.tier.has(i) ? "" : " off") + '" data-ltier="' + i + '" data-tip="' + esc(t[1] + ": " + t[2]) + '"><span class="sw" style="background:' + tierCol(i, 1) + '"></span>' + esc(t[0]) + '<span class="n">' + fmt(TOT.tier[i]) + "</span></div>").join("");
  }
  const sz = [[null, "not given"], [10, "$10M"], [1000, "$1B"], [100000, "$100B"]];
  h += '<div class="psec" style="margin-top:10px">Dot size: yearly revenue' + QM("All of the company's revenue as Worth Rises records it, not only its prison business. The 2,000 or so companies with no revenue figure get the smallest dot.") + "</div>" +
    '<div class="sizes">' + sz.map(([v, l]) => { const d = 2 * (v ? 2.4 + 1.25 * Math.log10(1 + v) : 2.2) * 1.05; return "<span><i style='width:" + d + "px;height:" + d + "px'></i>" + l + "</span>"; }).join("") + "</div>" +
    '<div class="psec" style="margin-top:10px">Layers</div>' +
    '<label class="chk" data-tip="Shades each state and country by how many of the companies now shown have their headquarters there."><input type="checkbox" id="shadeChk"' + (S.shade ? " checked" : "") + "> Shade by number of headquarters</label>" +
    '<div class="ramp">' + P.shade.map((c) => '<span style="background:' + c + ';opacity:.8"></span>').join("") + '</div><div class="rlab"><span>1–4</span><span>5–19</span><span>20–49</span><span>50–149</span><span>150+</span></div>' +
    '<label class="chk" data-tip="When a company box is open, curved lines join it to the parent companies, related companies and investors that Worth Rises links to it."><input type="checkbox" id="ownChk"' + (S.own ? " checked" : "") + "> Ownership lines for the open company</label>" +
    '<label class="chk" data-tip="Draws every parent-company and investor link among the companies now shown. Many lines lead to a handful of owners such as Platinum Equity."><input type="checkbox" id="allOwnChk"' + (S.allOwn ? " checked" : "") + "> All ownership links</label>" +
    '<div class="psec" style="margin-top:10px">Where the dot sits</div>' +
    '<div class="li"><span class="sw" style="background:' + secSw(0) + '"></span>Solid: at the headquarters address<span class="n">' + fmt(R.filter((r) => r.ad).length) + '</span></div>' +
    '<div class="li"><span class="sw" style="background:transparent;box-shadow:0 0 0 1.5px ' + secSw(0) + '"></span>Ring: no address found, placed somewhere in its state<span class="n">' + fmt(R.filter((r) => !r.ad).length) + '</span></div>' +
    '<p class="mute" style="font-size:11.2px;margin:6px 0 0;line-height:1.45">Worth Rises records only the state of each headquarters. Addresses come from the companies\' own websites, their SEC filings, or corrections added by hand. A ring is not an address.</p>';
  $("#legBody").innerHTML = h;
  const tg = (set, v) => { if (set.has(v)) set.delete(v); else set.add(v); };
  document.querySelectorAll("[data-lsec]").forEach((e) => e.onclick = () => { tg(S.sec, +e.dataset.lsec); apply(); });
  document.querySelectorAll("[data-lharm]").forEach((e) => e.onclick = () => { tg(S.harm, +e.dataset.lharm); apply(); });
  document.querySelectorAll("[data-ltier]").forEach((e) => e.onclick = () => { tg(S.tier, +e.dataset.ltier); apply(); });
  $("#shadeChk").onchange = (e) => { S.shade = e.target.checked; paint(); };
  $("#ownChk").onchange = (e) => { S.own = e.target.checked; drawOwn(); };
  $("#allOwnChk").onchange = (e) => { S.allOwn = e.target.checked; drawOwn(); };
}

/* ---------- company box ---------- */
const isUrl = (s) => /^(https?:\/\/|www\.)/i.test(s);
function link(u, label) { const h = /^https?:/i.test(u) ? u : "http://" + u; return '<a href="' + esc(h) + '" target="_blank" rel="noopener">' + esc(label || u) + "</a>"; }
function srcHtml(v) {
  if (!v) return "";
  if (typeof v === "object") return "See " + coLink(v.see);
  const parts = String(v).split(/;\s*/);
  return parts.map((p) => {
    const m = p.match(/^(.*?)\s*\((https?:[^)]+)\)\s*$/);
    if (m) return esc(m[1]) + " (" + link(m[2], "link") + ")";
    const m2 = p.match(/^(.*?\))\s*(https?:\S+)$/) || p.match(/^(PrivCo \(employees\));?\s*(https?:\S+)$/);
    if (m2) return esc(m2[1]) + " " + link(m2[2], shortUrl(m2[2]));
    if (isUrl(p)) return link(p, shortUrl(p));
    return esc(CORR[p] || p);
  }).join("; ");
}
function shortUrl(u) { try { const x = new URL(/^https?:/i.test(u) ? u : "http://" + u); return x.hostname.replace(/^www\./, "") + (x.pathname.length > 1 ? x.pathname.slice(0, 28) + (x.pathname.length > 28 ? "…" : "") : ""); } catch (e) { return u; } }
const coLink = (k) => '<a href="#" data-co="' + k + '" onclick="return false">' + esc(R[k].n) + "</a>";
function refChips(arr) { return '<div class="chips">' + arr.map((x) => x[0] >= 0 ? '<span data-co="' + x[0] + '">' + esc(x[1]) + "</span>" : '<span class="nolink" data-tip="Named by Worth Rises but not a record of its own in the database.">' + esc(x[1]) + "</span>").join("") + "</div>"; }
function dragable() {
  const det = $("#det"), grip = $("#detGrip"); let sx, sy, ox, oy, on = false;
  const down = (e) => { if (e.target.closest("a,button,.chips span,[data-co],input,select")) return; on = true; det.classList.add("dragging"); const r = det.getBoundingClientRect(); sx = e.clientX; sy = e.clientY; ox = r.left; oy = r.top; det.style.transform = "none"; det.style.left = ox + "px"; det.style.top = oy + "px"; e.preventDefault(); };
  grip.addEventListener("pointerdown", down);
  document.addEventListener("pointermove", (e) => { if (!on) return; det.style.left = ox + e.clientX - sx + "px"; det.style.top = oy + e.clientY - sy + "px"; });
  document.addEventListener("pointerup", () => { on = false; det.classList.remove("dragging"); });
}
function showDet(html) { const d = $("#det"); $("#detBody").innerHTML = html; d.classList.add("open"); d.scrollTop = 0; }
function closeDet() { $("#det").classList.remove("open"); const d = $("#det"); d.style.transform = ""; d.style.left = ""; d.style.top = ""; S.region = null; setSel(null); hiRegion(null); }
$("#detX").onclick = closeDet;
document.addEventListener("keydown", (e) => { if (e.key === "Escape") { if ($(".page.open")) { document.querySelectorAll(".page").forEach((p) => p.classList.remove("open")); } else closeDet(); } });

function openCo(k, keep) {
  const r = R[k]; S.region = null; setSel(k); hiRegion(null);
  const secs = r.sec.map((i) => SECT[i]).join(" · ");
  const where = r.r ? (r.hq && r.hq !== r.r ? esc(r.hq) + " (" + esc(r.r) + ")" : esc(r.r)) : "headquarters not recorded";
  const ADS = { website: "the company's own website", SEC: "its filings with the U.S. Securities and Exchange Commission", correction: "a correction added by hand" };
  const adLine = r.ad ? '<div class="hp-sub" style="margin-top:-4px">' + esc([r.ad[0], r.ad[1], r.ad[2] + " " + r.ad[3]].filter((x) => x && x.trim()).join(", ")) + ' <span class="mute">· from ' + (/^https?:/.test(r.ad[5]) ? '<a href="' + esc(r.ad[5]) + '" target="_blank" rel="noopener">' + ADS[r.ad[4]] + "</a>" : ADS[r.ad[4]]) + (r.ad[6] === "zip" ? ", placed at its ZIP code" : "") + "</span></div>" : '<div class="hp-sub" style="margin-top:-4px"><span class="mute">No street address found. The ring is placed somewhere in ' + (r.r ? esc(r.r) : "the not-recorded block") + ", not at the company.</span></div>";
  const sub = [r.r ? "Headquartered in " + where : "Headquarters not recorded", r.fy ? "founded " + esc(r.fy) : "", r.em ? fmt(r.em) + " employees" : ""].filter(Boolean).join(" · ");
  let h = '<div class="hp-k">' + esc(secs) + "</div><h3>" + esc(r.n) + '</h3><div class="hp-sub">' + sub + "</div>" + adLine;
  const fl = [];
  if (!r.ac) fl.push('<span class="flag dim">No longer active</span>');
  if (r.dv) fl.push('<span class="flag hot" data-tip="Harm score above 10. Worth Rises recommends investors sell their shares.">Divestment target</span>');
  if (r.lb) fl.push('<span class="flag hot" data-tip="Uses the work of incarcerated people, or sells goods they made.">Prison labour</span>');
  if (r.dt) fl.push('<span class="flag hot" data-tip="Holds contracts tied to immigration detention.">Immigration detention</span>');
  if (r.ro) fl.push('<span class="flag" data-tip="Worth Rises\' flag \'Prison Industry Revenue Only\'.">Prison industry revenue only</span>');
  if (fl.length) h += '<div class="flags">' + fl.join("") + "</div>";
  // harm
  h += '<div class="hp-h">Harm score</div>';
  if (r.h) {
    const c = harmCol(r.h, 1), parts = r.hs || [];
    h += '<div class="score"><b style="color:' + c + '">' + r.h + '</b><span class="mute">out of 15' + (r.h > 10 ? ", above the line of 10 where Worth Rises calls for divestment" : ", at or below the divestment line of 10") + "</span></div>";
    if (parts.length) h += '<div class="bars">' + [["How serious the harm is", parts[0]], ["How responsible the company is", parts[1]], ["How it answers campaigners", parts[2]]].map(([l, v]) => '<span class="mute">' + l + '</span><span class="bar"><i style="width:' + (v / 5 * 100) + "%;background:" + c + '"></i></span><span>' + v + " / 5</span>").join("") + "</div>";
    h += '<p class="m">Each part runs from 1 to 5. Higher is worse on every part. Worth Rises adapted the scoring from the American Friends Service Committee\'s Investigate project and calls it subjective.</p>';
  } else h += '<p class="m">Worth Rises has not scored this company. Of the ' + fmt(R.length) + " companies in the database, " + fmt(TOT.harm[0]) + " have no score, mostly small private firms.</p>";
  // what it sells
  if (r.sub.length) h += '<div class="hp-h">What it sells to prisons, jails or detention</div><div class="chips">' + r.sub.map((i) => '<span data-subf="' + i + '"' + (S.sub === i ? ' class="on" data-tip="Click again to show every company"' : ' data-tip="Show only companies in this subsector"') + ">" + esc(SUBS[i]) + "</span>").join("") + "</div>";
  // money
  const kv = [];
  if (r.rv) kv.push(["Yearly revenue", money(r.rv) + (r.ry ? " (" + esc(r.ry) + ")" : "") + '<div class="mute" style="font-size:11.6px">All of the company\'s revenue, not only its prison business.</div>']);
  if (r.ps) kv.push(["Political spending since 2010", "$" + fmt(r.ps) + '<div class="mute" style="font-size:11.6px">As recorded by the National Institute on Money in Politics.' + (r.n === "ABB Group" ? " This figure matches GEO Group's to the dollar in the source, which suggests a copying error there; it is shown as published." : "") + "</div>"]);
  if (r.tk) kv.push(["Stock ticker", esc(r.tk)]);
  if (r.ex) kv.push(["Lead executive", esc(r.ex)]);
  if (r.aq) kv.push(["Last acquired", esc(r.aq)]);
  if (r.w) kv.push(["Website", link(r.w, shortUrl(r.w))]);
  if (kv.length) h += '<div class="hp-h">Money and people</div><table class="kv">' + kv.map(([a, b]) => "<tr><th>" + a + "</th><td>" + b + "</td></tr>").join("") + "</table>";
  // ownership
  h += '<div class="hp-h">Who owns it</div><p><b style="font-weight:400;color:' + tierCol(r.t, 1) + '">' + TIER[r.t][0] + '</b> <span class="mute">(' + TIER[r.t][1] + ")</span>. " + esc(TIER[r.t][2]) + "</p>";
  if (r.iv && r.iv.length) h += '<p class="m" style="margin-bottom:2px">Owned by or invested in by</p>' + refChips(r.iv);
  else if (r.ow) h += '<p class="m" style="margin-bottom:2px">Owner or investor</p><div class="chips"><span class="nolink">' + esc(r.ow) + "</span></div>";
  if (r.pa && r.pa.length) h += '<p class="m" style="margin-bottom:2px">Parent ' + (r.pa.length > 1 ? "companies" : "company") + "</p>" + refChips(r.pa);
  if (r.ch && r.ch.length) h += '<p class="m" style="margin-bottom:2px">Related companies (' + r.ch.length + ")" + QM("Worth Rises' 'related companies': mostly subsidiaries and companies owned or bought by this one.") + "</p>" + refChips(r.ch);
  const nl = links(r).length; if (nl && S.own) h += '<p class="m">The curved lines on the map join this company to the ' + nl + " linked " + (nl > 1 ? "records that have dots" : "record that has a dot") + " of " + (nl > 1 ? "their" : "its") + " own.</p>";
  if (r.no) h += '<div class="hp-h">Worth Rises\' note</div><p>' + esc(r.no) + "</p>";
  // sources
  const sr = [["Evidence of prison or jail business", r.sc], ["Evidence of immigration detention business", r.sd], ["Evidence of prison labour", r.sl], ["Financial figures", r.sf], ["Other source", r.so]].filter((x) => x[1]);
  if (sr.length) h += '<div class="hp-h">Where Worth Rises found it</div>' + sr.map(([l, v]) => '<div class="src"><span class="sl">' + l + ":</span> " + srcHtml(v) + "</div>").join("");
  h += '<div class="foot">Record ' + esc(r.i) + ' in Worth Rises\' <a href="https://worthrises.org/database" target="_blank" rel="noopener">Prison Industry Corporate Database</a> (CC BY-NC-SA 4.0).</div>';
  showDet(h);
  document.querySelectorAll("[data-subf]").forEach((e) => e.onclick = () => {
    const i = +e.dataset.subf;
    if (S.sub === i) { if (SUBSNAP) Object.assign(S, SUBSNAP); else S.sub = -1; SUBSNAP = null; }
    else { const sv = SUBSNAP || snap(); resetF(); SUBSNAP = sv; S.sub = i; }
    buildKey(); apply(); openCo(k, true);
  });
}

/* ---------- region box ---------- */
function hiRegion(nm) {
  const g = nm ? REG[nm] : null;
  map.setFilter("us-hi", ["==", ["get", "name"], g && g.k === "state" ? nm : ""]);
  map.setFilter("cty-hi", ["==", ["get", "iso3"], g && g.k === "country" ? g.iso : ""]);
}
function openRegion(nm, keep) {
  setSel(null); S.region = nm; hiRegion(nm);
  const all = R.filter((r) => r.reg === nm), sh = all.filter(pass).sort(SORTS.harm[1]);
  const bySec = SECT.map((_, i) => sh.filter((r) => r.sec[0] === i).length);
  let h = '<div class="hp-k">' + (REG[nm] && REG[nm].k === "state" ? "U.S. state" : REG[nm] && REG[nm].k === "country" ? "Country" : "Headquarters") + "</div><h3>" + esc(nm) + "</h3>" +
    '<div class="hp-sub">' + fmt(all.length) + " " + (all.length === 1 ? "company has its" : "companies have their") + " headquarters here" + (sh.length !== all.length ? "; " + fmt(sh.length) + " match the current filters" : "") + ".</div>";
  if (sh.length < all.length) h += '<p class="m"><a href="#" id="regAll" onclick="return false">Clear the filters to list all ' + fmt(all.length) + '</a></p>';
  if (sh.length) {
    h += '<div class="secbar">' + bySec.map((n, i) => n ? '<span style="flex:' + n + ";background:" + secSw(i) + '" data-tip="' + esc(SECT[i]) + ": " + n + '"></span>' : "").join("") + "</div>";
    const top = (fn, l) => { const x = sh.filter(fn).length; return x ? x + " " + l : ""; };
    const facts = [top((r) => r.dv, "divestment targets"), top((r) => r.lb, "tied to prison labour"), top((r) => r.dt, "in immigration detention"), top((r) => !r.ac, "no longer active")].filter(Boolean);
    if (facts.length) h += '<p class="m">' + facts.join(" · ") + "</p>";
    h += '<div class="hp-h">Companies, highest harm score first</div><div class="rlist scroll">' + sh.map((r) => '<div class="fi" data-co="' + r.k + '"><span class="sw" style="background:' + swatchOf(r) + '"></span><span class="nm">' + esc(r.n) + '</span><span class="v">' + (r.h ? "harm " + r.h : "") + (r.rv ? (r.h ? " · " : "") + money(r.rv) : "") + "</span></div>").join("") + "</div>";
  }
  if (!r_isUS(nm) && nm !== "Not recorded") h += '<p class="m" style="margin-top:10px">Companies based outside the United States appear because they sell to U.S. prisons, jails or immigration detention.</p>';
  showDet(h);
  const ra = $("#regAll"); if (ra) ra.onclick = () => { resetF(); buildKey(); apply(); openRegion(nm); return false; };
}
const r_isUS = (nm) => REG[nm] && REG[nm].k === "state";

/* ---------- pages ---------- */
function pages() {
  const ps = R.filter((r) => r.ps).sort((a, b) => b.ps - a.ps);
  const psSum = ps.reduce((a, r) => a + r.ps, 0);
  const inv = {}; R.forEach((r) => (r.iv || []).forEach((x) => { inv[x[1]] = (inv[x[1]] || 0) + 1; }));
  const invTop = Object.entries(inv).sort((a, b) => b[1] - a[1]).slice(0, 6);
  const ops = R.filter((r) => r.sub.indexOf(SUBS.indexOf("Private Prison Operator")) >= 0);
  const k15 = R.filter((r) => r.h === 15).sort((a, b) => a.n.localeCompare(b.n));
  const nm = (n) => { const r = R.find((x) => x.n === n || x.n.indexOf(n) === 0); return r ? coLink(r.k) : esc(n); };
  const usN = R.filter((r) => r_isUS(r.reg)).length, abN = R.filter((r) => REG[r.reg] && REG[r.reg].k === "country").length;
  const topStates = Object.keys(REG).filter(r_isUS).sort((a, b) => REG[b].n - REG[a].n).slice(0, 5);
  $("#about").innerHTML = "<h2>About this map</h2>" +
    "<p>Prisons, jails, probation offices and immigration detention centres buy much of what they run on from companies: the food, the phone service, the medical care, the buildings, the vans, the software. This map places every company in one public list of those sellers: the Prison Industry Corporate Database, kept by Worth Rises, a U.S. nonprofit that campaigns against profit-making in the prison system.</p>" +
    "<p>Worth Rises covers the United States only. Its companion, <a href='prison_industry_world.html'>The Captive Market, Worldwide</a>, gathers the same kind of companies elsewhere from public contract records.</p>" +
    "<p>The database holds " + fmt(R.length) + " companies and investors. " + fmt(usN) + " have their headquarters in the United States, led by " + topStates.map((s) => esc(s) + " (" + REG[s].n + ")").join(", ") + ". Another " + fmt(abN) + " are based abroad, mostly in Canada, the United Kingdom, France, Germany and Japan, and sell into the U.S. system. " + REG["Not recorded"].n + " have no headquarters recorded.</p>" +
    "<h3>What the companies do</h3>" +
    "<p>The largest group, " + fmt(TOT.sec[0]) + " companies, sells equipment: mattresses, uniforms, locks, kitchen gear, cameras, restraints. " + fmt(TOT.sec[1]) + " design, build or finance prisons and jails. Then come the companies whose income depends on the people held inside and their families: " + fmt(TOT.sec[SECT.indexOf("Telecom")]) + " phone, video-call and call-monitoring firms, " + fmt(TOT.sec[SECT.indexOf("Food & Commissary")]) + " food and commissary firms, " + fmt(TOT.sec[SECT.indexOf("Financial Services")]) + " money-transfer, release-card and payment firms, and " + fmt(TOT.sec[SECT.indexOf("Community Corrections")]) + " firms in bail, private probation and electronic monitoring. " + ops.length + " records are private prison operators, among them " + nm("GEO Group") + " and " + nm("CoreCivic") + ".</p>" +
    "<h3>Who owns them</h3>" +
    "<p>Behind the suppliers sit " + fmt(TOT.sec[SECT.indexOf("Investors")]) + " investors. The owners linked to the most companies in the database are " + invTop.map(([n, c]) => esc(n) + " (" + c + ")").join(", ") + ". In all, " + fmt(TOT.tier[2]) + " companies are owned by investment firms, which Worth Rises puts in a tier of their own. The lines on the map (the <i>All ownership links</i> layer, on by default) run from many companies to these few owners.</p>" +
    "<h3>Harm scores and divestment</h3>" +
    "<p>Worth Rises scored " + fmt(R.length - TOT.harm[0]) + " of the companies on three questions, each from 1 to 5: how serious the human-rights harm tied to the company is, how responsible the company is for it, and how it has answered campaigners. A total above 10 puts the company on Worth Rises' divestment list, " + fmt(TOT.dv) + " companies in all. " + k15.length + " companies score the full 15: " + k15.map((r) => coLink(r.k)).join(", ") + ".</p>" +
    "<p>The database also marks " + fmt(TOT.lb) + " companies that use or sell prison labour and " + fmt(TOT.dt) + " with immigration-detention business.</p>" +
    "<h3>Political spending</h3>" +
    "<p>For " + ps.length + " companies the database gives political spending since 2010, from the National Institute on Money in Politics, $" + fmt(psSum) + " in all. The largest figures:</p>" +
    "<table><tr><th>Company</th><th class='r'>Since 2010</th></tr>" + ps.slice(0, 8).map((r) => "<tr><td>" + coLink(r.k) + "</td><td class='r'>$" + fmt(r.ps) + "</td></tr>").join("") + "</table>" +
    "<p>ABB Group's figure is identical to GEO Group's to the dollar in the source, which looks like a copying error in the database; the map shows it as published and flags it in ABB's box.</p>" +
    "<h3>How to read the map</h3>" +
    "<ul><li>Each dot is one company. Its colour shows what it does (switch to harm score or ownership in the Basemap box). Bigger dots took in more yearly revenue; that is all their revenue, not only the prison part.</li>" +
    "<li>The database gives only the state (inside the U.S.) or the country (outside it) of each headquarters. Solid dots sit at the address found for " + fmt(R.filter((r) => r.ad).length) + " companies on their own websites, in SEC filings or in corrections added by hand. Rings, the other " + fmt(R.filter((r) => !r.ad).length) + ", are spread evenly across their state or country for counting and comparison; a ring is not an address. In Canada, China and Australia the spread is kept to the populated south or east.</li>" +
    "<li>Faded dots are companies that have closed, merged or been bought.</li>" +
    "<li>Click a dot for the company's record, or click a state or country for the list of companies based there. Lines show who owns whom.</li></ul>" +
    "<h3>How much of the industry is here</h3>" +
    "<p>Worth Rises describes the database as covering more than 4,000 corporations; every one of its " + fmt(R.length) + " published records is on the map. Its purchase records come from five states (California, Florida, New York, Ohio and Texas) plus the federal prison system and immigration contracts, with others drawn from trade-association member lists, reports and news. Suppliers that sell mostly to counties, cities or the other 45 states' prison systems are therefore likely under-counted; how many is not known.</p>";
  $("#method").innerHTML = "<h2>Method and sources</h2>" +
    "<h3>Source</h3><p>Worth Rises, <a href='https://worthrises.org/database' target='_blank' rel='noopener'>The Prison Industry Corporate Database</a>, read from the data file behind its public web app (" + fmt(R.length) + " records, downloaded 18 December 2026). Licence: Creative Commons BY-NC-SA 4.0, as stated in the app; this map is a non-commercial adaptation under the same licence. Worth Rises' <a href='https://worthrises.org/corpdata-methodology' target='_blank' rel='noopener'>methodology page</a> defines the fields. The book drawn from the same research is <a href='https://worthrises.org/theprisonindustry' target='_blank' rel='noopener'>The Prison Industry: How It Works and Who Profits</a> (The New Press, 2024).</p>" +
    "<h3>What was kept</h3><p>Every record and every field the app publishes: name, activity status, founding year, year last acquired, headquarters, employees, lead executive, owner and investors, parent and related companies, ownership tier, stock ticker, sectors, subsectors, harm score and its three parts, divestment flag, prison labour and immigration detention flags, revenue and revenue year, the 'prison industry revenue only' flag, political spending since 2010, notes, website, and the source of each finding. Nothing was removed or merged. Where a source field names another company in the database ('See GTL'), the map links to that company.</p>" +
    "<h3>Dates of the underlying data</h3><p>According to the methodology page: California spending 2018; Florida, New York and Ohio fiscal year 2017; Texas fiscal year 2016; immigration (ICE) spending July 2017 to June 2018 and contracts to July 2018; trade associations as of April 2018. Revenue years in the records run from 2017 to 2025, most often 2022 and 2025.</p>" +
    "<h3>Finding addresses</h3><p>Worth Rises gives a website for most companies but no address. For each U.S. company the map read the company's own home, contact and about pages and kept the first U.S. street address whose state matched the state Worth Rises records (" + fmt(R.filter((r) => r.ad && r.ad[4] === "website").length) + " companies). For listed companies with no address on their site, it took the business address from their filings with the Securities and Exchange Commission when the state matched (" + fmt(R.filter((r) => r.ad && r.ad[4] === "SEC").length) + "). Corrections added by hand are kept in the file prison-industry-src/address_corrections.csv. Addresses were placed with the U.S. Census Bureau geocoder, or at the ZIP code's centre where the street could not be matched. An address on a website can be a sales office rather than the headquarters.</p>" +
    "<h3>Placing the rings</h3><p>Headquarters are recorded as a U.S. state or a country. U.S. state outlines come from the U.S. Census Bureau's cartographic boundaries via the us-atlas package; country outlines from the house boundary file. Within each state or country the companies with no address found are set on an even, slightly jittered grid so every ring can be seen and counted; Canada, China and Australia are limited to their populated bands, and France, the Netherlands, New Zealand and Chile to their main territory. A few headquarters were recorded as a region or city and are placed in their country: Ontario, British Columbia and Vancouver (Canada), Bavaria (Germany), Beijing (China), England (United Kingdom). The " + REG["Not recorded"].n + " records with no headquarters sit in a labelled block in the Atlantic.</p>" +
    "<h3>Sizes and colours</h3><p>Dot area grows with the logarithm of yearly revenue, so a company a thousand times larger draws a few times larger rather than a thousand. Harm-score bands follow Worth Rises' divestment line: scores of 11 and above are divestment targets.</p>" +
    "<h3>Known gaps and quirks in the source</h3><ul><li>Purchase records come from only five states plus federal sources (see About).</li><li>ABB Group's political spending equals GEO Group's to the dollar ($27,859,866).</li><li>A few spellings are inconsistent in the source (UK and United Kingdom, New Zeland, Washington, D.C. and District of Columbia); they are grouped for placement and shown as written in each box.</li><li>" + (R.length - R.filter((r) => r.rv).length) + " records have no revenue figure.</li></ul>" +
    "<h3>Basemaps</h3><p>The house basemaps: imagery © Esri, Maxar; hillshade © Esri; labels © CARTO and OpenStreetMap contributors; vector tiles from OpenFreeMap.</p>";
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
function regionAt(pt) {
  const us = map.queryRenderedFeatures(pt, { layers: ["us-fill"] });
  if (us.length && REG[us[0].properties.name]) return us[0].properties.name;
  const c = map.queryRenderedFeatures(pt, { layers: ["cty-fill"] });
  if (c.length) { const iso = c[0].properties.iso3; const nm = Object.keys(REG).find((k) => REG[k].iso === iso && REG[k].k === "country"); if (nm && iso !== "USA") return nm; }
  return null;
}
function init() {
  addLayers(); ready = true; order();
  $("#lede").innerHTML = fmt(R.length) + " corporations and investors that do business with U.S. prisons, jails, probation and immigration detention. The companies come from Worth Rises' Prison Industry Corporate Database, which records only their state; their addresses were gathered for this map from the companies' own websites, their SEC filings and corrections added by hand. Each dot is one company: solid at its address, a ring spread across its state where no address was found.";
  buildTr(); buildKey(); buildLeg(); pages(); apply(); dragable();
  let ctyDone = false; map.on("sourcedata", (e) => { if (!ctyDone && e.sourceId === "cty" && map.isSourceLoaded("cty")) { ctyDone = true; shadeRegions(); } });
  setTimeout(() => home(0), 50);
  map.on("mousemove", (e) => {
    const f = map.queryRenderedFeatures([[e.point.x - 3, e.point.y - 3], [e.point.x + 3, e.point.y + 3]], { layers: ["co"] });
    if (f.length) {
      const r = R[f[f.length - 1].properties.k]; map.getCanvas().style.cursor = "pointer";
      if (hovReg && hovReg !== S.region) hiRegion(S.region);
      hovReg = null;
      tip("<b style='font-weight:400;color:#f0ece4'>" + esc(r.n) + "</b><br><span class='mute'>" + esc(r.sec.map((i) => SECT[i]).join(" · ")) + (r.h ? " · harm " + r.h : "") + "</span>", e.originalEvent.clientX, e.originalEvent.clientY);
      return;
    }
    const nm = regionAt(e.point);
    if (nm) { map.getCanvas().style.cursor = "pointer"; if (nm !== hovReg) { hovReg = nm; hiRegion(nm); } tip("<b style='font-weight:400;color:#f0ece4'>" + esc(nm) + "</b><br><span class='mute'>" + fmt(REGN[nm] || 0) + " of " + fmt(REG[nm].n) + " companies shown · click for the list</span>", e.originalEvent.clientX, e.originalEvent.clientY); }
    else { map.getCanvas().style.cursor = ""; if (hovReg) { hovReg = null; hiRegion(S.region); } tip(null); }
  });
  map.on("mouseout", () => { tip(null); });
  map.on("click", (e) => {
    const f = map.queryRenderedFeatures([[e.point.x - 3, e.point.y - 3], [e.point.x + 3, e.point.y + 3]], { layers: ["co"] });
    if (f.length) { openCo(f[f.length - 1].properties.k); return; }
    const nm = regionAt(e.point);
    if (nm) openRegion(nm);
  });
}
})();
