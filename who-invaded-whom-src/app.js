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
  e.tracks = ["r", "r2", "r3", "r4", "r5", "r6"].filter((k) => e[k]).map((k) => e[k].map((w, wi) => { const p = place(w[0]); return { lng: p[0], lat: p[1], y: w[1], note: w[2] || ((D.notes || {})[e.id] || {})[(k === "r" ? "r" : k) + "." + wi] || "", name: p[2] || "" }; })).map((t, i) => { const k = ["r", "r2", "r3", "r4", "r5", "r6"].filter((kk) => e[kk])[i]; t.via = (((D.RT || {})[e.id] || {})[k] || []).slice(); const hd = ((D.hand || {})[e.id] || {})[k]; if (hd) { e.handRoute = true; Object.keys(hd).forEach((j) => { j = +j; if (t[j] && t[j + 1]) t.via[j] = [[t[j].lng, t[j].lat]].concat(hd[j], [[t[j + 1].lng, t[j + 1].lat]]); }); } return t; });
  const all = [].concat.apply([], e.tracks), noted = e.tracks[0].filter((w) => w.note);
  const a = noted.length ? noted[noted.length - 1] : e.tracks[0][e.tracks[0].length - 1];
  e.at = [a.lng, a.lat]; e.year = e.y[0]; e.title = e.t; e.nseg = e.tracks.reduce((s, t) => s + Math.max(1, t.length - 1), 0); e.pts = all;
});
/* each account is named for what it was; only some were invasions */
Object.keys(D.kindOf || {}).forEach((k) => D.kindOf[k].split(" ").forEach((id) => { const e = N[id]; if (!e) return; e.lab = D.kindDefs[k][0]; e.sec = D.kindDefs[k][1]; if (k === "migration" || k === "trade") e.kind = k; }));
EV.forEach((e) => { if (e.kind === "consequence") { e.lab = D.kindDefs.consequence[0]; e.sec = D.kindDefs.consequence[1]; } if (!e.lab) { e.lab = "Invasion"; e.sec = "The invasion"; } });
EV.sort((a, b) => a.y[0] - b.y[0] || a.y[1] - b.y[1]);
EV.forEach((e, i) => { e.i = i; });
const isPG = (n) => n.k === "progress" || n.k === "science";
ENTS.forEach((n) => { n.type = "en"; N[n.id] = n; const p = place(n.at); n.at = [p[0], p[1]]; n.year = n.y; n.title = n.n; });
ERAS.forEach((r, i) => { r.type = "era"; r.i = i; r.title = r.t; r.year = r.at; N[r.id] = r; });
/* wars (Wikipedia's list of wars by death toll), battles (DBpedia and Wikidata) and pirate attacks (International Maritime Bureau) */
/* round one hundred and ten: each war's mark sits at a place chosen by hand (data/warnow.js), not at the middle of a country */
const WARAT = WI.warat || {};
const X = WI.X || { battles: [], wars: [], pirates: [] }, WARS = [], BT = [], PI = X.pirates;
X.wars.forEach((w, i) => { const n = { type: "war", id: "w" + i, title: w.n, n: w.n, y: [w.y0, w.y1 == null ? NOW : w.y1], year: w.y0, at: WARAT[w.n] ? [WARAT[w.n][0], WARAT[w.n][1]] : [w.lon, w.lat], noAt: WARAT[w.n] === null, atName: WARAT[w.n] ? WARAT[w.n][2] : "", d: w }; WARS.push(n); N[n.id] = n; });
X.battles.forEach((b, i) => { const n = { type: "bt", id: "b" + i, bi: i, title: b[4], n: b[4], y: [b[2], b[3]], year: b[2], at: [b[0], b[1]], d: b }; BT.push(n); N[n.id] = n; });
/* today's countries, and dated records from other collections */
const PLC = WI.PL || { countries: [], mvc: [], btc: [], rec: [], clash: [] }, CO = [], REC = PLC.rec, CL = PLC.clash, RCN = [];
const ENT_ISO = { united_states: "USA", mexico: "MEX", brazil: "BRA", canada: "CAN", russia: "RUS", china: "CHN", taiwan: "TWN", turkey: "TUR", iran: "IRN", south_africa: "ZAF", indonesia: "IDN", philippines: "PHL", ireland: "IRL" }, ISO_ENT = {};
Object.keys(ENT_ISO).forEach((k) => { if (N[k]) ISO_ENT[ENT_ISO[k]] = N[k]; });
PLC.countries.forEach((c, i) => { const e = ISO_ENT[c.iso]; let n; if (e) { n = e; n.c = c; n.ci = i; } else { n = { type: "co", id: "c" + c.iso, title: c.name, n: c.name, al: c.short !== c.name ? [c.short] : [], year: NOW, y: [NOW, NOW], at: [c.cap[1], c.cap[2]], c, ci: i }; N[n.id] = n; } CO.push(n); });
const RCAT = ["Terrorist attack", "Nuclear explosion", "Military unit", "Military base, airfield or port", "Castle, fort or other fortification", "Missile or weapons test site", "Organisation listed as terrorist, since dissolved"];
REC.forEach((r, i) => { const n = { type: "rc", id: "r" + i, ri: i, title: r[5], n: r[5], y: [r[3], r[4] == null ? NOW : r[4]], year: r[3], at: [r[1], r[2]], d: r }; RCN.push(n); N[n.id] = n; });
/* which of today's countries a point falls in */
const cpoly = (c) => c._p || (c._p = c.poly.map((pg) => pg.map((r) => unring(r, true))));
function inRing(x, y, r) { let ins = false; for (let i = 0, j = r.length - 1; i < r.length; j = i++) { const a = r[i], b = r[j]; if ((a[1] > y) !== (b[1] > y) && x < ((b[0] - a[0]) * (y - a[1])) / (b[1] - a[1]) + a[0]) ins = !ins; } return ins; }
function coAt(x, y) { for (let i = 0; i < CO.length; i++) { const c = CO[i].c, b = c.bb; if (x < b[0] || x > b[2] || y < b[1] || y > b[3]) continue; if (cpoly(c).some((pg) => inRing(x, y, pg[0]) && !pg.slice(1).some((h) => inRing(x, y, h)))) return CO[i]; } return null; }
const KIND = { thing: "Goods, tools and diseases", idea: "Faiths, languages and ideas", org: "Organisations", event: "Other events", holiday: "Holidays", country: "Countries today", place: "Places" };
const KIND1 = { thing: "Goods, tools, diseases", idea: "Faith, language or idea", org: "Organisation", event: "Event", holiday: "Holiday", progress: "A progression in how people lived", science: "A discovery or new capability", country: "Country today", place: "Place", person: "Person" };
const kindOf = (n) => (n.type === "ev" ? (n.lab || "Invasion") : n.type === "era" ? "The world at one moment" : n.type === "st" ? "State" : n.type === "war" ? "War" : n.type === "bt" ? "Battle" : n.type === "co" ? "Country today" : n.type === "rc" ? RCAT[n.d[0]] : KIND1[n.k] || "");

/* states: every polity in the border data becomes something the search can find */
const RC = B.recs, MV = B.moves, SNAMES = B.names, SMETA = B.meta, ST = [];
SNAMES.forEach((name, i) => { const s = { type: "st", id: "s" + i, si: i, title: name, n: name, recs: [], gain: [], lose: [], member: SMETA[i][0], wiki: SMETA[i][1] }; ST.push(s); N[s.id] = s; });
RC.forEach((r, i) => ST[r[0]].recs.push(i));
ST.forEach((s) => { const rs = s.recs.map((i) => RC[i]); s.y = [rs[0][1], rs[rs.length - 1][2]]; s.year = s.y[0]; const big = rs.reduce((a, b) => (b[5] > a[5] ? b : a)); s.at = [big[3], big[4]]; s.peak = big[1]; s.size = big[5]; });
MV.forEach((m, i) => { ST[m[1]].gain.push(i); ST[m[2]].lose.push(i); });
/* round seventy-six: what kind of record each change is (data/mvkind.js, built by mvaudit/build_mvkind.py). The border data's changes
   were worked out by build_borders.py from overlaps between outlines, so some are not changes of hands: s, the same land under a new
   name or ruling house; o, outlines that overlap while the loser keeps the land; x, no such change happened; l, a real change with the
   wrong state named on one side; d, doubtful. s, o and x are left out of the map's marks (unless the viewer switches them on), of the
   spreading conquests, of the even pace and of the summaries of whom a state grew against; every list still shows them, marked. */
const MVKIND = WI.mvkind || {};
/* round eighty-two: index 7 of each change comes from the build (rebuild_moves.py): 'o' where the border data itself
   contradicts the change, because the loser's outline that year still covers the land or two states are shown losing the same
   ground. A hand mark in data/mvkind.js takes precedence over it. */
/* round eighty-seven: a change that retime.py moved to the year it happened carries the border data's own year at index 8, and
   keeps that year in its key, so every note, hand link and mark keyed "year|gainer|loser" still finds it. m.ky is the key year,
   m.k the key; index 0 is the year it plays. */
MV.forEach((m) => { m.ky = m[8] !== undefined && m[8] !== "" && m[8] != null ? m[8] : m[0]; m.k = m.ky + "|" + SNAMES[m[1]] + "|" + SNAMES[m[2]]; });
/* round eighty-nine: after a rebuild of the border data, a change whose year or name moved keeps its old key (data/mvalias.js), so its note follows it */
MV.forEach((m) => { const o = WI.mvalias && WI.mvalias[m.k]; if (o) m.k = o; });
MV.forEach((m) => { m[7] = MVKIND[m.k] || m[7] || ""; });
/* round seventy-nine: the year a change happened where the border data's year is early or late (data/mvyear.js). Since round
   eighty-seven, retime.py moves the land itself to that year in borders.json, so most of these play in the right year; lists, the
   hover box and the popup still give both years. */
const MVYEAR = WI.mvyear || {};
MV.forEach((m) => { const y = MVYEAR[m.k]; m[8] = y == null ? null : y; });
/* since round eighty-seven most of these play in the right year (m.ky differs from m[0]); the few that could not be moved still say both */
const mvMoved = (m) => m.ky !== m[0];
const mvHap = (m) => (mvMoved(m) ? ' <span class="mute">(played in ' + esc(fy(m[0])) + ", the year it happened; the border data has it in " + esc(fy(m.ky)) + ")</span>" : m[8] != null ? ' <span class="mute">(happened in ' + esc(fy(m[8])) + "; the border data shows it in " + esc(fy(m[0])) + ")</span>" : "");
/* round eighty-one: for a change the border data names the wrong state in (kind l), data/mvname.js gives the right one. The
   border data's name is kept and the right one added after it, so the reader sees both. */
const MVNAME = WI.mvname || {};
const mvRight = (m) => {
  const r = MVNAME[m.k];
  if (!r) return "";
  const p = [];
  if (r.g) p.push(/^no state/.test(r.g) ? "in fact " + r.g : "the land in fact went to " + r.g);
  if (r.l) p.push(/^no state/.test(r.l) ? "in fact " + r.l : "it was in fact taken from " + r.l);
  return ' <span class="mute">(' + esc(p.join("; ")) + ")</span>";
};
const mvReal = (m) => !m[7] || m[7] === "l" || m[7] === "d";
const KINDLAB = { s: "Same land, new name or ruling house", o: "Not a change: the outlines overlap", x: "Probably no such change", l: "A real change, with a wrong name in the border data", d: "Doubtful: the record is thin" };

/* the links: who led to whom, with the sentence that says how */
const OUT = {}, INN = {};
/* loc marks a tie of place or membership (a route crossing a country, a battle inside a war). It is not a cause, so chains of cause and effect do not follow it. */
function link(a, b, how, loc) { if (!N[a] || !N[b]) throw new Error("bad link " + a + " > " + b); (OUT[a] = OUT[a] || []).push({ to: b, how, loc }); (INN[b] = INN[b] || []).push({ from: a, how, loc }); }
EV.forEach((e) => { (e.to || []).forEach((t) => link(e.id, t[0], t[1])); (e.from || []).forEach((f) => link(f[0], e.id, f[1])); });
ENTS.forEach((n) => (n.ln || []).forEach((l) => (l[2] === "out" ? link(n.id, l[0], l[1]) : link(l[0], n.id, l[1]))));
/* a battle is tied to a war or an account only when its own record names that war */
const WBY = {}, EBW = {}; WARS.forEach((w) => { WBY[norm(w.n)] = w; }); EV.forEach((e) => { (e.al || []).forEach((x) => { const k = norm(x); if (k.length > 8 && !EBW[k]) EBW[k] = e; }); }); EV.forEach((e) => { if (e.w) EBW[norm(e.w)] = e; });
WARS.forEach((w) => { const e = EBW[norm(w.n)]; if (e) link(e.id, w.id, "The same war, as Wikipedia's list of wars by death toll records it.", 1); });
/* wars tied by hand to the account that tells them (data/warnow.js); WARPART marks those where the account covers only part of the war, or more than it */
const WARPART = {}; (WI.warpart || []).forEach((n) => { WARPART[n] = 1; });
Object.keys(WI.waracc || {}).forEach((name) => { const w = WBY[norm(name)], e = N[WI.waracc[name]]; if (!w || !e) throw new Error("bad war tie " + name); if (!(INN[w.id] || []).some((l) => l.from === e.id)) link(e.id, w.id, WARPART[name] ? "This account covers part of this war, or tells it as part of a longer story." : "The same war, as Wikipedia's list of wars by death toll records it.", 1); });
BT.forEach((b) => { if (!b.d[5]) return; const seen = {}; b.d[5].split("; ").forEach((nm) => { const k = norm(nm), w = WBY[k], e = EBW[k]; if (w && !seen[w.id]) { seen[w.id] = 1; link(w.id, b.id, "Fought as part of this war.", 1); } if (e && !seen[e.id]) { seen[e.id] = 1; link(e.id, b.id, "Fought as part of this.", 1); } }); });
/* a state is tied to a written account only when the account names it as one of its two sides */
const SBY = {}; ST.forEach((s) => { SBY[norm(s.n)] = s; });
EV.forEach((e) => { const seen = {}; [e.a, e.d].forEach((side, k) => side.split(/,|;| and | with | then /).forEach((part) => { const s = SBY[norm(part)]; if (s && !seen[s.id] && s.y[0] <= e.y[1] + 30 && s.y[1] >= e.y[0] - 30) { seen[s.id] = 1; if (k === 0) link(s.id, e.id, s.n + " is the invading side in this account."); else link(e.id, s.id, s.n + " is the side invaded in this account."); } })); });
/* today's countries: tied to the accounts whose routes crossed them, the wars fought on them and the states that held their capitals */
const coIso = {}; CO.forEach((n) => { coIso[n.c.iso] = n; });
EV.forEach((e) => { const hit = {}; e.pts.forEach((w) => { const c = coAt(w.lng, w.lat); if (c) (hit[c.id] = hit[c.id] || []).push(w.name); }); e.cos = Object.keys(hit); e.cos.forEach((id) => { const names = hit[id].filter((x, i, a) => x && a.indexOf(x) === i).slice(0, 4); link(e.id, id, "Its route crossed what is now " + N[id].title + (names.length ? " (" + names.join(", ") + ")." : "."), 1); }); });
WARS.forEach((w) => (w.d.iso || []).forEach((iso) => { const c = coIso[iso]; if (c) link(w.id, c.id, "Fought in part on what is now " + c.title + ".", 1); }));
CO.forEach((n) => (n.c.held || []).forEach((h) => link("s" + h[0], n.id, SNAMES[h[0]] + " held " + (n.c.cap[0] ? n.c.cap[0] + ", now the capital of " + n.title + "," : "the middle of what is now " + n.title) + " " + (h[1] === h[2] ? "in " + fy(h[1]) : "from " + fspan(h[1], Math.min(h[2], 2024))) + ".", 1)));
EV.forEach((e) => { e.inv = (INN[e.id] || []).filter((l) => N[l.from].type === "st" && /invading side/.test(l.how)).map((l) => N[l.from].si); });
Object.keys(D.inv || {}).forEach((id) => { const e = N[id]; if (!e) return; D.inv[id].forEach((nmx) => { const st = SBY[norm(nmx)]; if (st && st.y[0] <= e.y[1] + 30 && st.y[1] >= e.y[0] - 30 && e.inv.indexOf(st.si) < 0) e.inv.push(st.si); }); });
/* Each change of border gets its own words, built from what the border data records: who had the land before and after, how much,
   whether that was most of the loser's land, whether the gainer is new to the map and whether the loser is gone after it. */
const r2 = (v) => { const q = Math.pow(10, Math.max(0, Math.floor(Math.log10(Math.max(1, v))) - 1)); return Math.round(v / q) * q; };
const SIZES = [[2586, "Luxembourg"], [9251, "Cyprus"], [10452, "Lebanon"], [10991, "Jamaica"], [30528, "Belgium"], [41285, "Switzerland"], [70273, "Ireland"], [92212, "Portugal"], [131957, "Greece"], [147181, "Nepal"], [176215, "Uruguay"], [243610, "the United Kingdom"], [301340, "Italy"], [357022, "Germany"], [438317, "Iraq"], [505990, "Spain"], [603550, "Ukraine"], [783562, "Turkey"], [1002450, "Egypt"], [1285216, "Peru"], [1648195, "Iran"], [1964375, "Mexico"], [2724900, "Kazakhstan"], [3287263, "India"], [7692024, "Australia"], [9984670, "Canada"], [17098246, "Russia"]];
const sizeOf = (v) => { let b = null; SIZES.forEach((s) => { const d = Math.abs(Math.log(v / s[0])); if (d < 0.13 && (!b || d < b[0])) b = [d, s[1]]; }); return b ? ", an area about the size of today's " + b[1] + "," : ""; };
const mvShort = (m) => { const f = m[6], g = SNAMES[m[1]], l = SNAMES[m[2]], k = m[7]; if (k === "s") return g + " follows " + l + " (same land, new name or ruling house)"; if (k === "x" || k === "o") return "Probably no real change: " + l + " to " + g; return mvShort0(m) + (k === "l" ? " (a name here is wrong)" : k === "d" ? " (doubtful)" : ""); };
const mvShort0 = (m) => { const f = m[6], g = SNAMES[m[1]], l = SNAMES[m[2]]; return (f & 1) && (f & 2) && (f & 4) ? l + " replaced by " + g : (f & 2) && (f & 4) ? l + " taken over by " + g : f & 2 ? "Last of " + l + " passes to " + g : (f & 1) && (f & 4) ? g + " appears, on most of the land of " + l : f & 1 ? g + " appears, on land of " + l : f & 4 ? "Most of " + l + " passes to " + g : "Part of " + l + " passes to " + g; };
const moveText = (m) => { const g = SNAMES[m[1]], l = SNAMES[m[2]], k = m[7], a = num(r2(m[5])) + " km²";
  if (k === "s") return "In " + fy(m[0]) + " the border data starts a new state, " + g + ", on about " + a + " that " + l + " held the year before. This is the same land under a new name, a new ruling house or a new government; no land was taken from another state.";
  if (k === "o") return "The border data records about " + a + " passing from " + l + " to " + g + " in " + fy(m[0]) + ", but it still draws " + l + " holding that land afterwards: the two outlines overlap, and nothing passed.";
  if (k === "x") return "The border data records about " + a + " passing from " + l + " to " + g + " in " + fy(m[0]) + ". By what is known, no such change happened; the border data's outline or a name is wrong here.";
  return moveText0(m) + (k === "l" ? " One of the two names the border data gives here is wrong; the note on how and why says which." : k === "d" ? " The record of this change is thin or doubtful." : ""); };
const moveText0 = (m) => { const f = m[6], g = SNAMES[m[1]], l = SNAMES[m[2]]; return "In " + fy(m[0]) + ", about " + num(r2(m[5])) + " km²" + sizeOf(m[5]) + " passed from " + l + " to " + g + "." + ((f & 2) && (f & 4) ? " " + g + " took the place of " + l + " on the map." : f & 2 ? " It was the last land " + l + " held; " + l + " is not on the map after this." : f & 4 ? " That was most of the land " + l + " held." : "") + (f & 1 ? " " + g + " is on the map for the first time." : ""); };
const big1 = {}; MV.forEach((m) => { if (m[7] === "x" || m[7] === "o") return; const k = m[2] + ">" + m[1]; if (!big1[k] || m[5] > big1[k][5]) big1[k] = m; });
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
const S = { year: -70000, mode: "all", playing: false, speed: 2, even: false, pol: true, names: true, past: true, mv: true, bt: true, pi: true, ct: true, cl: true, rc0: true, rc1: true, rc2: true, rc3: true, rc4: true, rc5: true, rc6: true, fortu: true, pg: true, war: true, tab: "ev", free: false, bkey: "", tBand: true, tLine: true, tFig: true, tTag: true, tWp: true, tDots: true, tMvIc: true, tMvRing: true, tMvLab: true, tNew: true, tGrow: true, tOut: true, tFront: true, tFall: true, tForm: true, tBan: true, tMk: true, tSc: true, tConn: true, hgt: true, snd: false, lg: {}, lgV: 0 };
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
const SPS = 30;
/* a leg bent around the coast (worked out when the map was built) is re-sampled to the same number of points as a plain curve */
function resamp(pts, n) { const d = [0]; for (let i = 1; i < pts.length; i++) d.push(d[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1])); const L = d[d.length - 1] || 1, out = []; let j = 0; for (let k = 0; k <= n; k++) { const t = (k / n) * L; while (j < d.length - 2 && d[j + 1] < t) j++; const f = (t - d[j]) / ((d[j + 1] - d[j]) || 1), x = pts[j][0] + (pts[j + 1][0] - pts[j][0]) * f; let xx = x; while (xx > 180) xx -= 360; while (xx < -180) xx += 360; out.push([xx, pts[j][1] + (pts[j + 1][1] - pts[j][1]) * f]); } return out; }
function soft(p) { for (let it = 0; it < 2; it++) { const q = [p[0]]; for (let i = 0; i < p.length - 1; i++) { const a = p[i], b = p[i + 1]; q.push([a[0] * 0.75 + b[0] * 0.25, a[1] * 0.75 + b[1] * 0.25], [a[0] * 0.25 + b[0] * 0.75, a[1] * 0.25 + b[1] * 0.75]); } q.push(p[p.length - 1]); p = q; } return p; }
function spline(t) {
  if (t.sp) return t.sp;
  const p = []; let prev = null;
  t.forEach((w) => { let x = w.lng; if (prev != null) { while (x - prev > 180) x -= 360; while (x - prev < -180) x += 360; } prev = x; p.push([x, w.lat]); });
  const segs = [];
  for (let i = 0; i < p.length - 1; i++) {
    if (t.via && t.via[i]) { segs.push(resamp(soft(t.via[i]), SPS)); continue; }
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

/* earlier routes, one feature per stretch between two stops, so each stretch can carry the right figure (a ship where it crosses sea) */
const PAST = FC([].concat.apply([], EV.map((e) => [].concat.apply([], e.tracks.map((t, ti) => spline(t).map((seg, li) => { const ls = cut(seg); return ls.length ? { type: "Feature", properties: { id: e.id, y0: e.y[0], y1: e.y[1], t: e.t, ti, li }, geometry: { type: "MultiLineString", coordinates: ls } } : null; }).filter(Boolean))))));
const DOTS = FC(EV.map((e) => ptF(e.at, { id: e.id, y0: e.y[0], t: e.t })));   // each gets its icon further down, once the icon tables exist

/* An account is tied to a country not only when one of its named stops lies inside it, but also when the drawn route passes through it
   (at least two sampled points of the line fall inside) or when the account's title or sides name the country. */
(function () {
  /* "Guinea" must not be found inside "New Guinea", nor "Ireland" inside "Northern Ireland" */
  const lead = /^(New|Equatorial|South|North|West|East|Western|Northern|Southern|Papua) /, pre = /(New|Equatorial|South|North|West|East|Western|Northern|Southern) $/;
  const named = (txt, x) => { const re = new RegExp("\\b" + x.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "\\b", "g"); let m; while ((m = re.exec(txt))) { if (lead.test(x) || !pre.test(txt.slice(Math.max(0, m.index - 12), m.index))) return true; } return false; };
  EV.forEach((e) => {
    const have = {}; e.cos.forEach((id) => { have[id] = 1; });
    const cnt = {}, leg = {};
    /* an air war's lines join the places struck; they are not paths over the ground, so the countries under them are not tied to it */
    if (!e.air) e.tracks.forEach((t) => { if (t.length < 2) return; spline(t).forEach((seg, i) => { for (let j = 3; j < seg.length - 2; j += 3) { const c = coAt(seg[j][0], seg[j][1]); if (c && !have[c.id]) { cnt[c.id] = (cnt[c.id] || 0) + 1; if (!leg[c.id]) leg[c.id] = [t[i].name, t[i + 1].name]; } } }); });
    Object.keys(cnt).forEach((id) => { if (cnt[id] < 2) return; have[id] = 1; e.cos.push(id); const l = leg[id]; link(e.id, id, "Its route passed through what is now " + N[id].title + (l[0] && l[1] && l[0] !== l[1] ? ", between " + l[0] + " and " + l[1] + "." : "."), 1); });
    (e.co || []).forEach((iso) => { const n = coIso[iso]; if (n && !have[n.id]) { have[n.id] = 1; e.cos.push(n.id); link(e.id, n.id, "The account names " + n.title + " among the places struck or fought over.", 1); } });
    const txt = e.t + " | " + e.a + " | " + e.d;
    CO.forEach((n) => { if (have[n.id]) return; const nm = [n.c.name, n.c.short].filter((x, i, a) => x && x.length > 3 && a.indexOf(x) === i); if (nm.some((x) => named(txt, x))) { have[n.id] = 1; e.cos.push(n.id); link(e.id, n.id, "The account names " + n.title + " in its title or as one of its sides.", 1); } });
  });
  Object.keys(OUT).forEach((k) => OUT[k].sort((a, b) => yr(a.to) - yr(b.to))); Object.keys(INN).forEach((k) => INN[k].sort((a, b) => yr(a.from) - yr(b.from)));
})();

/* ---------- borders ----------
   From 3400 BCE on: the Cliopatria set, one outline per state per stretch of years, so the map can show any single year.
   Before that there are no states; five pictures of the peoples of the time are used instead. */
function unring(s, close) { const out = []; let i = 0, x = 0, y = 0; const rd = () => { let r = 0, sh = 0, b; do { b = s.charCodeAt(i++) - 63; r |= (b & 31) << sh; sh += 5; } while (b >= 32); return r & 1 ? ~(r >> 1) : r >> 1; }; while (i < s.length) { x += rd(); y += rd(); out.push([x / 100, y / 100]); } if (close && out.length) out.push(out[0]); return out; }
function hash(s) { let h = 7; for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) >>> 0; return h; }
let RINGS = {}, nRing = 0;
const ringOf = (i) => { if (!RINGS[i]) { if (nRing > 7000) { RINGS = {}; nRing = 0; } RINGS[i] = unring(B.rings[i], true); nRing++; } return RINGS[i]; };
/* Small outposts (round fifty-nine). The border data marks a place a state held away from its main territory (a fort, trading post,
   mission, town or small island) with a small hexagon of about 800 km², 4,465 of them in all, most for the British, Spanish, American,
   French and Byzantine states. Drawn as outlined patches they showed as rows of little diamonds with dark edges (the user asked what the
   jagged marks across the United States were). They are drawn instead as small round marks in the state's colour, with a box that says
   what they are; the main territory is drawn as before. A part counts as an outpost when its outline has at most 8 points and covers
   under 1,000 km². */
const TINY = {};
function tinyPart(p) {
  const k = p[0]; if (TINY[k] !== undefined) return TINY[k];
  if (p.length > 1) return (TINY[k] = null); const r = ringOf(k); if (r.length > 9) return (TINY[k] = null);
  const ra = ringArea(r), lat = ra.c[1], km2 = ra.a * 111 * 111 * Math.cos(lat * RAD);
  return (TINY[k] = km2 < 1000 ? ra.c : null);
}
function recFeat(i) {
  const r = RC[i], name = SNAMES[r[0]], mem = SMETA[r[0]][0], main = r[6].filter((p) => !tinyPart(p));
  return { type: "Feature", id: i + 1, properties: { n: name, s: mem, c: hash(mem || name) % 8, si: r[0] }, geometry: { type: "MultiPolygon", coordinates: (main.length ? main : r[6]).map((p) => p.map(ringOf)) } };
}
function recOut(i) { const r = RC[i], name = SNAMES[r[0]], mem = SMETA[r[0]][0], out = []; if (!r[6].some((p) => !tinyPart(p))) return out; r[6].forEach((p) => { const c = tinyPart(p); if (c) out.push(ptF(c, { n: name, c: hash(mem || name) % 8, si: r[0], y0: r[1], y1: r[2] })); }); return out; }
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
const POL = { ok: false, ids: {} };
/* ---------- a conquest filled in a little at a time ----------
   The border data gives each state's outline at a series of dates, so a conquest shows up as one jump from the old outline to the new.
   Where a change of border was a conquest (its kind is a conquest or a siege, or the account that explains it is a conquest or war),
   the land gained is worked out (new outline minus old, with polygon-clipping) and filled in in six steps over the years before the
   new outline, spreading out from the conqueror's old border: from the start of the account when one explains it, or from the start of
   the old outline, and at most 25 years. The steps are drawn over the old outlines in the conqueror's colour; when the new outline
   arrives it takes over. The steps are a picture of the advance, not a record of it: the border data has no dates between its own. */
const NST = 6, GS = {}, GC = {}, GQ = []; let GBUSY = false;
const GROWK = { swords: 1, tower: 1 };
const colOf = (si) => hash(SMETA[si][0] || SNAMES[si]) % 8;
function recAt(si, y) { const rs = ST[si].recs; for (let k = 0; k < rs.length; k++) { const r = RC[rs[k]]; if (r[1] <= y && r[2] >= y) return rs[k]; } return null; }
function growSpan(i) {
  /* while an account is being watched, each change chosen by hand as part of it (data/evmv.js) spreads in steps from its route */
  const m = MV[i], y0 = m[0], wev = mvIn(i, A.ev) ? A.ev : null, key = wev ? i + "@" + wev.id : i;
  if (GS[key] !== undefined) return GS[key];
  if (!mvReal(m)) return (GS[key] = null);
  let ok = !!wev || !!GROWK[mvCat(i)], acc = wev;
  if (!acc) acc = mvAcc(i);
  if (!ok && !mvHand(i) && acc && /^(conquest|war|colony|occupation|raid)$/.test(KKEY[acc.id] || "conquest")) ok = true;
  if (!ok || y0 <= STATES_FROM + 1) return (GS[key] = null);
  const nr = recAt(m[1], y0), or = recAt(m[1], y0 - 1); if (nr == null || nr === or) return (GS[key] = null);
  const prev = or != null ? RC[or][1] : y0 - 12;
  let t0 = Math.max(prev, y0 - 25); if (acc && acc.y[0] < y0 && acc.y[0] > t0) t0 = acc.y[0];
  /* the stop on the account's route nearest the land taken: the land starts filling from there, when the route reaches it */
  let rp = null;
  if (acc && acc.tracks) { let bd = 1e9; acc.tracks.forEach((t) => t.forEach((p) => { const dx = (p.lng - m[3]) * Math.cos(m[4] * RAD), dy = p.lat - m[4], d2 = dx * dx + dy * dy; if (d2 < bd) { bd = d2; rp = p; } })); if (bd > 100) rp = null; }
  if (rp && rp.y < y0 && rp.y >= prev) t0 = Math.max(t0, Math.min(rp.y, y0 - 1));
  if (y0 - t0 < 1) return (GS[key] = null);
  /* round seventy-five: a state with no outline the year before (a new name, such as Muscovy becoming the Tsardom of Russia in 1547)
     has no frontier to spread from, so it appears in one step, unless a watched account's route passes its land */
  if (or == null && !rp) return (GS[key] = null);
  return (GS[key] = { t0, y0, g: m[1] + ":" + y0 + (wev ? ":" + wev.id : ""), nr, or, si: m[1], acc, rp: rp ? [rp.lng, rp.lat] : null });
}
const ringsOf = (ri) => RC[ri][6].map((pg) => pg.map(ringOf));
function nVerts(mp) { let n = 0; mp.forEach((pg) => pg.forEach((r) => { n += r.length; })); return n; }
/* the work itself, written so it can run on a background thread: given the new and old outlines, the gain in six growing steps */
function growCore(d, PC) {
  const nw = d.nw, od = d.od, nv = (mp) => { let n = 0; mp.forEach((pg) => pg.forEach((r) => { n += r.length; })); return n; };
  if (nv(nw) + (od ? nv(od) : 0) > 400000) return [];
  const diff = od ? PC.difference(nw, od) : nw; if (!diff.length) return [];
  let cx = 0, cy = 0, n = 0; diff.forEach((pg) => pg[0].forEach((c) => { cx += c[0]; cy += c[1]; n++; })); cx /= n; cy /= n;
  const ref = d.rp || [cx, cy], cs = Math.max(0.15, Math.cos(ref[1] * Math.PI / 180)), dist = (a, b) => Math.hypot((a[0] - b[0]) * cs, a[1] - b[1]);
  /* round fifty-nine: the land is filled in from the old frontier, as a front moving inland, not as circles from one point (the user
     found circles spreading across Russia unrealistic). The frontier is the stretch of the old outline that the new land touches: the
     points of the land gained that lie on the old outline. Each step is the land within a growing distance of that frontier. Where an
     account's route passes the land (chosen by hand), the part of the frontier nearest the route moves first. */
  let F = [];
  if (od) {
    const key = (c) => Math.round(c[0] * 1e4) + "," + Math.round(c[1] * 1e4), on = new Set();
    od.forEach((pg) => pg.forEach((r) => r.forEach((c) => on.add(key(c)))));
    diff.forEach((pg) => pg.forEach((r) => r.forEach((c) => { if (on.has(key(c))) F.push(c); })));
  }
  if (F.length > 48) { const st = F.length / 48, G = []; for (let i = 0; i < 48; i++) G.push(F[Math.floor(i * st)]); F = G; }
  if (!F.length) {   /* nothing shared with the old outline (land overseas, or a new state): from the point nearest the route or the middle */
    let o = [cx, cy]; if (od && d.rp) { let bd = 1e18; od.forEach((pg) => pg[0].forEach((c) => { const q = dist(c, ref); if (q < bd) { bd = q; o = c; } })); } else if (d.rp || d.acc) o = d.rp || d.acc;
    F = [o];
  }
  const dr = F.map((f) => (d.rp ? dist(f, ref) : 0)), dmin = Math.min.apply(null, dr), lag = F.map((f, j) => (dr[j] - dmin) * 0.6);
  let md = 0; diff.forEach((pg) => pg[0].forEach((c) => { let b = 1e9; F.forEach((f, j) => { b = Math.min(b, dist(c, f) + lag[j]); }); md = Math.max(md, b); }));
  if (md > 120 || !(md > 0)) return [];
  const out = [];
  for (let k = 1; k < 6; k++) {
    const R = md * k / 6 * 1.02, discs = [];
    F.forEach((f, j) => { const r = R - lag[j]; if (r <= 0) return; const circ = []; for (let a = 0; a < 20; a++) { const t = a / 20 * 2 * Math.PI; circ.push([f[0] + r * Math.cos(t) / cs, f[1] + r * Math.sin(t)]); } circ.push(circ[0]); discs.push([circ]); });
    if (!discs.length) { out.push([]); continue; }
    const reach = discs.length > 1 ? PC.union.apply(null, discs) : [discs[0]];
    out.push(PC.intersection(diff, reach));
  }
  return out;
}
/* the work goes to a background thread so the map never waits for it; if a thread cannot be started it is done here, one at a time */
const GW = (() => { try { const lib = document.getElementById("pclib"); if (!lib || !window.Worker) return null;
  const src = lib.textContent + "\nvar PC = self.polygonClipping;\n" + growCore.toString() + "\nonmessage = function (ev) { var d = ev.data, st; try { st = growCore(d, PC); } catch (e) { st = []; } postMessage({ g: d.g, st: st }); };";
  const w = new Worker(URL.createObjectURL(new Blob([src], { type: "text/javascript" })));
  w.onmessage = (ev) => { GC[ev.data.g] = ev.data.st; GBUSY = false; if (GQ.length) growPump(); else grow(S.year, true); };
  w.onerror = () => { GBUSY = false; }; return w; } catch (er) { return null; } })();
function growJob(sp) { return { g: sp.g, rp: sp.rp, nw: ringsOf(sp.nr), od: sp.or != null ? ringsOf(sp.or) : null, acc: sp.acc && sp.acc.tracks && sp.acc.tracks[0][0] ? [sp.acc.tracks[0][0].lng, sp.acc.tracks[0][0].lat] : null }; }
function growPump() {
  if (GBUSY || !GQ.length) return; GBUSY = true;
  const y = S.year; GQ.sort((a, b) => Math.abs(a.y0 - y) - Math.abs(b.y0 - y));
  const sp = GQ.shift(); if (!sp || GC[sp.g]) { GBUSY = false; return growPump(); }
  if (GW) { GW.postMessage(growJob(sp)); return; }
  setTimeout(() => { try { GC[sp.g] = window.polygonClipping ? growCore(growJob(sp), window.polygonClipping) : []; } catch (er) { GC[sp.g] = []; } GBUSY = false; if (GQ.length) growPump(); else grow(S.year, true); }, 30);
}
function grow(y, force) {
  if (!ready || !map.getSource("wi-grow")) return;
  if (!S.pol || y < STATES_FROM) { put("wi-grow", []); return; }
  const yi = Math.floor(y), a = mvLo(yi + 1), b = mvLo(yi + 27), feats = [], seen = {}, sig = [];
  for (let i = GQ.length - 1; i >= 0; i--) if (GQ[i].y0 <= yi || GQ[i].y0 > yi + 27) GQ.splice(i, 1);
  for (let i = a; i < b; i++) {
    const sp = growSpan(i); if (!sp || seen[sp.g]) continue; seen[sp.g] = 1;
    if (!GC[sp.g]) { if (!GQ.some((q) => q.g === sp.g)) GQ.push(sp); continue; }
    if (y < sp.t0 || yi >= sp.y0) continue;
    const st = GC[sp.g]; if (!st.length) continue;
    const k = clamp(Math.floor((y - sp.t0) / (sp.y0 - sp.t0) * NST), 0, NST - 2), geo = st[k]; if (!geo || !geo.length) continue;
    feats.push({ type: "Feature", properties: { c: colOf(sp.si), si: sp.si, i }, geometry: { type: "MultiPolygon", coordinates: geo } }); sig.push(sp.g + "/" + k);
  }
  put("wi-grow", feats, sig.join(",") + (force ? "" : "")); growPump();
}
function recsAt(y) { const out = []; for (let i = 0; i < RC.length; i++) { const r = RC[i]; if (r[1] > y) break; if (r[2] >= y) out.push(i); } return out; }
function borders(y) {
  if (y < STATES_FROM) { let k = 0; for (let i = 0; i < SN.length; i++) if (SN[i][0] <= y) k = i; const key = "e" + k; if (key === S.bkey) return; S.bkey = key; POL.ok = false; POL.ids = {}; const sn = snap(k); map.getSource("wi-pol").setData(sn.polys); map.getSource("wi-pollab").setData(sn.labs); return; }
  const ids = recsAt(Math.min(y, 2024)), key = ids.join(","); if (key === S.bkey) return; S.bkey = key;
  /* when a few outlines change from one year to the next, only those are sent (added or removed by id); the whole set is sent only after a jump */
  const so = map.getSource("wi-pol"), nowIds = {}; ids.forEach((i) => { nowIds[i] = 1; });
  const add = ids.filter((i) => !POL.ids[i]), rem = Object.keys(POL.ids).filter((i) => !nowIds[i]).map((i) => +i + 1);
  if (POL.ok && so.updateData && add.length + rem.length < ids.length * 0.6) { if (add.length || rem.length) so.updateData({ remove: rem, add: add.map(recFeat) }); }
  else so.setData(FC(ids.map(recFeat)));
  POL.ok = true; POL.ids = nowIds;
  map.getSource("wi-pollab").setData(FC(ids.map((i) => ptF([RC[i][3], RC[i][4]], { n: SNAMES[RC[i][0]], k: RC[i][5], si: RC[i][0] }))));
  if (map.getSource("wi-out")) { const os = []; ids.forEach((i) => { os.push.apply(os, recOut(i)); }); map.getSource("wi-out").setData(FC(os)); }
  /* the invasion being followed: every outline its invading state has had since the invasion began is kept on the map as a dashed line with its year, so the advance can be read step by step */
  const fe = A.ev || S.focus, fr = [], fl = [];
  if (fe && fe.inv && fe.inv.length && y >= fe.y[0] - 1) fe.inv.forEach((si) => { const rs = ST[si].recs.filter((i) => RC[i][1] >= fe.y[0] - 1 && RC[i][1] <= Math.min(y, fe.y[1] + 1)); rs.forEach((i, k) => { const f = recFeat(i); f.properties.age = rs.length > 1 ? 1 - k / (rs.length - 1) : 0; fr.push(f); const ring = ringOf(RC[i][6][0][0]); let top = ring[0]; ring.forEach((c) => { if (c[1] > top[1]) top = c; }); fl.push(ptF(top, { t: fy(RC[i][1]) })); }); });
  put("wi-front", fr); put("wi-frontlab", fl);
  /* an outline that has just changed is traced in a bright line that fades over the next few years, so the eye is led to where the border moved */
  const w = mvWin(y); map.getSource("wi-new").setData(FC(ids.filter((i) => RC[i][1] > STATES_FROM + 1 && y - RC[i][1] <= w).map((i) => { const f = recFeat(i); f.properties.age = (y - RC[i][1]) / w; return f; })));
}
/* the reason for a border change, in short: the opening of the note written for it (data/moves*.js). The full note is in the box that
   opens on a click. Changes with no written note have no short reason here; their box says what the map could match automatically. */
const MVS = {};
function mvHand(i) { const m = MV[i]; return (WI.mvwhy && WI.mvwhy[m.k]) || ""; }
/* the border changes each account covers, chosen by hand (data/evmv.js): the only ties between an account and a change of border. Nothing
   is tied by a state's name or by distance any more (round fifty-eight), since those guesses tied changes on one frontier to an account
   about another. */
const EVMV = {}, MVEV = {};
Object.keys(WI.evmv || {}).forEach((id) => { const set = new Set(WI.evmv[id]); EVMV[id] = set; set.forEach((k) => { (MVEV[k] = MVEV[k] || []).push(id); }); });
const mvKey = (i) => MV[i].k;
const mvIn = (i, e) => !!(e && EVMV[e.id] && EVMV[e.id].has(mvKey(i)));
const EVIDX = {};
function evMvIdx(e) { if (EVIDX[e.id]) return EVIDX[e.id]; const set = EVMV[e.id], out = []; if (set) for (let i = 0; i < MV.length; i++) if (MV[i][0] >= e.y[0] - 3 && MV[i][0] <= e.y[1] + 4 && set.has(mvKey(i))) out.push(i); return (EVIDX[e.id] = out); }
const mvAcc = (i) => { const ids = MVEV[mvKey(i)] || []; for (const id of ids) if (N[id]) return N[id]; return null; };
function mvBrief(i, max) {
  const k = i + ":" + (max || 170); if (MVS[k] != null) return MVS[k];
  const t = mvHand(i); if (!t) return (MVS[k] = "");
  const parts = (t.match(/[^.!?]+[.!?]+(?=\s+[A-Z\u00C0-\u024F\u201C"]|\s*$)\s*/g) || [t]).map((x) => x.trim()), lim = max || 170; let out = parts[0];
  for (let j = 1; j < parts.length && out.length < 70 && (out + " " + parts[j]).length <= lim; j++) out += " " + parts[j];
  if (out.length > lim) out = out.slice(0, lim).replace(/\s+\S*$/, "") + "\u2026";
  return (MVS[k] = out);
}
/* land that changed hands: a ring where it happened, kept on screen for a while after */
function mvLo(y) { let a = 0, b = MV.length; while (a < b) { const m = (a + b) >> 1; if (MV[m][0] < y) a = m + 1; else b = m; } return a; }
const mvWin = (y) => (y < -500 ? 60 : y < 1400 ? 25 : y < 1800 ? 10 : 5);
function moves(y) {
  const from = mvLo(y - mvWin(y)), to = mvLo(y + 1), f = [];
  for (let i = from; i < to; i++) { const m = MV[i]; if (!mvReal(m) && !S.mvOdd) continue; if (S.lg["m:" + mvCat(i)]) continue; f.push(ptF([m[3], m[4]], { i, g: m[1], l: m[2], r: Math.sqrt(m[5]) / 1000 * 9, age: (y - m[0]) / mvWin(y), t: fy(m[0]) + ": " + mvShort(m), w: mvBrief(i), ic: "wi-f-" + catFig(mvCat(i), m[0]) + "-s" })); }
  put("wi-mv", f, from + ":" + to + ":" + Math.floor(y / Math.max(1, mvWin(y) / 5)) + ":" + (S.mvOdd ? 1 : 0) + ":" + S.lgV); return [from, to];
}

/* ---------- layout helpers ---------- */
const wide = () => innerWidth > 900;
function pad() {
  const k = $("#key"), d = $("#dock");
  return { left: wide() && !k.classList.contains("min") ? k.getBoundingClientRect().right + 16 : 16,
           right: wide() ? (document.body.classList.contains("det-open") ? $("#det").offsetWidth + 24 : 324) : 16,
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
function wholeWorld(lng) { map.flyTo({ center: [proj === "mercator" ? 0 : lng == null ? 15 : lng, proj === "mercator" ? 18 : 22], zoom: startZoom(), pitch: 0, bearing: 0, padding: pad(), duration: 1200 }); }
function setProj(p) { if (proj === p) return; proj = p; try { map.setProjection({ type: p }); } catch (e) {} freeFlat(); buildTr(); }
/* bring a set of points into view; a set wider than one face of the globe is followed instead */
/* the view that holds a set of points, or null when they span more than one face of the globe. minSpan is the least width in degrees
   the view may show, so a single place or a short hop is not blown up to fill the screen. */
/* the open part of the map for framing: clear of the side boxes, of the note at the top and of the timeline at its real height. Where
   the note and the timeline leave almost nothing between them (a small window), the note's share is given up. */
function camPad() {
  const pd = pad(), tl = $("#tl"); pd.bottom = wide() ? (tl.classList.contains("min") ? 70 : tl.offsetHeight + 28) : pd.bottom;
  if (innerHeight - pd.top - pd.bottom < 240) pd.top = Math.max(24, Math.min(pd.top, innerHeight - pd.bottom - 240));
  if (innerHeight - pd.top - pd.bottom < 160) pd.bottom = Math.max(24, innerHeight - pd.top - 160);
  return pd;
}
const ZCAP = /HeadlessChrome/.test(navigator.userAgent) ? 5.5 : 6.6;   /* the test browser runs out of memory past about zoom 6 */
function fitOf(pts, zmax, minSpan) {
  let w = 999, e = -999, s = 90, n = -90, prev = null;
  pts.forEach((p) => { let x = p[0]; if (prev != null) { while (x - prev > 180) x -= 360; while (x - prev < -180) x += 360; } prev = x; w = Math.min(w, x); e = Math.max(e, x); s = Math.min(s, p[1]); n = Math.max(n, p[1]); });
  if (e - w > 130) return null;
  const pd = camPad(), W = Math.max(160, innerWidth - pd.left - pd.right), H2 = Math.max(160, innerHeight - pd.top - pd.bottom);
  const my = (la) => (1 - Math.log(Math.tan(Math.PI / 4 + clamp(la, -84, 84) * RAD / 2)) / Math.PI) / 2;
  const ms = minSpan || 3, sx = Math.max(ms, (e - w) * 1.3), sy = Math.max(ms === 3 ? 0.012 : ms / 360, (my(s) - my(n)) * 1.35);
  const z = clamp(Math.min(Math.log2(W * 360 / (sx * 512)), Math.log2(H2 / (sy * 512))), proj === "globe" ? 1.2 : 0.6, zmax || 5.4);
  const yc = (my(s) + my(n)) / 2, latc = (2 * Math.atan(Math.exp(Math.PI * (1 - 2 * yc))) - Math.PI / 2) / RAD;
  let lc = (w + e) / 2; while (lc > 180) lc -= 360; while (lc < -180) lc += 360;
  return { center: [lc, latc], zoom: z, padding: pd };
}
function frameOn(pts, dur, zmax, minSpan) {
  const f = fitOf(pts, zmax, minSpan); if (!f) return false;
  map.flyTo({ center: f.center, zoom: f.zoom, padding: f.padding, duration: dur || 1500 });
  return true;
}
/* Round one hundred and ten: while an account is watched the view follows it leg by leg. At each stop reached, the map moves and zooms
   to hold the stop just left, the stop now reached and the one it is heading for, so a string of nearby battles is seen close in and a
   crossing of an ocean from far out; when the account is finished it draws back to show the whole of it. Nothing moves once the reader
   has dragged or zoomed the map by hand, and a view already close to the right one is left alone so the map does not twitch. */
function camLeg(e, ti, i, done) {
  if (S.free || !e) return; const t = e.tracks[ti] || e.tracks[0]; let pts;
  if (done) pts = e.pts.map((w) => [w.lng, w.lat]);
  else { pts = []; for (let k = Math.max(0, i - 1); k <= Math.min(t.length - 1, i + 1); k++) pts.push([t[k].lng, t[k].lat]); }
  let f = fitOf(pts, done ? 5.4 : ZCAP, done ? 3 : 8);
  if (!f && !done) { const j = Math.min(t.length - 1, i + 1); f = fitOf([[t[i].lng, t[i].lat], [t[j].lng, t[j].lat]], ZCAP, 8) || { center: [t[i].lng, t[i].lat], zoom: Math.max(startZoom(), 2.2), padding: camPad() }; }
  if (!f) return;
  try { const pd = f.padding, cx = pd.left + (innerWidth - pd.left - pd.right) / 2, cy = pd.top + (innerHeight - pd.top - pd.bottom) / 2, at = map.project(f.center), off = Math.hypot(at.x - cx, at.y - cy), lim = 0.16 * Math.min(innerWidth - pd.left - pd.right, innerHeight - pd.top - pd.bottom);
    if (Math.abs(map.getZoom() - f.zoom) < 0.3 && off < lim && !map.isMoving()) return; } catch (err) {}
  map.easeTo({ center: f.center, zoom: f.zoom, padding: f.padding, duration: done ? 1600 : 1400 });
}

/* ---------- the map ---------- */
/* Speed. Every setData and setFilter makes the map rebuild that layer off to the side and then re-place every label, so they are only sent
   when something is different, and the moving routes are redrawn about fifteen times a second instead of on every frame. */
const SIG = {}, FSIG = {};
function put(src, feats, sig) { if (sig == null) sig = feats.length ? null : ""; if (sig != null && SIG[src] === sig) return; SIG[src] = sig; const so = map.getSource(src); if (so) so.setData(FC(feats)); }
function filt(layer, f) { const k = JSON.stringify(f); if (FSIG[layer] === k) return; FSIG[layer] = k; map.setFilter(layer, f); if (layer === "wi-dots" && map.getLayer("wi-dots-ic")) map.setFilter("wi-dots-ic", f); if (layer === "wi-past" && map.getLayer("wi-past-fig")) map.setFilter("wi-past-fig", f); }
const ROUTE_MS = 66, TAG_MS = 240, ICLAYERS = ["wi-mv-ic", "wi-head-ic", "wi-sc", "wi-sc2", "wi-mk", "wi-mk2", "wi-fm", "wi-fm0", "wi-dots-ic"];
/* round sixty-three: every icon grows as the map is zoomed in and shrinks as it is zoomed out, down to a floor that stays readable.
   zs(base) gives the size at each zoom; with prop, the size is also multiplied by that property of the feature. */
const ZST = [[0.5, 0.66], [3, 0.84], [5, 1], [7, 1.3], [9, 1.7], [11, 2.1]];
const zs = (base, prop) => { const a = ["interpolate", ["linear"], ["zoom"]]; ZST.forEach((z) => { a.push(z[0], prop ? ["*", Math.round(base * z[1] * 1000) / 1000, ["get", prop]] : Math.round(base * z[1] * 1000) / 1000); }); return a; };
/* words above a scene sit just over its top edge at every zoom: the scene is 80 px tall and drawn 34 px above its place, both scaled */
const scOff = (base, fs) => { const a = ["interpolate", ["linear"], ["zoom"]]; ZST.forEach((z) => { a.push(z[0], ["literal", [0, -Math.round(((114 * base * z[1] + 5) / fs) * 10) / 10]]); }); return a; };
/* round sixty-four: labels may sit on any side of their point, just clear of its icon, and are left out where no side is free, so
   text never lies on other text. rad(half, fs, prop) is the gap from the point in ems: half the icon's width at each zoom plus 3 px. */
const ANY = ["top", "bottom", "right", "left", "top-right", "top-left", "bottom-right", "bottom-left"], BELOW = ["top", "top-right", "top-left", "right", "left"];
const rad = (half, fs, prop) => { const a = ["interpolate", ["linear"], ["zoom"]]; ZST.forEach((z) => { const k = Math.round((half * z[1] / fs) * 1000) / 1000, c = Math.round((3 / fs) * 1000) / 1000; a.push(z[0], prop ? ["+", ["*", k, ["get", prop]], c] : Math.round((k + c) * 1000) / 1000); }); return a; };
const MVIC_OP = ["-", 1, ["*", 0.45, ["get", "age"]]], MVLAB_OP = ["-", 1, ["*", 0.35, ["get", "age"]]], MVRING_OP = ["-", 1, ["*", 0.75, ["get", "age"]]], NEW_OP = ["-", 0.95, ["*", 0.85, ["get", "age"]]];
const polLabOp = (mult) => { const o = (k) => ["case", [">", ["get", "k"], k], mult, 0]; return ["interpolate", ["linear"], ["zoom"], 0.6, o(9), 2.4, o(3.5), 4, o(1.2), 5.5, mult]; };
/* the order of the map's own layers, bottom to top (round sixty-four). Labels are placed from the top down, so a layer higher up wins a
   place first: the moving title and the place names of a watched route first, then the icons of border changes, route stops and pins
   (labels below them keep clear of them), then the other labels; city names and scene captions last. The groups of figures at the
   front of movements sit under every other entry and every word, so nothing is hidden when they pass over it. */
const MY = ["wi-pol-fill", "wi-pol-line", "wi-out", "wi-fall", "wi-fall-line", "wi-grow", "wi-grow-hatch", "wi-grow-halo", "wi-grow-line", "wi-band", "wi-band-edge", "wi-band-rim", "wi-past", "wi-conn", "wi-co", "wi-mv", "wi-cl", "wi-rec", "wi-pi", "wi-bt", "wi-bt-ic", "wi-pg", "wi-cur-halo", "wi-cur", "wi-new", "wi-front", "wi-head", "wi-fm0", "wi-fm", "wi-dots", "wi-wp", "wi-conn-pt", "wi-ct-new", "wi-ct0", "wi-sc", "wi-sc2", "wi-pol-lab", "wi-front-lab", "wi-bt-lab", "wi-pg-lab", "wi-mv-lab0", "wi-mv-lab", "wi-mk-lab", "wi-fall-pt", "wi-head-ic", "wi-mv-ic", "wi-dots-ic", "wi-war", "wi-sel", "wi-mk", "wi-mk2", "wi-wp-lab", "wi-tag", "wi-conn-lab"];
const BM = CulpritsBasemaps.create("map", { plate: "https://welcometoyourgalaxy.github.io/maps/who-invaded-whom-src/plate.webp?v=3",
  initial: "atlas", projection: "globe", center: [25, 18], zoom: 1.3, noModern: true,
  onApply: (k) => {
    C = PAL[k] || PAL.night; curBase = k; POL.ok = false; S.bkey = "";
    const rs = document.documentElement.style;
    rs.setProperty("--accent", C.ui[0]); rs.setProperty("--accent-hi", C.ui[1]); rs.setProperty("--bg", C.ui[2]); rs.setProperty("--card", C.card); rs.setProperty("--line", C.edge);
    rs.setProperty("--rt", C.rt); rs.setProperty("--rtp", C.rtp); rs.setProperty("--halo", C.halo);
    if (ready) { paint(); MY.forEach((id) => { if (map.getLayer(id)) map.moveLayer(id); }); if (!S.hgt) setTimeout(vis, 60); }
  },
  onReady: () => init(),
});
map = window.wiMap = BM.maplibre;
map.addControl(new maplibregl.NavigationControl({ showCompass: false }), "bottom-right");

/* ---------- icons ----------
   Each icon is a figure: a soldier, a horseman, a ship of the period, a migrant, a raider, two men shaking hands. The figures are
   from game-icons.net (CC BY 3.0, data/figures.js). Round badges ride at the head of a route and mark where an account took place:
   they say what kind of movement the line is. Square badges mark a change of border and say what kind of change it was. The soldier
   and the ship change with the period. The kind of a border change is sorted automatically from the wording of the note written for
   it (mvCat below); the popup says so. */
const FIG = D.FIG || {};
/* two figures drawn as one: a cloaked herder with an animal, for farmers and herders on the move. Each part: figure, x, y, scale. */
FIG.herders = { a: "lorc", c: [["robe", -30, 30, 0.85], ["sheep", 240, 270, 0.52]] };
/* round ninety-five: a foot soldier with a rifle, for 1900 to 1940 (game-icons has no rifleman; walking-scout, used before, is a walking robot). */
FIG.rifleman = { a: "delapouite", c: [["walk", -30, 20, 0.95], ["musket", 150, 60, 0.66]] };
/* round ninety-six: a sentry standing with his rifle grounded, for Occupation (static-guard, used before, is an abstract hooded shape).
   A fifth number in a part turns it by that many degrees about its middle. */
FIG.sentry = { a: "delapouite", c: [["person", -30, -5, 1.02], ["musket", 190, 12, 0.84, -45]] };
FIG.cattle = { a: "lorc", c: [["robe", -30, 30, 0.85], ["cow", 232, 262, 0.54]] };
const SOLD = (y) => (y < -1800 ? "bowman" : y < -1000 ? "chariot" : y < 500 ? "spartan" : y < 1500 ? "swordman" : y < 1900 ? "pikeman" : "flamethrower-soldier");
const SHIP = (y) => (y < -1500 ? "wood-canoe" : y < 500 ? "trireme" : y < 1450 ? "galley" : y < 1860 ? "galleon" : "iron-hulled-warship");
const ROUTE_IC = [["bowman", "Invasion on land before about 1800 BCE, armies of archers and spearmen"], ["chariot", "Invasion on land, about 1800 to 1000 BCE, the age of chariots; steppe herders with horse and wagon"], ["spartan", "Invasion on land, about 1000 BCE to 500 CE"], ["swordman", "Invasion on land, 500 to 1500"], ["pikeman", "Invasion on land, 1500 to 1900"], ["flamethrower-soldier", "Invasion on land, after 1900"],
  ["cavalry", "Invasion by steppe horsemen"], ["mounted-knight", "Crusade, or conquest by armoured knights"], ["conqueror", "Conquest across the ocean: conquistadors and other adventurers"], ["old-wagon", "Settlers moving onto other peoples' land"],
  ["wood-canoe", "By sea in dugout or plank boats, before about 1500 BCE"], ["trireme", "By sea, about 1500 BCE to 500 CE"], ["galley", "By sea, 500 to 1450"], ["drakkar", "By sea: Viking ships"], ["galleon", "By sea, 1450 to 1860"], ["iron-hulled-warship", "By sea after 1860, or a show of naval force"], ["canoe", "Voyage by canoe"],
  ["caveman", "Early humans spreading on foot, before farming"], ["herders", "Farmers and herders moving with their flocks"], ["cattle", "Farmers and cattle herders moving into new land"], ["camel", "Armies riding out of the desert on camels"], ["cloaked-figure-on-horseback", "Horsemen of North Africa and the Sahara"], ["robber", "Raid for plunder"], ["prisoner", "Forced trade in people"], ["barricade", "Revolt or war of independence"], ["public-speaker", "End of colonial rule"],
  ["guards", "Civil war"], ["falling", "Collapse of a state"], ["split-body", "Partition"], ["spy", "Covert intervention"], ["sentry", "Occupation"], ["plague-doctor-profile", "Epidemic"], ["plane-pilot", "Attack from the air"], ["shaking-hands", "Settlement made by treaty"], ["pay-money", "Sale"]];
const MOVE_IC = [["swords", "Conquest in war (the soldier changes with the period: hoplite, swordsman, pikeman, modern soldier)"], ["tower", "A city or fortress taken by siege or storm"], ["flame", "A raid, drawn in the border data as held land"], ["bchain", "Revolt or breakaway"], ["flag", "Independence from an empire, proclaimed"], ["scroll", "Treaty or cession"], ["coin", "Sale or purchase"], ["rings", "Inheritance or marriage: a crown passed on"], ["crown", "Coup, murder or usurpation"], ["column", "Break-up or division of a state"], ["merge", "Union of states"], ["uturn", "Withdrawal"], ["shield", "Submission, tribute or protection"], ["tent", "Migration or settlement"], ["tag", "Change of name only"], ["dash", "A choice of drawing in the border data, not an event"], ["star", "A new state or ruler appears; no reason written yet"], ["sunset", "A state's last land; no reason written yet"], ["swap", "One state takes another's place; no reason written yet"], ["disc", "Another kind of change: see the note"], ["dot", "Land changes hands; no reason written yet"]];
const CATFIG = { tower: "siege-tower", flame: "robber", bchain: "barricade", flag: "public-speaker", scroll: "shaking-hands", coin: "pay-money", rings: "coronation", crown: "backstab", column: "split-body", merge: "dark-squad", uturn: "walk", shield: "kneeling", tent: "herders", tag: "scroll-quill", dash: "teacher", star: "throne-king", sunset: "falling", swap: "conqueror", disc: "character", dot: "person" };
const MVLAB = {}; MOVE_IC.forEach((r) => { MVLAB[r[0]] = r[1]; });
const catFig = (k, y) => (k === "swords" ? SOLD(y) : CATFIG[k] || "person");
const ICON = {}, ICLAB = {}, FIGP = {};
ROUTE_IC.forEach((r) => { ICLAB["wi-f-" + r[0] + "-r"] = r[1]; });
function figPaths(n) {
  if (FIGP[n]) return FIGP[n]; const f = FIG[n] || {};
  if (f.c) { const p = new Path2D(); f.c.forEach((c) => figPaths(c[0]).forEach((q) => p.addPath(q, new DOMMatrix().translate(c[1], c[2]).scale(c[3]).translate(256, 256).rotate(0, 0, c[4] || 0).translate(-256, -256)))); return (FIGP[n] = [p]); }
  return (FIGP[n] = (f.d || []).map((d) => new Path2D(d)));
}
function badge(fig, sq) {
  const id = "wi-f-" + fig + (sq ? "-s" : "-r"); if (ICON[id]) return id;
  const S2 = 80, c = document.createElement("canvas"); c.width = c.height = S2; const g = c.getContext("2d"); g.scale(2, 2);
  g.beginPath(); if (sq) { const r = 6, a = 2, b = 38; g.moveTo(a + r, a); g.arcTo(b, a, b, b, r); g.arcTo(b, b, a, b, r); g.arcTo(a, b, a, a, r); g.arcTo(a, a, b, a, r); g.closePath(); } else g.arc(20, 20, 18, 0, 6.2832);
  g.fillStyle = C.halo; g.globalAlpha = 0.94; g.fill(); g.globalAlpha = 1; g.lineWidth = 1.6; g.strokeStyle = C.rt; g.stroke();
  const k = sq ? 27 / 512 : 25 / 512, o = (40 - 512 * k) / 2; g.save(); g.translate(o, o); g.scale(k, k); g.fillStyle = C.rt; figPaths(fig).forEach((pth) => g.fill(pth)); g.restore();
  ICON[id] = c.toDataURL(); const d = g.getImageData(0, 0, S2, S2); if (map.hasImage(id)) map.removeImage(id); map.addImage(id, { width: S2, height: S2, data: d.data }, { pixelRatio: 2 }); return id;
}
/* a figure with no badge, for the files of figures along a route: drawn in the route colour with a dark edge so it reads on any map */
function plainFig(fig) {
  const id = "wi-g-" + fig, S2 = 64, c = document.createElement("canvas"); c.width = c.height = S2; const g = c.getContext("2d"), k = 26 / 512, o = (32 - 512 * k) / 2;
  g.scale(2, 2); g.translate(o, o); g.scale(k, k); g.lineJoin = "round"; g.strokeStyle = C.halo; g.lineWidth = 64; figPaths(fig).forEach((pth) => g.stroke(pth)); g.fillStyle = C.rt; figPaths(fig).forEach((pth) => g.fill(pth));
  const d = c.getContext("2d").getImageData(0, 0, S2, S2); if (map.hasImage(id)) map.removeImage(id); map.addImage(id, { width: S2, height: S2, data: d.data }, { pixelRatio: 2 });
}
function iconImgs() {
  Object.keys(ICON).forEach((k) => { delete ICON[k]; });
  Object.keys(FIG).forEach((n) => { badge(n, false); badge(n, true); plainFig(n); });
  const el = $("#iclist"); if (!el) return;
  el.innerHTML = '<div class="ich">The shape of a movement</div><div class="mute" style="font-size:11.4px;line-height:1.45;margin-bottom:4px">A movement is drawn as the ground it covers: one even colour and one width from where it set out to where it has reached, with smooth turns and a rounded front. Where its strands cross or share a start they merge into one shape. It has one width from start to front, on land and at sea, set by its kind: about 60 km for farmers or herders spreading on a broad front, about 14 km for an army on the march, 8 km for a raid and 5 km for a fleet. These are a drawing rule, not measured widths. Zoomed out they are thinner than a line, so a thin line in the same colour runs along the middle. Its colour is the kind of movement:</div>' + lgHead("Kinds of movement", "k:") + KLAB.map((k) => lgRow("k:" + k[0], '<i class="sw" style="background:' + KCOL[k[0]] + '"></i>' + esc(k[1]))).join("") + '<div class="mute" style="font-size:11.4px;line-height:1.45;margin-bottom:4px">Words on the map sit beside what they name, on whichever side is free. Where there is no free side, the words are left out until you zoom in; holding the pointer over the mark shows them.</div>' + lgHead("Where an account took place", "f:") + ROUTE_IC.map((r) => lgRow("f:" + r[0], '<img alt="" src="' + ICON["wi-f-" + r[0] + "-r"] + '">' + esc(r[1]))).join("") + '' + lgHead("On a change of border", "m:") + MOVE_IC.map((r) => lgRow("m:" + r[0], '<img alt="" src="' + ICON["wi-f-" + catFig(r[0], 1000) + "-s"] + '">' + esc(r[1]))).join("") + '' + lgHead("Along a route", "p:") + '<div class="mute" style="font-size:11.4px;line-height:1.45;margin-bottom:4px">As a route reaches a place where its account says something happened, a pin appears there with the account\'s words for it. Pins are drawn only where the account\'s own note says what happened.</div>' + Object.keys(MK).map((k) => { pinImg(mkFig(k, 1000)); return lgRow("p:" + k, '<img alt="" src="' + PINURL[mkFig(k, 1000)] + '">' + esc(MK[k])); }).join("") + '<div class="mute" style="font-size:11.4px;line-height:1.45;margin:6px 0 4px">At the key places of each account a small drawn scene appears above the pin while the route passes: a siege, a sack, a battle, a landing, a treaty. For a watched account the scene shows from a little way out; for the rest, only zoomed in close.</div><div class="ich">At the front of a movement</div><div class="mute" style="font-size:11.4px;line-height:1.45;margin-bottom:4px">One group of small figures moves at the front of each movement, and nothing else: no round badge and no flag. Far out it is three or four figures; from a closer zoom it is a block in ranks. The figures are the kinds of troops the account names: foot soldiers of the period, archers, horsemen, chariots, elephants, camels, guns, tanks, aircraft. At sea it is the period&rsquo;s ships, and a people on the move is a loose group of families with their animals. An epidemic, a treaty or covert work has a single figure. It shows what the force was made of, not how many. The group is drawn a little see-through and under every other mark and every word on the map, so it never hides them as it passes. Where a movement has several strands under way at once, each has its own group. Hold the pointer over a movement for a card naming who led it, what it was made of, where it set out and where it has reached. What each account was made of and who led it is written from general knowledge and not yet checked against sources.</div>' + lgHead("Cities", "c") + '<div class="mute" style="font-size:11.4px;line-height:1.45;margin-bottom:4px">Each city is one small figure of a settlement, larger for more people. A green ring marks a city in the years after its first figure in the tables. A green arrow means its next figure is higher, a red arrow that it is lower. A broken wall means it is losing half its people or more. After its last figure it turns grey and fades. Every city of the time is drawn at every zoom. Where cities crowd, some names are left out; hold the pointer over a city for its name. Hold the pointer over a city for its number of people, and click it for every figure. ' + CTSRC + ' The tables list only cities above a cut-off (for Chandler, 20,000 people from 800 to 1850, 40,000 in Asia), so villages and small towns are not in them, the first figure is not the year a city was founded, and the last is not the year it ended.</div>' + CTFIGS.map((r) => { ctImg(r[0], "e"); return lgRow("c:" + r[0], '<img alt="" src="' + CTURL[r[0] + "e"] + '">' + esc(r[1])); }).join("") + [["g", "Growing: the next figure is higher"], ["s", "Shrinking: the next figure is lower"], ["f", "Losing half its people or more before the next figure"], ["x", "No later figure in the tables; fading out"]].map((r) => { ctImg("castle", r[0]); return lgRow("cs:" + r[0], '<img alt="" src="' + CTURL["castle" + r[0]] + '">' + esc(r[1])); }).join("") + '' + '' + '<div class="mute" style="font-size:11px;margin-top:5px">The kind of a border change is sorted automatically from the wording of the note written for it, so a few will be wrong. Click any figure for the full note.</div><div class="mute" style="font-size:11px;margin-top:4px">Figures from <a href="https://game-icons.net" target="_blank" rel="noopener">game-icons.net</a> by ' + esc(Array.from(new Set(Object.keys(FIG).map((n) => FIG[n].a))).map((a) => a.replace(/(^|-)(\w)/g, (x, p, c) => (p ? " " : "") + c.toUpperCase())).join(", ")) + ', under the Creative Commons Attribution 3.0 licence.</div>';
}
/* what kind of movement an account is, and so which figure it carries on land and on sea */
const KKEY = {}; Object.keys(D.kindOf || {}).forEach((k) => D.kindOf[k].split(" ").forEach((id) => { KKEY[id] = k; }));
const STEPPE = /^(mongol_|timur$|huns_goths|gokturks|xianbei|hephthalites|seljuks|uyghur_khaganate|oirat_tumu|uzbek_timurid|indo_european)/;
const KNIGHT = /^(crusades|reconquista|norman_conquest|hundred_years_war|english_ireland)$/;
const OCEAN = /^(columbus_caribbean|cortes_aztec|pizarro_inca|spanish_philippines|portugal_route|dutch_indies|french_mexico)$/;
const SETTLE = /^(us_westward|english_north_america|british_australia|mexican_american_war)$/;
const KFIG = { trade: "prisoner", civil: "guards", collapse: "falling", revolt: "barricade", partition: "split-body", raid: "robber", covert: "spy", force: "iron-hulled-warship", occupation: "sentry" };
const EFIG = { yemen_2014: "rifleman", serbian_revolution: "rifleman", irish_independence: "rifleman", ghana_empire: "camel", wari_tiwanaku: "walk", palmares: "conqueror", west_papua: "rifleman", herero_nama: "rifleman", sino_french_war: "rifleman", time_of_troubles: "cavalry", british_civil_wars: "pikeman", hungary_1848: "rifleman", russo_turkish_1877: "rifleman", indonesia_independence: "rifleman", angola_civil_war: "tank", south_sudan_wars: "rifleman", menelik_conquests: "rifleman", eritrea_independence: "rifleman", muisca_conquest: "conqueror", nam_tien: "swordman", yemen_1962: "rifleman", khmelnytsky_rising: "cavalry", sviatoslav_khazars: "drakkar", ogaden_war: "tank", caste_war_yucatan: "rifleman", boxer_rising: "rifleman", vijayanagara_deccan: "elephant", kazakh_dzungar: "cavalry", albigensian_crusade: "mounted-knight", chola_conquests: "elephant", swiss_confederacy: "pikeman", chichimeca_war: "conqueror", ryukyu_japan: "swordman", kanem_bornu: "cavalry", yom_kippur: "tank", texas_revolution: "rifleman", anglo_sikh_wars: "rifleman", qing_xinjiang: "cavalry", egypt_ottoman_wars: "rifleman", basil_bulgaria: "mounted-knight", maji_maji: "bowman", livonian_war: "cavalry", saudi_states: "camel", aceh_war: "rifleman", koxinga_taiwan: "swordman", dutch_brazil: "galleon", dahomey_wars: "rifleman", normans_italy: "mounted-knight", oman_swahili: "galleon", boshin_war: "rifleman", java_war: "cloaked-figure-on-horseback", kamehameha_hawaii: "canoe", cuban_revolution: "rifleman", rome_macedon: "swordman", an_lushan: "cavalry", almohads: "cloaked-figure-on-horseback", safavid_rise: "cavalry", anglo_burmese: "rifleman", war_of_1812: "rifleman", maccabees: "swordman", clovis_franks: "swordman", mongol_korea: "cavalry", pueblo_revolt: "bowman", mahdist_sudan: "camel", sri_lanka_war: "rifleman", zhou_shang: "chariot", majapahit_java: "galley", beaver_wars: "canoe", asante_wars: "rifleman", durrani_empire: "cavalry", lebanon_civil_war: "rifleman", wars_of_roses: "mounted-knight", great_turkish_war: "cavalry", russo_turkish_1768: "rifleman", italian_unification: "rifleman", indo_pak_1965: "tank", russia_georgia_2008: "tank", mamluk_ilkhanate: "cavalry", italian_wars: "pikeman", greek_independence: "rifleman", spanish_civil_war: "rifleman", western_sahara: "walk", syrian_civil_war: "tank", celtic_invasions: "swordman", heraclius_khosrow: "cavalry", sengoku_unification: "pikeman", american_civil_war: "rifleman", uganda_tanzania: "tank", rwanda_1990: "rifleman", scythians: "archer", hussite_wars: "old-wagon", spanish_succession: "cannon", italy_libya: "plane-pilot", biafra_war: "rifleman", sino_indian_1962: "rifleman", gupta_empire: "elephant", bulgar_balkans: "cavalry", mutapa_state: "guards", dutch_revolt: "galleon", mexican_revolution: "cloaked-figure-on-horseback", chechen_wars: "tank", lombards_italy: "swordman", teotihuacan_maya: "pikeman", ming_vietnam: "guards", war_of_pacific: "iron-hulled-warship", adwa_1896: "rifleman", balkan_wars: "cannon", kushan_empire: "cloaked-figure-on-horseback", aksum_himyar: "galley", teutonic_prussia: "mounted-knight", maya_conquest: "conqueror", maratha_mughal: "cavalry", taiping_rebellion: "pikeman", kush_egypt: "bowman", peloponnesian_war: "spartan", magyar_conquest: "cavalry", khmer_champa: "elephant", portugal_ndongo: "conqueror", chaco_war: "rifleman", black_death: "plague-doctor-profile", un_founding: "shaking-hands", african_independence: "public-speaker", soviet_breakup: "falling", alaska_purchase: "pay-money", out_of_africa: "caveman", neolithic_farmers: "herders", indo_european: "chariot", bantu_expansion: "cattle", vikings: "drakkar", austronesian: "canoe", arab_conquests: "camel", almoravids: "cloaked-figure-on-horseback", aztec_expansion: "bowman", inca_expansion: "bowman", thule_inuit: "canoe", khoe_herders: "herders", tai_migration: "cattle", tupi_expansion: "bowman", apache_navajo: "bowman", comanche: "cavalry", slavic_migrations: "herders", oromo_expansion: "cattle", fulani_sahel: "cattle", maasai_rift: "cattle", lakota_plains: "cavalry", caribbean_peoples: "canoe", numic_spread: "bowman", sami_settlers: "farmer", roma_migration: "old-wagon", mapuche_frontier: "cavalry", ainu_hokkaido: "farmer", makassan_trepang: "wood-canoe", kipchak_steppe: "cavalry", baltic_finnic: "mounted-knight", banu_hilal: "camel", aotearoa_settlement: "canoe", justinian_reconquest: "mounted-knight", ghaznavid_india: "cavalry", mali_empire: "cavalry", crimean_war: "cannon", boer_wars: "field-gun", bangladesh_1971: "rifleman" };
function evFig(e) {
  if (e._ic) return e._ic; const k = KKEY[e.id];
  return (e._ic = e.air ? "plane-pilot" : EFIG[e.id] || (k === "migration" ? (e.y[0] < -8000 ? "caveman" : "herders") : KFIG[k]) || (STEPPE.test(e.id) ? "cavalry" : KNIGHT.test(e.id) ? "mounted-knight" : OCEAN.test(e.id) ? "conqueror" : SETTLE.test(e.id) || k === "colony" ? (e.y[0] < 1500 ? SOLD(e.y[0]) : "old-wagon") : SOLD(e.y[0])));
}
const evIcon = (e) => evFig(e);
/* a stretch of a route counts as by sea when most of the straight line between its two places lies outside every country of today */
function seaLeg(t, i) { if (!t._sea) t._sea = {}; if (t._sea[i] != null) return t._sea[i]; const a = t[i], b = t[i + 1]; if (!b || Math.abs(a.lng - b.lng) > 180) return (t._sea[i] = false); let n = 0; [0.25, 0.5, 0.75].forEach((f) => { if (!coAt(a.lng + (b.lng - a.lng) * f, a.lat + (b.lat - a.lat) * f)) n++; }); return (t._sea[i] = n >= 2); }
const LANDONLY = { caveman: 1, "plague-doctor-profile": 1, "shaking-hands": 1, "pay-money": 1, "plane-pilot": 1, spy: 1, canoe: 1, drakkar: 1, "iron-hulled-warship": 1 };
function legIcon(e, t, i) { const f = evFig(e), j = clamp(i, 0, Math.max(0, t.length - 2)); if (!LANDONLY[f] && t.length > 1 && seaLeg(t, j)) return "wi-f-" + SHIP(t[j].y) + "-r"; return "wi-f-" + f + "-r"; }
DOTS.features.forEach((f) => { f.properties.ic = "wi-f-" + evFig(N[f.properties.id]) + "-r"; });
/* ---------- states brought down (round fifty-nine) ----------
   An account that ends a state draws that state falling in its year (data/evfall.js, chosen by hand): its outline goes grey with a
   broken edge and a ruin mark, with a line saying what happened, and fades over the following years. The Bronze Age collapse is drawn as
   ruin marks appearing at its places in order, with no moving band, since it was not one body of people on the move. */
const FALL = D.evfall || {}, isSeq = (e) => !!(FALL[e.id] && FALL[e.id].seq), SIDX = {};
SNAMES.forEach((n, i) => { if (SIDX[n] == null) SIDX[n] = i; });
function recNear(si, y) { const rs = (ST[si] && ST[si].recs) || []; let best = null, bd = 1e9; rs.forEach((ri) => { const r = RC[ri], d = y < r[1] ? r[1] - y : y > r[2] ? y - r[2] : 0; if (d < bd) { bd = d; best = ri; } }); return best; }
function falls(evs, y) {
  if (!ready || !map.getSource("wi-fall")) return;
  const P = [], T = [], sig = [], L = Math.max(10, mvWin(y) * 2);
  evs.forEach((e) => { const fd = e && FALL[e.id]; if (!fd || !fd.falls) return; fd.falls.forEach((f, k) => {
    if (y < f.y || y > f.y + L) return; const si = SIDX[f.s]; if (si == null) return; const ri = recNear(si, f.y); if (ri == null) return;
    const age = Math.round(clamp((y - f.y) / L, 0, 1) * 10) / 10, g = recFeat(ri); g.id = undefined; g.properties = { age, id: e.id };
    P.push(g); T.push(ptF([RC[ri][3], RC[ri][4]], { t: f.s + " falls, " + fy(f.y) + ". " + f.t + ".", age, id: e.id })); sig.push(e.id + k + ":" + age);
  }); });
  put("wi-fall", P, sig.join(",")); put("wi-fall-pt", T, sig.join(","));
}

/* ---------- cities rising, growing, shrinking and leaving the record (round sixty-three) ----------
   The user asked for the founding, growth and fall of cities and villages to be shown like the movements. data/cities.js holds every
   city in the tables of Chandler and Modelski as mapped by Reba, Reitsma and Seto (2016): 1,726 places with the number of people the
   tables give for set years. Each is drawn as one small figure of a settlement, larger for more people. Between two of its figures the
   number is drawn evenly from one to the other. A ring marks a city in the years after its first figure; a small arrow up or down says
   whether the next figure is higher or lower; a broken wall replaces the figure while it loses half its people or more; and after its
   last figure it turns grey and fades, since the tables do not say why a city stops being listed. Villages are not in the tables: they
   list only cities above a cut-off, so the first figure is when a place passed the cut-off, not when it was founded. */
const CTDOUBT = WI.ctdoubt || {};
/* round seventy-nine: c[7] is the series the map draws: the tables' figures without those doubted in data/fixes.js (WI.ctdoubt).
   c[6] keeps every figure for the list in the popup. The Cahokia figure under St. Louis is kept in the drawing; only its note is added. */
/* round eighty-three: c[7] is the tables' second column (other names, and the American state), used to tell apart two places of
   the same name; CTNAME is the label. c[8] is the series the map draws: the figures without those doubted in data/fixes.js. */
const CTSHARE = {};
(D.cities || []).forEach((c) => { CTSHARE[c[0]] = (CTSHARE[c[0]] || 0) + 1; });
const CTNAME = (c) => (CTSHARE[c[0]] > 1 && c[7] ? c[0] + " (" + c[7] + ")" : c[0]);
(D.cities || []).forEach((c) => { const r = c[6], d = []; for (let k = 0; k < r.length; k += 2) { if (!CTDOUBT[c[0] + "|" + c[3] + "|" + r[k]]) d.push(r[k], r[k + 1]); } c[8] = d.length >= 2 ? d : r; });
const CT = D.cities || [], ctHold = (y) => (y < -1000 ? 200 : y < 1000 ? 100 : y < 1800 ? 50 : 25), CT_END = 1950;
function ctAt(c, y) {
  const r = c[8] || c[6], n = r.length; if (y < r[0]) return null;
  const yl = r[n - 2], pl = r[n - 1];
  if (y >= yl) {
    if (yl >= CT_END) return { p: pl, st: "e", y0: yl, p0: pl, end: 1 };
    const h = ctHold(yl); if (y <= yl + h) return { p: pl, st: n === 2 && y - r[0] <= ctHold(r[0]) / 2 ? "n" : "e", y0: yl, p0: pl, last: 1, nw: n === 2 && y - r[0] <= ctHold(r[0]) / 2 ? (y - r[0]) / (ctHold(r[0]) / 2) : null };
    if (y <= yl + 2 * h) return { p: pl, st: "x", y0: yl, p0: pl, age: (y - yl - h) / h }; return null;
  }
  let i = 0; while (r[i + 2] <= y) i += 2;
  const y0 = r[i], p0 = r[i + 1], y1 = r[i + 2], p1 = r[i + 3], p = p0 + (p1 - p0) * (y - y0) / (y1 - y0), h0 = ctHold(y0);
  /* a long gap between two figures is a break in the record, not a slow change: the city fades after the earlier figure and comes back at the later one */
  if (y1 - y0 > 3 * h0) { if (y <= y0 + h0) return { p: p0, st: i === 0 && y - y0 <= h0 / 2 ? "n" : "e", y0, p0, last: 1, back: y1, nw: i === 0 && y - y0 <= h0 / 2 ? (y - y0) / (h0 / 2) : null }; if (y <= y0 + 2 * h0) return { p: p0, st: "x", y0, p0, back: y1, age: (y - y0 - h0) / h0 }; return null; }
  return { p, y0, p0, y1, p1, st: p1 <= p0 / 2 ? "f" : i === 0 && y - y0 <= ctHold(y0) / 2 ? "n" : p1 > p0 * 1.1 ? "g" : p1 < p0 * 0.9 ? "s" : "e", nw: i === 0 && y - y0 <= ctHold(y0) / 2 ? (y - y0) / (ctHold(y0) / 2) : null };
}
/* which settlement figure: by the number of people, the period, and broadly where */
function ctFig(c, y, p) {
  const lng = c[1], lat = c[2], big = p >= 40000;
  if (y >= 1900) return p >= 100000 ? "modern-city" : "house";
  if (lng < -30 && y < 1520) return big ? "mayan-pyramid" : "huts-village";
  if (lng > 95 && lat > -12 && lat < 55 && y >= -200) return big ? "pagoda" : "village";
  if (y < -500) return big ? (lng > 20 && lng < 62 && lat > 10 && lat < 42 ? "egyptian-temple" : "hill-fort") : "huts-village";
  if (y < 500) return big ? (lng > -10 && lng < 62 && lat > 24 && lat < 50 ? "greek-temple" : "hill-fort") : "village";
  if (y < 1500) return big ? "castle" : "village";
  return big ? "medieval-village-01" : "village";
}
const CTFIGS = [["huts-village", "A small city before 500 BCE, and in the Americas before 1520 (under 40,000 people)"], ["village", "A small city, 500 BCE to 1900 (under 40,000)"], ["egyptian-temple", "A large city of Egypt or the Near East before 500 BCE"], ["hill-fort", "A large city elsewhere before 500 CE"], ["greek-temple", "A large city around the Mediterranean and the Near East, 500 BCE to 500 CE"], ["mayan-pyramid", "A large city in the Americas before 1520"], ["pagoda", "A large city in East and South-East Asia, 200 BCE to 1900"], ["castle", "A large walled city, 500 to 1500"], ["medieval-village-01", "A large city, 1500 to 1900"], ["house", "A city under 100,000 people, from 1900"], ["modern-city", "A city of 100,000 or more, from 1900"]];
const CTURL = {};
function ctImg(fig, st) {
  const id = "wi-ct-" + fig + "-" + st + "-" + curBase; if (map.hasImage(id)) return id;
  const W = 44, c = document.createElement("canvas"); c.width = c.height = W * 2; const g = c.getContext("2d"); g.scale(2, 2);
  const grey = st === "x" || st === "f";
  inkFig(g, st === "f" ? "broken-wall" : fig, 20, 25, 32, false, grey ? "#7b7569" : null);
  if (st === "g" || st === "s" || st === "f" || st === "n") { const up = st === "g" || st === "n"; g.beginPath(); if (up) { g.moveTo(37, 3); g.lineTo(43, 12); g.lineTo(31, 12); } else { g.moveTo(37, 13); g.lineTo(43, 4); g.lineTo(31, 4); } g.closePath(); g.lineJoin = "round"; g.strokeStyle = C.halo; g.lineWidth = 2.4; g.stroke(); g.fillStyle = up ? "#5f7f5a" : "#8c3f36"; g.fill(); }
  CTURL[fig + st] = c.toDataURL(); addCanvas(id, c, W, W); return id;
}
const ctNum = (p) => { const m = p >= 1e6 ? 1e5 : p >= 1e5 ? 1e4 : 1e3; return num(Math.round(p / m) * m); };
const ctSize = (p) => Math.round(clamp(0.55 + 0.27 * Math.log10(Math.max(1, p / 10000)), 0.5, 1.4) * 20) / 20;
function cities(y) {
  if (!ready || !map.getSource("wi-ct")) return; const F2 = [], NW = [], sig = [];
  CT.forEach((c, i) => { const a = ctAt(c, y); if (!a) return; if (S.lg["cs:" + a.st] || S.lg["c:" + ctFig(c, y, a.p)]) return; F2.push([i, a]); });
  F2.sort((a, b) => b[1].p - a[1].p);
  const out = F2.map((x, k) => { const c = CT[x[0]], a = x[1], z = ctSize(a.p), o = a.st === "x" ? Math.round((0.75 - 0.6 * a.age) * 10) / 10 : 1, ic = ctImg(ctFig(c, y, a.p), a.st);
    sig.push(x[0] + ic + z + o + (k < 25 ? "a" : k < 90 ? "b" : k < 300 ? "c" : "d"));
    if (a.nw != null) NW.push(ptF([c[1], c[2]], { age: Math.round(a.nw * 10) / 10, z }));
    return ptF([c[1], c[2]], { i: x[0], n: CTNAME(c), ic, z, k, o }); });
  const sg = sig.join(","); put("wi-ct", out, sg); put("wi-ctnew", NW, sg);
}
function ctWords(c, a, y) {
  const yr = (v) => fy(v);
  if (a.st === "x" || (a.last && a.back)) return "Listed in " + yr(a.y0) + ", at about " + num(a.p0) + " people. The tables give " + (a.back ? "no figure for it again until " + yr(a.back) : "no later figure for it") + ": it fell below their cut-off, was abandoned or destroyed, or has no estimate.";
  if (a.end) return "Latest figure in the tables: about " + num(a.p0) + " people in " + yr(a.y0) + ".";
  if (a.last) return "About " + num(a.p0) + " people in " + yr(a.y0) + (c[6].length === 2 ? ", the only figure the tables give for it." : ", the last figure the tables give for it.");
  const span = "about " + num(a.p0) + " people in " + yr(a.y0) + " and " + num(a.p1) + " in " + yr(a.y1);
  return (a.st === "n" ? "First listed in " + yr(c[6][0]) + ". The tables give " : a.st === "f" ? "Losing half its people or more: " : a.st === "g" ? "Growing: " : a.st === "s" ? "Shrinking: " : "Holding steady: ") + span + ".";
}
const CTSRC = "Figures from the tables of Tertius Chandler and George Modelski, as mapped by Reba, Reitsma and Seto (2016).";
function ctCard(i) { const c = CT[i], a = ctAt(c, S.year); if (!a) return esc(CTNAME(c)); return '<span class="mute">City</span><br><b>' + esc(CTNAME(c)) + '</b> <span class="mute">(in ' + esc(c[3]) + " today)</span><br>About " + ctNum(a.p) + " people around " + fy(Math.floor(S.year)) + ".<br>" + esc(ctWords(c, a, S.year)) + '<br><span class="mute">Click for every figure.</span>'; }
function cityPopup(i, ll) {
  const c = CT[i], r = c[6], a = ctAt(c, S.year); let rows = "", dn = ""; for (let k = 0; k < r.length; k += 2) { const why = CTDOUBT[c[0] + "|" + c[3] + "|" + r[k]]; rows += "<tr><td>" + fy(r[k]) + '</td><td style="text-align:right;padding-left:14px">' + num(r[k + 1]) + (why ? " *" : "") + "</td></tr>"; if (why) dn += '<p class="mute" style="font-size:11.6px;margin-top:6px">* ' + esc(fy(r[k])) + ": " + esc(why) + " The map does not draw this figure." + "</p>"; }
  popup(ll || [c[1], c[2]], '<div class="pp"><h4>' + esc(CTNAME(c)) + '</h4><div class="mute" style="font-size:11.6px;margin-bottom:6px">A city in the tables of large cities; in ' + esc(c[3]) + " today</div>" + (a ? "<p>" + esc(ctWords(c, a, S.year)) + "</p>" : "") + '<div class="psec" style="margin-top:6px">Every figure the tables give</div><table style="font-size:12.5px;border-collapse:collapse">' + rows + "</table>" + dn + '<p class="mute" style="font-size:11.6px;margin-top:8px">' + CTSRC + " The tables list a city only in the years it stood above their cut-off (for Chandler, 20,000 people from 800 to 1850, 40,000 in Asia, and 40,000 everywhere after 1850), so the first figure is not the year it was founded and the last is not the year it ended. Between two figures the map draws the number changing evenly. The figures are the tables' own estimates and were not checked for this map." + (c[4] && c[4] !== "1" ? " The place on the map is uncertain for this city (the mappers' grade " + esc(c[4]) + " of 3)." : "") + "</p></div>");
}

/* ---------- round sixty-two: soldiers in formation, banners, marks and scenes along a route ----------
   The user chose these from a list of ways to show what kind of movement each one is (data/scenes.js holds what each account is made
   of, who led it and what happened at its stops, from model knowledge and not checked against sources).
   Formation: zoomed in, the figure at the front of a movement leads a small block of figures in ranks, made of the kinds of troops the
   account names (foot soldiers of the period, archers, horsemen, chariots, elephants, guns, tanks); a fleet at sea; a loose group of
   families with their animals for a people on the move. Banner: a flag on a pole beside the front figure, in the colour the map gives the
   invading side, with an emblem only where one was carried (data/scenes.js, WI.scEm). Marks: as the route reaches a stop that the
   account's own note says was a battle, siege, sack, treaty and so on, a pin with a figure for that kind appears there, with the note
   beside it. Scenes: at the key stops, a small drawn scene (a siege, a sack, a landing, a treaty) appears above the place while the
   route passes it. */
const SC = D.sc || {}, SCEM = D.scEm || {};
const MK = { b: "Battle", s: "Siege", x: "Sacked, burned or destroyed", f: "Taken, or surrendered", t: "Treaty, peace, submission or tribute", c: "Crowned, proclaimed or declared", k: "A ruler captured or killed", d: "People deported, enslaved or driven out", m: "People killed in a massacre", l: "Landing from the sea", n: "A city, fort or base founded", p: "Epidemic", r: "Revolt or uprising", a: "Attack from the air", w: "Withdrawal or retreat" };
const siegeFig = (y) => (y < 1100 ? "siege-tower" : y < 1450 ? "trebuchet" : y < 1900 ? "cannon" : "field-gun");
const airFig = (y) => (y < 1940 ? "plane-pilot" : "jet-fighter");
const mkFig = (k, y) => ({ b: "crossed-swords", s: siegeFig(y), x: "flame", f: "tower-fall", t: "scroll-unfurled", c: "coronation", k: "kneeling", d: "prisoner", m: "tombstone", l: SHIP(y), n: "village", p: "plague-doctor-profile", r: "barricade", a: airFig(y), w: "walk" }[k] || "person");
/* full-length figures for the ranks and scenes: the badge soldiers before 500 CE are drawn as a head and shield, which read as dots when small */
/* round sixty-three: more kinds of people. Before 3000 BCE a hunter; in Egypt and the Near East before 500 BCE a walker with a staff;
   elsewhere before 1000 BCE a bowman; then swordsmen, pikemen and riflemen by period. */
const nearEast = (e) => { const w = e && e.tracks && e.tracks[0] && e.tracks[0][0]; return !!w && w.lng > 20 && w.lng < 62 && w.lat > 10 && w.lat < 42; };
const FOOT = (y, e) => (y < -3000 ? "caveman" : y < -500 && nearEast(e) ? "egyptian-walk" : y < -1000 ? "bowman" : y < 1500 ? "swordman" : y < 1900 ? "pikeman" : y < 1940 ? "rifleman" : "flamethrower-soldier");
const UFIG = (u, y, e) => ({ F: FOOT(y, e), A: y < -500 ? "bowman" : "archer", H: "cavalry", K: "mounted-knight", C: "chariot", E: "elephant", M: "camel", N: "cloaked-figure-on-horseback", G: y < 1860 ? "cannon" : "field-gun", T: "tank", P: airFig(y), R: "barricade", W: "old-wagon", Z: y > -800 && y < 600 ? "roman-toga" : "robe", O: "herders", B: "cattle", U: "caveman", Q: "canoe" }[u] || SOLD(y));
/* each account's marks, parsed once: [track, stop, kind, scene] */
function scMarks(e) {
  if (e._mk) return e._mk; const s = SC[e.id]; e._mk = [];
  if (s && s[0]) s[0].split(" ").forEach((x) => { const m = /^(\d+)\.(\d+):(\w)(!?)$/.exec(x); if (m && e.tracks[+m[1]] && e.tracks[+m[1]][+m[2]]) e._mk.push([+m[1], +m[2], m[3], !!m[4]]); });
  return e._mk;
}
/* one figure drawn in ink with a light edge, at size sz (px), centred on x,y, mirrored if fl */
function inkFig(g, fig, x, y, sz, fl, col) {
  const k = sz / 512; g.save(); g.translate(x, y); if (fl) g.scale(-1, 1); g.translate(-sz / 2, -sz / 2); g.scale(k, k); g.lineJoin = "round";
  g.strokeStyle = C.halo; g.lineWidth = 2.2 / k; figPaths(fig).forEach((p) => g.stroke(p)); g.fillStyle = col || C.rt; figPaths(fig).forEach((p) => g.fill(p)); g.restore();
}
function addCanvas(id, c, W, H) { const d = c.getContext("2d").getImageData(0, 0, W * 2, H * 2); if (map.hasImage(id)) map.removeImage(id); map.addImage(id, { width: W * 2, height: H * 2, data: d.data }, { pixelRatio: 2 }); }
const isGroup = (u) => /^[ZOBUWQ]+$/.test(u);
/* the block of figures behind the front figure: columns from the front (right) back, two columns for each letter of the account's units */
function formImg(e, sea, y, fl, small) {
  const u = (SC[e.id] || [])[1] || "";
  const ef = evFig(e), sh = (sea || SHIPFIG[ef]) && !/^Q+$/.test(u), shf = SHIPFIG[ef] ? ef : SHIP(y), one = !u && !sh;
  const id = "wi-fm-" + e.id + (sh ? "-s" : "") + (fl ? "-w" : "-e") + "-" + curBase + (sh ? "-" + shf : "-" + FOOT(y, e) + (y < 1860 ? "g" : "f") + (y < -500 ? "b" : "a") + (y > -800 && y < 600 ? "t" : "r") + airFig(y)) + (small || one ? "-sm" : "") + "v6";
  if (map.hasImage(id)) return id;
  const W = small || one ? 88 : 156, H = small || one ? 56 : 70, c = document.createElement("canvas"); c.width = W * 2; c.height = H * 2; const g = c.getContext("2d"); g.scale(2, 2);
  const at = (x) => (fl ? W - x : x), big = (L) => /[HKCEMNGTWPOB]/.test(L);
  if (one) inkFig(g, ef, 44, 28, 42, fl);   /* an account with no troops (an epidemic, a treaty, covert work): its one figure, with no circle */
  else if (small) {
    /* zoomed out: three or four small figures in a tight group, the first kind in front */
    if (sh) [[62, 19], [26, 37]].forEach((p) => inkFig(g, shf, at(p[0]), p[1], 36, fl));
    else if (isGroup(u)) [[70, 18], [44, 38], [18, 19]].forEach((p, i) => { const L = u[i % u.length]; inkFig(g, UFIG(L, y, e), at(p[0]), p[1], big(L) ? 35 : 32, fl); });
    else { const ks = u.split("").filter((L, i, a2) => a2.indexOf(L) === i); [[68, 28], [36, 17], [24, 40]].forEach((p, i) => { const L = ks[i % ks.length]; inkFig(g, UFIG(L, y, e), at(p[0]), p[1], big(L) ? 35 : 32, fl); }); }
  }
  else if (sh) { const f = shf; [[136, 20], [102, 36], [68, 18], [128, 54], [86, 56], [36, 30], [42, 56]].slice(0, 6).forEach((p) => inkFig(g, f, at(p[0]), p[1], 28, fl)); }
  else if (isGroup(u)) {
    let r = hash(e.id); const rnd = () => ((r = (r * 1103515245 + 12345) & 0x7fffffff) / 0x7fffffff);
    for (let i = 0; i < 9; i++) { const L = u[i % u.length], x = 142 - (i / 9) * 124 + (rnd() - 0.5) * 8, yy = [14, 36, 56][i % 3] + (rnd() - 0.5) * 6; inkFig(g, UFIG(L, y, e), at(x), yy, L === "O" || L === "B" || L === "W" ? 24 : 20, fl); }
  } else {
    const cols = []; u.split("").forEach((L) => { cols.push(L, L); });
    cols.slice(0, 6).forEach((L, ci) => { const sz = big(L) ? 24 : 21, x = 142 - ci * 25; for (let r = 0; r < 3; r++) inkFig(g, UFIG(L, y, e), at(x - (r % 2) * 9), 13 + r * 22, sz, fl); });
  }
  addCanvas(id, c, W, H); return id;
}
/* the invading side's colour on this basemap, for its banner */
const sideCol = (e) => (e.inv && e.inv.length ? C.pol[colOf(e.inv[0])] : KCOL[evKind(e)] || KCOL.conquest);
function banImg(e) {
  const col = sideCol(e), em = (SCEM[e.id] || [])[0] || "", id = "wi-bn-" + col.slice(1) + em + "-" + curBase; if (map.hasImage(id)) return id;
  const W = 30, H = 44, c = document.createElement("canvas"); c.width = W * 2; c.height = H * 2; const g = c.getContext("2d"); g.scale(2, 2);
  g.lineCap = "round"; g.strokeStyle = C.halo; g.lineWidth = 4; g.beginPath(); g.moveTo(4, 42); g.lineTo(4, 3); g.stroke(); g.strokeStyle = C.rt; g.lineWidth = 2; g.stroke();
  g.beginPath(); g.moveTo(5, 4); g.bezierCurveTo(13, 1, 19, 8, 28, 5); g.lineTo(28, 22); g.bezierCurveTo(19, 25, 13, 18, 5, 21); g.closePath();
  g.fillStyle = col; g.fill(); g.lineWidth = 1.3; g.strokeStyle = C.halo; g.stroke();
  const lt = "#f1ebdd";
  if (em === "eagle") inkFig(g, "eagle-emblem", 16.5, 13, 13, false, lt);
  else if (em === "cross") { g.fillStyle = lt; g.fillRect(15, 7, 3, 12); g.fillRect(11, 11, 11, 3); }
  else if (em === "sun") { g.fillStyle = "#b8473f"; g.save(); g.beginPath(); g.moveTo(5, 4); g.bezierCurveTo(13, 1, 19, 8, 28, 5); g.lineTo(28, 22); g.bezierCurveTo(19, 25, 13, 18, 5, 21); g.closePath(); g.clip(); g.fillStyle = lt; g.fillRect(5, 0, 24, 26); g.fillStyle = "#b8473f"; for (let a = 0; a < 16; a++) { const t = a * Math.PI / 8; g.beginPath(); g.moveTo(14, 13); g.arc(14, 13, 30, t, t + Math.PI / 16); g.closePath(); g.fill(); } g.beginPath(); g.arc(14, 13, 4.5, 0, 6.3); g.fill(); g.restore(); g.lineWidth = 1.3; g.strokeStyle = C.halo; g.beginPath(); g.moveTo(5, 4); g.bezierCurveTo(13, 1, 19, 8, 28, 5); g.lineTo(28, 22); g.bezierCurveTo(19, 25, 13, 18, 5, 21); g.closePath(); g.stroke(); }
  addCanvas(id, c, W, H); return id;
}
/* a pin for an event along a route: a round head with the figure, and a point at the place */
const PINCOL = "#8c3f36";
function pinImg(fig) {
  const id = "wi-pin-" + fig + "-" + curBase; if (map.hasImage(id)) return id;
  const W = 30, H = 38, c = document.createElement("canvas"); c.width = W * 2; c.height = H * 2; const g = c.getContext("2d"); g.scale(2, 2);
  g.beginPath(); g.moveTo(15, 37); g.lineTo(6.5, 22); g.arc(15, 14, 12, Math.PI * 0.82, Math.PI * 0.18); g.closePath();
  g.fillStyle = C.halo; g.globalAlpha = 0.95; g.fill(); g.globalAlpha = 1; g.lineWidth = 2; g.strokeStyle = PINCOL; g.stroke();
  const k = 17 / 512; g.save(); g.translate(15 - 8.5, 14 - 8.5); g.scale(k, k); g.fillStyle = fig === "flame" ? "#a0473c" : C.rt; figPaths(fig).forEach((p) => g.fill(p)); g.restore();
  PINURL[fig] = c.toDataURL(); addCanvas(id, c, W, H); return id;
}
const PINURL = {};
/* a small scene: figures of the period arranged on an oval of the basemap's light colour */
function sceneImg(k, y, e) {
  const col = sideCol(e), id = "wi-sc-" + k + "-" + FOOT(y, e) + "-" + SHIP(y) + "-" + siegeFig(y) + "-" + col.slice(1) + "-" + curBase; if (map.hasImage(id)) return id;
  const W = 120, H = 80, c = document.createElement("canvas"); c.width = W * 2; c.height = H * 2; const g = c.getContext("2d"); g.scale(2, 2);
  g.beginPath(); g.ellipse(60, 42, 57, 35, 0, 0, 6.2832); g.fillStyle = C.halo; g.globalAlpha = 0.93; g.fill(); g.globalAlpha = 1; g.lineWidth = 1.6; g.strokeStyle = PINCOL; g.stroke();
  const F = (f, x, yy, s, fl, cl) => inkFig(g, f, x, yy, s, fl, cl), sol = FOOT(y, e), RED = "#a0473c";
  const flag = (x, yy) => { g.strokeStyle = C.rt; g.lineWidth = 1.4; g.beginPath(); g.moveTo(x, yy); g.lineTo(x, yy - 16); g.stroke(); g.fillStyle = col; g.beginPath(); g.moveTo(x, yy - 16); g.lineTo(x + 11, yy - 13); g.lineTo(x, yy - 9); g.closePath(); g.fill(); };
  const ground = () => { g.strokeStyle = C.rt; g.globalAlpha = 0.35; g.lineWidth = 1; g.beginPath(); g.moveTo(14, 62); g.lineTo(106, 62); g.stroke(); g.globalAlpha = 1; };
  ground();
  if (k === "b") { F(sol, 36, 44, 40, false); F(sol, 84, 44, 40, true); F("crossed-swords", 60, 20, 18); }
  else if (k === "s") { F("castle", 80, 40, 40); F(siegeFig(y), 36, 46, 30, false); F(sol, 20, 50, 20, false); }
  else if (k === "x") { F("castle", 62, 44, 40); F("flame", 48, 24, 20, false, RED); F("flame", 74, 20, 24, false, RED); }
  else if (k === "f") { F("castle", 70, 42, 40); flag(70, 24); F(sol, 32, 46, 30, false); }
  else if (k === "t") { F("scroll-unfurled", 40, 42, 32); F("shaking-hands", 80, 42, 34); }
  else if (k === "c") { F("coronation", 56, 42, 40); flag(86, 52); }
  else if (k === "k") { F(sol, 44, 42, 34, false); F("kneeling", 80, 46, 30, true); }
  else if (k === "d") { F("prisoner", 34, 44, 28, false); F("prisoner", 60, 44, 28, false); F("prisoner", 86, 44, 28, false); }
  else if (k === "m") { F("tombstone", 34, 46, 24); F("tombstone", 60, 42, 28); F("tombstone", 86, 46, 24); }
  else if (k === "l") { F(SHIP(y), 40, 36, 32, false); F(SHIP(y), 68, 50, 26, false); F(sol, 94, 46, 24, false); g.strokeStyle = C.rt; g.globalAlpha = 0.5; g.beginPath(); for (let x = 16; x < 80; x += 8) { g.moveTo(x, 64); g.quadraticCurveTo(x + 2, 61, x + 4, 64); } g.stroke(); g.globalAlpha = 1; }
  else if (k === "n") { F("village", 58, 42, 40); flag(90, 54); }
  else if (k === "p") { F("plague-doctor-profile", 42, 42, 34, false); F("tombstone", 76, 48, 22); F("tombstone", 96, 50, 18); }
  else if (k === "r") { F("barricade", 42, 44, 32, false); F("barricade", 80, 44, 32, true); }
  else if (k === "a") { F(airFig(y), 40, 28, 28, false); F("castle", 76, 48, 30); F("flame", 76, 30, 18, false, RED); }
  else if (k === "w") { F("walk", 46, 44, 30, true); F("walk", 74, 44, 30, true); }
  addCanvas(id, c, W, H); return id;
}
/* properties for a front figure: its formation block and banner, and which way it faces */
function headProps(e, t, i, co, b) {
  const sea = !LANDONLY[evFig(e)] && t.length > 1 && seaLeg(t, clamp(i, 0, t.length - 2)), y = t[clamp(i, 0, t.length - 1)].y, fl = Math.sin(b * RAD) < -0.05;
  const fm = formImg(e, sea, y, fl, false), fs = formImg(e, sea, y, fl, true), p = { b, id: e.id }; e._sea = sea; e._fy = y;
  /* the group sits with its front at the head of the movement and the rest behind, along the way it came: the picture is pinned by
     the edge that faces the way it is going */
  const dx = Math.sin(b * RAD), dy = -Math.cos(b * RAD), ax = Math.abs(dx) > 0.38 ? (dx > 0 ? "right" : "left") : "", ay = Math.abs(dy) > 0.38 ? (dy > 0 ? "bottom" : "top") : "";
  p.fs = fs; p.fm = fm; p.an = ay && ax ? ay + "-" + ax : ay || ax || "center";
  return p;
}
/* marks and scenes along one account's route, for the stops reached; age 0 to 1 sets how faded they are */
function markFeats(e, reachedFn, y, watched, mk, sc) {
  const L = Math.max(10, mvWin(y) * 2), list = scMarks(e); let last = null;
  /* the scene shown is the one at the latest place reached, by year */
  list.forEach((m, j) => { const w = e.tracks[m[0]][m[1]]; if (!reachedFn(m[0], m[1]) || !m[3]) return; if (last == null || w.y >= e.tracks[list[last][0]][list[last][1]].y) last = j; });
  list.forEach((m, j) => {
    const w = e.tracks[m[0]][m[1]]; if (!reachedFn(m[0], m[1]) || !w.note || S.lg["p:" + m[2]]) return;
    const age = watched ? 0.3 * clamp((y - w.y) / L, 0, 1) : clamp((y - w.y) / L, 0, 1); if (!watched && y - w.y > L) return;
    const show = m[3] && j === last;
    const props = { id: e.id, k: m[2], y: w.y, t: w.note, n: w.name + ", " + fy(w.y), ic: pinImg(mkFig(m[2], w.y)), age: Math.round(age * 10) / 10, sc: show ? 1 : 0, w: watched ? 1 : 0, o: -j };
    mk.push(ptF([w.lng, w.lat], props));
    if (show) sc.push(ptF([w.lng, w.lat], Object.assign({}, props, { ic: sceneImg(m[2], w.y, e) })));
  });
}

/* ---------- the shape of a movement ----------
   A route is drawn as a body of people spreading over the ground, not a line (see routeGeo). Its width at the front is how wide the
   movement was: where the border data shows the invading side taking land near a stretch in the years of that stretch, the width comes
   from the area taken (a twentieth of the square root of the area, between 15 and 90 km, so a sweep that took a million km² is drawn
   50 km wide); elsewhere it is a set width for the kind of movement: 120 km for a migration of farmers or herders spreading on a broad
   front, 25 km for an army, 12 for a raid, 5 for ships at sea (round fifty-nine: all about halved again, after the user found them
   still too wide). The width is the same the whole way along: it is not narrowed at the start, and it is drawn at one scale for the
   whole route (the scale at the middle of its latitudes), so on the flat map a route that runs far north, such as the crossing to
   America by Beringia, is not drawn wider in the north than in the south. At world scale a narrow band is thinner than a pixel, so a line in the
   same colour runs along its middle (wi-cur). One figure of that kind rides at its front, a ship on the
   stretches at sea. The colour is the kind of movement. Earlier routes keep a thin line. */
const KW = { migration: 60, colony: 10, conquest: 14, war: 14, raid: 8, trade: 6, revolt: 10, civil: 10, collapse: 14, partition: 10, covert: 5, force: 6, occupation: 10, consequence: 10, voyages: 6 };
const KCOL = { conquest: "#a0564d", war: "#a0564d", migration: "#6f9066", colony: "#8a724f", raid: "#8d5872", trade: "#6c5c8a", revolt: "#55789b", civil: "#7d6a8c", collapse: "#7b7569", partition: "#7b7569", covert: "#626874", force: "#55789b", occupation: "#8c6b5a", consequence: "#6f8090", voyages: "#5d7f84", sea: "#4f7792" };
const KLAB = [["conquest", "Conquest or war"], ["migration", "Migration"], ["colony", "Colonisation"], ["raid", "Raid"], ["trade", "Forced trade in people"], ["revolt", "Revolt, independence, show of force"], ["civil", "Civil war"], ["collapse", "Collapse or partition"], ["occupation", "Occupation"], ["covert", "Covert intervention"], ["voyages", "Seasonal voyages for trade"], ["consequence", "Consequence of an earlier event"]];
const evKind = (e) => KKEY[e.id] || (e.kind === "consequence" ? "consequence" : "conquest");
/* Round one hundred and eleven: every row of the key is a switch. S.lg holds the rows switched off, by key: "k:" a kind of movement
   (the colour rows), "f:" the figure of an account (the rows under Where an account took place), "m:" a kind of border change,
   "p:" a kind of pin along a route, "c:" a kind of city figure and "cs:" a state of a city. An account is left off the map when the
   row of its kind or the row of its figure is off; an account being watched is always drawn, since the reader asked for it. */
const LGK = {}; KLAB.forEach((k) => { if (!LGK[KCOL[k[0]]]) LGK[KCOL[k[0]]] = k[0]; });
const kLeg = (e) => LGK[KCOL[evKind(e)]] || evKind(e);
const evOff = (e) => !!(S.lg["k:" + kLeg(e)] || S.lg["f:" + evFig(e)]);
const lgRow = (key, inner, cls) => '<label class="' + (cls || "icr") + (S.lg[key] ? " off" : "") + '"><input type="checkbox" data-g="' + key + '"' + (S.lg[key] ? "" : " checked") + ">" + inner + "</label>";
const lgHead = (t, pre) => '<div class="ich">' + t + '<span class="lga"><a data-all="' + pre + '">all on</a><a data-none="' + pre + '">all off</a></span></div>';
function applyLg() {
  S.lgV++; $$("#tr2Body input[data-g]").forEach((c) => { c.checked = !S.lg[c.dataset.g]; c.parentNode.classList.toggle("off", !c.checked); });
  if (!ready) return;
  S.mvr = moves(S.year); S.fsig = null; S.btY = null; filters();
  if (A.ev) { A.lastD = 0; drawCur(A.ev, clamp(A.el / A.dur, 0, 1)); } else if (S.mode === "all") { drawAll(0, true); feed(); }
}
/* the rows of the first part of the key stand for switches that already exist under On the map and Toggle any part playing; both stay in step */
function lgSync() { $$("#tr2Body input[data-c]").forEach((c) => { c.checked = !!S[c.dataset.c]; }); $$("#tr2Body input[data-l]").forEach((c) => { c.checked = c.dataset.l.split(",").every((k) => S[k]); c.parentNode.classList.toggle("off", !c.checked); }); }
const SHIPFIG = { drakkar: 1, canoe: 1, "iron-hulled-warship": 1 };
function legFig(e, t, i) { const f = evFig(e); if (SHIPFIG[f] || LANDONLY[f]) return f; return t.length > 1 && seaLeg(t, clamp(i, 0, t.length - 2)) ? SHIP(t[clamp(i, 0, t.length - 1)].y) : f; }
function segKm(px, py, a, b) { const cs = Math.cos(a.lat * RAD), ax = a.lng * cs, ay = a.lat, bx = b.lng * cs, by = b.lat, x = px * cs, y = py; let dx = bx - ax, dy = by - ay; const L = dx * dx + dy * dy; let u = L ? ((x - ax) * dx + (y - ay) * dy) / L : 0; u = clamp(u, 0, 1); return Math.hypot(x - (ax + u * dx), y - (ay + u * dy)) * 111; }
/* round sixty-three: one width for the whole of a movement, every strand and every stretch, on land and at sea (the user found the
   width changing from one stretch to the next: it had been 5 km on stretches at sea and wider on land, and wider again where land was taken) */
function legW(e) { if (e._w == null) e._w = SHIPFIG[evFig(e)] ? 5 : KW[evKind(e)] || 14; return e._w; }
/* one track drawn up to q stretches, as the ground a moving body of people covers: a smooth band of one even colour, narrow where it set
   out and widening to the width worked out in legW, with a rounded front. The path is smoothed over a distance close to the band's
   width, so turns are gentle curves rather than corners, and on the inside of a turn the band is kept narrower than the curve, so it
   never folds over itself. All the strands of one movement are then merged into one shape (putRoutes), so where they cross or share
   a start nothing is drawn twice. */
/* a colour made darker by a share f (0 to 1), for the thin edge of a moving body */
function shade(hex, f) { const n = parseInt(hex.slice(1), 16), c = (v) => Math.round(v * (1 - f)).toString(16).padStart(2, "0"); return "#" + c(n >> 16) + c((n >> 8) & 255) + c(n & 255); }
function routeGeo(e, t, q, ti, bands) {
  const sp = spline(t), L = sp.length; if (!L) return;
  const W = []; for (let i = 0; i < L; i++) W.push(legW(e, t, i));
  let P = [], H = [];
  for (let i = 0; i < L && i < q; i++) {
    const f = Math.min(1, q - i), n = f * SPS, full = Math.floor(n + 1e-9), wa = i ? (W[i - 1] + W[i]) / 2 : W[i], wb = i < L - 1 ? (W[i] + W[i + 1]) / 2 : W[i];
    for (let j = i ? 1 : 0; j <= full; j++) { P.push(sp[i][j]); H.push((wa + (wb - wa) * j / SPS) / 2); }
    if (full < SPS && n - full > 0.02) { const a = sp[i][full], b = sp[i][full + 1], r = n - full; if (Math.abs(b[0] - a[0]) < 180) { P.push([a[0] + (b[0] - a[0]) * r, a[1] + (b[1] - a[1]) * r]); H.push((wa + (wb - wa) * n / SPS) / 2); } }
  }
  if (P.length < 2) return;
  const wrap = (d) => (d > 180 ? d - 360 : d < -180 ? d + 360 : d);
  /* work in the map's own flat frame (Mercator, in degrees), where shapes keep their angles, with longitudes unwrapped so the date
     line is no break; kilometres are turned into that frame at each point by the local scale */
  let lw = P[0][0]; const X = P.map((p) => { lw = lw + wrap(p[0] - lw); return [lw, clamp(p[1], -84, 84)]; });
  const toK = (p) => [p[0], Math.log(Math.tan(Math.PI / 4 + p[1] * RAD / 2)) / RAD], fromK = (k) => [k[0], (2 * Math.atan(Math.exp(k[1] * RAD)) - Math.PI / 2) / RAD];
  /* kilometres per unit of the frame: one scale for the whole route, taken at the middle of its latitudes, so the band keeps one width
     on the flat map from end to end (round fifty-nine) */
  const latMid = (() => { const ls = X.map((p) => p[1]).sort((a, b) => a - b); return ls[Math.floor(ls.length / 2)]; })(), KMU0 = 111 * Math.max(0.12, Math.cos(latMid * RAD));
  const kmU = () => KMU0;
  let K = X.map(toK); const n0 = K.length;
  const D = [0]; for (let k = 1; k < n0; k++) D.push(D[k - 1] + Math.hypot(K[k][0] - K[k - 1][0], K[k][1] - K[k - 1][1]) * kmU(K[k]));
  const Dn = D[n0 - 1]; if (Dn < 1) return;
  /* resample every few kilometres, then smooth by a moving average over about the band's width, keeping both ends in place */
  const step = Math.max(8, Dn / 400), R = [], RH = [], RD = []; let j = 0;
  for (let d = 0; d <= Dn + 1e-6; d += step) { while (j < n0 - 2 && D[j + 1] < d) j++; const f = D[j + 1] > D[j] ? (d - D[j]) / (D[j + 1] - D[j]) : 0; R.push([K[j][0] + (K[j + 1][0] - K[j][0]) * f, K[j][1] + (K[j + 1][1] - K[j][1]) * f]); RH.push(H[j] + (H[j + 1] - H[j]) * f); RD.push(d); }
  if (Math.abs((R.length - 1) * step - Dn) > 1e-3) { R.push(K[n0 - 1]); RH.push(H[n0 - 1]); RD.push(Dn); }
  const m = R.length, S2 = [];
  for (let k = 0; k < m; k++) {
    const dk = Math.min(k, m - 1 - k) * step, rad = Math.min(RH[k] * 1.3, dk), w = Math.max(0, Math.round(rad / step));
    let sx = 0, sy = 0, sw = 0; for (let i = -w; i <= w; i++) { const p = R[k + i], wt = w + 1 - Math.abs(i); sx += p[0] * wt; sy += p[1] * wt; sw += wt; } S2.push([sx / sw, sy / sw]);
  }
  const Hmax = Math.max.apply(null, RH), Tk = Math.max(300, Math.min(1600, Hmax * 4));
  const taper = () => 1;   /* one width from start to front */
  /* direction and turning at each point; the inside of a turn is narrowed to stay within the curve */
  const dir = (k) => { const a = S2[Math.max(0, k - 1)], b = S2[Math.min(m - 1, k + 1)], dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1; return [dx / l, dy / l]; };
  const lft = [], rgt = [];
  for (let k = 0; k < m; k++) {
    const hk = RH[k] * taper(RD[k]), b = S2[k], h = hk / kmU(b), [ux, uy] = dir(k), sp2 = Math.max(1, Math.round(hk / step)), a = S2[Math.max(0, k - sp2)], c = S2[Math.min(m - 1, k + sp2)];
    const ab = Math.hypot(b[0] - a[0], b[1] - a[1]), bc = Math.hypot(c[0] - b[0], c[1] - b[1]), ac = Math.hypot(c[0] - a[0], c[1] - a[1]), cr = (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0]);
    const rr = Math.abs(cr) > 1e-9 ? (ab * bc * ac) / (2 * Math.abs(cr)) : 1e9;
    const hl = cr > 0 ? Math.min(h, rr * 0.85) : h, hr = cr < 0 ? Math.min(h, rr * 0.85) : h;
    lft.push([b[0] - uy * hl, b[1] + ux * hl]); rgt.push([b[0] + uy * hr, b[1] - ux * hr]);
  }
  const ring = lft.slice();
  { const [ux, uy] = dir(m - 1), b = S2[m - 1], h0 = RH[m - 1] * taper(Dn) / kmU(S2[m - 1]), M = 18;   /* a rounded front, drawn a little forward */
    for (let i = 1; i < M; i++) { const f = Math.PI / 2 - Math.PI * i / M, fx = Math.cos(f) * 0.7, fy = Math.sin(f); ring.push([b[0] + (ux * fx - uy * fy) * h0, b[1] + (uy * fx + ux * fy) * h0]); } }
  ring.push.apply(ring, rgt.reverse());
  { const [ux, uy] = dir(0), b = S2[0], h0 = RH[0] * taper(0) / kmU(S2[0]), M = 10;   /* and a rounded start */
    for (let i = 1; i < M; i++) { const f = -Math.PI / 2 + Math.PI * i / M, fx = -Math.cos(f) * 0.6, fy = Math.sin(f); ring.push([b[0] + (ux * fx - uy * fy) * h0, b[1] + (uy * fx + ux * fy) * h0]); } }
  const out = ring.map(fromK); out.push(out[0]);
  const col = KCOL[evKind(e)] || KCOL.conquest;
  bands.push({ type: "Feature", properties: { id: e.id, col, rim: shade(col, 0.25), o: 0.4 }, geometry: { type: "Polygon", coordinates: [out] } });
}
/* the strands of one movement merged into one shape; longitudes past the date line are folded back so each piece draws in place */
function mergeBands(bands) {
  const by = {}, order = []; bands.forEach((f) => { const id = f.properties.id; if (!by[id]) { by[id] = []; order.push(id); } by[id].push(f); });
  const PCL = window.polygonClipping;
  return order.map((id) => {
    const fs = by[id]; let geo = null;
    if (PCL && !window.WI_NOUNION) { try { geo = PCL.union.apply(null, fs.map((f) => f.geometry.coordinates)); } catch (er) { geo = null; } }
    if (!geo) geo = fs.map((f) => f.geometry.coordinates);
    return { type: "Feature", properties: fs[0].properties, geometry: { type: "MultiPolygon", coordinates: geo } };
  });
}
function putRoutes(bands) { put("wi-band", mergeBands(bands)); }
PAST.features.forEach((f) => { const e = N[f.properties.id]; f.properties.ic = "wi-g-" + legFig(e, e.tracks[f.properties.ti], f.properties.li); f.properties.col = KCOL[evKind(e)] || KCOL.conquest; });
/* what kind of change a border change was. With a written note: counted from its wording. Without one: only what the border data itself shows. */
const MVC = {}, CATRX = [
  ["coin", 3, /\b(sold|bought|purchase[ds]?|sale)\b/g], ["rings", 2.6, /\b(inherit\w*|heir(ess)?|married|marriage|dowry|bequeath\w*|by (his|her|the) will|left (it|his kingdom|the kingdom|his throne) to|in (his|her) will)\b/g],
  ["scroll", 2.2, /\b(treaty|treaties|ceded?|cession|by the peace|peace of \w+|agreement|convention|congress|handed (it|over|back)|gave (it )?back|gave \w+ (to|back)|was given|awarded|in exchange)\b/g],
  ["bchain", 1.7, /\b(rebell\w*|revolt\w*|rose|rising|uprising|mutin\w*|threw off|broke away|seced\w*|declared (its|their) independence|declared himself|independen\w*)\b/g],
  ["crown", 1.6, /\b(coup|usurp\w*|overthrew|overthrown|deposed|murdered|assassinat\w*|seized (the throne|power)|took the throne|new dynasty|change of dynasty)\b/g],
  ["column", 1.5, /\b(broke up|fell apart|broke into|broken up|split|divided (among|between|into)|partition\w*|collapsed|dissolved|fragment\w*|came apart)\b/g],
  ["merge", 2.2, /\b(united|union|unif\w*|joined (with|to|as)|merged|federation)\b/g],
  ["uturn", 1.4, /\b(withdrew|withdraw\w*|evacuat\w*|abandon\w*|went home|pulled (out|back)|troops left|garrisons? (left|went))\b/g],
  ["tower", 1.3, /\b(siege|besieg\w*|stormed|sacked|starved)\b/g], ["swords", 0.8, /\b(defeat\w*|conquer\w*|invaded|invasion|captured|army|armies|battle|routed|crushed|destroyed|beat|took|war)\b/g],
  ["shield", 1.4, /\b(tribute|tributar\w*|vassal\w*|submitted|submission|overlord\w*|protectorate|dependan\w*|dependen[ct]\w*|client)\b/g], ["tent", 1.2, /\b(settled|settlers|migrat\w*|herders|pastures?|moved (into|west|south|east|north))\b/g]];
function mvCat(i) {
  if (MVC[i]) return MVC[i]; const m = MV[i], f = m[6], t = mvHand(i).toLowerCase();
  if (!t) return (MVC[i] = (f & 2) && (f & 4) ? "swap" : f & 1 ? "star" : f & 2 ? "sunset" : "dot");
  if (/this is a change of (name|label)|change between two of the set|matter of labels|a change of name\b|change of dynasty in the same country/.test(t)) return (MVC[i] = "tag");
  if (/choice of drawing|change of drawing|bookkeeping|no event (explains|of)|does not match a known event|draws (it|the raid|his march|the route|that claim|the claim) as|drawing (here )?is wrong|is an error|quirk of|different way of drawing|not a recorded conquest|i know of no event|the border data's (drawing|names|name)[^.]*(wrong|doubtful|overstates|do not match)/.test(t)) return (MVC[i] = /\braid\w*\b/.test(t) ? "flame" : "dash");
  let best = "swords", top = 0; CATRX.forEach((c) => { const n = (t.match(c[2]) || []).length * c[1]; if (n > top) { top = n; best = c[0]; } });
  if (best === "bchain" && m[0] >= 1900 && /independen/.test(t) && /(british|britain|french|france|dutch|netherlands|portug|soviet|colon|mandate|protectorate|belgi|spain|spanish|denmark)/.test(t)) best = "flag";
  return (MVC[i] = top ? best : "disc");
}
function hatchImg() {
  const n = 24, c = document.createElement("canvas"); c.width = c.height = n; const g = c.getContext("2d");
  g.strokeStyle = C.halo; g.globalAlpha = 0.55; g.lineWidth = 5; [[-n, n], [0, 2 * n]].forEach((o) => { g.beginPath(); g.moveTo(o[0], o[1]); g.lineTo(o[0] + 2 * n, o[1] - 2 * n); g.stroke(); });
  g.strokeStyle = C.rt; g.globalAlpha = 0.95; g.lineWidth = 2.2; [[-n, n], [0, 2 * n]].forEach((o) => { g.beginPath(); g.moveTo(o[0], o[1]); g.lineTo(o[0] + 2 * n, o[1] - 2 * n); g.stroke(); });
  const d = g.getImageData(0, 0, n, n); if (map.hasImage("wi-hatch")) map.removeImage("wi-hatch"); map.addImage("wi-hatch", { width: n, height: n, data: d.data }, { pixelRatio: 2 });
}
function arrowImg() {
  const s = 44, c = document.createElement("canvas"); c.width = c.height = s; const g = c.getContext("2d");
  g.beginPath(); g.moveTo(s / 2, 5); g.lineTo(s - 9, s - 8); g.lineTo(s / 2, s - 15); g.lineTo(9, s - 8); g.closePath();
  g.lineJoin = "round"; g.lineWidth = 5; g.strokeStyle = C.halo; g.stroke(); g.fillStyle = C.rt; g.fill();
  const d = g.getImageData(0, 0, s, s); if (map.hasImage("wi-arrow")) map.removeImage("wi-arrow"); map.addImage("wi-arrow", { width: s, height: s, data: d.data }, { pixelRatio: 2 });
}
function addLayers() {
  const src = (id, data) => map.addSource(id, { type: "geojson", data: data || FC([]), tolerance: 0.2 });
  src("wi-pol"); src("wi-pollab"); src("wi-past", PAST); src("wi-dots", DOTS); src("wi-cur"); src("wi-wp"); src("wi-head"); src("wi-conn"); src("wi-connpt"); src("wi-mv"); src("wi-tag");
  src("wi-co"); src("wi-ct"); src("wi-ctnew"); src("wi-new"); src("wi-grow"); src("wi-band"); src("wi-front"); src("wi-frontlab"); src("wi-mk"); src("wi-sc");
  src("wi-rec", FC(REC.map((r, i) => ptF([r[1], r[2]], { i, c: r[0], y0: r[3], y1: r[4] == null ? 9999 : r[4], n: r[5] }))));
  src("wi-cl", FC([]));
  src("wi-bt", FC([])); src("wi-sel", FC([])); src("wi-war", FC(WARS.filter((w) => !w.noAt && isFinite(w.at[0]) && isFinite(w.at[1]) && w.at[0] != null).map((w) => ptF(w.at, { id: w.id, n: w.n, y0: w.y[0], y1: w.y[1], k: WARK(w) })))); src("wi-pg", FC(ENTS.filter(isPG).map((n) => ptF(n.at, { id: n.id, n: n.n, y0: n.y, y1: (n.y2 || n.y) + pgWin(n.y) })))); src("wi-pi", FC(PI.map((r, i) => ptF([r[0], r[1]], { i, y: +r[2].slice(0, 4), t: "Pirate attack, " + r[2] }))));
  const F = ["EBGaramond-SemiBold"];
  map.addLayer({ id: "wi-pol-fill", type: "fill", source: "wi-pol", paint: {} });
  map.addLayer({ id: "wi-pol-line", type: "line", source: "wi-pol", layout: { "line-join": "round" }, paint: { "line-width": ["interpolate", ["linear"], ["zoom"], 1, 0.5, 5, 1.2] } });
  map.addSource("wi-out", { type: "geojson", data: FC([]) });
  map.addSource("wi-fall", { type: "geojson", data: FC([]) }); map.addSource("wi-fall-pt", { type: "geojson", data: FC([]) });
  map.addLayer({ id: "wi-fall", type: "fill", source: "wi-fall", paint: { "fill-color": "#4a4640", "fill-opacity": ["-", 0.55, ["*", 0.5, ["get", "age"]]] } });
  map.addLayer({ id: "wi-fall-line", type: "line", source: "wi-fall", layout: { "line-join": "round" }, paint: { "line-color": "#1e1b18", "line-width": ["interpolate", ["linear"], ["zoom"], 1, 1.4, 5, 2.4], "line-dasharray": [1.4, 1.6], "line-opacity": ["-", 1, ["*", 0.8, ["get", "age"]]] } });
  map.addLayer({ id: "wi-out", type: "circle", source: "wi-out", paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 1.4, 4, 2.6, 8, 5], "circle-opacity": 0.85, "circle-stroke-width": 0.7, "circle-stroke-color": "rgba(20,16,12,.55)" } });
  map.addLayer({ id: "wi-grow", type: "fill", source: "wi-grow", paint: {} });
  map.addLayer({ id: "wi-grow-hatch", type: "fill", source: "wi-grow", paint: { "fill-pattern": "wi-hatch", "fill-opacity": 0.75 } });
  map.addLayer({ id: "wi-grow-halo", type: "line", source: "wi-grow", layout: { "line-join": "round" }, paint: { "line-width": ["interpolate", ["linear"], ["zoom"], 1, 2.6, 5, 4.2], "line-opacity": 0.7 } });
  map.addLayer({ id: "wi-grow-line", type: "line", source: "wi-grow", layout: { "line-join": "round" }, paint: { "line-width": ["interpolate", ["linear"], ["zoom"], 1, 1, 5, 1.9], "line-opacity": 0.95, "line-dasharray": [2.2, 1.1] } });
  map.addLayer({ id: "wi-band", type: "fill", source: "wi-band", paint: { "fill-color": ["get", "col"], "fill-opacity": ["get", "o"], "fill-antialias": false } });
  map.addLayer({ id: "wi-band-edge", type: "line", source: "wi-band", layout: { "line-join": "round" }, paint: { "line-width": 2.6, "line-blur": 2, "line-opacity": 0.35 } });
  map.addLayer({ id: "wi-band-rim", type: "line", source: "wi-band", layout: { "line-join": "round" }, paint: { "line-color": ["get", "rim"], "line-width": 0.9, "line-blur": 0.5, "line-opacity": 0.8 } });
  map.addLayer({ id: "wi-past", type: "line", source: "wi-past", layout: { "line-cap": "round", "line-join": "round" }, paint: { "line-width": 0.9, "line-opacity": 0.5 } });
  map.addLayer({ id: "wi-conn", type: "line", source: "wi-conn", layout: { "line-cap": "round" }, paint: { "line-width": 2.2, "line-dasharray": [1.5, 1.6] } });
  map.addLayer({ id: "wi-mv", type: "circle", source: "wi-mv", paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 0, ["max", 3, ["min", 9, ["get", "r"]]], 5, ["max", 5, ["min", 22, ["*", 2.4, ["get", "r"]]]]], "circle-color": "rgba(0,0,0,0)", "circle-stroke-width": 1.5, "circle-stroke-opacity": ["-", 1, ["*", 0.75, ["get", "age"]]] } });
  map.addLayer({ id: "wi-new", type: "line", source: "wi-new", layout: { "line-join": "round" }, paint: { "line-width": ["interpolate", ["linear"], ["zoom"], 1, 1.4, 5, 2.6], "line-opacity": ["-", 0.95, ["*", 0.85, ["get", "age"]]] } });
  map.addLayer({ id: "wi-front", type: "line", source: "wi-front", layout: { "line-join": "round" }, paint: { "line-width": ["interpolate", ["linear"], ["zoom"], 1, 1.1, 5, 2.2], "line-dasharray": [3, 1.4], "line-opacity": ["-", 1, ["*", 0.6, ["get", "age"]]] } });
  map.addLayer({ id: "wi-front-lab", type: "symbol", source: "wi-frontlab", layout: { "text-field": ["get", "t"], "text-font": ["EBGaramond-SemiBold"], "text-size": 11.5, "text-allow-overlap": false }, paint: { "text-halo-width": 1.4 } });
  map.addLayer({ id: "wi-co", type: "line", source: "wi-co", layout: { "line-join": "round" }, paint: { "line-width": 2, "line-dasharray": [2, 1.2] } });
  map.addLayer({ id: "wi-cl", type: "circle", source: "wi-cl", paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, ["+", 1.2, ["min", 3, ["*", 0.6, ["log10", ["+", 1, ["get", "d"]]]]]], 6, ["+", 3, ["min", 9, ["*", 2, ["log10", ["+", 1, ["get", "d"]]]]]]], "circle-color": "#8aa0b8", "circle-opacity": 0.6 } });
  map.addLayer({ id: "wi-rec", type: "circle", source: "wi-rec", paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 1.5, 5, 3.2, 9, 5], "circle-color": ["match", ["get", "c"], 0, "#b98aa0", 1, "#c8cfd4", 2, "#8f9bb8", 3, "#7f8fa8", 4, "#a59a8e", "#9fb0a8"], "circle-opacity": 0.85, "circle-stroke-width": 0.5, "circle-stroke-color": "rgba(0,0,0,.5)" } });
  map.addLayer({ id: "wi-pi", type: "circle", source: "wi-pi", paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 1.5, 5, 3.4], "circle-color": "#7fa3b5", "circle-opacity": 0.8, "circle-stroke-width": 0.5, "circle-stroke-color": "rgba(0,0,0,.55)" } });
  map.addLayer({ id: "wi-bt", type: "circle", source: "wi-bt", maxzoom: 4.5, paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 1.7, 5, 3.6, 8, 5.5], "circle-opacity": 0.9, "circle-stroke-width": 0.8 } });
  /* cities: every city of the time at every zoom (round sixty-four, at the user's request); the names give way where crowded */
  map.addLayer({ id: "wi-ct-new", type: "circle", source: "wi-ctnew", paint: { "circle-radius": zs(15, "z"), "circle-color": "rgba(95,127,90,0.12)", "circle-stroke-color": "#5f7f5a", "circle-stroke-width": 1.6, "circle-stroke-opacity": ["-", 0.95, ["*", 0.85, ["get", "age"]]], "circle-opacity": ["-", 1, ["get", "age"]] } });
  map.addLayer({ id: "wi-ct0", type: "symbol", source: "wi-ct", layout: { "icon-image": ["get", "ic"], "icon-size": zs(0.74, "z"), "icon-allow-overlap": true, "icon-ignore-placement": true, "symbol-sort-key": ["get", "k"], "text-field": ["get", "n"], "text-font": F, "text-size": 11.5, "text-variable-anchor": ANY, "text-radial-offset": rad(16.3, 11.5, "z"), "text-optional": true, "text-padding": 2 }, paint: { "icon-opacity": ["get", "o"], "text-opacity": ["get", "o"], "text-halo-width": 1.5 } });
  map.addLayer({ id: "wi-cur-halo", type: "line", source: "wi-cur", layout: { visibility: "none", "line-cap": "round", "line-join": "round" }, paint: { "line-width": 4, "line-opacity": 0.5 } });
  map.addLayer({ id: "wi-cur", type: "line", source: "wi-cur", layout: { "line-cap": "round", "line-join": "round" }, paint: { "line-width": ["interpolate", ["linear"], ["zoom"], 1, 1.2, 5, 1], "line-opacity": 0.9 } });
  map.addLayer({ id: "wi-dots", type: "circle", source: "wi-dots", paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 2.6, 5, 4.5], "circle-stroke-width": 1.4, "circle-opacity": 0.95 } });
  map.addLayer({ id: "wi-dots-ic", type: "symbol", source: "wi-dots", layout: { "icon-image": ["get", "ic"], "icon-size": zs(0.85), "icon-allow-overlap": true } });
  map.addLayer({ id: "wi-wp", type: "circle", source: "wi-wp", paint: { "circle-radius": 4.2, "circle-stroke-width": 2 } });
  map.addLayer({ id: "wi-head", type: "symbol", source: "wi-head", layout: { visibility: "none", "icon-image": "wi-arrow", "icon-rotate": ["get", "b"], "icon-rotation-alignment": "map", "icon-allow-overlap": true, "icon-ignore-placement": true, "icon-size": 0.9 } });
  map.addLayer({ id: "wi-head-ic", type: "symbol", source: "wi-head", filter: ["has", "ic"], layout: { "icon-image": ["get", "ic"], "icon-allow-overlap": true, "icon-ignore-placement": true, "icon-size": zs(1) } });
  map.addLayer({ id: "wi-mv-ic", type: "symbol", source: "wi-mv", layout: { "icon-image": ["get", "ic"], "icon-size": zs(0.92), "icon-allow-overlap": true, "symbol-sort-key": ["-", 0, ["get", "age"]] }, paint: { "icon-opacity": MVIC_OP } });
  map.addLayer({ id: "wi-pol-lab", type: "symbol", source: "wi-pollab", layout: { "text-field": ["get", "n"], "text-font": F, "text-size": ["interpolate", ["linear"], ["get", "k"], 1, 10, 8, 12.5, 30, 16], "symbol-sort-key": ["-", 0, ["get", "k"]], "text-max-width": 7, "text-letter-spacing": 0.04, "text-padding": 3 },
    paint: { "text-halo-width": 1.3, "text-halo-blur": 0.5, "text-opacity": polLabOp(0.95) } });
  map.addLayer({ id: "wi-mv-lab", type: "symbol", source: "wi-mv", minzoom: 3.2, layout: { "text-field": ["get", "t"], "text-font": F, "text-size": 13.5, "text-line-height": 1.15, "text-variable-anchor": ANY, "text-radial-offset": rad(18.4, 13.5), "text-max-width": 15, "text-padding": 3, "symbol-sort-key": ["get", "age"] }, paint: { "text-halo-width": 2, "text-halo-blur": 0.4, "text-opacity": MVLAB_OP } });
  map.addLayer({ id: "wi-mv-lab0", type: "symbol", source: "wi-mv", maxzoom: 3.2, filter: [">=", ["get", "r"], 2.2], layout: { "text-field": ["get", "t"], "text-font": F, "text-size": 12, "text-variable-anchor": ANY, "text-radial-offset": rad(18.4, 12), "text-max-width": 10, "text-padding": 2, "symbol-sort-key": ["get", "age"] }, paint: { "text-halo-width": 1.8, "text-halo-blur": 0.4, "text-opacity": MVLAB_OP } });
  map.addLayer({ id: "wi-pg", type: "circle", source: "wi-pg", paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 3.2, 5, 5, 8, 6.5], "circle-color": "rgba(179,154,184,.28)", "circle-stroke-color": "#b39ab8", "circle-stroke-width": 1.5 } });
  map.addLayer({ id: "wi-pg-lab", type: "symbol", source: "wi-pg", minzoom: 2.4, layout: { "text-field": ["get", "n"], "text-font": ["EBGaramond-Italic"], "text-size": 11.5, "text-variable-anchor": ANY, "text-radial-offset": 0.8, "text-optional": true, "text-padding": 2 }, paint: { "text-halo-width": 1.2 } });
  /* round one hundred and ten: close in, a battle is a small pair of crossed swords in place of its dot; a war from the list by death
     toll is a larger pair at the place the list gives for it, through the years it lasted, larger for a higher toll */
  map.addLayer({ id: "wi-bt-ic", type: "symbol", source: "wi-bt", minzoom: 4.5, layout: { "icon-image": "wi-g-crossed-swords", "icon-size": zs(0.62), "icon-allow-overlap": true, "icon-ignore-placement": true } });
  map.addLayer({ id: "wi-war", type: "symbol", source: "wi-war", layout: { "icon-image": "wi-f-crossed-swords-s", "icon-size": zs(0.8, "k"), "icon-allow-overlap": true, "symbol-sort-key": ["-", 0, ["get", "k"]], "text-field": ["get", "n"], "text-font": F, "text-size": 12, "text-variable-anchor": ANY, "text-radial-offset": rad(15, 12, "k"), "text-max-width": 10, "text-optional": true, "text-padding": 2 }, paint: { "text-halo-width": 1.8 } });
  map.addLayer({ id: "wi-sel", type: "circle", source: "wi-sel", paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 9, 5, 14, 8, 20], "circle-color": "rgba(255,255,255,0.08)", "circle-stroke-width": 2.2, "circle-stroke-color": "#fff", "circle-stroke-opacity": 0.95 } });
  map.addLayer({ id: "wi-bt-lab", type: "symbol", source: "wi-bt", minzoom: 4.6, layout: { "text-field": ["get", "n"], "text-font": ["EBGaramond-Italic"], "text-size": 11, "text-variable-anchor": ANY, "text-radial-offset": 0.7, "text-max-width": 9, "text-optional": true, "text-padding": 2 }, paint: { "text-halo-width": 1.2 } });
  map.addLayer({ id: "wi-wp-lab", type: "symbol", source: "wi-wp", layout: { "text-field": ["get", "n"], "text-font": F, "text-size": 13.5, "text-variable-anchor": ["left", "right", "top", "bottom"], "text-radial-offset": 0.7, "text-allow-overlap": false, "text-optional": true, "symbol-sort-key": ["-", 0, ["get", "o"]] }, paint: { "text-halo-width": 1.8 } });
  map.addLayer({ id: "wi-tag", type: "symbol", source: "wi-tag", layout: { "text-field": ["get", "t"], "text-font": F, "text-size": 13, "text-variable-anchor": ["top", "left", "right", "bottom"], "text-radial-offset": 0.7, "text-max-width": 12, "text-allow-overlap": false, "text-padding": 2, "symbol-sort-key": ["-", 0, ["get", "o"]] }, paint: { "text-halo-width": 2.2 } });
  map.addLayer({ id: "wi-fall-pt", type: "symbol", source: "wi-fall-pt", layout: { "icon-image": "wi-f-ancient-ruins-s", "icon-size": zs(1), "icon-allow-overlap": true, "text-field": ["get", "t"], "text-font": F, "text-size": 12.5, "text-variable-anchor": ANY, "text-radial-offset": rad(20, 12.5), "text-max-width": 14, "text-optional": true, "text-padding": 2 }, paint: { "text-halo-width": 2, "icon-opacity": ["-", 1, ["*", 0.7, ["get", "age"]]], "text-opacity": ["-", 1, ["*", 0.7, ["get", "age"]]] } });
  map.addLayer({ id: "wi-conn-pt", type: "circle", source: "wi-connpt", paint: { "circle-radius": 6, "circle-stroke-width": 2 } });
  map.addLayer({ id: "wi-conn-lab", type: "symbol", source: "wi-connpt", layout: { "text-field": ["get", "n"], "text-font": F, "text-size": 13.5, "text-variable-anchor": ["top", "bottom", "left", "right"], "text-radial-offset": 0.8, "text-allow-overlap": false, "text-max-width": 9 }, paint: { "text-halo-width": 2 } });
  /* round sixty-two: the block of figures behind the front figure (zoomed in), the banner beside it, pins for what happened at a stop and
     their words, and small scenes at the key stops (larger for a watched account, and only close in for the rest) */
  const fade = (v) => ["-", v, ["*", 0.6, ["get", "age"]]];
  /* round sixty-three: the group of small figures is the one thing drawn at the front of a movement (no round badge, no banner): three
     or four figures far out, the full block in ranks from zoom 4.5 */
  map.addLayer({ id: "wi-fm0", type: "symbol", source: "wi-head", maxzoom: 4.5, filter: ["has", "fs"], layout: { "icon-image": ["get", "fs"], "icon-anchor": ["get", "an"], "icon-allow-overlap": true, "icon-ignore-placement": true, "icon-size": ["interpolate", ["linear"], ["zoom"], 0.5, 0.64, 2.5, 0.78, 4.5, 0.98] }, paint: { "icon-opacity": 0.82 } }, "wi-head-ic");
  map.addLayer({ id: "wi-fm", type: "symbol", source: "wi-head", minzoom: 4.5, filter: ["has", "fm"], layout: { "icon-image": ["get", "fm"], "icon-anchor": ["get", "an"], "icon-allow-overlap": true, "icon-ignore-placement": true, "icon-size": ["interpolate", ["linear"], ["zoom"], 4.5, 0.9, 6, 1.08, 8, 1.4, 10, 1.8] }, paint: { "icon-opacity": 0.82 } }, "wi-head-ic");
  map.addLayer({ id: "wi-mk", type: "symbol", source: "wi-mk", filter: ["==", ["get", "w"], 1], layout: { "icon-image": ["get", "ic"], "icon-anchor": "bottom", "icon-allow-overlap": true, "symbol-sort-key": ["get", "o"], "icon-size": zs(0.85) }, paint: { "icon-opacity": fade(1) } }, "wi-head");
  map.addLayer({ id: "wi-mk2", type: "symbol", source: "wi-mk", minzoom: 2.6, filter: ["==", ["get", "w"], 0], layout: { "icon-image": ["get", "ic"], "icon-anchor": "bottom", "icon-allow-overlap": true, "symbol-sort-key": ["get", "o"], "icon-size": zs(0.85) }, paint: { "icon-opacity": fade(1) } }, "wi-head");
  map.addLayer({ id: "wi-sc", type: "symbol", source: "wi-sc", minzoom: 2.2, filter: ["==", ["get", "w"], 1], layout: { "icon-image": ["get", "ic"], "icon-anchor": "bottom", "icon-offset": [0, -34], "icon-allow-overlap": true, "icon-ignore-placement": true, "icon-size": zs(0.95), "text-field": ["get", "t"], "text-font": F, "text-size": 12.5, "text-anchor": "bottom", "text-offset": scOff(0.95, 12.5), "text-max-width": 14, "text-optional": true, "text-padding": 2 }, paint: { "text-halo-width": 2 } }, "wi-new");
  map.addLayer({ id: "wi-sc2", type: "symbol", source: "wi-sc", minzoom: 4, filter: ["==", ["get", "w"], 0], layout: { "icon-image": ["get", "ic"], "icon-anchor": "bottom", "icon-offset": [0, -34], "icon-allow-overlap": false, "symbol-sort-key": ["get", "o"], "icon-size": zs(0.8), "text-field": ["get", "t"], "text-font": F, "text-size": 12, "text-anchor": "bottom", "text-offset": scOff(0.8, 12), "text-max-width": 14, "text-optional": true }, paint: { "text-halo-width": 2, "icon-opacity": fade(1), "text-opacity": fade(1) } }, "wi-new");
  map.addLayer({ id: "wi-mk-lab", type: "symbol", source: "wi-mk", minzoom: 3.4, filter: ["!=", ["get", "sc"], 1], layout: { "text-field": ["get", "t"], "text-font": F, "text-size": 12, "text-variable-anchor": BELOW, "text-radial-offset": rad(12.8, 12), "text-max-width": 12, "text-optional": true, "text-padding": 2, "symbol-sort-key": ["get", "o"] }, paint: { "text-halo-width": 1.8, "text-opacity": fade(1) } }, "wi-tag");
  MY.forEach((id) => { if (map.getLayer(id)) map.moveLayer(id); });
}
function paint() {
  arrowImg(); hatchImg(); iconImgs();
  const m = ["match", ["get", "c"]]; C.pol.forEach((c, i) => { if (i < 7) m.push(i, c); }); m.push(C.pol[7]);
  const P = (l, k, v) => map.setPaintProperty(l, k, v);
  P("wi-pol-fill", "fill-color", m); P("wi-pol-fill", "fill-opacity", C.fo); P("wi-grow", "fill-color", m); P("wi-grow", "fill-opacity", Math.min(0.85, C.fo * 1.5)); P("wi-grow-line", "line-color", C.rt); P("wi-grow-halo", "line-color", C.halo); SPOT.key = null; setTimeout(spot, 0);
  P("wi-pol-line", "line-color", m); P("wi-pol-line", "line-opacity", 0.9); if (map.getLayer("wi-out")) P("wi-out", "circle-color", m);
  P("wi-past", "line-color", C.rtp); P("wi-band-edge", "line-color", C.halo); P("wi-cur-halo", "line-color", C.halo); P("wi-cur", "line-color", ["coalesce", ["get", "col"], C.rt]); P("wi-conn", "line-color", C.ui[1]);
  P("wi-co", "line-color", C.ui[1]); P("wi-new", "line-color", C.rt); P("wi-front", "line-color", C.ui[1]); P("wi-front-lab", "text-color", C.ui[1]); P("wi-front-lab", "text-halo-color", C.labh); P("wi-bt-lab", "text-color", C.lab); P("wi-bt-lab", "text-halo-color", C.labh); P("wi-war", "text-color", C.lab); P("wi-war", "text-halo-color", C.labh); P("wi-bt", "circle-color", C.lab); P("wi-bt", "circle-stroke-color", C.halo); P("wi-dots", "circle-color", C.rtp); P("wi-dots", "circle-stroke-color", C.halo);
  P("wi-wp", "circle-color", C.rt); P("wi-wp", "circle-stroke-color", C.halo); P("wi-mv", "circle-stroke-color", C.rt);
  P("wi-conn-pt", "circle-color", C.ui[1]); P("wi-conn-pt", "circle-stroke-color", C.halo);
  ["wi-pol-lab", "wi-wp-lab", "wi-conn-lab", "wi-mv-lab", "wi-mv-lab0", "wi-tag", "wi-fall-pt", "wi-pg-lab", "wi-mk-lab", "wi-sc", "wi-sc2", "wi-ct0"].forEach((l) => { P(l, "text-color", C.lab); P(l, "text-halo-color", C.labh); });
}
/* Spotlight. While one thing is being watched (an account, or one stop in the playback of a state or a country), everything else on the map
   is drawn faint so the thing watched stands out: other states' colours and names, earlier routes, other border changes, battles and records.
   The states that belong to it (the invading states of an account; the state itself in a state's playback) keep full colour and a heavier
   outline, and only border changes that involve them keep their labels. It ends when the account or stop ends. */
const SPOT = { key: null };
function spot() {
  if (!ready) return;
  const e = A.ev, sp = A.stop, on = !!(e || sp), sis = e ? (e.inv || []) : sp && sp.si != null ? [sp.si] : [];
  const key = (on ? 1 : 0) + "|" + sis.join(",") + "|" + (e ? "e" + e.id : sp ? "s" : "") + "|" + S.base; if (key === SPOT.key) return; SPOT.key = key;
  const P = (l, k, v) => { if (map.getLayer(l)) map.setPaintProperty(l, k, v); }, lit = ["literal", sis.length ? sis : [-9]];
  /* while an account is watched, only the changes chosen by hand as part of it (data/evmv.js) keep their marks; for a state's stop, its own */
  const lk = e ? evMvIdx(e) : null;
  const inS = ["in", ["coalesce", ["get", "si"], -1], lit], inM = lk ? ["in", ["get", "i"], ["literal", lk.length ? lk : [-9]]] : ["any", ["in", ["get", "g"], lit], ["in", ["get", "l"], lit]], has = sis.length > 0 || !!(lk && lk.length);
  P("wi-pol-fill", "fill-opacity", !on ? C.fo : has ? ["case", inS, Math.min(0.8, C.fo * 1.7), C.fo * 0.3] : C.fo * 0.5);
  P("wi-pol-line", "line-opacity", !on ? 0.9 : has ? ["case", inS, 1, 0.3] : 0.45);
  P("wi-grow-hatch", "fill-opacity", !on ? 0.75 : has ? ["case", inS, 0.9, 0.2] : 0.35); P("wi-grow", "fill-opacity", !on ? Math.min(0.85, C.fo * 1.5) : has ? ["case", inS, Math.min(0.85, C.fo * 1.9), C.fo * 0.35] : C.fo * 0.6); P("wi-grow-line", "line-opacity", !on ? 0.85 : has ? ["case", inS, 1, 0.25] : 0.4);
  P("wi-pol-line", "line-width", on && has ? ["interpolate", ["linear"], ["zoom"], 1, ["case", inS, 1.7, 0.5], 5, ["case", inS, 3.2, 1.2]] : ["interpolate", ["linear"], ["zoom"], 1, 0.5, 5, 1.2]);
  P("wi-pol-lab", "text-opacity", polLabOp(!on ? 0.95 : has ? ["case", inS, 1, 0.38] : 0.45));
  P("wi-new", "line-opacity", on && has ? ["*", ["case", inS, 1, e ? 0 : 0.2], NEW_OP] : NEW_OP);
  P("wi-mv", "circle-stroke-opacity", !on ? MVRING_OP : ["*", has ? ["case", inM, 1, e ? 0 : 0.18] : e ? 0 : 0.22, MVRING_OP]);
  ["wi-mv-lab", "wi-mv-lab0"].forEach((l) => P(l, "text-opacity", !on ? MVLAB_OP : has ? ["*", ["case", inM, 1, 0], MVLAB_OP] : 0));
  P("wi-mv-ic", "icon-opacity", !on ? MVIC_OP : ["*", has ? ["case", inM, 1, e ? 0 : 0.15] : e ? 0 : 0.2, MVIC_OP]); P("wi-dots-ic", "icon-opacity", on ? 0.2 : 1);
  P("wi-past", "line-opacity", on ? (e ? 0.06 : 0.12) : 0.5);
  P("wi-dots", "circle-opacity", on ? (e ? 0.08 : 0.18) : 0.95); P("wi-dots", "circle-stroke-opacity", on ? (e ? 0.08 : 0.18) : 1);
  const b = on && e;   /* a stop in a country's playback is about its battles, so they stay bright there */
  P("wi-bt", "circle-opacity", b ? 0.22 : 0.9); P("wi-bt", "circle-stroke-opacity", b ? 0.22 : 1); P("wi-bt-lab", "text-opacity", b ? 0.3 : 1); P("wi-bt-ic", "icon-opacity", b ? 0.25 : 1); P("wi-war", "icon-opacity", on ? 0.25 : 1); P("wi-war", "text-opacity", on ? 0.3 : 1);
  P("wi-rec", "circle-opacity", on ? 0.2 : 0.85); P("wi-rec", "circle-stroke-opacity", on ? 0.2 : 1);
  ["wi-ct0"].forEach((l) => { P(l, "icon-opacity", on ? ["*", 0.3, ["get", "o"]] : ["get", "o"]); P(l, "text-opacity", on ? ["*", 0.3, ["get", "o"]] : ["get", "o"]); });
  P("wi-pi", "circle-opacity", on ? 0.2 : 0.8); P("wi-pi", "circle-stroke-opacity", on ? 0.2 : 1); P("wi-cl", "circle-opacity", on ? 0.15 : 0.6);
  P("wi-pg", "circle-opacity", on ? 0.3 : 1); P("wi-pg", "circle-stroke-opacity", on ? 0.3 : 1); P("wi-pg-lab", "text-opacity", on ? 0.3 : 1);
  P("wi-cur-halo", "line-width", on ? 5 : 4); P("wi-band", "fill-opacity", ["*", ["get", "o"], on ? 1.15 : 1]);
}
function vis() {
  const v = (id, on) => map.setLayoutProperty(id, "visibility", on ? "visible" : "none");
  v("wi-pol-fill", S.pol); v("wi-pol-line", S.pol); v("wi-grow", S.pol); v("wi-grow-hatch", S.pol); v("wi-grow-halo", S.pol); v("wi-grow-line", S.pol); v("wi-pol-lab", S.pol && S.names); v("wi-past", S.past); v("wi-mv", S.mv); v("wi-mv-lab", S.mv); v("wi-mv-lab0", S.mv); v("wi-mv-ic", S.mv); v("wi-bt", S.bt); v("wi-bt-lab", S.bt); v("wi-bt-ic", S.bt); v("wi-war", S.war); v("wi-new", S.pol && S.mv); v("wi-pi", S.pi); ["wi-ct-new", "wi-ct0"].forEach((l) => v(l, S.ct)); v("wi-pg", S.pg); v("wi-pg-lab", S.pg); v("wi-cl", S.cl); v("wi-rec", [0, 1, 2, 3, 4, 5, 6].some((c) => S["rc" + c]));
  /* round fifty-nine: every part of what plays can be switched off on its own (the boxes under "Toggle any part playing" in the right-hand
     panel). Layers the switches above already govern are only turned off here; the others follow their switch. */
  const ruled = new Set(["wi-pol-lab", "wi-mv", "wi-mv-lab", "wi-mv-lab0", "wi-mv-ic", "wi-new", "wi-grow", "wi-grow-hatch", "wi-grow-halo", "wi-grow-line"]);
  TOG.forEach((t) => t[2].forEach((l) => { if (!map.getLayer(l)) return; if (ruled.has(l)) { if (!S[t[0]]) v(l, false); } else v(l, S[t[0]]); }));
  ["wi-conn", "wi-conn-pt", "wi-conn-lab"].forEach((l) => { if (map.getLayer(l)) v(l, S.tConn); });
  ["atlas-tint", "atlas-depth", "atlas-relief"].forEach((l) => { if (map.getLayer(l)) v(l, S.hgt); });
  S.btY = null; if (ready) filters();
}
const TOG = [["tBand", "Moving bodies of people (the shaded bands)", ["wi-band", "wi-band-edge", "wi-band-rim"]], ["tLine", "The line along the middle of each movement", ["wi-cur"]],
  ["tFig", "The group of small figures at the front of each movement", ["wi-fm0", "wi-fm", "wi-head-ic"]], ["tTag", "Titles under the figures", ["wi-tag"]], ["tWp", "Places along a watched route, with their names", ["wi-wp", "wi-wp-lab"]],
  ["tDots", "Dots and badges where accounts took place", ["wi-dots", "wi-dots-ic"]], ["tMvIc", "Icons for changes of border", ["wi-mv-ic"]], ["tMvRing", "Rings where land changed hands", ["wi-mv"]],
  ["tMvLab", "Labels naming who took land from whom", ["wi-mv-lab", "wi-mv-lab0"]], ["tNew", "Newly moved borders traced in a dark line", ["wi-new"]],
  ["tGrow", "Conquests filling in step by step", ["wi-grow", "wi-grow-hatch", "wi-grow-halo", "wi-grow-line"]], ["tOut", "Small outposts, islands and forts held by a state", ["wi-out"]],
  ["tFront", "Earlier outlines of a watched invader, with their years", ["wi-front", "wi-front-lab"]], ["tFall", "States falling, with what happened", ["wi-fall", "wi-fall-line", "wi-fall-pt"]],
  ["tMk", "Battles, sieges and other events along a route, with what happened", ["wi-mk", "wi-mk2", "wi-mk-lab"]], ["tSc", "Small scenes at key places", ["wi-sc", "wi-sc2"]]];
/* how far back earlier routes stay on screen: longer in the deep past, where little else is drawn */
const win = (y) => (y < -3000 ? 1e6 : y < 0 ? 900 : y < 1400 ? 350 : y < 1800 ? 180 : 90);
/* how long a battle's dot stays on the map after its year */
const btWin = (y) => (y < -500 ? 40 : y < 1400 ? 15 : y < 1800 ? 5 : 2);
function btLo(y) { let a = 0, b = BT.length; while (a < b) { const m = (a + b) >> 1; if (BT[m].y[0] < y) a = m + 1; else b = m; } return a; }
/* how long a discovery's mark stays on the map after it was made */
function pgWin(y) { return y < -500 ? 1500 : y < 1400 ? 300 : y < 1800 ? 80 : 25; }
/* battles and armed clashes are handed to the map a few years at a time; the full sets (11,000 and 42,000 points) made every step of the clock slow */
let BTF = null, BTD = 0, CLY = null;
function yearSets(by) {
  if (!BTF) { BTF = BT.map((b) => ptF(b.at, { i: b.bi, y0: b.y[0], y1: b.y[1], n: b.n })); BT.forEach((b) => { BTD = Math.max(BTD, b.y[1] - b.y[0]); }); CLY = {}; CL.forEach((r, i) => { (CLY[r[2]] || (CLY[r[2]] = [])).push(ptF([r[0], r[1]], { i, y: r[2], d: r[5], t: r[4] + (r[4] === 1 ? " armed clash" : " armed clashes") + " here in " + r[2] })); }); }
  if (S.bt) { const lo = by - btWin(by), out = []; let sg = ""; for (let i = btLo(lo - BTD), e = btLo(by + 1); i < e; i++) if (BT[i].y[1] >= lo) { out.push(BTF[i]); sg += i + ","; } put("wi-bt", out, sg); }
  if (S.cl) { const cy = by >= 1989 && by <= 2019 ? by : 0; put("wi-cl", CLY[cy] || [], "y" + cy); }
}
/* dated records sorted by first and last year, so the map is only asked to re-filter them when one actually appears or drops out */
const RY0 = REC.map((r) => r[3]).filter((v) => v != null).sort((a, b) => a - b), RY1 = REC.map((r) => (r[4] == null ? 9999 : r[4])).sort((a, b) => a - b);
const cntLE = (arr, v) => { let a = 0, b = arr.length; while (a < b) { const m = (a + b) >> 1; if (arr[m] <= v) a = m + 1; else b = m; } return a; };
const PGS = ENTS.filter(isPG);
function filters() {
  const y = S.year, all = S.mode === "all" && !A.ev, cur = all ? Object.keys(H.act).filter((id) => H.act[id].el < H.act[id].dur) : A.ev ? [A.ev.id] : [];
  const tn = performance.now(), due = !S.playing || tn - (H.lastP || 0) > 300, act = all ? Object.keys(H.act) : cur, sig = cur.join() + "|" + act.join() + "|" + S.lgV;
  if (sig !== S.fsig || (due && y !== S.fy)) {
    S.fsig = sig; S.fy = y; H.lastP = tn;
    /* named by id, so the map is only asked again when a route actually joins or leaves the border data */
    const w0 = y - win(y);
    filt("wi-past", ["in", ["get", "id"], ["literal", EV.filter((e) => e.y[0] <= y && e.y[1] >= w0 && cur.indexOf(e.id) < 0 && !evOff(e)).map((e) => e.id)]]);
    filt("wi-dots", ["in", ["get", "id"], ["literal", EV.filter((e) => e.y[0] <= y && act.indexOf(e.id) < 0 && !evOff(e)).map((e) => e.id)]]);
  }
  const by = Math.floor(y);
  if (by !== S.btY && (!S.playing || tn - (H.lastF || 0) > 300)) {
    S.btY = by; H.lastF = tn; yearSets(by); cities(by);
    const pg = ["in", ["get", "id"], ["literal", PGS.filter((n) => n.y <= by && (n.y2 || n.y) + pgWin(n.y) >= by).map((n) => n.id)]];
    filt("wi-pg", pg); filt("wi-pg-lab", pg); filt("wi-war", ["all", ["<=", ["get", "y0"], by], [">=", ["get", "y1"], by]]);
    const py = by < 1992 || by > 2022 ? 0 : by; filt("wi-pi", ["all", ["<=", ["get", "y"], py], [">=", ["get", "y"], py - 1]]);
    /* the 22,000 dated records: re-filtered only when the border data in view changes, and no more than about once a second while playing */
    const cats = [0, 1, 2, 3, 4, 5, 6].filter((c) => S["rc" + c]), rs = cats.join("") + ":" + cntLE(RY0, by) + ":" + cntLE(RY1, by - btWin(by) - 1);
    if (rs !== S.rsig && (!S.playing || tn - (H.lastR || 0) > 900)) { S.rsig = rs; H.lastR = tn; filt("wi-rec", ["all", ["in", ["get", "c"], ["literal", cats]], ["<=", ["get", "y0"], by], [">=", ["get", "y1"], by - btWin(by)]]); }
    else if (rs !== S.rsig) S.btY = null;
    fortSpans(by);
  }
}

/* ---------- time ---------- */
const SEG = [[-300000, 0], [-10000, 0.045], [-3500, 0.08], [-500, 0.17], [500, 0.30], [1400, 0.45], [1800, 0.66], [1900, 0.78], [2030, 1]];
const TW = 6400;
function xOf(y) { y = clamp(y, SEG[0][0], 2030); for (let i = 1; i < SEG.length; i++) if (y <= SEG[i][0]) return TW * (SEG[i - 1][1] + (SEG[i][1] - SEG[i - 1][1]) * (y - SEG[i - 1][0]) / (SEG[i][0] - SEG[i - 1][0])); return TW; }
function yOf(x) { const f = clamp(x / TW, 0, 1); for (let i = 1; i < SEG.length; i++) if (f <= SEG[i][1]) return SEG[i - 1][0] + (SEG[i][0] - SEG[i - 1][0]) * (f - SEG[i - 1][1]) / (SEG[i][1] - SEG[i - 1][1]); return 2030; }
/* The year on the timeline and the map are moved together. While playing, a new year is only taken up (soft) once the map has finished
   drawing the last one, so at high speeds the timeline cannot run ahead of what the map shows; the clock waits for it (see frame). */
function setYear(y, keep, soft) {
  const t = performance.now();
  if (soft && S.playing) { const busy = !map.isSourceLoaded("wi-pol") || !map.isSourceLoaded("wi-rec"); if (t - H.lastB < 110 || (busy && t - H.lastB < 1500)) return; }
  S.year = Math.min(y, NOW);
  H.lastB = t; borders(S.year); grow(S.year); S.mvr = moves(S.year);
  H.lastP = H.lastF = H.lastR = 0; filters();
  $("#tlYear").textContent = fy(S.year);
  const r = eraOf(S.year); if (S.era !== r) { S.era = r; $("#tlEra").innerHTML = "The world at this time: <b>" + esc(r.t) + "</b>"; $$(".era").forEach((el) => el.classList.toggle("cur", el.dataset.id === r.id)); }
  const x = xOf(S.year), sc = $("#tlScroll"); $("#tlCur").style.transform = "translateX(" + x + "px)";
  if (!keep && (x < sc.scrollLeft + 60 || x > sc.scrollLeft + sc.clientWidth - 60)) sc.scrollLeft = x - sc.clientWidth * 0.4;
}

/* ---------- one invasion at a time: the route grows stop by stop ---------- */
const evDur = (e) => clamp(4200 + 1900 * e.nseg, 9000, 30000);
function drawCur(e, p) {
  const g = p * e.nseg; let acc = 0; const lines = [], wps = [], heads = [], bands = [], rows = []; let year = e.y[0], lastNote = null, reached = 0; const seen = {};
  const qs = []; let mh = null, legT = 0, legI = 0;
  e.tracks.forEach((t, ti) => {
    const n = Math.max(1, t.length - 1), q = clamp(g - acc, 0, n); acc += n;
    if (g < acc - n) return; qs[ti] = q;
    const co = trackCoords(t, q), seq = isSeq(e); if (!seq) { const f = lineF(co, { col: shade(KCOL[evKind(e)] || KCOL.conquest, 0.15) }); if (f) lines.push(f); routeGeo(e, t, q, 0, bands); }
    for (let i = 0; i < t.length && i <= q + 1e-6; i++) { const key = t[i].lng + "," + t[i].lat; if (!seen[key]) { seen[key] = 1; wps.push(ptF([t[i].lng, t[i].lat], { n: seq && t[i].note ? t[i].name + ": " + t[i].note : t[i].name, o: reached })); if (seq) heads.push(ptF([t[i].lng, t[i].lat], { b: 0, ic: "wi-f-ancient-ruins-s", id: e.id })); } reached++; lastNote = t[i]; }
    if ((g < acc && g >= acc - n) || (p >= 1 && ti === e.tracks.length - 1)) { legT = ti; legI = Math.max(0, Math.min(t.length - 1, Math.floor(q + 1e-6))); }
    if (g < acc && g >= acc - n) { const i = Math.min(t.length - 2, Math.floor(q)), fr = q - i; if (t.length > 1) year = t[i].y + (t[i + 1].y - t[i].y) * fr; else year = t[0].y; }
    if (!seq && co.length > 1 && q > 0.02) mh = ptF(co[co.length - 1], headProps(e, t, Math.floor(q - 1e-6), co, bearing(co[co.length - 2], co[co.length - 1])));
  });
  if (mh) heads.push(mh);   /* one group of figures for the account, on the strand now moving (round sixty-three) */
  if (p >= 1) year = Math.max(year, Math.min(e.y[1], NOW));
  if (A.cap != null && e === A.ev) year = Math.min(year, A.cap);
  const tn = performance.now();
  if (p >= 1 || reached !== A.wp || tn - (A.lastD || 0) >= ROUTE_MS) { A.lastD = tn; put("wi-cur", lines); put("wi-head", heads); putRoutes(bands); put("wi-wp", wps, e.id + ":" + wps.length);
    /* the account's title rides under its figure (round fifty-nine), on the leading head only */
    const hd = heads.length ? heads[heads.length - 1].geometry.coordinates : null; put("wi-tag", hd ? [ptF(hd, { t: e.t, o: e.y[0], id: e.id })] : [], hd ? e.id + "@" + hd[0].toFixed(1) + "," + hd[1].toFixed(1) : ""); }
  const mk = [], sc = []; markFeats(e, (ti, si) => qs[ti] != null && si <= qs[ti] + 1e-6, year, true, mk, sc);
  put("wi-mk", mk, mk.map((f) => f.properties.o + ":" + f.properties.age + f.properties.sc).join(",") + "|" + e.id); put("wi-sc", sc, sc.map((f) => f.properties.o).join(",") + "|" + e.id);
  if (lastNote) e._now = lastNote;
  if (reached !== A.wp) {
    A.wp = reached;
    $("#dock .s-n").innerHTML = lastNote ? "<b>" + esc(fy(lastNote.y)) + " &middot; " + esc(lastNote.name) + (lastNote.note ? ".</b> " + esc(lastNote.note) : "</b>") : "";
    camLeg(e, legT, legI, false);
  }
  if (p >= 1 && !A.camEnd) { A.camEnd = true; camLeg(e, 0, 0, true); }
  if (Math.abs(year - S.year) >= 1 || p >= 1) setYear(Math.round(year), false, p < 1);
  falls([e], year);
}
/* the note at the top while accounts run one after another: it can be pulled up to its title line and let down again, and stays as
   it was left for the accounts that follow */
const DOCKB = '<button class="bx" title="Close this note">&times;</button><button class="bu" title="Pull this note up to its title, or let it down again"></button>';
function dockOn(d, open) {
  const set = () => { d.classList.toggle("min", !!S.dockMin); const b = d.querySelector(".bu"); if (b) { b.innerHTML = S.dockMin ? "&#9662;" : "&#9652;"; b.dataset.tip = b.title = S.dockMin ? "Let this note down again" : "Pull this note up to its title"; } };
  set(); d.classList.add("on");
  d.onclick = (ev) => { if (ev.target.classList.contains("bx")) { pause(); S.queue = null; clearShown(); d.classList.remove("on"); return; } if (ev.target.classList.contains("bu")) { S.dockMin = !S.dockMin; set(); return; } open(); };
}
function showDock(e) {
  const d = $("#dock");
  d.innerHTML = DOCKB + '<div class="s-y">' + esc(fspan(e.y[0], e.y[1])) + " &middot; " + esc(e.a) + " &rarr; " + esc(e.d) + '</div><div class="s-h">' + esc(e.t) + "</div>" + (S.queue && S.queue.indexOf(e) >= 0 ? '<div class="s-y">' + esc(S.qlab) + ": " + (S.queue.indexOf(e) + 1) + " of " + S.queue.length + "</div>" : "") + '<div class="s-w"><b style="font-weight:400;color:var(--accent-hi)">Why:</b> ' + esc(e.why) + "</div>" + (A.cap != null && e === A.ev ? '<div class="s-y" style="margin-top:4px">This went on until ' + esc(fy(Math.min(e.y[1], NOW))) + ". The timeline holds at " + esc(fy(A.cap)) + " so that what happened in between is not skipped.</div>" : "") + '<div class="s-n"></div><div class="s-m">Open the full account &rsaquo;</div>';
  d.insertAdjacentHTML("beforeend", '<div class="s-x">Only this account and the land of its invading side are in full colour, and only the changes of border chosen as part of this account keep their marks; land those changes gave spreads out from the route. The rest of the world in these years is shown pale for context: other states, their own changes of border and other accounts are not part of this one. The &times; stops it and clears the map.</div>');
  dockOn(d, () => { pause(); openNode(e.id); });
}
/* show one invasion by itself (used by the one-by-one mode, and whenever an account is opened) */
/* the account that follows the one on screen: the next in time, or the next in the list being played for one country */
function nextEv() { if (S.queue) { const i = S.queue.indexOf(A.ev || A.stop); return i >= 0 && i < S.queue.length - 1 ? S.queue[i + 1] : null; } return A.ev && A.ev.i < EV.length - 1 ? EV[A.ev.i + 1] : null; }
function playList(list, label, keep) { if (!list.length) return; setProj("mercator"); setMode("major"); S.queue = list; S.qlab = label; if (!keep || !wide()) closeDet(true); S.playing = true; $("#tlPlay").innerHTML = "&#10073;&#10073; Pause"; startItem(list[0]); }
const startItem = (x) => (x.type === "stop" ? startStop(x) : startEvent(x));
/* a stop in a country's playback that is not a written account: a war from the list, or the battles of one period. The map holds on the
   country and the years run across the stop, so its battles come up as dots. */
function startStop(sp) {
  clearConn(); clearCur(); clearAll();
  A.stop = sp; A.sEl = 0; A.sDur = clamp(4500 + 350 * sp.nb, 5500, 11000); S.free = false;
  const d = $("#dock"), qi = S.queue ? S.queue.indexOf(sp) : -1;
  d.innerHTML = DOCKB + '<div class="s-y">' + esc(fspan(sp.y[0], sp.y[1])) + '</div><div class="s-h">' + esc(sp.t) + "</div>" + (qi >= 0 ? '<div class="s-y">' + esc(S.qlab) + ": " + (qi + 1) + " of " + S.queue.length + "</div>" : "") + '<div class="s-w">' + esc(sp.s) + "</div>" + (sp.go ? '<div class="s-m">Open the full entry &rsaquo;</div>' : "");
  dockOn(d, () => { if (sp.go) { pause(); openNode(sp.go); } });
  spot(); setYear(sp.y[0]); if (!frameOn(sp.box, 1300) && sp.at) map.flyTo({ center: sp.at, zoom: 1.8, padding: pad(), duration: 1300 }); kick();
}
function startEvent(e) {
  if (S.queue && S.queue.indexOf(e) < 0) S.queue = null;
  clearConn(); clearAll(); A.stop = null;
  A.ev = e; A.el = 0; A.dur = evDur(e); A.done = false; A.hold = 0; A.wp = -1; S.free = false; A.run = true;
  /* in the one-by-one run, an account that goes on long after the next one begins (a migration of thousands of years) holds the clock at
     the next one's start, so the years do not leap ahead and skip what lies between; opened by itself it runs its full span */
  const nx0 = !S.queue && e.i < EV.length - 1 ? EV[e.i + 1] : null;
  A.cap = S.playing && S.mode === "major" && nx0 && e.y[1] > nx0.y[0] + 400 ? Math.max(e.y[0], nx0.y[0]) : null;
  showDock(e); setYear(e.y[0]);
  A.camEnd = false; camLeg(e, 0, 0, false);
  $$(".ev").forEach((el) => el.classList.toggle("cur", el.dataset.id === e.id)); majInView(); $$("#ilist .li").forEach((el) => el.classList.toggle("cur", el.dataset.id === e.id));
  const cur = $("#ilist .li.cur"), il = $("#ilist"); if (cur && S.playing) il.scrollTop = cur.offsetTop - il.offsetTop - il.clientHeight / 2 + 20;
  spot(); kick();
}
function clearCur() { A.ev = null; A.stop = null; spot(); ["wi-cur", "wi-wp", "wi-head", "wi-band", "wi-tag", "wi-fall", "wi-fall-pt", "wi-mk", "wi-sc"].forEach((s) => { if (map.getSource(s)) put(s, []); }); $("#dock").classList.remove("on"); $$(".ev.cur").forEach((el) => el.classList.remove("cur")); }

/* ---------- all of history: the years run forward and every invasion under way is drawn together ---------- */
const PACE = [[-10000, 6000], [STATES_FROM, 660], [-800, 40], [500, 14], [1400, 10], [1800, 4], [1900, 2], [1e9, 1.2]];   // years per second at normal speed
const pace0 = (y) => PACE.find((p) => y < p[0])[1];
/* Even pace: the years go by at a rate set by how much is changing on the map, so that about the same amount of change passes each second.
   What counts: a border change from the border data (1), the start of an account (3, its routes are drawn), the start of a war (1) and a
   battle (a quarter). The count per year is averaged over the 25 years either side, because the border data is a series of snapshots and
   its changes pile up in the snapshot years. The whole run from the first states to today takes the same time as at the set rates;
   only where the time is spent differs. Before the first states it uses the set rates. */
const EVEN = (() => {
  const n = NOW - STATES_FROM + 2, raw = new Float32Array(n), add = (y, w) => { if (y > STATES_FROM && y <= NOW) raw[Math.round(y) - STATES_FROM] += w; };
  MV.forEach((m) => { if (mvReal(m)) add(m[0], 1); }); EV.forEach((e) => add(e.y[0], 3)); WARS.forEach((w) => add(w.y[0], 1)); BT.forEach((b) => add(b.y[0], 0.25));
  const cum = new Float64Array(n + 1); for (let i = 0; i < n; i++) cum[i + 1] = cum[i] + raw[i];
  const H = 25, FLOOR = 0.12, dens = new Float32Array(n); let sum = 0, t0 = 0;
  for (let i = 0; i < n; i++) { const a = Math.max(0, i - H), b = Math.min(n, i + H + 1); dens[i] = (cum[b] - cum[a]) / (b - a) + FLOOR; sum += dens[i]; t0 += 1 / pace0(i + STATES_FROM); }
  return { dens, k: sum / t0 };
})();
const evenPace = (y) => (y < STATES_FROM ? pace0(y) : EVEN.k / EVEN.dens[clamp(Math.round(y) - STATES_FROM, 0, EVEN.dens.length - 1)]);
const pace = (y) => (S.even && S.mode === "all" ? evenPace(y) : pace0(y));
const allDur = (e) => clamp((e.y[1] - e.y[0] + 1) / pace(e.y[0]) * 1000, 6000, 24000);
const linger = (y) => Math.max(2, pace(y) * 5);
function clearAll() { H.act = {}; H.fin = {}; if (ready) { put("wi-tag", []); put("wi-mk", []); put("wi-sc", []); } $("#feed").innerHTML = ""; }
function seekAll(y) {       // put the all-at-once view at a year: whatever began before it is treated as already drawn
  clearCur(); clearAll(); H.year = y;
  /* an account still under way in that year is drawn as far as that year has brought it (the share of its years gone by), not as
     finished: before round one hundred and ten a jump into the middle of an account drew it complete, as if it had snapped to its end */
  EV.forEach((e) => { if (e.y[0] < y) { if (e.y[1] + linger(y) >= y) { const d = allDur(e), f = (y - e.y[0]) / (Math.min(e.y[1], NOW) - e.y[0] + 1); H.act[e.id] = f < 1 ? { el: f * d, dur: d } : { el: 1e9, dur: 1 }; } else H.fin[e.id] = 1; } });
  setYear(Math.floor(y), true); drawAll(0); feed();
}
function drawAll(dt, force) {
  const y = H.year, lines = [], heads = [], tags = [], bands = [], rows = [], mks = [], scs = []; let changed = false;
  EV.forEach((e) => { if (e.y[0] <= y && !H.act[e.id] && !H.fin[e.id]) { H.act[e.id] = { el: 0, dur: allDur(e) }; changed = true; } });
  Object.keys(H.act).forEach((id) => {
    const e = N[id], a = H.act[id]; const was = a.el < a.dur; a.el += dt * S.speed; const p = clamp(a.el / a.dur, 0, 1); if (was && p >= 1) changed = true;
    if (p >= 1 && y > e.y[1] + linger(y)) { delete H.act[id]; H.fin[id] = 1; changed = true; return; }
    if (evOff(e)) return;   /* its row in the key is switched off */
    let head = null;
    if (p >= 1) { tags.push(ptF(e.at, { t: e.t, o: e.y[0], id })); markFeats(e, () => true, y, false, mks, scs); return; }     // once drawn, a route settles into the thin line of earlier invasions; its name stays while it lasts
    if (isSeq(e)) { tags.push(ptF(e.at, { t: e.t, o: e.y[0], id })); markFeats(e, (ti, si) => si <= p * Math.max(1, e.tracks[ti].length - 1) + 1e-6, y, false, mks, scs); return; }
    e.tracks.forEach((t) => { const co = trackCoords(t, p * Math.max(1, t.length - 1)); const f = lineF(co, { col: shade(KCOL[evKind(e)] || KCOL.conquest, 0.15) }); if (f) lines.push(f); routeGeo(e, t, p * Math.max(1, t.length - 1), 0, bands); if (co.length > 1) { const li = Math.floor(p * Math.max(1, t.length - 1) - 1e-6); if (!S.lg["f:" + legIcon(e, t, li).slice(5, -2)]) heads.push(ptF(co[co.length - 1], headProps(e, t, li, co, bearing(co[co.length - 2], co[co.length - 1])))); if (!head) head = co[co.length - 1]; } else if (!head) head = co[0]; });
    const qq = e.tracks.map((t) => p * Math.max(1, t.length - 1)); markFeats(e, (ti, si) => si <= qq[ti] + 1e-6, y, false, mks, scs);
    { const t0 = e.tracks[0], q0 = Math.floor(clamp(qq[0], 0, t0.length - 1)); e._now = t0[q0]; }
    tags.push(ptF(head || e.at, { t: e.t, o: e.y[0], id }));
  });
  const tn = performance.now();
  if (force || changed || !S.playing || tn - (H.lastD || 0) >= ROUTE_MS) { H.lastD = tn; put("wi-cur", lines); put("wi-head", heads); putRoutes(bands); }
  if (force || changed || !S.playing || tn - (H.lastT || 0) >= TAG_MS) { put("wi-mk", mks, mks.map((f) => f.properties.id + f.properties.o + ":" + f.properties.age + f.properties.sc).join(","));; put("wi-sc", scs, scs.map((f) => f.properties.id + f.properties.o).join(",")); }
  if (force || changed || !S.playing || tn - (H.lastT || 0) >= TAG_MS) { H.lastT = tn; put("wi-tag", tags, tags.map((f) => f.properties.id + "@" + f.geometry.coordinates[0].toFixed(1) + "," + f.geometry.coordinates[1].toFixed(1)).join("|")); }
  if (changed) { filters(); feed(); }
  falls(Object.keys(H.act).map((id) => N[id]), y);
}
/* round fifty-nine: the list is rebuilt many times a second while history plays, so a click could land on a row or button that had just
   been replaced and be lost. One listener on the box itself acts on the press, whatever was drawn since. */
function feedWire(f) {
  if (f._wired) return; f._wired = true;
  f.addEventListener("pointerdown", (ev) => {
    const t = ev.target.closest ? ev.target : ev.target.parentElement; if (!t) return;
    if (t.closest(".fmin")) { ev.preventDefault(); ev.stopPropagation(); S.feedMin = !S.feedMin; f.classList.toggle("min", S.feedMin); const bt = f.querySelector(".fmin"); if (bt) { bt.innerHTML = S.feedMin ? "&#9660;" : "&#9650;"; bt.dataset.tip = bt.title = S.feedMin ? "Pull this list down" : "Pull this list up out of the way"; } if (!S.feedMin) feed(); return; }
    const b = t.closest("[data-b]"); if (b) { const n = BT[+b.dataset.b]; pause(); S.free = true; map.flyTo({ center: n.at, zoom: Math.max(map.getZoom(), 4.2), duration: 1000 }); battlePopup(n.bi); return; }
    const e = t.closest(".fe"); if (e) { pause(); openEvent(N[e.dataset.id], true); return; }
    const m = t.closest(".fm[data-m]"); if (m) { const mm = MV[+m.dataset.m]; pause(); S.free = true; map.flyTo({ center: [mm[3], mm[4]], zoom: Math.max(map.getZoom(), 3.6), duration: 1000 }); movePopup(+m.dataset.m); }
  });
}
function feed() {
  const f = $("#feed"); if (S.mode !== "all" || A.ev) { f.classList.remove("on"); return; }
  /* pulled up, only its heading changes while history plays, so the button stays under the pointer */
  if (S.feedMin && f.classList.contains("on") && f.querySelector(".fmin")) { f.classList.add("min"); const fh = f.querySelector(".fh"); if (fh) fh.textContent = "Under way in " + fy(S.year); return; }
  const act = Object.keys(H.act).map((id) => N[id]).sort((a, b) => b.y[0] - a.y[0]);
  let h = '<button class="fmin" type="button" title="' + (S.feedMin ? "Pull this list down" : "Pull this list up out of the way") + '">' + (S.feedMin ? "&#9660;" : "&#9650;") + '</button><div class="fh">Under way in ' + esc(fy(S.year)) + '</div><div class="fbody">';
  h += act.length ? act.map((e) => '<div class="fe' + (H.act[e.id].el >= H.act[e.id].dur ? " old" : "") + '" data-id="' + e.id + '"><i>' + esc(fspan(e.y[0], e.y[1])) + "</i><b>" + esc(e.t) + "</b><span>" + esc(e.why) + "</span></div>").join("") : '<div class="mute" style="font-size:12.4px;margin-bottom:8px">No invasion with a written account in these years yet.</div>';
  if (S.mvr && S.year >= STATES_FROM) { const rows = []; for (let i = S.mvr[1] - 1; i >= S.mvr[0] && rows.length < 7; i--) { const m = MV[i]; const wb = mvBrief(i, 230) || mvWhy(i).s || ""; rows.push('<div class="fm" data-m="' + i + '"><i>' + esc(fy(m[0])) + "</i><b>" + esc(mvShort(m)) + "</b> <span class=\"mute\">(about " + num(r2(m[5])) + " km&sup2;)</span>" + (wb ? "<u>" + esc(wb) + "</u>" : "") + "</div>"); } if (rows.length) h += '<div class="fh" style="margin-top:10px">Land Changing Hands</div>' + rows.join(""); }
  if (S.bt) { const y = Math.round(S.year), a = btLo(y - (y < 1400 ? 5 : 1)), b = btLo(y + 1); if (b > a) { h += '<div class="fh" style="margin-top:10px">Battles ' + (y < 1400 ? "in the Five Years to " : "in ") + esc(fy(y)) + (b - a > 8 ? " (8 of " + (b - a) + ")" : "") + "</div>"; for (let i = b - 1; i >= a && i > b - 9; i--) h += '<div class="fm" data-b="' + i + '">' + esc(BT[i].n) + (BT[i].d[5] ? ' <span class="mute">' + esc(BT[i].d[5].split("; ")[0]) + "</span>" : "") + "</div>"; } }
  f.innerHTML = h + "</div>"; f.classList.add("on"); f.classList.toggle("min", !!S.feedMin);
  feedWire(f);
}

/* ---------- the clock ---------- */
/* The clock holds while the basemap's own pictures are still loading (round fifty-eight: in recent years, zoomed in on one account, the
   events ran ahead of the ground under them). It waits at most 8 seconds at a time, so a slow or failed tile never stops the run; a line
   at the bottom of the map says it is waiting. The map's own layers (wi-*) are not counted: they change every frame. */
const BASESRC = ["base", "plate-base", "hillshade", "labels", "osm", "outline-dem", "sea-dem", "boundaries", "outline-night-lights", "outline-wood-paint", "outline-wood-photo", "terrain-dem"];
function baseBusy() { for (const id of BASESRC) { try { if (map.getSource(id) && !map.isSourceLoaded(id)) return true; } catch (e) {} } return false; }
let ldgOn = false;
function loadNote(on) { if (on === ldgOn) return; ldgOn = on; let el = $("#ldg"); if (!el) { el = document.createElement("div"); el.id = "ldg"; el.textContent = "Waiting for the map to load\u2026"; document.body.appendChild(el); } el.classList.toggle("on", on); }
function frame(now) {
  A.raf = 0; const raw = now - A.last; let dt = Math.min(300, raw); A.last = now;
  if (S.playing || (A.ev && !A.done && A.run)) { if (baseBusy()) { if (!A.w0) A.w0 = now; if (now - A.w0 < 8000) { dt = 0; loadNote(true); } else loadNote(false); } else { A.w0 = 0; loadNote(false); } } else loadNote(false);
  if (A.stop) {
    if (S.playing) { A.sEl += dt * S.speed; const sp = A.stop, yy = Math.round(sp.y[0] + (sp.y[1] - sp.y[0]) * clamp(A.sEl / A.sDur, 0, 1)); if (yy !== S.year) setYear(yy, false, true); if (A.sEl > A.sDur + 2200) { const nx = nextEv(); if (nx) startItem(nx); else { pause(); S.queue = null; } } }
    if (A.stop && S.playing) A.raf = requestAnimationFrame(frame);
    return;
  }
  if (S.mode === "all" && !A.ev) {
    if (S.playing) { const rate = pace(H.year) * S.speed; if (H.year - S.year < Math.max(1.5, rate * 0.35)) H.year += rate * dt / 1000; if (H.year >= NOW) { H.year = NOW; pause(); } const fl = Math.floor(H.year); if (fl !== S.year) { const before = S.mvr && S.mvr.join(); setYear(fl, false, true); if (S.mvr && S.mvr.join() !== before) feed(); else { const fh = $("#feed .fh"); if (fh) fh.textContent = "Under way in " + fy(S.year); } } }
    drawAll(S.playing ? dt : 0);
    if (S.playing) A.raf = requestAnimationFrame(frame);
    return;
  }
  if (A.ev) {
    if (!A.done && A.run) { A.el += dt * S.speed; const p = clamp(A.el / A.dur, 0, 1); drawCur(A.ev, p); if (p >= 1) { A.done = true; A.hold = 0; } }
    else if (S.playing && S.mode === "major") { A.hold += dt * S.speed; if (A.hold > 3500) { const nx = nextEv(); if (nx) startItem(nx); else { pause(); S.queue = null; } } }
  }
  if (A.ev && ((!A.done && A.run) || (S.playing && S.mode === "major"))) A.raf = requestAnimationFrame(frame);
}
/* round sixty-four: the sounds made for movements (round sixty-two) were removed at the user's request. */
function kick() { A.last = performance.now(); if (!A.raf) A.raf = requestAnimationFrame(frame); }
function play() {
  S.playing = true; $("#tlPlay").innerHTML = "&#10073;&#10073; Pause"; if (!wide()) closeDet(true); clearConn(); if (pop) pop.remove();
  if (S.mode === "all") { const y = A.ev ? A.ev.y[0] : S.year >= NOW ? -70000 : S.year; if (A.ev || !Object.keys(H.act).length && !Object.keys(H.fin).length || S.year >= NOW) seekAll(y); H.year = Math.max(H.year, S.year); kick(); return; }
  if (A.stop) { kick(); return; }
  if (!A.ev) startEvent(EV.find((e) => e.y[0] >= S.year) || EV[0]); else if (A.done && nextEv()) startItem(nextEv()); else { A.run = true; showDock(A.ev); kick(); }
}
function pause() { S.playing = false; loadNote(false); $("#tlPlay").innerHTML = "&#9654; Play"; if (ready) { H.lastB = 0; borders(S.year); grow(S.year); S.mvr = moves(S.year); S.btY = null; filters(); } }
function step(d) {
  if (S.mode === "all") { const y = S.year; const e = d > 0 ? EV.find((x) => x.y[0] > y) : EV.slice().reverse().find((x) => x.y[0] < y - 1); if (e) { const was = S.playing; seekAll(e.y[0]); setYear(e.y[0]); if (was) kick(); else { H.year = e.y[0] + 0.01; drawAll(0, true); } } return; }
  /* stepping back or forward keeps the map as it was: paused stays paused (round fifty-nine), showing the start of the account */
  const was = S.playing, held = () => { if (!was) { A.run = false; if (A.ev) drawCur(A.ev, 0); } };
  if (S.queue && (A.ev || A.stop)) { const qi = S.queue.indexOf(A.ev || A.stop) + d; if (qi >= 0 && qi < S.queue.length) { startItem(S.queue[qi]); held(); } return; }
  const i = A.ev ? A.ev.i + d : Math.max(0, EV.findIndex((e) => e.y[0] >= S.year)); startEvent(EV[clamp(i, 0, EV.length - 1)]); held();
}
let gyT = 0, gyNext = null;
function goYearNow(y, keep) { if (S.mode === "all") { seekAll(y); if (!keep) setYear(y); } else { clearCur(); setYear(y, keep); } }
function goYear(y, keep) {
  pause(); clearConn(); y = clamp(Math.round(y), -70000, NOW);
  S.year = y; $("#tlYear").textContent = fy(y); $("#tlCur").style.transform = "translateX(" + xOf(y) + "px)";
  if (gyT) { gyNext = [y, keep]; return; }
  goYearNow(y, keep);
  gyT = setTimeout(function tick() { if (gyNext) { const n = gyNext; gyNext = null; goYearNow(n[0], n[1]); gyT = setTimeout(tick, 90); } else gyT = 0; }, 90);
}
function setMode(m, quiet) {
  if (S.mode === m && !quiet) return; const y = S.year; pause(); S.mode = m;
  $("#mAll").classList.toggle("on", m === "all"); $("#mMajor").classList.toggle("on", m === "major"); if (S.baseH) tlFit();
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
function bfs(a, b, mode) {     // mode: "out" follows cause to effect, "any" either way. The cheapest chain wins: few steps, small jumps in time, and no detour through a state, country or battle when a written account will do.
  const cost = (u, v) => { const t = N[v].type, hub = t === "st" || t === "bt" || t === "rc" ? 0.5 : t === "co" || N[v].c ? 0.8 : 0; const pa = N[u].at, pb = N[v].at, far = Array.isArray(pa) && Array.isArray(pb) && t !== "co" && !N[v].c && N[u].type !== "co" && !N[u].c ? Math.min(0.9, Math.hypot((pa[0] - pb[0]) * Math.cos(((pa[1] + pb[1]) / 2) * 0.01745), pa[1] - pb[1]) / 110) : 0; return 1 + far + (v === b ? 0 : hub) + Math.min(1.2, Math.abs(N[u].year - N[v].year) / 1200) * (t === "co" || N[v].c || N[u].type === "co" || N[u].c ? 0 : 1); };
  const dist = {}, prev = {}, heap = [[0, a]]; dist[a] = 0; prev[a] = null;
  const push = (x) => { heap.push(x); let i = heap.length - 1; while (i > 0) { const p = (i - 1) >> 1; if (heap[p][0] <= heap[i][0]) break; const t = heap[p]; heap[p] = heap[i]; heap[i] = t; i = p; } };
  const pop = () => { const top = heap[0], last = heap.pop(); if (heap.length) { heap[0] = last; let i = 0; for (;;) { const l = 2 * i + 1, r = l + 1; let m = i; if (l < heap.length && heap[l][0] < heap[m][0]) m = l; if (r < heap.length && heap[r][0] < heap[m][0]) m = r; if (m === i) break; const t = heap[m]; heap[m] = heap[i]; heap[i] = t; i = m; } } return top; };
  while (heap.length) {
    const [d, u] = pop(); if (d > dist[u]) continue; if (u === b) break;
    const go = (v, how, fwd, loc) => { if (loc && mode === "out") return; const nd = d + cost(u, v) + (loc ? 0.4 : 0); if (dist[v] === undefined || nd < dist[v]) { dist[v] = nd; prev[v] = { u, how, fwd }; push([nd, v]); } };
    (OUT[u] || []).forEach((l) => go(l.to, l.how, true, l.loc));
    if (mode !== "out") (INN[u] || []).forEach((l) => go(l.from, l.how, false, l.loc));
  }
  if (dist[b] === undefined) return null;
  const steps = []; let v = b; while (prev[v]) { steps.unshift({ from: prev[v].u, to: v, how: prev[v].how, fwd: prev[v].fwd }); v = prev[v].u; }
  return steps;
}
function tree(id, dir) {       // everything downstream (or upstream) of one node; states are left out so the thread stays readable
  const seen = {}; seen[id] = 1; const out = []; let layer = [id], depth = 0;
  while (layer.length && depth < 12) { const next = []; depth++; layer.forEach((u) => ((dir === "out" ? OUT[u] : INN[u]) || []).forEach((l) => { const v = l.to || l.from; if (!l.loc && !seen[v] && N[v].type !== "st" && N[v].type !== "bt" && N[v].type !== "co" && !N[v].c) { seen[v] = 1; out.push({ id: v, par: u, how: l.how, depth }); next.push(v); } })); layer = next; }
  return out;
}

/* ---------- search ---------- */
const ALIAS = [];
Object.keys(N).forEach((id) => { const n = N[id], lo = n.type === "bt" || n.type === "rc", t0 = n.title.replace(/\s*\(.*?\)/g, ""), names = [n.title, t0, t0.replace(/^the /i, "")].concat(n.al || []).filter((x, i, arr) => arr.indexOf(x) === i); names.forEach((s) => { const k = norm(s); if (k.length > 1 && !(lo && k.length < 7)) ALIAS.push({ k, id, lo, pri: n.type === "en" ? 3 : n.type === "co" ? 2.5 : n.type === "ev" ? 2 : n.type === "war" ? 1.5 : n.type === "era" ? 1 : n.type === "bt" ? -1 : n.type === "rc" ? -2 : 0, main: s === n.title }); }); });
ALIAS.sort((a, b) => b.k.length - a.k.length || b.pri - a.pri);
/* whole names found in a sentence. Battles and single records are only looked for when the written accounts, states and countries give fewer than two. */
function mentions(q) {
  const scan = (lo) => { let s = " " + norm(q) + " "; const found = []; ALIAS.forEach((al) => { if (al.lo && !lo) return; const i = s.indexOf(" " + al.k + " "); if (i < 0) return; if (!found.some((f) => f.id === al.id)) found.push({ id: al.id, i }); s = s.slice(0, i + 1) + "#".repeat(al.k.length) + s.slice(i + 1 + al.k.length); }); return found; };
  let f = scan(false); if (f.length < 2) f = scan(true);
  return f.sort((a, b) => a.i - b.i).map((x) => x.id);
}
/* names that match what has been typed so far: from the first letter, any part of a name, words in any order */
function suggest(q, max) {
  const toks = norm(q).split(" ").filter(Boolean); if (!toks.length) return [];
  const k = toks.join(" "), seen = {}, out = [];
  for (let i = 0; i < ALIAS.length; i++) {
    const al = ALIAS[i]; if (seen[al.id]) continue; const at = al.k.indexOf(k); let sc;
    if (at === 0) sc = 0; else if (at > 0 && al.k[at - 1] === " ") sc = 1; else if (at > 0 && k.length >= 3) sc = 2.4; else if (toks.length > 1 && toks.every((t) => (" " + al.k).indexOf(" " + t) >= 0)) sc = 1.7; else continue;
    seen[al.id] = 1; out.push({ id: al.id, sc: sc + (al.main ? 0 : 0.4) - al.pri * 0.3 + (al.k.length - k.length) / 50 });
  }
  return out.sort((a, b) => a.sc - b.sc).slice(0, max || 14).map((o) => o.id);
}
/* a question may name two things with "and", "vs", a comma, or with nothing between them */
const SEP = /\s+(?:and|vs\.?|versus)\s+|\s*[,&+>]\s*/i;
const best = (t) => { const m = mentions(t); return m.length ? m[0] : suggest(t, 1)[0] || null; };
function pairOf(q) { return null; }
function pairOfOld(q) {
  const ps = q.split(SEP).map((x) => x.trim()).filter(Boolean);
  if (ps.length >= 2) { const a = best(ps[0]), b = best(ps[ps.length - 1]); return a && b && a !== b ? [a, b] : null; }
  const m = mentions(q); if (m.length >= 2) return [m[0], m[m.length - 1]];
  const w = norm(q).split(" ").filter(Boolean); if (w.length < 2) return null;
  for (let i = 1; i < w.length; i++) { const L = w.slice(0, i).join(" "), R = w.slice(i).join(" "); if (L.length < 3 || R.length < 3) continue; const a = suggest(L, 1)[0], b = suggest(R, 1)[0]; if (a && b && a !== b && norm(N[a].title).indexOf(w[0]) >= 0 && suggest(q, 1).length === 0) return [a, b]; }
  return null;
}
function ask(q) {
  const h = $("#hits"), p = pairOf(q);
  if (p) { h.innerHTML = ""; openConn(p[0], p[1]); return; }
  const one = best(q); if (one) { h.innerHTML = ""; openNode(one); return; }
  h.innerHTML = '<div class="qhelp">Nothing on the map goes by that name yet. Try fewer letters, or a person, state, country, holiday, crop, battle or war.</div>';
}
const when = (n) => (n.type === "co" ? "" : n.type === "rc" ? fspan(n.d[3], n.d[4] == null ? n.d[3] : n.d[4]) : n.type === "ev" || n.type === "st" || n.type === "war" || n.type === "bt" ? fspan(n.y[0], n.y[1]) : n.type === "era" ? "" : n.k === "person" ? n.life : fy(n.year));
const hit = (id) => '<div class="h" data-id="' + id + '">' + esc(N[id].title) + "<small>" + esc(kindOf(N[id])) + (when(N[id]) ? " &middot; " + esc(when(N[id])) : "") + "</small></div>";
function wireHits() {
  $$("#hits .h[data-id]").forEach((el) => { el.onclick = (ev) => { const q = $("#q"); if (ev.target.dataset.add) { q.value = N[ev.target.dataset.add].title + " and "; q.focus(); q.oninput(); return; } if (el.dataset.left) { $("#hits").innerHTML = ""; return openConn(el.dataset.left, el.dataset.id); } $("#hits").innerHTML = ""; openNode(el.dataset.id); }; });
  const c = $("#hits [data-conn]"); if (c) c.onclick = () => { const a = c.dataset.a, b = c.dataset.b; $("#hits").innerHTML = ""; openConn(a, b); };
}
function typed() {
  const q = $("#q").value, ps = [q], two = false, cur = two ? ps[ps.length - 1] : q, left = two ? best(ps[0]) : null, p = pairOf(q); let t = "";
  if (p) t += '<div class="h conn" data-conn="1" data-a="' + p[0] + '" data-b="' + p[1] + '">How are <b>' + esc(N[p[0]].title) + "</b> and <b>" + esc(N[p[1]].title) + "</b> connected? &crarr;</div>";
  if (two && left) t += '<div class="qhelp" style="margin:4px 0">First: <b style="font-weight:400;color:var(--accent-hi)">' + esc(N[left].title) + "</b>. " + (cur ? "Pick the second:" : "Now type the second name.") + "</div>";
  const sg = cur ? suggest(cur, 14).filter((id) => id !== left) : [];
  t += sg.map((id) => (two && left ? hit(id).replace('<div class="h"', '<div class="h" data-left="' + left + '"').replace(/<button.*?<\/button>/, "") : hit(id))).join("");
  if (!sg.length && cur && !p) t += '<div class="qhelp">No name on the map contains &ldquo;' + esc(cur) + "&rdquo;.</div>";
  $("#hits").innerHTML = t; wireHits(); S.hi = -1;
}

/* ---------- pictures: the lead image of the reference article, fetched when a box is opened ---------- */
const PIC = {};
const wikiUrl = (t) => "https://en.wikipedia.org/wiki/" + encodeURIComponent(t.replace(/ /g, "_"));
/* A recording to go with the picture. Each one was picked by hand for that entry and is named by its exact file (WI.snd in data/sounds.js),
   with the reason it belongs printed under it. Nothing is looked up by region or period, and an entry with no fitting recording has none. */
const SND = {};
function sound(id, fig) {
  const pks = (D.snd || {})[id]; if (!fig || !pks) return; let after = fig;
  pks.forEach((pk) => {
    const file = pk[0], box = document.createElement("div"); box.className = "snd"; after.insertAdjacentElement("afterend", box); after = box;
    const enc = encodeURIComponent(file.replace(/ /g, "_")), raw = "https://commons.wikimedia.org/wiki/Special:FilePath/" + enc;
    const put = (srcs) => { if (!box.isConnected) return; box.innerHTML = '<audio controls preload="none">' + srcs.map((u) => '<source src="' + esc(u[0]) + '"' + (u[1] ? ' type="' + u[1] + '"' : "") + ">").join("") + '</audio><div class="cap"><b style="font-weight:400;color:var(--accent-hi)">' + esc(pk[1]) + ".</b> " + esc(pk[2]) + ' <a href="https://commons.wikimedia.org/wiki/File:' + enc + '" target="_blank" rel="noopener">The recording\'s page</a> gives its credit and licence.</div>'; };
    if (SND[file]) return put(SND[file]);
    /* Wikimedia keeps an MP3 copy of each recording; it is listed first because Safari does not play the original Ogg files */
    fetch("https://commons.wikimedia.org/w/api.php?action=query&format=json&origin=*&prop=videoinfo&viprop=derivatives&titles=" + encodeURIComponent("File:" + file)).then((r) => (r.ok ? r.json() : null)).then((j) => { const pg = j && j.query && j.query.pages, k = pg && Object.keys(pg)[0], dv = (k && pg[k].videoinfo && pg[k].videoinfo[0].derivatives) || []; const mp3 = dv.find((x) => /mpeg|mp3/i.test(x.type || "")), ogg = dv.find((x) => /ogg/i.test(x.type || "")); SND[file] = [].concat(mp3 ? [[mp3.src, "audio/mpeg"]] : [], ogg ? [[ogg.src, "audio/ogg"]] : [], [[raw, ""]]); }).catch(() => { SND[file] = [[raw, ""]]; }).then(() => put(SND[file]));
  });
}
function picture(title, el) {
  if (!title || !el) return;
  const show = (d) => { if (!d || !d.src || !el.isConnected) return; el.innerHTML = '<img src="' + esc(document.body.classList.contains("det-wide") && d.big ? d.big : d.src) + '" alt="" data-mid="' + esc(d.src) + '" data-big="' + esc(d.big || "") + '" data-small="' + esc(d.small) + '" onerror="if(this.src!==this.dataset.small){this.src=this.dataset.small}else{this.parentNode.innerHTML=\'\'}"><figcaption>Picture from the Wikipedia article &ldquo;<a href="' + esc(d.page) + '" target="_blank" rel="noopener">' + esc(d.title) + "</a>&rdquo;, where its credit and licence are given.</figcaption>"; };
  if (title in PIC) return show(PIC[title]);
  fetch("https://en.wikipedia.org/api/rest_v1/page/summary/" + encodeURIComponent(title.replace(/ /g, "_"))).then((r) => (r.ok ? r.json() : null)).then((j) => {
    const th = j && j.thumbnail && j.thumbnail.source, big = th && j.originalimage && j.originalimage.width >= 500 && /\/\d+px-/.test(th) ? th.replace(/\/\d+px-/, "/500px-") : th;
    PIC[title] = th ? { src: big, big: th && j.originalimage && j.originalimage.width >= 960 && /\/\d+px-/.test(th) ? th.replace(/\/\d+px-/, "/960px-") : "", small: th, page: (j.content_urls && j.content_urls.desktop && j.content_urls.desktop.page) || wikiUrl(title), title: j.title || title } : null; show(PIC[title]);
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
  const d = $("#det"); $("#detBody").innerHTML = html; topActs(); minBox(false); d.classList.add("open"); d.scrollTop = 0; document.body.classList.add("det-open");
  $("#detBack").disabled = false; $("#detBack").title = NAV.i <= 0 ? "Back to the map" : "Back"; $("#detFwd").disabled = NAV.i >= NAV.st.length - 1;
  $$("#detBody [data-go]").forEach((el) => { el.onclick = (ev) => { ev.stopPropagation(); fromDet(() => openNode(el.dataset.go)); }; });
  $$("#detBody [data-m]").forEach((el) => { el.onclick = () => { const m = MV[+el.dataset.m]; goYear(m[0]); S.free = true; map.flyTo({ center: [m[3], m[4]], zoom: Math.max(3.4, map.getZoom()), padding: pad(), duration: 1100 }); movePopup(+el.dataset.m); }; });
}
/* the buttons that show the subject on the map go at the top of the box, under its title */
function topActs() {
  const h = $("#detBody h3"); if (!h) return;
  $$("#detBody .acts:not(.top)").forEach((a) => { if (a.querySelector("#replay,#showst,#showco,#wkMap,#showln,#showbt,#playst,#playco")) { a.classList.add("top"); let at = h; while (at.nextElementSibling && at.nextElementSibling.classList.contains("acts")) at = at.nextElementSibling; at.after(a); } });
}
function closeDet(quiet) { S.focus = null; S.bkey = ""; const was = $("#det").classList.contains("open"); $("#det").classList.remove("open"); document.body.classList.remove("det-open"); if (ready) map.getSource("wi-co").setData(FC([])); /* closing the box stops whatever it set playing (an account, a state's or country's history) and clears it from the map; the run of
     all of history, if that is what is playing, carries on */
  if (!was || quiet) return;
  if (S.playing && !(A.ev || A.stop)) return;
  /* the clock stays on the year it showed when the button was pressed (round one hundred and ten) */
  const y0 = S.year; pause(); S.queue = null; clearShown(); if (S.mode === "all") seekAll(y0); if (S.year !== y0) setYear(y0, true); wholeWorld(map.getCenter().lng); }
/* round fifty-nine: the box can also be closed by itself, leaving whatever it set playing on the map (its × button); the square button
   closes it and stops and clears what it put on the map, as Escape does; the ▴ button pulls it up to its title */
function closeBox() { $("#det").classList.remove("open", "min"); document.body.classList.remove("det-open"); }
function minBox(on) { const d = $("#det"), m = on == null ? !d.classList.contains("min") : on; d.classList.toggle("min", m); const b = $("#detMin"); if (b) { b.innerHTML = m ? "&#9662;" : "&#9652;"; b.dataset.tip = b.title = m ? "Let this box down again" : "Pull this box up to its title"; } }
/* closing a box, the note at the top, or pressing Escape takes off the map whatever the box had put there: a route being watched and its
   spotlight, drawn links, a marker or a popup */
function clearShown() { clearConn(); if (A.ev || A.stop) clearCur(); if (typeof pop !== "undefined" && pop) pop.remove(); if (ready) { map.getSource("wi-co").setData(FC([])); put("wi-sel", []); S.sel = null; } }
const lk = (id, how) => '<div class="lk" data-go="' + id + '"><b>' + esc(N[id].title) + "</b><i>" + esc(when(N[id])) + "</i>" + (how ? "<span>" + esc(how) + "</span>" : "") + "</div>";
/* is this linked thing part of the invasion itself (a state on one side, a person active in it) or does it come before or after? */
function partOf(e, other, incoming) { const o = N[other]; if (o.type === "bt" || ((o.type === "co" || o.c) && !incoming && (e.type === "ev" || e.type === "war"))) return true; if (e.type !== "ev") return false; if (o.type === "st") return true; return o.k === "person" && incoming && o.y >= e.y[0] - 45 && o.y <= e.y[1]; }
function linksHtml(id) { const L = linkSecs(id); return '<div class="hp-h">Everything on the Map Connected to This</div>' + L.bef + L.mid + L.aft + L.thread; }
function linkSecs(id) {
  const n = N[id], inn = INN[id] || [], out = OUT[id] || [], bef = [], mid = [], aft = []; let h = "";
  inn.forEach((l) => (partOf(n, l.from, true) ? mid : bef).push(lk(l.from, l.how)));
  out.forEach((l) => (partOf(n, l.to, false) ? mid : aft).push(lk(l.to, l.how)));
  if (n.type === "ev") { const r = eraOf(n.y[0]), r2 = eraOf(Math.min(n.y[1], NOW)); if (r.i > 0) bef.push(lk(ERAS[r.i - 1].id, "The period before: " + ERAS[r.i - 1].t)); mid.push(lk(r.id, "The world while this was happening")); if (r2.i < ERAS.length - 1) aft.push(lk(ERAS[r2.i + 1].id, "The period that followed")); }
  const what = "Entries on the Map ";
  const sec = (t, a) => (a.length ? '<details class="dd"><summary>' + t + "<i>" + a.length + "</i></summary>" + a.slice(0, 120).join("") + (a.length > 120 ? '<div class="mute" style="font-size:11.4px;margin:4px 0">The first 120 of ' + a.length + " are listed. The rest are on the map as battle dots.</div>" : "") + "</details>" : "");
  const dn = tree(id, "out").length, up = tree(id, "in").length;
  return { bef: sec(what + "That Led to This", bef), mid: sec(what + (n.type === "ev" || n.type === "war" ? "That Were Part of It" : "Tied to It"), mid), aft: sec(what + "That It Led To", aft),
    thread: "" };
}
function wireThread(id) { $$("#detBody [data-thread]").forEach((b) => { b.onclick = () => fromDet(() => openThread(id, b.dataset.thread)); }); }
function openNode(id) { const n = N[id]; if (!n) return; if (n.type === "ev") openEvent(n); else if (n.type === "era") openEra(n); else if (n.type === "st") openState(n); else if (n.type === "war") openWar(n); else if (n.type === "bt") openBattle(n); else if (n.type === "co" || n.c) openCountry(n); else if (n.type === "rc") { showAt(n, 5); recPopup(n.ri); } else openEnt(n); }
const ECX = (e) => ({ y: Math.round((e.y[0] + Math.min(e.y[1], NOW)) / 2), self: e.id, c: e.a + " " + e.d });
const SCX = (s) => ({ y: Math.round((s.y[0] + Math.min(s.y[1], NOW)) / 2), self: s.id, c: s.n });
function openEvent(e, noplay) {
  if (WHYC) return whyEv(e);
  const era = eraOf(e.y[0]);
  let h = '<div class="hp"><div class="hp-k">' + esc(kindOf(e)) + " &middot; " + esc(fspan(e.y[0], e.y[1])) + "</div><h3>" + esc(e.t) + '</h3><p class="who"><b>' + esc(e.a) + "</b> &rarr; " + esc(e.d) + '</p><p class="why">' + esc(e.why) + '</p><div class="acts"><button class="btn on" id="replay">&#9654; Watch it unfold on the map</button><button class="btn" data-go="' + era.id + '">The world at this time</button></div><figure id="pic"></figure>';
  S.focus = e; S.bkey = "";
  const L = linkSecs(e.id), steps = e.inv.length ? [].concat.apply([], e.inv.map((si) => ST[si].gain)).filter((i) => MV[i][0] >= e.y[0] - 1 && MV[i][0] <= e.y[1] + 1).sort((a, b) => MV[a][0] - MV[b][0]) : [];
  const terr = steps.length ? '<details class="dd"><summary>Territory, step by step (from the border data)<i>' + steps.length + '</i></summary><div class="unf">' + steps.slice(0, 40).map((i) => { const m = MV[i]; const wb = mvBrief(i, 230) || mvWhy(i).s || ""; return '<div class="mvl' + (mvReal(m) ? "" : " mvodd") + '" data-m="' + i + '"><i>' + esc(fy(m[0])) + "</i><span>" + esc(mvShort(m)) + mvHap(m) + mvRight(m) + " <span class=\"mute\">(about " + num(r2(m[5])) + " km&sup2;)</span>" + (wb ? "<u>" + esc(wb) + "</u>" : "") + "</span></div>"; }).join("") + (steps.length > 40 ? '<div class="mute" style="font-size:11.4px">The first 40 of ' + steps.length + ".</div>" : "") + '<div class="mute" style="font-size:11.4px;margin-top:3px">Each dashed line on the map is the invader\'s outline at one of these dates.</div></div></details>' : "";
  const bl = (OUT[e.id] || []).filter((l) => N[l.to].type === "bt").map((l) => N[l.to]).sort((a, b) => a.y[0] - b.y[0]);
  const fights = bl.length ? '<details class="dd"><summary>Battles recorded for it, in order<i>' + num(bl.length) + '</i></summary><div class="unf">' + bl.slice(0, 80).map((b) => '<div class="wp" data-go="' + b.id + '"><i>' + esc(fy(b.y[0])) + "</i><span>" + esc(b.n) + (b.d[6] ? ". " + esc(b.d[6]) : "") + "</span></div>").join("") + (bl.length > 80 ? '<div class="mute" style="font-size:11.4px">The first 80. The rest appear on the map as it plays.</div>' : "") + "</div></details>" : "";
  const places = '<details class="dd"><summary>How it unfolded, place by place<i>' + e.pts.length + '</i></summary><div class="unf">' + e.tracks.map((t, ti) => t.map((w, wi) => '<div class="wp" data-t="' + ti + '" data-w="' + wi + '"><i>' + esc(fy(w.y)) + "</i><span>" + esc(w.name) + (w.note ? ". " + esc(w.note) : "") + "</span></div>").join("")).join('<div style="height:6px"></div>') + "</div></details>";
  h += '<div class="seq"><div class="sl">Before</div><div><p>' + lx(e.b, ECX(e)) + '</p></div><div class="sl">' + esc(e.sec) + "</div><div><p>" + lx(e.x, ECX(e)) + "</p>" + places + terr + fights + '</div><div class="sl">After</div><div><p>' + lx(e.n, ECX(e)) + "</p></div></div>";
  h += '<div class="hp-h">Around You Today</div><div class="now">' + esc(e.now) + "</div>";
  h += '<div class="src">Reference for this entry and its picture: <a href="' + esc(wikiUrl(e.w)) + '" target="_blank" rel="noopener">' + esc(e.w) + "</a> (Wikipedia), which lists the underlying books and papers. " + (e.handRoute ? "The main route was drawn by hand along the recorded line of march or sailing." : "The route passes through the places named, in date order, and is bent around coastlines; it does not follow the exact road, river or sea lane.") + " Zoom in while it plays: the battles recorded for it appear as dots with their names.</div></div>";
  show(h, e.id, () => openEvent(e, true)); picture(e.w, $("#pic")); sound(e.id, $("#pic")); wireThread(e.id);
  $("#replay").onclick = () => { pause(); startEvent(e); };
  $$("#detBody .wp[data-t]").forEach((el) => { el.onclick = () => { const w = e.tracks[+el.dataset.t][+el.dataset.w]; S.free = true; map.flyTo({ center: [w.lng, w.lat], zoom: Math.max(4, map.getZoom()), padding: pad(), duration: 1000 }); }; });
  if (!noplay && !(A.ev === e && !A.done)) { pause(); startEvent(e); }
}
function openEra(r) {
  const evs = EV.filter((e) => e.y[0] <= r.y[1] && e.y[1] >= r.y[0]);
  let h = '<div class="hp"><div class="hp-k">The world at one moment &middot; ' + esc(fspan(r.y[0], r.y[1])) + "</div><h3>" + esc(r.t) + "</h3>";
  h += '<div class="seq" style="margin-top:12px"><div class="sl">What set the stage</div><p>' + lx(r.b, { y: r.at, c: "" }) + '</p><div class="sl">The world at this moment</div><p>' + lx(r.x, { y: r.at, c: "" }) + '</p><div class="sl">What it sets up</div><p>' + lx(r.n, { y: r.at, c: "" }) + "</p></div>";
  h += '<div class="acts">' + (r.i ? '<button class="btn" data-go="' + ERAS[r.i - 1].id + '">&lsaquo; ' + esc(ERAS[r.i - 1].t) + "</button>" : "") + (r.i < ERAS.length - 1 ? '<button class="btn" data-go="' + ERAS[r.i + 1].id + '">' + esc(ERAS[r.i + 1].t) + " &rsaquo;</button>" : "") + "</div>";
  h += '<div class="hp-h">Invasions Under Way in These Years</div>' + (evs.length ? evs.map((e) => lk(e.id, e.why)).join("") : '<p class="mute">None on the map yet.</p>');
  h += '<div class="src">The map is showing the borders of ' + esc(fy(clamp(r.at, -123000, 2024))) + ". Click any coloured territory for its name.</div></div>";
  show(h, r.id, () => openEra(r)); goYear(r.at); if (!S.free) wholeWorld(map.getCenter().lng);
}
function entLinks(n) { const pairs = (INN[n.id] || []).map((l) => [l.from, n.id]).concat((OUT[n.id] || []).map((l) => [n.id, l.to])).sort((a, b) => Math.max(yr(a[0]), yr(a[1])) - Math.max(yr(b[0]), yr(b[1]))); const ids = [n.id]; pairs.forEach((p) => p.forEach((x) => { if (ids.indexOf(x) < 0) ids.push(x); })); drawConn(ids, pairs); }
function openEnt(n) {
  if (WHYC) return whyEnt(n);
  const person = n.k === "person", pg = isPG(n), wt = pg ? n.w : n.n.replace(/\s*\(.*?\)/, "");
  let h = '<div class="hp"><div class="hp-k">' + esc(kindOf(n)) + " &middot; " + esc(person ? n.life : pg ? (n.y2 ? fspan(n.y, n.y2) : fy(n.y)) : "enters the story " + fy(n.y)) + "</div><h3>" + esc(n.n) + "</h3>" + (person || pg ? '<figure id="pic"></figure>' : "") + '<p class="why">' + lx(n.s, { y: n.y, self: n.id, c: n.n }) + "</p>";
  if (n.k !== "event" && !pg) h += linksHtml(n.id);
  if (n.now) h += '<div class="hp-h">Around You Today</div><div class="now">' + esc(n.now) + "</div>";
  if (n.src) h += '<div class="src">' + n.src + "</div>";
  h += (pg ? "" : '<div class="acts"><button class="btn on" id="showln">&#9654; Draw these links on the map</button></div>') + (person || pg ? '<div class="src">Reference and picture: <a href="' + esc(wikiUrl(wt)) + '" target="_blank" rel="noopener">' + esc(wt) + "</a> (Wikipedia).</div>" : "") + "</div>";
  show(h, n.id, () => openEnt(n)); wireThread(n.id);
  if (pg) { clearConn(); goYear(clamp(n.y, -70000, NOW), true); S.free = true; map.flyTo({ center: n.at, zoom: Math.max(3, map.getZoom()), padding: pad(), duration: 1100 }); }
  else { $("#showln").onclick = () => entLinks(n); entLinks(n); }
  if (person || pg) picture(wt, $("#pic")); if (pg) sound(n.id, $("#pic"));
}
function mvRows(list, max) { const rows = list.slice().sort((a, b) => MV[b][5] - MV[a][5]).slice(0, max).sort((a, b) => MV[a][0] - MV[b][0]); return rows.map((i) => { const m = MV[i]; const wb = mvBrief(i, 230) || mvWhy(i).s || ""; return '<div class="mvl' + (mvReal(m) ? "" : " mvodd") + '" data-m="' + i + '"><i>' + esc(fy(m[0])) + "</i><span>" + esc(mvShort(m)) + mvHap(m) + mvRight(m) + " <span class=\"mute\">(about " + num(r2(m[5])) + " km&sup2;)</span>" + (wb ? "<u>" + esc(wb) + "</u>" : "") + "</span></div>"; }).join("") + (list.length > max ? '<div class="mute" style="font-size:11.4px;margin-top:4px">The ' + max + " largest of " + list.length + " are listed.</div>" : ""); }
/* a state's changes of land between two years, told as who it grew against and who it shrank before, without the figures (those are in the lists below) */
function stArc(s, y0, y1, h) {
  const inY = (i) => MV[i][0] >= y0 && MV[i][0] <= y1 && mvReal(MV[i]), g = s.gain.filter((i) => inY(i) && MV[i][0] > s.y[0] + 1), l = s.lose.filter((i) => inY(i) && !(MV[i][6] & 2));
  if (!g.length && !l.length) return "";
  const tot = (list, k) => { const o = {}; list.forEach((i) => { o[MV[i][k]] = (o[MV[i][k]] || 0) + MV[i][5]; }); return Object.keys(o).sort((a, b) => o[b] - o[a]).slice(0, 3); };
  const the = (n) => (/^(Kingdom|Empire|Republic|Duchy|Principality|Sultanate|Khanate|Emirate|County|Grand|Union|United|Crown|House|Tsardom|Caliphate)\b|(Empire|Dynasty|Caliphate|Kingdom|Khanate|Sultanate|Republic|Confederation|Horde|Commonwealth|States|Monarchy|Union|Company|Raj|Emirate|Confederacy|Shogunate)$/.test(n) ? "the " : ""), nmS = (i) => the(SNAMES[i]) + (h ? '<b data-go="s' + i + '">' + esc(SNAMES[i]) + "</b>" : SNAMES[i]), andL = (a) => (a.length > 1 ? a.slice(0, -1).join(", ") + " and " + a[a.length - 1] : a[0]);
  const yrs = (list, who, k) => { const ys = list.filter((i) => MV[i][k] == who).map((i) => MV[i][0]), a = Math.min.apply(0, ys), b = Math.max.apply(0, ys); return a === b ? "in " + fy(a) : "between " + fy(a) + " and " + fy(b); };
  const gs = tot(g, 2), ls = tot(l, 1); let t = "";
  if (gs.length) t += "It grew mostly at the cost of " + andL(gs.map((i) => nmS(i) + " (" + yrs(g, i, 2) + ")")) + ".";
  if (ls.length) t += (t ? " " : "") + "It lost land mostly to " + andL(ls.map((i) => nmS(i) + " (" + yrs(l, i, 1) + ")")) + ".";
  return t;
}
/* ---------- names in the text, underlined and clickable ----------
   Every name in a passage is linked. A name this map has a page for (a state, a country, a person or thing, a war, a battle) opens that
   page and its place on the map; the map is searched by the state's own name and by short forms of it ("Wessex" for "Kingdom of Wessex",
   "Mongols" for "Mongol Empire", "Visigoths" for "Visigothic Kingdom"), and where several states share a name the one alive in the
   passage's years is taken. A place a route passes through flies the map there. Any other name opens the opening of its Wikipedia
   article, fetched live, and flies the map to it when the article has coordinates; the box says it was found by the name and may be
   the wrong article. Solid underline: a page on this map. Dotted underline: Wikipedia. */
let LXI = null;
const LXSTOP = new Set(("A An The In On At By For From To Of And But Or Nor So Yet As If When While After Before Since Until Under Over Through During Within Without Between Among Against Into Onto Upon " +
  "This That These Those There Here It Its He His Him She Her Hers They Their Them We Our Us You Your I Who Whom Whose Which What Where Why How Each Every Some Many Most Much More Few Both Either Neither All Any No Not Only Also Then Than Even Still Just " +
  "About Around Nearly Almost Later Earlier Soon Once Twice First Second Third Fourth Fifth Last Next Another Other Such One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve Twenty Thirty Forty Fifty Hundred Thousand Million Millions Billion Half Part " +
  "January February March April May June July August September October November December Monday Tuesday Wednesday Thursday Friday Saturday Sunday BCE CE AD BC Mr Mrs Ms Dr Yes Within Despite Though Although Because However Instead Meanwhile Afterwards Today Now " +
  "North South East West Northern Southern Eastern Western Central Upper Lower Great Greater Little New Old Holy Grand Early Late Middle Ancient Modern Age Ages Era War Wars Battle Peace Treaty Empire Kingdom Republic State States Dynasty Church King Queen Emperor Sultan Shah Tsar Pope God Lord").split(" "));
const LXCON = new Set("of the de del da di la le von van du des der den y al ibn bin bint ben".split(" "));
const LXTITLE = /^(King|Queen|Emperor|Empress|Sultan|Shah|Tsar|Tsarina|Pope|Saint|St|Prince|Princess|Duke|Duchess|Count|Countess|General|Admiral|President|Prime|Minister|Chancellor|Caliph|Lord|Lady|Sir|Bishop|Archbishop|Cardinal|Marshal|Colonel|Captain|Governor|Viceroy|Khagan|Imam|Emir|Amir|Raja|Maharaja|Nawab|Nizam|Peshwa|Shogun|Pharaoh|Consul|Senator|Chief|Crown|Grand|Holy|Roman|Sir)$/;
const LXNOTALIAS = new Set(["North Sea", "Baltic", "Mediterranean", "Levant", "Rhineland", "Indies", "Pacific", "Atlantic"]);
const LXADJ = new Set("Norman Viking Saxon Danish Swedish Norwegian Polish Hungarian Czech Serbian Bulgarian Romanian Austrian Prussian Bavarian Scottish Irish Welsh Mexican Peruvian Brazilian Argentine Egyptian Ethiopian Moroccan Algerian Afghan Iranian Iraqi Syrian Israeli Palestinian Ukrainian Vietnamese Thai Burmese Khmer Malay Javanese Tamil Bengali Sikh Hindustani Mughal Muslim Christian Jewish Hindu Buddhist Catholic Protestant Orthodox Sunni Shia Shiite Latin Greek Arab Arabic Turkic Turkish Persian Roman Indian Chinese Japanese Korean Russian British English French Spanish Portuguese Dutch German Italian African European American Asian Indigenous Native Western Eastern Northern Southern Islamic Zoroastrian Confucian Coptic Slavic Celtic Germanic Mongol Ottoman Soviet Communist Nazi Allied Imperial Royal Papal Byzantine Frankish".split(" "));
function lxAdd(k, t) { k = k.toLowerCase().replace(/[’]/g, "'"); if (k.length < 3) return; (LXI[k] || (LXI[k] = [])).push(t); }
function stAliases(n) {
  const out = [], bad = /^(Great|Holy|New|Old|Northern|Southern|Eastern|Western|Later|Former|First|Second|Third|United|Free|Upper|Lower|Central|Greater|Little|Early|Late|Minor|Kingdom|Empire|Republic|State|States)$/;
  let r = n.replace(/\s*\(.*?\)/g, "").replace(/^(the )?((Grand|Great|Holy) )?(Kingdom|Empire|Principality|Duchy|Grand Duchy|County|Sultanate|Emirate|Khanate|Caliphate|Republic|Tsardom|Despotate|Margraviate|Electorate|Imamate|Regency|Protectorate|Confederation|Federation|Crown|Lordship|Patriarchate|March) of (the )?/i, "");
  r = r.replace(/ (Empire|Kingdom|Dynasty|Sultanate|Khanate|Khaganate|Caliphate|Emirate|Republic|Confederation|Confederacy|Horde|Shogunate|Principality|Duchy|State|City-States|Federation|Union|Kingdoms|Principalities|Emirates)$/, "");
  if (r !== n) out.push(r);
  if (/ic$/.test(r) && r.length > 5) out.push(r.slice(0, -2));
  /* round eighty-four: a few shortened names are the name of a sea or a region, so the word in a sentence is almost never the state */
  return out.filter((a) => a.length >= 3 && !bad.test(a) && !LXSTOP.has(a) && !LXNOTALIAS.has(a) && /^\p{Lu}/u.test(a));
}
function lxIndex() {
  LXI = {};
  ST.forEach((s) => { const t = { go: s.id, y: s.y, k: "st" }; lxAdd(s.n, t); stAliases(s.n).forEach((a) => lxAdd(a, t)); if (s.wiki && s.wiki !== s.n && !LXSTOP.has(s.wiki)) lxAdd(s.wiki, t); });
  Object.keys(N).forEach((id) => { const n = N[id]; if (n.type === "co" || n.c) { const t = { go: id, y: [-1e6, 1e6], k: "co" }; lxAdd(n.title, t); if (n.c && n.c.short && n.c.short !== n.title) lxAdd(n.c.short, t); } });
  ENTS.forEach((n) => { const nm = n.n.replace(/\s*\(.*?\)/g, ""); if (nm.split(" ").length > 1 || n.k === "person") lxAdd(nm, { go: n.id, y: [n.y - 120, (n.y2 || n.y) + 120], k: "en" }); });
  WARS.forEach((w) => lxAdd(w.n, { go: w.id, y: [w.y[0] - 5, w.y[1] + 5], k: "war" }));
  BT.forEach((b) => { if (/\s/.test(b.n)) lxAdd(b.n, { go: b.id, y: [b.y[0] - 3, b.y[1] + 3], k: "bt" }); });
  Object.keys(PL).forEach((k) => { const p = PL[k]; if (!p || !p[2]) return; const t = { at: [p[0], p[1]], name: p[2].replace(/\s*\(.*?\)/g, ""), k: "pl" }; lxAdd(t.name, t); const m = /\((.*?)\)/.exec(p[2]); if (m) lxAdd(m[1], t); });
}
function lxPick(list, y) {
  if (list.length === 1) return list[0]; const pr = { st: 0, en: 0, war: 0, bt: 0, co: 1, pl: 2 }; let best = null, bs = 1e18;
  list.forEach((t) => { const d = y == null || !t.y ? 0 : y < t.y[0] ? t.y[0] - y : y > t.y[1] ? y - t.y[1] : 0; const sc = d * 10 + pr[t.k]; if (sc < bs) { bs = sc; best = t; } });
  return best;
}
function lxFind(words, y) {
  const k = words.join(" ").toLowerCase().replace(/[’]/g, "'").replace(/'s$/, ""), tries = [k];
  if (/s$/.test(k) && k.length > 4) tries.push(k.slice(0, -1)); if (/es$/.test(k) && k.length > 5) tries.push(k.slice(0, -2));
  for (const q of tries) { const l = LXI[q]; if (l) return lxPick(l, y); } return null;
}
/* text in, HTML out: the passage escaped, with its names wrapped in links. ctx: { y: year of the passage, self: id of the page it is on, c: words to add to a Wikipedia search } */
function lx(text, ctx) {
  if (!text) return ""; if (!LXI) lxIndex(); ctx = ctx || {};
  const T = [], re = /[\p{L}\p{M}][\p{L}\p{M}\p{Nd}'’\-]*/gu; let m;
  while ((m = re.exec(text))) T.push({ w: m[0], s: m.index, e: m.index + m[0].length });
  const capd = (w) => (/^\p{Lu}/u.test(w) && !/-\p{Ll}+$/u.test(w)) || /^(al|el|ad|ar|as|at|an|ash|ibn|bin)-\p{Lu}/u.test(w);
  const gap = (a, b) => text.slice(T[a].e, T[b].s), sentStart = (i) => i === 0 || /[.!?:;“"(—]\s*$/.test(text.slice(Math.max(0, T[i].s - 4), T[i].s)) || /\n\s*$/.test(text.slice(0, T[i].s));
  const mid = new Set(); T.forEach((t, i) => { if (capd(t.w) && !sentStart(i)) mid.add(t.w.replace(/['’]s$/, "")); });
  const out = []; let last = 0, i = 0;
  const emit = (a, b, html) => { out.push(esc(text.slice(last, T[a].s)), html); last = T[b].e; };
  while (i < T.length) {
    if (!capd(T[i].w)) { i++; continue; }
    let j = i; while (j + 1 < T.length && /^ $/.test(gap(j, j + 1))) { const nx = T[j + 1].w; if (capd(nx) || /^[IVX]+$/.test(nx)) { j++; continue; } if (LXCON.has(nx) && j + 2 < T.length && /^ $/.test(gap(j + 1, j + 2)) && capd(T[j + 2].w)) { j += 2; continue; } break; }
    /* inside the run: the longest names this map knows, and the stretches between them go to Wikipedia */
    let a = i, wa = -1;
    const flushW = (x, y2) => {
      while (x <= y2 && (LXSTOP.has(T[x].w) || LXCON.has(T[x].w) || /^[IVX]+$/.test(T[x].w))) x++; while (y2 >= x && LXCON.has(T[y2].w)) y2--;
      if (x > y2) return; const ws = T.slice(x, y2 + 1).map((t) => t.w), single = x === y2, w0 = ws[0].replace(/['’]s$/, "");
      if (single && (w0.length < 3 || LXSTOP.has(w0) || /^[A-Z]{2,4}$/.test(w0) || (sentStart(x) && !mid.has(w0)))) return;
      const nxt = y2 + 1 < T.length && /^ $/.test(gap(y2, y2 + 1)) ? T[y2 + 1].w : "";
      if (single && nxt && /^\p{Ll}/u.test(nxt) && !LXCON.has(nxt) && (LXADJ.has(w0) || /(ian|ish|ese|ic|ern)$/.test(w0))) return;
      if (single && (LXTITLE.test(w0) || LXADJ.has(w0))) return;
      const q = ws.join(" ").replace(/['’]s$/, "");
      emit(x, y2, '<span class="xl xw" data-xw="' + esc(q) + '" data-xc="' + esc(ctx.c || "") + '">' + esc(text.slice(T[x].s, T[y2].e)) + "</span>");
    };
    while (a <= j) {
      let hit = null, hb = -1;
      for (let b = Math.min(j, a + 6); b >= a; b--) { if (LXCON.has(T[b].w)) continue; const t = lxFind(T.slice(a, b + 1).map((x) => x.w), ctx.y); if (t) { hit = t; hb = b; break; } }
      /* round eighty-four: a single word that happens to match a name in the border data, centuries away from the account being
         read, is almost always a different thing: "Africa" in an account of the ice age was linking to a state of the 1150s, and
         "Song", "Arab", "Latin", "Greek" and "Spanish" to states of their own. Such a hit goes to Wikipedia instead. */
      if (hit && hb === a && hit.y && ctx.y != null && (ctx.y < hit.y[0] - 400 || ctx.y > hit.y[1] + 400)) hit = null;
      if (hit && !(LXSTOP.has(T[a].w) && hb === a)) {
        if (wa >= 0) { flushW(wa, a - 1); wa = -1; }
        const span = text.slice(T[a].s, T[hb].e);
        if (hit.go && hit.go === ctx.self) { a = hb + 1; continue; }
        emit(a, hb, hit.go ? '<span class="xl xi" data-xg="' + esc(hit.go) + '">' + esc(span) + "</span>" : '<span class="xl xp" data-xp="' + esc(hit.name) + '" data-xa="' + hit.at.join(",") + '">' + esc(span) + "</span>");
        a = hb + 1;
      } else { if (wa < 0) wa = a; a++; }
    }
    if (wa >= 0) flushW(wa, j);
    i = j + 1;
  }
  out.push(esc(text.slice(last))); return out.join("");
}
/* one name looked up on Wikipedia: the opening of the article, and the map flown to it when the article has coordinates */
const WK = {};
async function wkGet(q, c) {
  if (WK[q + "|" + c]) return WK[q + "|" + c];
  let busy = false;
  const sum = async (t) => { const r = await fetch("https://en.wikipedia.org/api/rest_v1/page/summary/" + encodeURIComponent(t.replace(/ /g, "_")) + "?redirect=true"); if (r.status === 429 || r.status >= 500) busy = true; if (!r.ok) return null; return r.json(); };
  let d = null, searched = false; const bare = q.split(" ").filter((w, k) => !(k === 0 && LXTITLE.test(w))).join(" ");
  if (bare === q) { try { d = await sum(q); } catch (er) { d = null; } }
  if (!d || d.type === "disambiguation" || !d.extract) {
    searched = true;
    try { const r = await fetch("https://en.wikipedia.org/w/api.php?action=query&list=search&srlimit=1&format=json&origin=*&srsearch=" + encodeURIComponent(q + (c ? " " + c : ""))); if (!r.ok) { busy = true; throw new Error("busy"); } const j = await r.json(); const h = j.query && j.query.search && j.query.search[0]; d = h ? await sum(h.title) : null; } catch (er) { d = null; if (!busy) busy = !navigator.onLine || er.message === "busy"; }
  }
  if (!(d && d.extract) && busy) return { err: 2 };
  const v = d && d.extract ? { title: d.title, desc: d.description || "", text: d.extract, page: (d.content_urls && d.content_urls.desktop && d.content_urls.desktop.page) || "https://en.wikipedia.org/wiki/" + encodeURIComponent(d.title.replace(/ /g, "_")), at: d.coordinates ? [d.coordinates.lon, d.coordinates.lat] : null, searched } : { err: 1 };
  return (WK[q + "|" + c] = v);
}
function flyMark(at, name) { S.free = true; pause(); map.flyTo({ center: at, zoom: Math.max(map.getZoom(), 4.5), padding: pad(), duration: 1200 }); popup(at, '<div class="pp"><h4>' + esc(name) + "</h4></div>"); }
function openWiki(q, c, at) {
  const key = "w:" + q;
  const draw = (d) => {
    let h = '<div class="hp"><div class="hp-k">' + (d && !d.err ? "From Wikipedia" : "Looking it up") + "</div><h3>" + esc(d && d.title ? d.title : q) + "</h3>";
    if (!d) h += '<p class="mute">Fetching the Wikipedia article for this name&hellip;</p>';
    else if (d.err === 2) h += "<p>Wikipedia did not answer just now (it limits how often it can be asked). Click the name again in a moment.</p>";
    else if (d.err) h += "<p>No Wikipedia article could be found for &ldquo;" + esc(q) + '&rdquo; from here.</p><p><a href="https://en.wikipedia.org/w/index.php?search=' + encodeURIComponent(q) + '" target="_blank" rel="noopener">Search Wikipedia for it</a></p>';
    else h += (d.desc ? '<p class="mute">' + esc(d.desc) + "</p>" : "") + '<p class="why">' + esc(d.text) + "</p>" + (d.at || at ? '<div class="acts"><button class="btn on" id="wkMap">Show it on the map</button></div>' : "") + '<div class="src">The paragraph above is the opening of the Wikipedia article &ldquo;<a href="' + esc(d.page) + '" target="_blank" rel="noopener">' + esc(d.title) + "</a>&rdquo;, fetched live and quoted as it stands. It was found " + (d.searched ? "by searching Wikipedia for &ldquo;" + esc(q) + "&rdquo;, so it may not be the person or place the text means." : "by the name &ldquo;" + esc(q) + "&rdquo;.") + " It has not been checked for this map.</div>";
    show(h + "</div>", key, () => openWiki(q, c, at));
    if ($("#wkMap")) $("#wkMap").onclick = () => flyMark(d.at || at, d.title || q);
  };
  draw(null); if (at) flyMark(at, q);
  wkGet(q, c).then((d) => { if (NAV.st[NAV.i] && NAV.st[NAV.i].key === key) { draw(d); if (!at && d && d.at) flyMark(d.at, d.title); } });
}
document.addEventListener("click", (ev) => {
  const el = ev.target.closest && ev.target.closest(".xl"); if (!el) return; ev.stopPropagation(); ev.preventDefault();
  const go = () => { if (el.dataset.xg) openNode(el.dataset.xg); else if (el.dataset.xp) openWiki(el.dataset.xp, "", el.dataset.xa.split(",").map(Number)); else openWiki(el.dataset.xw, el.dataset.xc || ""); };
  if (el.closest("#detBody")) fromDet(go); else go();
}, true);
/* a state's own history: the written one where there is one (WI.sthist, by the state's name); otherwise the opening of its Wikipedia article and a short summary of its border changes */
function stStory(s, named) {
  const w = WI.sthist && WI.sthist[s.n];
  if (w) return '<div class="seq" style="margin-top:10px"><div class="sl">Before</div><div><p>' + lx(w.b, SCX(s)) + '</p></div><div class="sl">Its history</div><div><p>' + lx(w.x, SCX(s)) + '</p></div><div class="sl">After</div><div><p>' + lx(w.n, SCX(s)) + "</p></div></div>";
  const g = s.gain, l = s.lose, born = g.filter((i) => MV[i][0] <= s.y[0] + 1), first = born.slice().sort((a, b) => MV[b][5] - MV[a][5]).slice(0, 3);
  let b = esc(s.n) + " first appears in the border data in " + esc(fy(s.y[0])) + (first.length ? ", on land that had belonged to " + first.map((i) => '<b data-go="s' + MV[i][2] + '">' + esc(SNAMES[MV[i][2]]) + "</b>").join(", ") + "." : ", on land the border data shows under no earlier state.");
  if (s.member) b += " The border data counts it as part of " + esc(s.member) + ".";
  let x = stArc(s, s.y[0], s.y[1], 1) || "The border data records no change of land between it and a neighbour during its life.";
  if (g.length + l.length > born.length) x += " Every change, with its year and size, is in the lists below.";
  if (named.length) x += " " + named.sort((a, c) => N[a].y[0] - N[c].y[0]).map((id) => "The account " + nm(id) + " (" + esc(when(N[id])) + ") tells part of this: " + esc(lcf(N[id].why))).join(" ");
  const end = l.filter((i) => MV[i][6] & 2).sort((a, c) => MV[c][5] - MV[a][5]).slice(0, 3), here = coAt(s.at[0], s.at[1]);
  let n = s.y[1] >= 2024 ? "It is on the map today." : "It is last drawn in " + esc(fy(s.y[1])) + (end.length ? "; its land passed to " + end.map((i) => '<b data-go="s' + MV[i][1] + '">' + esc(SNAMES[MV[i][1]]) + "</b>").join(", ") + "." : ".");
  if (here) n += " The middle of its land at its largest, around " + esc(fy(s.peak)) + ", is in what is now " + nm(here.id) + ".";
  return (s.wiki ? '<div id="wlead"></div>' : "") + '<div class="seq" style="margin-top:10px"><div class="sl">Before</div><div><p>' + b + '</p></div><div class="sl">Its borders</div><div><p>' + x + '</p></div><div class="sl">After</div><div><p>' + n + "</p></div></div>";
}
/* the opening paragraph of a Wikipedia article, shown with its credit, for states that have no written history here yet */
const LEAD = {};
function wikiLead(title, el) {
  if (!title || !el) return;
  const show = (d) => { if (!d || !el.isConnected) return; el.innerHTML = '<p class="why" style="margin-top:10px">' + esc(d.text) + '</p><div class="src" style="margin-top:-4px">The paragraph above is the opening of the Wikipedia article &ldquo;<a href="' + esc(d.page) + '" target="_blank" rel="noopener">' + esc(d.title) + "</a>&rdquo;, quoted as it stands. A history written for this map has not been done for this state yet.</div>"; };
  if (title in LEAD) return show(LEAD[title]);
  fetch("https://en.wikipedia.org/api/rest_v1/page/summary/" + encodeURIComponent(title.replace(/ /g, "_"))).then((r) => (r.ok ? r.json() : null)).then((j) => {
    LEAD[title] = j && j.extract && j.type !== "disambiguation" && j.extract.length > 80 ? { text: j.extract, page: (j.content_urls && j.content_urls.desktop && j.content_urls.desktop.page) || wikiUrl(title), title: j.title || title } : null; show(LEAD[title]);
  }).catch(() => { LEAD[title] = null; });
}
/* a state's own playthrough: the accounts that name it, and for each period it lived through a stop in which the years run and its outline changes */
function stPlay(s, named) {
  if (s._pl) return s._pl; const items = named.map((id) => N[id]); let np = 0;
  ERAS.forEach((r) => {
    const y0 = Math.max(r.y[0], s.y[0]), y1 = Math.min(r.y[1], s.y[1], 2024); if (y0 > y1) return;
    const inE = (i) => MV[i][0] >= y0 && MV[i][0] <= y1, g = s.gain.filter(inE), l = s.lose.filter(inE);
    const recs = s.recs.filter((i) => RC[i][1] <= y1 && RC[i][2] >= y0); if (!recs.length) return;
    const big = recs.reduce((a, b) => (RC[b][5] > RC[a][5] ? b : a)); let w = 999, e = -999, so = 90, no = -90;
    RC[big][6].forEach((pg) => ringOf(pg[0]).forEach((c) => { w = Math.min(w, c[0]); e = Math.max(e, c[0]); so = Math.min(so, c[1]); no = Math.max(no, c[1]); }));
    const top = g.map((i) => [i, 1]).concat(l.map((i) => [i, 0])).sort((a, b) => MV[b[0]][5] - MV[a[0]][5]).slice(0, 3).sort((a, b) => MV[a[0]][0] - MV[b[0]][0]);
    const arc = stArc(s, y0, y1, 0), txt = arc ? arc + (g.length + l.length > 1 ? " The border data shows " + (g.length + l.length) + " changes of land in these years." : "") : "The border data records no change of land between it and a neighbour in these years.";
    np++; items.push({ type: "stop", si: s.si, id: "xs" + s.id + r.id, t: s.n + ": " + r.t, y: [y0, y1], nb: g.length + l.length, go: null, at: [RC[big][3], RC[big][4]], box: [[w, so], [e, no], [w, no], [e, so]], s: txt + " Watch its outline as the years run." });
  });
  items.sort((a, b) => a.y[0] - b.y[0]);
  return (s._pl = { items, label: (named.length ? named.length + (named.length === 1 ? " account, " : " accounts, ") : "") + np + (np === 1 ? " period" : " periods") });
}
function openState(s) {
  if (WHYC) return whyState(s);
  const named = (INN[s.id] || []).concat(OUT[s.id] || []).map((l) => l.from || l.to).filter((id, i, a) => N[id].type === "ev" && a.indexOf(id) === i);
  let h = '<div class="hp"><div class="hp-k">State &middot; on the map ' + esc(fspan(s.y[0], s.y[1])) + "</div><h3>" + esc(s.n) + "</h3>" + (WI.stlabel && WI.stlabel[s.n] ? '<p class="mute" style="font-size:12px;margin:2px 0 6px">' + esc(WI.stlabel[s.n]) + "</p>" : "") + '<figure id="pic"></figure>' + stStory(s, named);
  h += '<p class="kv">' + (s.member ? "Counted as part of " + esc(s.member) + ". " : "") + "Its outline changes " + (s.recs.length - 1) + (s.recs.length === 2 ? " time" : " times") + " in the border data. It was largest around " + esc(fy(s.peak)) + ".</p>";
  h += '<div class="acts"><button class="btn on" id="showst">Show it at its largest</button>' + (stPlay(s, named).items.length ? '<button class="btn" id="playst">&#9654; Play its history on the map (' + stPlay(s, named).label + ")</button>" : "") + "</div>";
  if (named.length) h += '<div class="hp-h">Accounts That Name It</div>' + named.map((id) => lk(id, N[id].why)).join("");
  { const all = s.gain.map((i) => [i, 1]).concat(s.lose.map((i) => [i, 0])).sort((a, b) => MV[a[0]][0] - MV[b[0]][0] || b[1] - a[1]);
    if (all.length) h += '<div class="hp-h">Land Gained and Lost, in Order</div><div class="mvall">' + all.map((p) => { const m = MV[p[0]], f = m[6], wy = mvWhy(p[0]), o = '<b data-go="s' + (p[1] ? m[2] : m[1]) + '">' + esc(SNAMES[p[1] ? m[2] : m[1]]) + "</b>"; const k = m[7], lab = k === "s" ? (p[1] ? "Follows " + o + " on the same land (a new name or ruling house)" : "Followed by " + o + " on the same land (a new name or ruling house)") : k === "x" || k === "o" ? "Probably no real change with " + o + " (an error in the border data)" : (p[1] ? ((f & 1) ? "Appears on land of " + o : (f & 2) && (f & 4) ? "Takes over " + o : (f & 2) ? "Gains the last land of " + o : "Gains land from " + o) : ((f & 1) && (f & 4) ? "Replaced on most of its land by " + o : (f & 2) ? "Its last land passes to " + o : (f & 4) ? "Loses most of its land to " + o : "Loses land to " + o)) + (k === "l" ? " (a name here is wrong)" : k === "d" ? " (doubtful)" : ""); return '<div class="mvl ' + (p[1] ? "gn" : "ls") + (k && k !== "l" && k !== "d" ? " mvodd" : "") + '" data-m="' + p[0] + '"><i>' + esc(fy(m[0])) + "</i><span><em>" + lab + '</em>' + mvHap(m) + mvRight(m) + ' <span class="mute">(about ' + num(r2(m[5])) + " km&sup2;)</span><u>" + esc(wy.s || wy.t) + "</u></span></div>"; }).join("") + "</div>"; }
  h += '<div class="src">' + (WI.sthist && WI.sthist[s.n] ? "The history above was written for this map from general knowledge and has not yet been checked against sources. " : "") + 'Outline and dates from the Cliopatria border data. Gains and losses are worked out by comparing each outline with the outlines of the year before, so some are not real changes of hands: the same land under a new name or ruling house, two outlines that overlap, or a change the border data draws that did not happen. Those are marked and greyed. The line under each one says how or why it changed, written by hand from general knowledge and not yet checked. Click a change for its box. ' + (s.wiki ? 'Reference: <a href="' + esc(wikiUrl(s.wiki)) + '" target="_blank" rel="noopener">' + esc(s.wiki.replace(/_/g, " ")) + "</a> (Wikipedia)." : "") + "</div></div>";
  const go = () => { goYear(s.peak); S.free = true; map.flyTo({ center: s.at, zoom: clamp(5.4 - Math.log2(Math.max(1, s.size)), 1.6, 6), padding: pad(), duration: 1300 }); };
  show(h, s.id, () => openState(s)); $("#showst").onclick = go; go(); if ($("#playst")) $("#playst").onclick = () => { $("#det").scrollTop = 0; playList(stPlay(s, named).items, "The history of " + s.n, true); }; if (s.wiki) picture(s.wiki, $("#pic")); if ($("#wlead")) wikiLead(s.wiki, $("#wlead"));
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
/* how two things are connected: an answer first, then the reasoning in prose, what else the two share, and what it means now */
const sents = (t, n) => ((t || "").match(/[^.!?]+[.!?]+(?=\s|$)/g) || [t || ""]).slice(0, n).join("").trim();
const nm = (id) => '<b data-go="' + id + '">' + esc(N[id].title) + "</b>";
const lcf = (t) => (/^(The|A|An|It|Its|In|After|With|When|Having|One|Two|Both|Most|Many|Each|No|His|Her|Their|This|These|That)\b/.test(t) ? t[0].toLowerCase() + t.slice(1) : t);
function what(id) {   // one plain clause saying what a thing is
  const n = N[id];
  if (n.type === "ev") return n.why;
  if (n.type === "war") return "A war" + (n.d.comb ? " fought by " + n.d.comb.replace(/ vs\.? /g, " against ") : "") + (n.d.deaths ? ", in which " + n.d.deaths + " people died" : "") + ".";
  if (n.type === "bt") return "A battle" + (n.d[5] ? " of " + n.d[5].split("; ")[0] : "") + (n.d[6] ? " (" + n.d[6] + ")" : "") + ".";
  if (n.type === "st") return "A state on the map from " + fspan(n.y[0], n.y[1]) + ".";
  if (n.type === "era") return sents(n.x, 1);
  if (n.type === "co") return "One of today's countries" + (n.c.cap[0] ? ", with its capital at " + n.c.cap[0] : "") + ".";
  if (n.type === "rc") return n.d[6] + ".";
  return sents(n.s, 2);
}
const adj = (id) => { const o = {}; (OUT[id] || []).forEach((l) => { o[l.to] = 1; }); (INN[id] || []).forEach((l) => { o[l.from] = 1; }); return o; };
function openConn(a, b) {
  let steps = bfs(a, b, "out"), kind = "fwd";
  if (!steps) { const back = bfs(b, a, "out"); if (back) { steps = back; kind = "rev"; const t = a; a = b; b = t; } }
  if (!steps) { steps = bfs(a, b, "any"); kind = "any"; }
  const A1 = N[a], B1 = N[b];
  let h = '<div class="hp"><div class="hp-k">How two things are connected</div><h3>' + esc(A1.title) + " and " + esc(B1.title) + "</h3>";
  if (!steps) { h += '<p class="why">The map has no chain of links between these two yet. Open either one to see what it is tied to.</p>' + lk(a) + lk(b) + "</div>"; show(h, "c:" + a + ":" + b, () => openConn(a, b)); return; }
  const chain = [a].concat(steps.map((s) => s.to)), k = steps.length, mid = chain.slice(1, -1);
  const span = Math.abs(B1.year - A1.year), yrs = span > 1 && A1.type !== "co" && B1.type !== "co" && !A1.c && !B1.c ? (span >= 10000 ? "tens of thousands of" : num(span)) + " years" : "";
  /* the answer */
  let ans;
  if (kind !== "any") {
    ans = k === 1 ? nm(a) + " led straight to " + nm(b) + ". " + esc(steps[0].how)
      : nm(a) + " is one of the causes of " + nm(b) + ", " + (k === 2 ? "by way of " + nm(mid[0]) : "through " + (k - 1) + " things in between: " + mid.map(nm).join(", then ")) + (yrs ? ". The whole chain covers " + yrs : "") + ".";
  } else {
    const turn = steps.findIndex((s, i) => i > 0 && s.fwd !== steps[i - 1].fwd), turns = steps.filter((s, i) => i > 0 && s.fwd !== steps[i - 1].fwd).length;
    const isCo = (id) => N[id].type === "co" || N[id].c;
    if (steps.every((s) => s.fwd) && isCo(b)) ans = nm(a) + (k === 1 ? " took place on what is now " + nm(b) + "." : " leads, through " + mid.map(nm).join(", then ") + ", to something that happened on what is now " + nm(b) + ".");
    else if (steps.every((s) => !s.fwd) && isCo(a)) ans = "What is now " + nm(a) + " is where " + (k === 1 ? nm(b) + " took place." : nm(chain[1]) + " took place, and that is tied to " + nm(b) + ".");
    else if (steps.every((s) => s.fwd)) ans = nm(a) + " is tied to " + nm(b) + (mid.length ? " through " + mid.map(nm).join(", then ") : "") + ". The ties are of place or membership, so this is a connection, not a cause.";
    else if (steps.every((s) => !s.fwd)) ans = nm(b) + " is one of the causes of " + nm(a) + ".";
    else if (turns === 1 && !steps[0].fwd) ans = "Neither led to the other. Both come down from the same thing, " + nm(chain[turn]) + ": one line of events runs from it to " + nm(a) + ", another to " + nm(b) + ".";
    else if (turns === 1 && steps[0].fwd) ans = "Neither led to the other. Both fed into the same thing, " + nm(chain[turn]) + (N[chain[turn]].type === "co" || N[chain[turn]].c ? ", the country where both took place" : "") + ".";
    else ans = "Neither led to the other in a straight line. They are joined through " + mid.map(nm).join(", ") + ".";
  }
  h += '<p class="ans"><b>In short.</b> ' + ans + "</p>";
  /* the reasoning, as prose: what the first thing was, then each link in the writer's own sentence, naming the next thing as it arrives */
  let para = nm(a) + (when(A1) ? " (" + esc(when(A1)) + ")" : "") + ": " + esc(lcf(what(a))) + " ", paras = [];
  steps.forEach((s, i) => {
    const v = s.to, last = i === k - 1, V = N[v];
    para += (s.fwd ? "" : '<span class="mute">Going back to a cause: </span>') + '<span class="br">' + esc(s.how) + "</span> ";
    if (!last) { para += (s.fwd ? "That is " : "That earlier cause is ") + nm(v) + (when(V) ? " (" + esc(when(V)) + ")" : "") + ": " + esc(lcf(what(v))) + " "; if ((i + 1) % 2 === 0) { paras.push(para); para = ""; } }
    else para += "Which is where " + nm(v) + (when(V) ? " (" + esc(when(V)) + ")" : "") + " comes in: " + esc(lcf(what(v)));
  });
  paras.push(para); h += paras.filter(Boolean).map((p) => '<p class="tell">' + p + "</p>").join("");
  /* what else the two share */
  const na = adj(a), nb = adj(b), inChain = {}; chain.forEach((id) => { inChain[id] = 1; });
  const both = Object.keys(na).filter((id) => nb[id] && !inChain[id]).sort((x, y) => (N[x].type === "st" ? 1 : 0) - (N[y].type === "st" ? 1 : 0) || N[x].year - N[y].year), share = [];
  const places = both.filter((id) => N[id].type === "co" || N[id].c), things = both.filter((id) => places.indexOf(id) < 0);
  if (things.length) share.push("Both are tied to " + things.slice(0, 6).map(nm).join(", ") + (things.length > 6 ? " and " + (things.length - 6) + " more" : "") + ".");
  if (places.length) share.push("Both took place on what is now " + places.slice(0, 8).map(nm).join(", ") + (places.length > 8 ? " and " + (places.length - 8) + " more countries" : "") + ".");
  const tA = A1.type, tB = B1.type, timed = (t, n) => t !== "co" && !n.c && t !== "era";
  if (timed(tA, A1) && timed(tB, B1)) { const ea = eraOf(A1.year), eb = eraOf(B1.year); share.push(ea === eb ? "Both belong to the same period, " + nm(ea.id) + "." : "They sit " + (yrs || "some years") + " apart: the first in the period " + nm(ea.id) + ", the second in " + nm(eb.id) + "."); }
  if (share.length) h += '<p class="tell"><b class="lead">What else joins them.</b> ' + share.join(" ") + "</p>";
  /* today */
  const nows = [b, a].concat(mid.slice().reverse()).map((id) => nowOf(N[id])).filter(Boolean).slice(0, 2);
  h += '<p class="tell"><b class="lead">What this has to do with today.</b> ' + (nows.length ? nows.map(esc).join(" ") : "No note on the present has been written for these two yet.") + "</p>";
  h += '<div class="acts"><button class="btn on" id="showln">&#9654; Draw it on the map again</button></div><div class="src">Written from the accounts and the hand-written links stored in this map; the sentences in white are those links. Nothing is looked up on the web. Click a name for its full account.</div></div>';
  const go = () => drawConn(chain, steps.map((s) => [s.from, s.to]));
  show(h, "c:" + a + ":" + b, () => openConn(a, b)); $("#showln").onclick = go; go();
}
/* the present-day note of anything on the map; for a country it is put together from the figures the map holds */
function nowOf(n) { if (n.now) return n.now; if (n.type === "co" || n.c) return coToday(n, true); return ""; }

/* ---------- clicking the map ---------- */
const tt = $("#ttip");
function tip(html, x, y) { if (!html) { tt.style.display = "none"; return; } tt.innerHTML = html; tt.style.display = "block"; tt.style.left = Math.min(innerWidth - tt.offsetWidth - 8, x + 14) + "px"; tt.style.top = Math.min(innerHeight - tt.offsetHeight - 8, y + 14) + "px"; }
let pop = null;

/* ---------- the guided tour (round sixty-six) ----------
   The opening box used to explain the map in five paragraphs. The user asked for one sentence, the war-dead figures and a button that
   starts a short tour: one step per part of the screen, each with a ring round the part it speaks of. */
const TOUR = [
  ["#tl .modes", "Two ways to watch", "<b>All of history</b> plays every year with all that is under way. <b>Major events, one by one</b> follows the most influential invasions in turn. Switching keeps the year."],
  ["#tlScroll", "The timeline", "Drag to move through time; click to jump to a year. The top row opens a description of the world in that period. Each part below it has a line under it: drag the line down to make that part taller and show names on its bars."],
  ["#tlPlay", "Playing", "Play or pause; the speed is beside it. <b>Even pace</b> slows the crowded centuries. Keys: Space, ← →, + −."],
  ["#tlWhy", "Why", "Switch it on, then click anything on the map to read why it happened."],
  ["#tlChart", "Chart of states", "One tall chart of every state since 3400 BCE. Time runs down it; each stream is a state, wider when it held more land."],
  ["#tr2", "Icons and switches", "Every icon and its meaning, with a switch to hide each kind of thing.", "In the box headed Key, on the right."],
  ["#key", "Search and lists", "Type a name to find any invasion, country, state, person, war, battle or thing.", "In the panel on the left, under the title."],
  ["#map", "Invasions and movements", "Coloured bands with small figures at the front. Click one for the full account: what came before, what was done, what it led to."],
  ["#map", "Borders and states", "Each coloured territory is a state; click it for its history. A square icon marks a change of border; click it for how and why. A conquest fills in step by step behind a dashed edge. The border data records only the border before and the border after, so the steps between the two are this map's estimate, not a record."],
  ["#map", "Boxes", "A box is the panel of text that opens on the right when you click something on the map or in a list. In it, a solid underline opens that name on this map and a dotted underline opens Wikipedia. At its top: ⇄ widens it, ▴ folds it, × closes it. Esc closes it and clears what it drew."]
];
let tourI = -1;
/* round sixty-seven: every step at once in one panel. Round sixty-eight: the user found numbers that pointed at nothing, and had to scroll.
   Now only a step with a ring on the screen carries a number (the same number as its ring), under its own heading; the steps about the map
   itself and about boxes sit under a second heading with no number, so nobody looks for a ring that is not there. The text shrinks, down
   to a floor, until the panel fits without scrolling. */
function tourShow() {
  tourI = 0; const card = $("#tour");
  if ($("#tr2").classList.contains("min")) $("#toggleTr2").click();
  if ($("#key").classList.contains("min")) $("#toggleKey").click();
  $$(".tring").forEach((r) => r.remove());
  $("#tl").classList.remove("tourc"); tourLay(false);
  /* on a small screen the steps do not fit above the full timeline, so its rows are folded to a strip while the tour is up */
  if (card.scrollHeight > card.clientHeight + 1) { $("#tl").classList.add("tourc"); tourLay(1); }
  /* smaller still: the panel takes the whole width above the timeline, over the side boxes; the two steps about those boxes lose
     their rings and say in words where the boxes are */
  if (card.scrollHeight > card.clientHeight + 1) tourLay(2);
}
function tourLay(tier) {
  const card = $("#tour"); $$(".tring").forEach((r) => r.remove());
  const ringed = [], plain = [];
  TOUR.forEach((st) => { const el = st[0] === "#map" || (tier === 2 && st[3]) ? null : $(st[0]), r = el && el.getBoundingClientRect(); if (r && r.width) ringed.push([st, r]); else plain.push(st[3] ? [st[0], st[1], "<i>" + st[3] + "</i> " + st[2]] : st); });
  const step = (st, n) => '<div class="tstep' + (n ? "" : " nr") + '">' + (n ? '<span class="tn">' + n + "</span>" : "") + "<h4>" + st[1] + "</h4><p>" + st[2] + "</p></div>";
  card.innerHTML = '<div class="tk">Guided tour<button class="btn on" id="tourEnd" type="button">Close</button></div>' +
    '<div class="tgh">Numbered: each of these has a ring with the same number on the screen.</div><div class="tgrid">' + ringed.map((x, i) => step(x[0], i + 1)).join("") + "</div>" +
    '<div class="tgrid tgplain">' + plain.map((st) => step(st, 0)).join("") + "</div>";
  card.classList.add("on"); $("#veil").classList.add("on", "tourv");
  /* the panel fills the open map between the side boxes and above the timeline */
  const L = $("#key").getBoundingClientRect(), R = $("#rcol").getBoundingClientRect(), T = $("#tl").getBoundingClientRect();
  const left = tier === 2 ? 12 : (L.width ? L.right : 0) + 12, right = tier === 2 ? innerWidth - 12 : (R.width ? R.left : innerWidth) - 12, bottom = T.height ? T.top - 12 : innerHeight - 12;
  const w = Math.max(320, right - left);
  card.style.left = (w > 320 ? left : (innerWidth - 320) / 2) + "px"; card.style.width = w + "px"; card.style.transform = "none"; card.style.top = "12px"; card.style.bottom = "auto"; card.style.maxHeight = Math.max(260, bottom - 12) + "px";
  card.classList.toggle("c4", w >= 900); card.classList.toggle("c3", w >= 540 && w < 900); card.classList.toggle("c2", w >= 380 && w < 540);
  let ts = 1; card.style.setProperty("--ts", ts); while (card.scrollHeight > card.clientHeight + 1 && ts > (tier === 0 ? 0.9 : 0.82)) { ts -= 0.03; card.style.setProperty("--ts", ts); }
  const rings = () => { $$(".tring").forEach((r) => r.remove()); ringed.forEach((x, i) => { const r = $(x[0][0]).getBoundingClientRect(), d = document.createElement("div"); d.className = "tring"; d.style.left = r.left - 4 + "px"; d.style.top = r.top - 4 + "px"; d.style.width = r.width + 8 + "px"; d.style.height = r.height + 8 + "px"; d.innerHTML = '<span class="tn">' + (i + 1) + "</span>"; document.body.appendChild(d); }); };
  /* drawn now, and again once the side boxes have settled to the timeline's new height */
  rings(); clearTimeout(tourLay.t); tourLay.t = setTimeout(() => { if (tourI >= 0) rings(); }, 450);
  $("#tourEnd").onclick = tourEnd;
}
function tourEnd() { tourI = -1; $("#tl").classList.remove("tourc"); $("#tour").classList.remove("on"); $$(".tring").forEach((r) => r.remove()); $("#veil").classList.remove("on", "tourv"); }

/* ---------- the chart of states through time (round sixty-eight) ----------
   The user asked for a timeline view like John B. Sparks's Histomap of 1931 (David Rumsey Map Collection): time runs down the page and
   each state is a coloured stream. Sparks drew width as his own judgement of "relative power". Here width is measured: the land a state
   holds in the border data in that year, worked out from its outlines. Every state is drawn, none left out or merged; a state too small
   for a pixel shows as a hairline. States are set side by side west to east in seven parts of the world and keep their place, so
   streams never cross. Built on first opening (about half a second), not at page load. */
const HMINFO = {
  st: "<b>Share of land held by states</b><br>Each stream is as wide as that state's share of all the land held by states in that year. The streams always fill the chart from side to side, so a state's width shows how large it was next to the other states of its time, not next to the whole Earth.",
  land: "<b>Share of all land</b><br>Each stream is as wide as that state's share of all the land on Earth outside Antarctica. The blank space at the sides is land that no state in the border data held in that year, so early centuries are mostly blank."
};
const HM = { built: false, zoom: 3.375, land: false, T: [], order: [], A: null, tot: null };
const HM_PAL = ["#b9736f", "#8e9a80", "#7d94a4", "#bda598", "#9a879f", "#6f8f8a", "#a8a39b", "#c08f86", "#7f8a6c", "#93a3b3"];
const HM_REG = ["The Americas", "Europe", "Africa", "West and Central Asia", "South Asia", "East and South-East Asia", "Oceania"];
const HM_LAND = 134e6; /* km² of land outside Antarctica, rounded */
function hmRegion(x, y) { if (x < -28) return 0; if (x > 110 && y < -9) return 6; if (x > 140 && y < 2) return 6; if (x < 45 && y >= 36 && !(x >= 26 && y < 42)) return 1; if (x < 52 && y < 36 && !(x >= 34 && y >= 12)) return 2; if (x < 62 || (x < 90 && y >= 35)) return 3; if (x < 92 && y < 35) return 4; return 5; }
function hmSph(r) { let a = 0; for (let i = 0; i < r.length - 1; i++) { let dx = r[i + 1][0] - r[i][0]; if (dx > 180) dx -= 360; else if (dx < -180) dx += 360; a += dx * RAD * (2 + Math.sin(r[i][1] * RAD) + Math.sin(r[i + 1][1] * RAD)); } return Math.abs(a) * 6371 * 6371 / 2; }
/* years on the page: early millennia are squeezed, recent centuries opened out, as on the timeline */
const HM_SC = [[-3400, 0], [-1000, 300], [500, 760], [1500, 1280], [1800, 1680], [NOW, 2420]];
function hmY(y) { y = Math.max(HM_SC[0][0], Math.min(NOW, y)); for (let i = 1; i < HM_SC.length; i++) if (y <= HM_SC[i][0]) { const a = HM_SC[i - 1], b = HM_SC[i]; return (a[1] + ((y - a[0]) / (b[0] - a[0])) * (b[1] - a[1])) * HM.zoom; } return 0; }
function hmYear(py) { py /= HM.zoom; for (let i = 1; i < HM_SC.length; i++) if (py <= HM_SC[i][1]) { const a = HM_SC[i - 1], b = HM_SC[i]; return Math.round(a[0] + ((py - a[1]) / (b[1] - a[1])) * (b[0] - a[0])); } return NOW; }
function hmBuild() {
  const T = []; const seen = {}; RC.forEach((r) => { if (!seen[r[1]]) { seen[r[1]] = 1; T.push(r[1]); } }); T.sort((a, b) => a - b); if (T[T.length - 1] < NOW) T.push(NOW);
  const K = T.length, A = ST.map(() => null), tot = new Float64Array(K), ki = {}; T.forEach((t, k) => { ki[t] = k; });
  RC.forEach((r) => { let km = 0; r[6].forEach((p) => p.forEach((ri, h) => { const a = hmSph(unring(B.rings[ri], true)); km += h ? -a : a; })); if (km <= 0) return; const a = A[r[0]] || (A[r[0]] = new Float64Array(K)); for (let k = ki[r[1]]; k < K && T[k] <= r[2]; k++) { a[k] += km; tot[k] += km; } });
  const order = ST.filter((s) => A[s.si]).map((s) => { let w = 0, x = 0, y = 0; s.recs.forEach((i) => { const r = RC[i], q = r[5] * r[5] * Math.max(1, r[2] - r[1]); w += q; x += r[3] * q; y += r[4] * q; }); x /= w; y /= w; return { s, x, reg: hmRegion(x, y) }; }).sort((a, b) => a.reg - b.reg || a.x - b.x);
  order.forEach((o, i) => { o.col = HM_PAL[(i * 3) % HM_PAL.length]; });
  HM.T = T; HM.A = A; HM.tot = tot; HM.order = order; HM.built = true;
}
function hmDraw() {
  if (!HM.built) hmBuild();
  const box = $("#hmScroll"), W = Math.max(720, box.clientWidth), GL = 62, GR = Math.max(170, Math.min(300, W * 0.2)), CW = W - GL - GR, PT = 14, H = hmY(NOW) + PT + 30, T = HM.T, K = T.length, A = HM.A, O = HM.order;
  const den = (k) => (HM.land ? Math.max(HM_LAND, HM.tot[k]) : HM.tot[k]) || 1, off = (k) => (HM.land ? (1 - HM.tot[k] / den(k)) / 2 : 0);
  const ys = T.map((t) => PT + hmY(t)), cum = new Float64Array(K), parts = [], labs = [], regS = []; let lastReg = -1;
  for (let k = 0; k < K; k++) cum[k] = off(k) * CW;
  O.forEach((o) => {
    while (lastReg < o.reg) { lastReg++; regS[lastReg] = Float32Array.from(cum, (c) => GL + c); }
    const a = A[o.s.si]; let k0 = -1, k1 = -1; for (let k = 0; k < K; k++) if (a[k] > 0) { if (k0 < 0) k0 = k; k1 = k; }
    let best = 0, bk = k0, tall = [0, 0, 0], run = -1, d = "";
    /* one outline for each unbroken run of years; a state that leaves the map and comes back is two shapes, with no line between */
    for (let k = k0; k <= k1; k++) { if (!(a[k] > 0)) continue; let e = k; while (e < k1 && a[e + 1] > 0) e++;
      const Lp = [], Rp = [], lo = Math.max(0, k - 1), hi = Math.min(K - 1, e + 1);
      for (let j = lo; j <= hi; j++) { const w = (a[j] / den(j)) * CW, x = GL + cum[j]; Lp.push(x.toFixed(1) + " " + ys[j].toFixed(1)); Rp.push((x + w).toFixed(1) + " " + ys[j].toFixed(1)); }
      /* the last year holds its width to the foot of the chart */
      if (e === K - 1) { const w = (a[e] / den(e)) * CW, x = GL + cum[e]; Lp.push(x.toFixed(1) + " " + (ys[e] + 16)); Rp.push((x + w).toFixed(1) + " " + (ys[e] + 16)); }
      d += "M" + Lp.join("L") + "L" + Rp.reverse().join("L") + "Z"; k = e; }
    for (let k = k0; k <= k1; k++) { const w = (a[k] / den(k)) * CW; if (w > best) { best = w; bk = k; }
      if (w >= 12) { if (run < 0) run = k; if (ys[k] - ys[run] > tall[0]) tall = [ys[k] - ys[run], run, k]; } else run = -1; }
    for (let k = 0; k < K; k++) cum[k] += (a[k] / den(k)) * CW;
    parts.push('<path class="hs' + (best < 3 ? " th" : "") + '" data-si="' + o.s.si + '" fill="' + o.col + '" d="' + d + '"/>');
    const x0 = GL + cum[bk] - best;
    labs.push({ o, best, cx: x0 + best / 2, cy: ys[bk], bk, tall, a });
  });
  /* names: written across a stream where it is wide enough, or down it where it is narrow but long; left out where neither fits or
     another name is already there, since words must never lie on each other. Pointing at a stream always names it. */
  while (lastReg < HM_REG.length) { lastReg++; regS[lastReg] = Float32Array.from(cum, (c) => GL + c); }
  HM.regS = regS; HM.ys = ys;
  const ny = PT + hmY(Math.max(-3400, S.year)), nowTxt = "The map is at " + fy(S.year), nowB = [GL + 6, ny - 22, GL + 14 + nowTxt.length * 6.6, ny + 2];
  const placed = S.year >= -3400 ? [nowB] : [], hit = (b) => placed.some((p) => !(b[2] < p[0] || b[0] > p[2] || b[3] < p[1] || b[1] > p[3]));
  const txt = [];
  labs.sort((p, q) => q.best - p.best).forEach((l) => {
    const n = l.o.s.n, cw = 0.54;
    for (const fs of [15, 13, 11, 9.5]) { const tw = n.length * fs * cw + 6; if (l.best < tw) continue; const b = [l.cx - tw / 2, l.cy - fs * 0.75, l.cx + tw / 2, l.cy + fs * 0.75]; if (b[1] < PT || hit(b)) continue; placed.push(b); txt.push('<text x="' + l.cx.toFixed(1) + '" y="' + (l.cy + fs * 0.34).toFixed(1) + '" text-anchor="middle" font-size="' + fs + '">' + esc(n) + "</text>"); return; }
    const fs = 10, th = n.length * fs * cw + 8; if (l.tall[0] >= th) { const k = Math.round((l.tall[1] + l.tall[2]) / 2); let c = 0; for (const o of O) { if (o === l.o) break; c += (A[o.s.si][k] / den(k)) * CW; } const w = (l.a[k] / den(k)) * CW, x = GL + off(k) * CW + c + w / 2, y = ys[k], b = [x - 6, y - th / 2, x + 6, y + th / 2]; if (w < 12 || hit(b)) return; placed.push(b); txt.push('<text transform="translate(' + x.toFixed(1) + " " + y.toFixed(1) + ') rotate(90)" text-anchor="middle" font-size="' + fs + '" dy="3.4">' + esc(n) + "</text>"); }
  });
  /* years down both sides */
  const tk = []; const stepY = (y) => (y < -1000 ? 200 : y < 1500 ? 100 : y < 1800 ? 50 : 25);
  for (let y = -3400; y <= NOW; y += stepY(y) / (HM.zoom >= 2 ? 2 : 1)) { const py = PT + hmY(y); tk.push('<line x1="' + (GL - 6) + '" x2="' + (GL + CW + 6) + '" y1="' + py + '" y2="' + py + '" stroke="#2b2422" stroke-opacity=".16"/><text class="yt" x="' + (GL - 9) + '" y="' + (py + 3.5) + '" text-anchor="end">' + fy(y) + "</text>"); }
  /* the written accounts down the right side: a dot at each one's first year, its title where there is room */
  const evs = [], used = []; EV.filter((e) => e.y[0] >= -3400).sort((a, b) => a.y[0] - b.y[0]).forEach((e) => { const py = PT + hmY(e.y[0]), x = GL + CW + 14; evs.push('<circle class="evd" data-ev="' + e.id + '" cx="' + x + '" cy="' + py + '" r="3.2"/>'); const b = [py - 6.5, py + 6.5]; if (used.some((u) => !(b[1] < u[0] || b[0] > u[1]))) return; used.push(b); const mx = Math.floor((GR - 30) / 5.7), t = e.title.length > mx ? e.title.slice(0, mx - 1) + "…" : e.title; evs.push('<text class="ev" data-ev="' + e.id + '" x="' + (x + 8) + '" y="' + (py + 3.6) + '">' + esc(t) + "</text>"); });
  $("#hmIn2").style.height = H + "px";
  $("#hmIn2").innerHTML = '<svg width="' + W + '" height="' + H + '" viewBox="0 0 ' + W + " " + H + '">' + tk.join("") + parts.join("") + txt.join("") + evs.join("") + (S.year >= -3400 ? '<line class="nowl" x1="' + (GL - 40) + '" x2="' + (GL + CW + 10) + '" y1="' + ny + '" y2="' + ny + '"/><rect x="' + nowB[0] + '" y="' + (ny - 20) + '" width="' + (nowB[2] - nowB[0]) + '" height="18" rx="3" fill="#5a2f33"/><text class="nowt" x="' + (GL + 11) + '" y="' + (ny - 7) + '">' + nowTxt + "</text>" : "") + "</svg>";
  hmRegShow();
  $("#hmSub").innerHTML = "Time runs down the page, from 3400 BCE at the top to today. Each coloured stream is one state, placed west to east, and its width is " + (HM.land ? "its share of all the land on Earth outside Antarctica; the blank sides are land outside every state in the border data" : "its share of all the land held by states in that year") + ". The layout follows John B. Sparks's <a href=\"https://www.davidrumsey.com/luna/servlet/detail/RUMSEY~8~1~200375~3001080\" target=\"_blank\" rel=\"noopener\">Histomap</a> of 1931, which drew width as his own judgement of power; here it is land area measured from the border data, which is not the same as power or numbers of people. Point at a stream for its name and size. Click it to open that state on the map in that year. The dots on the right are this map's " + EV.filter((e) => e.y[0] >= -3400).length + " written accounts from these years.";
  $("#hmSt").classList.toggle("on", !HM.land); $("#hmLand").classList.toggle("on", HM.land);
}
/* the seven parts of the world shift as states grow and shrink, so the headings follow the year at the top of the window */
function hmRegShow() { if (!HM.regS) return; const top = $("#hmScroll").scrollTop + 26; let k = 0; while (k < HM.ys.length - 1 && HM.ys[k + 1] <= top) k++;
  $("#hmReg").innerHTML = HM_REG.map((n, i) => { const x0 = HM.regS[i][k], w = HM.regS[i + 1][k] - x0; return w > 1 ? '<span style="left:' + x0.toFixed(0) + "px;width:" + w.toFixed(0) + 'px" title="' + n + '">' + (w > n.length * 7.6 + 8 ? n : w > 46 ? n.split(" ")[n.split(" ").length - 1] : "") + "</span>" : ""; }).join(""); }
function hmOpen() { pause(); $("#hm").classList.add("open"); hmDraw(); hmNow(); }
function hmNow() { $("#hmScroll").scrollTop = Math.max(0, hmY(Math.max(-3400, S.year)) - $("#hmScroll").clientHeight / 2); }
function hmClose() { $("#hm").classList.remove("open"); tip(""); }
function hmAt(ev) { const r = $("#hmIn2").getBoundingClientRect(), y = hmYear(ev.clientY - r.top - 14), T = HM.T; let k = 0; while (k < T.length - 1 && T[k + 1] <= y) k++; return { y, k }; }
function hmInit() {
  $("#tlChart").onclick = hmOpen; $("#hmScroll").addEventListener("scroll", hmRegShow, { passive: true }); $("#hmX").onclick = hmClose; $("#hmNow").onclick = hmNow;
  $("#hmSt").onclick = () => { HM.land = false; hmDraw(); }; $("#hmLand").onclick = () => { HM.land = true; hmDraw(); };
  /* round seventy-five: the two width buttons explain themselves in a box on hover */
  [["#hmSt", HMINFO.st], ["#hmLand", HMINFO.land]].forEach(([s, h]) => { const b = $(s); b.addEventListener("mouseenter", (ev) => tip(h, ev.clientX, ev.clientY)); b.addEventListener("mousemove", (ev) => tip(h, ev.clientX, ev.clientY)); b.addEventListener("mouseleave", () => tip("")); });
  const zoom = (f) => { const sc = $("#hmScroll"), mid = hmYear(sc.scrollTop + sc.clientHeight / 2 - 14); HM.zoom = Math.max(0.5, Math.min(4, HM.zoom * f)); hmDraw(); sc.scrollTop = hmY(mid) + 14 - sc.clientHeight / 2; };
  $("#hmIn").onclick = () => zoom(1.5); $("#hmOut").onclick = () => zoom(1 / 1.5);
  const box = $("#hmIn2");
  box.addEventListener("mousemove", (ev) => { const t = ev.target, si = t.getAttribute && t.getAttribute("data-si"), id = t.getAttribute && t.getAttribute("data-ev");
    if (si != null) { const s = ST[+si], q = hmAt(ev), a = HM.A[+si], km = a[q.k]; tip("<b>" + esc(s.n) + "</b><br>" + fy(q.y) + (km > 0 ? ": about " + num(r2(km)) + " km², " + (100 * km / HM.tot[q.k]).toFixed(km / HM.tot[q.k] < 0.01 ? 2 : 1) + "% of the land held by states" : ": not on the map in this year") + '<br><span class="mute">On the map ' + fspan(s.y[0], Math.min(s.y[1], NOW)) + ". Click to open it there.</span>", ev.clientX, ev.clientY); }
    else if (id && N[id]) tip("<b>" + esc(N[id].title) + "</b><br>" + fspan(N[id].y[0], N[id].y[1]) + '<br><span class="mute">Click to open this account.</span>', ev.clientX, ev.clientY); else tip(""); });
  box.addEventListener("mouseleave", () => tip(""));
  box.addEventListener("click", (ev) => { const t = ev.target, si = t.getAttribute && t.getAttribute("data-si"), id = t.getAttribute && t.getAttribute("data-ev");
    if (si != null) { const s = ST[+si], q = hmAt(ev), y = Math.max(s.y[0], Math.min(Math.min(s.y[1], NOW), q.y)); hmClose(); pause(); openState(s); goYear(y); }
    else if (id && N[id]) { hmClose(); openEvent(N[id]); } });
  addEventListener("resize", () => { if ($("#hm").classList.contains("open")) hmDraw(); });
}

/* ---------- the Why switch (round sixty-six) ----------
   The user asked for a Why button: while it is on, a click on anything on the map opens a small box saying why it happened, in place of
   the full page. An account gives its one-line reason and what led to it; a border change its how-and-why note; a state what came
   before it; a battle the account or war it belongs to. Records with no written reason (cities, forts, bases, pirate attacks) say so. */
let WHYC = null;
const whyArm = (ev) => { WHYC = S.why ? ev.lngLat : null; if (WHYC) setTimeout(() => { WHYC = null; }, 0); };
const WHY_UNCHK = "Written for this map from general knowledge; not yet checked against sources.";
function whyBox(title, kind, body, go, goLabel, note) {
  const ll = WHYC; WHYC = null; pause();
  popup(ll, '<div class="pp whyp"><div class="pp-k">Why it happened</div><h4>' + esc(title) + '</h4><div class="mute" style="font-size:11.4px;margin-bottom:5px">' + esc(kind) + '</div><div class="pp-why whys">' + body + "</div>" + (note ? '<div class="mute" style="font-size:10.8px;margin:4px 0 6px">' + esc(note) + "</div>" : "") + (go && N[go] ? lk(go, goLabel) : "") + "</div>");
}
const cap1 = (t) => (t ? t.charAt(0).toUpperCase() + t.slice(1) : "");
function whyEv(e) { whyBox(e.t, kindOf(e) + " \u00b7 " + fspan(e.y[0], e.y[1]), (e.why ? "<p><b>" + esc(cap1(e.why)) + (/[.!?]$/.test(e.why) ? "" : ".") + "</b></p>" : "") + (e.b ? '<div class="pp-k" style="margin-top:6px">What led to it</div><p>' + lx(e.b, ECX(e)) + "</p>" : ""), e.id, "Open the full account", WHY_UNCHK); }
function whyMove(i) { const m = MV[i], wy = mvWhy(i); whyBox(mvShort(m), "Border change, " + fy(m[0]) + " · " + MVLAB[mvCat(i)].replace(/\s*\(.*\)$/, ""), "<p>" + (wy.k === "hand" ? lx(wy.t, { y: m[0], c: SNAMES[m[1]] }) : esc(wy.t)) + "</p>", wy.go, "Open the account", WHY_NOTE[wy.k]); }
function whyState(st) { const w = WI.sthist && WI.sthist[st.n]; whyBox(st.n, "State \u00b7 on the map " + fspan(st.y[0], st.y[1]), w ? '<div class="pp-k">What came before it</div><p>' + lx(w.b, { self: st.id, c: st.n }) + '</p><div class="pp-k" style="margin-top:6px">How it ended</div><p>' + lx(w.n, { self: st.id, c: st.n }) + "</p>" : "<p>No history has been written for this state yet, so the map has no reason to give for it.</p>", st.id, "Open its full history", w ? WHY_UNCHK : ""); }
function whyTied(n, kind) {
  const tied = (INN[n.id] || []).map((l) => l.from).filter((id) => N[id]); let h = "";
  tied.forEach((id) => { const t = N[id]; h += "<p>Part of <b>" + esc(t.title) + "</b>" + (t.type === "ev" && t.why ? ": " + esc(t.why) + (/[.!?]$/.test(t.why) ? "" : ".") : t.type === "war" && t.d && t.d.ext ? ". " + esc(t.d.ext.split(/(?<=\.)\s/)[0]) : ".") + "</p>"; });
  whyBox(n.n || n.title, kind, h || "<p>The record of this one gives its place, date and sides, but no reason, and the map ties it to no written account.</p>", tied[0] || n.id, tied[0] ? "Open what it was part of" : "Open its page", tied.some((id) => N[id].type === "ev") ? WHY_UNCHK : "");
}
function whyEnt(n) { whyBox(n.n, kindOf(n), "<p>" + lx(n.b || n.s || "", { y: n.y, self: n.id, c: n.n }) + "</p>", n.id, "Open its page", WHY_UNCHK); }
const WHY_NONE = '<div class="pp-k">Why it happened</div><div class="pp-why" style="margin-bottom:8px">The map\'s record of this gives what, where and when, but no reason.</div>';
function popup(ll, h, again) {
  if (WHYC) { WHYC = null; h = h.replace('<div class="pp">', '<div class="pp">' + WHY_NONE); }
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
  if (WHYC) return whyTied(BT[i], "Battle or other armed clash \u00b7 " + fspan(BT[i].d[2], BT[i].d[3]));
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
/* Round one hundred and ten: opening a battle or a war takes the map to its place and its first year at once, with a ring on the spot.
   A battle is shown close in. A war is framed on the battles recorded as part of it when they fit in one view, otherwise on the place chosen for its mark. */
function focusOn(n) {
  if (!ready || !isFinite(n.at[0]) || n.at[0] == null) return;
  if (n.noAt) { goYear(n.y[0]); return; }      /* a war with no one place (the Cold War): the year only */
  goYear(n.y[0]); S.free = true; S.sel = n.id; put("wi-sel", [ptF(n.at, {})], n.id);
  if (n.type === "war") { const pts = (OUT[n.id] || []).filter((l) => N[l.to].type === "bt").map((l) => N[l.to].at); pts.push(n.at); const f = pts.length > 2 && fitOf(pts, 5, 10); if (f) return map.flyTo({ center: f.center, zoom: f.zoom, padding: f.padding, duration: 1200 }); return map.flyTo({ center: n.at, zoom: 3.2, padding: camPad(), duration: 1200 }); }
  map.flyTo({ center: n.at, zoom: Math.min(5.5, ZCAP), padding: camPad(), duration: 1200 });
}
/* Around You Today for a war: its own text (data/warnow*.js, keyed by the war's name in the list) or, where this map has a written
   account of the same war, that account's. A battle shows the text of the account or war it was part of, and says whose it is. */
const WARNOW = WI.warnow || {};
function warNow(w) { if (WARNOW[w.n]) return { t: WARNOW[w.n], from: null }; const l = (INN[w.id] || []).find((x) => N[x.from].type === "ev" && N[x.from].now); return l ? { t: N[l.from].now, from: N[l.from], part: !!WARPART[w.n] } : null; }
function nowBlock(x, lead) { return x ? '<div class="hp-h">Around You Today</div>' + (lead || x.from ? '<p class="kv">' + (lead || "") + (x.from ? (x.part ? "This war has no text of its own here. This is from the account that covers part of it, or tells it as part of a longer story, <b data-go=\"" : "From this map&rsquo;s account of the same war, <b data-go=\"") + x.from.id + '\">' + esc(x.from.t) + "</b>." : "") + "</p>" : "") + '<div class="now">' + esc(x.t) + "</div>" : ""; }
function btNow(n, tied) {
  const ev = tied.map((l) => N[l.from]).find((e) => e.type === "ev" && e.now); if (ev) return nowBlock({ t: ev.now, from: null }, "This battle has no text of its own. This is from the account it was part of, <b data-go=\"" + ev.id + '\">' + esc(ev.t) + "</b>.");
  const w = tied.map((l) => N[l.from]).find((e) => e.type === "war") || (n.d[5] || "").split("; ").map((x) => WBY[norm(x)]).find(Boolean), x = w && warNow(w);
  return x ? nowBlock({ t: x.t, from: null }, "This battle has no text of its own. This is from the war it was part of, <b data-go=\"" + w.id + '\">' + esc(w.n) + "</b>.") : "";
}
function openBattle(n) {
  if (WHYC) return whyTied(n, "Battle \u00b7 " + fspan(n.y[0], n.y[1]));
  const d = n.d, wt = btWiki(d), tied = (INN[n.id] || []), acc = accountsNear(d[0], d[1], d[2], []).filter((e) => !tied.some((l) => l.from === e.id));
  let h = '<div class="hp"><div class="hp-k">Battle or other armed clash &middot; ' + esc(fspan(d[2], d[3])) + "</div><h3>" + esc(n.n) + '</h3><div class="acts top"><button class="btn on" id="showbt">Show it on the map</button></div><figure id="pic"></figure>' + btFacts(d);
  if (tied.length) h += '<div class="hp-h">What It Was Part Of</div>' + tied.map((l) => lk(l.from, l.how)).join("");
  if (acc.length) h += '<div class="hp-h">Accounts Covering This Place and Time</div><p class="kv">Chosen by place and year. The battle\'s own record does not name them.</p>' + acc.map((e) => lk(e.id)).join("");
  h += lk(eraOf(d[2]).id, "The world at this time") + btNow(n, tied);
  h += '<div class="src">Record from ' + btSrc(d) + ", which take it from Wikipedia" + (wt ? ': <a href="' + esc(wikiUrl(wt)) + '" target="_blank" rel="noopener">' + esc(wt) + "</a>" : "") + ". This map has not written its own account of this battle.</div></div>";
  show(h, n.id, () => openBattle(n)); $("#showbt").onclick = () => focusOn(n); if (wt) picture(wt, $("#pic")); focusOn(n);
}
function openWar(n) {
  if (WHYC) return whyTied(n, "War \u00b7 " + fspan(n.y[0], n.y[1]));
  const w = n.d, wt = w.u ? decodeURIComponent(w.u.split("/wiki/")[1] || "").replace(/_/g, " ") : n.n;
  let h = '<div class="hp"><div class="hp-k">War &middot; ' + esc(w.date || fspan(n.y[0], n.y[1])) + "</div><h3>" + esc(n.n) + '</h3><div class="acts top"><button class="btn on" id="showbt">Show it on the map</button></div><figure id="pic"></figure>';
  h += frow("Fought by", w.comb) + frow("Where", w.loc) + frow("Deaths", w.deaths) + frow("Share of the world's people then", w.share);
  if (w.ext) h += '<p class="why">' + esc(w.ext) + "</p>";
  h += linksHtml(n.id) + lk(eraOf(n.y[0]).id, "The world when it began") + nowBlock(warNow(n));
  h += '<div class="src">Death toll from Wikipedia\'s <a href="https://en.wikipedia.org/wiki/List_of_wars_by_death_toll" target="_blank" rel="noopener">List of wars by death toll</a> (CC BY-SA 4.0), as read ' + esc(X.warsRead || "") + '. The account is the opening of the Wikipedia article <a href="' + esc(w.u || wikiUrl(wt)) + '" target="_blank" rel="noopener">' + esc(wt) + "</a>." + (n.atName ? " On the map the war&rsquo;s mark is at " + esc(n.atName) + ", a centre of the fighting chosen by hand for this map; it stands for the whole war and is not its only place." : w.dotHow ? " " + esc(w.dotHow) : "") + ((w.refs || []).length ? "<br>Sources the list cites for the toll: " + w.refs.map((r) => '<a href="' + esc(r.u) + '" target="_blank" rel="noopener">' + esc(r.t) + "</a>").join("; ") + "." : "") + "</div></div>";
  show(h, n.id, () => openWar(n)); wireThread(n.id); $("#showbt").onclick = () => focusOn(n); picture(wt, $("#pic")); focusOn(n);
}
const coRow = (c) => '<div class="lk" data-go="' + c.id + '"><b>Today this is ' + esc(c.title) + "</b><span>Its whole history: who held it, who invaded it, what was fought on it</span></div>";
const RSRC = ["Wikidata", "OpenStreetMap", "Wikidata", "Wikidata, OpenStreetMap and the US Department of Defense register", "Wikidata", "Wikidata and OpenStreetMap", "Wikidata"];
function recPopup(i) {
  const r = REC[i], c = coAt(r[1], r[2]);
  let h = '<div class="pp"><h4>' + esc(r[5]) + '</h4><div class="mute" style="font-size:11.6px;margin-bottom:5px">' + esc(RCAT[r[0]]) + " &middot; " + esc(fspan(r[3], r[4] == null ? r[3] : r[4])) + (r[4] == null && r[0] > 1 ? " and after" : "") + '</div><div style="font-size:12.2px;margin:4px 0 6px">' + esc(r[6]) + "</div>";
  h += (c ? coRow(c) : "") + lk(eraOf(r[3]).id, "The world at this time") + '<div class="mute" style="font-size:11px;margin-top:4px">Record from ' + RSRC[r[0]] + (r[7] ? ': <a href="' + esc(r[7]) + '" target="_blank" rel="noopener" style="color:var(--accent-hi)">open it</a>' : "") + ". Copied from the Wars, Militaries and Weapons map; not checked by this map.</div></div>";
  popup([r[1], r[2]], h, () => recPopup(i));
}
const CKIND = ["fighting between a state and an armed group, or between two states", "fighting between armed groups", "an armed group or a state killing civilians"];
function clashPopup(i) {
  const r = CL[i], c = coAt(r[0], r[1]), same = []; for (let j = 0; j < CL.length; j++) if (CL[j][0] === r[0] && CL[j][1] === r[1] && CL[j][2] === r[2]) same.push(CL[j]);
  let h = '<div class="pp"><h4>Armed clashes here in ' + r[2] + '</h4><div class="mute" style="font-size:11.6px;margin-bottom:5px">Counted for the half-degree square (about 55 km across) around this point</div>';
  h += same.map((x) => '<div style="font-size:12.2px;margin:3px 0">' + num(x[4]) + (x[4] === 1 ? " event" : " events") + ", " + num(x[5]) + (x[5] === 1 ? " death" : " deaths") + ": " + CKIND[x[3]] + "</div>").join("");
  h += (c ? coRow(c) : "") + '<div class="mute" style="font-size:11px;margin-top:4px">Uppsala Conflict Data Program, Georeferenced Event Dataset (CC BY 4.0), 1989 to 2019, summed by square and year. Each event, with who fought, is on the <a href="https://welcometoyourgalaxy.github.io/maps/wars_militaries_weapons.html" target="_blank" rel="noopener" style="color:var(--accent-hi)">Wars, Militaries and Weapons map</a>.</div></div>';
  popup([r[0], r[1]], h, () => clashPopup(i));
}
/* ---------- a country of today: its own history, in the same order as the world's ---------- */
function coData(n) {
  if (n._d) return n._d; const ci = n.ci, d = { ev: (INN[n.id] || []).filter((l) => N[l.from].type === "ev").map((l) => l.from), wars: (INN[n.id] || []).filter((l) => N[l.from].type === "war").map((l) => l.from), bt: [], mv: [], pi: 0 };
  PLC.btc.forEach((c, i) => { if (c === ci) d.bt.push(i); }); PLC.mvc.forEach((c, i) => { if (c === ci) d.mv.push(i); }); const iso = n.c.iso; PI.forEach((r) => { if (r[8] === iso) d.pi++; });
  return (n._d = d);
}
function coToday(n, brief) {
  const c = n.c, d = coData(n), t = [], N0 = (v) => num(v);
  const live = d.wars.filter((id) => N[id].d.y1 == null);
  if (live.length) t.push((live.length === 1 ? "One war" : live.length + " wars") + " on Wikipedia's list of the deadliest " + (live.length === 1 ? "is" : "are") + " still being fought on its soil: " + live.map((id) => N[id].title + " (since " + N[id].y[0] + ")").join("; ") + ".");
  if (c.rf && (c.rf[0] || c.rf[1])) t.push((c.rf[0] ? N0(c.rf[0]) + " people from " + n.title + " were living abroad as refugees or asylum seekers at the end of 2024" : "") + (c.rf[0] && c.rf[1] ? ", and " : "") + (c.rf[1] ? N0(c.rf[1]) + " were displaced inside the country" : "") + " (UNHCR).");
  if (c.rh) t.push("It hosted " + N0(c.rh) + " refugees and asylum seekers from elsewhere.");
  if (c.alli) t.push("Military alliances, as Wikidata records them: " + c.alli.replace(/, or no end recorded/g, "").split(/\s*\n\s*|\s*\|\s*/).join("; ") + ".");
  if (d.pi) t.push(N0(d.pi) + " pirate attacks were reported nearest its coast between 1993 and 2020.");
  if (!brief) { const last = (c.held || []).filter((h) => h[2] >= 2020).map((h) => SNAMES[h[0]]); if (last.length) t.push("The border data draws " + (c.cap[0] || "its centre") + " inside " + last.join(" and ") + " today."); }
  return t.join(" ");
}
/* a country's history told in order, in sentences: who held it, who came, why, and what it left. Written from the map's accounts and records. */
function coStory(n) {
  const c = n.c, d = coData(n), held = c.held || [], cap = c.cap[0] || "the middle of the country", name = n.title, evHow = {}; (INN[n.id] || []).forEach((l) => { evHow[l.from] = l.how; });
  const firstY = held.length ? held[0][1] : 99999, early = d.ev.filter((id) => N[id].y[0] < firstY && N[id].y[0] < -1000).sort((a, b) => N[a].y[0] - N[b].y[0]);
  let before = "";
  if (early.length) before += early.map((id) => nm(id) + " (" + esc(when(N[id])) + "): " + esc(lcf(N[id].why)) + " " + esc(evHow[id] || "")).join(" ");
  before += (before ? " " : "") + (held.length ? "The first state the border data draws over " + esc(cap) + " is " + '<b data-go="s' + held[0][0] + '">' + esc(SNAMES[held[0][0]]) + "</b>, from " + esc(fy(held[0][1])) + "." : "The border data draws no state over " + esc(cap) + " until the present one.");
  const paras = [];
  ERAS.forEach((r) => {
    const inE = (y0, y1) => y0 <= r.y[1] && y1 >= r.y[0];
    const hs = held.filter((x) => inE(x[1], x[2])), evs = d.ev.filter((id) => early.indexOf(id) < 0 && N[id].y[0] >= r.y[0] && N[id].y[0] <= r.y[1]).sort((a, b) => N[a].y[0] - N[b].y[0]);
    const sameAs = {}; evs.forEach((id) => (OUT[id] || []).forEach((l) => { if (N[l.to].type === "war") sameAs[l.to] = 1; }));
    const ws = d.wars.filter((id) => !sameAs[id] && N[id].y[0] >= r.y[0] && N[id].y[0] <= r.y[1] && !(INN[id] || []).some((l) => N[l.from].type === "ev")), bts = d.bt.filter((i) => BT[i].y[0] >= r.y[0] && BT[i].y[0] <= r.y[1]), mvs = d.mv.filter((i) => MV[i][0] >= r.y[0] && MV[i][0] <= r.y[1]).sort((a, b) => MV[b][5] - MV[a][5]);
    if (!evs.length && !ws.length && !bts.length && !mvs.length && hs.length < 2) return;
    let t = "";
    const names = hs.map((x) => SNAMES[x[0]]).filter((x, i, a) => a.indexOf(x) === i);
    if (names.length === 1) t += esc(cap) + " was held by " + esc(names[0]) + ". "; else if (names.length > 1) t += esc(cap) + " passed from " + names.slice(0, -1).map(esc).join(", to ") + ", and then to " + esc(names[names.length - 1]) + ". ";
    evs.forEach((id) => { const e = N[id]; t += nm(id) + " (" + esc(when(e)) + "): " + esc(lcf(e.why)) + " " + esc(evHow[id] || "") + " " + esc(sents(e.n, 1)) + " "; });
    ws.forEach((id) => { const w = N[id]; t += nm(id) + " (" + esc(when(w)) + ") was fought in part on this ground" + (w.d.comb ? ", between " + esc(w.d.comb.replace(/ vs\.? /g, " and ")) : "") + (w.d.deaths ? "; " + esc(w.d.deaths) + " people died in it in all" : "") + ". "; });
    if (mvs.length) t += esc(moveText(MV[mvs[0]])) + (mvs.length > 1 ? " " + (mvs.length - 1) + (mvs.length === 2 ? " other change" : " other changes") + " of land inside the country " + (mvs.length === 2 ? "is" : "are") + " recorded in these years. " : " ");
    if (bts.length) t += (bts.length === 1 ? "One battle is" : num(bts.length) + " battles are") + " recorded here in these years" + (bts.length ? ", " + (bts.length > 3 ? "among them " : "") + bts.slice(0, 3).map((i) => nm(BT[i].id) + " (" + esc(fy(BT[i].y[0])) + ")").join(", ") : "") + ". ";
    paras.push('<p class="tell"><b class="lead" data-go="' + r.id + '" style="cursor:pointer">' + esc(r.t) + "</b> <span class=\"mute\">" + esc(fspan(r.y[0], Math.min(r.y[1], NOW))) + ".</span> " + t + "</p>");
  });
  return '<div class="seq" style="margin-top:10px"><div class="sl">Before</div><div><p>' + before + '</p></div><div class="sl">Its history</div><div>' + (paras.length ? paras.join("") : "<p>Nothing on the map is placed here yet beyond the states that held it.</p>") + "</div></div>";
}
/* Castles and forts with no date in their record (about 73,000). None can be placed by its own facts, so each is shown for the years when works
   of its type were built and used: a span per type, worked out when the file was packed (build_forts.py). The file is read once the map is zoomed in. */
let fortState = 0, FSP = null;
function fortSpans(by) { if (fortState !== 2 || !FSP) return; const on = []; FSP.forEach((sp, i) => { if (sp[0] <= by && sp[1] >= by) on.push(i); }); filt("wi-fort", ["in", ["get", "g"], ["literal", on]]); }
function loadForts(on) {
  if (!on) { if (map.getLayer("wi-fort")) map.setLayoutProperty("wi-fort", "visibility", "none"); return; }
  if (fortState === 2) { map.setLayoutProperty("wi-fort", "visibility", "visible"); return; } if (fortState === 1) return; fortState = 1;
  const lab = $("#fortlab"), fail = () => { fortState = 0; if (lab) lab.textContent = " could not be read"; };
  if (map.getZoom() < 2.6) { fortState = 0; if (lab) lab.textContent = " read when you zoom in"; if (!loadForts.w) { loadForts.w = 1; map.on("zoomend", () => { if (S.fortu && fortState === 0 && map.getZoom() >= 2.6) loadForts(true); }); } return; }
  if (lab) lab.textContent = " reading the file…";
  fetch(D.fortsUrl || "https://welcometoyourgalaxy.github.io/maps/who-invaded-whom-src/forts_undated.json").then((r) => (r.ok ? r.json() : Promise.reject())).then((j) => {
    FSP = j.spans; const fs = j.rows.split("\n").map((t) => { const q = t.split("\t"); return ptF([+q[0], +q[1]], { g: +q[2], k: j.kinds[+q[3]], c: j.countries[+q[4]], w: q[5], n: q[6] }); });
    map.addSource("wi-fort", { type: "geojson", data: FC(fs) });
    map.addLayer({ id: "wi-fort", type: "circle", source: "wi-fort", minzoom: 3, filter: ["in", ["get", "g"], ["literal", []]], layout: { visibility: S.fortu ? "visible" : "none" }, paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 3, 1.2, 8, 4], "circle-color": "#a59a8e", "circle-opacity": 0.75 } }, "wi-rec");
    map.on("click", "wi-fort", (ev) => { whyArm(ev); if (map.queryRenderedFeatures([[ev.point.x - 2, ev.point.y - 2], [ev.point.x + 2, ev.point.y + 2]], { layers: ICLAYERS }).length) return; const p = ev.features[0].properties, sp = FSP[p.g]; pause(); popup(ev.lngLat, '<div class="pp"><h4>' + esc(p.n || p.k) + '</h4><div style="font-size:12.2px;margin:4px 0">' + esc([p.k, p.c].filter(Boolean).join("; ")) + ". No date is recorded for this one. It is shown from " + esc(fy(sp[0])) + " to " + esc(fy(sp[1])) + ", the years when works of its type were built and used. " + esc(sp[2]) + '.</div><div class="mute" style="font-size:11px">The span is set by type, not by this record, and was written from general knowledge without a source check. Record from Wikidata' + (p.w ? ': <a href="https://www.wikidata.org/entity/' + esc(p.w) + '" target="_blank" rel="noopener" style="color:var(--accent-hi)">open it</a>' : "") + ".</div></div>"); });
    fortState = 2; fortSpans(Math.floor(S.year)); if (lab) lab.textContent = " " + num(fs.length) + " read; shown from zoom 3";
  }).catch(fail);
}
/* everything the map can play for one country, in order of date: the accounts tied to it, the listed wars fought on its soil that no
   account already covers, and the battles on its soil that belong to neither, grouped by period */
function coPlay(n) {
  if (n._pl) return n._pl; const d = coData(n), c = n.c, b = c.bb, box = b[2] - b[0] > 300 ? [n.at] : [[b[0], b[1]], [b[2], b[3]], [b[0], b[3]], [b[2], b[1]]], items = [], inAcc = {}, inWar = {}, used = {};
  d.ev.forEach((id) => { inAcc[id] = 1; items.push(N[id]); });
  const names = (list) => list.slice(0, 5).map((i) => BT[i].n).join("; ") + (list.length > 5 ? "; and " + num(list.length - 5) + " more" : "");
  d.wars.forEach((id) => {
    const w = N[id]; if ((INN[id] || []).some((l) => inAcc[l.from])) return; inWar[id] = 1;
    const bl = d.bt.filter((i) => (INN[BT[i].id] || []).some((l) => l.from === id)); bl.forEach((i) => { used[i] = 1; });
    items.push({ type: "stop", id: "x" + id, t: w.title, y: [w.y[0], Math.min(w.y[1], NOW)], nb: bl.length, go: id, box, s: "A war fought in part on this ground" + (w.d.deaths ? "; " + w.d.deaths + " people died in it in all" : "") + "." + (bl.length ? " " + num(bl.length) + (bl.length === 1 ? " battle of it is" : " battles of it are") + " recorded here: " + names(bl) + "." : "") });
  });
  d.bt.forEach((i) => { if ((INN[BT[i].id] || []).some((l) => inAcc[l.from])) used[i] = 1; });
  ERAS.forEach((r) => { const bl = d.bt.filter((i) => !used[i] && BT[i].y[0] >= r.y[0] && BT[i].y[0] <= r.y[1]); if (!bl.length) return; items.push({ type: "stop", id: "xb" + r.id, t: "Battles on this ground: " + r.t, y: [BT[bl[0]].y[0], BT[bl[bl.length - 1]].y[0]], nb: bl.length, go: bl.length === 1 ? BT[bl[0]].id : null, box, s: num(bl.length) + (bl.length === 1 ? " battle is" : " battles are") + " recorded here in these years that the map ties to no written account or listed war: " + names(bl) + ". Each is a dot on the map." }); });
  items.sort((x, y) => x.y[0] - y.y[0]);
  const nw = Object.keys(inWar).length, nbt = d.bt.length;
  return (n._pl = { items, label: [d.ev.length + (d.ev.length === 1 ? " account" : " accounts")].concat(nw ? [nw + (nw === 1 ? " more war" : " more wars")] : [], nbt ? [num(nbt) + (nbt === 1 ? " battle" : " battles")] : []).join(", ") });
}
function openCountry(n) {
  const c = n.c, d = coData(n), held = c.held || [], cap = c.cap[0] || "its centre";
  let h = '<div class="hp"><div class="hp-k">Country today' + (c.cap[0] ? " &middot; capital " + esc(c.cap[0]) : "") + (c.pop ? " &middot; about " + esc(c.pop >= 1e6 ? (c.pop / 1e6).toFixed(c.pop >= 1e7 ? 0 : 1) + " million" : num(c.pop)) + " people" : "") + "</div><h3>" + esc(n.title) + '</h3><figure id="pic"></figure>';
  if (n.s) h += '<p class="why">' + esc(n.s) + "</p>";
  const ct = (D.coText || {})[c.iso];
  if (ct) h += '<div class="seq" style="margin-top:10px"><div class="sl">Before</div><div><p>' + lx(ct.b, { self: n.id, c: n.title }) + '</p></div><div class="sl">Its history</div><div>' + ct.x.split("\n").map((q) => "<p>" + lx(q, { self: n.id, c: n.title }) + "</p>").join("") + '</div><div class="sl">After</div><div><p>' + lx(ct.n, { self: n.id, c: n.title }) + '</p></div></div><div class="hp-h">Period by Period, From the Map\'s Records</div>';
  h += coStory(n);
  h += '<div class="hp-h">The Records Behind This</div>';
  /* the lead: the count of everything the map holds about this ground */
  const first = held[0], uniq = held.map((x) => x[0]).filter((x, i, a) => a.indexOf(x) === i);
  h += '<p class="kv">' + (first ? uniq.length + (uniq.length === 1 ? " state" : " states") + " in the border data held " + esc(cap) + " at one time or another, the first of them " + esc(SNAMES[first[0]]) + " from " + esc(fy(first[1])) + ". " : "The border data draws no state over " + esc(cap) + " before the present. ") + (d.ev.length ? d.ev.length + (d.ev.length === 1 ? " invasion" : " invasions") + " with a written account crossed what is now " + esc(n.title) + ". " : "No invasion with a written account crosses it yet. ") + (d.bt.length ? num(d.bt.length) + " recorded battles were fought on it" : "No recorded battle is placed on it") + (d.mv.length ? ", and land inside it changed hands between states " + num(d.mv.length) + " times." : ".") + "</p>";
  /* who held the capital, as one line of succession */
  if (held.length) h += '<div class="hp-h">Who Held ' + esc(cap) + '</div><p class="tell">' + held.map((x) => '<b data-go="s' + x[0] + '">' + esc(SNAMES[x[0]]) + "</b> " + esc(x[1] === x[2] ? fy(x[1]) : fspan(x[1], Math.min(x[2], 2024)))).join(" &rarr; ") + '.</p><p class="kv">Read from the border data at the point where the capital stands now. Gaps are years when it draws no state there. Where two overlap, both claimed or shared the place.</p>';
  /* period by period: what set it up is the period before; each period lists who held it, who invaded, what was fought */
  h += '<div class="hp-h">Its History, Period by Period</div>';
  let any = false;
  ERAS.forEach((r) => {
    const inE = (y0, y1) => y0 <= r.y[1] && y1 >= r.y[0];
    const hs = held.filter((x) => inE(x[1], x[2])), evs = d.ev.filter((id) => inE(N[id].y[0], N[id].y[1])), ws = d.wars.filter((id) => inE(N[id].y[0], N[id].y[0])), bts = d.bt.filter((i) => inE(BT[i].y[0], BT[i].y[0])), mvs = d.mv.filter((i) => inE(MV[i][0], MV[i][0]));
    if (!evs.length && !ws.length && !bts.length && !mvs.length && !hs.length) return; any = true;
    const bits = []; if (evs.length) bits.push(evs.length + (evs.length === 1 ? " invasion" : " invasions")); if (ws.length) bits.push(ws.length + (ws.length === 1 ? " war" : " wars")); if (bts.length) bits.push(num(bts.length) + (bts.length === 1 ? " battle" : " battles")); if (mvs.length) bits.push(mvs.length + (mvs.length === 1 ? " change of land" : " changes of land"));
    let b = "";
    if (hs.length) b += '<p class="kv" style="margin-top:6px">' + esc(cap) + " was held by " + hs.map((x) => esc(SNAMES[x[0]])).filter((x, i, a) => a.indexOf(x) === i).join(", then ") + ".</p>";
    b += evs.map((id) => lk(id, (INN[n.id].find((l) => l.from === id) || {}).how + " Why it happened: " + N[id].why)).join("") + ws.map((id) => lk(id, N[id].d.deaths ? N[id].d.deaths + " dead" : "")).join("");
    if (mvs.length) b += '<p class="kv" style="margin:6px 0 2px">Land changing hands here:</p>' + mvRows(mvs, 5);
    if (bts.length) b += '<p class="kv" style="margin:6px 0 2px">Battles' + (bts.length > 12 ? " (the first 12 of " + num(bts.length) + "; the rest are dots on the map)" : "") + ":</p>" + bts.slice(0, 12).map((i) => lk(BT[i].id, BT[i].d[5] ? BT[i].d[5].split("; ")[0] : "")).join("");
    b += lk(r.id, "The rest of the world in this period");
    h += '<details class="dd"><summary>' + esc(r.t) + " <span class=\"mute\">" + esc(fspan(r.y[0], Math.min(r.y[1], NOW))) + "</span>" + (bits.length ? "<i>" + bits.join(", ") + "</i>" : "") + "</summary>" + b + "</details>";
  });
  if (!any) h += '<p class="kv">Nothing on the map is placed here yet.</p>';
  const today = [n.now, coToday(n)].filter(Boolean).join(" ");
  if (today) h += '<div class="hp-h">Around You Today</div><div class="now">' + esc(today) + "</div>";
  const others = (OUT[n.id] || []).concat((INN[n.id] || []).filter((l) => N[l.from].type === "en")).map((l) => lk(l.to || l.from, l.how));
  if (others.length) h += '<details class="dd"><summary>Things and People Tied to It<i>' + others.length + "</i></summary>" + others.join("") + "</details>";
  h += '<div class="acts"><button class="btn on" id="showco">Show it on the map</button>' + (coPlay(n).items.length ? '<button class="btn" id="playco">&#9654; Play its history on the map (' + coPlay(n).label + ")</button>" : "") + '</div><div class="src">Put together from what this map holds: the border data (Cliopatria), its written accounts, the battle records (DBpedia, Wikidata), Wikipedia\'s list of wars by death toll, UNHCR figures for the end of 2024 and Wikidata\'s alliance records. The outline is Natural Earth\'s. Picture: <a href="' + esc(wikiUrl(n.title)) + '" target="_blank" rel="noopener">' + esc(n.title) + "</a> (Wikipedia).</div></div>";
  const outline = () => { map.getSource("wi-co").setData(FC([{ type: "Feature", properties: {}, geometry: { type: "MultiPolygon", coordinates: cpoly(c) } }])); const b = c.bb, wide = b[2] - b[0] > 300; S.free = true; frameOn(wide ? [n.at] : [[b[0], b[1]], [b[2], b[3]], [b[0], b[3]], [b[2], b[1]]], 1000); };
  show(h, n.id, () => openCountry(n)); wireThread(n.id); $("#showco").onclick = outline; outline(); if ($("#playco")) $("#playco").onclick = () => { $("#det").scrollTop = 0; playList(coPlay(n).items, "The history of " + n.title, true); }; picture(n.title, $("#pic"));
}
/* How and why a border change happened. First a hand-written note (WI.mvwhy, data/moves*.js). Failing that, what this page's own records
   can tie to it: an account that names one of the two states in those years, then a listed war that names one, then an account whose
   route passes the place, then battles recorded within reach of the place in the years before. k says which, so the box can say how
   far to trust it. */
const MVW = {}, coreName = (n) => norm(n).replace(/\b(kingdom|empire|dynasty|republic|sultanate|khanate|khaganate|caliphate|duchy|principality|grand|of|the|emirate|tsardom|crown|union|state|states|confederation|first|second|third|minor|colonial|people s|democratic|federal|federated|united)\b/g, " ").replace(/\s+/g, " ").trim();
function mvWhy(i) {
  if (MVW[i]) return MVW[i];
  const hand = mvHand(i);
  if (hand) return (MVW[i] = { k: "hand", t: hand });
  const e = mvAcc(i);
  if (e) return (MVW[i] = { k: "link", go: e.id, s: "Part of the account \u201c" + e.t + "\u201d.", t: "Part of what the account \u201c" + e.t + "\u201d (" + when(e) + ") tells: " + lcf(e.why) });
  return (MVW[i] = { k: "none", s: "No note yet on how or why.", t: "No note has been written yet on how or why this change happened. The border data records only who held the land before and after." });
}
const WHY_NOTE = { hand: "Written for this map from general knowledge; not yet checked against sources.", link: "This change was chosen by hand as part of this account: the account's own side gains this land, in its years and on its ground. Chosen from general knowledge; not checked against sources.", none: "" };
function movePopup(i) {
  if (WHYC) return whyMove(i);
  const m = MV[i], acc = accountsNear(m[3], m[4], m[0], [SNAMES[m[1]], SNAMES[m[2]]]), wy = mvWhy(i);
  let h = '<div class="pp"><h4>' + esc(mvShort(m)) + '</h4><div class="mute" style="font-size:11.4px">Border change, ' + esc(fy(m[0])) + (mvMoved(m) ? ", the year it happened; the border data has it in " + esc(fy(m.ky)) : m[8] != null ? " in the border data; it happened in " + esc(fy(m[8])) : "") + '</div><div class="pp-cat"><img alt="" src="' + (ICON["wi-f-" + catFig(mvCat(i), m[0]) + "-s"] || "") + '">' + esc(m[7] ? KINDLAB[m[7]] : MVLAB[mvCat(i)]) + '</div><div class="pp-k">How and why</div><div class="pp-why">' + (wy.k === "hand" ? lx(wy.t, { y: m[0], c: SNAMES[m[1]] }) : esc(wy.t)) + "</div>" + (WHY_NOTE[wy.k] ? '<div class="mute" style="font-size:10.8px;margin:2px 0 7px">' + WHY_NOTE[wy.k] + "</div>" : '<div style="height:6px"></div>') + '<div class="pp-k">What the border data shows</div><div class="mute" style="font-size:11.8px;margin:1px 0 8px">' + esc(moveText(m)) + "</div>";
  h += acc.length ? '<div class="mute" style="font-size:11.4px">Accounts covering this place and time:</div>' + acc.map((e) => lk(e.id)).join("") : "";
  h += lk("s" + m[1]) + lk("s" + m[2]) + "</div>";
  popup([m[3], m[4]], h, () => movePopup(i));
}
function outPopup(f, ll) {
  const pr = f.properties, si = +pr.si;
  popup(ll, '<div class="pp"><h4>' + esc(pr.n) + '</h4><div class="mute" style="font-size:11.6px;margin-bottom:6px">A small place held away from its main territory, ' + esc(fspan(+pr.y0, +pr.y1)) + '</div><div style="font-size:12.2px">The border data marks a fort, trading post, mission, town or small island held by a state with a small patch of about 800 km\u00b2. It does not say which of these it was. Each is drawn here as a small round mark in the state\u2019s colour.</div>' + (ST[si] ? lk(ST[si].id) : "") + "</div>");
}
function polityPopup(f, ll) {
  const name = f.properties.n, si = f.properties.si, era = eraOf(S.year);
  let h = '<div class="pp"><h4>' + esc(name) + "</h4>";
  if (si >= 0) {
    const s = ST[si], near = s.gain.concat(s.lose).filter((i) => mvReal(MV[i]) && Math.abs(MV[i][0] - S.year) <= Math.max(30, mvWin(S.year) * 3)).sort((a, b) => MV[b][5] - MV[a][5]).slice(0, 4).sort((a, b) => MV[a][0] - MV[b][0]);
    const acc = accountsNear(ll.lng, ll.lat, S.year, [name]);
    h += '<div class="mute" style="font-size:11.6px;margin-bottom:6px">' + (f.properties.s ? "Part of " + esc(f.properties.s) + " &middot; " : "") + "on the map " + esc(fspan(s.y[0], s.y[1])) + "</div>";
    h += near.map((i) => '<div style="font-size:12px;margin:3px 0">' + esc(moveText(MV[i])) + "</div>").join("");
    h += acc.map((e) => lk(e.id)).join("") + '<div class="lk" data-go="' + s.id + '"><b>Everything about ' + esc(name) + "</b><span>Its gains, losses and the accounts that name it</span></div>";
  } else {
    const k = norm(name), rel = EV.filter((e) => norm(e.a + " " + e.d + " " + e.t + " " + (e.al || []).join(" ")).indexOf(k) >= 0 || e.pts.some((w) => Math.abs(w.lng - ll.lng) < 5 && Math.abs(w.lat - ll.lat) < 4 && w.y < STATES_FROM)).slice(0, 5);
    h += '<div class="mute" style="font-size:11.6px;margin-bottom:6px">' + (f.properties.s ? "Under " + esc(f.properties.s) + " &middot; " : "") + "a people or culture of the time, before states</div>" + rel.map((e) => lk(e.id)).join("");
  }
  const cnow = coAt(ll.lng, ll.lat); if (cnow) h += coRow(cnow);
  h += '<div class="lk" data-go="' + era.id + '"><b>The world at this time</b><span>' + esc(era.t) + "</span></div></div>";
  popup(ll, h, () => polityPopup(f, ll));
}
/* round sixty-two: the card shown on pointing at a movement (its band, front figure, formation, banner or title): what it was, who led it,
   what it was made of, where and when it set out and where it has reached. Leaders and forces come from data/scenes.js. */
function evCard(e) {
  const sc = SC[e.id] || [], t0 = e.tracks[0][0], em = SCEM[e.id], nw = e._now, row = (k, v) => '<div class="cdl"><i>' + k + "</i>" + esc(v) + "</div>";
  let h = '<span class="mute">' + esc(e.lab) + " &middot; " + esc(fspan(e.y[0], e.y[1])) + "</span><br><b>" + esc(e.t) + '</b><div class="cdl"><i>Who</i>' + esc(e.a) + " &rarr; " + esc(e.d) + "</div>";
  h += row("Set out", t0.name + ", " + fy(t0.y)); if (sc[2]) h += row("Led by", sc[2]); if (sc[3]) h += row("Made up of", sc[3]);
  if (nw && nw !== t0) h += row("Reached", nw.name + ", " + fy(nw.y) + (nw.note ? ". " + nw.note : ""));
  return h + '<span class="mute">Leaders and forces are written from general knowledge and not yet checked against sources. Click for the full account.</span>';
}
function mkCard(p) { const e = N[p.id]; return '<span class="mute">' + esc(MK[p.k] || "") + "</span><br><b>" + esc(p.n) + "</b><br>" + esc(p.t) + '<br><span class="mute">Part of ' + esc(e ? e.t : "") + ". Marked from the account's own note for this place. Click for the full account.</span>"; }
function wireMap() {
  const hot = ["wi-sc", "wi-sc2", "wi-mk", "wi-mk2", "wi-head-ic", "wi-fm", "wi-fm0", "wi-ct0", "wi-mv-ic", "wi-mv-lab", "wi-mv-lab0", "wi-pg", "wi-dots-ic", "wi-dots", "wi-past", "wi-cur", "wi-conn-pt", "wi-tag", "wi-war", "wi-bt", "wi-bt-ic", "wi-pi", "wi-rec", "wi-cl", "wi-mv", "wi-band"];
  map.on("click", (ev) => {
    whyArm(ev);
    const b = [[ev.point.x - 5, ev.point.y - 5], [ev.point.x + 5, ev.point.y + 5]];
    /* the figures sit on top of every dot and line, so a click on one always opens what the figure stands for */
    let f = map.queryRenderedFeatures([[ev.point.x - 2, ev.point.y - 2], [ev.point.x + 2, ev.point.y + 2]], { layers: ICLAYERS.filter((l) => map.getLayer(l)) })[0];
    if (f) { pause(); if (f.layer.id === "wi-mv-ic") return movePopup(f.properties.i); const id = f.properties.id; if (id && N[id]) return openEvent(N[id], true); }
    f = map.queryRenderedFeatures(b, { layers: ["wi-conn-pt", "wi-tag", "wi-fall-pt"] })[0];
    if (f && f.properties.id) { pause(); return f.layer.id === "wi-tag" || f.layer.id === "wi-fall-pt" ? openEvent(N[f.properties.id], true) : openNode(f.properties.id); }
    if (map.queryRenderedFeatures(b, { layers: ["wi-cur"] })[0] && A.ev) { pause(); return openEvent(A.ev, true); }
    f = S.mv && map.queryRenderedFeatures(b, { layers: ["wi-mv-ic", "wi-mv-lab", "wi-mv-lab0"] })[0];
    if (f) { pause(); return movePopup(f.properties.i); }
    f = map.queryRenderedFeatures(b, { layers: ["wi-dots-ic", "wi-dots"] })[0];
    if (f) return openNode(f.properties.id);
    f = S.pg && map.queryRenderedFeatures(b, { layers: ["wi-pg"] })[0];
    if (f) { pause(); return openNode(f.properties.id); }
    f = S.war && map.queryRenderedFeatures(b, { layers: ["wi-war"] })[0];
    if (f) { pause(); return openNode(f.properties.id); }
    f = S.bt && map.queryRenderedFeatures(b, { layers: ["wi-bt", "wi-bt-ic"] })[0];
    if (f) { pause(); return battlePopup(f.properties.i); }
    f = S.ct && map.queryRenderedFeatures(b, { layers: ["wi-ct0"] })[0];
    if (f) { pause(); return cityPopup(f.properties.i, ev.lngLat); }
    f = S.pi && map.queryRenderedFeatures(b, { layers: ["wi-pi"] })[0];
    if (f) { pause(); return piratePopup(f.properties.i); }
    f = map.queryRenderedFeatures(b, { layers: ["wi-rec"] })[0];
    if (f) { pause(); return recPopup(f.properties.i); }
    f = S.cl && map.queryRenderedFeatures(b, { layers: ["wi-cl"] })[0];
    if (f) { pause(); return clashPopup(f.properties.i); }
    f = S.mv && map.queryRenderedFeatures(b, { layers: ["wi-mv"] })[0];
    if (f) { pause(); return movePopup(f.properties.i); }
    f = map.getLayer("wi-out") && map.queryRenderedFeatures(b, { layers: ["wi-out"] })[0];
    if (f) { pause(); return outPopup(f, ev.lngLat); }
    /* land filling in step by step opens the change of border it draws */
    f = map.queryRenderedFeatures(ev.point, { layers: ["wi-grow"] })[0];
    if (f && f.properties.i != null) { pause(); return movePopup(+f.properties.i); }
    /* dots and marks come before the shapes underneath them: a moving body, a past route, and the territories */
    if (map.getLayer("wi-fort") && map.queryRenderedFeatures(ev.point, { layers: ["wi-fort"] }).length) return;   /* a fort's own handler opens it */
    f = map.queryRenderedFeatures(b, { layers: ["wi-past"] })[0];
    if (f) return openNode(f.properties.id);
    f = map.queryRenderedFeatures(ev.point, { layers: ["wi-band"] })[0]; if (f && f.properties.id && N[f.properties.id]) { pause(); return openEvent(N[f.properties.id], true); }
    f = S.pol && map.queryRenderedFeatures(ev.point, { layers: ["wi-pol-fill"] })[0];
    if (f) { pause(); if (f.properties.si >= 0) return openState(ST[f.properties.si]); return polityPopup(f, ev.lngLat); }
    const c = coAt(ev.lngLat.lng, ev.lngLat.lat); if (c) { pause(); popup(ev.lngLat, '<div class="pp"><h4>' + esc(c.title) + '</h4><div class="mute" style="font-size:11.6px;margin-bottom:6px">One of today\'s countries</div>' + coRow(c) + "</div>"); }
  });
  map.on("mousemove", (ev) => {
    const b = [[ev.point.x - 4, ev.point.y - 4], [ev.point.x + 4, ev.point.y + 4]];
    let f = map.queryRenderedFeatures(b, { layers: hot.filter((l) => map.getLayer(l)) })[0], h = "";
    const evl = { "wi-band": 1, "wi-tag": 1, "wi-cur": 1, "wi-head-ic": 1, "wi-fm": 1, "wi-fm0": 1 };
    if (f && /^wi-(mk|sc)/.test(f.layer.id)) h = mkCard(f.properties);
    else if (f && /^wi-ct/.test(f.layer.id)) h = ctCard(f.properties.i);
    else if (f && evl[f.layer.id] && (N[f.properties.id] || A.ev) && (N[f.properties.id] || A.ev).type === "ev") h = evCard(N[f.properties.id] || A.ev);
    else if (f && f.layer.id === "wi-war") { const w = N[f.properties.id]; h = '<span class="mute">War, from the list of wars by death toll</span><br><b>' + esc(w.n) + "</b><br>" + esc(w.d.date || fspan(w.y[0], w.y[1])) + (w.d.deaths ? " &middot; " + esc(w.d.deaths) + " dead" : "") + (w.d.comb ? "<br>" + esc(w.d.comb) : "") + '<br><span class="mute">' + (w.atName ? "The mark is at " + esc(w.atName) + ". It stands for the whole war" + (w.d.loc ? ", which was fought in: " + esc(w.d.loc) : "") + "." : "") + " Click for the war.</span>"; }
    else if (f && (f.layer.id === "wi-bt" || f.layer.id === "wi-bt-ic")) { const bn = BT[f.properties.i]; h = '<span class="mute">Battle or other armed clash</span><br><b>' + esc(bn.n) + "</b><br>" + esc(fspan(bn.y[0], bn.y[1])) + (bn.d[5] ? "<br>Part of " + esc(bn.d[5].split("; ")[0]) : "") + '<br><span class="mute">Click for the battle.</span>'; }
    else if (f) h = f.layer.id.indexOf("wi-mv") === 0 ? '<span class="mute">' + esc(KINDLAB[MV[f.properties.i][7]] || MVLAB[mvCat(f.properties.i)]) + "</span><br><b>" + esc(fy(MV[f.properties.i][0]) + ": " + mvShort(MV[f.properties.i]) + (MV[f.properties.i][8] != null && !mvMoved(MV[f.properties.i]) ? " (happened in " + fy(MV[f.properties.i][8]) + ")" : "") + (MVNAME[MV[f.properties.i].k] ? " (the border data names the wrong state; see the note)" : "")) + "</b><br>" + esc(mvBrief(f.properties.i, 320) || mvWhy(f.properties.i).s || moveText(MV[f.properties.i])) + '<br><span class="mute">Click for the full note on how and why.</span>' : f.layer.id === "wi-dots-ic" || f.layer.id === "wi-dots" ? esc(f.properties.t) + '<br><span class="mute">' + esc(ICLAB[f.properties.ic] || "") + ". Click for the full account.</span>" : esc(f.properties.t || f.properties.n || (A.ev && A.ev.t) || "");
    else if ((f = map.getLayer("wi-out") && map.queryRenderedFeatures(b, { layers: ["wi-out"] })[0])) h = "<b>" + esc(f.properties.n) + "</b><br>A small place it held here: a fort, trading post, town or island. Click for more.";
    else if ((f = map.queryRenderedFeatures(ev.point, { layers: ["wi-grow"] })[0]) && f.properties.i != null) { const gi = +f.properties.i; h = '<span class="mute">Land being taken, drawn spreading in steps</span><br><b>' + esc(fy(MV[gi][0]) + ": " + mvShort(MV[gi])) + "</b><br>" + esc(mvBrief(gi, 320) || mvWhy(gi).s || "") + '<br><span class="mute">Click for how and why.</span>'; }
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
  /* Round one hundred and ten: the rows below the periods are three parts, each a box of its own height: the accounts, the Progressions
     and discoveries, and the wars by death toll. Each part has a short form (thin bars, no names) and a named form (one bar to a row
     that is free, with its name). A part shows its named form when the reader drags the line under it down, when the wars button is
     pressed (the wars), or in "Major events, one by one" (the accounts). A part lower than its rows scrolls up and down inside itself. */
  const lay = (items, pitch, maxRows, fold) => { const ln = []; items.forEach((it) => { let l = ln.findIndex((end) => end <= it.a); if (l < 0) { if (ln.length < maxRows) { l = ln.length; ln.push(0); } else if (fold) l = ln.indexOf(Math.min.apply(null, ln)); else { l = ln.length; ln.push(0); } } ln[l] = it.a + it.need; it.top = l * pitch; }); return ln.length; };
  const evI = EV.map((e) => { const a = xOf(e.y[0]); return { e, a, w: Math.max(6, xOf(Math.min(e.y[1], NOW)) - a), wn: Math.max(8, xOf(Math.min(e.y[1] + 1, NOW)) - a), lab: Math.min(190, e.t.length * 5.3 + 10) }; });
  evI.forEach((it) => { it.need = it.w + 3; }); lay(evI, 10, 4, true);
  let evC = evI.map((it) => '<div class="ev' + (it.e.kind ? " cq" : "") + '" data-id="' + it.e.id + '" style="left:' + it.a + "px;width:" + it.w + "px;top:" + it.top + 'px"></div>').join("");
  evI.forEach((it) => { it.need = Math.max(it.wn, it.lab) + 6; }); const evRows = lay(evI, 14, 1e9);
  let evN = evI.map((it) => '<div class="ev mj' + (it.e.kind ? " cq" : "") + '" data-id="' + it.e.id + '" style="left:' + it.a + "px;width:" + it.wn + "px;top:" + it.top + 'px"><span style="max-width:' + (it.lab - 6) + 'px">' + esc(it.e.t) + "</span></div>").join("");
  const pgI = ENTS.filter(isPG).sort((a, b) => a.y - b.y).map((n) => { const a = xOf(n.y), w = n.k === "progress" ? Math.max(8, xOf(Math.min(n.y2 || n.y, NOW)) - a) : 6; return { n, a, w, lab: Math.min(170, n.n.length * 5.3 + 10) }; });
  pgI.forEach((it) => { it.need = it.w + 3; }); const pgRowsC = lay(pgI, 9, 12, true);
  const pgC = pgI.map((it) => '<div class="ev pg' + (it.n.k === "science" ? " sc" : "") + '" data-id="' + it.n.id + '" style="left:' + it.a + "px;width:" + it.w + "px;top:" + it.top + 'px"></div>').join("");
  pgI.forEach((it) => { it.need = (it.n.k === "science" ? 9 + it.lab : Math.max(it.w, it.lab)) + 6; }); const pgRowsN = lay(pgI, 14, 1e9);
  const pgN = pgI.map((it) => '<div class="ev pg pgn' + (it.n.k === "science" ? " sc" : "") + '" data-id="' + it.n.id + '" style="left:' + it.a + "px;width:" + it.w + "px;top:" + (it.top + (it.n.k === "science" ? 3 : 0)) + 'px"><span style="max-width:' + (it.lab - 6) + 'px">' + esc(it.n.n) + "</span></div>").join("");
  const wrS = WARS.slice().sort((a, b) => a.y[0] - b.y[0]);
  const wrI = wrS.map((w) => { const a = xOf(w.y[0]); return { w, a, wd: Math.max(5, xOf(Math.min(w.y[1], NOW)) - a), wn: Math.max(8, xOf(Math.min(w.y[1] + 1, NOW)) - a) }; });
  wrI.forEach((it) => { it.need = it.wd + 2; }); lay(wrI, 8, 3, true);
  const wrC = wrI.map((it) => '<div class="ev wr" data-id="' + it.w.id + '" style="left:' + it.a + "px;width:" + it.wd + "px;top:" + it.top + 'px"></div>').join("");
  wrI.forEach((it) => { it.need = Math.max(it.wn, Math.min(150, it.w.n.length * 5 + 8)) + 6; }); const wrRows = lay(wrI, 14, 1e9);
  const wrN = wrI.map((it) => '<div class="ev wb2" data-id="' + it.w.id + '" style="left:' + it.a + "px;width:" + it.wn + "px;top:" + it.top + "px;background:" + WCOL(it.w.d.dhi) + '"><span>' + esc(it.w.n) + "</span></div>").join("");
  SEC.ev = { t: "Invasions and other accounts", tm: "Major events only", cH: 38, nH: evRows * 14 + 4 };
  SEC.pg = { t: "Progressions and discoveries", cH: pgRowsC * 9, nH: pgRowsN * 14 + 4, rows: pgRowsC };
  SEC.wr = { t: "Wars, by death toll", cH: 24, nH: wrRows * 14 + 6 };
  const secH = (id, c, n) => '<div class="pgl sl-' + id + '" data-s="' + id + '"><span></span></div><div class="sec" data-s="' + id + '"><div class="cmp" style="height:' + SEC[id].cH + 'px">' + c + '</div><div class="nmd" style="height:' + SEC[id].nH + 'px">' + n + '</div></div><div class="sgrip" data-s="' + id + '"></div>';
  h += secH("ev", evC, evN) + secH("pg", pgC, pgN) + secH("wr", wrC, wrN);
  S.baseH = 1;
  h += '<div id="tlCur"></div>';
  const tr = $("#tlTrack"); tr.style.width = TW + "px"; tr.innerHTML = h;
  const sc = $("#tlScroll"); let drag = null, moved = false;
  sc.addEventListener("pointerdown", (ev) => { const sec = ev.target.closest && ev.target.closest(".sec"), own = sec && sec.scrollHeight > sec.clientHeight + 1 ? sec : null; drag = { x: ev.clientX, y: ev.clientY, s: sc.scrollLeft, t: sc.scrollTop, sec: own, st: own ? own.scrollTop : 0, ax: null, v: !!own || sc.scrollHeight > sc.clientHeight + 1 }; moved = false; });
  addEventListener("pointermove", (ev) => { if (!drag) return; if (Math.abs(ev.clientX - drag.x) > 4 || Math.abs(ev.clientY - drag.y) > 4) { moved = true; sc.classList.add("drag"); } if (moved && !drag.ax) drag.ax = drag.v && Math.abs(ev.clientY - drag.y) > Math.abs(ev.clientX - drag.x) ? "y" : "x";
    if (moved && drag.ax === "x") sc.scrollLeft = drag.s - (ev.clientX - drag.x);
    if (moved && drag.ax === "y") { if (drag.sec) drag.sec.scrollTop = drag.st - (ev.clientY - drag.y); else sc.scrollTop = drag.t - (ev.clientY - drag.y); } });
  addEventListener("pointerup", () => { drag = null; sc.classList.remove("drag"); });
  /* Round one hundred and eleven: the wheel (or two fingers on a trackpad) moved up or down used to always slide the timeline sideways,
     so rows out of sight could only be reached by dragging, and a drag that began a few pixels sideways slid through time instead. Now an
     up-or-down wheel over a part with rows out of sight scrolls those rows, and over a timeline too low for its parts scrolls the parts.
     Where there is nothing above or below to scroll to, or with Shift held, it slides through time as before. */
  sc.addEventListener("wheel", (ev) => {
    if (Math.abs(ev.deltaY) <= Math.abs(ev.deltaX)) return;
    const dy = ev.deltaMode === 1 ? ev.deltaY * 16 : ev.deltaY;
    if (!ev.shiftKey) {
      const sec = ev.target.closest && ev.target.closest(".sec");
      for (const box of [sec, sc]) { if (!box) continue; const room = box.scrollHeight - box.clientHeight; if (room > 1) { box.scrollTop = clamp(box.scrollTop + dy, 0, room); ev.preventDefault(); return; } }
    }
    sc.scrollLeft += dy; ev.preventDefault();
  }, { passive: false });
  tr.addEventListener("click", (ev) => {
    if (moved) return;
    const el = ev.target;
    if (el.classList.contains("sgrip")) return;
    if (el.classList.contains("era")) return openNode(el.dataset.id);
    if (el.classList.contains("ev")) return openNode(el.dataset.id);
    goYear(yOf(ev.clientX - tr.getBoundingClientRect().left), true);
  });
  tr.addEventListener("mousemove", (ev) => { const el = ev.target; let s = ""; if (el.classList.contains("ev")) { const e = N[el.dataset.id]; s = "<b style='font-weight:400'>" + esc(e.title) + (e.type === "war" && e.d.deaths ? " &middot; " + esc(e.d.deaths) + " dead" : "") + "</b><br><span class='mute'>" + esc(e.type === "en" ? KIND1[e.k] + ", " + (e.y2 ? fspan(e.y, e.y2) : fy(e.y)) : fspan(e.y[0], e.y[1])) + "</span>"; } else if (el.classList.contains("sgrip")) s = "Drag this line down or up to make the part above it taller or shorter. Made taller, its bars carry their names, one to a row.<br><span class='mute'>Double-click to set it back.</span>"; else if (!el.classList.contains("era")) s = esc(fy(yOf(ev.clientX - tr.getBoundingClientRect().left))); tip(s, ev.clientX, ev.clientY - 60); });
  tr.addEventListener("mouseleave", () => tip(""));
  const stopNow = () => { pause(); A.run = false; };
  $("#tlPlay").onclick = () => (S.playing ? stopNow() : play());
  $("#tlPrev").onclick = () => step(-1); $("#tlNext").onclick = () => step(1);
  $("#tlStart").onclick = () => { pause(); S.free = false; $("#tlScroll").scrollLeft = 0; if (S.mode === "all") { wholeWorld(); seekAll(-70000); play(); } else { S.playing = true; $("#tlPlay").innerHTML = "&#10073;&#10073; Pause"; startEvent(EV[0]); } };
  $("#tlSpeed").onchange = (ev) => { S.speed = +ev.target.value; };
  $("#tlWhy").onclick = () => { S.why = !S.why; $("#tlWhy").classList.toggle("on", S.why); $("#tlWhy").textContent = "Why: " + (S.why ? "on" : "off"); if (pop) pop.remove(); };
  { const wb = $("#tlWhy"), showTip = () => { tt.innerHTML = "<b>Why</b><br>On: click anything on the map and a small box says why it happened, with a link to the full page.<br>Off: a click opens the full page."; const r = wb.getBoundingClientRect(); tt.style.display = "block"; tt.style.left = Math.max(8, r.left) + "px"; tt.style.top = Math.max(8, r.top - tt.offsetHeight - 8) + "px"; }; wb.onmouseenter = showTip; wb.onmouseleave = () => { tt.style.display = "none"; }; }
  $("#tlEven").onclick = () => { S.even = !S.even; $("#tlEven").classList.toggle("on", S.even); $("#tlEven").textContent = "Even pace: " + (S.even ? "on" : "off"); };
  { const eb = $("#tlEven"), showTip = () => { tt.innerHTML = "<b>Even pace</b><br>Off: the years run at a set rate, so the map sits still through long stretches of early history and is crowded in recent centuries.<br>On: the years run fast when little is changing on the map and slowly when much is, so about the same amount of change passes each second. It applies to &ldquo;All of history&rdquo;."; tt.style.display = "block"; tt.style.maxWidth = "300px"; const r = eb.getBoundingClientRect(); tt.style.left = Math.max(8, Math.min(innerWidth - tt.offsetWidth - 8, r.left)) + "px"; tt.style.top = Math.max(8, r.top - tt.offsetHeight - 8) + "px"; }; eb.onmouseenter = showTip; eb.onfocus = showTip; eb.onmouseleave = eb.onblur = () => { tt.style.display = "none"; tt.style.maxWidth = ""; }; }
  $("#tlEra").onclick = () => openNode(eraOf(S.year).id);
  $("#tlMin").onclick = () => { const m = $("#tl").classList.toggle("min"); $("#tlMin").innerHTML = m ? "&#9650; Show the timeline" : "&#9660; Hide the timeline"; $("#tlMin").classList.toggle("big", m); if (typeof tlFit === "function" && !m && S.baseH) tlFit(); };
  $("#tlWars").onclick = () => { const on = $("#tl").classList.toggle("wars"); $("#tlWars").classList.toggle("on", on); S.tlH = null; delete S.secH.wr; try { localStorage.removeItem("wiTlH"); localStorage.setItem("wiSecH", JSON.stringify(S.secH)); } catch (e) {} tlFit(); const sc = $("#tlScroll"); if (on && S.mode === "major") sc.scrollTop = 0; $("#tlWars").innerHTML = on ? "&#9660; Hide the wars" : "&#9650; Expand the deadliest wars on this timeline"; };
  /* the top edge of the timeline box can be dragged up or down to any height; a double-click fits it to its rows again */
  try { const v = +localStorage.getItem("wiTlH"); if (v > 0) S.tlH = v; } catch (e) {}
  S.secH = {}; try { const o = JSON.parse(localStorage.getItem("wiSecH") || "{}"); ["ev", "mj", "pg", "wr"].forEach((k) => { if (o && o[k] > 0) S.secH[k] = +o[k]; }); } catch (e) {}
  /* the line under each part: drag it to set that part's height; double-click to set it back */
  $$("#tlTrack .sgrip").forEach((g) => { let st = null; const id = g.dataset.s, save = () => { try { localStorage.setItem("wiSecH", JSON.stringify(S.secH)); } catch (e) {} };
    g.addEventListener("pointerdown", (ev) => { ev.preventDefault(); ev.stopPropagation(); st = { y: ev.clientY, h: $('#tlTrack .sec[data-s="' + id + '"]').offsetHeight }; g.setPointerCapture(ev.pointerId); g.classList.add("on"); document.body.classList.add("tlrs"); tip(""); });
    g.addEventListener("pointermove", (ev) => { if (!st) return; ev.stopPropagation(); S.secH[secKey(id)] = Math.round(clamp(st.h + (ev.clientY - st.y), 10, 900)); tlFit(); });
    const end = (ev) => { if (!st) return; st = null; g.classList.remove("on"); document.body.classList.remove("tlrs"); save(); };
    g.addEventListener("pointerup", end); g.addEventListener("pointercancel", end);
    g.addEventListener("click", (ev) => ev.stopPropagation());
    g.addEventListener("dblclick", (ev) => { ev.stopPropagation(); delete S.secH[secKey(id)]; save(); tlFit(); }); });
  { const g = $("#tlGrip"); let st = null;
    g.addEventListener("pointerdown", (ev) => { ev.preventDefault(); ev.stopPropagation(); st = { y: ev.clientY, h: $("#tlScroll").offsetHeight }; g.setPointerCapture(ev.pointerId); g.classList.add("on"); document.body.classList.add("tlrs"); });
    g.addEventListener("pointermove", (ev) => { if (!st) return; S.tlH = Math.max(40, Math.min(tlMax(), st.h + (st.y - ev.clientY))); tlFit(); });
    const end = () => { if (!st) return; st = null; g.classList.remove("on"); document.body.classList.remove("tlrs"); try { localStorage.setItem("wiTlH", String(Math.round(S.tlH))); } catch (e) {} };
    g.addEventListener("pointerup", end); g.addEventListener("pointercancel", end);
    g.addEventListener("dblclick", () => { S.tlH = null; try { localStorage.removeItem("wiTlH"); } catch (e) {} tlFit(); });
    addEventListener("resize", () => { if (S.baseH) tlFit(); }); }
  tlFit();
  /* the side boxes end where the timeline box begins, whatever its height */
  const fit = () => document.documentElement.style.setProperty("--tlh", $("#tl").offsetHeight + 22 + "px"); fit(); if (window.ResizeObserver) new ResizeObserver(fit).observe($("#tl")); addEventListener("resize", fit);
  /* Round one hundred and ten: the two mode buttons keep the year (they used to send both runs back to the beginning). "All of history"
     carries on playing from the same year if the map was playing; "Major events, one by one" waits at the same year, and Play then starts
     the first major event that begins in or after it. The opening box's two Play buttons still start from the beginning. */
  const runMode = (m, fromStart) => { if (!fromStart && S.mode === m) return; const was = S.playing, y = S.year; setProj("mercator"); setMode(m, true);
    if (fromStart) { $("#tlScroll").scrollLeft = 0; if (m === "all") { seekAll(-70000); play(); } else { wholeWorld(); S.playing = true; $("#tlPlay").innerHTML = "&#10073;&#10073; Pause"; startEvent(EV[0]); } return; }
    if (S.year !== y) setYear(y, true); if (m === "all" && was) play(); };
  S.runMode = runMode;
  $("#mAll").onclick = () => runMode("all"); $("#mMajor").onclick = () => runMode("major");
}
/* The parts of the timeline and their heights. S.secH holds the heights the reader set by dragging the line under a part (kept in
   localStorage as wiSecH; "mj" is the accounts part while "Major events, one by one" is on). S.tlH is the height of the whole box set by
   dragging its top edge: when it is taller than the parts need, the spare room goes to the parts that have rows out of sight, so the
   major events strip (or any other part) opens up to show all its rows. */
const SEC = {}, MAJ_VIS = 74, TL_TOP = 36;
const secKey = (id) => (id === "ev" && S.mode === "major" ? "mj" : id);
function tlParts() {
  const t = $("#tl"), maj = S.mode === "major", wars = t.classList.contains("wars"), ids = maj ? (wars ? ["ev", "wr"] : ["ev"]) : ["ev", "pg", "wr"];
  const L = ids.map((id) => { const s = SEC[id], u = S.secH[secKey(id)], forced = (id === "ev" && maj) || (id === "wr" && wars), named = forced || (u != null && u >= s.cH + 16), content = named ? s.nH : s.cH, def = id === "ev" && maj ? Math.min(s.nH, MAJ_VIS) : content; return { id, named, content, h: u != null ? u : def, auto: u == null }; });
  const need = () => TL_TOP + L.reduce((a, x) => a + 12 + x.h + 7, 0) + 2;
  if (S.tlH != null) { let extra = Math.min(tlMax(), S.tlH) - need(); L.forEach((x) => { if (extra > 0 && x.auto && x.content > x.h) { const d = Math.min(extra, x.content - x.h); x.h += d; extra -= d; } }); }
  return { L, need: need() };
}
const tlMax = () => Math.max(60, innerHeight - 150);
function tlFit() {
  if (!SEC.ev) return; const t = $("#tl"), maj = S.mode === "major"; t.classList.toggle("maj", maj);
  const P = tlParts(), tr = $("#tlTrack"); let y = TL_TOP;
  ["ev", "pg", "wr"].forEach((id) => { const x = P.L.find((q) => q.id === id), sec = tr.querySelector('.sec[data-s="' + id + '"]'), lab = tr.querySelector('.pgl[data-s="' + id + '"]'), grip = tr.querySelector('.sgrip[data-s="' + id + '"]');
    [sec, lab, grip].forEach((el) => { el.style.display = x ? "block" : "none"; }); if (!x) return;
    const more = x.content > x.h + 2;
    lab.firstChild.style.top = y + "px"; lab.firstChild.textContent = (id === "ev" && maj ? SEC.ev.tm : SEC[id].t) + (more ? " · more rows out of sight: scroll or drag up and down inside this part, or pull the line under it down" : "");
    sec.classList.toggle("named", x.named); sec.style.top = y + 12 + "px"; sec.style.height = x.h + "px"; grip.style.top = y + 12 + x.h + "px"; y += 12 + x.h + 7; });
  const h = Math.round(Math.min(tlMax(), S.tlH != null ? S.tlH : P.need)); $("#tlScroll").style.height = h + "px"; tr.style.minHeight = P.need + "px"; t.classList.toggle("tlv", h < P.need - 2);
}
/* in "Major events, one by one" the row of the account being played is brought into view inside its part */
function majInView() { const ml = $('#tlTrack .sec[data-s="ev"]'), c = $("#tlTrack .ev.mj.cur"); if (!ml || !c || S.mode !== "major") return; const top = c.offsetTop, vis = ml.clientHeight; if (top < ml.scrollTop || top > ml.scrollTop + vis - 14) ml.scrollTop = Math.max(0, top - Math.min(28, vis / 2)); }
function speedBy(d) { const sel = $("#tlSpeed"); sel.selectedIndex = clamp(sel.selectedIndex + d, 0, sel.options.length - 1); S.speed = +sel.value; }

/* ---------- the timeline of wars by death toll, as it stood on the Wars, Militaries and Weapons map ---------- */
const WARK = (w) => { const v = w.d.dhi || w.d.dlo || 0; return v >= 1e7 ? 1.45 : v >= 1e6 ? 1.2 : v >= 3e5 ? 1 : 0.85; };
const WCOL = (v) => { if (!v) return "#8a7f86"; const l = Math.log10(v); return l >= 7 ? "#5e1f33" : l >= 6 ? "#86354f" : l >= 5.5 ? "#a66578" : l >= 5 ? "#c99aa6" : "#e9d3d8"; };
function buildWarTL() {
  const el = $("#wtl"); if (!el || !WARS.length) return;
  const lo = Math.min.apply(null, WARS.map((w) => w.y[0])) - 20, LN = (y) => Math.log(NOW + 5 - y), A0 = LN(lo), B0 = LN(NOW), X = (y) => ((A0 - LN(y)) / (A0 - B0)) * 100;
  const ticks = [-500, 0, 500, 1000, 1300, 1500, 1600, 1700, 1800, 1850, 1900, 1925, 1950, 1975, 2000, NOW].filter((y) => y >= lo);
  const lanes = []; let bars = "";
  WARS.slice().sort((a, b) => a.y[0] - b.y[0]).forEach((w) => { const a = X(w.y[0]), b = Math.max(a + 0.5, X(Math.min(NOW, w.y[1] + 1))); let l = lanes.findIndex((end) => end <= a); if (l < 0) { l = lanes.length; lanes.push(0); } lanes[l] = b + 0.25; bars += '<div class="wb" data-id="' + w.id + '" style="left:' + a.toFixed(3) + "%;width:" + (b - a).toFixed(3) + "%;top:" + l * 13 + "px;background:" + WCOL(w.d.dhi) + '"><span>' + esc(w.n) + "</span></div>"; });
  el.innerHTML = '<div class="wtl-h"><b>The deadliest wars in history: a timeline</b><span>Click a bar for the war. The scale gives the last centuries more room. Darker means more dead.</span><button class="btn" id="wtlX" type="button">Hide</button></div><div class="wtl-b"><div class="wtl-ax">' + ticks.map((y) => '<i style="left:' + X(y).toFixed(3) + '%">' + (y < 0 ? -y + " BCE" : y) + "</i>").join("") + '</div><div class="wtl-l" style="height:' + lanes.length * 13 + 'px">' + bars + "</div></div>";
  $("#wtlX").onclick = () => { const shut = el.classList.toggle("shut"); $("#wtlX").textContent = shut ? "Show the wars timeline" : "Hide"; };
  $$("#wtl .wb").forEach((b) => { b.onclick = () => openNode(b.dataset.id); b.onmousemove = (ev) => { const w = N[b.dataset.id]; tip("<b style='font-weight:400'>" + esc(w.n) + "</b><br><span class='mute'>" + esc(w.d.date || "") + (w.d.deaths ? " &middot; " + esc(w.d.deaths) + " dead" : "") + "</span>", ev.clientX, ev.clientY - 60); }; b.onmouseleave = () => tip(""); });
}

/* ---------- left panel ---------- */
const TABS = [["ev", "Events"], ["era", "Moments"], ["pe", "People"], ["pg", "Progressions"], ["en", "Things"], ["st", "States"], ["co", "Countries"], ["war", "Wars"], ["bt", "Battles"]];
function buildKey() {
  let h = '<div class="psec" style="margin-top:6px">Find Anything on the Map</div><input id="q" class="inp" type="search" placeholder="A name: Haiti, sugar, Hastings" autocomplete="off"><div id="hits"></div>';
  h += '<div class="psec">Everything on the Map</div><div class="tabs">' + TABS.map((t) => '<button class="btn" data-tab="' + t[0] + '">' + t[1] + "</button>").join("") + '</div><div id="ilist" class="scroll"></div>';
  $("#keyBody").innerHTML = h;
  const q = $("#q");
  q.oninput = typed; q.onfocus = () => { if (q.value) typed(); };
  q.onkeydown = (ev) => { const rows = $$("#hits .h"); if (ev.key === "ArrowDown" || ev.key === "ArrowUp") { ev.preventDefault(); S.hi = clamp((S.hi == null ? -1 : S.hi) + (ev.key === "ArrowDown" ? 1 : -1), 0, rows.length - 1); rows.forEach((r, i) => r.classList.toggle("hi", i === S.hi)); if (rows[S.hi]) rows[S.hi].scrollIntoView({ block: "nearest" }); } else if (ev.key === "Enter") { if (rows[S.hi]) rows[S.hi].click(); else ask(q.value); } else if (ev.key === "Escape") { $("#hits").innerHTML = ""; } ev.stopPropagation(); };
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
  else if (S.tab === "pg") h = '<div class="g">Progressions and discoveries: changes in what people made, knew and how they lived, none of them an invasion. Many helped some people and cost others. Oldest first.</div>' + ENTS.filter(isPG).sort((a, b) => a.y - b.y).map((n) => li(n.id, fshort(n.y), n.n + (n.k === "progress" ? " (" + fspan(n.y, n.y2) + ")" : ""))).join("");
  else if (S.tab === "en") Object.keys(KIND).forEach((k) => { const es = ENTS.filter((n) => n.k === k).sort((a, b) => a.n.localeCompare(b.n)); if (es.length) h += '<div class="g">' + esc(KIND[k]) + "</div>" + es.map((n) => li(n.id, null, n.n)).join(""); });
  else if (S.tab === "co") h = '<div class="g">' + CO.length + " countries and territories of today, A to Z. Each opens its own history.</div>" + CO.slice().sort((a, b) => a.title.localeCompare(b.title)).map((n) => li(n.id, null, n.title)).join("");
  else if (S.tab === "war") h = '<div class="g">' + WARS.length + " wars from Wikipedia's list by death toll, oldest first</div>" + WARS.slice().sort((a, b) => a.y[0] - b.y[0]).map((w) => li(w.id, fshort(w.y[0]), w.n + (w.d.deaths ? " (" + w.d.deaths + " dead)" : ""))).join("");
  else if (S.tab === "bt") { const y = Math.round(S.year), i0 = btLo(y), a = Math.max(0, i0 - 150), b = Math.min(BT.length, i0 + 250); h = '<div class="g">' + num(BT.length) + " battles on the map. Listed: those nearest " + esc(fy(y)) + '. Move the timeline for others, or search a name.</div>' + BT.slice(a, b).map((n) => li(n.id, fshort(n.y[0]), n.n)).join(""); }
  else h = '<div class="g">' + ST.length + " states, A to Z</div>" + ST.slice().sort((a, b) => a.n.localeCompare(b.n)).map((s) => li(s.id, fshort(s.y[0]), s.n)).join("");
  $("#ilist").innerHTML = h; $$("#ilist [data-id]").forEach((el) => { el.onclick = () => openNode(el.dataset.id); });
}

/* ---------- right panel ---------- */
function buildTr() {
  let h = '<div class="psec" style="margin-top:0">Basemap</div><div class="bases">' + CulpritsBasemaps.list.map((b) => '<label><input type="radio" name="bm" value="' + b[0] + '"' + (BM.current() === b[0] ? " checked" : "") + "> " + esc(b[1]) + "</label>").join("") + "</div>";
  h += '<div class="psec">Globe</div><div class="grow"><div class="seg"><button class="btn' + (proj === "globe" ? " on" : "") + '" data-proj="globe">Round</button><button class="btn' + (proj === "mercator" ? " on" : "") + '" data-proj="mercator">Flat</button></div><label class="chk g3d"><input type="checkbox" id="t3d"' + (BM.terrainOn && BM.terrainOn() ? " checked" : "") + '> 3D</label><span class="info" tabindex="0" aria-label="About 3D" data-tip="Raises the ground in 3D, with its real heights: mountains and valleys stand up. Heights are raised more when zoomed out, so whole ranges show at world scale. To tilt and turn the map, hold the right mouse button and drag; on a trackpad, hold Ctrl and drag; or hold Shift and use the arrow keys. It asks more of the computer while history plays.">i</span></div>';
  let k = '';
  /* round one hundred and eleven: each row of the key is a switch for what it names (data-l lists the switches it stands for) */
  const L = (keys, sw, t) => '<label class="lgr"><input type="checkbox" data-l="' + keys + '"' + (keys.split(",").every((q) => S[q]) ? " checked" : "") + ">" + sw + "<span>" + t + "</span></label>";
  const dot = (st) => '<i class="d4" style="' + st + '"></i>';
  k += '<div class="psec" style="margin-top:0">Key</div><div class="mute" style="font-size:11.4px;line-height:1.45">Every row of this key is a switch: untick a row to take what it names off the map, tick it to bring it back.</div><div class="lg">' +
    L("tBand,tLine,tFig,tTag", '<i class="l1"></i>', "An invasion under way, growing along its route") +
    L("past", '<i class="l2"></i>', "Earlier invasions; they fade out with time") +
    L("tDots", '<i class="d1"></i>', "An invasion: click for the full account") +
    L("mv", '<i class="d2"></i>', "Land that changed hands: click for who gained and who lost") +
    L("pg", dot("background:rgba(179,154,184,.28);border:1.5px solid #b39ab8;width:8px;height:8px"), "A progression or discovery") +
    L("bt", '<i class="d3"></i>', "A battle, shown for a few years after it was fought; close in it is a small pair of crossed swords") +
    L("war", dot("background:none;border:1.5px solid #cfc9c2;border-radius:2px;width:9px;height:9px"), "A square with crossed swords: a war from the list by death toll, at a centre of its fighting chosen by hand, through the years it lasted, larger for a higher toll") +
    L("pi", '<i class="d4"></i>', "A pirate attack on a ship") +
    L("cl", dot("background:#8aa0b8;opacity:.7;width:9px;height:9px"), "Armed clashes in one year, larger for more deaths") +
    L("rc0", dot("background:#b98aa0"), "Terrorist attack before 2020") + L("rc1", dot("background:#c8cfd4"), "Nuclear explosion") + L("rc2", dot("background:#8f9bb8"), "Military unit") +
    L("rc3", dot("background:#7f8fa8"), "Base, airfield or port") + L("rc4,fortu", dot("background:#a59a8e"), "Castle or fort") + L("rc5", dot("background:#9fb0a8"), "Missile or weapons test site") +
    L("rc6", dot("background:#9fb0a8"), "Organisation listed as terrorist, dissolved before 2020") +
    L("hgt", dot("background:linear-gradient(90deg,rgba(96,110,74,.5),rgba(118,96,76,.7),rgba(214,212,208,.9));width:22px;border-radius:2px"), "Height of the land on the Atlas, low to high, and the sea floor darker with depth") + "</div>";
  k += '<div class="psec">What the icons mean</div><div id="iclist" class="icl"></div>';
  k += '<div class="psec">On the map</div>' + [["pol", "States and peoples of the time"], ["names", "Their names"], ["mv", "Land changing hands"], ["mvOdd", "Also mark renamings and probable errors in the border data"], ["pg", "Progressions and discoveries (" + ENTS.filter(isPG).length + ")"], ["bt", "Battles (" + num(BT.length) + ")"], ["war", "Wars from the list by death toll (" + WARS.length + ")"], ["ct", "Cities rising, growing and shrinking (" + num(CT.length) + ")"], ["pi", "Pirate attacks at sea, 1993 to 2020"], ["past", "Routes of earlier invasions"]].concat([["cl", "Armed clashes, 1989 to 2019 (UCDP)"], ["rc0", "Terrorist attacks before 2020 (Wikidata)"], ["rc1", "Nuclear explosions"], ["rc5", "Missile and weapons test sites"], ["rc6", "Organisations listed as terrorist, dissolved before 2020"], ["rc2", "Military units, from the year formed"], ["rc3", "Military bases, airfields and ports with a recorded date"], ["rc4", "Castles and forts with a recorded date"], ["fortu", "Castles and forts with no date (about 73,000), each shown in the years its type was built and used<span id=\"fortlab\" class=\"mute\"></span>"]]).map((c) => '<label class="chk"><input type="checkbox" data-c="' + c[0] + '"' + (S[c[0]] ? " checked" : "") + "> " + c[1] + "</label>").join("");
  k += '<div class="psec">Toggle any part playing</div><div class="togs">' + TOG.map((t) => '<label class="chk"><input type="checkbox" data-c="' + t[0] + '"' + (S[t[0]] ? " checked" : "") + "> " + t[1] + "</label>").join("") + "</div>";
  $("#trBody").innerHTML = h; $("#tr2Body").innerHTML = k; if (ready) iconImgs();
  $$("#trBody input[name=bm]").forEach((r) => { r.onchange = () => BM.set(r.value); });
  $$("#trBody [data-proj]").forEach((b) => { b.onclick = () => { setProj(b.dataset.proj); setTimeout(() => { if (A.ev && !A.done) frameOn(A.ev.pts.map((w) => [w.lng, w.lat]), 800); else wholeWorld(map.getCenter().lng); }, 80); }; });
  const t3 = $("#t3d"); if (t3) t3.onchange = () => { if (BM.terrain) BM.terrain(t3.checked); };
  /* the information mark beside 3D opens its note in the map's hover box (round sixty), so the note is not clipped by the panel */
  $$("#trBody .info").forEach((el) => { const on = (ev) => { const r = el.getBoundingClientRect(); tip(esc(el.dataset.tip), Math.max(8, r.left - 280), r.bottom + 8); }; el.onmouseenter = on; el.onfocus = on; el.onmouseleave = () => tip(""); el.onblur = () => tip(""); });
  $$("#tr2Body [data-c]").forEach((c) => { c.onchange = () => { S[c.dataset.c] = c.checked; if (c.dataset.c === "fortu") loadForts(c.checked); else { if (c.dataset.c === "mvOdd" && ready) S.mvr = moves(S.year); vis(); } lgSync(); }; });
  /* the rows of the key: one listener on the box, since the icon list is drawn again whenever the basemap changes */
  const t2 = $("#tr2Body");
  if (!t2._lg) { t2._lg = true;
    t2.addEventListener("change", (ev) => { const c = ev.target; if (!c || !c.dataset) return;
      if (c.dataset.g) { if (c.checked) delete S.lg[c.dataset.g]; else S.lg[c.dataset.g] = 1; applyLg(); }
      else if (c.dataset.l) { const ks = c.dataset.l.split(","); ks.forEach((q) => { S[q] = c.checked; }); if (ks.indexOf("fortu") >= 0) loadForts(c.checked); vis(); lgSync(); } });
    t2.addEventListener("click", (ev) => { const a = ev.target.closest && ev.target.closest("[data-all],[data-none]"); if (!a) return; ev.preventDefault();
      const pre = a.dataset.all != null ? a.dataset.all : a.dataset.none, on = a.dataset.all != null;
      $$("#tr2Body input[data-g]").forEach((c) => { if (c.dataset.g.indexOf(pre) === 0) { if (on) delete S.lg[c.dataset.g]; else S.lg[c.dataset.g] = 1; } }); applyLg(); }); }
  lgSync();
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
  $("#about").innerHTML += "<h3>Wars, Battles and Pirate Attacks</h3><p>Three sets of records made by others are on the map beside its own accounts. <b>Battles:</b> " + num(BT.length) + " battles, sieges and other armed clashes that DBpedia and Wikidata give both a place and a year, shown as small dots for a few years after each was fought and, close in, as small crossed swords. Opening one takes the map to its place and year. A battle has no text of its own; its box shows the Around You Today of the account or war it was part of and says so. <b>Wars:</b> the " + WARS.length + " wars on Wikipedia's list of wars by death toll, each with its toll, its sides and the opening of its Wikipedia article, drawn as the lower row of bars on the timeline and, on the map, as a square with crossed swords through the years the war lasted. The list gives no place for a war, so each mark sits at a city, battlefield or region at the centre of the fighting, chosen by hand for this map from general knowledge and named in the war's box; it stands for the whole war. Each war has an Around You Today: that of this map's own account of it where there is one, otherwise a text written for the war from general knowledge, not checked sentence by sentence against sources. These were moved here from the Wars, Militaries and Weapons map, which now covers the present. <b>Pirate attacks:</b> " + num(PI.length) + " attacks on ships from 1993 to 2020. All three can be searched by name and switched off in the panel on the right.</p>";
  $("#about").innerHTML += "<h3>Progressions and Discoveries</h3><p>Not everything that changed the world was an invasion. " + ENTS.filter(isPG).length + " entries cover the other kind of change: new tools and findings (writing, iron, the printing press, vaccination, the computer) and long changes in how people lived (the Renaissance, the Industrial Revolution, the abolition of slavery, votes for women). Most helped some people and cost others, often the people on the receiving end of the invasions, and the Around You Today notes give both where they are known. They have a titled row of their own on the timeline, between the invasions and the wars: bars are long changes, small rings are single findings or inventions. On the map each is a mauve ring at the place it began, shown from its year for a while afterwards. Each entry says what it was and what it has to do with the world around you today. The choice of entries is this map's own and is not complete.</p>";
  $("#about").innerHTML += "<h3>Countries of Today</h3><p>Each of " + CO.length + " countries and territories has its own page, opened from the Countries tab, the search box, or by clicking the map and choosing &ldquo;Today this is &hellip;&rdquo;. A page opens with a history written by hand for this map: the first peoples, belief, language, government, the main events and the present. Under it come the map's own records for the country: every state the border data draws over the present capital, then period by period the invasions that crossed the country, the wars and battles fought on it and the land that changed hands inside it. <b>Play its history on the map</b> runs through them with the page left open. The histories are written from general knowledge and not checked line by line. The pages of places with no settled people (Antarctica, Heard Island and others) say so and tell what happened there.</p><h3>Older Records From the Wars Map</h3><p>" + num(REC.length) + " dated records from before 2020 are copied from the files of the Wars, Militaries and Weapons map: terrorist attacks, nuclear explosions, military units, bases, and castles and forts. Armed clashes from 1989 to 2019 are shown as one circle per half-degree square per year (" + num(CL.length) + " circles). Every kind is switched on at the start and can be switched off in the key. About 73,000 castles and forts have no date in their record; each is shown in the years when works of its type were built and used, as Method and sources explains. Most bases have no date either, cannot be placed in time, and remain only on that map.</p>";
  $("#method").innerHTML += "<h3>Countries</h3><p>Outlines and capitals: Natural Earth (public domain). Who held each capital: every outline in the Cliopatria border data that contains the capital's present position. Refugee figures: UNHCR Refugee Data Finder, end of 2024. Alliances: Wikidata.</p><h3>Battles</h3><p>From DBpedia (every military conflict with coordinates) and Wikidata (every item that is a battle, or a kind of battle, with coordinates), joined on the Wikipedia article they share. These are the two sources behind the <a href='https://battles.nodegoat.net/' target='_blank' rel='noopener'>nodegoat map of battles</a>, read directly; nodegoat's own file is not offered for download. " + num(X.battlesNoDate || 0) + " records with a place but no year could not be put on a timeline and are left off. A battle is tied to a war or an account only where its record names that war. Both sources are built from Wikipedia, so they share its gaps: Europe and North America since 1500 are covered far more thickly than anywhere else.</p><h3>Wars by Death Toll</h3><p>Wikipedia, List of wars by death toll (CC BY-SA 4.0), as read " + esc(X.warsRead || "") + ", with the sources the list cites for each toll. Each war's mark on the map sits at a place chosen by hand for this map and stands for the whole war; it is not a battle site.</p><h3>Pirate Attacks</h3><p>Benden, Feng and Wang, Crime at Sea: A Global Database of Maritime Pirate Attacks (1993&ndash;2020), Journal of Open Humanities Data, 2021 (CC BY 4.0), from International Maritime Bureau reports.</p><h3>Deaths in War</h3><p>The range of 150 million to 1 billion is from Chris Hedges, What Every Person Should Know About War (2003).</p>";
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
  /* the same count set against how many people were alive and how many states there were to fight */
  const POP = X.pop || [], popAt = (y) => { let a = POP[0], b = POP[POP.length - 1]; for (let i = 1; i < POP.length; i++) if (POP[i][0] >= y) { a = POP[i - 1]; b = POP[i]; break; } return a[1] + (b[1] - a[1]) * clamp((y - a[0]) / ((b[0] - a[0]) || 1), 0, 1); };
  const st = []; for (let y = Y0; y <= Y1; y++) st.push(recsAt(y).length);
  const dec = (f) => { const o = []; for (let i = 0; i < n; i += 10) { let v = 0; for (let j = i; j < Math.min(n, i + 10); j++) v += f(j); o.push(v); } return o; };
  const mini = (vals, col) => { const m = Math.max.apply(null, vals) || 1, w = 200, hh = 44; return '<svg viewBox="0 0 ' + w + " " + hh + '" preserveAspectRatio="none"><path d="' + vals.map((v, i) => (i ? "L" : "M") + ((i / (vals.length - 1)) * w).toFixed(1) + " " + (hh - 3 - (v / m) * (hh - 6)).toFixed(1)).join("") + '" fill="none" stroke="' + col + '" stroke-width="1.3"/></svg>'; };
  const perPop = dec((i) => bt[i] / (popAt(i + Y0) / 1e8)), perSt = dec((i) => (st[i] ? bt[i] / (st[i] / 100) : 0)), perBoth = dec((i) => (st[i] ? bt[i] / (popAt(i + Y0) / 1e8) / (st[i] / 100) : 0));
  const pk = (a) => { let m = 0; a.forEach((v, i) => { if (v > a[m]) m = i; }); return Y0 + m * 10 + "s"; };
  const minis = '<div class="minis"><div>' + mini(perPop, "#d9a39a") + "Battles per decade for every 100 million people alive. Highest in the " + pk(perPop) + ".</div><div>" + mini(perSt, "#b9c3cf") + "Battles per decade for every 100 states on the map that year. Highest in the " + pk(perSt) + ".</div><div>" + mini(perBoth, "#cdb7b0") + "Weighted by both people and states. Highest in the " + pk(perBoth) + ".</div></div>" +
    '<p class="cap">The three small lines run from 1500 to 2020, left to right. World population: Our World in Data (HYDE, Gapminder and UN figures), about ' + (popAt(1500) / 1e6).toFixed(0) + " million in 1500 and " + (popAt(2020) / 1e9).toFixed(1) + " billion in 2020. States: the count of separate states in the border data each year, from " + st[0] + " in 1500 to " + st[n - 1] + " in 2020. No yearly count of war deaths back to 1500 is on the map, so these weight battles, not deaths.</p>";
  el.innerHTML = '<p class="big">Estimates of the number of people killed in wars through all of human history run from 150 million to 1 billion. <span class="mute" style="font-size:12px">Chris Hedges, <a href="https://www.nytimes.com/2003/07/06/books/chapters/what-every-person-should-know-about-war.html" target="_blank" rel="noopener">What Every Person Should Know About War</a>, 2003.</span></p>' +
    '<svg viewBox="0 0 ' + W + " " + Hh + '" preserveAspectRatio="none" role="img" aria-label="Battles recorded per year and wars under way per year, 1500 to 2020">' + bars + '<path d="' + line + '" fill="none" stroke="#e6e2ea" stroke-width="1.1"/>' + ticks + "</svg>" +
    '<p class="cap"><b style="font-weight:400;color:#d9a39a">Bars:</b> battles and other armed clashes recorded for each year from 1500 to 2020, out of the ' + num(BT.length) + " on this map (most in " + top.map((t) => t[1] + " with " + t[0]).join(", ") + '). <b style="font-weight:400;color:#e6e2ea">Line:</b> how many of the ' + WARS.length + ' wars on Wikipedia\'s list by death toll were under way (at most ' + mw + ' at once). Both are counts of what has been recorded, and recent centuries are far better recorded. A fuller count of this kind, of every pair of sides at war in each year from 1500 to 2020, is in Bajpai and Singh, <a href="https://www.researchgate.net/publication/353053943_Temporal_Analysis_of_Worldwide_War" target="_blank" rel="noopener">Temporal Analysis of Worldwide War</a> (2021), whose curve peaks in 1914, in 1945 and, highest of all, after 2001.</p>' + minis;
}

/* ---------- about and method ---------- */
function buildInfo() {
  const nE = EV.filter((e) => !e.kind).length, nP = ENTS.filter((n) => n.k === "person").length, nG = ENTS.filter(isPG).length, nT = ENTS.length - nP - nG, nL = EV.reduce((s, e) => s + (e.to || []).length, 0) + ENTS.reduce((s, n) => s + (n.ln || []).length, 0);
  const KN = {}; Object.keys(MVKIND).forEach((k) => { KN[MVKIND[k]] = (KN[MVKIND[k]] || 0) + 1; });
  const sndIds = Object.keys(D.snd || {}).filter((id) => N[id]).sort((x, y) => (N[x].year != null ? N[x].year : Array.isArray(N[x].y) ? N[x].y[0] : N[x].y) - (N[y].year != null ? N[y].year : Array.isArray(N[y].y) ? N[y].y[0] : N[y].y));
  const sndList = sndIds.map((id) => { const n = N[id], yy = n.year != null ? n.year : Array.isArray(n.y) ? n.y[0] : n.y; return '<li><a class="sndgo" data-snd="' + id + '">' + esc(n.title || n.t || n.n) + "</a>" + (yy != null ? ' <span class="mute">(' + esc(isPG(n) ? "progression or discovery, " : "") + "from " + esc(fy(yy)) + ")</span>" : "") + ": " + D.snd[id].map((k) => esc(k[1])).join("; ") + ".</li>"; }).join("");
  $("#about").innerHTML = "<h2>About This Map</h2>" +
    "<p>History is usually handed over in pieces: a war here, a king there, a date to memorise. The pieces are rarely joined, so it is hard to see what any of them has to do with the street you live on. This map joins them. It follows one thread, who invaded whom, from the first humans to this year.</p>" +
    "<h3>Two Ways to Watch</h3><ul><li><b>All of history.</b> The years run forward on a flat map of the whole world. Borders move year by year. Every movement under way is drawn at the same moment as a coloured band with a small group of figures at its front, and the list on the right names each one and gives its reason. A square icon marks each place where land passed from one state to another; click it for who gained, who lost, and how or why.</li><li><b>Major events, one by one.</b> The " + EV.length + " written accounts, followed in order of time, with the map moving to each and zooming to follow it as it unfolds. Only that account is in full colour while it plays; the rest of the world in those years is shown pale.</li><li>Switching between the two keeps the year. The two Play buttons of the opening box and the &#9198; button start from the beginning.</li></ul>" +
    "<h3>How to Use It</h3><ul><li><b>Speed and even pace.</b> The speed menu sets how fast the years run. With <b>Even pace</b> off, each period runs at a set number of years a second. With it on, the years run fast when little is changing on the map and slowly when much is: it counts border changes, the starts of accounts and wars, and battles, averaged over the 25 years either side, and the whole run takes the same time as before. Early history then passes several times faster, and the centuries with the most recorded changes, from about 1000 to 1950, more slowly.</li>" +
    "<li><b>The timeline.</b> Drag the strip along the bottom sideways to move through time, or click any point on it to jump to that year. The top row names each period; click a name for a description of the whole world at that time. Under it are three parts: the accounts, the Progressions and discoveries, and the wars by death toll. Drag the line under a part down to make that part taller and put names on its bars; drag the top edge of the timeline to make all of it taller; double-click either to set it back. Where a part has rows out of sight, turn the mouse wheel or drag up and down inside it. Where nothing is out of sight, the wheel slides through time, and with Shift held it always does. <b>Hide the timeline</b> at its left folds it away. While <b>Major events, one by one</b> is on, the accounts part shows each account as a named bar.</li>" +
    "<li><b>Click anything.</b> A band, a group of figures or a dot opens the full account of that invasion or movement. A coloured territory opens the written history of that state, with a button that plays its history on the map. A square icon opens a change of border. A city, a battle, a war or any other mark opens its own box.</li>" +
    "<li><b>Why.</b> With the <b>Why</b> button on, a click on anything on the map gives a small box saying why it happened, in place of the full box.</li>" +
    "<li><b>Inside an account.</b> The parts come in the same order every time: what came before, the event itself, what came after, and Around You Today, which ties it to things in the present. <b>Watch it unfold on the map</b> plays that account by itself. Three lists under the event are closed until clicked: how it unfolded place by place, territory step by step, and the battles recorded for it. A name with a solid underline opens that name on this map; a dotted underline opens Wikipedia.</li>" +
    "<li><b>The box on the right.</b> At its top: &#8644; widens it and narrows it again, &#9652; pulls it up to its title, &times; closes it and leaves what it set playing, and &#9632; closes it and clears what it put on the map, as Escape does. The arrows go back and forward through what was opened from inside it.</li>" +
    "<li><b>The key and its switches.</b> The box <b>Key and what is on the map</b> on the right lists every mark, colour and figure. Every row of it is a switch: untick a row and that kind of thing leaves the map, whether it is one kind of movement, the invasions of one period, one kind of border change such as changes of name only, one kind of pin, one kind of city or one kind of record. Each group has <b>all on</b> and <b>all off</b>. Below the key are switches for whole layers and for each part of what plays.</li>" +
    "<li><b>Find.</b> Type a few letters of any name in the box on the left and pick from the list. The tabs under it list every account, moment, person, progression, thing, state, country, war and battle.</li><li><b>Countries.</b> Use the Countries tab or the search box for one country's written history from its first peoples to now, with a button that plays on the map every account, war and battle tied to it.</li>" +
    "<li><b>Chart of states.</b> The button on the timeline opens one tall chart of every state in the border data, time running down the page.</li><li><b>Guided tour.</b> The opening box has a brief tour of the screen.</li>" +
    "<li><b>Keys.</b> Space plays and pauses. Left and right arrows go to the previous or next invasion. Plus and minus change the speed. Escape closes the open box.</li></ul>" +
    "<h3>What Is on It So Far</h3><p>" + EV.length + " written accounts (invasions, migrations, colonisations, revolts, civil wars and the other kinds named in the key), " + ERAS.length + " descriptions of the world at one moment, " + nP + " people, " + nG + " progressions and discoveries (the wheel, printing, the Industrial Revolution, votes for women), " + nT + " connected things (goods, diseases, faiths, languages, organisations, holidays, countries and places) and " + nL + " written links between them. From the border data: " + num(ST.length) + " states with " + num(RC.length) + " dated outlines, and " + num(MV.length) + " changes of land from one state to another. Every state has a written history of its own, and every change of land has a note written by hand saying how or why it happened. " + num(CT.length) + " cities appear, grow, shrink and leave the record. Twenty-two of the accounts are of peoples who lived without a state and so are missing from the border data. The accounts were widened region by region, but they still tell only a share of history's wars; a change of border with no account near it is explained by its own note.</p>" +
    "<h3>Entries With a Recording</h3><p>" + sndIds.length + " entries carry a sound recording under their picture. Each was picked by hand for that entry; how they were chosen is under Method and sources. Click a name to open it.</p><ul class=\"sndl\">" + sndList + "</ul>";
  /* one listener on the box: later sections are added to its text, which would drop listeners set on the names themselves */
  $("#about").addEventListener("click", (ev) => { const el = ev.target.closest && ev.target.closest(".sndgo"); if (!el) return; $("#about").classList.remove("open"); openNode(el.dataset.snd); });
  $("#method").innerHTML = "<h2>Method and Sources</h2>" +
    "<h3>What Counts as an Invasion</h3><p>An armed or forced move by one people or state into land held by another, with the aim of ruling it, settling it or taking from it. The earliest entries (the spread of modern humans, of farmers, of steppe herders, of Bantu-speaking and Austronesian peoples) were slow movements of families, not armies. They are included because they decided who lived where before states existed. An entry that was not an invasion is not called one: each account carries its own kind (migration, colonisation, raid, forced trade in people, revolt, civil war, collapse or partition, occupation, covert intervention, seasonal voyages for trade, or the consequence of an earlier event, such as the Black Death and the founding of the United Nations), and its box and its colour on the map follow that kind. Changes that were not movements of people at all, such as tools, findings and long changes in how people lived, are kept apart as Progressions and discoveries.</p>" +
    "<h3>How Each Account Is Written</h3><p>Every account has the same parts in the same order: what came before, the event, what came after, and Around You Today, which names things in the present that come from it. The links under it are single sentences stating how one entry led to another. The search box finds names in the map's own lists; nothing is fetched from the internet to answer it.</p>" +
    "<h3>Sources and Their Limits</h3><ul><li><b>Text.</b> Written for this map from general knowledge of the standard reference histories. This holds for the accounts, the descriptions of each period, the histories of " + num(ST.length) + " states and " + CO.length + " countries, the notes on " + num(MV.length) + " changes of border, the Progressions and discoveries and every Around You Today. Each account names a reference article that lists the books and papers behind it. Where historians give a range (deaths in a war, the size of a population) the range is given. What is said about events of 2026 was looked up in news reports on the dates the entries name. The text has not been checked line by line against sources. A sample of 100 dated claims taken from all parts of the map was checked in December 2026: 99 could be checked, 87 were right, and 12 were off by a year, a month or a figure, or ran two events together; none was wrong in substance, and the 12 were corrected. On that sample about one dated claim in eight elsewhere on the map is off in a detail, most often in the notes on border changes and the country histories. Treat any figure as provisional.</li>" +
    "<li><b>Borders from 3400 BCE.</b> Cliopatria, the polity border data of the Seshat Global History Databank (Bennett and colleagues, 2025, Scientific Data, doi.org/10.1038/s41597-025-04516-9; github.com/Seshat-Global-History-Databank/cliopatria; CC BY 4.0). It gives each state's outline for each stretch of years in which it did not change, so the map can show any single year. Coordinates were rounded to a hundredth of a degree for this map. Its umbrella groupings (names in brackets in the source) are not drawn, because they sit on top of their own members. It records states only: peoples who lived without a state are not drawn, and empty space on the map does not mean empty land. Its authors note that each outline is one reading of the evidence and that dates of change are approximate, more so the further back.</li>" +
    "<li><b>Before 3400 BCE.</b> Five pictures of the world's peoples and cultures from the Historical Basemaps project (A. Ourednik and contributors, GPL-3.0). These are rough areas, not borders.</li>" +
    "<li><b>Land changing hands.</b> Worked out for this map, not taken from a source. Each new outline of a state was compared with the outlines of the year before. Where it covers ground that was drawn under another state, and that state's own outline no longer covers it, a change is recorded: the year, the two states, the place and the approximate area. Thin strips along a border (under about 6 km wide on average) and patches under 400 km&sup2; are left out as drawing differences between one outline and the next. The outlines alone cannot tell a conquest from a renaming, so every change was then given a note written by hand, from general knowledge, on how or why it happened, and the notes were read again to mark the changes that are not ordinary: " + num(KN.s || 0) + " where the same land only passed under a new name or ruling house, " + num(KN.o || 0) + " where two outlines overlap and nothing passed, " + num(KN.x || 0) + " where no such change happened, " + num(KN.l || 0) + " real changes under a wrong name (the right state is given beside most of them) and " + num(KN.d || 0) + " that are doubtful. Renamings, overlaps and changes that did not happen are left off the map unless the switch &ldquo;Also mark renamings and probable errors in the border data&rdquo; is on. Where the border data's year is off, the right year is given beside the change, and most of those changes play in the right year. The names, outlines and dates are Cliopatria's; the pairing of who lost land to whom is this map's own. The marking rests on the notes and has not been checked against sources, and the changes not marked are treated as ordinary.</li>" +
    "<li><b>States.</b> Every state in the border data can be searched and opened. Each has a history written for this map, from about 120 to 300 words, and a playthrough of the accounts that name it and of whom it grew against and lost land to in each period. A state is tied to a written account only when the account names it as one of its sides. A border change is tied to an account only where that tie was chosen by hand.</li>" +
    "<li><b>Routes and bands.</b> Each route is a smooth curve through the places named in the account, in date order. It shows the order and direction of events, not the roads or sea lanes used. The band drawn along it has one width set by the kind of movement (about 60 km for a migration, 14 for an army, 8 for a raid, 5 for a fleet), which is a drawing rule and not a measured width. The pins along a route appear only where the account's own note says what happened there.</li>" +
    "<li><b>Cities.</b> " + CTSRC + " The tables list only cities above a cut-off, so villages and small towns are missing, a city's first figure is not the year it was founded and its last is not the year it ended. Between two figures the number is drawn evenly from one to the other.</li>" +
    "<li><b>Pictures.</b> Each picture is the lead image of the reference article, loaded from Wikipedia when a box is opened. It is shown whole, in its own proportions, in the box at its usual width and when the box is widened. Its credit and licence are on the linked page. A box with no picture means none was available.</li>" +
    "<li><b>Recordings.</b> " + Object.keys(D.snd || {}).length + " entries carry a recording; they are listed in About this map. Each was picked by hand for that entry, and the line under it says what it is and why it belongs there. None is chosen by region or period. Entries with no fitting recording have none, which is most of them. The files are on Wikimedia Commons and load when a box is opened. Each file was confirmed to exist there; none was played from start to end when it was chosen.</li>" +
    "<li><b>Castles and forts with no date.</b> About 73,000 records from Wikidata give no year. Each is shown for the years when works of its type were built and used (a castle from 900 to 1650, a hillfort from 1200 BCE to 100 CE, a pillbox from 1914 to 1991, and so on; 40 spans in all, listed in build_forts.py). Types that name no period, such as fort or town wall, take the start year of their region. The spans were written from general knowledge and not checked against sources, and a single record may be older or younger than its span.</li>" +
    "<li><b>Recent events.</b> This is a map of history. The accounts of wars still being fought when they were written (Ukraine, Gaza, the war on Iran of 2026, Yemen) describe them as they stood between 30 November and 6 December 2026 and are not kept up to date, and the last sentences of the country histories describe 2026 as it stood when each was written. Events after 2020 are followed on the Wars, Militaries and Weapons map.</li></ul>" +
    "<h3>Basemaps</h3><p>The six basemaps are the same ones used on the other maps of this site. None shows today's political names or borders under the past. The Atlas tints the land by its height and shades its relief, and the 3D switch raises it. Colours of the territories, routes and dots change with the basemap so that they stay readable on it. Territories that the border data counts as parts of one larger power share a colour.</p>";
}

/* ---------- go ---------- */
function init() {
  addLayers(); paint(); vis(); buildTL(); buildKey(); buildTr(); buildInfo(); buildStat(); buildMore(); wireMap(); freeFlat(); ready = true; setTimeout(() => { if (S.fortu) loadForts(true); }, 6000);
  setYear(-70000, true); $("#tlScroll").scrollLeft = 0;
  const mini = (box, btn) => { btn.onclick = () => { box.classList.toggle("min"); btn.textContent = box.classList.contains("min") ? "+" : "−"; }; };
  mini($("#key"), $("#toggleKey")); mini($("#tr"), $("#toggleTr")); mini($("#tr2"), $("#toggleTr2"));
  $("#detX").onclick = () => closeBox(); $("#detStop").onclick = () => closeDet(); $("#detMin").onclick = () => minBox();
  /* when every box on the right is folded up, the whole-world and zoom buttons move into the corner above the timeline */
  { const rc = () => { const tr = $("#tr"), t2 = $("#tr2"), fd = $("#feed"); document.body.classList.toggle("rcol-min", !!(tr && tr.classList.contains("min")) && !!(t2 && t2.classList.contains("min")) && !!(fd && (!fd.classList.contains("on") || fd.classList.contains("min")))); };
    if (window.MutationObserver) ["#tr", "#tr2", "#feed"].forEach((q) => { if ($(q)) new MutationObserver(rc).observe($(q), { attributes: true, attributeFilter: ["class"] }); }); rc(); }
  /* round eighty-four: the icon buttons in the boxes and on the timeline explain themselves in the map's own small box on hover,
     instead of the browser's slow grey tooltip. The title is moved to data-tip the first time the pointer reaches the element,
     so the native tooltip never appears and nothing has to be rewritten wherever these buttons are built. */
  {
    const inPanel = (el) => el.closest("#det, #dock, #tl, #tr, #tr2, #feed, #hm, #intro, #tour, .card");
    const tipOf = (el) => {
      const t = el.closest("[data-tip], [title]");
      if (!t || !inPanel(t)) return null;
      if (t.title) { t.dataset.tip = t.title; t.title = ""; }
      return t.dataset.tip ? t : null;
    };
    const show = (ev) => {
      const t = tipOf(ev.target);
      if (!t) { if (tipFor) { tipFor = null; tip(""); } return; }
      tipFor = t;
      const r = t.getBoundingClientRect();
      tip(esc(t.dataset.tip), Math.min(r.left, innerWidth - 360), r.bottom + 6);
    };
    let tipFor = null;
    document.addEventListener("mouseover", show, true);
    document.addEventListener("mouseout", (ev) => { if (tipFor && !tipOf(ev.target)) { tipFor = null; tip(""); } }, true);
    document.addEventListener("click", () => { if (tipFor) { tipFor = null; tip(""); } }, true);
  }
  addEventListener("keydown", (ev) => { if (ev.key !== "Escape" || /INPUT|TEXTAREA|SELECT/.test((ev.target && ev.target.tagName) || "")) return; if ($("#det").classList.contains("open")) closeDet(); else { pause(); S.queue = null; clearShown(); } });
  $("#detWide").onclick = () => { const on = document.body.classList.toggle("det-wide"); $("#detWide").dataset.tip = $("#detWide").title = on ? "Narrow this box again" : "Widen this box"; $("#detWide").classList.toggle("on", on); $$("#detBody figure img").forEach((im) => { const u = on && im.dataset.big ? im.dataset.big : im.dataset.mid; if (u && im.getAttribute("src") !== u) im.src = u; }); };
  const nav = (fn) => { navving = true; try { fn(); } finally { navving = false; } };
  $("#detBack").onclick = () => { if (NAV.i > 0) { NAV.i--; nav(NAV.st[NAV.i].fn); } else { const o = NAV.origin; NAV.st = []; NAV.i = -1; NAV.origin = null; if (o) { closeDet(true); o(); } else closeDet(); } };
  $("#detFwd").onclick = () => { if (NAV.i < NAV.st.length - 1) { NAV.i++; nav(NAV.st[NAV.i].fn); } };
  $("#worldBtn").onclick = () => { S.free = true; wholeWorld(map.getCenter().lng); };
  const full = (btn, box, x) => { $(btn).onclick = () => { $(box).classList.add("open"); $(box).scrollTop = 0; }; $(x).onclick = () => $(box).classList.remove("open"); };
  $("#method").innerHTML += "<h3>Figures, the spreading of conquests, and names in the text</h3><p>The figures on routes and on changes of border are from game-icons.net (github.com/game-icons/icons), drawn by Lorc, Delapouite, Cathelineau, Caro Asercion, Sbed and Skoll, under the Creative Commons Attribution 3.0 licence; they are recoloured and set in badges here. Which figure a route carries comes from the kind of each account and a few rules by name and period; which figure a change of border carries is sorted automatically from the wording of the note written for it. Where a change of border was a conquest, the land gained is worked out with polygon-clipping (MIT licence) and filled in over up to 25 years before the new outline, in six steps spreading from the conqueror's old border; the border data has no dates between its own, so the steps are a picture of the advance and not a record of it. Names in the text are linked by matching them against the map's own states, countries, people, wars, battles and route places; any other name opens the start of its Wikipedia article, fetched live, which may be the wrong article when a name is shared.</p>";
  $("#method").innerHTML += "<h3>The chart of states</h3><p>The button <b>Chart of states</b> on the timeline opens one tall chart of every state in the border data, from 3400 BCE to today. Its layout follows <i>The Histomap: Four Thousand Years of World History</i> by John B. Sparks (Chicago, 1931), seen in the David Rumsey Map Collection, David Rumsey Map Center, Stanford Libraries. Sparks drew each stream as wide as his own judgement of a people's power. Here the width is measured: the land inside a state's outline in the border data in each of its " + 508 + " mapped years, worked out on the sphere, as a share either of all land held by states that year or of the 134 million km² of land outside Antarctica. Land is not power or population: a steppe khanate draws wider than a small rich kingdom. Between two mapped years the streams are joined by straight edges. States are set west to east by where most of their land lay, in seven parts of the world, and a state with land on several continents sits where the largest share was. Nothing from Sparks's chart itself is copied.</p>";
  full("#aboutBtn", "#about", "#aboutX"); full("#methodBtn", "#method", "#methodX");
  hmInit();
  const closeIntro = () => { $("#intro").classList.remove("on"); $("#veil").classList.remove("on"); };
  const foldTr = () => { if (!$("#tr").classList.contains("min")) $("#toggleTr").click(); if (!$("#tr2").classList.contains("min")) $("#toggleTr2").click(); };
  $("#goPlay").onclick = () => { closeIntro(); foldTr(); setMode("all", true); setTimeout(play, 500); };
  $("#goMajor").onclick = () => { closeIntro(); setProj("mercator"); setMode("major", true); play(); };
  $("#goTour").onclick = () => { closeIntro(); setProj("mercator"); setMode("all", true); goYear(1500); setTimeout(tourShow, 400); };
  addEventListener("resize", () => { if (tourI >= 0) tourShow(); });
  $("#veil").addEventListener("click", () => { if (tourI >= 0) tourEnd(); });
  $("#goFree").onclick = () => { closeIntro(); foldTr(); setMode("all", true); goYear(1500); };
  addEventListener("keydown", (ev) => { if (ev.target.tagName === "INPUT" || ev.target.tagName === "SELECT") return; if (tourI >= 0) { if (ev.key === "Escape") tourEnd(); return; } if ($("#hm").classList.contains("open")) { if (ev.key === "Escape") hmClose(); return; } if ($("#intro").classList.contains("on")) return; if (ev.key === " ") { ev.preventDefault(); if (S.playing) { pause(); A.run = false; } else play(); } else if (ev.key === "ArrowRight") step(1); else if (ev.key === "ArrowLeft") step(-1); else if (ev.key === "+" || ev.key === "=") speedBy(1); else if (ev.key === "-" || ev.key === "_") speedBy(-1); else if (ev.key === "Escape") closeDet(); });
  addEventListener("resize", () => { if (A.ev && !A.done && !S.free) frameOn(A.ev.pts.map((w) => [w.lng, w.lat]), 400); });
  if (!wide()) { $("#key").classList.add("min"); $("#toggleKey").textContent = "+"; }
  $("#intro").classList.add("on"); $("#veil").classList.add("on");
  window.wi = { fitOf, camLeg, focusOn, pad, tlFit, SEC, CTNAME, CTSHARE, REC, BT, MVNAME, MVYEAR, SNAMES, HM, hmOpen, hmClose, hmDraw, tourShow, tourEnd, TOUR, evCard, SC, CT, ctAt, ctCard, cityPopup, cities, map, mvWhy, mvCat, evIcon, catFig, lx, growSpan, grow, GC, openWiki, N, EV, ERAS, ENTS, ST, MV, WARS, OUT, INN, S, A, H, pace, pace0, movePopup, openNode, openConn, openThread, ask, play, pause, step, goYear, setMode, mentions, bfs, tree, startEvent, setYear, seekAll };
  setTimeout(() => wholeWorld(25), 150);
}
})();
