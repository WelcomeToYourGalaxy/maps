(function () {
"use strict";
const $ = (s) => document.querySelector(s);
const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const D = DATA, R = D.R, SECT = D.SECT, GRP = D.G, T = D.T;
const fmt = (n) => Number(n).toLocaleString("en-US");
const usd = (m) => m >= 1000 ? "$" + (m / 1000).toLocaleString("en-US", { maximumFractionDigits: 1 }) + " billion" : m >= 1 ? "$" + m.toLocaleString("en-US", { maximumFractionDigits: 1 }) + " million" : "$" + fmt(Math.round(m * 1e6));
const pl = (n, one, many) => fmt(n) + " " + (n === 1 ? one : many);
R.forEach((r) => {
  ["on", "bn", "io", "act", "dead", "re", "re5", "mil", "omil", "gov", "leo", "deb", "dio"].forEach((f) => { r[f] = r[f] || 0; }); if (r.par == null) r.par = -1;
  r.loc = r.loc || ""; r.ad = r.ad || ""; r.s = [...new Set(r.s.map((x) => x === "P" ? "S" : x))];
  r.lc = (r.n + " " + (r.a || []).join(" ")).toLowerCase(); r.gg = r.g ? GRP[r.g] : null;
  r.rvv = r.rv || (r.gg && r.gg.rv) || null; r.empv = r.emp || (r.gg && r.gg.emp) || null; r.pubv = r.pub || (r.gg && r.gg.pub) || null;
  r.ctv = r.ct || (r.gg && r.gg.ct) || 0; r.lbv = (r.gg && r.gg.lb) || 0; r.lsv = r.ls || (r.gg && r.gg.ls) || null; r.lse = r.lsv ? r.lsv[1] : 0; r.pn = r.pn || 0;
  r.zv = r.z ? r.z[0] : 0; r.iv = r.i[0]; r.on_ = r.x != null; r.ring = r.pc === "t";
  r.own = r.cl === 0 ? (r.pubv ? 0 : 1) : r.cl + 1; r.junk = r.dead + r.dio; r.hold = [...new Set((r.hp || []).concat(r.hw || []))];
});

/* ---------- words ---------- */
const SRC = {
  G: ["Satellite catalogue (GCAT)", "Named as the owner or builder of at least one satellite in Jonathan McDowell's General Catalog of Artificial Space Objects, or as the parent of one that is."],
  W: ["Wikidata", "Has an entry on Wikidata that is matched to it, or is recorded there as a satellite operator, ground station, investor or owner."],
  N: ["Nanosats Database", "Listed among the companies that sell parts, software or services for small satellites in Erik Kulu's Nanosats Database."],
  X: ["NewSpace Index, fleets", "Listed with a planned or flying commercial satellite fleet in Erik Kulu's NewSpace Index."],
  F: ["NewSpace Index, funding", "Listed as a fund, accelerator or other source of money for space firms in Erik Kulu's NewSpace Index."],
  U: ["U.S. contract records", "Paid by the U.S. government since October 2007 on contracts coded as space vehicles and their parts or as satellite telecommunications (USAspending.gov)."],
  H: ["Checked by hand", "Added for this map: a dish maker, reseller, ground-station firm or insurer whose own website, or a cited trade source, confirms the satellite work."],
  O: ["OpenStreetMap", "A ground station or group of satellite dishes mapped with a name or an operator on OpenStreetMap."],
  M: ["Large-fleet list", "Behind a fleet of more than 1,000 planned satellites on Jonathan McDowell's list of large constellations."],
  S: ["Who Runs Space list", "Listed by hand for the companion map Who Runs Space."],
  D: ["Trade lists and rankings", "Named on the members list of a trade association, in a ranking, a trade-show list or a directory. Each entry links to the list."],
  L: ["Satellite TV listing", "A television platform in LyngSat's listing of channels sent by satellite."],
  C: ["Company registers", "Registered in Britain, France or Mexico with satellite telecommunications as its business. What it sells has not been checked."],
  T: ["European public contracts", "Won a public contract for satellites, ground stations or satellite equipment in the European Union's tender register (TED)."] };
const SRCK = ["G", "U", "W", "N", "D", "X", "F", "H", "O", "L", "C", "S", "T", "M"];
const mainSrc = (r) => r.s[0];
const ROLE = [["Owns satellites", "Named as the owner of satellites, and not as the builder of any."], ["Builds satellites", "Named as the builder of satellites that others own."], ["Owns and builds", "Has both owned and built satellites."],
  ["Owns satellite bodies", "Has no satellite under its own name. It is the parent of one or more organisations in the satellite catalogue."], ["Operator by name only", "Called a satellite operator or maker by Wikidata or the Who Runs Space list, with no satellite filed under this name in the catalogue. Its satellites may be filed under a parent, a partner or an older name."],
  ["Makes parts or software", "Sells equipment, components, software or engineering for satellites."], ["Ground station or control", "A ground station, or a firm that runs them or makes systems for them."], ["Makes dishes and terminals", "Makes the dishes, terminals and receivers that pick up satellite signals, or the electronics in them."],
  ["Sells satellite service", "Sells capacity, internet, phone, television or pictures from satellites it does not own."], ["Insures satellites", "An insurer, reinsurer or broker with cover for launches and satellites."], ["Invests", "A fund, accelerator, parent or shareholder behind firms on this map."],
  ["Plans a fleet", "Has announced or filed for a satellite fleet. Some have flown part of it; many have flown nothing."], ["Books launches", "Sells launch places for small satellites, or the boxes that release them in orbit."], ["Paid on public contracts", "Paid by the U.S. government on contracts coded as space vehicles or satellite telecommunications, or winner of a European public contract for satellite equipment. What it supplied has not been checked, and a few are there only because of how a contract was coded."],
  ["Launches satellites", "Has launched rockets to orbit, according to the satellite catalogue, or is building a small rocket to do so."]];
const OWN = [["Company on a stock exchange", "A business whose shares Wikidata records as traded on a stock exchange now."], ["Company, private or state-owned", "A business with no current stock-exchange listing on Wikidata. The catalogue does not separate state-owned companies from privately owned ones."],
  ["Civil government body", "A space agency, ministry, weather service or other government body that is not military."], ["Armed forces or intelligence", "An army, navy, air or space force, defence ministry or spy agency."], ["University, amateur or non-profit", "A university, school, research charity or amateur radio group."], ["Ground station site", "A place with satellite antennas. Its entry names the operator where one is recorded."]];
const SECT_TIP = ["Phone, internet, television and data relay satellites.", "Cameras and radar that photograph the ground, for sale, for governments or for armed forces.", "Satellites that listen to radio and radar signals, or watch for missile launches.",
  "Satellites that send position and time signals, such as GPS, GLONASS, Galileo and BeiDou.", "Weather satellites and satellites that measure the air, sea, ice and shape of the Earth.", "Telescopes and instruments that study space, the Sun, or life and materials in weightlessness.",
  "Satellites flown to try out new equipment or to train students and engineers.", "Passive spheres and small objects used to calibrate radars or measure the thin air at orbital height. The Soviet Union launched most of them.",
  "Anti-satellite weapons, orbital bombardment tests and the targets launched for them.", "Satellites with some other purpose, or none recorded.", "Owns bodies that have satellites, or is called an operator with no satellite filed under its name.",
  "Makers of satellite parts, equipment and software, engineering firms, and sellers of launch places.", "Ground stations, and the firms that run or equip them.", "Makers of dishes, terminals, receivers and their electronics.", "Sellers of capacity, internet, phone, television and pictures from satellites they do not own.",
  "Insurers, reinsurers and brokers with cover for satellites.", "Funds, accelerators, parents and shareholders.", "Firms known only from U.S. or European contract records.", "Organisations that launch rockets to orbit, past and present, and firms building small ones."];
const Z_TIP = "How big the organisation is. Worked out for this map: 1 to 5 points each for satellites launched, yearly revenue and number of staff, averaged over the parts that are known and put on a 3 to 15 scale. Revenue and staff are for the whole company, not only its satellite business.";
const U_TIP = "How much pull the organisation has. Worked out for this map: 1 to 5 points each for lobbying in Washington in 2025, for ownership ties to other organisations here, and for business with governments. Totals run from 3 to 15.";
const ZB = [["Size not known", 0], ["3 · very small", 3], ["4–6 · small", 6], ["7–9 · mid-sized", 9], ["10–12 · large", 12], ["13–15 · giant", 15]];
const UB = [["3 · nothing found", 3], ["4 · very little", 4], ["5", 5], ["6–7", 7], ["8–9", 9], ["10–12", 12], ["13–15", 15]];
const NB = [["None under its own name", 0], ["1–4", 4], ["5–19", 19], ["20–99", 99], ["100–999", 999], ["1,000 or more", 1000]];
const zBand = (v) => v <= 0 ? -1 : v <= 3 ? 0 : v <= 6 ? 1 : v <= 9 ? 2 : v <= 12 ? 3 : 4;
const uBand = (v) => v <= 3 ? -1 : v === 4 ? 0 : v === 5 ? 1 : v <= 7 ? 2 : v <= 9 ? 3 : v <= 12 ? 4 : 5;
const exact = (r) => r.on_ && r.pc !== "t";
const nBand = (n) => n <= 0 ? -1 : n < 5 ? 0 : n < 20 ? 1 : n < 100 ? 2 : n < 1000 ? 3 : 4;

/* ---------- colours matched to each basemap ---------- */
/*@@PAL@@*/
SC_DARK.push("#7f9fc4", "#c9b8a8", "#b98a9c"); SC_LIGHT.push("#3f566e", "#7a5a48", "#6d3a50");
const SR_DARK = { G: "#9fcfbc", W: "#c6b6da", S: "#d79b97", N: "#8ea6d4", X: "#cfb0c4", F: "#a68bb5", U: "#b4c69a", H: "#c2a79a", O: "#88bfd1", M: "#c47f7f", D: "#7fb0a8", L: "#d3bcd0", C: "#9aa7b8", T: "#a7b58c" }, SR_LIGHT = { G: "#2f6e5c", W: "#5e4e7c", S: "#873a3a", N: "#34507f", X: "#7a4b64", F: "#5a3f6a", U: "#4c5b39", H: "#6a4a3e", O: "#2a6178", M: "#7a2e2e", D: "#1f5a54", L: "#6b4464", C: "#47566b", T: "#56602f" };
const TC_DARK = ["#8ea6d4", "#a9b8c9", "#9fcfbc", "#c47f7f", "#c6b6da", "#b4c69a"], TC_LIGHT = ["#34507f", "#4f5f72", "#2f6e5c", "#7a2e2e", "#5e4e7c", "#4c5b39"];
const RC_DARK = ["#88bfd1", "#cfb0c4", "#9fcfbc", "#a3a08a", "#958f84", "#8ea6d4", "#b4c69a", "#c2a79a", "#c6b6da", "#c47f7f", "#a68bb5", "#d79b97", "#a9b8c9", "#ece6d8", "#b98a9c"], RC_LIGHT = ["#2a6178", "#7a4b64", "#2f6e5c", "#5b5a40", "#5a5348", "#34507f", "#4c5b39", "#6a4a3e", "#5e4e7c", "#7a2e2e", "#5a3f6a", "#873a3a", "#4f5f72", "#2b2620", "#6d3a50"];
const ZC_DARK = ["#c9d4d3", "#a6c1c4", "#82abb4", "#5f93a3", "#46798e"], ZC_LIGHT = ["#8a9c9f", "#67858d", "#486e7a", "#2f5868", "#1a4052"];
const UC_DARK = ["#a9a5b3", "#c6c0da", "#b3a7d2", "#9f8ec7", "#8c77bb", "#7c62b0"], UC_LIGHT = ["#a5a0b0", "#8d84a6", "#75679a", "#5f4c8a", "#4a3577", "#351f61"];
const NC_DARK = ["#d3dccb", "#b3cbb0", "#8fb89c", "#6aa38c", "#4a8a7c"], NC_LIGHT = ["#8c9c84", "#6a8a70", "#4b7560", "#305f52", "#1a4a44"];
const secCol = (i) => P.light ? SC_LIGHT[i] : mix(SC_DARK[i], P.tint, tintT[curBase] || 0);
const secSw = (i) => mix(SC_DARK[i], P.light ? null : P.tint, P.light ? 0 : (tintT[curBase] || 0));
const pick = (Dk, Lt, i, sw) => i < 0 ? UNSC[(P.light && !sw) ? 0 : 1] : ((P.light && !sw) ? Lt : Dk)[i];
const srcCol = (s, sw) => (P.light && !sw) ? SR_LIGHT[s] : SR_DARK[s];
const zCol = (v, sw) => pick(ZC_DARK, ZC_LIGHT, zBand(v), sw), uCol = (v, sw) => pick(UC_DARK, UC_LIGHT, uBand(v), sw);
const nCol = (n, sw) => pick(NC_DARK, NC_LIGHT, nBand(n), sw), ownCol = (i, sw) => pick(TC_DARK, TC_LIGHT, i, sw), roleCol = (i, sw) => pick(RC_DARK, RC_LIGHT, i, sw);

/* ---------- state ---------- */
const all = (n) => new Set(Array.from({ length: n }, (_, i) => i));
const B6 = () => new Set([-1, 0, 1, 2, 3, 4]), B7 = () => new Set([-1, 0, 1, 2, 3, 4, 5]);
const S = { sec: all(SECT.length), src: new Set(SRCK), own: all(6), role: all(15), cc: "", q: "", zs: B6(), us: B7(), nb: B6(), fl: {}, sort: "t", colour: "sector", size: "equal",
  ess: "", shade: true, allOwn: true, invLines: false, ownLines: true, names: true, sel: null, region: null, limit: 150 };
const FLAGS = [["exact", "Placed at a building, street or postcode", (r) => exact(r)], ["act", "Has working satellites now", (r) => r.act > 0], ["junk", "Has left dead satellites or pieces in orbit", (r) => r.junk > 0], ["mil", "Has military or spy satellites", (r) => r.mil > 0],
  ["burn", "Satellites burned up since 2019", (r) => r.re5 > 0], ["plan", "Has satellites planned", (r) => r.pn > 0], ["nofly", "Plans satellites, none flown yet", (r) => r.pn > 0 && !r.t && !(r.pl || []).some((p) => p[2] > 0)], ["pub", "On a stock exchange", (r) => !!r.pubv], ["ct", "Has U.S. federal satellite contracts", (r) => r.ctv > 0],
  ["ls", "Lobbied on satellites in 2025", (r) => !!r.lsv], ["lb", "Lobbied in Washington on anything in 2025", (r) => r.lbv > 0 || !!r.lsv], ["back", "Investors or owners recorded", (r) => !!(r.bk && r.bk.length)]];
const ESSAY_F = {
  junk: (r) => r.junk > 0, big: (r) => r.io >= 100, burn: (r) => r.re5 >= 10, sky: (r) => r.leo >= 100, spy: (r) => r.mil > 0 || r.sec.indexOf(2) >= 0,
  rules: (r) => r.cn === "United States" && r.cl === 0 && r.io > 0, money: (r) => r.ctv > 0 || !!r.lsv, fall: (r) => r.re5 >= 10 };
const NEED = {
  zs: [(r) => r.zv > 0, "a size score"], us: [(r) => r.iv > 3, "an influence score of 4 or more (3 means nothing was found)"],
  nsat: [(r) => r.t > 0, "a satellite in the catalogue"], orbit: [(r) => r.io > 0, "a satellite in orbit now"], plan: [(r) => r.pn > 0, "a planned fleet of known size"], lobby: [(r) => r.lse > 0, "money spent on satellite lobbying in Washington in 2025"], contracts: [(r) => r.ctv > 0, "U.S. federal satellite contracts"], revenue: [(r) => !!r.rvv, "a recorded revenue"] };
function pass(r) {
  if (NEED[S.colour] && !NEED[S.colour][0](r)) return false;
  if (NEED[S.size] && !NEED[S.size][0](r)) return false;
  if (S.ess && ESSAY_F[S.ess] && !ESSAY_F[S.ess](r)) return false;
  if (!r.sec.some((s) => S.sec.has(s))) return false;
  if (!r.s.some((s) => S.src.has(s))) return false;
  if (!S.own.has(r.own) || !r.rl.some((x) => S.role.has(x))) return false;
  if (S.cc && r.cn !== S.cc) return false;
  if (!S.zs.has(zBand(r.zv)) || !S.us.has(uBand(r.iv)) || !S.nb.has(nBand(r.t))) return false;
  for (const f of FLAGS) if (S.fl[f[0]] && !f[2](r)) return false;
  if (S.q && r.lc.indexOf(S.q) < 0) return false;
  return true;
}
let SHOWN = R.slice();
const colOf = (r, sw) => S.colour === "source" ? srcCol(mainSrc(r), sw) : S.colour === "zs" ? zCol(r.zv, sw) : S.colour === "us" ? uCol(r.iv, sw) : S.colour === "own" ? ownCol(r.own, sw) :
  S.colour === "nsat" ? nCol(r.t, sw) : S.colour === "role" ? roleCol(r.role, sw) : (sw ? secSw(r.sec[0]) : secCol(r.sec[0]));
const lg = (v) => Math.log10(1 + v);
const RAD = { plan: (v) => 1.9 + 1.3 * lg(v), lobby: (v) => 2 + 2.1 * Math.max(0, Math.log10(Math.max(1, v) / 5000)), nsat: (v) => 1.9 + 1.55 * lg(v), orbit: (v) => 1.9 + 1.55 * lg(v), contracts: (v) => 2.2 + 1.2 * lg(v), revenue: (v) => 2.2 + 1.2 * lg(v), zs: (v) => 1.6 + 0.42 * v, us: (v) => 1.2 + 0.46 * v };
const radOf = (r) => S.size === "nsat" ? RAD.nsat(r.t) : S.size === "orbit" ? RAD.orbit(r.io) : S.size === "plan" ? RAD.plan(r.pn) : S.size === "lobby" ? RAD.lobby(r.lse) : S.size === "contracts" ? RAD.contracts(r.ctv) : S.size === "revenue" ? (r.rvv ? RAD.revenue(r.rvv[0]) : 1.8) : S.size === "zs" ? (r.zv ? RAD.zs(r.zv) : 1.8) : S.size === "us" ? RAD.us(r.iv) : 3.5;

/* ---------- map ---------- */
let map = null, ready = false, proj = "globe";
const FC = (f) => ({ type: "FeatureCollection", features: f });
function panelRight() { try { const r = $("#key").getBoundingClientRect(); if (r.width && r.right < innerWidth * 0.6) return r.right + 10; } catch (e) {} return 0; }
function rightBox() { try { const r = $("#tr").getBoundingClientRect(); if (r.width && r.left > innerWidth * 0.5) return innerWidth - r.left + 10; } catch (e) {} return 0; }
const BM = CulpritsBasemaps.create("map", { initial: "atlas", projection: "globe", plate: window.PLATE_IMG, center: [10, 30], zoom: 1.8,
  onApply: (k) => { curBase = k; P = PAL[k] || PAL.satellite; const rs = document.documentElement.style; rs.setProperty("--accent", P.ui[0]); rs.setProperty("--accent-hi", P.ui[1]); rs.setProperty("--bg", P.ui[2]); rs.setProperty("--card", P.card); rs.setProperty("--line", P.edge);
    applyNames(); if (ready) { order(); paint(); buildKey(); buildLeg(); if (S.sel != null) openCo(S.sel); else if (S.region) openRegion(S.region); } },
  onReady: () => init() });
map = BM.maplibre; window._map = map;
map.addControl(new maplibregl.NavigationControl({ showCompass: false }), "bottom-right");
map.once("idle", () => { const a = map.getContainer().querySelector(".maplibregl-ctrl-attrib"); if (a) { a.classList.remove("maplibregl-compact-show"); a.removeAttribute("open"); } });
function home(dur) { map.flyTo({ center: [12, 30], zoom: proj === "globe" ? 1.95 : 1.5, padding: { left: panelRight(), right: rightBox(), top: 0, bottom: 0 }, duration: dur == null ? 1200 : dur }); }
const FREE = (ll, z) => ({ center: new maplibregl.LngLat(Math.max(-540, Math.min(540, ll.lng)), Math.max(-89, Math.min(89, ll.lat))), zoom: z });
function freeFlat() { try { map.setTransformConstrain(proj === "mercator" ? FREE : null); } catch (e) {} }
const IDS = [];
function order() { const st = map.getStyle(); if (!st) return; const mine = new Set(IDS); const first = st.layers.find((l) => !mine.has(l.id) && (l.type === "symbol" || l.id === "labels")); IDS.forEach((id) => { if (map.getLayer(id)) map.moveLayer(id, first ? first.id : undefined); }); }
// place names: the tick hides every name layer of the current basemap; ticking it again lets the basemap put its own back
function applyNames() {
  if (S.names || !map || !map.getStyle()) return;
  const re = /-name-|^outline-places-|-label|place|country-name|water-name/;
  (map.getStyle().layers || []).forEach((l) => { if (IDS.indexOf(l.id) < 0 && (l.id === "labels" || (l.type === "symbol" && re.test(l.id)))) try { map.setLayoutProperty(l.id, "visibility", "none"); } catch (e) {} });
}
const BOUND_URL = "https://welcometoyourgalaxy.github.io/culprits/data/boundaries.geojson";
const SHADE_EXPR = () => ["match", ["coalesce", ["feature-state", "b"], -1], 0, P.shade[0], 1, P.shade[1], 2, P.shade[2], 3, P.shade[3], 4, P.shade[4], "rgba(0,0,0,0)"];
const ZR = (plus) => ["interpolate", ["linear"], ["zoom"]].concat([[1, 0.8], [2.5, 0.95], [4, 1.1], [6, 1.35], [9, 1.8]].flatMap(([z, m]) => [z, ["+", plus, ["*", ["get", "r"], m]]]));
const STROKE = () => ["case", ["==", ["get", "p"], 1], P.dot, ["get", "c"]];
const SPFONT = () => { const l = (map.getStyle().layers || []).find((x) => x.type === "symbol" && x.layout && Array.isArray(x.layout["text-font"]) && x.layout["text-font"].every((f) => / /.test(f))); return l ? l.layout["text-font"] : ["Noto Sans Regular"]; };
function addLayers() {
  const L = (spec) => { map.addLayer(spec); IDS.push(spec.id); };
  map.addSource("cty", { type: "geojson", data: BOUND_URL, promoteId: "iso3" });
  L({ id: "cty-fill", type: "fill", source: "cty", paint: { "fill-color": SHADE_EXPR(), "fill-opacity": 0.3 } });
  L({ id: "cty-hi", type: "line", source: "cty", filter: ["==", ["get", "iso3"], ""], paint: { "line-color": "#f0ece4", "line-width": 1.4 } });
  map.addSource("lines", { type: "geojson", data: FC([]), generateId: true });
  L({ id: "lines", type: "line", source: "lines", layout: { "line-cap": "round" }, paint: { "line-color": ["get", "c"], "line-width": ["case", ["boolean", ["feature-state", "h"], false], ["+", ["get", "w"], 1.8], ["get", "w"]], "line-opacity": ["case", ["boolean", ["feature-state", "h"], false], 1, ["get", "o"]], "line-dasharray": [2, 1.2] } });
  map.addSource("co", { type: "geojson", data: FC([]) });
  L({ id: "co", type: "circle", source: "co", paint: { "circle-color": ["case", ["==", ["get", "p"], 1], ["get", "c"], "rgba(0,0,0,0)"], "circle-radius": ZR(0),
      "circle-opacity": ["case", ["==", ["get", "a"], 1], 0.94, 0.62],
      "circle-stroke-color": STROKE(), "circle-stroke-width": ["interpolate", ["linear"], ["zoom"], 2, ["case", ["==", ["get", "p"], 1], 0.7, 1.2], 6, ["case", ["==", ["get", "p"], 1], 1.0, 1.7]],
      "circle-stroke-opacity": ["case", ["==", ["get", "a"], 1], 0.9, 0.6] } });
  map.addSource("sp", { type: "geojson", data: FC([]) });
  L({ id: "sp-n", type: "symbol", source: "sp", minzoom: 4.5, layout: { "text-field": ["get", "n"], "text-font": SPFONT(), "text-size": 11, "text-offset": [0.9, -0.8], "text-allow-overlap": true, "text-ignore-placement": true }, paint: { "text-color": P.ln, "text-halo-color": P.dot, "text-halo-width": 1.4 } });
  map.addSource("sel", { type: "geojson", data: FC([]) });
  L({ id: "sel-ring", type: "circle", source: "sel", paint: { "circle-color": "rgba(0,0,0,0)", "circle-radius": ZR(5), "circle-stroke-color": P.ln, "circle-stroke-width": 1.6 } });
}
function paint() {
  if (!ready) return;
  const f = SHOWN.filter((r) => r.on_).map((r) => ({ type: "Feature", properties: { k: r.k, c: colOf(r), r: radOf(r), p: r.ring ? 0 : 1, a: r.off || (r.t && !r.act) ? 0 : 1 }, geometry: { type: "Point", coordinates: [r.x, r.y] } }));
  f.sort((a, b) => b.properties.r - a.properties.r);
  map.getSource("co").setData(FC(f));
  const sp = {}; SHOWN.forEach((r) => { if (r.sp != null) (sp[r.sp] = sp[r.sp] || []).push(r); });
  map.getSource("sp").setData(FC(Object.values(sp).filter((l) => l.length > 1).map((l) => ({ type: "Feature", properties: { n: String(l.length) }, geometry: { type: "Point", coordinates: [l[0].x, l[0].y] } }))));
  map.setPaintProperty("sp-n", "text-color", P.ln); map.setPaintProperty("sp-n", "text-halo-color", P.dot);
  map.setPaintProperty("co", "circle-stroke-color", STROKE()); map.setPaintProperty("sel-ring", "circle-stroke-color", P.ln);
  map.setPaintProperty("cty-fill", "fill-color", SHADE_EXPR()); map.setLayoutProperty("cty-fill", "visibility", S.shade ? "visible" : "none");
  shadeRegions(); drawLines();
}
const bandOf = (n) => n >= 200 ? 4 : n >= 50 ? 3 : n >= 20 ? 2 : n >= 5 ? 1 : n >= 1 ? 0 : -1;
let CN_N = {};
function shadeRegions() {
  CN_N = {}; SHOWN.forEach((r) => { if (r.i3) CN_N[r.i3] = (CN_N[r.i3] || 0) + 1; });
  Object.keys(D.I3).forEach((c) => { try { map.setFeatureState({ source: "cty", id: c }, { b: bandOf(CN_N[c] || 0) }); } catch (e) {} });
}
/*@@ARC@@*/
const ownLinks = (r) => { const out = []; if (r.par >= 0) out.push(r.par); (r.ch || []).forEach((k) => out.push(k)); return out; };
function drawLines() {
  if (!ready) return;
  const f = [], vis = new Set(SHOWN.map((r) => r.k)), seen = new Set();
  const add = (a, b, strong, key) => { if (!a || !b || seen.has(key)) return; seen.add(key); const g = arc(a, b); if (g) f.push({ type: "Feature", properties: { a: +key.split("|")[0], b: +key.split("|")[1], c: P.ln, w: strong ? 1.4 : 0.6, o: strong ? 0.85 : 0.3 }, geometry: { type: "LineString", coordinates: g } }); };
  const pt = (r) => r.on_ ? [r.x, r.y] : null, key = (a, b) => Math.min(a, b) + "|" + Math.max(a, b);
  if (S.sel != null && S.ownLines) { const r = R[S.sel]; ownLinks(r).concat(r.hold, r.bk || []).forEach((j) => add(pt(r), pt(R[j]), true, key(r.k, j))); }
  if (S.allOwn) R.forEach((r) => { if (!vis.has(r.k)) return; ownLinks(r).forEach((j) => { if (vis.has(j)) add(pt(r), pt(R[j]), false, key(r.k, j)); }); });
  if (S.invLines) R.forEach((r) => { if (vis.has(r.k)) r.hold.forEach((j) => { if (vis.has(j)) add(pt(r), pt(R[j]), false, key(r.k, j)); }); });
  map.getSource("lines").setData(FC(f));
}
function setSel(k) {
  S.sel = k == null ? null : k;
  map.getSource("sel").setData(FC(S.sel != null && R[S.sel].on_ ? [{ type: "Feature", properties: { r: radOf(R[S.sel]) }, geometry: { type: "Point", coordinates: [R[S.sel].x, R[S.sel].y] } }] : []));
  drawLines();
}

/* ---------- tooltip ---------- */
/*@@TIP@@*/
document.addEventListener("mousemove", (e) => { const t = e.target.closest && e.target.closest("[data-tip]"); if (t) tip(esc(t.dataset.tip), e.clientX, e.clientY); else if (!e.target.closest || !e.target.closest("#map")) tip(null); });

/* ---------- filtering and panel ---------- */
const cnt = (fn) => R.reduce((n, r) => n + (fn(r) ? 1 : 0), 0);
const TOT = {
  sec: SECT.map((_, i) => cnt((r) => r.sec.indexOf(i) >= 0)), src: Object.fromEntries(SRCK.map((s) => [s, cnt((r) => r.s.indexOf(s) >= 0)])), srcMain: Object.fromEntries(SRCK.map((s) => [s, cnt((r) => r.s[0] === s)])),
  zs: [-1, 0, 1, 2, 3, 4].map((b) => cnt((r) => zBand(r.zv) === b)), us: [-1, 0, 1, 2, 3, 4, 5].map((b) => cnt((r) => uBand(r.iv) === b)),
  nb: [-1, 0, 1, 2, 3, 4].map((b) => cnt((r) => nBand(r.t) === b)), own: OWN.map((_, i) => cnt((r) => r.own === i)), role: ROLE.map((_, i) => cnt((r) => r.rl.indexOf(i) >= 0)), roleMain: ROLE.map((_, i) => cnt((r) => r.role === i)),
  fl: Object.fromEntries(FLAGS.map((f) => [f[0], cnt(f[2])])), rings: cnt((r) => r.ring && r.on_), exact: cnt(exact), none: cnt((r) => !r.on_), cat: cnt((r) => r.t > 0),
};
const CCOUNT = {}; R.forEach((r) => { if (r.cn) CCOUNT[r.cn] = (CCOUNT[r.cn] || 0) + 1; });
const NCOUNTRY = Object.keys(D.I3).length, NPLACE = Object.keys(CCOUNT).length;
function apply(noPaint) { SHOWN = R.filter(pass); if (!noPaint) paint(); buildList(); buildCounts(); lede2(); buildLeg(); }
const NEEDS = () => [...new Set([S.colour, S.size])].filter((k) => NEED[k]);
function lede2() {
  const nd = NEEDS();
  $("#lede2").innerHTML = (SHOWN.length === R.length ? "Showing all " + fmt(R.length) + " organisations" : "Showing <b style='color:#f0ece4;font-weight:400'>" + fmt(SHOWN.length) + "</b> of " + fmt(R.length) + " organisations") + ". " +
    (nd.length ? "<b style='color:#f0ece4;font-weight:400'>The map is cut down to those with " + nd.map((k) => NEED[k][1]).join(" and ") + ", because the dots are coloured or sized by it.</b> " : "") +
    (() => { const u = SHOWN.filter((r) => !r.on_).length; return u ? fmt(u) + " of these have no address on record, so they are in the list but not on the map. " : ""; })() +
    fmt(T.pay) + " satellites launched since 1957 · " + fmt(T.io) + " in orbit now, " + fmt(T.act) + " of them working · " + fmt(T.deb_io + T.rb_io) + " catalogued pieces of debris and spent rocket stages. Catalogue of " + esc(D.ASOF) + ".";
}
const VIEWS = [
  ["Everything", () => {}],
  ["1,000 satellites or more", () => { S.nb = new Set([4]); }, "Organisations that have owned or built at least 1,000 satellites."],
  ["In orbit now: 100 or more", () => { S.ess = "big"; }, "Organisations with at least 100 satellites in orbit today."],
  ["Biggest (13–15)", () => { S.zs = new Set([4]); S.sort = "z"; }, Z_TIP],
  ["Most influential (10–15)", () => { S.us = new Set([4, 5]); S.sort = "i"; }, U_TIP],
  ["Left junk in orbit", () => { S.fl.junk = true; S.sort = "junk"; }], ["Military and spy satellites", () => { S.fl.mil = true; S.sort = "mil"; }],
  ["Armed forces and spy agencies", () => { S.own = new Set([3]); }], ["On a stock exchange", () => { S.fl.pub = true; }],
  ["U.S. contracts", () => { S.fl.ct = true; S.sort = "ct"; }], ["Satellite lobbying", () => { S.fl.ls = true; S.sort = "ls"; }, "Organisations whose 2025 lobbying reports in Washington name satellites."],
  ["Planned satellites", () => { S.fl.plan = true; S.sort = "pn"; }, "Organisations that have announced or filed for a satellite fleet."],
  ["Part makers", () => { S.role = new Set([5]); S.sort = "ct"; }], ["Ground stations", () => { S.role = new Set([6]); S.sort = "n"; }], ["Launch organisations", () => { S.role = new Set([14]); S.sort = "lv"; }], ["Dish and terminal makers", () => { S.role = new Set([7]); S.sort = "n"; }], ["Resellers", () => { S.role = new Set([8]); S.sort = "n"; }], ["Insurers", () => { S.role = new Set([9]); S.sort = "n"; }], ["Investors", () => { S.role = new Set([10]); S.sort = "hold"; }],
  ["Earth imaging", () => { S.sec = new Set([1]); }], ["Signals spying", () => { S.sec = new Set([2]); }], ["Navigation", () => { S.sec = new Set([3]); }],
];
function resetF() { S.ess = ""; S.sec = all(SECT.length); S.src = new Set(SRCK); S.own = all(6); S.role = all(15); S.cc = ""; S.q = ""; S.zs = B6(); S.us = B7(); S.nb = B6(); S.fl = {}; S.limit = 150; }
const QM = (t) => '<span class="qm" data-tip="' + esc(t) + '">?</span>';
function buildKey() {
  const ccs = Object.keys(CCOUNT).sort((a, b) => a.localeCompare(b));
  $("#keyBody").innerHTML =
    '<div class="psec">Quick views' + QM("Each button clears the filters and shows one slice of the map.") + "</div>" +
    '<div class="views">' + VIEWS.map((v, i) => '<button class="btn" data-view="' + i + '"' + (v[2] ? ' data-tip="' + esc(v[2]) + '"' : "") + ">" + esc(v[0]) + "</button>").join("") + "</div>" +
    '<div class="psec">Find an organisation</div><input id="q" class="inp" type="search" placeholder="Type a name, e.g. Iridium" value="' + esc(S.q) + '">' +
    '<div id="essLine"></div><div class="shown" id="shownLine"></div><div id="flist" class="scroll"></div>' +
    '<div class="psec">Where it is based</div><select id="ccSel" class="subsel"><option value="">Every country and international body (' + NPLACE + ")</option>" + ccs.map((c) => '<option value="' + esc(c) + '"' + (S.cc === c ? " selected" : "") + ">" + esc(c) + " (" + fmt(CCOUNT[c]) + ")</option>").join("") + "</select>" +
    '<div class="psec">What they do' + QM("For owners and builders, the purpose the catalogue gives their satellites: an organisation is in every group that makes up a tenth or more of its satellites, and its dot takes the colour of the largest. The others are grouped by what they sell.") + '<span class="lnk" data-all="1">all</span><span class="lnk" data-none="1">none</span></div><div class="fchips" id="secChips"></div>' +
    '<div class="psec">Part in the industry' + QM("An organisation can have several parts, and is listed under each.") + '<span class="lnk" data-rall="1">all</span><span class="lnk" data-rnone="1">none</span></div><div class="fchips" id="roleChips"></div>' +
    '<div class="psec">Who owns them' + QM("The catalogue sorts every organisation into business, civil government, defence or non-profit. Stock-exchange listings come from Wikidata.") + '</div><div class="fchips" id="ownChips"></div>' +
    '<div class="psec">Found in' + QM("Which record names the organisation. Many are in more than one.") + '</div><div class="fchips" id="srcChips"></div>' +
    '<div class="psec">Only…</div><div id="flagBox"></div>' +
    '<div class="psec">Satellites launched' + QM("Satellites the organisation has owned or built since 1957, counting each satellite once.") + '</div><div class="fchips" id="nChips"></div>' +
    '<div class="psec">Size score' + QM(Z_TIP) + '</div><div class="fchips" id="zChips"></div>' +
    '<div class="psec">Influence score' + QM(U_TIP) + '</div><div class="fchips" id="uChips"></div>' +
    '<div style="margin:14px 0 6px"><button class="btn" id="resetBtn">Clear all filters</button></div>';
  $("#q").addEventListener("input", (e) => { S.q = e.target.value.trim().toLowerCase(); S.limit = 150; apply(); });
  $("#ccSel").addEventListener("change", (e) => { S.cc = e.target.value; S.limit = 150; apply(); });
  $("#resetBtn").onclick = () => { resetF(); buildKey(); apply(); };
  document.querySelectorAll("[data-view]").forEach((b) => b.onclick = () => { resetF(); S.sort = "t"; VIEWS[+b.dataset.view][1](); buildKey(); apply(); });
  document.querySelector("[data-all]").onclick = () => { S.sec = all(SECT.length); apply(); };
  document.querySelector("[data-rall]").onclick = () => { S.role = all(15); apply(); }; document.querySelector("[data-rnone]").onclick = () => { S.role = new Set(); apply(); };
  document.querySelector("[data-none]").onclick = () => { S.sec = new Set(); apply(); };
  buildCounts(); buildList();
}
function chip(on, label, n, sw, data, tipTxt) { return '<span class="fc' + (on ? " on" : "") + '" ' + data + (tipTxt ? ' data-tip="' + esc(tipTxt) + '"' : "") + ">" + (sw ? '<span class="sw" style="background:' + sw + '"></span>' : "") + esc(label) + ' <span class="n">' + fmt(n) + "</span></span>"; }
const tg = (set, v) => { if (set.has(v)) set.delete(v); else set.add(v); };
function buildCounts() {
  if (!$("#secChips")) return;
  $("#secChips").innerHTML = SECT.map((s, i) => chip(S.sec.has(i), s, TOT.sec[i], secSw(i), 'data-sec="' + i + '"', SECT_TIP[i])).join("");
  $("#roleChips").innerHTML = ROLE.map((s, i) => chip(S.role.has(i), s[0], TOT.role[i], "", 'data-role="' + i + '"', s[1])).join("");
  $("#ownChips").innerHTML = OWN.map((s, i) => chip(S.own.has(i), s[0], TOT.own[i], "", 'data-own="' + i + '"', s[1])).join("");
  $("#srcChips").innerHTML = SRCK.map((s) => chip(S.src.has(s), SRC[s][0], TOT.src[s], "", 'data-src="' + s + '"', SRC[s][1])).join("");
  $("#flagBox").innerHTML = FLAGS.map((f) => '<label class="chk"><input type="checkbox" data-fl="' + f[0] + '"' + (S.fl[f[0]] ? " checked" : "") + "> " + esc(f[1]) + '<span class="n">' + fmt(TOT.fl[f[0]]) + "</span></label>").join("");
  $("#nChips").innerHTML = NB.map((b, i) => chip(S.nb.has(i - 1), b[0], TOT.nb[i], "", 'data-nb="' + (i - 1) + '"')).join("");
  $("#zChips").innerHTML = ZB.map((b, i) => chip(S.zs.has(i - 1), b[0], TOT.zs[i], "", 'data-zs="' + (i - 1) + '"')).join("");
  $("#uChips").innerHTML = UB.map((b, i) => chip(S.us.has(i - 1), b[0], TOT.us[i], "", 'data-us="' + (i - 1) + '"')).join("");
  const on = (sel, fn) => document.querySelectorAll(sel).forEach((e) => e.onclick = () => { fn(e.dataset); S.limit = 150; apply(); });
  on("[data-sec]", (d) => tg(S.sec, +d.sec)); on("[data-role]", (d) => tg(S.role, +d.role)); on("[data-own]", (d) => tg(S.own, +d.own)); on("[data-src]", (d) => tg(S.src, d.src));
  on("[data-nb]", (d) => tg(S.nb, +d.nb)); on("[data-zs]", (d) => tg(S.zs, +d.zs)); on("[data-us]", (d) => tg(S.us, +d.us));
  document.querySelectorAll("[data-fl]").forEach((e) => e.onchange = () => { S.fl[e.dataset.fl] = e.checked; S.limit = 150; apply(); });
}
const SORTS = {
  t: ["satellites launched", (a, b) => b.t - a.t || a.n.localeCompare(b.n), (r) => r.t ? fmt(r.t) : ""], io: ["in orbit now", (a, b) => b.io - a.io || b.t - a.t, (r) => r.io ? fmt(r.io) + " up" : ""],
  junk: ["junk left in orbit", (a, b) => b.junk - a.junk || b.t - a.t, (r) => r.junk ? fmt(r.junk) + " left" : ""], mil: ["military satellites", (a, b) => b.mil - a.mil || b.t - a.t, (r) => r.mil ? fmt(r.mil) + " military" : ""],
  z: ["size score", (a, b) => b.zv - a.zv || b.t - a.t, (r) => r.zv ? "size " + r.zv : ""], i: ["influence score", (a, b) => b.iv - a.iv || b.t - a.t, (r) => "influence " + r.iv],
  ct: ["U.S. contracts", (a, b) => b.ctv - a.ctv || b.t - a.t, (r) => r.ctv ? usd(r.ctv).replace(" billion", "bn").replace(" million", "m") : ""], ls: ["satellite lobbying", (a, b) => b.lse - a.lse || b.t - a.t, (r) => r.lse ? usd(r.lse / 1e6).replace(" million", "m") : ""], pn: ["satellites planned", (a, b) => b.pn - a.pn || b.t - a.t, (r) => r.pn ? fmt(r.pn) + " planned" : ""], hold: ["firms held or backed", (a, b) => b.hold.length - a.hold.length || b.t - a.t, (r) => r.hold.length ? fmt(r.hold.length) : ""],
  lb: ["all lobbying", (a, b) => b.lbv - a.lbv || b.t - a.t, (r) => r.lbv ? usd(r.lbv / 1e6).replace(" million", "m") : ""],
  rv: ["revenue", (a, b) => (b.rvv ? b.rvv[0] : 0) - (a.rvv ? a.rvv[0] : 0) || b.t - a.t, (r) => r.rvv ? usd(r.rvv[0]).replace(" billion", "bn").replace(" million", "m") : ""], n: ["name", (a, b) => a.n.localeCompare(b.n), (r) => r.t ? fmt(r.t) : ""],
  lv: ["launches to orbit", (a, b) => (b.lv ? b.lv[0] : 0) - (a.lv ? a.lv[0] : 0) || b.t - a.t, (r) => r.lv ? pl(r.lv[0], "launch", "launches") : ""] };
const swHtml = (r) => '<span class="sw" style="' + (!r.on_ ? "background:" + colOf(r, 1) + ";opacity:.45;border-radius:0;height:2px;vertical-align:middle" : r.ring ? "background:transparent;box-shadow:0 0 0 1.5px " + colOf(r, 1) : "background:" + colOf(r, 1)) + '"></span>';
const rowsHtml = (list) => list.map((r) => '<div class="fi" data-co="' + r.k + '">' + swHtml(r) + '<span class="nm">' + esc(r.n) + '</span><span class="v">' + esc(SORTS[S.sort][2](r) || r.cn || "") + "</span></div>").join("");
function buildList() {
  if (!$("#flist")) return;
  const eL = $("#essLine"), es = S.ess ? ESSAYS.find((m) => m.f === S.ess) : null;
  eL.innerHTML = S.ess ? '<div class="essf">' + (es ? 'Showing the organisations behind <a href="#" data-ess="' + es.id + '">' + esc(es.title) + "</a>" : "Showing organisations with 100 or more satellites in orbit") + '<button type="button" class="tog" id="essOff" title="Show every organisation again">\u00d7</button></div>' : "";
  if (S.ess) $("#essOff").onclick = () => { S.ess = ""; buildKey(); apply(); };
  const list = SHOWN.slice().sort(SORTS[S.sort][1]);
  $("#shownLine").innerHTML = "<b>" + fmt(list.length) + "</b> shown, sorted by <select id='sortSel'>" + Object.keys(SORTS).map((k) => '<option value="' + k + '"' + (k === S.sort ? " selected" : "") + ">" + SORTS[k][0] + "</option>").join("") + "</select>";
  $("#sortSel").onchange = (e) => { S.sort = e.target.value; buildList(); };
  $("#flist").innerHTML = rowsHtml(list.slice(0, S.limit)) + (list.length > S.limit ? '<div class="more" id="moreBtn">Show ' + Math.min(300, list.length - S.limit) + " more of " + fmt(list.length - S.limit) + "</div>" : "");
  const m = $("#moreBtn"); if (m) m.onclick = () => { S.limit += 300; buildList(); };
}
document.addEventListener("click", (e) => {
  const mo = e.target.closest && e.target.closest("[data-more]"); if (mo) { e.preventDefault(); mo.nextElementSibling.hidden = false; mo.remove(); return; }
  const c = e.target.closest && e.target.closest("[data-co]"); if (c) { e.preventDefault(); const r = R[+c.dataset.co]; openCo(r.k); if (r.on_) fly([r.x, r.y], r.ring ? 7.5 : 10); return; }
  const sp = e.target.closest && e.target.closest("[data-spot]"); if (sp) { e.preventDefault(); openSpot(+sp.dataset.spot); return; }
  const m = e.target.closest && e.target.closest("[data-ess]"); if (m) { e.preventDefault(); openEssay(m.dataset.ess); }
});
function fly(ll, z) { map.flyTo({ center: ll, zoom: Math.max(map.getZoom(), z || 4.5), padding: { left: panelRight(), right: rightBox(), top: 0, bottom: 0 }, duration: 1100 }); }

/* ---------- right column and legend ---------- */
function needNote(k) {
  if (!NEED[k]) return '<div class="cutn mute">Showing all ' + fmt(R.length) + " organisations.</div>";
  const n = cnt(NEED[k][0]);
  return '<div class="cutn">Now showing only the ' + fmt(n) + " organisations with " + NEED[k][1] + ". The other " + fmt(R.length - n) + " have no such figure and are hidden.</div>";
}
const CUTS = (k) => NEED[k] ? ' data-tip="Cuts the map down to the ' + fmt(cnt(NEED[k][0])) + " organisations with " + esc(NEED[k][1]) + '. The rest are hidden."' : ' data-tip="Keeps every organisation on the map."';
const cutMark = (k) => NEED[k] ? ' <i class="cut">' + fmt(cnt(NEED[k][0])) + "</i>" : "";
const COLOURS = [["sector", "What they do"], ["role", "Part in the industry"], ["own", "Who owns them"], ["source", "Where they were found"], ["zs", "Size score"], ["us", "Influence score"], ["nsat", "Satellites launched"]];
const SIZES = [["equal", "Same size"], ["nsat", "Satellites launched"], ["orbit", "In orbit now"], ["plan", "Satellites planned"], ["contracts", "U.S. contracts"], ["lobby", "Satellite lobbying"], ["revenue", "Revenue"], ["zs", "Size score"], ["us", "Influence score"]];
function buildTr() {
  $("#trBody").innerHTML = '<div class="bases" style="margin-top:6px">' + CulpritsBasemaps.list.map((b) => '<label><input type="radio" name="bm" value="' + b[0] + '"' + (b[0] === BM.current() ? " checked" : "") + "> " + esc(b[1]) + "</label>").join("") + "</div>" +
    '<div class="psec">View</div><div class="seg" style="align-items:center"><button class="btn' + (proj === "globe" ? " on" : "") + '" data-proj="globe">Globe</button><button class="btn' + (proj === "mercator" ? " on" : "") + '" data-proj="mercator">Flat map</button>' +
    '<label class="chk" style="margin:0 0 0 8px" data-tip="Untick to hide country, city and sea names on every basemap"><input type="checkbox" id="tNames"' + (S.names ? " checked" : "") + "> Place names</label></div>" +
    '<div class="psec">Colour the dots by</div>' + needNote(S.colour) + '<div class="seg">' + COLOURS.map(([k, l]) => '<button class="btn' + (S.colour === k ? " on" : "") + '" data-colour="' + k + '"' + CUTS(k) + ">" + l + cutMark(k) + "</button>").join("") + "</div>" +
    '<div class="psec">Size the dots by</div>' + needNote(S.size) + '<div class="seg">' + SIZES.map(([k, l]) => '<button class="btn' + (S.size === k ? " on" : "") + '" data-size="' + k + '"' + CUTS(k) + ">" + l + cutMark(k) + "</button>").join("") + "</div>";
  document.querySelectorAll("input[name=bm]").forEach((i) => i.onchange = () => BM.set(i.value));
  document.querySelectorAll("[data-proj]").forEach((b) => b.onclick = () => { proj = b.dataset.proj; map.setProjection({ type: proj }); freeFlat(); buildTr(); });
  document.querySelectorAll("[data-colour]").forEach((b) => b.onclick = () => { S.colour = b.dataset.colour; buildTr(); apply(); });
  document.querySelectorAll("[data-size]").forEach((b) => b.onclick = () => { S.size = b.dataset.size; buildTr(); apply(); });
  $("#tNames").onchange = (e) => { S.names = e.target.checked; if (S.names) BM.set(BM.current()); else applyNames(); };
}
function buildLeg() {
  if (!$("#legBody")) return;
  const sw3 = secSw(0);
  let h = '<div class="psec" style="margin-top:0">Where a dot sits' + QM("Paler dots have no satellite working now, or are ground stations that have closed. A small number beside a dot is how many organisations are at that exact point; click it for the list.") + "</div>" +
    '<div class="li" style="cursor:default"><span class="sw" style="background:' + sw3 + '"></span>Solid: building, street or postcode<span class="n">' + fmt(TOT.exact) + "</span></div>" +
    '<div class="li" style="cursor:default"><span class="sw" style="background:transparent;box-shadow:0 0 0 1.5px ' + sw3 + '"></span>Ring: only its town is known<span class="n">' + fmt(TOT.rings) + "</span></div>" +
    '<div class="li" style="cursor:default"><span class="sw" style="background:' + sw3 + ';opacity:.45;border-radius:0;height:2px"></span>No place on record: in the list only<span class="n">' + fmt(TOT.none) + "</span></div>" +
    '<div style="height:8px"></div>';
  const li = (on, data, sw, label, n, tipTxt) => '<div class="li' + (on ? "" : " off") + '" ' + data + (tipTxt ? ' data-tip="' + esc(tipTxt) + '"' : "") + '><span class="sw" style="background:' + sw + '"></span>' + esc(label) + '<span class="n">' + fmt(n) + "</span></div>";
  const cap = (t, tipT) => '<div class="mute" style="font-size:11.4px;margin:2px 0 3px">' + t + (tipT ? " " + QM(tipT) : "") + "</div>";
  if (S.colour === "sector") h += cap("Dot colour: what it does. Click to hide or show.") + SECT.map((s, i) => li(S.sec.has(i), 'data-lsec="' + i + '"', secSw(i), s, TOT.sec[i], SECT_TIP[i])).join("");
  else if (S.colour === "source") h += cap("Dot colour: the first record the organisation was found in.") + SRCK.map((s) => li(S.src.has(s), 'data-lsrc="' + s + '"', srcCol(s, 1), SRC[s][0], TOT.srcMain[s], SRC[s][1])).join("");
  else if (S.colour === "zs") h += cap("Dot colour: how big the organisation is, 3 to 15.", Z_TIP) + ZB.map((b, i) => li(S.zs.has(i - 1), 'data-lzs="' + (i - 1) + '"', zCol(b[1], 1), b[0], TOT.zs[i])).slice(1).join("");
  else if (S.colour === "us") h += cap("Dot colour: how much pull it has, 4 to 15.", U_TIP) + UB.map((b, i) => li(S.us.has(i - 1), 'data-lus="' + (i - 1) + '"', uCol(b[1], 1), b[0], TOT.us[i])).slice(1).join("");
  else if (S.colour === "own") h += cap("Dot colour: what kind of body it is.") + OWN.map((t, i) => li(S.own.has(i), 'data-lown="' + i + '"', ownCol(i, 1), t[0], TOT.own[i], t[1])).join("");
  else if (S.colour === "nsat") h += cap("Dot colour: satellites it has owned or built since 1957.") + NB.map((b, i) => li(S.nb.has(i - 1), 'data-lnb="' + (i - 1) + '"', nCol(b[1], 1), b[0], TOT.nb[i])).slice(1).join("");
  else h += cap("Dot colour: its part in the industry.") + ROLE.map((t, i) => li(S.role.has(i), 'data-lrole="' + i + '"', roleCol(i, 1), t[0], TOT.roleMain[i], t[1])).join("");
  if (S.size !== "equal") {
    const M = { nsat: ["satellites launched", [[1, "1"], [10, "10"], [100, "100"], [1000, "1,000"], [10000, "10,000"]], "Satellites the organisation has owned or built, each counted once. Organisations with none are hidden."],
      orbit: ["satellites in orbit now", [[1, "1"], [10, "10"], [100, "100"], [1000, "1,000"], [10000, "10,000"]], "Satellites it owned or built that are still in orbit, working or dead."],
      plan: ["satellites planned", [[10, "10"], [1000, "1,000"], [100000, "100,000"], [1000000, "1M"]], "Every satellite in the fleets it has announced or filed for, including any already launched. Most plans this large have never been built."],
      lobby: ["satellite lobbying, 2025", [[10000, "$10,000"], [100000, "$100,000"], [1000000, "$1M"]], "An estimate. Each 2025 report gives one sum for all its subjects, so the sum was divided evenly among them and only the share for subjects that name satellites was counted."],
      contracts: ["U.S. federal satellite contracts", [[1, "$1M"], [100, "$100M"], [10000, "$10B"]], "Money the U.S. government has committed since October 2007 on contracts coded as space vehicles and their parts or as satellite telecommunications. For a company with several dots the figure is the whole company's and is repeated on each."],
      revenue: ["yearly revenue", [[10, "$10M"], [1000, "$1B"], [100000, "$100B"]], "All of the company's revenue in the latest year Wikidata records, not only its satellite business. For a company with several dots the figure is repeated on each."],
      zs: ["size score", [[3, "3"], [7, "7"], [11, "11"], [15, "15"]], Z_TIP], us: ["influence score", [[4, "4"], [7, "7"], [11, "11"], [15, "15"]], U_TIP] }[S.size];
    h += '<div class="psec" style="margin-top:10px">Dot size: ' + M[0] + QM(M[2]) + '</div><div class="sizes">' + M[1].map(([v, l]) => { const d = 2 * RAD[S.size](v) * 1.05; return "<span><i style='width:" + d + "px;height:" + d + "px'></i>" + l + "</span>"; }).join("") + "</div>";
  }
  h += '<div class="psec" style="margin-top:10px">Layers</div>' +
    '<label class="chk" data-tip="Shades each country by how many of the organisations now shown are based there."><input type="checkbox" id="shadeChk"' + (S.shade ? " checked" : "") + "> Shade countries by number of organisations</label>" +
    '<div class="ramp">' + P.shade.map((c) => '<span style="background:' + c + ';opacity:.8"></span>').join("") + '</div><div class="rlab"><span>1–4</span><span>5–19</span><span>20–49</span><span>50–199</span><span>200+</span></div>' +
    '<label class="chk" data-tip="Draws a line between every parent body and the organisations under it, among those now shown. Parents are those the catalogue records."><input type="checkbox" id="allOwnChk"' + (S.allOwn ? " checked" : "") + "> All ownership links</label>" +
    '<label class="chk" data-tip="When an entry is open, stronger lines run to its parent, the bodies under it, its investors and what it invests in."><input type="checkbox" id="ownChk"' + (S.ownLines ? " checked" : "") + "> Lines for the open entry</label>" +
    '<label class="chk" data-tip="Draws a line from every fund, shareholder or parent to the organisations it backs or owns, among those now shown."><input type="checkbox" id="invChk"' + (S.invLines ? " checked" : "") + "> Investor links</label>";
  $("#legBody").innerHTML = h;
  const on = (sel, fn) => document.querySelectorAll(sel).forEach((e) => e.onclick = () => { fn(e.dataset); apply(); });
  on("[data-lsec]", (d) => tg(S.sec, +d.lsec)); on("[data-lsrc]", (d) => tg(S.src, d.lsrc)); on("[data-lzs]", (d) => tg(S.zs, +d.lzs));
  on("[data-lus]", (d) => tg(S.us, +d.lus)); on("[data-lown]", (d) => tg(S.own, +d.lown)); on("[data-lnb]", (d) => tg(S.nb, +d.lnb)); on("[data-lrole]", (d) => tg(S.role, +d.lrole));
  $("#shadeChk").onchange = (e) => { S.shade = e.target.checked; paint(); };
  $("#allOwnChk").onchange = (e) => { S.allOwn = e.target.checked; drawLines(); };
  $("#invChk").onchange = (e) => { S.invLines = e.target.checked; drawLines(); };
  $("#ownChk").onchange = (e) => { S.ownLines = e.target.checked; drawLines(); };
}

/* ---------- boxes ---------- */
const shortUrl = (u) => { try { const x = new URL(/^https?:/i.test(u) ? u : "http://" + u); return x.hostname.replace(/^www\./, ""); } catch (e) { return u; } };
const link = (u, l) => '<a href="' + esc(u) + '" target="_blank" rel="noopener">' + esc(l || shortUrl(u)) + "</a>";
const coLink = (k) => '<a href="#" data-co="' + k + '">' + esc(R[k].n) + "</a>";
/*@@BOXES@@*/
function showDet(html, wide) { const d = $("#det"); $("#detBody").className = "scroll bx"; $("#detBody").innerHTML = html; d.classList.toggle("wide", !!wide); d.classList.add("open"); $("#detBody").scrollTop = 0; fitDet(); }
function closeDet() { $("#det").classList.remove("open"); S.region = null; setSel(null); hiRegion(null); }
$("#detX").onclick = closeDet;
document.addEventListener("keydown", (e) => { if (e.key === "Escape") { if ($(".page.open")) document.querySelectorAll(".page").forEach((p) => p.classList.remove("open")); else closeDet(); } });
const H4 = (t, n) => "<h4>" + t + (n ? "<span>" + n + "</span>" : "") + "</h4>";
const inl = (arr, n) => arr.length <= n + 2 ? arr.join(", ") : arr.slice(0, n).join(", ") + ', <a href="#" data-more="1" class="mute">and ' + fmt(arr.length - n) + " more</a><span hidden>, " + arr.slice(n).join(", ") + "</span>";
/*@@FACTS@@*/
const WORD5 = ["nothing found", "very little", "little", "some", "considerable", "high", "very high"];
function marks(r) {
  const z = r.z, u = r.i; let s = '<div class="marks">';
  s += mark("Size", Z_TIP, z ? z[0] : 0, zCol(z ? z[0] : 0, 1), z ? ZB[zBand(z[0]) + 1][0].split(" \u00b7 ")[1] : "no figures found", [["Satellites launched", z && z[1]], ["Yearly revenue", z && z[2]], ["Number of staff", z && z[3]]]);
  return s + mark("Influence", U_TIP, u[0], uCol(u[0], 1), WORD5[uBand(u[0]) + 1], [["Lobbying in Washington, 2025", u[1]], ["Ownership and investment ties", u[2]], ["Business with governments", u[3]]]) + "</div>";
}
const yrs = (r) => r.y0 ? (r.y0 === r.y1 ? String(r.y0) : r.y0 + " to " + r.y1) : "";
const PSN = { hand: "a location looked up by hand", space: "the address used on the companion map Who Runs Space", web: "the address on its own website", wd: "Wikidata", gleif: "the address on its company registration (GLEIF register)", osm: "OpenStreetMap", usasp: "the address on its U.S. contract record", gcat: "the satellite catalogue", ovm: "Overture Maps, an open database of mapped places", reg: "a public register of companies or grants", fix: "the town the satellite catalogue names, because the catalogue's own coordinates for it are wrong", town: "the town noted when it was added by hand, not yet checked against an address", adv: "its filing in the U.S. register of investment advisers (Form ADV)" };
const PCN = { b: "Its building or site", s: "Its street address", p: "Its postcode area" };
function PSW(r) {
  if (!r.on_) return "No place found beyond the country, so it has no dot.";
  const src = PSN[r.ps] || "its own records";
  return (r.pc === "t" ? "Its town or district only, from " + src + (r.ps === "gcat" ? ", which gives a point good to about 2 km" : "") + ". No street address was found." : PCN[r.pc] + ", from " + src + ".") + (r.pu && /^https?:/.test(r.pu) ? " " + link(r.pu) : "");
}
function openSpot(k) {
  const l = R.filter((x) => x.sp === k), on = new Set(SHOWN.map((r) => r.k)), sh = l.filter((r) => on.has(r.k)), r0 = l[0]; S.region = null; hiRegion(null); setSel(null);
  showDet("<h3>" + fmt(l.length) + ' organisations at one point</h3><p class="sub">' + esc([r0.loc, r0.cn].filter(Boolean).join(", ")) + '</p><p class="m">' + (r0.pc === "t" ? "Only the town is known for these, so they share the point the records give for it." : r0.pc === "p" ? "These share a postcode, and its centre is the closest point found." : "These share an address or a site.") + (sh.length < l.length ? " " + fmt(sh.length) + " of them match the current filters." : "") + "</p>" + H4("Organisations", SORTS[S.sort][0]) + rowsHtml(l.slice().sort(SORTS[S.sort][1])), 1);
}
function openCo(k) {
  const r = R[k]; S.region = null; hiRegion(null); setSel(k);
  const g = r.gg, place = [r.loc, r.cn].filter(Boolean).join(", ");
  let h = "<h3>" + esc(r.n) + '</h3><p class="sub">' + esc(place) + "</p>" + '<p class="tags"><span data-tip="' + esc(OWN[r.own][1]) + '">' + esc(OWN[r.own][0]) + "</span>" + r.rl.map((i) => '<span data-tip="' + esc(ROLE[i][1]) + '">' + esc(ROLE[i][0]) + "</span>").join("") +
    (r.mil ? '<span class="hot">' + pl(r.mil, "military or spy satellite", "military or spy satellites") + "</span>" : "") + "</p>";
  if (r.d) h += "<p>" + esc(r.d.charAt(0).toUpperCase() + r.d.slice(1)) + (/[.!?]$/.test(r.d) ? "" : ".") + (r.en ? ' <span class="mute">Found in ' + esc(r.en) + ".</span> " + link(r.ev, "source") : r.ev ? " " + link(r.ev, "source") : r.q ? ' <span class="mute">(Wikidata)</span>' : "") + "</p>";
  if (r.prod) h += '<p class="m">Sells: ' + esc([].concat(r.prod).join(", ").replace(/\s+/g, " ").replace("Brokerer", "Broker")) + ".</p>";
  if (r.a && r.a.length) h += '<p class="m">Earlier or other names: ' + r.a.map(esc).join("; ") + ".</p>";
  if (r.z || r.iv > 3) h += marks(r);
  if (r.t) {
    const f = [];
    if (r.on) f.push(["Owned", pl(r.on, "satellite", "satellites")]);
    if (r.bn) f.push(["Built", pl(r.bn, "satellite", "satellites")]);
    if (r.on && r.bn) f.push(["Counted once", fmt(r.t)]);
    f.push(["Launched", yrs(r)]);
    f.push(["In orbit now", fmt(r.io) + (r.io ? ", " + fmt(r.act) + " working" : "")]);
    f.push(["Dead in orbit", fmt(r.dead)]);
    f.push(["Pieces shed", fmt(r.deb) + " catalogued" + (r.deb ? ", " + fmt(r.dio) + " still in orbit" : "")]);
    f.push(["Came down", fmt(r.re) + (r.re5 ? ", " + fmt(r.re5) + " of those launched since 2019" : "")]);
    f.push(["Military or spy", fmt(r.mil)]);
    f.push(["For governments", fmt(r.gov)]);
    h += H4("Satellites", "catalogue of " + esc(D.ASOF)) + facts(f);
    if (r.fam && r.fam.length) h += '<p class="m">Most common names: ' + r.fam.map((x) => esc(x[0]) + " (" + fmt(x[1]) + ")").join(", ") + ".</p>";
    h += '<p class="m">What they do: ' + r.sec.map((s) => '<span class="sw" style="background:' + secSw(s) + '"></span> ' + esc(SECT[s])).join(" &nbsp; ") + "</p>";
    const q = []; if (r.qo) q.push("the owner of " + fmt(r.qo)); if (r.qb) q.push("the builder of " + fmt(r.qb));
    if (q.length) h += '<p class="m">The catalogue puts a question mark beside this organisation as ' + q.join(" and ") + ((r.qo || 0) + (r.qb || 0) === 1 ? " satellite" : " satellites") + ". Its author was not sure.</p>";
  } else h += r.rl.filter((i) => i !== 14).map((i) => '<p class="m">' + esc(ROLE[i][1]) + "</p>").join("");
  if (r.lv) { const f = [["To orbit", pl(r.lv[0], "launch", "launches") + (r.lv[1] ? ", " + fmt(r.lv[1]) + " failed" : "")], ["Years", r.lv[2] === r.lv[3] ? String(r.lv[2]) : r.lv[2] + "\u2013" + r.lv[3]]]; if (r.lv[4].length) f.push(["Rockets", r.lv[4].map(esc).join(", "), 1]); h += H4("Launches", "catalogue of " + esc(D.ASOF)) + facts(f) + '<p class="m">A launch shared by two organisations counts for both, and earlier names are included.</p>'; }
  if (r.op || r.dishes || r.off) { const f = []; if (r.op) f.push(["Operator", esc(r.op), 1]); if (r.dishes) f.push(["Antennas", fmt(r.dishes) + " mapped"]); if (r.off) f.push(["Status", "Closed or out of use", 1]); h += H4("The site") + facts(f); }
  const pr = (x) => coLink(x[0]) + " (" + fmt(x[1]) + (x[2] ? ", " + (x[2] === x[1] ? "all" : fmt(x[2])) + " military or spy" : "") + ")";
  if (r.su || r.cu) { const f = []; if (r.su) f.push(["Built by", inl(r.su.map(pr), 6), 1]); if (r.cu) f.push(["Built for", inl(r.cu.map(pr), 6), 1]); h += H4(r.su && r.cu ? "Who built for it, and who it built for" : r.su ? "Who built its satellites" : "Who it built for", "satellites") + facts(f); }
  if (r.pl && r.pl.length) h += H4("Planned fleets", r.pn ? fmt(r.pn) + " satellites in all" : "") + '<div class="rows">' + r.pl.map((p) => '<div><span class="t">' + esc(p[0]) + "<small>" + [p[4] && esc(p[4]), p[3] && p[3] !== "?" && "first launch " + esc(p[3]), p[5] ? esc(p[5].toLowerCase().replace("?", "")) : p[7] && "cancelled"].filter(Boolean).join(" \u00b7 ") + (p[6] ? " " + link(p[6], "source") : "") + '</small></span><span class="r">' + (p[1] ? fmt(p[1]) + " planned" : "size not given") + (p[2] ? ", " + fmt(p[2]) + " launched" : "") + "</span></div>").join("") + "</div>";
  if (r.agg) h += '<p class="m">With the bodies under it: ' + fmt(r.agg[0]) + " satellites launched, " + fmt(r.agg[1]) + " in orbit now, " + fmt(r.agg[2]) + " dead satellites and pieces left in orbit, " + fmt(r.agg[3]) + " military or spy satellites. The scores use these totals.</p>";
  const own = [];
  if (r.par >= 0) own.push(["Part of", coLink(r.par), 1]);
  if (r.ch && r.ch.length) own.push(["Bodies under it", inl(r.ch.slice().sort((a, b) => R[b].t - R[a].t).map(coLink), 8), 1]);
  if (r.ow && r.ow.length) own.push(["On Wikidata", r.ow.map((o) => o[0] >= 0 ? '<a href="#" data-co="' + o[0] + '">' + esc(o[1]) + "</a>" : esc(o[1])).join(", ") + ' <span class="mute">(owners or parents recorded there, past owners included where Wikidata gives no end date)</span>', 1]);
  if (r.pubv) own.push(["Shares traded", esc(r.pubv[0]) + (r.pubv[1] ? " (" + esc(r.pubv[1]) + ")" : ""), 1]);
  if (r.since) own.push(["Dates", esc(r.since) + (r.until ? " to " + esc(r.until) : " to now") + (r.role < 4 ? " under this name or its earlier ones" : ""), 1]);
  if (own.length) h += H4("Ownership") + facts(own);
  const inv = [];
  if (r.ftype) inv.push(["Kind", esc(r.ftype.replace(/VC/g, "venture capital")), 1]);
  if (r.bk && r.bk.length) inv.push(["Backed by", inl(r.bk.map(coLink), 8), 1]);
  if (r.hold.length) inv.push(["Backs or owns", inl(r.hold.map(coLink), 10), 1]);
  if (r.hr && r.hr.length) inv.push(["Also backs", inl(r.hr.map(esc), 8) + ' <span class="mute">(not on the map under this name)</span>', 1]);
  if (inv.length) h += H4("Investment", r.hold.length ? pl(r.hold.length, "organisation on the map", "organisations on the map") : "") + facts(inv);
  const mon = [];
  if (r.rvv) mon.push(["Revenue", usd(r.rvv[0]) + (r.rvv[1] ? " in " + esc(r.rvv[1]) : "") + (r.rvv[2] !== "United States dollar" ? ", converted from " + esc(r.rvv[2]) : "") + " (Wikidata)", 1]);
  if (r.empv) mon.push(["Staff", fmt(r.empv[0]) + " in " + esc(r.empv[1]) + " (Wikidata)", 1]);
  if (r.ctv) mon.push(["U.S. contracts", usd(r.ctv) + " committed since October 2007 on federal contracts coded as space vehicles or satellite telecommunications (USAspending.gov)", 1]);
  if (r.useg && r.useg[0] && r.useg[1]) mon.push(["Of which", usd(r.useg[1]) + " space vehicles and parts, " + usd(r.useg[0]) + " satellite telecommunications", 1]);
  if (r.lsv) { const l = r.lsv; mon.push(["Satellite lobbying", "About $" + fmt(l[1]) + " in 2025. " + (l[2] === 1 ? "One report names" : fmt(l[2]) + " reports name") + " satellites, in " + fmt(l[3]) + " of " + pl(l[4], "subject", "subjects") + (l[2] === 1 ? "; it comes" : "; they come") + " to $" + fmt(l[0]) + " in all, not split by subject. " + (l[5] ? '<span class="mute">One subject reads: \u201c' + esc(l[5]) + (l[5].length >= 259 ? "\u2026" : "") + "\u201d</span> " : "") + link(l[6], "see the report"), 1]); }
  if (r.lbv) mon.push(["All lobbying", "$" + fmt(r.lbv) + " reported for 2025 on every subject under the U.S. Lobbying Disclosure Act", 1]);
  if (mon.length) h += H4("Money", g ? "whole company: " + esc(g.n) : "") + facts(mon) + (g && g.ks.length > 1 ? '<p class="m">These figures are for ' + esc(g.n) + " as a whole and are repeated on each of its " + g.ks.length + " dots: " + inl(g.ks.filter((x) => x !== r.k).map(coLink), 6) + ".</p>" : "");
  const ln = [];
  if (r.u) ln.push(link(r.u)); if (r.wp) ln.push(link(r.wp, "Wikipedia")); if (r.q) ln.push(link("https://www.wikidata.org/wiki/" + r.q, "Wikidata"));
  if (r.s.indexOf("G") >= 0) ln.push(link("https://planet4589.org/space/gcat/data/tables/orgs.html", "catalogue of organisations"));
  h += H4("Location") + facts([["Placed at", PSW(r), 1]].concat(r.ad && r.on_ ? [["Address used", esc(r.ad), 1]] : []));
  const mates = r.sp != null ? R.filter((x) => x.sp === r.sp && x.k !== r.k) : [];
  if (mates.length) h += '<p class="m">Also at this exact point: ' + inl(mates.map((x) => coLink(x.k)), 4) + ".</p>";
  if (ln.length) h += '<p class="foot mute">' + ln.join(" · ") + "</p>";
  h += '<p class="foot mute">Found in: ' + r.s.map((s) => '<span data-tip="' + esc(SRC[s][1]) + '">' + esc(SRC[s][0]) + "</span>").join(", ") + ".</p>";
  showDet(h, 1);
}
function hiRegion(reg) { if (map && map.getLayer("cty-hi")) map.setFilter("cty-hi", ["==", ["get", "iso3"], reg || ""]); }
function openRegion(reg) {
  setSel(null); S.region = reg; hiRegion(reg);
  const name = D.I3[reg] || reg, allR = R.filter((r) => r.i3 === reg), sh = allR.filter(pass).sort(SORTS.t[1]);
  const sum = (f) => allR.reduce((a, r) => a + (r.on ? r[f] : 0), 0);
  let h = "<h3>" + esc(name) + '</h3><p class="sub">' + pl(allR.length, "organisation", "organisations") + " based here</p>";
  if (allR.length) h += facts([["Owners here", pl(allR.filter((r) => r.on).length, "organisation", "organisations")], ["Builders here", pl(allR.filter((r) => r.bn).length, "organisation", "organisations")],
    ["Armed forces", pl(allR.filter((r) => r.cl === 2).length, "body", "bodies")], ["Universities and non-profits", fmt(allR.filter((r) => r.cl === 3).length)], ["Part makers", fmt(allR.filter((r) => r.rl.indexOf(5) >= 0).length)], ["Ground stations", fmt(allR.filter((r) => r.rl.indexOf(6) >= 0).length)], ["Investors", fmt(allR.filter((r) => r.rl.indexOf(10) >= 0).length)], ["No place found", fmt(allR.filter((r) => !r.on_).length)]]) +
    '<p class="m">Satellites are counted under their owner\'s town, and a satellite with two owners is counted under each, so the figures in the list below do not add up to a national total.</p>';
  if (sh.length < allR.length) h += '<p class="m">' + fmt(sh.length) + (sh.length === 1 ? " matches" : " match") + ' the current filters. <a href="#" id="regAll">List all ' + fmt(allR.length) + "</a></p>";
  if (sh.length) {
    const bySec = SECT.map((_, i) => sh.filter((r) => r.sec[0] === i).length);
    h += '<div class="secbar" style="display:flex">' + bySec.map((n, i) => n ? '<span style="flex:' + n + ";background:" + secSw(i) + '" data-tip="' + esc(SECT[i]) + ": " + n + '"></span>' : "").join("") + "</div>";
    h += H4("Organisations", SORTS[S.sort][0]) + rowsHtml(sh.slice(0, 400));
  }
  if (!allR.length) h += '<p class="m">None of the records used for this map names an organisation based here.</p>';
  showDet(h);
  const ra = $("#regAll"); if (ra) ra.onclick = (e) => { e.preventDefault(); resetF(); if (NEED[S.colour]) S.colour = "sector"; if (NEED[S.size]) S.size = "equal"; buildTr(); buildKey(); apply(); openRegion(reg); };
}

/* ---------- reference library ---------- */
const EVN = (name) => D.EV.find((e) => e[0] === name) || [name, "", 0, 0];
const SPX = R.find((r) => r.n.indexOf("SpaceX (Seattle)") === 0) || { act: 0, mil: 0 };
const CTG = Object.values(GRP).filter((g) => g.ct > 0).map((g) => [g.n, g.ct, g.ks[0]]).concat(R.filter((r) => r.ct && !r.g).map((r) => [r.n, r.ct, r.k]));
const LSG = Object.values(GRP).filter((g) => g.ls).map((g) => [g.n, g.ls[1], g.ks[0]]).concat(R.filter((r) => r.ls && !r.g).map((r) => [r.n, r.ls[1], r.k]));
const CTSUM = CTG.reduce((a, x) => a + x[1], 0);
const LIVE = { pay: T.pay, io: T.io, act: T.act, dead: T.io - T.act, deb: T.deb_io, rb: T.rb_io, re: T.re, re5: T.re5, leo: T.leo, mil: T.mil,
  y2015: D.YR["2015"], y2019: D.YR["2019"], y2025: D.YR["2025"], ev_fy: EVN("Feng Yun 1C")[2], ev_fy_io: EVN("Feng Yun 1C")[3], ev_col: EVN("Kosmos-2251")[2] + EVN("Iridium 33")[2], ev_1408: EVN("Kosmos-1408")[2],
  spx: SPX.act, spxpct: Math.round(100 * SPX.act / T.act), spxmil: SPX.mil, ctall: usd(D.CT_ALL), ctpct: Math.round(100 * CTSUM / D.CT_ALL), spxown: D.SPXOWN, lsn: D.LT.cl, lsr: D.LT.n, lsm: usd(D.LT.amt / 1e6), lse: usd(D.LT.est / 1e6) };
const TOPF = { junk: (r) => r.junk, act2: (r) => r.g === "spacex" ? 0 : r.act, re5: (r) => r.re5, leo: (r) => r.leo, omil: (r) => r.omil };
function topList(field, n) {
  if (field === "ct" || field === "ls") return (field === "ct" ? CTG : LSG).slice().sort((a, b) => b[1] - a[1]).slice(0, n).map((x) => '<a href="#" data-co="' + x[2] + '">' + esc(x[0]) + "</a> (" + (field === "ct" ? usd(x[1]) : "about $" + fmt(x[1])) + ")").join(", ");
  const fn = TOPF[field]; return R.filter((r) => r.role < 3).sort((a, b) => fn(b) - fn(a)).slice(0, n).map((r) => coLink(r.k) + " (" + fmt(fn(r)) + ")").join(", ");
}
// {n:key} is a live count; {f} is the number of organisations the write-up's button shows; {top:field:n} lists the largest; [[text|name]] links the text to the organisation whose name starts with that
function essFill(m) {
  return m.html.replace(/\{n:(\w+)\}/g, (_, k) => LIVE[k] == null ? "" : typeof LIVE[k] === "string" ? LIVE[k] : fmt(LIVE[k])).replace(/\{f\}/g, () => fmt(cnt(ESSAY_F[m.f]))).replace(/\{top:(\w+):(\d+)\}/g, (_, f, n) => topList(f, +n))
    .replace(/\[\[([^|\]]+)\|([^\]]+)\]\]/g, (_, t, n) => { const r = R.find((x) => x.n.indexOf(n) === 0); return r ? '<a href="#" data-co="' + r.k + '">' + t + "</a>" : t; });
}
function openEssay(id) {
  const m = ESSAYS.find((x) => x.id === id); if (!m) return;
  S.region = null; setSel(null); hiRegion(null);
  showDet("<h3>" + esc(m.title) + '</h3><p class="sub">' + esc(m.kick) + '</p><div class="essay">' + essFill(m) + "</div>" +
    (m.f ? '<button type="button" class="btn" id="essShow">' + (S.ess === m.f ? "Show every organisation again" : "Show the " + fmt(cnt(ESSAY_F[m.f])) + " organisations " + m.who) + "</button>" : "") +
    '<details style="margin-top:12px;border-top:1px solid var(--line2);border-bottom:0"><summary>Sources (' + m.src.length + ')</summary><div class="srcs">' + m.src.map((s) => '<a href="' + esc(s.u) + '" target="_blank" rel="noopener">' + esc(s.t) + "</a>").join("") + "</div></details>", 1);
  const b = $("#essShow"); if (b) b.onclick = () => { if (S.ess === m.f) S.ess = ""; else { resetF(); S.ess = m.f; } buildKey(); apply(); openEssay(id); };
}
function buildLib() {
  $("#libN").textContent = ESSAYS.length;
  $("#libBody").innerHTML = ESSAYS.map((m) => '<div class="ml" data-ess="' + m.id + '">' + esc(m.title) + '<span class="n">' + esc(m.kick) + "</span></div>").join("");
}

/* ---------- pages ---------- */
/*@@PAGES@@*/
const openPage = (id) => { $("#" + id).classList.add("open"); $("#" + id).scrollTop = 0; };
$("#aboutBtn").onclick = () => openPage("about"); $("#methodBtn").onclick = () => openPage("method");
$("#aboutClose").onclick = () => $("#about").classList.remove("open"); $("#methodClose").onclick = () => $("#method").classList.remove("open");
document.addEventListener("click", (e) => { if (e.target.closest(".page [data-co]") || e.target.closest(".page [data-ess]")) document.querySelectorAll(".page").forEach((p) => p.classList.remove("open")); }, true);
const fold = (btn, box) => { $(btn).onclick = () => { $(box).classList.toggle("min"); $(btn).textContent = $(box).classList.contains("min") ? "+" : "\u2212"; fitBoxes(); }; };
fold("#toggleKey", "#key"); fold("#toggleTr", "#tr"); fold("#libTog", "#lib"); fold("#toggleLeg", "#legBox");
$("#worldBtn").onclick = () => home();

/* ---------- stars behind the globe ---------- */
function stars() {
  const c = document.createElement("canvas"); c.id = "stars"; const host = map.getContainer(); host.insertBefore(c, host.firstChild);
  const g = c.getContext("2d"); let seed = 20270101; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const ST = Array.from({ length: 1600 }, () => { const m = Math.pow(rnd(), 3.2); return { x: rnd(), y: rnd(), r: 0.45 + 1.15 * m, o: 0.28 + 0.62 * rnd() * (0.5 + m), d: 0.25 + 0.75 * rnd(), c: ["236,232,222", "214,222,232", "228,214,206"][Math.floor(rnd() * 3)] }; });
  let W = 0, H = 0, q = 0;
  const draw = () => {
    q = 0; const dpr = Math.min(2, devicePixelRatio || 1), w = host.clientWidth, h = host.clientHeight;
    if (w !== W || h !== H) { W = w; H = h; c.width = w * dpr; c.height = h * dpr; g.setTransform(dpr, 0, 0, dpr, 0, 0); }
    g.clearRect(0, 0, W, H); const m = map.getCenter(), n = Math.min(ST.length, Math.round(W * H / 1150)), sx = -m.lng * 1.6, sy = m.lat * 1.6;
    for (let i = 0; i < n; i++) { const s = ST[i]; let x = (s.x * W + sx * s.d) % W, y = (s.y * H + sy * s.d) % H; if (x < 0) x += W; if (y < 0) y += H; g.fillStyle = "rgba(" + s.c + "," + s.o + ")"; g.beginPath(); g.arc(x, y, s.r, 0, 6.2832); g.fill(); }
  };
  const ask = () => { if (!q) q = requestAnimationFrame(draw); };
  map.on("move", ask); map.on("resize", ask); draw();
}

/* ---------- map interaction ---------- */
let hovReg = null;
function regionAt(pt) { const c = map.queryRenderedFeatures(pt, { layers: ["cty-fill"] }); return c.length && D.I3[c[0].properties.iso3] ? c[0].properties.iso3 : null; }
const hit = (pt) => map.queryRenderedFeatures([[pt.x - 3, pt.y - 3], [pt.x + 3, pt.y + 3]], { layers: ["co"] });
/* what a line stands for, in a sentence or two */
function linkText(i, j) {
  const A = R[i], B = R[j], n = (r) => "<b>" + esc(r.n) + "</b>", out = [];
  const one = (x, y) => {   // x is the owner, backer or operator of y
    if (y.par === x.k || (x.ch || []).indexOf(y.k) >= 0) out.push(n(y) + " is part of " + n(x) + ".<br><span class='mute'>" + (x.k < D.NG && y.k < D.NG ? "The satellite catalogue lists it under that parent" + (x.role === 3 ? ", which has no satellites in its own name" : "") + "." : "From the records used for this map.") + "</span>");
    if ((x.hp || []).indexOf(y.k) >= 0) out.push((x.gg ? "<b>" + esc(x.gg.n) + "</b>" : n(x)) + " has put money into " + n(y) + ".<br><span class='mute'>From the list of its holdings in the NewSpace Index, which gives no amount.</span>");
    if ((x.hw || []).indexOf(y.k) >= 0) out.push(n(x) + " owns, or owns part of, " + n(y) + ".<br><span class='mute'>Recorded on Wikidata, which seldom gives the size of the share.</span>");
  };
  one(A, B); one(B, A);
  return out.length ? out.join("<br>") : n(A) + " and " + n(B) + " are linked by ownership or investment.";
}
const hitLine = (pt) => { if (!map.getLayer("lines")) return []; const s = new Set(); return map.queryRenderedFeatures([[pt.x - 4, pt.y - 4], [pt.x + 4, pt.y + 4]], { layers: ["lines"] }).filter((f) => !s.has(f.id) && s.add(f.id)); };
let hovLine = null;
function lineHi(id) { if (hovLine === id) return; if (hovLine != null) map.setFeatureState({ source: "lines", id: hovLine }, { h: false }); hovLine = id; if (id != null) map.setFeatureState({ source: "lines", id }, { h: true }); }
const spotOf = (f) => { const sp = R[f[0].properties.k].sp; if (sp == null) return 0; const n = SHOWN.reduce((a, r) => a + (r.sp === sp ? 1 : 0), 0); return n > 1 ? n : 0; };
function openLink(l) {   // the same explanation in the box, for touch screens, with links to both ends
  S.region = null; hiRegion(null); const s = l.slice(0, 12);
  showDet("<h3>" + (l.length > 1 ? fmt(l.length) + " links pass here" : "What this line means") + "</h3>" + s.map((f) => '<p class="m">' + linkText(f.properties.a, f.properties.b) + "<br>" + coLink(f.properties.a) + " · " + coLink(f.properties.b) + "</p>").join("") + (l.length > 12 ? '<p class="mute">Zoom in to see the rest.</p>' : ""), 1);
}
function init() {
  addLayers(); ready = true; order();
  $("#lede").textContent = "Who owns, builds, launches, supplies, insures, resells and pays for satellites: companies, space agencies, armed forces, spy agencies, universities and investors in " + NCOUNTRY + " countries, with how many satellites each has put up, how many it plans and what it has left in orbit.";
  $("#lede").insertAdjacentHTML("afterend", '<div class="lede" id="ledeCov">An estimated ' + D.COV.pct + "% of the industry is mapped" + QM("It has every owner and builder named in the satellite catalogue, and every organisation that has launched to orbit. For the firms around them no complete list exists. The estimate comes from checking the map against lists it was not made from. The Method page shows the test.") + "</div>");
  buildTr(); buildKey(); buildLeg(); buildLib(); pages(); apply(); boxes(); stars();
  let ctyDone = false; map.on("sourcedata", (e) => { if (!ctyDone && e.sourceId === "cty" && map.isSourceLoaded("cty")) { ctyDone = true; shadeRegions(); } });
  setTimeout(() => home(0), 50);
  map.on("mousemove", (e) => {
    const f = hit(e.point), st = f.length ? spotOf(f) : 0, X = e.originalEvent.clientX, Y = e.originalEvent.clientY;
    if (f.length) {
      lineHi(null); map.getCanvas().style.cursor = "pointer"; if (hovReg && hovReg !== S.region) hiRegion(S.region); hovReg = null;
      const r = R[f[0].properties.k];
      tip("<b style='font-weight:400;color:#f0ece4'>" + esc(r.n) + "</b><br><span class='mute'>" + esc([r.loc.split(",")[0], r.cn].filter(Boolean).join(", ")) + " · " + esc(SECT[r.sec[0]]) + (r.t ? " · " + pl(r.t, "satellite", "satellites") + ", " + fmt(r.io) + " in orbit" : "") + (r.zv ? " · size " + r.zv : "") + (r.iv > 3 ? " · influence " + r.iv : "") + (r.ring ? " · town only" : "") + "</span>" + (st ? "<br><span class='mute'>" + fmt(st) + " organisations at this exact point · click for the list</span>" : ""), X, Y);
      return;
    }
    const ln = hitLine(e.point);
    if (ln.length) {
      map.getCanvas().style.cursor = "pointer"; if (hovReg && hovReg !== S.region) hiRegion(S.region); hovReg = null; lineHi(ln[0].id);
      const p = ln[0].properties;
      tip(linkText(p.a, p.b) + (ln.length > 1 ? "<br><span class='mute'>" + pl(ln.length - 1, "other line passes", "other lines pass") + " here. Zoom in to separate them.</span>" : ""), X, Y); return;
    }
    lineHi(null);
    const reg = regionAt(e.point);
    if (reg) { map.getCanvas().style.cursor = "pointer"; if (reg !== hovReg) { hovReg = reg; hiRegion(reg); } tip("<b style='font-weight:400;color:#f0ece4'>" + esc(D.I3[reg]) + "</b><br><span class='mute'>" + fmt(CN_N[reg] || 0) + " of " + fmt(R.filter((r) => r.i3 === reg).length) + " organisations shown · click for the list</span>", X, Y); }
    else { map.getCanvas().style.cursor = ""; if (hovReg) { hovReg = null; hiRegion(S.region); } tip(null); }
  });
  map.on("mouseout", () => { tip(null); lineHi(null); });
  map.on("click", (e) => { const f = hit(e.point); if (f.length) { if (spotOf(f)) openSpot(R[f[0].properties.k].sp); else openCo(f[0].properties.k); return; } const ln = hitLine(e.point); if (ln.length) { openLink(ln); return; } const reg = regionAt(e.point); if (reg) openRegion(reg); });
}
})();
