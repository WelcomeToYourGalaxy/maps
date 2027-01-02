(function () {
"use strict";
const $ = (s) => document.querySelector(s);
const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const D = DATA, R = D.R, SECT = D.SECT, BUY = D.B, FAC = D.F, CN = D.CN, TT = D.T, WSUBS = D.WSUBS, STATES = new Set(D.STATES);
const fmt = (n) => Number(n).toLocaleString("en-US");
const money = (v, cur) => (cur ? cur + " " : "") + Number(v).toLocaleString("en-US", { maximumFractionDigits: 0 });
const usd = (m) => m >= 1000 ? "$" + (m / 1000).toLocaleString("en-US", { maximumFractionDigits: 1 }) + " billion" : "$" + m.toLocaleString("en-US", { maximumFractionDigits: 1 }) + " million";
R.forEach((r, i) => {
  r.k = i; r.sec = r.sec || [14]; r.s = r.s || []; r.lc = (r.n + " " + (r.n2 || "")).toLowerCase(); r.b = r.b || []; r.C = r.C || []; r.op = r.op || []; r.nC = r.nC || 0;
  const w = r.w; r.h = w ? w.h || 0 : 0; r.t = w ? w.t : 5; r.ac = w ? w.ac : 1; r.wsub = w && w.sub ? w.sub : [];
  r.off = r.x == null; // no known place: listed by name, not drawn
  r.ring = r.lo === "contract"; // no address, drawn at the prison its contracts were for
  r.reg = r.st || r.cc || "";
});

/* ---------- words ---------- */
const SRC = {
  WR: ["Worth Rises database (U.S.)", "Companies that do business with U.S. prisons, jails, probation and immigration detention, from Worth Rises' Prison Industry Corporate Database."],
  EU: ["EU tender awards", "Contract awards published in the EU's Tenders Electronic Daily by prison and probation services, 2016 to December 2026. Until 2020 this includes the United Kingdom's prisons."],
  UK: ["UK contract awards", "Contract awards on the UK government's Contracts Finder linked to prisons, probation, youth custody and immigration detention, 2015 to 2026."],
  CA: ["Canada contract disclosures", "Contracts over C$10,000 disclosed by the Correctional Service of Canada and the Parole Board of Canada."],
  AU: ["Australian contract records", "Contracts over A$10,000 disclosed by Queensland Corrective Services, and Australian federal contracts on AusTender tied to immigration detention or corrections, 2016 to 2026."],
  OP: ["Runs, built or financed a facility", "Companies named in official or press sources as running, building or financing a prison or immigration detention centre outside the United States."] };
const SRCK = ["WR", "EU", "UK", "CA", "AU", "OP"];
const KIND = { prison: "Prison", immigration: "Immigration detention" };
const STAT = { current: "Running now", former: "Returned to the state", unknown: "Current status not checked" };
const TIER = [
  ["Public, aimed at prisons", "Tier 1a", "A company traded on a stock exchange that has a business unit, sales staff or marketing aimed at prisons and jails."],
  ["Public, other", "Tier 1b", "A company traded on a stock exchange whose prison business Worth Rises judges to be unintended or unknowing."],
  ["Owned by investment firms", "Tier 2", "Owned by, or heavily invested in by, a private-equity firm, hedge fund or other investment firm."],
  ["Large private", "Tier 3", "Privately owned, with an estimated $200 million or more in yearly revenue."],
  ["Small private", "Tier 4", "Privately owned, with under $200 million in estimated yearly revenue."],
  ["Not in Worth Rises", "", "Companies found only in the contract records or facility sources. Worth Rises gives ownership tiers to U.S. records only."],
];
const SECT_TIP = {
  "Food & Commissary": "Food for prison kitchens, catering, and the stores (commissaries) and care packages that people held and their families pay for.",
  "Healthcare": "Medicines, medical equipment and health or social-care services.",
  "Construction & Maintenance": "Design, building, engineering, repair and upkeep of prisons.",
  "Equipment & Supplies": "Furniture, clothing, bedding, locks, restraints, tools, metal, paper and other goods.",
  "Technology & Telecom": "Computers, software and data systems; phone and video calls, tablets and messaging for people held, and monitoring of those calls.",
  "Security & Surveillance": "Security equipment and guarding, scanners, cameras and alarms.",
  "Transport": "Vehicles, fleet services and freight, moving people in custody, and deportation flights.",
  "Programmes, Education & Work": "Education, training, work, chaplaincy and resettlement services, and companies that use or sell the work of people held.",
  "Prison & Detention Operators": "Companies that run, build or finance prisons, jails or immigration detention centres, or manage their purchasing and services.",
  "Staffing & Business Services": "Staff agencies, consultants, translation and other business services.",
  "Financial Services": "Money transfers to people held, release cards, payment processing, banking and insurance.",
  "Energy & Utilities": "Fuel, electricity, gas and heating.",
  "Cleaning & Waste": "Cleaning, laundry, pest control and waste.",
  "Community Supervision": "Bail bonds, private probation, electronic monitoring, halfway houses and day-reporting centres outside prison walls.",
  "Other": "Companies or contracts that fit none of the other groups.",
  "Investors": "Banks, private-equity firms and other investors that own or finance prison companies (Worth Rises records).",
};
const CORR = {
  "TDCJ Spending": "Texas prison system (TDCJ) spending records, fiscal year 2016", "NYS DOCCS Spending": "New York State prison system (DOCCS) spending records, fiscal year 2017",
  "California Spending Data - 2018": "California state spending records, 2018", "California Spending Data": "California state spending records",
  "OH DRC Spending": "Ohio prison system (Department of Rehabilitation and Correction) spending records, fiscal year 2017", "FL DOC Spending": "Florida prison system (Department of Corrections) spending records, fiscal year 2017",
  "FBOP Spending": "Federal Bureau of Prisons spending records", "Oklahoma State Contracts": "Oklahoma state contracts", "Texas State Contracts": "Texas state contracts",
  "Florida State Contracts": "Florida state contracts", "New Jersey State Contracts": "New Jersey state contracts", "NYS DOCCS Securus Contract": "New York State prison system's contract with Securus",
  "See website": "The company's own website", "See other source": "The other source listed below", "See corrections source": "The corrections source listed above",
  "GovSpend": "GovSpend government purchasing records", "PrivCo": "PrivCo (private-company financial data)", "Bloomberg": "Bloomberg", "FactSet": "FactSet",
};

/* ---------- colours matched to each basemap ---------- */
const PAL = {
  satellite: { ui: ["#4f7a52", "#b3d39a", "#0a120c"], card: "rgba(10,18,12,.94)", edge: "#2a3d2c", tint: "#e3ecd8", shade: ["#3c5e38", "#5c8452", "#80a86c", "#a8c78f", "#d3e2c0"], dot: "#0b130d", ln: "#e8efe0" },
  night:     { ui: ["#326c9f", "#95c6e4", "#06101c"], card: "rgba(8,16,26,.94)", edge: "#1d3147", tint: "#b9c8da", shade: ["#2c4466", "#4a6690", "#6d8bb8", "#8fa9cc", "#c2d2e6"], dot: "#06101c", ln: "#cfdbea" },
  outlines:  { ui: ["#4f6f8f", "#a9c4dc", "#0c1012"], card: "rgba(14,18,20,.94)", edge: "#2c3640", tint: "#e2e5e8", shade: ["#3a5168", "#56708a", "#7a90a8", "#9eb0c2", "#c9d3dc"], dot: "#0c1012", ln: "#e2e5e8" },
  atlas:     { ui: ["#3f6b45", "#a9c79a", "#0c140e"], card: "rgba(12,20,14,.94)", edge: "#2f4632", tint: null, shade: ["#c7cfb6", "#a3ae8a", "#7f8c66", "#5d6a48", "#3e4a30"], dot: "#f1e7d0", ln: "#2b2a24", light: true },
  hell:      { ui: ["#8e3a3e", "#e8aaa4", "#14080a"], card: "rgba(22,9,11,.94)", edge: "#4a2226", tint: "#efc4bd", shade: ["#7a1f26", "#a3393c", "#c4615f", "#dc928c", "#efc4bd"], dot: "#14080a", ln: "#f2dcd6" },
};
// sixteen sector colours, muted and earthy; no orange, yellow or neon
const SC_DARK = ["#bba590", "#9fcfbc", "#c2a79a", "#a9b8c9", "#8ea6d4", "#c6b6da", "#b4c69a", "#d79b97", "#c47f7f", "#88bfd1", "#cfb0c4", "#a3a08a", "#7fb8a4", "#a68bb5", "#958f84", "#ece6d8"];
const SC_LIGHT = ["#6e5644", "#2f6e5c", "#6a4a3e", "#4f5f72", "#34507f", "#5e4e7c", "#4c5b39", "#873a3a", "#7a2e2e", "#2a6178", "#7a4b64", "#5b5a40", "#1f5e4e", "#5a3f6a", "#5a5348", "#2b2620"];
const SR_DARK = { WR: "#d79b97", EU: "#8ea6d4", UK: "#c6b6da", CA: "#9fcfbc", AU: "#b4c69a", OP: "#c47f7f" }, SR_LIGHT = { WR: "#873a3a", EU: "#34507f", UK: "#5e4e7c", CA: "#2f6e5c", AU: "#4c5b39", OP: "#7a2e2e" };
const TC_DARK = ["#c47f7f", "#d79b97", "#c6b6da", "#8ea6d4", "#a9b8c9", "#7d7a72"], TC_LIGHT = ["#7a2e2e", "#873a3a", "#5e4e7c", "#34507f", "#4f5f72", "#7d7a72"];
const HR_DARK = ["#cdc3d6", "#c9a7b8", "#c4899a", "#b86b7b", "#a24d5e", "#8a3446"], HR_LIGHT = ["#8c7d9c", "#8a6178", "#87485c", "#7d3446", "#6e2434", "#5a1626"];
const UNSC = ["#7d7a72", "#8a857a"];
const hex = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
const mix = (a, b, t) => { if (!b) return a; const x = hex(a), y = hex(b); return "#" + x.map((v, i) => Math.round(v + (y[i] - v) * t).toString(16).padStart(2, "0")).join(""); };
let curBase = "satellite", P = PAL.satellite;
const tintT = { satellite: 0.12, night: 0.16, outlines: 0.1, hell: 0.2 };
const secCol = (i) => P.light ? SC_LIGHT[i] : mix(SC_DARK[i], P.tint, tintT[curBase] || 0);
const secSw = (i) => mix(SC_DARK[i], P.light ? null : P.tint, P.light ? 0 : (tintT[curBase] || 0));
const mainSrc = (r) => r.s.indexOf("OP") >= 0 ? "OP" : r.s.indexOf("WR") >= 0 ? "WR" : r.s[0];
const srcCol = (s, sw) => (P.light && !sw) ? SR_LIGHT[s] : SR_DARK[s];
const tierCol = (i, sw) => (P.light && !sw) ? TC_LIGHT[i] : TC_DARK[i];
const harmBand = (h) => h <= 0 ? -1 : h <= 7 ? 0 : h <= 9 ? 1 : h <= 10 ? 2 : h <= 12 ? 3 : h <= 13 ? 4 : 5;
const harmCol = (h, sw) => { const b = harmBand(h); if (b < 0) return UNSC[(P.light && !sw) ? 0 : 1]; return ((P.light && !sw) ? HR_LIGHT : HR_DARK)[b]; };
// size and influence scores, worked out for this map (see Method); both run from 3 to 15 like the harm score
const ZC_DARK = ["#c9d4d3", "#a6c1c4", "#82abb4", "#5f93a3", "#46798e"], ZC_LIGHT = ["#8a9c9f", "#67858d", "#486e7a", "#2f5868", "#1a4052"];
const UC_DARK = ["#a9a5b3", "#c6c0da", "#b3a7d2", "#9f8ec7", "#8c77bb", "#7c62b0"], UC_LIGHT = ["#a5a0b0", "#8d84a6", "#75679a", "#5f4c8a", "#4a3577", "#351f61"];
const zOf = (r) => r.z ? r.z[0] : 0, uOf = (r) => r.u ? r.u[0] : 3;
const zBand = (v) => v <= 0 ? -1 : v <= 3 ? 0 : v <= 6 ? 1 : v <= 9 ? 2 : v <= 12 ? 3 : 4;
const uBand = (v) => v <= 3 ? -1 : v === 4 ? 0 : v === 5 ? 1 : v <= 7 ? 2 : v <= 9 ? 3 : v <= 12 ? 4 : 5;
const ramp = (D1, L1, b, sw) => b < 0 ? UNSC[(P.light && !sw) ? 0 : 1] : ((P.light && !sw) ? L1 : D1)[b];
const zCol = (v, sw) => ramp(ZC_DARK, ZC_LIGHT, zBand(v), sw), uCol = (v, sw) => ramp(UC_DARK, UC_LIGHT, uBand(v), sw);
const ZB = [["Size not known", 0], ["3 · very small", 3], ["5–6 · small", 6], ["8–9 · mid-sized", 9], ["11–12 · large", 12], ["14–15 · giant", 15]];
const UB = [["3 · nothing found", 3], ["4 · very little", 4], ["5", 5], ["6–7", 7], ["8–9", 9], ["10–12", 12], ["13–15", 15]];
const B6 = () => new Set([-1, 0, 1, 2, 3, 4]), B7 = () => new Set([-1, 0, 1, 2, 3, 4, 5]);
const Z_TIP = "How big the whole company is, not only its prison business. Worked out for this map: 1 to 5 points for yearly revenue and 1 to 5 for number of staff, averaged and put on the same 3 to 15 scale as the harm score.";
const U_TIP = "How much pull the company has in general. Worked out for this map: 1 to 5 points each for lobbying and political money, for ownership ties to other companies here, and for business with governments. Totals run from 3 to 15.";
const HARM_BANDS = ["6–7", "8–9", "10", "11–12", "13", "14–15"];

/* ---------- state ---------- */
const allSec = () => new Set(SECT.map((_, i) => i));
const S = { sec: allSec(), src: new Set(SRCK), cc: "", q: "", ops: false, grp: false, harm: new Set([-1, 0, 1, 2, 3, 4, 5]), tier: new Set([0, 1, 2, 3, 4, 5]), act: new Set([1, 0]),
  dv: false, lb: false, dt: false, ps: false, ro: false, sub: -1, sort: "nC", colour: "sector", size: "equal",
  ess: "", precise: false, shade: true, buyLines: true, grpLines: true, facLines: true, showFac: true, hideSolid: false, hideRing: false, facHide: new Set(), zs: B6(), us: B7(), own: true, allOwn: true, sel: null, selF: null, region: null, limit: 150 };
const SUBOP = [WSUBS.indexOf("Private Prison Operator"), WSUBS.indexOf("Immigration Detention Operator")].filter((i) => i >= 0);
const WSI = (re) => WSUBS.map((s, i) => re.test(s) ? i : -1).filter((i) => i >= 0);
const SUB_CALL = WSI(/^(Prison Communications|Tablets|Telecom Surveillance)/), SUB_MONEY = WSI(/^(Cash & Release Cards|Money Transfers|Agency Payment Processing|Commissary)$/), SUB_IMM = WSI(/^Immigration Detention Operator$/);
const hasSub = (r, list) => r.wsub.some((x) => list.indexOf(x) >= 0);
const ESSAY_F = {
  calls: (r) => hasSub(r, SUB_CALL), ops: (r) => r.s.indexOf("OP") >= 0 || hasSub(r, SUBOP),
  det: (r) => (r.w && r.w.dt) || hasSub(r, SUB_IMM) || r.op.some((o) => FAC[o[0]] && FAC[o[0]].k === "immigration"),
  lb: (r) => !!(r.w && r.w.lb), health: (r) => r.sec.indexOf(1) >= 0, money: (r) => hasSub(r, SUB_MONEY), em: (r) => r.sec.indexOf(13) >= 0,
  tag: (r) => r.g === "G4S" || r.g === "Serco", nauru: (r) => r.cc === "AU" || r.cc === "NR", ps: (r) => !!(r.w && r.w.ps),
};
// Colouring or sizing by a figure leaves only the companies that have it: [test, what it is called in the notes]
const NEED = {
  harm: [(r) => r.h > 0, "a harm score"], zs: [(r) => !!r.z, "a size score"], us: [(r) => uOf(r) > 3, "an influence score of 4 or more (3 means nothing was found)"],
  tier: [(r) => r.t < 5, "a recorded type of owner"], contracts: [(r) => r.nC > 0, "contract records"], revenue: [(r) => !!(r.w && r.w.rv), "a recorded revenue"] };
function pass(r) {
  if (NEED[S.colour] && !NEED[S.colour][0](r)) return false;
  if (NEED[S.size] && !NEED[S.size][0](r)) return false;
  if (S.ess && ESSAY_F[S.ess] && !ESSAY_F[S.ess](r)) return false;
  if (S.precise && (r.ring || r.off)) return false;
  if (S.hideRing && r.ring) return false;
  if (S.hideSolid && !r.ring && !r.off) return false;
  if (!r.sec.some((s) => S.sec.has(s))) return false;
  if (!r.s.some((s) => S.src.has(s))) return false;
  if (S.cc && r.cc !== S.cc) return false;
  if (S.ops && r.s.indexOf("OP") < 0 && !r.wsub.some((x) => SUBOP.indexOf(x) >= 0)) return false;
  if (S.grp && !r.g) return false;
  if (!S.harm.has(harmBand(r.h))) return false;
  if (!S.zs.has(zBand(zOf(r)))) return false;
  if (!S.us.has(uBand(uOf(r)))) return false;
  if (!S.tier.has(r.t)) return false;
  if (!S.act.has(r.ac ? 1 : 0)) return false;
  const w = r.w || {};
  if (S.dv && !w.dv) return false; if (S.lb && !w.lb) return false; if (S.dt && !w.dt) return false;
  if (S.ps && !w.ps) return false; if (S.ro && !w.ro) return false;
  if (S.sub >= 0 && r.wsub.indexOf(S.sub) < 0) return false;
  if (S.q && r.lc.indexOf(S.q) < 0) return false;
  return true;
}
S.how = false;
let SHOWN = R.slice();
const colOf = (r) => S.colour === "source" ? srcCol(mainSrc(r)) : S.colour === "harm" ? harmCol(r.h) : S.colour === "zs" ? zCol(zOf(r)) : S.colour === "us" ? uCol(uOf(r)) : S.colour === "tier" ? tierCol(r.t) : secCol(r.sec[0]);
const swatchOf = (r) => S.colour === "source" ? srcCol(mainSrc(r), 1) : S.colour === "harm" ? harmCol(r.h, 1) : S.colour === "zs" ? zCol(zOf(r), 1) : S.colour === "us" ? uCol(uOf(r), 1) : S.colour === "tier" ? tierCol(r.t, 1) : secSw(r.sec[0]);
const radOf = (r) => S.size === "contracts" ? (r.nC ? 2.1 + 1.45 * Math.log10(1 + r.nC) : 1.8) : S.size === "zs" ? (r.z ? 1.6 + 0.42 * r.z[0] : 1.8) : S.size === "us" ? 1.2 + 0.46 * uOf(r) : S.size === "revenue" ? (r.w && r.w.rv ? 2.4 + 1.25 * Math.log10(1 + r.w.rv) : 1.8) : 3;

/* ---------- map ---------- */
let map = null, ready = false, proj = "globe";
const FC = (f) => ({ type: "FeatureCollection", features: f });
function panelRight() { try { const r = $("#key").getBoundingClientRect(); if (r.width && r.right < innerWidth * 0.6) return r.right + 10; } catch (e) {} return 0; }
function rightBox() { try { const r = $("#rcol").getBoundingClientRect(); if (r.width && r.left > innerWidth * 0.5) return innerWidth - r.left + 10; } catch (e) {} return 0; }
const BM = CulpritsBasemaps.create("map", { initial: "satellite", projection: "globe", center: [-40, 42], zoom: 1.8,
  onApply: (k) => { curBase = k; P = PAL[k] || PAL.satellite; const rs = document.documentElement.style; rs.setProperty("--accent", P.ui[0]); rs.setProperty("--accent-hi", P.ui[1]); rs.setProperty("--bg", P.ui[2]); rs.setProperty("--card", P.card); rs.setProperty("--line", P.edge);
    if (ready) { order(); paint(); buildKey(); buildLeg(); if (S.sel != null) openCo(S.sel); else if (S.selF != null) openFac(S.selF); else if (S.region) openRegion(S.region); } },
  onReady: () => init() });
map = BM.maplibre; window._map = map;
map.addControl(new maplibregl.NavigationControl({ showCompass: false }), "bottom-right");
map.once("idle", () => { const a = map.getContainer().querySelector(".maplibregl-ctrl-attrib"); if (a) { a.classList.remove("maplibregl-compact-show"); a.removeAttribute("open"); } });
function home(dur) {
  const L = panelRight(), Rr = rightBox();
  map.flyTo({ center: [-42, 44], zoom: proj === "globe" ? 1.95 : 1.6, padding: { left: L, right: Rr, top: 0, bottom: 0 }, duration: dur == null ? 1200 : dur });
}
const FREE = (ll, z) => ({ center: new maplibregl.LngLat(Math.max(-540, Math.min(540, ll.lng)), Math.max(-89, Math.min(89, ll.lat))), zoom: z });
function freeFlat() { try { map.setTransformConstrain(proj === "mercator" ? FREE : null); } catch (e) {} }
const IDS = [];
function order() { const st = map.getStyle(); if (!st) return; const mine = new Set(IDS); const first = st.layers.find((l) => !mine.has(l.id) && (l.type === "symbol" || l.id === "labels")); IDS.forEach((id) => { if (map.getLayer(id)) map.moveLayer(id, first ? first.id : undefined); }); }
const BOUND_URL = "https://welcometoyourgalaxy.github.io/culprits/data/boundaries.geojson";
const SHADE_EXPR = () => ["match", ["coalesce", ["feature-state", "b"], -1], 0, P.shade[0], 1, P.shade[1], 2, P.shade[2], 3, P.shade[3], 4, P.shade[4], "rgba(0,0,0,0)"];
const ZR = (plus) => ["interpolate", ["linear"], ["zoom"]].concat([[1, 0.55], [2.5, 0.75], [4, 0.95], [6, 1.25], [9, 1.7]].flatMap(([z, m]) => [z, ["+", plus, ["*", ["get", "r"], m]]]));
const STROKE = () => ["case", ["==", ["get", "p"], 1], P.dot, ["get", "c"]];
// facilities are drawn as diamonds so they can't be mistaken for the rings of companies with no address
function addDia() {
  if (map.hasImage("fac-dia")) return;
  const n = 64, c = document.createElement("canvas"); c.width = c.height = n; const g = c.getContext("2d");
  g.fillStyle = "#fff"; g.beginPath(); g.moveTo(n / 2, 2); g.lineTo(n - 2, n / 2); g.lineTo(n / 2, n - 2); g.lineTo(2, n / 2); g.closePath(); g.fill();
  map.addImage("fac-dia", g.getImageData(0, 0, n, n), { sdf: true, pixelRatio: 2 });
}
const DIA = (c) => '<span class="sw dia" style="background:radial-gradient(circle,' + c + ' 0 22%,' + P.dot + ' 27%);box-shadow:0 0 0 1.6px ' + c + '"></span>';
function addLayers() {
  const T = (spec) => { map.addLayer(spec); IDS.push(spec.id); };
  map.addSource("cty", { type: "geojson", data: BOUND_URL, promoteId: "iso3" });
  map.addSource("us", { type: "geojson", data: D.US, promoteId: "name" });
  T({ id: "cty-fill", type: "fill", source: "cty", paint: { "fill-color": SHADE_EXPR(), "fill-opacity": 0.34 } });
  T({ id: "us-fill", type: "fill", source: "us", paint: { "fill-color": SHADE_EXPR(), "fill-opacity": 0.34 } });
  T({ id: "us-line", type: "line", source: "us", paint: { "line-color": "rgba(240,236,228,0.28)", "line-width": ["interpolate", ["linear"], ["zoom"], 2, 0.3, 6, 0.9] } });
  T({ id: "cty-hi", type: "line", source: "cty", filter: ["==", ["get", "iso3"], ""], paint: { "line-color": "#f0ece4", "line-width": 1.4 } });
  T({ id: "us-hi", type: "line", source: "us", filter: ["==", ["get", "name"], ""], paint: { "line-color": "#f0ece4", "line-width": 1.4 } });
  map.addSource("lines", { type: "geojson", data: FC([]) });
  T({ id: "lines", type: "line", source: "lines", layout: { "line-cap": "round" }, paint: { "line-color": ["get", "c"], "line-width": ["get", "w"], "line-opacity": ["get", "o"], "line-dasharray": [2, 1.2] } });
  map.addSource("buy", { type: "geojson", data: FC([]) });
  T({ id: "buy", type: "circle", source: "buy", paint: { "circle-radius": 2.6, "circle-color": P.ln, "circle-stroke-color": P.dot, "circle-stroke-width": 1, "circle-opacity": 0.95 } });
  map.addSource("co", { type: "geojson", data: FC([]) });
  T({ id: "co", type: "circle", source: "co", paint: { "circle-color": ["case", ["==", ["get", "p"], 1], ["get", "c"], "rgba(0,0,0,0)"], "circle-radius": ZR(0),
      "circle-opacity": ["case", ["==", ["get", "a"], 1], 0.92, 0.5],
      "circle-stroke-color": STROKE(), "circle-stroke-width": ["interpolate", ["linear"], ["zoom"], 2, ["case", ["==", ["get", "p"], 1], 0.3, 1.0], 6, ["case", ["==", ["get", "p"], 1], 0.8, 1.6]],
      "circle-stroke-opacity": ["case", ["==", ["get", "a"], 1], 0.85, 0.45] } });
  map.addSource("fac", { type: "geojson", data: FC([]) });
  addDia();
  const DS = (k) => ["interpolate", ["linear"], ["zoom"], 1, 0.3 * k, 5, 0.46 * k, 9, 0.66 * k];
  T({ id: "fac", type: "symbol", source: "fac", layout: { "icon-image": "fac-dia", "icon-size": DS(1), "icon-allow-overlap": true, "icon-ignore-placement": true }, paint: { "icon-color": ["get", "c"] } });
  T({ id: "fac-in", type: "symbol", source: "fac", layout: { "icon-image": "fac-dia", "icon-size": DS(0.66), "icon-allow-overlap": true, "icon-ignore-placement": true }, paint: { "icon-color": P.dot, "icon-opacity": 0.9 } });
  T({ id: "fac-core", type: "circle", source: "fac", paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 1.2, 5, 1.9, 9, 2.8], "circle-color": ["get", "c"] } });
  map.addSource("sel", { type: "geojson", data: FC([]) });
  T({ id: "sel-ring", type: "circle", source: "sel", paint: { "circle-color": "rgba(0,0,0,0)", "circle-radius": ZR(5), "circle-stroke-color": P.ln, "circle-stroke-width": 1.6 } });
}
const facCol = (f) => f.k === "immigration" ? (P.light ? "#5e4e7c" : mix("#c6b6da", P.tint, 0.1)) : (P.light ? "#7a2e2e" : mix("#d79b97", P.tint, 0.1));
function paint() {
  if (!ready) return;
  const f = SHOWN.filter((r) => !r.off).map((r) => ({ type: "Feature", properties: { k: r.k, c: colOf(r), r: radOf(r), p: r.ring ? 0 : 1, a: r.ac ? 1 : 0 }, geometry: { type: "Point", coordinates: [r.x, r.y] } }));
  f.sort((a, b) => a.properties.r - b.properties.r);
  map.getSource("co").setData(FC(f));
  map.getSource("fac").setData(FC(S.showFac && S.src.has("OP") ? FAC.filter((x) => !S.facHide.has(x.k)).map((x) => ({ type: "Feature", properties: { k: x.id, c: facCol(x) }, geometry: { type: "Point", coordinates: [x.x, x.y] } })) : []));
  map.setPaintProperty("co", "circle-stroke-color", STROKE()); addDia(); map.setPaintProperty("fac-in", "icon-color", P.dot);
  map.setPaintProperty("sel-ring", "circle-stroke-color", P.ln); map.setPaintProperty("buy", "circle-color", P.ln); map.setPaintProperty("buy", "circle-stroke-color", P.dot);
  ["cty-fill", "us-fill"].forEach((id) => { map.setPaintProperty(id, "fill-color", SHADE_EXPR()); map.setLayoutProperty(id, "visibility", S.shade ? "visible" : "none"); });
  shadeRegions(); drawLines();
}
const bandOf = (n) => n >= 500 ? 4 : n >= 100 ? 3 : n >= 30 ? 2 : n >= 5 ? 1 : n >= 1 ? 0 : -1;
let REGN = {}, CN_N = {};
const ISO3 = Object.assign({}, D.I3 || {});
function shadeRegions() {
  REGN = {}; CN_N = {};
  SHOWN.forEach((r) => { if (r.st) REGN[r.st] = (REGN[r.st] || 0) + 1; if (r.cc) CN_N[r.cc] = (CN_N[r.cc] || 0) + 1; });
  STATES.forEach((s) => { try { map.setFeatureState({ source: "us", id: s }, { b: bandOf(REGN[s] || 0) }); } catch (e) {} });
  Object.keys(ISO3).forEach((c2) => { if (c2 === "US") return; try { map.setFeatureState({ source: "cty", id: ISO3[c2] }, { b: bandOf(CN_N[c2] || 0) }); } catch (e) {} });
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
const ownLinks = (r) => { const w = r.w || {}, out = []; ["pa", "ch", "iv"].forEach((f) => (w[f] || []).forEach((x) => { if (x[0] >= 0) out.push(x[0]); })); return out; };
function drawLines() {
  if (!ready) return;
  const f = [], bpts = [], vis = new Set(SHOWN.map((r) => r.k)), seen = new Set();
  const add = (a, b, strong, key) => { if (key) { if (seen.has(key)) return; seen.add(key); } const g = a && b && arc(a, b); if (g) f.push({ type: "Feature", properties: { c: P.ln, w: strong ? 1.4 : 0.6, o: strong ? 0.8 : 0.28 }, geometry: { type: "LineString", coordinates: g } }); };
  const pt = (r) => r.off ? null : [r.x, r.y];
  if (S.allOwn) R.forEach((r) => { if (!r.w || !vis.has(r.k)) return; ((r.w.pa || []).concat(r.w.iv || [])).forEach((x) => { if (x[0] >= 0 && vis.has(x[0])) add(pt(r), pt(R[x[0]]), false, Math.min(r.k, x[0]) + "|" + Math.max(r.k, x[0])); }); });
  if (S.grpLines) Object.values(GRP).forEach((ks) => { const v = ks.filter((k) => vis.has(k)); for (let i = 1; i < v.length; i++) add(pt(R[v[0]]), pt(R[v[i]]), S.sel != null && (v[0] === S.sel || v[i] === S.sel)); });
  if (S.facLines && S.showFac && S.src.has("OP")) FAC.forEach((x) => !S.facHide.has(x.k) && x.ck.forEach((k) => { if (k >= 0 && vis.has(k)) add(pt(R[k]), [x.x, x.y], S.sel === k || S.selF === x.id); }));
  if (S.sel != null) {
    const r = R[S.sel];
    if (S.own) ownLinks(r).forEach((j) => add(pt(r), pt(R[j]), true, "s" + j));
    if (S.buyLines) r.b.forEach(([bi]) => { const b = BUY[bi]; if (b && b[2] != null) { add(pt(r), [b[2], b[3]], true); bpts.push({ type: "Feature", properties: {}, geometry: { type: "Point", coordinates: [b[2], b[3]] } }); } });
  }
  map.getSource("lines").setData(FC(f)); map.getSource("buy").setData(FC(bpts));
}
const GRP = {}; R.forEach((r) => { if (r.g) (GRP[r.g] = GRP[r.g] || []).push(r.k); });
FAC.forEach((f, i) => { f.id = i; f.ck = f.co.map((nm) => { const r = R.find((x) => x.n === nm && (x.op || []).some((o) => o[0] === i)) || R.find((x) => x.n2 === nm && (x.op || []).some((o) => o[0] === i)); return r ? r.k : -1; }); });
function setSel(k, fk) {
  S.sel = k == null ? null : k; S.selF = fk == null ? null : fk;
  const pts = [];
  if (S.sel != null && !R[S.sel].off) pts.push({ type: "Feature", properties: { r: radOf(R[S.sel]) }, geometry: { type: "Point", coordinates: [R[S.sel].x, R[S.sel].y] } });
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
const cnt = (fn) => R.reduce((n, r) => n + (fn(r) ? 1 : 0), 0);
const TOT = {
  sec: SECT.map((_, i) => cnt((r) => r.sec.indexOf(i) >= 0)), src: Object.fromEntries(SRCK.map((s) => [s, cnt((r) => r.s.indexOf(s) >= 0)])),
  harm: [-1, 0, 1, 2, 3, 4, 5].map((b) => cnt((r) => harmBand(r.h) === b)), tier: [0, 1, 2, 3, 4, 5].map((t) => cnt((r) => r.t === t)), act: [cnt((r) => !r.ac), cnt((r) => r.ac)],
  zs: [-1, 0, 1, 2, 3, 4].map((b) => cnt((r) => zBand(zOf(r)) === b)), us: [-1, 0, 1, 2, 3, 4, 5].map((b) => cnt((r) => uBand(uOf(r)) === b)),
  dv: cnt((r) => r.w && r.w.dv), lb: cnt((r) => r.w && r.w.lb), dt: cnt((r) => r.w && r.w.dt), ps: cnt((r) => r.w && r.w.ps), ro: cnt((r) => r.w && r.w.ro),
  ops: cnt((r) => r.s.indexOf("OP") >= 0 || r.wsub.some((x) => SUBOP.indexOf(x) >= 0)), grp: cnt((r) => !!r.g), sub: WSUBS.map((_, i) => cnt((r) => r.wsub.indexOf(i) >= 0)),
  rings: cnt((r) => r.ring), ca: cnt((r) => r.cc === "CA"), wr: cnt((r) => !!r.w), wrAd: cnt((r) => r.w && !r.ring && !r.off), off: cnt((r) => r.off), caOff: cnt((r) => r.off && r.cc === "CA"), nonUS: cnt((r) => !r.w),
};
const CCOUNT = {}; R.forEach((r) => { if (r.cc) CCOUNT[r.cc] = (CCOUNT[r.cc] || 0) + 1; });
function apply(noPaint) { SHOWN = R.filter(pass); if (!noPaint) paint(); buildList(); buildCounts(); lede2(); }
const NEEDS = () => [...new Set([S.colour, S.size])].filter((k) => NEED[k]);
function lede2() {
  const nd = NEEDS();
  $("#lede2").innerHTML = (SHOWN.length === R.length ? "Showing all " + fmt(R.length) + " companies" : "Showing <b style='color:#f0ece4;font-weight:400'>" + fmt(SHOWN.length) + "</b> of " + fmt(R.length) + " companies") + " and " + FAC.length + " privately run facilities. " + (nd.length ? "The dots are limited to companies with " + nd.map((k) => NEED[k][1]).join(" and ") + ", because they are coloured or sized by it. " : "") +
    "Coverage: in the United States, every company Worth Rises publishes (" + fmt(TOT.wr) + "), though its purchase records come from only five states and the federal prison system. Elsewhere, the prison systems searched hold roughly 5% of the world's prisoners, and even there only contracts large enough to be published appear. China, Brazil, India, Russia and Turkey, among the largest prison systems, publish nothing that could be collected in bulk. " +
    "<a href='#' data-off='1'>" + fmt(TOT.off) + " companies with no known place</a> are listed by name and left off the map, " + fmt(TOT.caOff) + " of them Canadian.";
}
const VIEWS = [
  ["Everything", () => {}],
  ["Prison and detention operators", () => { S.ops = true; }, "Companies that run, build or finance prisons or detention centres, including the private prison and detention operators in Worth Rises' database."],
  ["Multinational groups", () => { S.grp = true; }, "Companies that belong to a group with entities in more than one place on the map, such as Sodexo, Serco or G4S."],
  ["Highest harm scores (14–15)", () => { S.harm = new Set([5]); }, "Worth Rises' harm scores; U.S. database only."],
  ["Biggest companies (14–15)", () => { S.zs = new Set([4]); S.sort = "zs"; }, Z_TIP],
  ["Most influential (10–15)", () => { S.us = new Set([4, 5]); S.sort = "us"; }, U_TIP],
  ["Divestment targets", () => { S.dv = true; }], ["Prison labour", () => { S.lb = true; }], ["Immigration detention", () => { S.dt = true; }],
  ["Political spending", () => { S.ps = true; }], ["Investors", () => { S.sec = new Set([15]); }],
  ["Healthcare", () => { S.sec = new Set([1]); }], ["Food", () => { S.sec = new Set([0]); }], ["Technology & Telecom", () => { S.sec = new Set([4]); }],
];
function resetF() { S.ess = ""; S.precise = false; S.hideSolid = false; S.hideRing = false; S.facHide = new Set(); S.zs = B6(); S.us = B7(); S.sec = allSec(); S.src = new Set(SRCK); S.cc = ""; S.q = ""; S.ops = false; S.grp = false; S.harm = new Set([-1, 0, 1, 2, 3, 4, 5]); S.tier = new Set([0, 1, 2, 3, 4, 5]); S.act = new Set([1, 0]); S.dv = S.lb = S.dt = S.ps = S.ro = false; S.sub = -1; S.limit = 150; SUBSNAP = null; }
let SUBSNAP = null;
const snap = () => ({ ess: S.ess, precise: S.precise, sec: new Set(S.sec), src: new Set(S.src), cc: S.cc, q: S.q, ops: S.ops, grp: S.grp, harm: new Set(S.harm), zs: new Set(S.zs), us: new Set(S.us), tier: new Set(S.tier), act: new Set(S.act), dv: S.dv, lb: S.lb, dt: S.dt, ps: S.ps, ro: S.ro, sub: S.sub });
function buildKey() {
  const ccs = Object.keys(CCOUNT).sort((a, b) => (CN[a] || a).localeCompare(CN[b] || b));
  const subOpts = WSUBS.map((s, i) => [s, i]).sort((a, b) => a[0].localeCompare(b[0])).map(([s, i]) => '<option value="' + i + '"' + (S.sub === i ? " selected" : "") + ">" + esc(s) + " (" + TOT.sub[i] + ")</option>").join("");
  $("#keyBody").innerHTML =
    '<div class="psec">Quick views' + QM("Each button clears the filters and shows one slice of the map.") + "</div>" +
    '<div class="views">' + VIEWS.map((v, i) => '<button class="btn" data-view="' + i + '"' + (v[2] ? ' data-tip="' + esc(v[2]) + '"' : "") + ">" + esc(v[0]) + "</button>").join("") + "</div>" +
    '<div class="psec">Find a company</div><input id="q" class="inp" type="search" placeholder="Type a name, e.g. Sodexo" value="' + esc(S.q) + '">' +
    '<div id="essLine"></div><div class="shown" id="shownLine"></div><div id="flist" class="scroll"></div>' +
    '<div class="psec">Where it is based</div><select id="ccSel" class="subsel"><option value="">Every country (' + Object.keys(CCOUNT).length + ")</option>" + ccs.map((c) => '<option value="' + c + '"' + (S.cc === c ? " selected" : "") + ">" + esc(CN[c] || c) + " (" + fmt(CCOUNT[c]) + ")</option>").join("") + "</select>" +
    '<div class="psec">What they sell' + QM("Worked out from each contract's subject, or taken from Worth Rises' sectors for U.S. records. A company in several groups shows when any of them is on; its dot takes the colour of the first.") + '<span class="lnk" data-all="1">all</span><span class="lnk" data-none="1">none</span></div><div class="fchips" id="secChips"></div>' +
    '<div class="psec">Found in' + QM("Which record names the company. Some appear in more than one.") + '</div><div id="srcBox"></div>' +
    '<div class="psec">Only…</div><div id="flagBox"></div>' +
    '<div class="psec">Size score' + QM(Z_TIP) + '</div><div class="fchips" id="zChips"></div>' +
    '<div class="psec">Influence score' + QM(U_TIP) + '</div><div class="fchips" id="uChips"></div>' +
    '<div class="psec" style="margin-top:20px">Worth Rises fields' + QM("These fields exist only for the U.S. database. Companies found only in other records count as not scored, not in Worth Rises and still in business, and drop out when a box below is ticked.") + "</div>" +
    '<div class="mute" style="font-size:11.4px;margin:-2px 0 4px">What they sell (U.S. subsector)</div><select id="subSel" class="subsel"><option value="-1">Any of the ' + WSUBS.length + " subsectors</option>" + subOpts + "</select>" +
    '<div class="mute" style="font-size:11.4px;margin:6px 0 3px">Harm score' + " " + QM("Worth Rises scores companies 1 to 5 on three things: how serious the human-rights harm is, how responsible the company is for it, and how it has answered campaigners. Totals run from 3 to 15; above 10 means Worth Rises recommends selling off (divesting) shares.") + '</div><div class="fchips" id="harmChips"></div>' +
    '<div class="mute" style="font-size:11.4px;margin:6px 0 3px">Who owns them</div><div class="fchips" id="tierChips"></div>' +
    '<div id="wflagBox" style="margin-top:6px"></div>' +
    '<div class="mute" style="font-size:11.4px;margin:6px 0 3px">Still in business?</div><div class="fchips" id="actChips"></div>' +
    '<div style="margin:14px 0 6px"><button class="btn" id="resetBtn">Clear all filters</button></div>';
  $("#q").addEventListener("input", (e) => { S.q = e.target.value.trim().toLowerCase(); S.limit = 150; apply(); });
  $("#ccSel").addEventListener("change", (e) => { S.cc = e.target.value; S.limit = 150; apply(); });
  $("#subSel").addEventListener("change", (e) => { SUBSNAP = null; S.sub = +e.target.value; S.limit = 150; apply(); });
  $("#resetBtn").onclick = () => { resetF(); buildKey(); apply(); };
  document.querySelectorAll("[data-view]").forEach((b) => b.onclick = () => { resetF(); if (S.sort === "zs" || S.sort === "us") S.sort = "nC"; VIEWS[+b.dataset.view][1](); buildKey(); apply(); });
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
  $("#flagBox").innerHTML = '<label class="chk"><input type="checkbox" data-flag="ops"' + (S.ops ? " checked" : "") + '> Companies that run, built or financed prisons or detention <span class="n">' + fmt(TOT.ops) + "</span></label>" +
    '<label class="chk"><input type="checkbox" data-flag="grp"' + (S.grp ? " checked" : "") + '> Members of a multinational group <span class="n">' + fmt(TOT.grp) + "</span></label>" +
    '<label class="chk" data-tip="Keeps only companies placed at a street address, ZIP code, postcode or town, and the facilities. Hides the rings and the companies with no known place."><input type="checkbox" data-flag="precise"' + (S.precise ? " checked" : "") + '> Only companies placed at their address, postcode or town <span class="n">' + fmt(R.length - TOT.rings - TOT.off) + "</span></label>";
  $("#harmChips").innerHTML = chip(S.harm.has(-1), "Not scored", TOT.harm[0], harmCol(0, 1), 'data-harm="-1"') + HARM_BANDS.map((b, i) => chip(S.harm.has(i), b, TOT.harm[i + 1], harmCol([7, 9, 10, 12, 13, 15][i], 1), 'data-harm="' + i + '"')).join("");
  $("#zChips").innerHTML = ZB.map((b, i) => chip(S.zs.has(i - 1), b[0], TOT.zs[i], zCol(b[1], 1), 'data-zs="' + (i - 1) + '"')).join("");
  $("#uChips").innerHTML = UB.map((b, i) => chip(S.us.has(i - 1), b[0], TOT.us[i], uCol(b[1], 1), 'data-us="' + (i - 1) + '"')).join("");
  $("#tierChips").innerHTML = TIER.map((t, i) => chip(S.tier.has(i), t[0], TOT.tier[i], tierCol(i, 1), 'data-tier="' + i + '"', (t[1] ? t[1] + ": " : "") + t[2])).join("");
  const fl = [["dv", "Divestment target", "Harm score above 10: Worth Rises recommends investors sell their shares."], ["lb", "Using or selling prison labour", "The company uses the work of incarcerated people, or sells goods they made."],
    ["dt", "Immigration detention business", "The company holds contracts tied to U.S. immigration detention."], ["ps", "Political spending recorded", "Political spending since 2010 recorded by the National Institute on Money in Politics."],
    ["ro", "Prison industry revenue only", "Worth Rises' flag 'Prison Industry Revenue Only'. The database does not define it further; it appears to mark companies whose business is prisons and detention alone."]];
  $("#wflagBox").innerHTML = fl.map(([k, l, t]) => '<label class="chk" data-tip="' + esc(t) + '"><input type="checkbox" data-flag="' + k + '"' + (S[k] ? " checked" : "") + "> " + esc(l) + ' <span class="n">' + fmt(TOT[k]) + "</span></label>").join("");
  $("#actChips").innerHTML = chip(S.act.has(1), "Active", TOT.act[1], null, 'data-act="1"') + chip(S.act.has(0), "No longer active", TOT.act[0], null, 'data-act="0"', "Closed, merged or acquired, as Worth Rises records. Faded on the map.");
  document.querySelectorAll("[data-sec]").forEach((e) => e.onclick = () => { tg(S.sec, +e.dataset.sec); apply(); });
  document.querySelectorAll("[data-src]").forEach((e) => e.onchange = () => { tg(S.src, e.dataset.src); apply(); });
  document.querySelectorAll("[data-flag]").forEach((e) => e.onchange = () => { S[e.dataset.flag] = e.checked; apply(); });
  document.querySelectorAll("[data-harm]").forEach((e) => e.onclick = () => { tg(S.harm, +e.dataset.harm); apply(); });
  document.querySelectorAll("[data-zs]").forEach((e) => e.onclick = () => { tg(S.zs, +e.dataset.zs); apply(); });
  document.querySelectorAll("[data-us]").forEach((e) => e.onclick = () => { tg(S.us, +e.dataset.us); apply(); });
  document.querySelectorAll("[data-tier]").forEach((e) => e.onclick = () => { tg(S.tier, +e.dataset.tier); apply(); });
  document.querySelectorAll("[data-act]").forEach((e) => e.onclick = () => { tg(S.act, +e.dataset.act); apply(); });
  buildLeg();
}
const MXEUR = { EUR: 1, GBP: 1.17, CAD: 0.68, AUD: 0.61, HUF: 0.0025, PLN: 0.23, RON: 0.2, SEK: 0.088, CZK: 0.04, DKK: 0.134, NOK: 0.085, BGN: 0.51, CHF: 1.05, ISK: 0.0067, USD: 0.92 }; // rough rates, used only to sort
const mxv = (r) => r.mx ? r.mx[0] * (MXEUR[r.mx[1]] || 0) : 0;
const SORTS = {
  nC: ["Number of contracts", (a, b) => b.nC - a.nC || b.h - a.h || a.n.localeCompare(b.n)],
  mx: ["Largest contract (rough euros)", (a, b) => mxv(b) - mxv(a) || b.nC - a.nC],
  harm: ["Harm score", (a, b) => b.h - a.h || ((b.w || {}).rv || 0) - ((a.w || {}).rv || 0) || a.n.localeCompare(b.n)],
  zs: ["Size score", (a, b) => zOf(b) - zOf(a) || ((b.w || {}).rv || 0) - ((a.w || {}).rv || 0) || a.n.localeCompare(b.n)],
  us: ["Influence score", (a, b) => uOf(b) - uOf(a) || ((b.u && b.u[4].l) || 0) - ((a.u && a.u[4].l) || 0) || a.n.localeCompare(b.n)],
  rv: ["Revenue (U.S. records)", (a, b) => ((b.w || {}).rv || 0) - ((a.w || {}).rv || 0) || a.n.localeCompare(b.n)],
  ps: ["Political spending", (a, b) => ((b.w || {}).ps || 0) - ((a.w || {}).ps || 0) || b.h - a.h],
  az: ["Name", (a, b) => a.n.localeCompare(b.n)],
  cc: ["Country", (a, b) => (CN[a.cc] || "").localeCompare(CN[b.cc] || "") || b.nC - a.nC],
};
const rowVal = (r) => {
  const w = r.w || {};
  if (S.sort === "mx") return r.mx ? money(r.mx[0], r.mx[1]) : "";
  if (S.sort === "harm") return r.h ? "harm " + r.h : "";
  if (S.sort === "zs") return r.z ? "size " + r.z[0] : "";
  if (S.sort === "us") return "influence " + uOf(r);
  if (S.sort === "rv") return w.rv ? usd(w.rv) : "";
  if (S.sort === "ps") return w.ps ? "$" + fmt(w.ps) : "";
  if (S.sort === "cc" || S.sort === "az") return esc(r.st || CN[r.cc] || r.cc || "");
  return r.nC ? fmt(r.nC) + (r.nC === 1 ? " contract" : " contracts") : r.op.length ? "runs a facility" : r.h ? "harm " + r.h : "";
};
const rowsHtml = (list) => list.map((r) => '<div class="fi" data-co="' + r.k + '"><span class="sw" style="' + (r.off ? "background:transparent;box-shadow:none;border:1px dotted " + swatchOf(r) : r.ring ? "background:transparent;box-shadow:0 0 0 1.5px " + swatchOf(r) : "background:" + swatchOf(r)) + '"></span><span class="nm">' + esc(r.n) + '</span><span class="v">' + rowVal(r) + "</span></div>").join("");
function buildList() {
  if (!$("#flist")) return;
  const eL = $("#essLine"), es = S.ess ? ESSAYS.find((m) => m.f === S.ess) : null;
  eL.innerHTML = es ? '<div class="essf">Showing the companies behind <a href="#" data-ess="' + es.id + '">' + esc(es.title) + '</a><button type="button" class="tog" id="essOff" title="Show every company again">\u00d7</button></div>' : "";
  if (es) $("#essOff").onclick = () => { S.ess = ""; buildKey(); apply(); };
  const list = SHOWN.slice().sort(SORTS[S.sort][1]);
  $("#shownLine").innerHTML = "<b>" + fmt(list.length) + "</b> shown, sorted by <select id='sortSel'>" + Object.keys(SORTS).map((k) => '<option value="' + k + '"' + (k === S.sort ? " selected" : "") + ">" + SORTS[k][0] + "</option>").join("") + "</select>";
  $("#sortSel").onchange = (e) => { S.sort = e.target.value; buildList(); };
  $("#flist").innerHTML = rowsHtml(list.slice(0, S.limit)) + (list.length > S.limit ? '<div class="more" id="moreBtn">Show ' + Math.min(300, list.length - S.limit) + " more of " + fmt(list.length - S.limit) + "</div>" : "");
  const m = $("#moreBtn"); if (m) m.onclick = () => { S.limit += 300; buildList(); };
}
document.addEventListener("click", (e) => {
  const mo = e.target.closest && e.target.closest("[data-more]"); if (mo) { e.preventDefault(); mo.nextElementSibling.hidden = false; mo.remove(); return; }
  const c = e.target.closest && e.target.closest("[data-co]"); if (c) { e.preventDefault(); const r = R[+c.dataset.co]; openCo(r.k); if (!r.off) fly([r.x, r.y], ZOOM_LO[r.lo] || 4.5); return; }
  const o = e.target.closest && e.target.closest("[data-off]"); if (o) { e.preventDefault(); openOff(o.dataset.off); return; }
  const f = e.target.closest && e.target.closest("[data-fac]"); if (f) { e.preventDefault(); openFac(+f.dataset.fac); fly([FAC[+f.dataset.fac].x, FAC[+f.dataset.fac].y], 9); return; }
  const m = e.target.closest && e.target.closest("[data-ess]"); if (m) { e.preventDefault(); openEssay(m.dataset.ess); }
});
const ZOOM_LO = { street: 13, zip: 11, postcode: 11, registry: 11, town: 10, facility: 9, contract: 10 };
function fly(ll, z) { map.flyTo({ center: ll, zoom: Math.max(map.getZoom(), z || 4.5), padding: { left: panelRight(), right: rightBox(), top: 0, bottom: 0 }, duration: 1100 }); }

/* ---------- right column and legend ---------- */
function needNote(k, what) {
  const n = NEED[k] ? cnt(NEED[k][0]) : 0;
  return '<div class="mute" style="font-size:11.6px;line-height:1.4;margin:4px 0 0">' + (n ? "Only the " + fmt(n) + " companies with " + NEED[k][1] + " are shown. The other " + fmt(R.length - n) + " are hidden." : what) + "</div>";
}
function buildTr() {
  $("#trBody").innerHTML = '<div class="bases" style="margin-top:6px">' + CulpritsBasemaps.list.map((b) => '<label><input type="radio" name="bm" value="' + b[0] + '"' + (b[0] === BM.current() ? " checked" : "") + "> " + esc(b[1]) + "</label>").join("") + "</div>" +
    '<div class="psec">View</div><div class="seg"><button class="btn' + (proj === "globe" ? " on" : "") + '" data-proj="globe">Globe</button><button class="btn' + (proj === "mercator" ? " on" : "") + '" data-proj="mercator">Flat</button></div>' +
    '<div class="psec">Colour the dots by</div><div class="seg">' + [["sector", "What they sell"], ["source", "Where they were found"], ["harm", "Harm score"], ["zs", "Size score"], ["us", "Influence score"], ["tier", "Who owns them"]].map(([k, l]) => '<button class="btn' + (S.colour === k ? " on" : "") + '" data-colour="' + k + '">' + l + "</button>").join("") + "</div>" + needNote(S.colour, "Choosing a score or the owners shows only the companies that have that information.") +
    '<div class="psec">Size the dots by</div><div class="seg">' + [["equal", "Same size"], ["contracts", "Contracts"], ["revenue", "Revenue"], ["zs", "Size score"], ["us", "Influence score"]].map(([k, l]) => '<button class="btn' + (S.size === k ? " on" : "") + '" data-size="' + k + '">' + l + "</button>").join("") + "</div>" + needNote(S.size, "Choosing a figure shows only the companies that have it.");
  document.querySelectorAll("input[name=bm]").forEach((i) => i.onchange = () => BM.set(i.value));
  document.querySelectorAll("[data-proj]").forEach((b) => b.onclick = () => { proj = b.dataset.proj; map.setProjection({ type: proj }); freeFlat(); buildTr(); });
  document.querySelectorAll("[data-colour]").forEach((b) => b.onclick = () => { S.colour = b.dataset.colour; buildTr(); apply(); });
  document.querySelectorAll("[data-size]").forEach((b) => b.onclick = () => { S.size = b.dataset.size; buildTr(); apply(); });
}
function buildLeg() {
  const where = '<div class="psec" style="margin-top:0">Where the dot sits</div>' +
    '<div class="li' + (S.hideSolid ? " off" : "") + '" data-lwhere="solid"><span class="sw" style="background:' + secSw(3) + '"></span>Solid: at its address, postcode or town<span class="n">' + fmt(R.length - TOT.rings - TOT.off) + "</span></div>" +
    '<div class="li' + (S.hideRing ? " off" : "") + '" data-lwhere="ring"><span class="sw" style="background:transparent;box-shadow:0 0 0 1.5px ' + secSw(3) + '"></span>Ring: no address, at the prison its contract was for<span class="n">' + fmt(TOT.rings) + "</span></div>" +
    '<div class="li" data-off="1"><span class="sw" style="background:transparent;box-shadow:none;border:1px dotted ' + secSw(3) + '"></span><a>Not on the map: no known place</a><span class="n">' + fmt(TOT.off) + "</span></div>" +
    '<p class="mute" style="font-size:11.2px;margin:6px 0 10px;line-height:1.45">A ring marks where the work was, not where the company is. Companies with no known place are not drawn; click the line above for the list. Worth Rises records only the state of each U.S. headquarters, so addresses for ' + fmt(TOT.wrAd) + " of its " + fmt(TOT.wr) + " companies were gathered from their websites, SEC filings, federal records and corrections. Facilities sit at their town.</p>";
  let h = where;
  const li = (on, data, sw, label, n, tipTxt) => '<div class="li' + (on ? "" : " off") + '" ' + data + (tipTxt ? ' data-tip="' + esc(tipTxt) + '"' : "") + '><span class="sw" style="background:' + sw + '"></span>' + esc(label) + '<span class="n">' + fmt(n) + "</span></div>";
  if (S.colour === "sector") h += '<div class="mute" style="font-size:11.4px;margin:2px 0 3px">Dot colour: what the company sells. Click to hide or show.</div>' + SECT.map((s, i) => li(S.sec.has(i), 'data-lsec="' + i + '"', secSw(i), s, TOT.sec[i], SECT_TIP[s])).join("");
  else if (S.colour === "source") h += '<div class="mute" style="font-size:11.4px;margin:2px 0 3px">Dot colour: the record the company was found in.</div>' + SRCK.map((s) => li(S.src.has(s), 'data-lsrc="' + s + '"', srcCol(s, 1), SRC[s][0], TOT.src[s], SRC[s][1])).join("");
  else if (S.colour === "harm") h += '<div class="mute" style="font-size:11.4px;margin:2px 0 3px">Dot colour: Worth Rises\' harm score, 3 to 15 (U.S. database only).</div>' + HARM_BANDS.map((b, i) => li(S.harm.has(i), 'data-lharm="' + i + '"', harmCol([7, 9, 10, 12, 13, 15][i], 1), b + (i >= 3 ? " · divestment target" : ""), TOT.harm[i + 1])).join("");
  else if (S.colour === "zs") h += '<div class="mute" style="font-size:11.4px;margin:2px 0 3px">Dot colour: how big the company is, 3 to 15.' + QM(Z_TIP) + "</div>" + ZB.map((b, i) => li(S.zs.has(i - 1), 'data-lzs="' + (i - 1) + '"', zCol(b[1], 1), b[0], TOT.zs[i])).slice(1).join("");
  else if (S.colour === "us") h += '<div class="mute" style="font-size:11.4px;margin:2px 0 3px">Dot colour: how much pull the company has, 4 to 15.' + " " + QM(U_TIP) + "</div>" + UB.map((b, i) => li(S.us.has(i - 1), 'data-lus="' + (i - 1) + '"', uCol(b[1], 1), b[0], TOT.us[i])).slice(1).join("");
  else h += '<div class="mute" style="font-size:11.4px;margin:2px 0 3px">Dot colour: who owns the company (U.S. database only).</div>' + TIER.map((t, i) => li(S.tier.has(i), 'data-ltier="' + i + '"', tierCol(i, 1), t[0], TOT.tier[i], (t[1] ? t[1] + ": " : "") + t[2])).slice(0, 5).join("");
  h += '<div class="psec" style="margin-top:10px">Diamonds: privately run facilities</div>' +
    '<div class="li' + (S.facHide.has("prison") ? " off" : "") + '" data-lfac="prison">' + DIA(facCol({ k: "prison" })) + 'Prison outside the U.S.<span class="n">' + FAC.filter((f) => f.k === "prison").length + "</span></div>" +
    '<div class="li' + (S.facHide.has("immigration") ? " off" : "") + '" data-lfac="immigration">' + DIA(facCol({ k: "immigration" })) + 'Immigration detention outside the U.S.<span class="n">' + FAC.filter((f) => f.k === "immigration").length + "</span></div>";
  if (S.size === "zs" || S.size === "us") {
    const rz = (v) => S.size === "zs" ? 1.6 + 0.42 * v : 1.2 + 0.46 * v;
    h += '<div class="psec" style="margin-top:10px">Dot size: ' + (S.size === "zs" ? "size score" : "influence score") + QM(S.size === "zs" ? Z_TIP + " Companies whose size is not known are hidden." : U_TIP) + "</div>" +
      '<div class="sizes">' + [S.size === "us" ? 4 : 3, 7, 11, 15].map((v) => { const d = 2 * rz(v) * 1.05; return "<span><i style='width:" + d + "px;height:" + d + "px'></i>" + v + "</span>"; }).join("") + "</div>";
  } else if (S.size !== "equal") {
    const sz = S.size === "contracts" ? [[1, "1"], [10, "10"], [100, "100"], [1000, "1,000"]] : [[10, "$10M"], [1000, "$1B"], [100000, "$100B"]];
    const rr = (v) => S.size === "contracts" ? 2.1 + 1.45 * Math.log10(1 + v) : 2.4 + 1.25 * Math.log10(1 + v);
    h += '<div class="psec" style="margin-top:10px">Dot size: ' + (S.size === "contracts" ? "number of contracts" : "yearly revenue") + QM(S.size === "contracts" ? "Contracts or award notices that name the company. Companies with none are hidden." : "All of the company's revenue as Worth Rises records it, not only its prison business. Only U.S. records have revenue; the rest are hidden.") + "</div>" +
      '<div class="sizes">' + sz.map(([v, l]) => { const d = 2 * rr(v) * 1.05; return "<span><i style='width:" + d + "px;height:" + d + "px'></i>" + l + "</span>"; }).join("") + "</div>";
  }
  h += '<div class="psec" style="margin-top:10px">Layers</div>' +
    '<label class="chk" data-tip="Shades each U.S. state and each other country by how many of the companies now shown are based there."><input type="checkbox" id="shadeChk"' + (S.shade ? " checked" : "") + "> Shade by number of companies</label>" +
    '<div class="ramp">' + P.shade.map((c) => '<span style="background:' + c + ';opacity:.8"></span>').join("") + '</div><div class="rlab"><span>1–4</span><span>5–29</span><span>30–99</span><span>100–499</span><span>500+</span></div>' +
    '<label class="chk" data-tip="Draws every parent-company and investor link that Worth Rises records among the companies now shown."><input type="checkbox" id="allOwnChk"' + (S.allOwn ? " checked" : "") + "> All ownership links</label>" +
    '<label class="chk" data-tip="When a company box is open, lines run to its parent companies, related companies and investors."><input type="checkbox" id="ownChk"' + (S.own ? " checked" : "") + "> Ownership lines for the open company</label>" +
    '<label class="chk"><input type="checkbox" id="facChk"' + (S.showFac ? " checked" : "") + "> Privately run facilities</label>" +
    '<label class="chk" data-tip="Joins each facility to the companies that run, built or financed it."><input type="checkbox" id="facLnChk"' + (S.facLines ? " checked" : "") + "> Lines from companies to their facilities</label>" +
    '<label class="chk" data-tip="Joins companies that belong to the same multinational group, such as the Sodexo or Serco companies in different countries."><input type="checkbox" id="grpChk"' + (S.grpLines ? " checked" : "") + "> Lines within multinational groups</label>" +
    '<label class="chk" data-tip="When a company box is open, lines run to the prison services that bought from it, each marked by a small pale dot at its town."><input type="checkbox" id="buyChk"' + (S.buyLines ? " checked" : "") + "> Lines to the open company's buyers</label>";
  $("#legBody").innerHTML = h;
  document.querySelectorAll("[data-lwhere]").forEach((e) => e.onclick = () => { if (e.dataset.lwhere === "solid") S.hideSolid = !S.hideSolid; else S.hideRing = !S.hideRing; apply(); buildLeg(); });
  document.querySelectorAll("[data-lfac]").forEach((e) => e.onclick = () => { tg(S.facHide, e.dataset.lfac); paint(); buildLeg(); });
  document.querySelectorAll("[data-lsec]").forEach((e) => e.onclick = () => { tg(S.sec, +e.dataset.lsec); apply(); });
  document.querySelectorAll("[data-lsrc]").forEach((e) => e.onclick = () => { tg(S.src, e.dataset.lsrc); apply(); });
  document.querySelectorAll("[data-lharm]").forEach((e) => e.onclick = () => { tg(S.harm, +e.dataset.lharm); apply(); });
  document.querySelectorAll("[data-lzs]").forEach((e) => e.onclick = () => { tg(S.zs, +e.dataset.lzs); apply(); });
  document.querySelectorAll("[data-lus]").forEach((e) => e.onclick = () => { tg(S.us, +e.dataset.lus); apply(); });
  document.querySelectorAll("[data-ltier]").forEach((e) => e.onclick = () => { tg(S.tier, +e.dataset.ltier); apply(); });
  $("#shadeChk").onchange = (e) => { S.shade = e.target.checked; paint(); };
  $("#allOwnChk").onchange = (e) => { S.allOwn = e.target.checked; drawLines(); };
  $("#ownChk").onchange = (e) => { S.own = e.target.checked; drawLines(); };
  $("#facChk").onchange = (e) => { S.showFac = e.target.checked; paint(); };
  $("#facLnChk").onchange = (e) => { S.facLines = e.target.checked; drawLines(); };
  $("#grpChk").onchange = (e) => { S.grpLines = e.target.checked; drawLines(); };
  $("#buyChk").onchange = (e) => { S.buyLines = e.target.checked; drawLines(); };
}

/* ---------- boxes ---------- */
const shortUrl = (u) => { try { const x = new URL(/^https?:/i.test(u) ? u : "http://" + u); return x.hostname.replace(/^www\./, "") + (x.pathname.length > 1 ? x.pathname.slice(0, 28) + (x.pathname.length > 28 ? "…" : "") : ""); } catch (e) { return u; } };
const link = (u, l) => { const h = /^https?:/i.test(u) ? u : "http://" + u; return '<a href="' + esc(h) + '" target="_blank" rel="noopener">' + esc(l || shortUrl(u)) + "</a>"; };
const cLink = (src, id) => src === "EU" ? "https://ted.europa.eu/en/notice/-/detail/" + id : src === "UK" ? "https://www.contractsfinder.service.gov.uk/Notice/" + id : src === "AU" ? (String(id).indexOf("CN:") === 0 ? "https://api.tenders.gov.au/ocds/findById/" + String(id).slice(3) : "https://www.data.qld.gov.au/dataset/contract-disclosure-for-queensland-corrective-services") : "https://search.open.canada.ca/contracts/record/" + id;
const coLink = (k) => '<a href="#" data-co="' + k + '">' + esc(R[k].n) + "</a>";
function srcHtml(v) {
  if (!v) return "";
  if (typeof v === "object") return "See " + coLink(v.see);
  return String(v).split(/;\s*/).map((p) => {
    const m = p.match(/^(.*?)\s*\((https?:[^)]+)\)\s*$/); if (m) return esc(m[1]) + " (" + link(m[2], "link") + ")";
    const m2 = p.match(/^(.*?\))\s*(https?:\S+)$/); if (m2) return esc(m2[1]) + " " + link(m2[2]);
    if (/^(https?:\/\/|www\.)/i.test(p)) return link(p);
    return esc(CORR[p] || p);
  }).join("; ");
}
/* every box: move by its top bar, resize from any corner */
function freeze(el) {
  if (el.classList.contains("moved")) return;
  const r = el.getBoundingClientRect();
  if (el.parentNode.id === "rcol") document.body.appendChild(el);
  Object.assign(el.style, { position: "fixed", left: r.left + "px", top: r.top + "px", width: r.width + "px", height: r.height + "px", right: "auto", bottom: "auto", transform: "none", maxHeight: "none" });
  el.classList.add("moved");
}
function boxify(el) {
  const grip = el.querySelector(":scope > .grip");
  ["nw", "ne", "sw", "se"].forEach((c) => { const h = document.createElement("div"); h.className = "rz rz-" + c; h.dataset.c = c; el.appendChild(h); });
  let mode = null, sx, sy, r0;
  const down = (e, m) => { if (e.button) return; freeze(el); if (el.id === "det" && m !== "move") el.dataset.sized = 1; mode = m; sx = e.clientX; sy = e.clientY; r0 = el.getBoundingClientRect(); el.classList.add("acting"); e.preventDefault(); e.stopPropagation(); };
  if (grip) grip.addEventListener("pointerdown", (e) => down(e, "move"));
  el.querySelectorAll(":scope > .rz").forEach((h) => h.addEventListener("pointerdown", (e) => down(e, h.dataset.c)));
  document.addEventListener("pointermove", (e) => {
    if (!mode) return;
    const dx = e.clientX - sx, dy = e.clientY - sy, MW = 200, MH = 70;
    if (mode === "move") { el.style.left = Math.min(innerWidth - 60, Math.max(-r0.width + 60, r0.left + dx)) + "px"; el.style.top = Math.min(innerHeight - 30, Math.max(0, r0.top + dy)) + "px"; if (el.id === "det") fitDet(); fitBoxes(); return; }
    let L = r0.left, T = r0.top, W = r0.width, H = r0.height;
    if (mode.indexOf("e") >= 0) W = Math.max(MW, r0.width + dx);
    if (mode.indexOf("w") >= 0) { W = Math.max(MW, r0.width - dx); L = r0.right - W; }
    if (mode.indexOf("s") >= 0) H = Math.max(MH, r0.height + dy);
    if (mode.indexOf("n") >= 0) { H = Math.max(MH, r0.height - dy); T = r0.bottom - H; }
    Object.assign(el.style, { left: L + "px", top: T + "px", width: W + "px", height: H + "px" }); fitBoxes();
  });
  document.addEventListener("pointerup", () => { if (mode) { mode = null; el.classList.remove("acting"); fitBoxes(); } });
}
// keep the boxes from overlapping until the reader moves them
function fitBoxes() {
  const leg = $("#legBox"), key = $("#key"), lib = $("#lib"), tr = $("#tr");
  if (innerWidth <= 760) return;
  const ov = (a, b) => a.left < b.right && b.left < a.right;
  if (!leg.classList.contains("moved")) {
    const L = leg.getBoundingClientRect(), T = tr.getBoundingClientRect(), base = innerHeight - 34;
    let top = $("#rcol").getBoundingClientRect().bottom;
    if (ov(L, T) && T.bottom < base - 60) top = Math.max(top, T.bottom);
    leg.style.maxHeight = Math.max(60, base - top - 10) + "px";
  }
  if (!key.classList.contains("moved")) {
    const K = key.getBoundingClientRect(), B = lib.getBoundingClientRect();
    key.style.bottom = (ov(K, B) && B.top > innerHeight * 0.35 ? innerHeight - B.top + 8 : 34) + "px";
  }
}
function boxes() {
  ["key", "tr", "legBox", "lib", "det"].forEach((id) => boxify($("#" + id)));
  fitBoxes(); addEventListener("resize", fitBoxes);
  try { new ResizeObserver(fitBoxes).observe($("#rcol")); new ResizeObserver(fitBoxes).observe($("#lib")); } catch (e) {}
}
// the box is as tall as its entry needs, unless the reader has resized it
function fitDet() { const d = $("#det"); if (!d.classList.contains("moved") || d.dataset.sized) return; d.style.height = "auto"; d.style.maxHeight = Math.max(160, innerHeight - Math.max(0, parseFloat(d.style.top) || 0) - 12) + "px"; }
function showDet(html, wide) { const d = $("#det"); $("#detBody").className = "scroll bx"; $("#detBody").innerHTML = html; d.classList.toggle("wide", !!wide); d.classList.add("open"); $("#detBody").scrollTop = 0; fitDet(); const w = $("#howBox"); if (w) { w.open = S.how; w.ontoggle = () => { S.how = w.open; }; } }
function closeDet() { const d = $("#det"); d.classList.remove("open"); S.region = null; setSel(null, null); hiRegion(null); }
$("#detX").onclick = closeDet;
document.addEventListener("keydown", (e) => { if (e.key === "Escape") { if ($(".page.open")) document.querySelectorAll(".page").forEach((p) => p.classList.remove("open")); else closeDet(); } });
const LOC = { street: "placed at its street address", zip: "placed at its ZIP code", registry: "placed at the postal code of its registered office in Canada's federal corporations registry",
  postcode: "placed at its postcode", town: "placed at its town", facility: "placed at the facility it runs",
  contract: "no address was found, so the ring stands at the prison its contracts were for, not at the company",
  state: "no address found, so it is not drawn on the map", country: "no address that could be confirmed, so it is not drawn on the map", none: "headquarters not recorded, so it is not drawn on the map" };
const ADS = { website: "the company's own website", SEC: "its filings with the U.S. Securities and Exchange Commission", correction: "a correction added by hand",
  USAS: "its recipient profile on USAspending.gov, the U.S. federal spending site", OSHA: "the workplace injury summary it sent the U.S. safety regulator, OSHA", LEI: "the global register of legal entity identifiers",
  FMCSA: "the U.S. register of truck and bus operators", PPP: "the record of its U.S. pandemic payroll loan", NPI: "the U.S. register of medical providers", TX: "the Texas business tax register", NY: "New York State's register of corporations", CO: "Colorado's register of businesses", CT: "Connecticut's register of businesses", OR: "Oregon's register of businesses", LA: "the City of Los Angeles business register", CHI: "the City of Chicago's business licences",
  WEB: "a web page that names the company, which can give a branch or an earlier office", WD: "Wikidata", OWN: "the company's own website", OV: "the Overture Maps directory of places, which can give a branch or an earlier office",
  ARC: "an old copy of the company's own website in the Common Crawl web archive, so it may have moved since", PAY: "the vendor and payment lists published by U.S. states and cities, which can give a branch or an earlier office", FRS: "the U.S. Environmental Protection Agency's register of facilities", CB: "the Canadian government's published contract awards", GR: "the Canadian government's list of grants and contributions", LM: "Canada's list of employers approved to hire foreign workers", IM: "Canada's database of importers", FCR: "Canada's register of federal corporations", RBQ: "Quebec's register of licensed builders" };
// where a place outside Worth Rises' own addresses was found, added to the tip on the place
const LS = { PSPC: "The postal code comes from Canada's federal contract history.", FC: "The first half of its postal code comes from Canada's federal contract disclosures, so the dot marks the postal area.", REQ: "The postal code comes from Quebec's enterprise register.",
  CRA: "The postal code comes from the Canada Revenue Agency's charity register.", CH: "The postcode is its registered office at Companies House.", LEI: "The place comes from the global register of legal entity identifiers.", TN: "The town is named in the contract record or in its own name.", HQ: "The town of its head office was looked up by hand.",
  WEB: "The place comes from a web page that names the company, which can give a branch or an earlier office.", OWN: "The place comes from the company's own website.", OV: "The place comes from the Overture Maps directory of places, which can give a branch or an earlier office.", WD: "The town of its head office comes from Wikidata.", INF: "The postcode comes from infonif, a directory of Spanish companies.",
  FMCSA: "The place comes from the U.S. register of truck and bus operators.", PPP: "The place comes from the record of its U.S. pandemic payroll loan.", NPI: "The place comes from the U.S. register of medical providers.", TX: "The place comes from the Texas business tax register.", NY: "The place comes from New York State's register of corporations.", CO: "The place comes from Colorado's register of businesses.", CT: "The place comes from Connecticut's register of businesses.", OR: "The place comes from Oregon's register of businesses.", LA: "The place comes from the City of Los Angeles business register.", CHI: "The place comes from the City of Chicago's business licences.", VAN: "The place comes from the City of Vancouver's business licences.", EDM: "The place comes from the City of Edmonton's business licences.", TOR: "The place comes from the City of Toronto's business licences.",
  ARC: "The place comes from an old copy of the company's own website in the Common Crawl web archive, so it may have moved since.", PAY: "The place comes from the vendor and payment lists published by U.S. states and cities, which can give a branch or an earlier office.", FRS: "The place comes from the U.S. Environmental Protection Agency's register of facilities.", CB: "The place comes from the Canadian government's published contract awards.", GR: "The place comes from the Canadian government's list of grants and contributions.", LM: "The place comes from Canada's list of employers approved to hire foreign workers.", IM: "The place comes from Canada's database of importers.", FCR: "The place comes from Canada's register of federal corporations.", RBQ: "The place comes from Quebec's register of licensed builders." };
const ADR2 = ["FMCSA", "PPP", "NPI", "TX", "NY", "CO", "CT", "OR", "LA", "CHI"];
const row = (attr, main, sub, right) => "<div" + (attr ? " " + attr : "") + '><span class="t">' + main + (sub ? "<small>" + sub + "</small>" : "") + "</span>" + (right ? '<span class="r">' + right + "</span>" : "") + "</div>";
const H4 = (t, n) => "<h4>" + t + (n ? "<span>" + n + "</span>" : "") + "</h4>";
// a list of names in running text; a long one opens on a click
const inl = (arr, n) => arr.length <= n + 2 ? arr.join(", ") : arr.slice(0, n).join(", ") + ', <a href="#" data-more="1" class="mute">and ' + fmt(arr.length - n) + " more</a><span hidden>" + arr.slice(n).join(", ") + "</span>";
const refs = (arr) => inl(arr.map((x) => x[0] >= 0 ? '<a href="#" data-co="' + x[0] + '">' + esc(x[1]) + "</a>" : '<span data-tip="Named by Worth Rises but not a record of its own in the database.">' + esc(x[1]) + "</span>"), 8);
// facts: [label, html, full width]. Short ones sit in pairs, and a short one left without a neighbour takes the whole line.
function facts(list) {
  let open = -1; list.forEach((x, i) => { if (x[2]) { if (open >= 0) list[open][2] = 1; open = -1; } else open = open >= 0 ? -1 : i; }); if (open >= 0) list[open][2] = 1;
  return list.length ? '<dl class="facts">' + list.map((x) => "<div" + (x[2] ? ' class="full"' : "") + "><dt>" + x[0] + "</dt><dd>" + x[1] + "</dd></div>").join("") + "</dl>" : "";
}
function mark(label, tipT, v, c, word, parts) {
  return '<div><span class="l"><span data-tip="' + esc(tipT) + '">' + label + "</span>" + (v ? "<b>" + v + "</b>" : '<b class="no">\u2013</b>') + "</span>" + '<span class="p">' + parts.map(([l, x]) => '<i data-tip="' + esc(l + ": " + (x ? x + " out of 5" : "not known")) + '" style="--w:' + ((x || 0) * 20) + "%;--c:" + c + '"></i>').join("") + '</span><span class="w">' + word + "</span></div>";
}
function marks(r) {
  const w = r.w, z = r.z, u = r.u || [3, 1, 1, 1], hs = w && w.hs || []; let h = '<div class="marks">';
  if (w) h += mark("Harm", "How much harm Worth Rises ties to the company, from 3 to 15. Each bar is one part, from 1 to 5, and higher is worse. Above 10, Worth Rises asks investors to sell.", w.h, harmCol(w.h || 0, 1), w.h ? (w.h > 10 ? "divestment target" : "not for divestment") : "not scored", [["How serious the harm is", hs[0]], ["How responsible the company is", hs[1]], ["How it answers campaigners", hs[2]]]);
  h += mark("Size", Z_TIP, z ? z[0] : 0, zCol(z ? z[0] : 0, 1), z ? ZB[zBand(z[0]) + 1][0].split(" \u00b7 ")[1] : "no figures found", [["Yearly revenue", z && z[1]], ["Number of staff", z && z[2]]]);
  return h + mark("Influence", U_TIP, u[0], uCol(u[0], 1), ["nothing found", "very little", "little", "some", "considerable", "high", "very high"][uBand(u[0]) + 1], [["Lobbying and political money", u[1]], ["Ownership ties", u[2]], ["Business with governments", u[3]]]) + "</div>";
}
const FLAGT = { micro: "a micro company (under 10 staff)", small: "a small company (under 50 staff)", medium: "a medium-sized company (50 to 249 staff)", sme: "a small or medium-sized company (under 250 staff), without saying which", large: "larger than medium-sized (250 staff or more)" };
const XL = (u, t) => '<a href="' + u + '" target="_blank" rel="noopener">' + t + "</a>";
// where a size figure came from, by source code
const ZSRC = {
  RO: () => "its accounts at Romania's finance ministry", FR: (d) => XL("https://annuaire-entreprises.data.gouv.fr/entreprise/" + d, "France's company directory"), CZ: (d) => XL("https://ares.gov.cz/ekonomicke-subjekty?ico=" + d, "the Czech business register"), NO: (d) => XL("https://virksomhet.brreg.no/nb/oppslag/enheter/" + d, "Norway's business register"),
  CB: () => XL("https://open.canada.ca/data/en/dataset/4fe645a1-ffcd-40c1-9385-2c771be956a4", "the Canadian government's supplier records"), QC: () => "Quebec's business register, which counts staff in Quebec only", OD: () => "Statistics Canada's Open Database of Businesses, which may count one site only", VA: () => "the City of Vancouver's business licences, which may count one site only", CR: () => "its yearly charity return to the Canada Revenue Agency",
  OS: (d) => "the yearly injury summary it sent to the U.S. workplace safety agency, " + XL("https://www.osha.gov/Establishment-Specific-Injury-and-Illness-Data", "OSHA") + ", filed as " + d + ", which may leave out some sites",
  55: () => "its benefit-plan report to the U.S. Department of Labor, which counts people in the plan", PP: () => "its U.S. pandemic payroll loan, which could cover no more than 500 jobs for most firms", IR: () => "its nonprofit return to the U.S. Internal Revenue Service", GP: () => XL("https://gender-pay-gap.service.gov.uk/", "the UK's gender pay gap reports"), WG: () => XL("https://www.wgea.gov.au/data-statistics/data-explorer", "Australia's employer gender pay gap reports") };
function sizeBlock(r) {
  const z = r.z, w = r.w || {}; let h = "";
  if (!z) return "<p>No revenue, staff number or size label was found.</p>";
  const zx = z[3] === "WR" && z[4] && typeof z[4] === "object" ? z[4] : null;
  if (zx) {
    const ig = zx.ig || [], rv = w.rv ? "revenue of " + usd(w.rv) + (w.ry ? " (" + esc(w.ry) + ")" : "") : "", em = w.em ? fmt(w.em) + " staff" : "";
    h += '<p>Worth Rises records ' + [rv, em].filter(Boolean).join(" and ") + "." + (ig.length ? " " + (ig.length > 1 ? "Those figures cannot be right for a company this size" : ig[0] === "em" ? "The staff number does not fit the revenue" : "The revenue does not fit the staff number") + ", so the score leaves " + (ig.length > 1 ? "them" : "it") + " out." : "") + (zx.fl ? " Its U.S. federal contracts alone bring in more than that revenue figure, so their yearly value is used instead." : "") + "</p>";
  }
  else if (z[3] === "WR") h += '<p>' + (z[1] && z[2] ? "Revenue of " + usd(w.rv) + (w.ry ? " (" + esc(w.ry) + ")" : "") + " and " + fmt(w.em) + " staff, as Worth Rises records them." : z[1] ? "Revenue of " + usd(w.rv) + (w.ry ? " (" + esc(w.ry) + ")" : "") + ", as Worth Rises records it. No staff number is recorded, so the score rests on revenue alone." : fmt(w.em) + " staff, as Worth Rises records them. No revenue is recorded, so the score rests on staff alone.") + "</p>";
  else if (z[3] === "WD") h += '<p>' + fmt(z[4]) + " staff, from " + XL("https://www.wikidata.org/wiki/" + z[5], "Wikidata") + ", matched by name and country. The score rests on staff alone.</p>";
  else if (z[3] === "FL") h += '<p>A rough score. No figures were found, but ' + (z[5] > 1 ? "its contract records describe" : "its contract record describes") + " it as " + FLAGT[z[4]] + ".</p>";
  else if (z[3] === "CH") h += '<p>A rough score. At the ' + XL("https://find-and-update.company-information.service.gov.uk/company/" + z[5], "UK company register") + (z[4] === "full" ? " it files full or group accounts, which small companies are not obliged to do, so it is scored as medium-sized." : " it files the accounts allowed for a " + z[4] + " company.") + "</p>";
  else if (z[3] === "SB") h += '<p>A rough score. U.S. federal award records ' + (z[4] === "small" ? "mark it as a small business, a limit that differs by industry." : "mark it as too big to count as a small business for its industry.") + " (" + XL("https://www.usaspending.gov/recipient/" + esc(z[5]) + "/latest", "USAspending.gov") + ")</p>";
  else if (z[3] === "LG") h += '<p>A rough score. ' + (z[5] ? "Worth Rises records it as part of " + esc(z[4]) + ", a large company, so it is scored as large by the EU's definition (250 staff or more)." : "It is, or belongs to, a large group (" + esc(z[4]) + "), so it is scored as large by the EU's definition (250 staff or more). The group was recognised by name, not looked up in a register.") + "</p>";
  else if (z[3] === "PC") h += '<p>A rough score. No figures were found, but its ' + { f: "U.S. federal", ca: "Canadian federal", a: "Australian federal" }[z[4]] + " contracts alone bring in at least " + usd(z[1] > 2 ? 100 : 10) + " a year. It may be bigger.</p>";
  else if (z[3] === "WB") h += '<p>' + [z[5] ? "Revenue of about " + usd(z[5]) : "", z[4] ? esc(z[4]) + " staff" : ""].filter(Boolean).join(" and ") + (z[6] ? " (" + esc(z[6]) + ")" : "") + ", from " + XL(esc(z[7]), esc(z[8])) + "." + (z[1] && z[2] ? "" : z[1] ? " The score rests on revenue alone." : " The score rests on staff alone.") + "</p>";
  else if (z[3] === "S2") h += '<p>A rough score. It files a report under Canada\'s supply chain law, which covers companies meeting two of three tests: 250 staff, C$40 million in revenue, C$20 million in assets.</p>';
  else if (z[3] === "PE") h += '<p>A rough score. ' + (z[4] === "p" ? "The contract is in one person's name, so it is scored as a one-person business." : "The name is that of one doctor or other professional, so it is scored as a one-person practice.") + "</p>";
  else if (ZSRC[z[3]]) h += '<p>' + [z[5] ? "Revenue of about " + usd(z[5]) : "", z[4] ? esc(z[4]) + (/staff|self/.test(z[4]) ? "" : " staff") : ""].filter(Boolean).join(" and ") + (z[6] ? " (" + esc(z[6]) + ")" : "") + ", from " + ZSRC[z[3]](esc(z[7])) + "." + (z[1] && z[2] ? "" : z[1] ? " The score rests on revenue alone." : " The score rests on staff alone.") + "</p>";
  return h;
}
function inflBlock(r) {
  const u = r.u || [3, 1, 1, 1, {}], d = u[4] || {}, ev = [], eur = (v) => "\u20ac" + fmt(v);
  let h = "";
  if (d.l != null) ev.push((d.l ? "$" + fmt(d.l) + " reported spent on" : "Registered for, with no spending reported,") + " U.S. federal lobbying, October 2025 to September 2026 (" + XL("https://lda.gov/filings/public/filing/search/?client=" + encodeURIComponent(d.c), "look up the filings") + ", then press Search Reports).");
  if (d.cs != null) ev.push((d.cs ? "$" + fmt(d.cs) + " reported spent" : "Registered, with no spending reported,") + " lobbying the state of California in the same year (" + XL("https://cal-access.sos.ca.gov/Lobbying/Employers/Detail.aspx?id=" + esc(d.csi), "filings") + ").");
  if (d.wa != null) ev.push((d.wa ? "$" + fmt(d.wa) + " reported spent in a year" : "Registered, with no spending reported,") + " lobbying Washington State.");
  if (d.cl) ev.push("On " + XL("https://open.canada.ca/data/en/dataset/70ef2117-1095-4d77-80eb-b87f2bada2a4", "Canada's federal lobbying register") + " as " + esc(d.cl[2]) + ", with " + fmt(d.cl[0]) + " registration" + (d.cl[0] === 1 ? "" : "s") + " in force at some point from October 2025 to December 2026" + (d.cl[1] ? "" : ", through outside lobbyists") + ". The register gives no amounts.");
  if (d.pac) ev.push("Its political action committee has paid out $" + fmt(d.pac[0]) + " since January 2025 (" + XL("https://www.fec.gov/data/committee/" + esc(d.pac[1]) + "/", "Federal Election Commission") + ").");
  if (d.e) ev.push("On the EU's lobby register" + (d.e[1] ? ", reporting " + (d.e[0] ? eur(d.e[0]) + " to " + eur(d.e[1]) : "under " + eur(d.e[1])) + " a year" : "") + " (" + XL("https://transparency-register.europa.eu/search-register-or-update/organisation-detail_en?id=" + esc(d.e[2]), "entry") + ").");
  if (d.de) ev.push("On the German parliament's lobby register" + (d.de[1] ? ", reporting " + eur(d.de[0]) + " to " + eur(d.de[1]) + " a year" : "") + " (" + XL(esc(d.de[2]), "entry") + ").");
  if (d.fr) ev.push("On France's lobby register" + (d.fr.length ? ", reporting " + eur(d.fr[0][0]) + " to " + eur(d.fr[0][1]) + " for " + esc(d.fr[1]) : "") + ".");
  if (d.uk) ev.push("\u00a3" + fmt(d.uk[0]) + " given to UK political parties or politicians since " + d.uk[1] + " (Electoral Commission).");
  if (r.w && r.w.ps) ev.push("$" + fmt(r.w.ps) + " in political spending since 2010, as Worth Rises records it" + (r.n === "ABB Group" ? "; not counted, because the figure looks copied from GEO Group's" : "") + ".");
  if (d.n) ev.push("Tied by ownership or shared group to " + d.n + " other " + (d.n === 1 ? "company" : "companies") + " on this map.");
  if (d.g) ev.push("Belongs to a corporate group" + (d.g[1] ? " headed by " + esc(d.g[1]) : "") + " with at least " + fmt(d.g[0]) + " other registered " + (d.g[0] === 1 ? "company" : "companies") + " (" + XL("https://search.gleif.org/#/record/" + esc(d.g[2]), "global company-identifier register") + ").");
  if (d.f) ev.push("$" + fmt(d.f[0]) + (d.f[2] === 0 ? " a year on average in U.S. federal contracts, October 2023 to September 2026" : d.f[2] === 2 ? " in U.S. federal contracts since 2007, none of it since October 2023" : " in U.S. federal contracts and other awards over the latest 12 months") + (d.f[1] ? " (" + XL("https://www.usaspending.gov/recipient/" + esc(d.f[1]) + "/latest", "USAspending.gov") + ")" : "") + ".");
  if (d.ca) ev.push(d.ca[0] ? "C$" + fmt(d.ca[0]) + " a year on average in Canadian federal contracts awarded October 2023 to September 2026" + (d.ca[1] > 1 ? "; it has sold to " + d.ca[1] + " departments" : "") + "." : "No Canadian federal contracts dated since October 2023" + (d.ca[1] > 1 ? ", but it has sold to " + d.ca[1] + " departments in the past" : "") + ".");
  if (d.t) ev.push(eur(d.t[0]) + " a year on average in EU and UK public contracts awarded 2016 to 2022, from " + fmt(d.t[1]) + " award" + (d.t[1] === 1 ? "" : "s") + " by " + fmt(d.t[2]) + " public bod" + (d.t[2] === 1 ? "y" : "ies") + ".");
  if (d.a) ev.push("A$" + fmt(d.a[0]) + " a year on average in Australian federal contracts awarded 2024 to 2026.");
  if (d.r) ev.push("Runs, built or financed a prison or detention centre.");
  if (d.b) ev.push("Sells to " + (d.b >= 25 ? "at least 25" : d.b) + " different prison or detention services in the contract records.");
  if (!r.w && u[0] === 4 && u[3] === 2 && !d.b && !d.t && !(d.ca && d.ca[0]) && !d.a) ev.push("Sells to a prison or detention service. Nothing else was found.");
  h += ev.map((x) => "<p>" + x + "</p>").join("") || "<p>Nothing was found in the records searched.</p>";
  if (!r.w) h += '<p class="mute">Few countries outside the U.S. publish what companies spend on lobbying, so this score can run low.</p>';
  return h;
}
// companies with no address of their own
const RGN = { ATL: "Atlantic", QC: "Quebec", ON: "Ontario", PRA: "Prairies", PAC: "Pacific" };
const atText = (r) => { const a = r.at, one = a[2] === 1;
  return "No address was found. The ring stands at " + esc(a[0]) + (a[0].indexOf(a[4]) >= 0 ? "" : " in " + esc(a[4])) + ", which it had a contract for. " + (a[3] === "title" ? (one ? "The contract's title names it." : "A contract's title names it.") : one ? "Its contract number belongs to that place." : a[1] === a[2] ? "All " + a[2] + " of its contract numbers belong to that place." : "Of its " + a[2] + " contract numbers, " + a[1] + (a[1] === 1 ? " belongs" : " belong") + " to that place."); };
function openOff(c) {
  setSel(null, null); S.region = null; hiRegion(null);
  const all = R.filter((r) => r.off), by = {}; all.forEach((r) => (by[r.cc || ""] = by[r.cc || ""] || []).push(r));
  const ccs = Object.keys(by).sort((a, b) => !a - !b || by[b].length - by[a].length || (CN[a] || a).localeCompare(CN[b] || b)), az = (a, b) => a.n.localeCompare(b.n);
  const sub = (cc, r) => cc === "US" ? r.st || "State not recorded" : cc === "CA" ? (r.rg === "HQ" ? "Contracts run from headquarters in Ottawa" : r.rg === "MULTI" ? "Contracts run from more than one region" : !r.rg ? "Region of the contracts not known" : "Contracts run from the " + RGN[r.rg] + " region") : "";
  const body = (q) => ccs.map((cc) => { const l = by[cc].filter((r) => !q || r.lc.indexOf(q) >= 0).sort(az); if (!l.length) return "";
    const g = {}; l.forEach((r) => (g[sub(cc, r)] = g[sub(cc, r)] || []).push(r)); const ks = Object.keys(g).sort((a, b) => / not /.test(a) - / not /.test(b) || a.localeCompare(b));
    return "<details" + (q || cc === c ? " open" : "") + "><summary>" + esc(cc ? CN[cc] || cc : "No headquarters recorded") + " (" + fmt(l.length) + ")</summary>" + ks.map((k) => (k ? H4(esc(k), fmt(g[k].length)) : "") + rowsHtml(g[k])).join("") + "</details>"; }).join("") || '<p class="m">No company with that name is in this list.</p>';
  showDet("<h3>Companies with no known place</h3><p class=\"sub\">" + fmt(all.length) + " companies</p><p>No address was found for these, and their contracts do not point clearly to one prison. They are left off the map, because any dot would look like a location. Each is still in the searches, filters and counts.</p><p>Many of the Canadian records carry one person's name, such as an elder, a doctor or a chaplain. No home address was looked for.</p>" +
    '<input id="offQ" class="inp" type="search" placeholder="Search this list"><div id="offL">' + body("") + "</div>");
  $("#offQ").oninput = (e) => { $("#offL").innerHTML = body(e.target.value.trim().toLowerCase()); };
}
function openCo(k) {
  const r = R[k], w = r.w; S.region = null; setSel(k, null); hiRegion(null);
  const place = [r.ci, r.st, r.cc === "US" && r.st ? "" : CN[r.cc] || r.cc].filter(Boolean).join(", ");
  let h = "<h3>" + esc(r.n) + "</h3>" + '<p class="sub">' + inl(r.sec.map((i) => esc(SECT[i])), 3) + "</p>";
  if (r.n2) h += '<p class="sub">In the contract records as ' + esc(r.n2) + "</p>";
  if (w && w.ad) h += '<p class="sub">' + esc([w.ad[0], w.ad[1], w.ad[2] + " " + w.ad[3]].filter((x) => x && x.trim()).join(", ")) + " (" + (/^https?:/.test(w.ad[5]) ? '<a href="' + esc(w.ad[5]) + '" target="_blank" rel="noopener" data-tip="From ' + esc(ADS[w.ad[4]]) + '">source</a>' : "from " + ADS[w.ad[4]]) + (w.ad[6] === "zip" ? ", placed at its ZIP code" : "") + ")</p>";
  else h += '<p class="sub">' + (place ? '<span data-tip="' + esc((LOC[r.lo] || "").replace(/^./, (c) => c.toUpperCase())) + "." + (r.ls ? " " + esc(LS[r.ls]) : "") + '">' + esc(place) + "</span>" + (r.lu ? ' (<a href="' + esc(r.lu) + '" target="_blank" rel="noopener">source</a>)' : "") + (r.off ? " (no address found, not on the map)" : "") : "Headquarters not recorded, so not on the map") + "</p>";
  if (r.at) h += '<p class="sub">' + atText(r) + "</p>";
  else if (r.rg) h += '<p class="sub">' + (r.rg === "HQ" ? "Its contract numbers point to national headquarters in Ottawa, not to a prison." : r.rg === "MULTI" ? "Its contract numbers point to more than one region of Canada's prison service." : "Its contract numbers point mainly to the " + RGN[r.rg] + " region of Canada's prison service, not to one prison.") + "</p>";
  const fl = [], tag = (t, tipT, hot) => fl.push("<span" + (hot ? ' class="hot"' : "") + (tipT ? ' data-tip="' + esc(tipT) + '"' : "") + ">" + t + "</span>");
  if (w) {
    if (!w.ac) tag("No longer active");
    if (w.dv && !w.h) tag("Divestment target", "Harm score above 10. Worth Rises recommends investors sell their shares.", 1);
    if (w.lb) tag("Prison labour", "Uses the work of incarcerated people, or sells goods they made.", 1);
    if (w.dt) tag("Immigration detention", "Holds contracts tied to U.S. immigration detention.", 1);
    if (w.ro) tag("Prison industry revenue only", "Worth Rises' flag 'Prison Industry Revenue Only'.");
  }
  if (fl.length) h += '<p class="tags">' + fl.join("") + "</p>";
  if (w && w.no) h += "<p>" + esc(w.no) + "</p>";
  h += marks(r);
  // facts
  const kv = [];
  if (w) {
    if (w.rv) kv.push(["Revenue", '<span data-tip="All of the company\'s yearly revenue, not only its prison business.">' + usd(w.rv) + "</span>" + (w.ry ? ' <span class="mute">' + esc(w.ry) + "</span>" : "")]);
    if (w.em) kv.push(["Staff", fmt(w.em)]);
    if (w.fy) kv.push(["Founded", esc(w.fy)]);
    if (w.tk) kv.push(["Stock", esc(w.tk)]);
    if (w.ps) kv.push(["Politics", '<span data-tip="Political spending since 2010, as recorded by the National Institute on Money in Politics.">$' + fmt(w.ps) + "</span>" + (r.n === "ABB Group" ? ' <span class="mute">The same as GEO Group\'s to the dollar, which suggests a copying error in the source.</span>' : ""), r.n === "ABB Group"]);
    if (w.aq) kv.push(["Acquired", esc(w.aq), String(w.aq).length > 16]);
    if (w.w) kv.push(["Website", link(w.w, shortUrl(w.w).replace(/\/$/, "")), shortUrl(w.w).length > 20]);
    if (w.ex) kv.push(["Led by", esc(w.ex), String(w.ex).length > 20]);
    if (r.wsub.length) kv.push(["Sells", inl(r.wsub.map((i) => '<span data-subf="' + i + '"' + (S.sub === i ? ' class="on" data-tip="Click again to show every company"' : ' data-tip="Show only companies that sell this"') + ">" + esc(WSUBS[i]) + "</span>"), 12), 1]);
    kv.push(["Ownership", '<span data-tip="' + esc((TIER[r.t][1] ? TIER[r.t][1] + ". " : "") + TIER[r.t][2]) + '">' + TIER[r.t][0] + "</span>", 1]);
    if (w.iv && w.iv.length) kv.push([w.iv.length > 1 ? "Investors" : "Investor", refs(w.iv), 1]); else if (w.ow) kv.push(["Investor", esc(w.ow), 1]);
    if (w.pa && w.pa.length) kv.push([w.pa.length > 1 ? "Parents" : "Parent", refs(w.pa), 1]);
    if (w.ch && w.ch.length) kv.push(['<span data-tip="Worth Rises\' related companies: mostly subsidiaries and companies owned or bought by this one.">Related</span>', refs(w.ch), 1]);
  }
  if (r.g) { const o = (GRP[r.g] || []).filter((x) => x !== k); kv.push(["Group", '<span data-tip="Grouped by name with other companies of the same multinational on this map.">' + esc(r.g) + "</span>" + (o.length ? ": " + inl(o.map((x) => coLink(x) + ' <span class="mute">' + esc(R[x].st || CN[R[x].cc] || R[x].cc) + "</span>"), 6) : ""), 1]); }
  h += facts(kv);
  if (r.op.length) h += H4(r.op.length === 1 ? "Facility" : "Facilities", r.op.length > 1 ? r.op.length : "") + '<div class="rows">' + r.op.map(([fi, role]) => { const f = FAC[fi]; return row('data-fac="' + fi + '"', "<a>" + esc(f.n) + "</a>", esc(role), esc(CN[f.cc] || f.cc)); }).join("") + "</div>";
  if (r.nC) {
    const yrs = r.y0 ? (r.y0 === r.y1 ? r.y0 : r.y0 + "\u2013" + r.y1) : "", all = r.nC <= r.C.length, one = r.b.length === 1, buyer = (i) => esc(BUY[i] ? BUY[i][0] : "");
    h += H4(r.nC === 1 ? "Contract" : fmt(r.nC) + " contracts", r.nC === 1 ? "" : [yrs, r.mx ? "largest " + money(r.mx[0], r.mx[1]) : ""].filter(Boolean).join(", "));
    if (r.b.length && (one ? r.nC > 1 : !all)) h += '<p class="m">' + (one ? "All with " : "With ") + inl(r.b.map(([bi, n]) => '<span data-tip="' + esc(CN[BUY[bi][1]] || "") + '">' + buyer(bi) + "</span>" + (n > 1 && !one ? " (" + fmt(n) + ")" : "")), 4) + "." + (all ? "" : " The latest " + r.C.length + " are listed.") + "</p>";
    h += '<div class="rows">' + r.C.map((c) => '<div><span class="y">' + esc(c[0]) + '</span><span class="t">' + link(cLink(c[6], c[5]), TT[c[1]] || "(no title)") + (one && r.nC > 1 ? "" : "<small>" + buyer(c[2]) + "</small>") + "</span>" + (c[3] ? '<span class="r n"' + (c[7] > 1 ? ' data-tip="Total of the whole notice, which names ' + c[7] + ' winners"' : "") + ">" + money(c[3], c[4]) + (c[7] > 1 ? "*" : "") + "</span>" : "") + "</div>").join("") + "</div>";
    if (r.C.some((c) => c[3] && c[7] > 1)) h += '<p class="foot">* The total of a notice that names several winners.</p>';
  }
  const hp = w && w.hs || [], why = [];
  if (w) why.push(["Harm", w.h ? "<p>Seriousness of the harm " + hp[0] + ", responsibility for it " + hp[1] + ", answer to campaigners " + hp[2] + ", each out of 5. Worth Rises adapted this scoring from the American Friends Service Committee and calls it subjective.</p>" : "<p>Worth Rises has not scored this company. Most of those it leaves unscored are small private firms.</p>", 1]);
  why.push(["Size", sizeBlock(r), 1], ["Influence", inflBlock(r), 1]);
  h += '<details id="howBox"' + (r.nC ? ' style="margin-top:10px;border-top:1px solid var(--line2)"' : "") + "><summary>What the scores rest on</summary>" + facts(why) + "</details>";
  if (w) {
    const sr = [["Prisons", w.sc], ["Detention", w.sd], ["Labour", w.sl], ["Finances", w.sf], ["Other", w.so]].filter((x) => x[1]);
    if (sr.length) h += "<details><summary>Sources Worth Rises gives</summary>" + facts(sr.map(([l, v]) => [l, srcHtml(v), 1])) + "</details>";
  }
  h += '<p class="foot">' + (w ? "Record " + esc(w.i) + ' in Worth Rises\' <a href="https://worthrises.org/database" target="_blank" rel="noopener">Prison Industry Corporate Database</a>, CC BY-NC-SA 4.0. ' : "") + (r.s.some((s) => s !== "WR") ? "Found in: " + r.s.filter((s) => s !== "WR").map((s) => '<span data-tip="' + esc(SRC[s][1]) + '">' + esc(s === "OP" ? "facility sources" : SRC[s][0]) + "</span>").join(", ") + "." : "") + "</p>";
  showDet(h);
  document.querySelectorAll("[data-subf]").forEach((e) => e.onclick = () => {
    const i = +e.dataset.subf;
    if (S.sub === i) { if (SUBSNAP) Object.assign(S, SUBSNAP); else S.sub = -1; SUBSNAP = null; }
    else { const sv = SUBSNAP || snap(); resetF(); SUBSNAP = sv; S.sub = i; }
    buildKey(); apply(); openCo(k);
  });
}
function openFac(fi) {
  const f = FAC[fi]; S.region = null; setSel(null, fi); hiRegion(null);
  showDet("<h3>" + esc(f.n) + '</h3><p class="sub">' + esc(KIND[f.k]) + " in " + esc(f.t) + ", " + esc(CN[f.cc] || f.cc) + ". " + esc(STAT[f.s]) + ".</p><p>" + esc(f.no) + "</p>" +
    H4(f.co.length > 1 ? "Companies" : "Company") + '<div class="rows">' + f.co.map((nm, i) => { const k = f.ck[i], role = k >= 0 ? (R[k].op.find((o) => o[0] === fi) || [0, ""])[1] : ""; return row(k >= 0 ? 'data-co="' + k + '"' : "", k >= 0 ? "<a>" + esc(R[k].n) + "</a>" : esc(nm), "", esc(role)); }).join("") + "</div>" +
    H4(f.src.length > 1 ? "Sources" : "Source") + '<div class="srcs" style="margin-top:4px">' + f.src.map((u) => link(u, shortUrl(u))).join("") + "</div>");
}
function hiRegion(reg) {
  const st = reg && STATES.has(reg) ? reg : "", c2 = reg && !STATES.has(reg) ? reg : "";
  map.setFilter("us-hi", ["==", ["get", "name"], st]);
  map.setFilter("cty-hi", ["==", ["get", "iso3"], c2 && ISO3[c2] ? ISO3[c2] : ""]);
}
function openRegion(reg) {
  setSel(null, null); S.region = reg; hiRegion(reg);
  const isSt = STATES.has(reg);
  const all = R.filter((r) => isSt ? r.st === reg : r.cc === reg), sh = all.filter(pass).sort(SORTS.nC[1]);
  const facs = isSt ? [] : FAC.filter((f) => f.cc === reg), buys = isSt ? [] : BUY.filter((b) => b[1] === reg);
  const facing = facs.length ? facs.length + " privately run " + (facs.length === 1 ? "facility" : "facilities") : "";
  let h = "<h3>" + esc(isSt ? reg : CN[reg] || reg) + '</h3><p class="sub">' + [fmt(all.length) + (all.length === 1 ? " company" : " companies") + (reg === "US" ? " with no state recorded" : " based here"), facing, buys.length ? buys.length + " prison or probation " + (buys.length === 1 ? "service" : "services") + " publishing awards" : ""].filter(Boolean).join(", ") + "</p>";
  if (reg === "US") h += '<p class="m">Click a state for the companies based in it.</p>';
  const offN = all.filter((r) => r.off).length;
  if (offN) h += '<p class="m"><a href="#" data-off="' + esc(isSt ? "US" : reg) + '">' + fmt(offN) + (offN === 1 ? " has" : " have") + ' no known place</a> and ' + (offN === 1 ? "is" : "are") + " not drawn on the map.</p>";
  if (sh.length < all.length) h += '<p class="m">' + fmt(sh.length) + (sh.length === 1 ? " matches" : " match") + ' the current filters. <a href="#" id="regAll">List all ' + fmt(all.length) + "</a></p>";
  if (sh.length) {
    const bySec = SECT.map((_, i) => sh.filter((r) => r.sec[0] === i).length);
    h += '<div class="secbar">' + bySec.map((n, i) => n ? '<span style="flex:' + n + ";background:" + secSw(i) + '" data-tip="' + esc(SECT[i]) + ": " + n + '"></span>' : "").join("") + "</div>";
    const top = bySec.map((n, i) => [n, i]).filter((x) => x[0]).sort((a, b) => b[0] - a[0]).slice(0, 3).map(([n, i]) => '<span class="sw" style="background:' + secSw(i) + '"></span> ' + esc(SECT[i]) + " " + fmt(n));
    h += '<p class="m">' + top.join(" &nbsp; ") + "</p>";
    const wr = sh.filter((r) => r.w), few = [[wr.filter((r) => r.w.dv).length, "divestment target", "divestment targets"], [wr.filter((r) => r.w.lb).length, "tied to prison labour"], [wr.filter((r) => r.w.dt).length, "in U.S. immigration detention"]].filter((x) => x[0]).map((x) => "<span>" + fmt(x[0]) + " " + (x[0] > 1 && x[2] || x[1]) + "</span>");
    if (few.length) h += '<p class="tags">' + few.join("") + "</p>";
  }
  if (facs.length) h += H4("Privately run facilities") + '<div class="rows">' + facs.map((f) => row('data-fac="' + f.id + '"', DIA(facCol(f)) + " <a>" + esc(f.n) + "</a>", "", esc(f.co.join(", ")))).join("") + "</div>";
  if (sh.length) h += H4("Companies") + rowsHtml(sh.slice(0, 400)) + (sh.length > 400 ? '<p class="m">And ' + fmt(sh.length - 400) + " more. The country filter in the left panel lists them all.</p>" : "");
  if (!all.length && !facs.length) h += '<p class="m">No company based here is in the records gathered for this map.</p>';
  if (!isSt && reg !== "US" && all.some((r) => r.w)) h += '<p class="foot">Companies from the Worth Rises database are here because they sell to U.S. prisons, jails or immigration detention.</p>';
  showDet(h);
  const ra = $("#regAll"); if (ra) ra.onclick = (e) => { e.preventDefault(); resetF(); if (NEED[S.colour]) S.colour = "sector"; if (NEED[S.size]) S.size = "equal"; buildTr(); buildKey(); apply(); openRegion(reg); };
}

/* ---------- reference library ---------- */
function essCount(key) {
  if (key === "psum") return "$" + fmt(R.reduce((s, r) => s + (r.w && r.w.ps || 0), 0));
  if (key === "ordinary") return fmt(cnt((r) => [0, 2, 3, 12].indexOf(r.sec[0]) >= 0));
  return null;
}
// {n:key} is a live count; [[text|pattern]] links the text to the company whose name matches
function essFill(m) { return m.html.replace(/\{n:(\w+)\}/g, (_, k) => k === "f" ? fmt(cnt(ESSAY_F[m.f])) : essCount(k) || "").replace(/\[\[([^|\]]+)\|([^\]]+)\]\]/g, (_, t, n) => { const r = R.find((x) => x.n.indexOf(n) === 0); return r ? '<a href="#" data-co="' + r.k + '">' + t + "</a>" : t; }); }
function openEssay(id) {
  const m = ESSAYS.find((x) => x.id === id); if (!m) return;
  S.region = null; setSel(null, null); hiRegion(null);
  showDet("<h3>" + esc(m.title) + '</h3><p class="sub">' + esc(m.kick) + '</p><div class="essay">' + essFill(m) + "</div>" +
    (m.f ? '<button type="button" class="btn" id="essShow">' + (S.ess === m.f ? "Show every company again" : "Show the " + fmt(cnt(ESSAY_F[m.f])) + " companies " + m.who) + "</button>" : "") +
    '<details style="margin-top:12px;border-top:1px solid var(--line2);border-bottom:0"><summary>Sources (' + m.src.length + ')</summary><div class="srcs">' + m.src.map((s) => '<a href="' + esc(s.u) + '" target="_blank" rel="noopener">' + esc(s.t) + "</a>").join("") + "</div></details>", 1);
  const b = $("#essShow"); if (b) b.onclick = () => { if (S.ess === m.f) S.ess = ""; else { resetF(); S.ess = m.f; } buildKey(); apply(); openEssay(id); };
}
function buildLib() {
  $("#libN").textContent = ESSAYS.length;
  $("#libBody").innerHTML = ESSAYS.map((m) => '<div class="ml" data-ess="' + m.id + '">' + esc(m.title) + '<span class="n">' + esc(m.kick) + "</span></div>").join("");
}

/* ---------- pages ---------- */
function pages() {
  const W = R.filter((r) => r.w), wsec = (i) => cnt((r) => r.w && r.sec.indexOf(i) >= 0);
  const ps = W.filter((r) => r.w.ps).sort((a, b) => b.w.ps - a.w.ps), psSum = ps.reduce((a, r) => a + r.w.ps, 0);
  const inv = {}; W.forEach((r) => (r.w.iv || []).forEach((x) => { inv[x[1]] = (inv[x[1]] || 0) + 1; }));
  const invTop = Object.entries(inv).sort((a, b) => b[1] - a[1]).slice(0, 6);
  const k15 = W.filter((r) => r.w.h === 15).sort((a, b) => a.n.localeCompare(b.n));
  const nm = (n) => { const r = W.find((x) => x.n === n || x.n.indexOf(n) === 0); return r ? coLink(r.k) : esc(n); };
  const stN = {}; W.forEach((r) => { if (r.st) stN[r.st] = (stN[r.st] || 0) + 1; });
  const topStates = Object.entries(stN).sort((a, b) => b[1] - a[1]).slice(0, 5).map(([s, n]) => esc(s) + " (" + n + ")").join(", ");
  const wUS = W.filter((r) => r.cc === "US").length, wAbroad = W.filter((r) => r.cc && r.cc !== "US").length, wNone = W.filter((r) => !r.cc).length;
  const O = R.filter((r) => !r.w || r.s.length > 1);
  const oc = {}; R.forEach((r) => { if (r.s.some((s) => s !== "WR")) oc[r.cc] = (oc[r.cc] || 0) + 1; });
  const topC = Object.entries(oc).filter(([c]) => c !== "US").sort((a, b) => b[1] - a[1]).slice(0, 6).map(([c, n]) => esc(CN[c] || c) + " (" + fmt(n) + ")").join(", ");
  const euB = {}; R.forEach((r) => r.b.forEach(([bi, n]) => { const c = BUY[bi] && BUY[bi][1]; if (c && c !== "GB" && c !== "CA" && c !== "AU") euB[c] = (euB[c] || 0) + n; }));
  const euTop = Object.entries(euB).sort((a, b) => b[1] - a[1]).slice(0, 5).map(([c]) => esc(CN[c] || c)).join(", ");
  const mostEU = R.filter((r) => r.s.indexOf("EU") >= 0).sort((a, b) => b.nC - a.nC).slice(0, 4);
  const grpN = Object.keys(GRP).filter((g) => GRP[g].length > 1);
  const facCountries = [...new Set(FAC.map((f) => CN[f.cc] || f.cc))];
  const both = R.filter((r) => r.w && r.s.length > 1).length;
  const B = (t) => "<b style='font-weight:400;color:#f0ece4'>" + t + "</b>";
  $("#about").innerHTML = "<h2>About this map</h2>" +
    "<p>Prisons, jails, probation offices and immigration detention centres buy much of what they run on from companies: the food, the phone service, the medical care, the buildings, the vans, the software. Some go further and pay companies to run whole prisons. This map places " + fmt(R.length) + " of those companies, gathered from one U.S. database and from the contract records that prison services publish elsewhere, together with " + FAC.length + " prisons and detention centres outside the United States that companies run, built or financed.</p>" +
    "<h3>Where the companies come from</h3><ul>" +
    "<li>" + B("United States.") + " All " + fmt(TOT.wr) + " companies and investors in the Prison Industry Corporate Database kept by Worth Rises, a U.S. nonprofit that campaigns against profit-making in the prison system. " + fmt(wUS) + " are headquartered in the United States, led by " + topStates + ". " + fmt(wAbroad) + " are based abroad and sell into the U.S. system; " + wNone + " have no headquarters recorded.</li>" +
    "<li>" + B("European Union.") + " " + fmt(TOT.src.EU) + " companies named as winners in award notices that prison and probation services published in the EU's official tenders journal from 2016 to December 2026. Until 2020 the United Kingdom's prisons published there too. The prison services publishing the most awards are in " + euTop + ".</li>" +
    "<li>" + B("United Kingdom.") + " " + fmt(TOT.src.UK) + " companies named in contract awards on the government's Contracts Finder site that concern prisons, probation, youth custody or immigration removal centres, 2015 to 2026.</li>" +
    "<li>" + B("Canada.") + " " + fmt(TOT.src.CA) + " companies in the contracts over C$10,000 that the Correctional Service of Canada and the Parole Board of Canada disclose. These cover the federal prisons only, not the provincial jails.</li>" +
    "<li>" + B("Australia.") + " " + fmt(TOT.src.AU) + " companies in the contracts over A$10,000 that Queensland Corrective Services discloses, and in Australian federal contracts on AusTender tied to immigration detention or corrections. Prisons in the other Australian states are not yet included.</li>" +
    "<li>" + B("Privately run facilities.") + " " + FAC.length + " prisons and immigration detention centres in " + facCountries.length + " countries (" + facCountries.join(", ") + "), each checked against the government, audit, inspection, company or press sources linked in its box.</li></ul>" +
    "<p>" + both + " companies appear both in Worth Rises' database and in another record; each is one dot carrying both. Outside the United States, most companies are based in " + topC + ".</p>" +
    "<h3>What the U.S. companies do and who owns them</h3>" +
    "<p>In Worth Rises' database the largest group, " + fmt(wsec(3)) + " companies, sells equipment and supplies: mattresses, uniforms, locks, kitchen gear, cameras, restraints. " + fmt(wsec(2)) + " design, build or finance prisons and jails. Then come the companies whose income depends on the people held inside and their families: phone, video-call and call-monitoring firms, food and commissary firms, money-transfer and release-card firms, and firms in bail, private probation and electronic monitoring. The private prison operators include " + nm("GEO Group") + " and " + nm("CoreCivic") + ".</p>" +
    "<p>Behind the suppliers sit " + fmt(wsec(15)) + " investors. The owners linked to the most companies are " + invTop.map(([n, c]) => esc(n) + " (" + c + ")").join(", ") + ". In all, " + fmt(TOT.tier[2]) + " companies are owned by investment firms, which Worth Rises puts in a tier of their own. The lines on the map (the <i>All ownership links</i> layer, on by default) run from many companies to these few owners.</p>" +
    "<h3>Harm scores and divestment</h3>" +
    "<p>Worth Rises scored " + fmt(W.filter((r) => r.w.h).length) + " of its companies on three questions, each from 1 to 5: how serious the human-rights harm tied to the company is, how responsible the company is for it, and how it has answered campaigners. A total above 10 puts the company on Worth Rises' divestment list, " + fmt(TOT.dv) + " companies in all. " + k15.length + " companies score the full 15: " + k15.map((r) => coLink(r.k)).join(", ") + ".</p>" +
    "<p>The database also marks " + fmt(TOT.lb) + " companies that use or sell prison labour and " + fmt(TOT.dt) + " with U.S. immigration-detention business. These scores and flags exist only for the U.S. records.</p>" +
    "<h3>Size and influence scores</h3>" +
    "<p>Two more scores were worked out for this map. Both run from 3 to 15, like the harm score, but they measure other things and are not Worth Rises' own. A high score is not a judgement: a company can be huge and have little to do with harm in prisons.</p>" +
    "<p>" + B("Size") + " says how big the whole company is, from its yearly revenue and number of staff. " + fmt(R.length - TOT.zs[0]) + " of the " + fmt(R.length) + " companies could be scored; " + fmt(TOT.zs[5]) + " of them score 14 or 15.</p>" +
    "<p>" + B("Influence") + " says how much pull the company has in general: what it spends on lobbying and politics, how many other companies it is tied to by ownership, and how much business it does with governments. " + fmt(TOT.us[1]) + " companies score 4. For most of those, all that was found is that they sell to a prison service and, for some, have other small public contracts. " + fmt(TOT.us[0]) + " score 3, meaning nothing was found in the records searched. The highest scores:</p>" +
    "<table><tr><th>Company</th><th class='r'>Influence</th><th class='r'>Size</th><th class='r'>Harm</th></tr>" + R.slice().sort(SORTS.us[1]).slice(0, 12).map((r) => "<tr><td>" + coLink(r.k) + "</td><td class='r'>" + uOf(r) + "</td><td class='r'>" + (zOf(r) || "\u2013") + "</td><td class='r'>" + (r.h || "\u2013") + "</td></tr>").join("") + "</table>" +
    "<h3>Political spending</h3>" +
    "<p>For " + ps.length + " companies the database gives political spending since 2010, from the National Institute on Money in Politics, $" + fmt(psSum) + " in all. The largest figures:</p>" +
    "<table><tr><th>Company</th><th class='r'>Since 2010</th></tr>" + ps.slice(0, 8).map((r) => "<tr><td>" + coLink(r.k) + "</td><td class='r'>$" + fmt(r.w.ps) + "</td></tr>").join("") + "</table>" +
    "<p>ABB Group's figure is identical to GEO Group's to the dollar in the source, which looks like a copying error in the database; the map shows it as published and flags it in ABB's box.</p>" +
    "<h3>What the contracts elsewhere show</h3>" +
    "<p>Sorted by what they sell, the largest groups outside Worth Rises' database are " + SECT.map((s, i) => [s, cnt((r) => !r.w && r.sec[0] === i)]).filter((x) => x[0] !== "Other").sort((a, b) => b[1] - a[1]).slice(0, 4).map(([s, n]) => esc(s.toLowerCase()) + " (" + fmt(n) + ")").join(", ") + ". In Canada the single largest name is McKesson Canada, a drug distributor, with " + fmt((R.find((r) => r.n === "MCKESSON CANADA") || { nC: 0 }).nC) + " disclosed contracts. Among European suppliers the most frequent winners are " + mostEU.map((r) => coLink(r.k) + " (" + esc(CN[r.cc]) + ", " + r.nC + ")").join(", ") + ".</p>" +
    "<p>The companies that run whole prisons are few and mostly the same names in every country. Serco, Sodexo, G4S, GEO Group, Mitie and MTC between them run, or until recently ran, the privately operated prisons and removal centres of the United Kingdom, Australia, New Zealand and South Africa, and Sodexo holds prison concessions in Chile. The <i>Lines within multinational groups</i> layer joins the " + grpN.length + " groups that appear in more than one place.</p>" +
    "<h3>How to read the map</h3><ul>" +
    "<li>Each dot is one company. Its colour shows what it sells; switch to <i>Where they were found</i>, <i>Harm score</i>, <i>Size score</i>, <i>Influence score</i> or <i>Who owns them</i> in the Basemap box. Harm score and ownership come from Worth Rises and apply only to U.S. records. Dots can also be sized by number of contracts, by revenue, or by either of the other two scores. Colouring or sizing by a score, by owner, by contracts or by revenue shows only the companies that have that information and hides the rest.</li>" +
    "<li>A solid dot sits at the company's address, postcode or town. A ring means no address was found but its contracts name a prison, and the ring stands at that prison: it shows where the work was, not where the company is. " + fmt(TOT.off) + " companies have neither. They are not drawn, and are <a href='#' data-off='1'>listed by name</a> instead. Worth Rises records only the state of each U.S. headquarters, so the U.S. addresses were gathered for this map.</li>" +
    "<li>Diamonds are facilities that a company runs, built or financed; lines join them to those companies. When a company box is open, small pale dots mark the towns of the prison services that bought from it.</li>" +
    "<li>Faded dots are companies Worth Rises records as closed, merged or bought.</li>" +
    "<li>Click a company for its record, a facility for its sources, or a U.S. state or other country for everything based there. Clicking a company named inside a box flies close enough to pick it out.</li>" +
    "<li>The <i>Reference library</i> box at the lower left holds " + ESSAYS.length + " short essays on how the business works and what has gone wrong in it, from the price of a prison phone call to deaths in immigration detention. Most can narrow the map to the companies involved, and the last gives the companies' side.</li>" +
    "<li>Every box can be moved by the bar along its top and resized from any corner.</li></ul>" +
    "<h3>How much of the industry is here</h3>" +
    "<p>In the United States, every record Worth Rises publishes is on the map. Its purchase records come from five states (California, Florida, New York, Ohio and Texas) plus the federal prison system and immigration contracts, so suppliers that sell mostly to counties, cities or the other 45 states are likely under-counted.</p>" +
    "<p>Elsewhere, roughly 5%. The United Nations estimates that 11.5 million people were held in prisons worldwide in 2022. The systems searched outside the United States hold roughly 600,000 of them: about 509,000 in the EU's members in 2024, and roughly another 100,000 in the United Kingdom, Canada's federal prisons and Queensland together. Even inside those systems only purchases above the publishing thresholds appear, and prisons that buy through a central ministry show up under that ministry. Large prison systems such as those of China, Brazil, India, Russia and Turkey publish nothing this map can gather in bulk: Brazil appears through one hand-checked facility, and the others not at all.</p>";
  $("#method").innerHTML = "<h2>Method and sources</h2>" +
    "<h3>United States: Worth Rises</h3><p>Worth Rises, <a href='https://worthrises.org/database' target='_blank' rel='noopener'>The Prison Industry Corporate Database</a>, read from the data file behind its public web app (" + fmt(TOT.wr) + " records, downloaded 18 December 2026). Licence: Creative Commons BY-NC-SA 4.0, as stated in the app; this map is a non-commercial adaptation under the same licence. Worth Rises' <a href='https://worthrises.org/corpdata-methodology' target='_blank' rel='noopener'>methodology page</a> defines the fields, and its book drawn from the same research is <a href='https://worthrises.org/theprisonindustry' target='_blank' rel='noopener'>The Prison Industry: How It Works and Who Profits</a> (The New Press, 2024). Every record and every field the app publishes is kept: status, founding year, year last acquired, headquarters, employees, lead executive, owners and investors, parent and related companies, ownership tier, ticker, sectors, subsectors, harm score and its parts, the divestment, prison-labour and immigration-detention flags, revenue, political spending since 2010, notes, website and the source of each finding. According to the methodology page the purchase records date from California 2018; Florida, New York and Ohio fiscal 2017; Texas fiscal 2016; immigration (ICE) spending July 2017 to June 2018; and trade associations as of April 2018.</p>" +
    "<h3>Size score</h3><p>Worked out for this map. Yearly revenue earns 1 point under $10 million, 2 from $10 million, 3 from $100 million, 4 from $1 billion and 5 from $10 billion. Staff earn 1 point under 50 people, 2 from 50, 3 from 250, 4 from 5,000 and 5 from 50,000. The two are averaged and multiplied by three, rounding halves up; when only one is known it is used alone. Revenue in other currencies was converted at rough, fixed rates.</p>" +
    "<p><i>Figures</i> come from Worth Rises (" + fmt(cnt((r) => r.z && ['WR'].includes(r.z[3]))) + " companies), <a href='https://www.wikidata.org' target='_blank' rel='noopener'>Wikidata</a> (" + fmt(cnt((r) => r.z && ['WD'].includes(r.z[3]))) + ") and official registers: for Canada, federal supplier records, Quebec's business register, Statistics Canada's Open Database of Businesses, Vancouver business licences and charity returns (" + fmt(cnt((r) => r.z && ['CB','QC','OD','VA','CR'].includes(r.z[3]))) + "); for the United States, benefit-plan reports, pandemic payroll loans, nonprofit returns and the injury summaries employers send the workplace safety agency OSHA (" + fmt(cnt((r) => r.z && ['55','PP','IR','OS'].includes(r.z[3]))) + "); for Romania, France, Czechia and Norway, accounts and business registers (" + fmt(cnt((r) => r.z && ['RO','FR','CZ','NO'].includes(r.z[3]))) + "); for the United Kingdom and Australia, employers' gender pay gap reports (" + fmt(cnt((r) => r.z && ['GP','WG'].includes(r.z[3]))) + "). " + fmt(cnt((r) => r.z && r.z[3] === "WB")) + " more were looked up one by one. A staff range is scored at its lower end, except Canada's 200 to 499, which scores 3 points. Staff counts date from different years, and some cover one province or one site only; each company's box says which source was used.</p>" +
    "<p><i>Rough scores</i> are used where no figure was found. " + fmt(cnt((r) => r.z && ['FL'].includes(r.z[3]))) + " companies have only the size label that public bodies wrote in EU or UK award notices: micro or small scores 3, 'small or medium' 5, medium 6, and larger than medium 9, which is the least such a company can be. " + fmt(cnt((r) => r.z && ['CH'].includes(r.z[3]))) + " UK companies are scored by the kind of accounts they file, " + fmt(cnt((r) => r.z && ['SB'].includes(r.z[3]))) + " U.S. companies by whether federal records mark them as a small business, and " + fmt(cnt((r) => r.z && ['S2'].includes(r.z[3]))) + " Canadian ones because a supply chain law for larger companies covers them. " + fmt(cnt((r) => r.z && ['PE'].includes(r.z[3]))) + " Canadian records are in the name of one person or one professional's practice and score 3; these were picked out by the wording of the name. " + fmt(cnt((r) => r.z && r.z[3] === "LG")) + " local companies or brands belong to a well-known large group and score 9, and " + fmt(cnt((r) => r.z && r.z[3] === "PC")) + " are scored from the least their public contracts show they earn. Companies whose labels disagree, and those found in none of these sources, are left unscored. Most of the unscored are in Canada, Australia and the United States, where private companies rarely have to publish their size. Figures for companies that have since closed or been bought are from before that. In " + fmt(cnt((r) => r.z && r.z[4] && r.z[4].ig)) + " cases two figures in Worth Rises' data contradict each other and one was set aside, and in " + fmt(cnt((r) => r.z && r.z[4] && r.z[4].fl)) + " a firm's yearly federal contracts exceed its recorded revenue and were used instead; each box says so.</p>" +
    "<h3>Influence score</h3><p>Worked out for this map, as the sum of three parts from 1 to 5.</p>" +
    "<p><i>Lobbying and political money.</i> One point if nothing was found, 2 for any registration or spending under $100,000 a year, 3 from $100,000, 4 from $1 million and 5 from $5 million. U.S. figures add together the quarterly reports for October 2025 to September 2026 in the <a href='https://disclosurespreview.house.gov' target='_blank' rel='noopener'>House of Representatives' lobbying disclosure files</a>, reports to the state of <a href='https://cal-access.sos.ca.gov' target='_blank' rel='noopener'>California</a> for the same months, the larger of two years' reports to <a href='https://www.pdc.wa.gov' target='_blank' rel='noopener'>Washington State</a>, and half of what the company's political action committee paid out from January 2025 to late 2026 (<a href='https://www.fec.gov/data/' target='_blank' rel='noopener'>Federal Election Commission</a>). Where a company files its own federal report, that figure is used alone because it already includes what it pays outside firms. European figures are the yearly cost ranges in the <a href='https://data.europa.eu/data/datasets/transparency-register' target='_blank' rel='noopener'>EU Transparency Register</a>, the <a href='https://www.lobbyregister.bundestag.de' target='_blank' rel='noopener'>German parliament's lobby register</a> and <a href='https://www.hatvp.fr/le-repertoire/' target='_blank' rel='noopener'>France's lobby register</a>; euros are counted like dollars. <a href='https://open.canada.ca/data/en/dataset/70ef2117-1095-4d77-80eb-b87f2bada2a4' target='_blank' rel='noopener'>Canada's federal lobbying register</a> gives no amounts, so a registration in force at any time from October 2025 to December 2026 earns 2 points (" + fmt(cnt((r) => r.u && r.u[4] && r.u[4].cl)) + " companies). A Canadian subsidiary's registration also counts for its foreign parent. Political spending since 2010, from Worth Rises or the UK's <a href='https://search.electoralcommission.org.uk' target='_blank' rel='noopener'>Electoral Commission</a>, can raise this part: 2 points for any, 3 from $1 million, 4 from $5 million and 5 from $20 million. ABB Group's figure is left out because it looks copied.</p>" +
    "<p><i>Ownership ties.</i> The larger of two counts: other companies on this map that own it, are owned by it, invest in it or belong to the same multinational group; and other companies under the same top parent in the <a href='https://www.gleif.org' target='_blank' rel='noopener'>Global Legal Entity Identifier Foundation's</a> register, January 2027. One point for none, 2 for one or two, 3 for three to five, 4 for six to ten and 5 for more.</p>" +
    "<p><i>Business with governments.</i> Public contracts per year: 2 points for any, 3 from $1 million, 4 from $50 million and 5 from $500 million. Every company found in the prison contract records gets at least 2, because a prison service is a government customer. The money is a yearly average of U.S. federal contracts from October 2023 to September 2026 (<a href='https://www.usaspending.gov' target='_blank' rel='noopener'>USAspending.gov</a>, or all awards of its latest 12 months if higher), all <a href='https://open.canada.ca/data/en/dataset/d8f85d91-7dec-4fd1-8055-483b77225d8b' target='_blank' rel='noopener'>Canadian federal contracts</a> awarded in the same three years, <a href='https://www.tenders.gov.au' target='_blank' rel='noopener'>Australian federal contracts</a> for 2024 to 2026, and public contracts of every kind in the EU's <a href='https://data.europa.eu/data/datasets/ted-csv' target='_blank' rel='noopener'>tender award files</a> for 2016 to 2022, which include the UK until it left the system. EU awards shared between several winners or above \u20ac50 million are left out of the sum. Selling to ten or more prison or detention services earns at least 3. Running, building or financing a whole prison or detention centre earns at least 4.</p><p>The U.S. federal figures were checked again in January 2027. Government loans, such as the pandemic loans many small firms took, and grants no longer count as contracts. Contracts won by another firm of the same name in another state were taken off. A company based in one state and paid in another was kept when it was clearly the same firm.</p>" +
    "<p>Companies were matched by name and country, or name and state in the U.S., so some records under unfamiliar names will have been missed and a few may belong to another firm with the same name. U.S. lobbying and federal contracts were looked up only for companies in Worth Rises' database. The January 2027 check removed the false matches it found, and some will remain. In Canada, charity returns added in that check had to match the postal area on the prison service's contracts, or a distinctive name where no address is recorded, and Quebec or Vancouver staff counts were removed from small firms that bill from elsewhere. Lobbying of Canadian provinces, most U.S. states and other national governments is not counted. A low score does not show that a company has no influence.</p>" +
    "<h3>U.S. addresses</h3><p>Worth Rises gives a website for most companies but no address. For each U.S. company the map read the company's own home, contact and about pages and kept the first U.S. street address whose state matched the state Worth Rises records (" + fmt(cnt((r) => r.w && r.w.ad && r.w.ad[4] === "website")) + " companies). For listed companies with no address on their site, it took the business address from their SEC filings when the state matched (" + fmt(cnt((r) => r.w && r.w.ad && r.w.ad[4] === "SEC")) + "). Corrections added by hand are kept in the file prison-industry-src/address_corrections.csv. Addresses were placed with the U.S. Census Bureau geocoder, or at the ZIP code's centre where the street could not be matched. An address on a website can be a sales office rather than the headquarters.</p><p>In January 2027 another " + fmt(cnt((r) => r.w && r.w.ad && ["USAS", "OSHA", "LEI"].includes(r.w.ad[4]))) + " were placed from public records: the recipient profiles on <a href='https://www.usaspending.gov' target='_blank' rel='noopener'>USAspending.gov</a> (" + fmt(cnt((r) => r.w && r.w.ad && r.w.ad[4] === "USAS")) + "), the injury summaries employers send OSHA (" + fmt(cnt((r) => r.w && r.w.ad && r.w.ad[4] === "OSHA")) + ") and the <a href='https://search.gleif.org' target='_blank' rel='noopener'>register of legal entity identifiers</a> (" + fmt(cnt((r) => r.w && r.w.ad && r.w.ad[4] === "LEI")) + "). The name and the state both had to match, so a firm of the same name in another state was not used.<p>Two later rounds that month placed " + fmt(cnt((r) => (ADR2.includes(r.w && r.w.ad && r.w.ad[4]) || ADR2.includes(r.ls)))) + " more from the U.S. registers of truck operators, pandemic payroll loans and medical providers, the business registers of Texas, New York, Colorado, Connecticut and Oregon, and the business licences of Los Angeles and Chicago. In the second round a match was used only when every record of that name in the right state lay within 25 km. Tested on 500 companies whose address was already known, about 97% of such matches landed in the right area. In the third round the matches, about 80 of them, were read and chosen one by one.</p><p>In a fourth round the websites of about 500 U.S. companies that still had no address were opened again, and " + fmt(cnt((r) => r.ls === "OWN" || (r.w && r.w.ad && r.w.ad[4] === "OWN"))) + " companies were placed from what their own pages say. Each address was read by eye. Where the site gives a head office in a different state from the one Worth Rises records, the site was followed. Where it gives only a mailbox, the company stands at the town or ZIP code. Sites that no longer exist, now belong to someone else or refuse automated visits were left out.</p>" +
    "<h3>EU tender awards</h3><p>Notices from 2016 to October 2022 come from the EU's <a href='https://data.europa.eu/data/datasets/ted-csv' target='_blank' rel='noopener'>yearly bulk files of contract award notices</a>, kept when the buyer's name or the contract title named a prison, probation or correctional service; one company winning several lots of one notice counts once. From November 2022 they come from the <a href='https://ted.europa.eu' target='_blank' rel='noopener'>Tenders Electronic Daily</a> search service: every result notice to 18 December 2026 whose buyer's name contains a prison, probation or correctional term in one of the EU's languages (for example Justizvollzugsanstalt, pénitentiaire, Służba Więzienna, Penitenciarul, Kriminalvården), kept when the buyer's name or title matched a strict list of those terms. Notices that named no winner were left out. A notice's value is shown as a notice total when several winners share it.</p>" +
    "<h3>UK contract awards</h3><p>From <a href='https://www.contractsfinder.service.gov.uk' target='_blank' rel='noopener'>Contracts Finder</a>: awarded contracts from 2015 to 2026 found by keywords such as prison, HMP, HMPPS, probation, young offender, immigration removal centre, electronic monitoring and prisoner escort, kept when the buyer was the Ministry of Justice, the prison and probation service, the Youth Custody Service or the Home Office and the subject concerned custody. Supplier addresses come from each notice.</p>" +
    "<h3>Canada contract disclosures</h3><p>From the Government of Canada's <a href='https://open.canada.ca/data/en/dataset/d8f85d91-7dec-4fd1-8055-483b77225d8b' target='_blank' rel='noopener'>proactive disclosure of contracts</a>, all records of the Correctional Service of Canada and the Parole Board of Canada. Records whose vendor is written as a person's name (Surname, First name) were left out, 190 in all, because they are individual people such as contracted psychologists or elders rather than companies. Where a company's records give no postal code, its name was looked up in <a href='https://open.canada.ca/data/en/dataset/0032ce54-c5dd-4b66-99a0-320a7b5e99f2' target='_blank' rel='noopener'>Canada's federal corporations registry</a> and the registered office's postal code was used when exactly one corporation matched (" + fmt(cnt((r) => r.lo === "registry")) + " companies).</p><p>In January 2027 more were placed by the same name in the federal government's <a href='https://open.canada.ca/data/en/dataset/53753f06-8b28-42d7-89f7-04cd014323b0' target='_blank' rel='noopener'>contract history</a> (" + fmt(cnt((r) => r.ls === "PSPC")) + "), in the contracts other departments disclosed (" + fmt(cnt((r) => r.ls === "FC")) + ", placed at their postal area), and in the Quebec enterprise and charity registers (" + fmt(cnt((r) => r.ls === "REQ" || r.ls === "CRA")) + "). A name whose records pointed to different towns was left without a place, and so were records named after an individual person, because the address could be a home.</p><p>For " + fmt(cnt((r) => r.ring && r.cc === "CA")) + " Canadian records with no address, the contracts themselves show where the work was. The number of a Correctional Service of Canada contract starts with the unit that runs it: in 21210-17-2357417, unit 210 is Springhill Institution. The units were worked out from the titles of <a href='https://open.canada.ca/data/en/dataset/6abd20d4-7a1c-4b38-baa2-9525d0bb2fd2' target='_blank' rel='noopener'>tender notices</a>. Where a notice's title names one prison, the unit agreed with it 141 times out of 150, so a few rings will be at the wrong prison. A company is drawn as a ring at a prison when at least half of all its contracts carry that prison's number, or when the company has one or two contracts and a notice for one of them names the place. Older contract numbers and those run from a regional office do not name a prison. The second round added " + fmt(cnt((r) => ["VAN", "EDM", "TOR"].includes(r.ls))) + " from the business licences of Vancouver, Edmonton and Toronto.</p>" +
    "<h3>Australian contract records</h3><p>Queensland Corrective Services' <a href='https://www.data.qld.gov.au/dataset/contract-disclosure-for-queensland-corrective-services' target='_blank' rel='noopener'>contract disclosure files</a> for 2018–19 to 2026–27, with each supplier's postcode taken from its address. Australian federal contracts come from the <a href='https://www.tenders.gov.au' target='_blank' rel='noopener'>AusTender</a> open-data service, 2016 to 2026, kept when the contract concerned immigration detention, corrections or prisons, or when the Home Affairs department bought for Nauru, Manus, Christmas Island or Villawood.</p>" +
    "<h3>Privately run facilities</h3><p>Checked one by one against the sources linked in each box: UK Ministry of Justice and Home Office answers and notices, the Migration Observatory, state audit offices, operators' own pages, parliamentary records and national press. All were checked again in January 2027. Mexico's eight federal prisons built this way are shown where the companies named in 2010 could be placed; some of those contracts have changed hands since.</p>" +
    "<h3>The January 2027 check</h3><p>Every record was checked again in January 2027. Contracts that had been picked up because a word only looked like a prison word were removed (the Italian <i>coprisonda</i>, a cover for medical probes; HMP, which in Czech is also short for the City of Prague), along with the companies that had no other contract. So were entries that are not companies, such as 'name withheld'. About 890 entries that were the same company under another spelling were merged into one. Sizes, lobbying and contract figures that belonged to another firm of a similar name were taken off.</p><p>Some contracts are bought jointly by several public bodies. The map shows only the first buyer named, so a prison service's contract can appear under, for example, a police force or an interior ministry.</p>" +
    "<h3>Joining the records</h3><p>A Worth Rises company and a company in the contract records are shown as one dot when their names match after punctuation and legal endings (Inc, Ltd, Corporation) are removed and they are based in the same country; " + both + " matched. Multinational groups (Sodexo, Serco, G4S, GEO, Mitie, MTC and others) are matched by name, which can miss companies trading under unrelated names.</p>" +
    "<h3>Sectors</h3><p>EU and UK contracts are sorted by their Common Procurement Vocabulary code (for example 15 food, 33 medical equipment, 45 construction, 7523 prison services); Canadian and Australian contracts by keywords in their description. Worth Rises' own sectors are folded into the same groups: Equipment into Equipment & Supplies, Architecture & Construction into Construction & Maintenance, Data & Information Systems and Telecom into Technology & Telecom, Programs & Labor into Programmes, Education & Work, Personnel into Staffing & Business Services, Operations & Management into Prison & Detention Operators, Community Corrections into Community Supervision; Investors keep a group of their own. Worth Rises' narrower subsectors stay in each U.S. company's box and in the subsector filter.</p>" +
    "<h3>Placement</h3><p>Postcodes and towns were matched to GeoNames postal-code and place tables. In January 2027, " + fmt(cnt((r) => r.ls === "CH")) + " British companies were placed at their registered office from <a href='https://find-and-update.company-information.service.gov.uk' target='_blank' rel='noopener'>Companies House</a>, which is sometimes not where they work, and " + fmt(cnt((r) => r.ls === "TN" || r.ls === "HQ")) + " others at the town named in the contract or in their own name, or at the town of their head office. A third round looked companies up one at a time. " + fmt(cnt((r) => ["WEB"].includes(r.ls) || (r.w && r.w.ad && r.w.ad[4] === "WEB"))) + " stand where a web page that names them puts them, such as their own site, a trade directory or a public notice, " + fmt(cnt((r) => ["WD"].includes(r.ls) || (r.w && r.w.ad && r.w.ad[4] === "WD"))) + " at the head-office town given by <a href='https://www.wikidata.org' target='_blank' rel='noopener'>Wikidata</a>, and " + fmt(cnt((r) => r.ls === "INF")) + " Spanish firms at the postcode in the company directory <a href='https://infonif.economia3.com' target='_blank' rel='noopener'>infonif</a>. Each of these boxes links to the page used. Such a page can be out of date or give a branch office. A fifth round searched the December 2026 release of the open directory of places published by the <a href='https://overturemaps.org' target='_blank' rel='noopener'>Overture Maps Foundation</a> and placed " + fmt(cnt((r) => r.ls === "OV" || (r.w && r.w.ad && r.w.ad[4] === "OV"))) + " companies from it. On companies whose place was already known, a match on the website was right about nine times in ten and a match on the name alone in Canada about five times in six, so each match was read by hand against the company's contracts and the doubtful ones were left out. Some of those kept will still be a branch or a namesake. A sixth round tried sources the earlier ones had not. " + fmt(cnt((r) => ["CB", "GR", "LM", "IM", "FCR", "RBQ"].includes(r.ls) || (r.w && r.w.ad && ["CB", "GR", "LM", "IM", "FCR", "RBQ"].includes(r.w.ad[4])))) + " companies were placed from Canadian government lists: contract awards, grants, employers approved to hire foreign workers, importers, federal corporations and Quebec's licensed builders. " + fmt(cnt((r) => ["PAY", "FRS"].includes(r.ls) || (r.w && r.w.ad && ["PAY", "FRS"].includes(r.w.ad[4])))) + " came from the vendor lists of U.S. states and cities or the Environmental Protection Agency's register of facilities, and " + fmt(cnt((r) => ["ARC"].includes(r.ls) || (r.w && r.w.ad && ["ARC"].includes(r.w.ad[4])))) + " from copies of company websites saved between 2014 and 2023 by <a href='https://commoncrawl.org' target='_blank' rel='noopener'>Common Crawl</a>, a public archive of the web. On companies whose place was already known, a match on the name was right about four times in five in the Canadian lists and about three times in four in the U.S. vendor lists. Each match was therefore read by hand, and those from U.S. vendor lists also had to agree with the state on record where there was one, but a few of those kept will still be a branch, an old office or a namesake. A seventh round used the region in Canadian contract numbers to choose between firms of the same name, and searched the web again; it placed 33 more. " + fmt(cnt((r) => r.ring && r.cc !== "CA")) + " British and Australian companies with no address stand as rings at the prison or detention centre their contract's title names. The lists, with the source of each place, are in the files addresses.json, addresses2.json, addresses3.json, addresses4.json, addresses5.json, addresses6.json, addresses7.json and contract_places.json in prison-industry-world-src/audit.</p><p>U.S. state outlines come from the U.S. Census Bureau's cartographic boundaries via the us-atlas package. Until January 2027 companies with no address were drawn as rings spread evenly over their state or country, which looked like locations. They are now left off the map and listed by name, " + fmt(TOT.off) + " in all, unless their contracts name a prison. Where several companies share a postcode they are set on a small spiral around it so each can be clicked.</p>" +
    "<h3>Coverage figure</h3><p>World prison population: <a href='https://unodc.org/documents/data-and-analysis/briefs/Prison_brief_2024.pdf' target='_blank' rel='noopener'>UNODC, Prison Matters 2024</a> (11.5 million in 2022); the World Prison Population List (14th edition, 2024) gives a similar total. EU prisoners: <a href='https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20260507-1' target='_blank' rel='noopener'>Eurostat</a> (508,746 in 2024). The UK, Canadian and Queensland figure is a rounded estimate. The 5% figure is a rough ratio of those totals and should be read as an order of magnitude.</p>" +
    "<h3>Known gaps and quirks</h3><ul><li>Worth Rises' purchase records come from only five states plus federal sources.</li><li>ABB Group's political spending equals GEO Group's to the dollar ($27,859,866) in the source.</li><li>Some names are written in capitals or with repeated words because that is how the contract record gives them.</li><li>Contract values are not added up: the records use different currencies, some give only a total shared by several winners, and amended contracts repeat their full value. The largest single contract is shown instead.</li></ul>" +
    "<h3>Basemaps</h3><p>The house basemaps: imagery © Esri, Maxar; hillshade © Esri; labels © CARTO and OpenStreetMap contributors; vector tiles from OpenFreeMap. Place and postal tables © GeoNames (CC BY 4.0).</p>";
}
const openPage = (id) => { $("#" + id).classList.add("open"); $("#" + id).scrollTop = 0; };
$("#aboutBtn").onclick = () => openPage("about"); $("#methodBtn").onclick = () => openPage("method");
$("#aboutClose").onclick = () => $("#about").classList.remove("open"); $("#methodClose").onclick = () => $("#method").classList.remove("open");
document.addEventListener("click", (e) => { if (e.target.closest(".page [data-co], .page [data-off]")) document.querySelectorAll(".page").forEach((p) => p.classList.remove("open")); }, true);
$("#toggleKey").onclick = () => { $("#key").classList.toggle("min"); $("#toggleKey").textContent = $("#key").classList.contains("min") ? "+" : "−"; };
$("#toggleTr").onclick = () => { $("#tr").classList.toggle("min"); $("#toggleTr").textContent = $("#tr").classList.contains("min") ? "+" : "−"; fitBoxes(); };
$("#libTog").onclick = () => { $("#lib").classList.toggle("min"); $("#libTog").textContent = $("#lib").classList.contains("min") ? "+" : "−"; fitBoxes(); };
$("#toggleLeg").onclick = () => { $("#legBox").classList.toggle("min"); $("#toggleLeg").textContent = $("#legBox").classList.contains("min") ? "+" : "−"; fitBoxes(); };
$("#worldBtn").onclick = () => home();

/* ---------- map interaction ---------- */
let hovReg = null;
const I3TO2 = {}; Object.keys(ISO3).forEach((c) => { I3TO2[ISO3[c]] = c; });
function regionAt(pt) {
  const us = map.queryRenderedFeatures(pt, { layers: ["us-fill"] });
  if (us.length && STATES.has(us[0].properties.name)) return us[0].properties.name;
  const c = map.queryRenderedFeatures(pt, { layers: ["cty-fill"] }); if (!c.length) return null;
  const c2 = I3TO2[c[0].properties.iso3]; return c2 && c2 !== "US" ? c2 : null;
}
const hit = (pt, layers) => map.queryRenderedFeatures([[pt.x - 3, pt.y - 3], [pt.x + 3, pt.y + 3]], { layers });
function init() {
  addLayers(); ready = true; order();
  $("#lede").textContent = "Companies that do business with prisons, jails, probation and immigration detention around the world: " + fmt(TOT.wr) + " in the U.S. from Worth Rises' Prison Industry Corporate Database, and " + fmt(TOT.nonUS) + " more found in public contract records in Europe, the United Kingdom, Canada and Australia, with " + FAC.length + " prisons and detention centres that companies run, built or financed. Each dot is one company: solid at its address, or a ring at the prison its contract was for when no address was found.";
  buildTr(); buildKey(); buildLeg(); buildLib(); pages(); apply(); boxes();
  let ctyDone = false; map.on("sourcedata", (e) => { if (!ctyDone && e.sourceId === "cty" && map.isSourceLoaded("cty")) { ctyDone = true; shadeRegions(); } });
  setTimeout(() => home(0), 50);
  map.on("mousemove", (e) => {
    const ff = hit(e.point, ["fac"]); const f = ff.length ? null : hit(e.point, ["co"]);
    if (ff.length || (f && f.length)) {
      map.getCanvas().style.cursor = "pointer"; if (hovReg && hovReg !== S.region) hiRegion(S.region); hovReg = null;
      if (ff.length) { const x = FAC[ff[0].properties.k]; tip("<b style='font-weight:400;color:#f0ece4'>" + esc(x.n) + "</b><br><span class='mute'>" + esc(KIND[x.k]) + " · " + esc(x.co.join(", ")) + "</span>", e.originalEvent.clientX, e.originalEvent.clientY); }
      else { const r = R[f[f.length - 1].properties.k]; tip("<b style='font-weight:400;color:#f0ece4'>" + esc(r.n) + "</b><br><span class='mute'>" + esc(r.st || CN[r.cc] || r.cc || "") + " · " + esc(SECT[r.sec[0]]) + (r.h ? " · harm " + r.h : "") + (r.z ? " · size " + r.z[0] : "") + (uOf(r) > 3 ? " · influence " + uOf(r) : "") + (r.nC ? " · " + fmt(r.nC) + (r.nC === 1 ? " contract" : " contracts") : "") + "</span>", e.originalEvent.clientX, e.originalEvent.clientY); }
      return;
    }
    const reg = regionAt(e.point);
    if (reg) { map.getCanvas().style.cursor = "pointer"; if (reg !== hovReg) { hovReg = reg; hiRegion(reg); } const isSt = STATES.has(reg); tip("<b style='font-weight:400;color:#f0ece4'>" + esc(isSt ? reg : CN[reg] || reg) + "</b><br><span class='mute'>" + fmt(isSt ? REGN[reg] || 0 : CN_N[reg] || 0) + " of " + fmt(isSt ? R.filter((r) => r.st === reg).length : CCOUNT[reg] || 0) + " companies shown · click for the list</span>", e.originalEvent.clientX, e.originalEvent.clientY); }
    else { map.getCanvas().style.cursor = ""; if (hovReg) { hovReg = null; hiRegion(S.region); } tip(null); }
  });
  map.on("mouseout", () => tip(null));
  map.on("click", (e) => {
    const ff = hit(e.point, ["fac"]); if (ff.length) { openFac(ff[0].properties.k); return; }
    const f = hit(e.point, ["co"]); if (f.length) { openCo(f[f.length - 1].properties.k); return; }
    const reg = regionAt(e.point); if (reg) openRegion(reg);
  });
}
})();
