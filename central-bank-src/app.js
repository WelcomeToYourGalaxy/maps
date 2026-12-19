(function () {
"use strict";
if (typeof navigator !== "undefined" && navigator.userAgent === "node") return;
const $ = (s) => document.querySelector(s);
const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const fmt = (n, d) => n == null ? "" : Number(n).toLocaleString("en-US", { maximumFractionDigits: d == null ? 2 : d, minimumFractionDigits: 0 });
const P = D.P, U = D.U, CUR = D.CUR;
const ISOS = Object.keys(P).sort((a, b) => P[a].n.localeCompare(P[b].n));

/* ---------- colors ---------- */
// Each basemap has its own palette, drawn from that basemap's colors and theme but kept clear of them,
// so a colored country never melts into the ground or sea beneath it (round 85, at the owner's request;
// before that every basemap shared one gold palette). For each basemap:
//   UI    the panels: accent, accent-hi, page, the tint used for panel lines (r,g,b), text and muted text
//   RAMPS five steps for the scored layers, low = dark, high = light
//   CATS  four main category colors (owners, money, people, pressure), kept apart from that basemap's ramp
// No ramp starts near the fixed "no figure" grey or the two blank shades, so a blank never reads as a value.
//   Jurassic (satellite): moss to pale sage, lighter and greyer than the forests, against the teal seas.
//   Atlas: mulberry to heather, the violet wash of a hand-colored atlas, against tan land and teal seas.
//   Bioluminescent (night): deep teal to sea-foam, a muted glow, set off the navy sea and blue lights.
//   Hell: ash to bone, against the blood-dark seas, with a crimson accent in the panels.
//   Standard (outlines): indigo to periwinkle, against the charcoal land and slate seas.
const UI = {
  satellite: { accent: "#5f7a5c", hi: "#b3c7a4", bg: "#090b09", tint: "150,178,138", ink: "#e3e6da", mute: "#9aa592" },
  atlas:     { accent: "#7c5675", hi: "#d4b4ca", bg: "#0b090b", tint: "196,150,184", ink: "#ece2e6", mute: "#a8949f" },
  night:     { accent: "#337f84", hi: "#9fd6d0", bg: "#05090b", tint: "110,180,180", ink: "#dfeceb", mute: "#8ea6a6" },
  hell:      { accent: "#93424a", hi: "#e2b3ad", bg: "#0b0607", tint: "200,110,112", ink: "#eee2dc", mute: "#ab9490" },
  outlines:  { accent: "#555c96", hi: "#bcc2e6", bg: "#08090c", tint: "150,158,214", ink: "#e3e4ee", mute: "#9a9cb2" },
};
const RAMPS = {
  satellite: ["#304535", "#4f6b55", "#7a957c", "#adc1a6", "#e0e8d4"],
  atlas:     ["#3b2541", "#5e3d64", "#875d86", "#b18aac", "#dfc8da"],
  night:     ["#12393e", "#1d5a60", "#2f878a", "#62b2ac", "#bfe3da"],
  hell:      ["#4a4039", "#6e6158", "#988a7d", "#c3b5a5", "#ece2d4"],
  outlines:  ["#2d3050", "#474d80", "#6d74ab", "#9ea5d0", "#d6d9ef"],
};
// Four main category colors per basemap, checked against that basemap's ramp so a diamond or line
// stays readable over a colored country. Patterns can have up to eight roles, so four further muted
// colors follow; nothing in a pattern folds into grey.
const CAT_MORE = ["#7f9c84", "#9c7a95", "#5e7b99", "#c2b8a8"];
const CATS = {
  satellite: ["#86a3c6", "#c08478", "#ece4d3", "#a487aa", ...CAT_MORE],
  atlas:     ["#6f8fbd", "#bb6c6c", "#f0e6d2", "#6c958c", ...CAT_MORE],
  night:     ["#9b8fe0", "#d08ba3", "#e4e8f3", "#c8b597", ...CAT_MORE],
  hell:      ["#8ea6cc", "#d0646d", "#e6d3e2", "#a689c2", ...CAT_MORE],
  outlines:  ["#6fa3a0", "#c48a92", "#ece6d6", "#8fae8a", ...CAT_MORE],
};
let CATC = CATS.night;
const OTHER = "#8b8996", NODATA = "#3d3e4a";
// Blank on a case layer means no record was found. Whether that blank can be read as "little happened"
// depends on whether anyone is free to report it, so blanks are split by the RSF press-freedom band.
const BLANK_FREE = "#3f505c", BLANK_HARD = "#6a4a4a";
const blankKind = (iso) => { const b = D.PRESS && D.PRESS[iso]; if (!b) return "unrated"; return b >= 4 ? "hard" : "free"; };
const PRESS_SAY = { 4: "difficult", 5: "very serious" };
function pressNote(iso) {
  const b = D.PRESS && D.PRESS[iso];
  if (!b) return "";
  if (b >= 4) return " Reporters Without Borders rates the situation for journalists here as " + PRESS_SAY[b] + " in its 2026 index, so the court reports and press coverage a case would be found in may not exist or may not be publishable.";
  return "";
}
const blankColor = (iso) => ({ free: BLANK_FREE, hard: BLANK_HARD, unrated: NODATA })[blankKind(iso)];
let BASE = "night";
const ramp = () => RAMPS[BASE] || RAMPS.night;
const hex = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
function mix(a, b, t) { const A = hex(a), B = hex(b); return "#" + A.map((x, i) => Math.round(x + (B[i] - x) * t).toString(16).padStart(2, "0")).join(""); }
function seqColor(t) { const r = ramp(); t = Math.max(0, Math.min(1, t)); const x = t * (r.length - 1), i = Math.min(r.length - 2, Math.floor(x)); return mix(r[i], r[i + 1], x - i); }

/* ---------- reading values ---------- */
const uni = (p) => p.u ? U[p.u] : null;
const atYear = (s, y) => (s && y >= s[0] && y < s[0] + s.length - 1) ? s[y - s[0] + 1] : null;
function own(p, k) { if (p[k] != null) return { o: p[k], via: null }; const u = uni(p); if (u && u[k] != null) return { o: u[k], via: p.u }; return null; }
Object.keys(P).forEach((k) => { P[k].iso = k; });
const curOf = (p) => (p.rc && CUR[p.rc]) ? CUR[p.rc] : null;
const CB_NAMES = { ECB: "the European Central Bank", BCEAO: "the BCEAO", BEAC: "the BEAC", ECCB: "the Eastern Caribbean Central Bank" };

// Which way each score runs, so no reader has to guess whether a high number is good news.
const DIR = { all: "worse", comp: "worse", inside: "worse", cbie: "better", cwn: "better", ti: "better", press: "worse", ev: "worse", cc: "worse", cpi: "better", wgi: "better", aml: "worse", fsi: "worse", lv: "worse",
  tiesSel: "count", fx: "reach", res: "reach", pay: "reach", tied: "reach", bs: "reach", bsg: "reach", gold: "reach", swaps: "reach" };
const DIR_SAY = { worse: "Higher is worse", better: "Higher is better", reach: "Higher means more reach abroad, not better or worse", count: "Higher means more ties found, which is not by itself wrongdoing" };
const dirTag = (d, extra) => '<span class="dir dir-' + d + '">' + esc(DIR_SAY[d] + (extra ? ": " + extra : "")) + '</span>';
const DIM6 = ["Governor and board", "Policy and conflicts", "Objectives", "Lending to government", "Financial independence", "Reporting and disclosure"];
const DIM4 = ["Governor", "Objectives", "Policy making", "Lending to government"];
const DIM5 = ["Political", "Economic", "Procedural", "Policy", "Operational"];
const COARSE = { 1: 1, 2: 1, 3: 1, 4: 1, 5: 2, 6: 2, 7: 2, 8: 2, 9: 3, 10: 3, 11: 3, 12: 3, 13: 4, 14: 5, 15: 6 };

// The layers the key offers.
const L = [];
const REL = [["own", "Owns shares or sits in its governance"], ["corrupt", "Paid, bribed, or got money, favors or leaks from it"], ["people", "Shares its people: revolving door, board seats, forum members"], ["inst", "Belongs to the same institutions: BIS, Financial Stability Board"], ["control", "Pressured, fired, prosecuted or froze its money"], ["service", "Other ties: named in a case, prints its money, audits or manages funds"], ["account", "Investigated, charged or tried its officials"]];
const RELC = (r) => ({ own: CATC[0], corrupt: CATC[1], people: CATC[2], inst: CATC[2], control: CATC[3], account: "#a9a7b8" })[r] || OTHER;
const RELDASH = { inst: "dot", account: "dash" };
const RELMEAN = {
  own: "Holds shares in the central bank. Shareholders receive its dividends and, where its law allows, vote at its shareholder meetings or elect directors.",
  corrupt: "Named in a documented corruption case with the bank: money, contracts, favors or confidential decisions passed between it and the bank's officials.",
  people: "People pass between it and the bank, or sit with the bank's officials in it, carrying contacts and loyalties both ways.",
  inst: "The bank is a member: its officials meet there and agree common rules with other central banks, outside any national parliament.",
  control: "Used power over the bank: pressure, firing or prosecution of its leaders, freezing or seizing its money, or a foreign guarantee of its currency.",
  service: "Works for the bank (printing its money, auditing it, managing its funds) or is named in one of its cases.",
  account: "Investigated, charged or tried the bank's officials: a check on the bank, not influence over it." };
const USA_OWN = " At the Federal Reserve, member banks that hold a Reserve Bank's shares elect six of its nine directors (Class A and B); since 2010 the bankers' three Class A directors no longer vote on choosing its president.";

function seq(id, group, label, o) { L.push(Object.assign({ id, group, label, kind: "seq" }, o)); }
function cat(id, group, label, o) { L.push(Object.assign({ id, group, label, kind: "cat" }, o)); }

const latestOr = (p, k, sk, y, pick) => { const r = own(p, k); if (!r) return null; if (S.latest || !sk) return { v: pick(r.o), via: r.via, y: r.o.y }; const s = own(p, sk); const v = s ? atYear(s.o, y) : null; return v == null ? null : { v, via: s.via, y }; };

// The three summary layers. Each measure runs 0 (shielded) to 1 (exposed). Counts are divided by the highest count anywhere.
// "other" event records (appointments, court rulings) are shown in the box but not counted as moves against the bank
const evN = (p) => (p.ev || []).filter((i) => D.EV[i].kind !== "other").length;
const MAXEV = Math.max(1, ...Object.values(P).map(evN));
// Not counted: a case that ended with the official cleared, or with the charge gone and no finding left standing.
// Counted: a case still running, and a case whose outcome no source states -- the charge or finding stands
// until something says otherwise, so an unfindable ending is not treated as a clearing.
const CC_OUT = ["acquitted", "case dismissed", "charge withdrawn", "investigation closed", "conviction annulled (time-barred)"];
// "alleged" = publicly accused in a readable source, with no charge filed, no inquiry reported and no court ruling.
// S.alleged decides whether those count. The tick box in the legend switches it; the default counts them.
// counterparty_only = the finding's subject is another body and this central bank is only the
// counterparty: Palestine's finance ministry failing to disclose a debt it owed the Monetary
// Authority, Samoa's audit of government debt the bank merely paid out. The round-52 test is
// "is the bank, its officials, its subsidiary or its own money the SUBJECT of the finding, or is
// the bank the one doing the finding", and Denmark was refused on exactly this shape -- the bank
// acting as the state's debt manager is not the bank being the subject. Such a record is kept in
// the country's box, because the fact is real and sourced, and is NOT counted, because the row
// claims cases at a country's own central bank. Same treatment as public_move on the career row.
const ccCounts = (i) => !D.CC[i].counterparty_only;
const ccAlleged = (p) => (p.cc || []).filter((i) => ccCounts(i) && D.CC[i].status === "alleged").length;
const ccN = (p) => (p.cc || []).filter((i) => { const st = D.CC[i].status; return ccCounts(i) && !CC_OUT.includes(st) && (S.alleged || st !== "alleged"); }).length;
const ALLEG_N = D.CC.filter((c) => c.status === "alleged" && !c.counterparty_only).length;
const MAXCC_C = {};
const MAXCC = () => { const k = S.alleged ? "y" : "n"; if (MAXCC_C[k] == null) MAXCC_C[k] = Math.max(1, ...Object.values(P).map(ccN)); return MAXCC_C[k]; };
const rdN = (p) => (p.rd || []).filter((i) => !D.RD[i].public_move).length;
const MAXRD = Math.max(1, ...Object.values(P).map(rdN));
const avg = (a) => a.reduce((x, y) => x + y, 0) / a.length;
const via = (r) => r.via ? " (" + CB_NAMES[r.via] + ")" : "";
// OUTSIDE: governments and foreign powers steering the bank
function outsideParts(p) {
  const out = [], r = own(p, "r"), g = own(p, "g"), pr = own(p, "p");
  if (r) out.push(["Law lets the government steer it", 1 - r.o.i, "1 − Romelli index " + fmt(r.o.i, 3) + via(r)]);
  else if (g) out.push(["Law lets the government steer it", 1 - g.o.w, "1 − Garriga index " + fmt(g.o.w, 3)]);
  if (pr && pr.o.q) out.push(["Government pressure, 2010–18", pr.o.n / pr.o.q, pr.o.n + " of " + pr.o.q + " quarters"]);
  if (!out.length) return out;
  const n = evN(p); out.push(["Moves against it, 2019–26", n / MAXEV, n + " (most anywhere: " + MAXEV + ")"]);
  const ext = p.arrk === "guarantee" || p.arrk === "foreign" || p.arrk === "board";
  out.push(["Money issued, backed or fixed from abroad", ext ? 1 : 0, ext ? ({ guarantee: "foreign treasury guarantee", foreign: "uses another country's currency", board: "currency board" })[p.arrk] : "no"]);
  return out;
}
// INSIDE: the people and owners inside the bank, and the cover its secrecy gives them
function insideParts(p) {
  const out = [], t = own(p, "t"), n = ccN(p), m = rdN(p);
  // With allegations switched off, a bank whose only cases are allegations stays scored (at nothing for cases) rather than dropping off the layer.
  if (!t && !n && !m && !p.own && !(!S.alleged && ccAlleged(p))) return out;
  const al = ccAlleged(p);
  out.push(["Corruption cases inside the bank since 1990", n / MAXCC(), n + " (most anywhere: " + MAXCC() + ")" + (!S.alleged && al ? ", " + al + " unproven allegation" + (al > 1 ? "s" : "") + " left out" : "")]);
  out.push(["Officials moving to or from private finance", m / MAXRD, m + " documented (most anywhere: " + MAXRD + ")"]);
  out.push(["Private shareholders inside its governance", p.own ? 1 : 0, p.own ? "yes" : "none found"]);
  if (t) out.push(["Bank keeps the public uninformed", 1 - t.o.ti / 15, "1 − transparency " + fmt(t.o.ti, 1) + "/15" + via(t)]);
  return out;
}
// AROUND: the corruption and secrecy of the country and banking system it sits in
function aroundParts(p) {
  const out = [], cv = [];
  if (p.cpi) cv.push(p.cpi.v); if (p.wgi) cv.push(p.wgi.v);
  if (cv.length) out.push(["Corruption in the country", 1 - avg(cv) / 100, [p.cpi ? "CPI " + fmt(p.cpi.v, 0) : "", p.wgi ? "World Bank " + fmt(p.wgi.v, 0) : ""].filter(Boolean).join(", ") + " (of 100)"]);
  if (p.aml) out.push(["Money-laundering risk in its banks", p.aml.v / 10, "Basel AML " + fmt(p.aml.v, 2) + "/10"]);
  if (p.fsi) out.push(["Country's laws hide who owns money", p.fsi.score / 100, "secrecy score " + fmt(p.fsi.score, 1) + "/100"]);
  return out;
}
const sc = (ps) => ps.length ? { v: 100 * avg(ps.map((x) => x[1])), n: ps.length } : null;
function parts(p) { return outsideParts(p); }
function compScore(p) { return sc(outsideParts(p)); }
function inScore(p) { return sc(insideParts(p)); }
function groups(p) { return [["Outside influence", outsideParts(p)], ["Inside influence", insideParts(p)], ["Corruption and secrecy around it", aroundParts(p)]].filter((x) => x[1].length); }
function allScore(p) { const G = groups(p); if (G.length < 2) return null; return { v: 100 * avg(G.map((x) => avg(x[1].map((y) => y[1])))), n: G.length }; }
seq("none", "Plain", "No country colors", { dom: [0, 1], f: (v) => "", get: () => null, desc: "Countries are left uncolored so the basemap and the lines show clearly. Click any country for its box.", src: "" });
seq("all", "The big picture", "Ulterior influence, all around (everything combined)", {
  alleg: true, dom: "max", f: (v) => fmt(v, 0) + " of 100", get: (p) => allScore(p),
  desc: "How exposed each central bank is to influence serving someone other than the public: the average of the outside-influence and inside-influence scores below and a third for the corruption and secrecy around the bank (corruption in the country, money-laundering risk in its banks, and laws that hide who owns money). Scored where at least two of the three have data. Light means more exposed.",
  src: "All sources on this map; see About and sources." });
seq("comp", "The big picture", "Outside influence (governments and foreign powers)", {
  dom: "max", f: (v) => fmt(v, 0) + " of 100", get: (p) => compScore(p),
  desc: "How far governments and foreign powers can steer the bank: what its law allows the government, reported government pressure 2010–18, documented moves against it 2019–26 (firings, prosecutions, frozen reserves), and money issued, backed or fixed from abroad. Averaged, 0 to 100. Scored where the law or pressure studies cover the bank. Light means more exposed.",
  src: "Romelli; Garriga; Binder; documented events; currency arrangements (see About and sources)." });
seq("inside", "The big picture", "Inside influence (its own officials and owners)", {
  alleg: true, dom: "max", f: (v) => fmt(v, 0) + " of 100", get: (p) => inScore(p),
  desc: "How far people inside the bank have used it, or could use it, for others' ends: documented corruption cases inside the bank since 1990, officials moving between the bank and private finance, private shareholders sitting inside its governance, and how little it tells the public. Averaged, 0 to 100. Scored where the transparency study covers the bank or any case, move or private owner is documented. No documented case means none was found, not that none happened. The tick box below drops cases that are allegations alone from the count. Light means more exposed.",
  src: "Documented cases and moves; ownership records; Dincer, Eichengreen and Geraats (see About and sources)." });
seq("cbie", "Independence written into law", "Overall independence, 42 rules (Romelli)", {
  years: [1970, 2023], dom: [0, 1], f: (v) => fmt(v, 3), get: (p, y) => latestOr(p, "r", "rs", y, (o) => o.i),
  desc: "How far the central bank's own law shields it from the government, from 0 (no shield) to 1 (full). Averages six parts made of 42 rules: who appoints and can fire the governor and board, who sets policy, the price-stability goal, limits on lending to the government, control of its own money and budget, and duties to report.",
  src: "Romelli, CBIE index, 155 places, laws to 2023 (cbidata.org, 2025 release)." });
DIM6.forEach((nm, i) => seq("cbie" + i, "Independence written into law", "  " + nm + " (Romelli)", {
  dom: [0, 1], f: (v) => fmt(v, 3), get: (p) => { const r = own(p, "r"); return r ? { v: r.o.d[i], via: r.via, y: r.o.y } : null; },
  desc: "One of the six parts of Romelli's index, 0 to 1. Open a country to see every rule in this part.", src: "Romelli, CBIE index, laws to 2023." }));
seq("cwn", "Independence written into law", "Overall independence, Cukierman method (Garriga)", {
  years: [1970, 2023], dom: [0, 1], f: (v) => fmt(v, 3), get: (p, y) => latestOr(p, "g", "gs", y, (o) => o.w),
  desc: "The older, widely used Cukierman–Webb–Neyapti measure, coded for 192 places: the governor's appointment, term and dismissal; the bank's objectives; who makes policy; and limits on lending to the government. 0 to 1, weighted. This is the measure used in most maps like the one it replaces.",
  src: "Garriga, CBI dataset version 3 (2025), 1970–2023." });
DIM4.forEach((nm, i) => seq("cwn" + i, "Independence written into law", "  " + nm + " (Garriga)", {
  dom: [0, 1], f: (v) => fmt(v, 3), get: (p) => { const r = own(p, "g"); return r ? { v: r.o.d[i], via: r.via, y: r.o.y } : null; },
  desc: "One of the four parts of Garriga's coding, 0 to 1.", src: "Garriga (2025), latest year 2023." }));
seq("ti", "What it tells the public", "Transparency, 0–15 (Dincer, Eichengreen and Geraats)", {
  years: [1998, 2019], dom: [0, 15], f: (v) => fmt(v, 1), get: (p, y) => latestOr(p, "t", "ts", y, (o) => o.ti),
  desc: "Fifteen points for publishing its goals, its data and forecasts, how decisions are made (minutes and votes), explanations of decisions, and how well past policy worked. Places in the euro area and the three other currency unions carry their union bank's score.",
  src: "Dincer, Eichengreen and Geraats (2022), 112 central banks, 1998–2019." });
DIM5.forEach((nm, i) => seq("ti" + i, "What it tells the public", "  " + nm + " openness (0–3)", {
  dom: [0, 3], f: (v) => fmt(v, 1), get: (p) => { const r = own(p, "t"); return r ? { v: r.o.d[i], via: r.via, y: r.o.y } : null; },
  desc: "One of the five parts of the transparency index, 0 to 3.", src: "Dincer, Eichengreen and Geraats (2022), 2019." }));
seq("press", "Pressure in practice", "Quarters with reported government pressure, 2010–2018 (Binder)", {
  dom: "max", f: (v) => fmt(v, 0) + "%", get: (p) => { const r = own(p, "p"); return r && r.o.q ? { v: 100 * r.o.n / r.o.q, via: r.via } : null; },
  desc: "Share of quarters in which the Economist Intelligence Unit's country reports describe the government pressuring the central bank, almost always to cut rates or lend more. Light means more pressure.",
  src: "Binder, Political Pressure on Central Banks, 118 central banks, 2010–2018." });
seq("ev", "Pressure in practice", "Documented moves against the bank, 2019–2026", {
  blank: true, dom: "max", f: (v) => fmt(v, 0), get: (p) => { const n = evN(p); return n ? { v: n } : null; },
  desc: "Firings, forced resignations, attempted dismissals, laws cutting independence, prosecutions, frozen reserves and open pressure campaigns, each with its source. Appointments and court rulings appear in the country box but are not counted.",
  src: "Compiled for this map from central bank, court, government and news-agency reports." });
seq("cc", "Corruption inside and around the bank", "Documented corruption cases at the central bank, since 1990", {
  blank: true, alleg: true, dom: "max", f: (v) => fmt(v, 0), get: (p) => { const n = ccN(p); return n ? { v: n } : null; },
  desc: "Embezzlement, budget or election financing, leaked decisions, payments through foundations, sham contracts, officials trading on their own policies, bribery (including banknote-printing contracts), cheap foreign currency for insiders, hidden losses or rigged rescues, thefts tied to insiders, and money laundering, each with its source. Acquittals, dismissed cases, withdrawn charges and closed investigations are listed in the box but not counted. Unproven allegations are counted unless the tick box below is cleared. Euro-area countries include ECB cases.",
  src: "Compiled for this map from courts, prosecutors, official inquiries and news reports (links in each box)." });
seq("cpi", "Corruption inside and around the bank", "Corruption in the country (Transparency International, 0–100)", {
  years: [2012, 2025], dom: [0, 100], f: (v) => fmt(v, 0), get: (p, y) => { if (!p.cpi) return null; if (S.latest) return { v: p.cpi.v, y: 2025 }; const v = atYear(p.cpi.s, y); return v == null ? null : { v, y }; },
  desc: "How corrupt the public sector is seen to be by experts and business people, 0 (very corrupt) to 100 (very clean). Dark means more corrupt.",
  src: "Transparency International, Corruption Perceptions Index 2025 (and 2012–2024)." });
seq("wgi", "Corruption inside and around the bank", "Control of corruption (World Bank, 0–100)", {
  dom: [0, 100], f: (v) => fmt(v, 0), get: (p) => p.wgi ? { v: p.wgi.v, y: p.wgi.y } : null,
  desc: "How far public power is used for private gain, including capture of the state by elites and private interests, 0 (worst) to 100 (best). Dark means more corrupt.",
  src: "World Bank, Worldwide Governance Indicators, 2025." });
seq("aml", "Corruption inside and around the bank", "Money-laundering risk (Basel AML Index, 0–10)", {
  dom: "max", f: (v) => fmt(v, 2), get: (p) => p.aml ? { v: p.aml.v } : null,
  desc: "Risk that the country's banks and financial system are used to launder money or finance terrorism: weak anti-laundering rules, financial secrecy, corruption, weak courts. The central bank or its sister supervisor oversees these banks. Light means more risk.",
  src: "Basel Institute on Governance, Basel AML Index 2025 (public edition, 177 places)." });
seq("fsi", "Corruption inside and around the bank", "Financial secrecy (Tax Justice Network, 0–100)", {
  dom: "max", f: (v) => fmt(v, 1), get: (p) => p.fsi ? { v: p.fsi.score } : null,
  desc: "How far the country's laws let people hide who owns money, companies and property from tax authorities and courts. Light means more secrecy. The box also gives the country's share of the world's secrecy, which weighs in the size of its offshore finance.",
  src: "Tax Justice Network, Financial Secrecy Index 2025 (141 places)." });
seq("lv", "Corruption inside and around the bank", "Public cost of bank rescues since 1970 (% of GDP)", {
  log: true, f: (v) => fmt(v, 1) + "%", get: (p) => { const c = (p.crises || []).filter((x) => x.fis != null); if (!c.length) return (p.crises || []).length ? { v: null } : null; return { v: c.reduce((a, x) => a + x.fis, 0) }; },
  desc: "Money the government spent rescuing and restructuring banks in each systemic banking crisis since 1970, added up, as a share of one year's output. A rescue is not wrongdoing by itself; documented abuse of rescues is counted in the cases layer. The box lists each crisis and how much the central bank lent to banks.",
  src: "Laeven and Valencia, Systemic Banking Crises Database 1970–2025 (IMF Working Paper 26/94, May 2026)." });
function swLive(s) { return s.status !== "expired" && s.status !== "unknown" && s.counterparty_iso3 !== "MULTI"; }
const REL_DESC = { own: "How many outside holders own shares in the central bank. Shareholders can vote on its board or receive its dividends; the box names each and says what their stake allows.",
    corrupt: "How many outside parties paid or bribed the bank's officials, or received money, contracts, favors or leaked decisions from them, in documented cases.",
    people: "How many individual ties: officials who came from or left for private finance (the revolving door), board seats, and members of private forums such as the Group of Thirty who sit with the bank's officials.",
    inst: "How many institutions the bank belongs to alongside other central banks and finance ministries: the Bank for International Settlements (owned by 63 central banks) and the Financial Stability Board.",
    control: "How many outside powers pressured, fired or prosecuted the bank's leaders (courts and prosecutors are counted separately), froze or seized its reserves, or guarantee its currency under a foreign agreement.",
    service: "How many firms print its banknotes, audit it or manage its money, plus other parties named in its cases.",
    account: "How many courts, prosecutors, inspectors and inquiries investigated, charged or tried its officials. This measures accountability, not outside control." };
seq("tiesSel", "Who owns, pays and pressures central banks", "Number of ties of the kinds ticked at right", {
  log: true, f: (v) => fmt(v, 0) + (v === 1 ? " tie" : " ties"), get: (p) => { const n = linksOfCountry(p.iso).filter(linkOK).length; return n ? { v: n } : null; },
  desc: "Each country is shaded by how many documented ties its central bank has to outside parties of the kinds ticked in the box at right (euro-area members include the ECB's). Light means more ties; dark grey means none of those kinds were found.",
  src: "Cases, ownership records, memberships, contracts and reports linked in each box." });
// A pattern colors each country by its role in it. A country can hold more than one role (`also`);
// it is then striped in every color it holds, so no role is hidden behind another.
function patLayer(pt, id, group, sus) {
  const roles = [...new Set((pt.countries || []).flatMap((c) => [c.role, ...(c.also || [])]))].slice(0, 8);
  const RC = {}; (pt.countries || []).forEach((c) => { RC[c.iso3] = c; });
  L.push({ id, group, label: pt.title, kind: "cat", pat: pt, sus,
    classes: roles.map((r) => [r, r]), other: "Other role", get: (p) => { const c = RC[p.iso] || (p.u && RC[p.u === "ECB" ? "EMU" : p.u]); if (!c) return null; const also = (c.also || []).filter((r) => roles.includes(r)); return roles.includes(c.role) ? { v: c.role, also, note: c.note } : { v: null, other: true, note: c.note }; },
    desc: pt.summary, src: "" });
}
(D.PAT || []).forEach((pt) => patLayer(pt, "pat_" + pt.id, "Patterns behind the scenes", false));
(D.SUS || []).forEach((pt) => patLayer(pt, "sus_" + pt.id, "Suspected patterns", true));
const rolesOf = (r) => r && r.v != null ? [r.v, ...(r.also || [])] : [];
cat("own", "Who owns, pays and pressures central banks", "Who owns the central bank (type of owners)", {
  classes: [["listed", "Private shareholders, shares traded on an exchange"], ["private", "Private shareholders, shares not traded"], ["mixed", "Shareholders other than the state named, terms in the box"]],
  other: "No private shareholders found", get: (p) => p.own ? { v: p.own.k } : { v: null, other: true },
  desc: "Shown while only 'Who owns it' is ticked at right. Most central banks belong wholly to the state; these are the ones whose statutes or reports name other owners. Each outside shareholder is drawn as a diamond at its head office.",
  src: "Each bank's statute, annual report or exchange listing (links in its box)." });
cat("arr", "Ownership and outside control", "Whose money it is", {
  classes: [["union", "Shares a central bank with other countries"], ["guarantee", "Currency backed by a foreign treasury"], ["foreign", "Uses another country's currency"], ["board", "Currency board"]],
  other: "Own currency and own central bank", get: (p) => p.arrk ? { v: p.arrk } : { v: null, other: true },
  desc: "Where a country's money is issued or backed from outside, or tied by law to a foreign currency.",
  src: "Union and central bank statutes, finance ministries; regime from Ilzetzki, Reinhart and Rogoff (December 2025)." });
cat("reg", "Ownership and outside control", "Exchange-rate regime, December 2025", {
  classes: [[1, "Peg, currency board or no own currency"], [2, "Crawling peg or narrow band"], [3, "Wider band or managed float"], [4, "Free float"]],
  other: "Freely falling, or dual market", get: (p) => p.f == null ? null : (COARSE[p.f] <= 4 ? { v: COARSE[p.f] } : { v: null, other: true }),
  desc: "How the currency actually behaves against its anchor, judged from market rates (including parallel markets), not from what the government declares.",
  src: "Ilzetzki, Reinhart and Rogoff, monthly classification to December 2025 (October 2026 release)." });
cat("anc", "Reach beyond its borders", "Which currency each country follows", {
  classes: [["USD", "US dollar (Federal Reserve)"], ["EUR", "Euro (European Central Bank)"], ["one", "Another single currency"], ["two", "Two currencies or a basket"]],
  other: "No anchor found, or its own", get: (p) => { const a = p.a; if (!a) return null; if (a === "USD" || a === "EUR") return { v: a }; if (/^(AUD|ZAR|INR|CNY|SGD|CHF|NOK|MEX)$/.test(a)) return { v: "one" }; if (a.includes("-") || a.includes("+") || a === "SDR") return { v: "two" }; return { v: null, other: true }; },
  desc: "The anchor or reference currency each country's exchange rate is measured against, December 2025. Turn on the anchor lines to see the ties; dashed lines are countries that float against their reference.",
  src: "Ilzetzki, Reinhart and Rogoff, anchor currency, December 2025 (October 2026 release)." });
const curv = (k) => (p) => { const c = curOf(p); if (!c || c[k] == null) return null; return { v: c[k], via: c.iss !== p.iso ? c.code : null }; };
seq("fx", "Reach beyond its borders", "Share of world currency trading, April 2025", {
  log: true, f: (v) => fmt(v, 2) + "%", get: curv("fx"),
  desc: "Share of the $9.5 trillion traded each day on foreign exchange markets that involves this currency. Each trade has two sides, so shares add to 200%. Countries using another country's currency carry that currency's share.",
  src: "BIS Triennial Central Bank Survey, April 2025, net-net basis." });
seq("res", "Reach beyond its borders", "Share of governments' foreign reserves, mid-2026", {
  log: true, f: (v) => fmt(v, 2) + "%", get: curv("res"),
  desc: "Share of the world's official foreign-exchange reserves (allocated) held in this currency. The IMF names eight currencies; the rest are pooled as 'other'.",
  src: "IMF COFER, 2026 Q2." });
seq("pay", "Reach beyond its borders", "Share of international payments, June 2026", {
  log: true, f: (v) => fmt(v, 2) + "%", get: curv("pay"),
  desc: "Share by value of payments sent over the Swift network, euro-area payments included. Swift publishes the top 20 currencies.",
  src: "Swift Global Currency Tracker, June 2026 data." });
seq("tied", "Reach beyond its borders", "Countries tied to its currency, December 2025", {
  log: true, f: (v) => fmt(v, 0), get: (p) => { const c = curOf(p); if (!c || !c.tied) return null; const iss = c.iss; if (iss === p.iso || iss === p.u || (p.u && iss === p.u)) return { v: c.tied, via: iss === p.u ? null : null }; return null; },
  desc: "For each currency's issuing country: how many other countries use that currency as their own money, or peg their currency to it or hold it within a band of it, judged from market rates. Their central banks must follow its issuer's interest-rate decisions.",
  src: "Ilzetzki, Reinhart and Rogoff, December 2025; ISO 4217 currency lists." });
seq("bs", "Reach beyond its borders", "Size of the central bank (total assets, US$ billions)", {
  log: true, f: (v) => "$" + fmt(v, 1) + " bn", get: (p) => { const r = own(p, "bs"); return r && r.o.usd != null ? { v: r.o.usd, via: r.via } : null; },
  desc: "Everything the central bank owns, at the end of 2025. For euro-area members this is the national central bank's own balance sheet within the Eurosystem.",
  src: "BIS, central bank total assets (break-adjusted), 2025." });
seq("bsg", "Reach beyond its borders", "Size of the central bank (assets as % of GDP)", {
  log: true, f: (v) => fmt(v, 1) + "%", get: (p) => { const r = own(p, "bs"); return r && r.o.gdp != null ? { v: r.o.gdp, via: r.via } : null; },
  desc: "Total assets compared with the yearly output of the economy.", src: "BIS, central bank total assets, 2025." });
seq("gold", "Reach beyond its borders", "Gold held (tonnes)", {
  log: true, f: (v) => fmt(v, 1) + " t", get: (p) => p.gold ? { v: p.gold.t } : null,
  desc: "Official gold holdings, mostly kept by the central bank.", src: "" });
seq("swaps", "Reach beyond its borders", "Swap lines with other central banks", {
  log: true, f: (v) => fmt(v, 0), get: (p) => { const n = (p.sw || []).filter((i) => swLive(D.SW[i])).length; return n ? { v: n } : null; },
  desc: "Agreements to lend each other currency on demand. Count of lines in force (or of unclear status) that this country's central bank, or its union bank, is part of; lapsed lines are listed in the box but not counted. Turn on swap lines to see them drawn.",
  src: "Central bank announcements and reports (links in each box)." });

/* ---------- state ---------- */
const S = { netMin: 1, netCb: "", sideOpen: { "Who owns, pays and pressures central banks": true }, mainLayer: "all", hov: null, names: true, net: true, netRel: new Set(REL.map((r) => r[0])), netDraw: true, netFill: false, fillOn: true, keyOpen: false, preDraw: true, preFill: false, ent: null, layer: "all", year: 2023, latest: true, alleged: true, sel: null, swaps: false, anchors: false, q: "" };
const layer = () => L.find((l) => l.id === S.layer);
function val(p) { const l = layer(); return l.get(p, S.year); }
// Values and ranges are cached per layer, year and "latest" setting; nothing else changes them.
const CACHE_V = new Map(), CACHE_D = new Map();
L.forEach((l) => { const g = l.get; l.get = (p, y) => { const key = l.id + "|" + (S.latest ? "L" : y) + "|" + (S.alleged ? "A" : "a") + "|" + (p && p.iso); if (CACHE_V.has(key)) return CACHE_V.get(key); const r = g(p, y); CACHE_V.set(key, r); return r; }; });
function dom(l) { const key = l.id + "|" + (S.latest ? "L" : S.year) + "|" + (S.alleged ? "A" : "a"); if (!CACHE_D.has(key)) CACHE_D.set(key, dom0(l)); return CACHE_D.get(key); }
function dom0(l) {
  if (l.dom && l.dom !== "max") return l.dom;
  if (l.dom === "max") { const vs = ISOS.map((k) => { const r = l.get(P[k], S.year); return r ? r.v : null; }).filter((v) => v != null); return [0, Math.max(1, ...vs)]; }
  const vs = ISOS.map((k) => { const r = l.get(P[k], S.year); return r && r.v > 0 ? r.v : null; }).filter((v) => v != null);
  return vs.length ? [Math.min(...vs), Math.max(...vs)] : [0, 1];
}
function colorOf(l, r, d, iso) {
  if (!r) return (l.blank && iso) ? blankColor(iso) : NODATA;
  if (l.kind === "cat") { if (r.v == null) return OTHER; const i = l.classes.findIndex((c) => c[0] === r.v); return i < 0 ? OTHER : CATC[i]; }
  if (r.v == null) return (l.blank && iso) ? blankColor(iso) : NODATA;
  let t;
  if (l.log) { const a = Math.log10(Math.max(d[0], 1e-6)), b = Math.log10(d[1]); t = b > a ? (Math.log10(Math.max(r.v, d[0])) - a) / (b - a) : 1; }
  else t = (r.v - d[0]) / ((d[1] - d[0]) || 1);
  return seqColor(t);
}

/* ---------- map ---------- */
function freeBox() {
  const el = map ? map.getContainer() : $("#map"), W = el.clientWidth || 1200, H = el.clientHeight || 800;
  let Lf = 0, R = 0; try { Lf = panelRight(); R = rightBox(); } catch (e) {}
  if (W - Lf - R < 240) { Lf = 0; R = 0; }
  return { W, H, L: Lf, R, fw: W - Lf - R };
}
function startZoom() {
  let fb; try { fb = freeBox(); } catch (e) { const el = $("#map"); fb = { fw: (el.clientWidth || 1200) - 720, H: el.clientHeight || 800 }; }
  return Math.max(0.2, Math.log2(0.86 * Math.max(220, Math.min(fb.H - 40, fb.fw - 20)) * Math.PI / 512));
}
let proj = "globe", ready = false;
function freeFlat() {
  try {
    if (proj === "mercator") map.setTransformConstrain((ll, z) => ({ center: new maplibregl.LngLat(Math.max(-360, Math.min(360, ll.lng)), Math.max(-84, Math.min(84, ll.lat))), zoom: Math.max(0, z) }));
    else map.setTransformConstrain(null);
  } catch (e) {}
}
const BM = CulpritsBasemaps.create("map", { initial: "satellite", projection: "globe", plate: window.PLATE_IMG, center: [12, 25], zoom: startZoom(),
  onApply: (k) => { BASE = k; CATC = CATS[k] || CATS.night; REPAINT(); if (!S.names) setTimeout(hideNames, 0); const u = UI[k] || UI.night, rs = document.documentElement.style; rs.setProperty("--accent", u.accent); rs.setProperty("--accent-hi", u.hi); rs.setProperty("--bg", u.bg); rs.setProperty("--tint", u.tint); rs.setProperty("--ink", u.ink); rs.setProperty("--mute", u.mute); if (ready) { order(); update(); } },
  onReady: () => init() });
const map = window.cbMap = BM.maplibre;
// zoom buttons sit in the top-right row, beside Whole world and About and sources
map.once("idle", () => { const a = map.getContainer().querySelector(".maplibregl-ctrl-attrib"); if (a) { a.classList.remove("maplibregl-compact-show"); a.removeAttribute("open"); } });
function panelRight() { try { const r = $("#key").getBoundingClientRect(), w = map.getContainer().clientWidth; if (r.width && r.right < w * 0.6) return r.right + 10; } catch (e) {} return 0; }
function rightBox() { try { const r = $("#rcol").getBoundingClientRect(), w = map.getContainer().clientWidth; if (r.width && r.left > w * 0.5) return w - r.left + 10; } catch (e) {} return 0; }
// Place names: every basemap label layer (symbols and the raster of names), not this map's own layers.
function hideNames() {
  const st = map.getStyle(); if (!st) return; const mine = new Set(IDS);
  st.layers.forEach((l) => { if (!mine.has(l.id) && (l.type === "symbol" || l.id === "labels")) map.setLayoutProperty(l.id, "visibility", "none"); });
}
function homePadding() { const fb = freeBox(); return { left: fb.L, right: fb.R, top: 0, bottom: 0 }; }
function recenter() { map.easeTo({ padding: homePadding(), bearing: 0, pitch: 0, duration: 600 }); }
function wholeWorld() {
  const fb = freeBox(), padding = { left: fb.L, right: fb.R, top: 0, bottom: 0 };
  if (proj === "globe") map.flyTo({ center: [12, 25], zoom: startZoom(), padding, duration: 1200 });
  else { const z = Math.max(0, Math.log2(Math.min(fb.fw - 20, (fb.H - 40) * 1.55) / 512)); map.flyTo({ center: [10, 22], zoom: z, padding, duration: 1200 }); }
}
(function onceTerrain() {
  const gl = map.painter && map.painter.context && map.painter.context.gl; if (!gl) return;
  const bound = new Map(), last = new WeakMap(); let unit = 0;
  const at = gl.activeTexture.bind(gl), bt = gl.bindTexture.bind(gl), ts = gl.texSubImage2D.bind(gl);
  gl.activeTexture = (u) => { unit = u; at(u); };
  gl.bindTexture = (a, x) => { bound.set(unit, x); bt(a, x); };
  gl.texSubImage2D = (...a) => {
    if (a.length === 9 && a[4] === a[5] && (a[4] - 2) % 256 === 0 && a[8] && a[8].buffer) { const x = bound.get(unit); if (x) { if (last.get(x) === a[8].buffer) return; last.set(x, a[8].buffer); } }
    ts(...a);
  };
})();
const IDS = [];
function order() { const st = map.getStyle(); if (!st) return; const mine = new Set(IDS); const first = st.layers.find((l) => !mine.has(l.id) && (l.type === "symbol" || l.id === "labels")); IDS.forEach((id) => { if (map.getLayer(id)) map.moveLayer(id, first ? first.id : undefined); }); }

const tt = $("#ttip");
function tip(html, x, y) { if (!html) { tt.style.display = "none"; return; } tt.innerHTML = html; tt.style.display = "block"; const r = tt.getBoundingClientRect(); let Lx = x + 14, T = y + 12; if (Lx + r.width > innerWidth - 6) Lx = x - r.width - 12; if (T + r.height > innerHeight - 6) T = y - r.height - 10; tt.style.left = Lx + "px"; tt.style.top = T + "px"; }

// Country shapes: the Culprits map's boundaries file, as on the other maps. Kosovo, Somaliland and Northern Cyprus carry no code there and are matched by name.
const BOUND_URL = "https://welcometoyourgalaxy.github.io/culprits/data/boundaries.geojson";
const BYNAME = { "Kosovo": "XKX", "Somaliland": "SOL", "Northern Cyprus": "CYN" };
let SHAPED = new Set(); const GEOBY = new Map();
// Straight lines in longitude and latitude, never crossing the 180° edge; densified so the globe draws them as paths, not chords.
function straight(a, b, n) { n = n || 24; const o = []; for (let i = 0; i <= n; i++) { const t = i / n; o.push([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]); } return o; }
function gc(a, b, n) { return straight(a, b, n); }
function gcOld(a, b, n) {   // points along the great circle from a to b (no longer used)
  const r = Math.PI / 180, [l1, p1] = [a[0] * r, a[1] * r], [l2, p2] = [b[0] * r, b[1] * r];
  const v1 = [Math.cos(p1) * Math.cos(l1), Math.cos(p1) * Math.sin(l1), Math.sin(p1)], v2 = [Math.cos(p2) * Math.cos(l2), Math.cos(p2) * Math.sin(l2), Math.sin(p2)];
  const d = Math.acos(Math.max(-1, Math.min(1, v1[0] * v2[0] + v1[1] * v2[1] + v1[2] * v2[2])));
  if (d < 1e-6) return [a, b];
  const out = []; let prev = null;
  for (let i = 0; i <= n; i++) {
    const t = i / n, A = Math.sin((1 - t) * d) / Math.sin(d), B = Math.sin(t * d) / Math.sin(d);
    const x = A * v1[0] + B * v2[0], y = A * v1[1] + B * v2[1], z = A * v1[2] + B * v2[2];
    let lng = Math.atan2(y, x) / r; const lat = Math.atan2(z, Math.hypot(x, y)) / r;
    if (prev != null) { while (lng - prev > 180) lng -= 360; while (lng - prev < -180) lng += 360; }
    prev = lng; out.push([lng, lat]);
  }
  return out;
}
function addLayers(geo) {
  geo.features.forEach((f) => { const p = f.properties; if (!p.iso3 || p.iso3 === "-99") p.iso3 = BYNAME[p.name] || ""; });
  (D.XSHAPE || []).forEach((f) => geo.features.push(f));
  SHAPED = new Set(geo.features.map((f) => f.properties.iso3).filter(Boolean));
  geo.features.forEach((f) => { const k = f.properties.iso3; if (!k) return; if (!GEOBY.has(k)) GEOBY.set(k, []); GEOBY.get(k).push(f); });
  map.addSource("ctry", { type: "geojson", data: geo });
  map.addLayer({ id: "c-fill", type: "fill", source: "ctry", filter: ["!=", ["get", "iso3"], ""], paint: { "fill-color": NODATA, "fill-opacity": ["interpolate", ["linear"], ["zoom"], 0, 0.82, 5, 0.7, 8, 0.45] } });
  stripeImg([]);
  map.addLayer({ id: "c-stripe", type: "fill", source: "ctry", filter: ["in", ["get", "iso3"], ["literal", []]], paint: { "fill-pattern": "st-blank", "fill-opacity": ["interpolate", ["linear"], ["zoom"], 0, 0.9, 5, 0.75, 8, 0.5] } });
  map.addLayer({ id: "c-line", type: "line", source: "ctry", paint: { "line-color": "#0a0a0a", "line-width": 0.5, "line-opacity": 0.8 } });
  map.addLayer({ id: "c-grp", type: "line", source: "ctry", filter: ["in", ["get", "iso3"], ["literal", []]], paint: { "line-color": "#f0ece4", "line-width": 0.8, "line-opacity": 0.55, "line-dasharray": [2, 2] } });
  map.addSource("hov-ctry", { type: "geojson", data: { type: "FeatureCollection", features: [] }, maxzoom: 6, tolerance: 1, buffer: 8 });
  map.addLayer({ id: "c-hovto", type: "line", source: "hov-ctry", paint: { "line-color": "#f0ece4", "line-width": 1.3, "line-opacity": 0.85 } });
  map.addLayer({ id: "c-sel", type: "line", source: "ctry", filter: ["in", ["get", "iso3"], ["literal", []]], paint: { "line-color": "#f0ece4", "line-width": 1.6, "line-opacity": 0.95 } });
  // places too small for the shapes file get a dot
  const dots = ISOS.filter((k) => !SHAPED.has(k) && P[k].pt).map((k) => ({ type: "Feature", properties: { iso3: k }, geometry: { type: "Point", coordinates: P[k].pt } }));
  map.addSource("dots", { type: "geojson", data: { type: "FeatureCollection", features: dots } });
  map.addLayer({ id: "c-dots", type: "circle", source: "dots", paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 4.5, 6, 7.5], "circle-color": NODATA, "circle-stroke-color": "#0a0a0a", "circle-stroke-width": 0.8, "circle-pitch-alignment": "map" } });
  map.addSource("links", { type: "geojson", data: { type: "FeatureCollection", features: [] } });
  map.addLayer({ id: "l-solid", type: "line", source: "links", filter: ["!", ["get", "dash"]], layout: { "line-cap": "round" }, paint: { "line-color": ["get", "col"], "line-width": ["get", "w"], "line-opacity": 0.8 } });
  map.addLayer({ id: "l-dash", type: "line", source: "links", filter: ["get", "dash"], paint: { "line-color": ["get", "col"], "line-width": 0.9, "line-opacity": 0.6, "line-dasharray": [2, 2] } });
  map.addSource("hubs", { type: "geojson", data: { type: "FeatureCollection", features: [] } });
  map.addLayer({ id: "l-hub", type: "circle", source: "hubs", paint: { "circle-radius": 5.5, "circle-color": ["get", "col"], "circle-stroke-color": "#f0ece4", "circle-stroke-width": 1.2, "circle-pitch-alignment": "map" } });
  IDS.push("c-fill", "c-stripe", "c-line", "c-grp", "c-dots", "l-dash", "l-solid", "l-hub", "c-hovto", "c-sel"); order();
  addNetLayers();
  const hit = (pt) => { if (!S.fillOn) return null; const d = map.queryRenderedFeatures([[pt.x - 9, pt.y - 9], [pt.x + 9, pt.y + 9]], { layers: ["c-dots"] }); if (d.length) return near(d, pt).best.properties.iso3; const f = map.queryRenderedFeatures([[pt.x - 2, pt.y - 2], [pt.x + 2, pt.y + 2]], { layers: ["c-fill"] }); return f.length ? f[0].properties.iso3 : null; };
  // nearest marker to the pointer; the "stack" is only the markers sitting on top of that one
  const near = (f, pt) => { let best = f[0], bd = 1e9; const ds = f.map((x) => { const p = map.project(x.geometry.coordinates), d = Math.hypot(p.x - pt.x, p.y - pt.y); if (d < bd) { bd = d; best = x; } return [x, p]; }); const bp = map.project(best.geometry.coordinates); return { best, stack: ds.filter(([, p]) => Math.hypot(p.x - bp.x, p.y - bp.y) <= 5).map(([x]) => x) }; };
  // What is under the pointer: a party's diamond first (14 px around it, nearest wins), then a tie line (12 px band), then a country.
  const under = (pt) => {
    if (layer().pat && map.getLayer("pat-end")) {
      const f = map.queryRenderedFeatures([[pt.x - 12, pt.y - 12], [pt.x + 12, pt.y + 12]], { layers: ["pat-end"] });
      if (f.length) return { pat: near(f, pt).best.properties.name };
    }
    // the end point of a swap or anchor line, when the pointer is right on it: these sit on capitals, under the stacks of parties there
    if ((S.swaps || S.anchors) && map.getLayer("l-hub")) {
      const f = map.queryRenderedFeatures([[pt.x - 6, pt.y - 6], [pt.x + 6, pt.y + 6]], { layers: ["l-hub"] });
      if (f.length) return { hub: [...new Set(f.map((x) => x.properties.h))] };
    }
    if (S.net && map.getLayer("net-node")) {
      const f = map.queryRenderedFeatures([[pt.x - 14, pt.y - 14], [pt.x + 14, pt.y + 14]], { layers: ["net-node"] });
      if (f.length) { const q = near(f, pt); return { node: q.best.properties.i, stack: [...new Set(q.stack.map((x) => x.properties.i))] }; }
    }
    // then a switched-off party's faint diamond, so its box is still one click away
    if (S.net && map.getLayer("net-ghost")) {
      const f = map.queryRenderedFeatures([[pt.x - 11, pt.y - 11], [pt.x + 11, pt.y + 11]], { layers: ["net-ghost"] });
      if (f.length) { const q = near(f, pt); return { node: q.best.properties.i, stack: [...new Set(q.stack.map((x) => x.properties.i))], off: true }; }
    }
    // the end points of swap and anchor lines, then the lines themselves
    if ((S.swaps || S.anchors) && map.getLayer("l-hub")) {
      const f = map.queryRenderedFeatures([[pt.x - 11, pt.y - 11], [pt.x + 11, pt.y + 11]], { layers: ["l-hub"] });
      if (f.length) return { hub: [...new Set(f.map((x) => x.properties.h))] };
      const g = map.queryRenderedFeatures([[pt.x - 6, pt.y - 6], [pt.x + 6, pt.y + 6]], { layers: ["l-solid", "l-dash"] });
      if (g.length) return { line: g[0].properties };
    }
    // a lit tie line of the party or country that is open; the faint ones stay out of the way of the countries
    if (S.net && (S.ent != null || S.sel != null) && map.getLayer("net-line")) {
      const f = map.queryRenderedFeatures([[pt.x - 6, pt.y - 6], [pt.x + 6, pt.y + 6]], { layers: ["net-line", "net-dot", "net-dash"] }).filter((x) => x.properties.o > 0.5);
      if (f.length) { const q = f[0].properties; return { tie: { n: q.n, tn: q.tn, cb: q.cb } }; }
    }
    const k = hit(pt); return k && P[k] ? { ctry: k } : {};
  };
  map.on("click", (e) => {
    const u = under(e.point);
    if (u.pat) { patPointBox(u.pat); return; }
    if (u.stack && u.stack.length > 1) { stackBox(u.stack); return; }
    if (u.node != null) { selectEntity(u.node); return; }
    if (u.hub) { hubBox(u.hub); return; }
    if (u.line) { if (u.line.t === "sw") swapBox(u.line.i); else anchorBox(u.line.c, u.line.iss); return; }
    if (u.tie) { tieBox(u.tie.n, u.tie.tn, u.tie.cb); return; }
    if (u.ctry) select(u.ctry, true);
  });
  let rafPending = null;
  const kindNames = (s) => String(s || "").split(",").filter(Boolean).map((k) => (REL_SHORT[k] || k).split(":")[0].toLowerCase()).join(", ");
  const onMove = (e) => {
    const u = under(e.point), x = e.originalEvent.clientX, y = e.originalEvent.clientY;
    const n = u.node != null ? u.node : null;
    if (n !== S.hov) { S.hov = n; HC = undefined; setHot(n); }
    hoverCountry(n == null ? (u.ctry || null) : null);
    if (u.pat) {
      map.getCanvas().style.cursor = "pointer";
      const ls = (layer().pat.links || []).filter((k) => k.from === u.pat || k.to === u.pat);
      tip("<b>" + esc(u.pat) + "</b><br><span class=m>" + ls.length + " connection" + (ls.length === 1 ? "" : "s") + " in this pattern. Click for details.</span>", x, y); return;
    }
    if (u.stack && u.stack.length > 1) {
      map.getCanvas().style.cursor = "pointer";
      const names = u.stack.slice(0, 6).map((i) => esc(NET.nodes[i].name)).join("<br>");
      tip("<b>" + u.stack.length + " parties here</b><br><span class=m>" + names + (u.stack.length > 6 ? "<br>and " + (u.stack.length - 6) + " more" : "") + "<br>Click to pick one, or zoom in.</span>", x, y); return;
    }
    if (u.node != null && u.off) {
      const nd = NET.nodes[u.node], all = linksOfNode(u.node), c = new Set(all.filter((l) => l.cb).map((l) => l.cb)).size;
      map.getCanvas().style.cursor = "pointer";
      tip("<b>" + esc(nd.name) + "</b> · tied to " + c + " central bank" + (c === 1 ? "" : "s") + "<br><span class=m>Its ties are switched off right now. Click to switch them back on and open it.</span>", x, y); return;
    }
    if (u.node != null) {
      const nd = NET.nodes[u.node], ls = linksOfNode(u.node).filter((l) => S.netRel.has(l.rel)), c = new Set(ls.filter((l) => l.cb).map((l) => l.cb)).size;
      const top = Object.entries(ls.reduce((o, l) => (o[l.rel] = (o[l.rel] || 0) + 1, o), {})).sort((p, q) => q[1] - p[1])[0];
      map.getCanvas().style.cursor = "pointer";
      tip("<b>" + esc(nd.name) + "</b> · tied to " + c + " central bank" + (c === 1 ? "" : "s") + (top ? "<br><span class=m>" + esc(RELMEAN[top[0]].split(". ")[0]) + ".</span>" : "") + "<br><span class=m>Click for details.</span>", x, y); return;
    }
    if (u.hub) { map.getCanvas().style.cursor = "pointer"; tip(u.hub.map(hubTip).join("<br>") + "<br><span class=m>Click for the list.</span>", x, y); return; }
    if (u.line) { map.getCanvas().style.cursor = "pointer"; tip((u.line.t === "sw" ? swapTip(u.line.i) : anchorTip(u.line.c, u.line.iss)) + "<br><span class=m>Click for details.</span>", x, y); return; }
    if (u.tie) { map.getCanvas().style.cursor = "pointer"; const ls = tieLinks(u.tie.n, u.tie.tn, u.tie.cb); tip("<b>" + esc(NET.nodes[u.tie.n].name) + "</b> and " + esc(u.tie.tn >= 0 ? NET.nodes[u.tie.tn].name : cbName(u.tie.cb)) + "<br><span class=m>" + ls.length + " documented tie" + (ls.length === 1 ? "" : "s") + ". Click for the sources.</span>", x, y); return; }
    map.getCanvas().style.cursor = u.ctry ? "pointer" : "";
    if (!u.ctry) { tip(null); return; }
    const l = layer(), r = l.get(P[u.ctry], S.year);
    tip("<b>" + esc(P[u.ctry].n) + "</b><br>" + valText(l, r, P[u.ctry]), x, y);
  };
  map.on("mousemove", (e) => { rafPending = e; requestAnimationFrame(() => { if (rafPending) { const ev = rafPending; rafPending = null; onMove(ev); } }); });
  map.on("mouseout", () => { rafPending = null; tip(null); if (S.hov != null) { S.hov = null; setHot(null); } hoverCountry(null); });
}
// Where a value sits among all places, in plain words.
const HIGH_GOOD = new Set(["cbie", "cwn", "ti", "cpi", "wgi"].concat([0, 1, 2, 3, 4, 5].map((i) => "cbie" + i), [0, 1, 2, 3].map((i) => "cwn" + i), [0, 1, 2, 3, 4].map((i) => "ti" + i)));
function plainRank(l, r) {
  if (!r || r.v == null || l.kind !== "seq" || l.id === "none") return "";
  const vs = ISOS.map((k) => { const x = l.get(P[k], S.year); return x && x.v != null ? x.v : null; }).filter((v) => v != null);
  if (vs.length < 5) return "";
  const below = vs.filter((v) => v < r.v).length / vs.length, above = vs.filter((v) => v > r.v).length / vs.length;
  const good = HIGH_GOOD.has(l.id);
  const word = l.id === "cpi" || l.id === "wgi" ? "cleaner than" : good ? "more shielded than" : /^(fx|res|pay|tied|bs|bsg|gold|swaps)$/.test(l.id) ? "more reach than" : /^(ties|tiesAll)/.test(l.id) ? "more ties than" : "more exposed than";
  const share = Math.round(100 * below);
  if (share >= 50) return word + " " + share + "% of the " + vs.length + " places with a figure";
  const opp = { "cleaner than": "more corrupt than", "more shielded than": "less shielded than", "more reach than": "less reach than", "more ties than": "fewer ties than", "more exposed than": "less exposed than" }[word];
  return opp + " " + Math.round(100 * above) + "% of the " + vs.length + " places with a figure";
}
function valText(l, r, p) {
  if (!r) return '<span class="m">No figure from this source</span>';
  let s;
  if (l.kind === "cat") s = r.v == null ? l.other : (l.classes.find((c) => c[0] === r.v) || [0, l.other])[1];
  else s = l.f(r.v);
  if (r.via) s += ' <span class="m">(' + (CUR[r.via] ? esc(CUR[r.via].name) + ", the currency it uses" : esc(CB_NAMES[r.via] || r.via) + "'s figure") + ')</span>';
  if (r.y && !S.latest) s += ' <span class="m">· ' + r.y + '</span>';
  const pr = plainRank(l, r); if (pr) s += '<br><span class="m">' + pr + '</span>';
  if (r.note) s += '<br><span class="m">' + esc(r.note) + '</span>';
  return s;
}

/* ---------- lines: swap lines and anchor ties ---------- */
const PROV = [["USA", "Federal Reserve"], ["ECB", "European Central Bank"], ["CHN", "People's Bank of China"]];
function provColor(iso) { const i = PROV.findIndex((x) => x[0] === iso); return i < 0 ? CATC[3] : CATC[i]; }
const ptOf = (k) => (D.HUB[k]) || (P[k] && P[k].pt) || (U[k] && U[k].pt);
// Lines by country, so pointing at a country can light up its lines and the countries at their far ends.
let LK = new Map(), LKREADY = false;
function lk(k, ft, far) { if (!k) return; if (!LK.has(k)) LK.set(k, { f: [], to: new Set() }); const e = LK.get(k); e.f.push(ft); if (far) e.to.add(far); }
const HUB2 = { RUB: [37.62, 55.75], NOK: [10.75, 59.91], MEX: [-99.13, 19.43] }, ISSUER2 = { RUB: "RUS", NOK: "NOR", MEX: "MEX", USD: "USA", EUR: "EMU", AUD: "AUS", ZAR: "ZAF", INR: "IND", CNY: "CHN", SGD: "SGP", CHF: "CHE" };
// "USD", "USD-EUR" or "0.2EUR+0.5RUB+0.3USD" to a list of currencies
function anchorsOf(a) { if (a === "n.a." || a === "Freely_falling" || a === "SDR") return []; return String(a).split(/[-+]/).map((x) => x.replace(/^[0-9.]+/, "")).filter(Boolean); }
function drawLinks() {
  const feats = [], hubs = new Map(); LK = new Map();
  if (S.swaps) D.SW.forEach((s, si) => {
    if (!swLive(s)) return;
    const a = ptOf(s.provider_iso3 === "EMU" ? "ECB" : s.provider_iso3), b = ptOf(s.counterparty_iso3 === "EMU" ? "ECB" : s.counterparty_iso3);
    if (!a || !b) return;
    const col = provColor(s.provider_iso3 === "EMU" ? "ECB" : s.provider_iso3);
    const on = S.sel && (S.sel === s.provider_iso3 || S.sel === s.counterparty_iso3 || (P[S.sel] && P[S.sel].u === "ECB" && (s.provider_iso3 === "EMU" || s.counterparty_iso3 === "EMU")));
    const ft = { type: "Feature", properties: { col, w: on ? 2.2 : 1.1, dash: false, t: "sw", i: si }, geometry: { type: "LineString", coordinates: gc(a, b, 48) } };
    feats.push(ft); lk(s.provider_iso3, ft, s.counterparty_iso3); lk(s.counterparty_iso3, ft, s.provider_iso3);
    hubs.set(s.provider_iso3, col);
  });
  if (S.anchors) ISOS.forEach((k) => {
    const p = P[k]; if (!p.a || !p.pt) return;
    anchorsOf(p.a).forEach((iss) => {
      const h = HUB2[iss] || D.HUB[iss]; if (!h) return;
      const issIso = ISSUER2[iss] || (CUR[iss] && CUR[iss].iss); if (issIso === k || (iss === "EUR" && p.u === "ECB")) return;
      const col = iss === "USD" ? CATC[0] : iss === "EUR" ? CATC[1] : CATC[2];
      const floats = p.f != null && p.f >= 12;
      const ft = { type: "Feature", properties: { col, w: S.sel === k ? 2.2 : 1, dash: floats, t: "an", c: k, iss }, geometry: { type: "LineString", coordinates: gc(h, p.pt, 40) } };
      feats.push(ft); hubs.set(iss, col); lk(k, ft, issIso); if (issIso) lk(issIso, ft, k);
    });
  });
  LKREADY = true;
  map.getSource("links").setData({ type: "FeatureCollection", features: feats });
  map.getSource("hubs").setData({ type: "FeatureCollection", features: [...hubs].map(([k, col]) => ({ type: "Feature", properties: { col, h: k }, geometry: { type: "Point", coordinates: ptOf(k === "EMU" ? "ECB" : k) || D.HUB[k] } })).filter((f) => f.geometry.coordinates) });
}


/* ---------- networks: the outside parties tied to central banks ---------- */
const NET = D.NET || { nodes: [], links: [] };
const BASEL = [7.59, 47.56];
const cbPt = (cb) => cb === "BIS" ? BASEL : cb === "EMU" ? ptOf("ECB") : ptOf(cb);
const cbName = (cb) => cb === "BIS" ? "Bank for International Settlements" : cb === "EMU" ? "European Central Bank" : (P[cb] ? (P[cb].cb || P[cb].n) + " (" + P[cb].n + ")" : cb);
NET.links.forEach((l, i) => { l.i = i; });
const BYNODE = new Map(), BYCB = new Map();
NET.links.forEach((l) => { [l.n, l.tn].forEach((m) => { if (m != null) { if (!BYNODE.has(m)) BYNODE.set(m, []); BYNODE.get(m).push(l); } }); if (l.cb) { if (!BYCB.has(l.cb)) BYCB.set(l.cb, []); BYCB.get(l.cb).push(l); } });
const linksOfNode = (n) => BYNODE.get(n) || [];
const endOf = (l) => l.tn != null ? NET.nodes[l.tn].ll : cbPt(l.cb);
const otherName = (l, n) => l.tn != null ? NET.nodes[l.n === n ? l.tn : l.n].name : cbName(l.cb);

// One plain sentence per tie: who did what, to which central bank.
const SAY = {
  "Owns shares": "{P} owns shares in {B}",
  "Bribery or misconduct with the bank": "{P} is named in a bribery or misconduct case involving {B}",
  "Paid or bribed the bank's officials": "{P} paid or bribed officials of {B}",
  "Received leaked information": "{P} received confidential information leaked from {B}",
  "Received money, favors or contracts from the bank": "{P} received money, favors or contracts from {B}",
  "Member and shareholder of the BIS": "{B} is a member and part-owner of {P}",
  "Member of the Financial Stability Board": "{P} sits on the Financial Stability Board alongside {T}",
  "Member of the same forum": "Officials of {B} take part in {P}",
  "Represented in the Group of Thirty": "{P} has a member in {T}, where central bankers also sit",
  "Paid a former official for speeches or advice": "{P} paid a former official of {B} for speeches or advice",
  "Employed an official before or after (revolving door)": "{P} employed an official of {B} before or after their time there",
  "Sits on the board": "{P} sits on the board of {B}",
  "Appoints or directs the bank's board": "{P} appoints or directs the board of {B}",
  "Directs the bank's management of a state fund": "{P} directs {B} in its management of a state fund",
  "Audited or investigated": "{P} audited or investigated {B} or its officials",
  "Named in the case": "{P} is named in a documented case involving {B}",
  "Named in the event": "{P} is named in a documented event involving {B}",
  "Pressured, dismissed or prosecuted bank officials": "{P} pressured, dismissed or prosecuted officials of {B}",
  "Froze or seized the bank's reserves": "{P} froze or seized reserves belonging to {B}",
  "Guarantees the currency under a cooperation agreement": "{P} guarantees the currency issued by {B} under a cooperation agreement",
  "Audits its accounts": "{P} audits the accounts of {B}",
  // The relation is "reserves OR programmes" and the sentence used to say only "reserves or funds",
  // so a bank that had merely joined the World Bank's RAMP read as one whose reserves the World Bank
  // runs. The record text draws that line in each case; the sentence now leaves room for it.
  "Manages its reserves or programmes": "{P} manages reserves for {B}, or runs a reserve programme it belongs to",
  // Round 77 split this off. 103 of the manager row's 207 ties were external managers of the
  // Government Pension Fund Global -- half the row, all from one published mandate list -- and a
  // sovereign wealth fund is not foreign exchange reserves. Keeping them on one relation made the
  // row mean two things and made one country half of it.
  "Manages its sovereign wealth fund": "{P} manages part of the sovereign wealth fund of {B}",
  "Holds its gold reserves in custody": "{P} holds gold reserves belonging to {B}",
  "Owned or ran an asset officials held": "{P} owned or ran an asset held by officials of {B}",
  "Prints its banknotes": "{P} prints banknotes for {B}",
  "Prints some of its banknotes": "{P} prints part of the banknotes of {B}",
  "Makes its banknote paper": "{P} makes banknote paper for {B}",
  "Supplies its banknote substrate": "{P} supplies banknote material for {B}",
  "Other": "{P} has another documented tie to {B}" };
function sayLink(l) {
  const the = (x) => /^(Bank of|Bank for|Central|Reserve|National|Federal|European|Monetary|Swiss|People's|Eastern|Royal|State|Saudi|Qatar|Hong Kong|Maldives|Czech|Prudential|Group of|Financial Stability|International Monetary|World Bank|French Treasury|Serious Fraud)/.test(x) ? "the " + x : x;
  const P = the(NET.nodes[l.n].name), T = l.tn != null ? the(NET.nodes[l.tn].name) : "", B = l.cb ? the(cbName(l.cb)) : T;
  const t = SAY[l.role] || ("{P}: " + l.role.toLowerCase() + " ({B})");
  const out = t.replace("{P}", P).replace("{T}", T).replace("{B}", B).replace(/the the /g, "the ");
  return out.charAt(0).toUpperCase() + out.slice(1) + ".";
}
function srcItem(l, head) {
  let d = (l.detail || "").trim().replace(/Rank (\d+) on list\./, (m, r) => "Number " + r + " on the bank's list of shareholders.").replace(/\bpct computed from/, "Percentage worked out from").replace(/\(([0-9]{4}-[0-9]{2}-[0-9]{2})\)/, "(as of $1)"); if (d && !/[.!?)"']$/.test(d)) d += ".";
  const sent = esc(sayLink(l)), pn = esc(NET.nodes[l.n].name);
  return '<li>Source says: ' + (head ? esc(head.replace(/\.$/, "")) + '. ' + sent : sent.replace(pn, '<b>' + pn + '</b>')) + (d ? ' ' + esc(d) : '') + ' <span class="note">' + link(l.src_t || "source", l.src_u) + (l.more || []).map((m) => ' · ' + link(m.t, m.u)).join("") + '</span></li>';
}
// Round 83: a section of a box that lists many entries opens as one row, pulled up, so the box
// reads as a short list of what is there; each row drops down to its entries.
const foldBox = (head, body, open) => '<details class="fold"' + (open ? ' open' : '') + '><summary>' + head + '</summary>' + body + '</details>';
// Round 84: every list in every box uses this one row: a title, a short preview of what it holds, and a
// count of what the title names. Rows start pulled up; a box that holds nothing but one list opens it.
// o.t and o.fn are HTML (escape before passing); o.n is the count; o.sw a color swatch.
const frow = (o) => foldBox((o.sw ? '<span class="sw" style="background:' + o.sw + '"></span>' : '') + '<span class="ft">' + o.t + (o.fn ? '<span class="fn">' + o.fn + '</span>' : '') + '</span>' + (o.n != null ? '<span class="fc">' + o.n + '</span>' : ''), '<div class="fb">' + o.body + '</div>', o.open);
const preview = (arr, k) => arr.length > k ? arr.slice(0, k).join(", ") + " and " + (arr.length - k) + " more" : arr.join(", ");
const moreSrc = (r) => (r.more_src || []).map((m) => ' · ' + link(m.t, m.u)).join("");
const linksOfCountry = (k) => { const a = BYCB.get(k) || []; const u = P[k] && P[k].u; if (!u) return a; return a.concat(BYCB.get(u) || [], u === "ECB" ? (BYCB.get("EMU") || []) : []); };
function addNetLayers() {
  const c = document.createElement("canvas"); c.width = c.height = 32; const g = c.getContext("2d");
  g.fillStyle = "#fff"; g.beginPath(); g.moveTo(16, 2); g.lineTo(30, 16); g.lineTo(16, 30); g.lineTo(2, 16); g.closePath(); g.fill();
  map.addImage("diamond", { width: 32, height: 32, data: g.getImageData(0, 0, 32, 32).data }, { sdf: true, pixelRatio: 2 });
  map.addSource("net-lines", { type: "geojson", data: { type: "FeatureCollection", features: [] }, maxzoom: 6, tolerance: 0.8, buffer: 24 });
  const lp = { "line-color": ["get", "col"], "line-width": ["get", "w"], "line-opacity": ["get", "o"] };
  map.addLayer({ id: "net-dot", type: "line", source: "net-lines", filter: ["==", ["get", "st"], "dot"], paint: Object.assign({ "line-dasharray": [0.6, 1.8] }, lp) });
  map.addLayer({ id: "net-line", type: "line", source: "net-lines", filter: ["==", ["get", "st"], "solid"], layout: { "line-cap": "round" }, paint: lp });
  map.addLayer({ id: "net-dash", type: "line", source: "net-lines", filter: ["==", ["get", "st"], "dash"], paint: Object.assign({ "line-dasharray": [2, 2] }, lp) });
  // the lit-up ties of the party or line under the pointer, in a small source of their own
  map.addSource("hot-lines", { type: "geojson", data: { type: "FeatureCollection", features: [] }, maxzoom: 6, tolerance: 0.8, buffer: 24 });
  map.addLayer({ id: "net-hot", type: "line", source: "hot-lines", layout: { "line-cap": "round" }, paint: { "line-color": ["get", "col"], "line-width": 2.2, "line-opacity": 0.95 } });
  map.addSource("net-nodes", { type: "geojson", data: { type: "FeatureCollection", features: [] }, maxzoom: 12, buffer: 32 });
  map.addSource("hot-nodes", { type: "geojson", data: { type: "FeatureCollection", features: [] }, maxzoom: 12, buffer: 32 });
  // parties whose kind of tie is switched off, or which the connection filter leaves out: faint, small, still clickable
  map.addSource("net-ghosts", { type: "geojson", data: { type: "FeatureCollection", features: [] }, maxzoom: 12, buffer: 32 });
  map.addLayer({ id: "net-ghost", type: "symbol", source: "net-ghosts", layout: { "icon-image": "diamond", "icon-size": 0.44, "icon-allow-overlap": true, "icon-ignore-placement": true },
    paint: { "icon-color": "#8c8782", "icon-opacity": 0.4, "icon-halo-color": "#0a0a0a", "icon-halo-width": 0.6 } });
  map.addLayer({ id: "net-node", type: "symbol", source: "net-nodes", layout: { "icon-image": "diamond", "icon-size": ["get", "s"], "icon-allow-overlap": true, "icon-ignore-placement": true, "symbol-sort-key": ["get", "k"] },
    paint: { "icon-color": ["get", "col"], "icon-opacity": ["get", "o"], "icon-halo-color": "#0a0a0a", "icon-halo-width": 0.7 } });
  map.addLayer({ id: "net-node-hot", type: "symbol", source: "hot-nodes", layout: { "icon-image": "diamond", "icon-size": ["*", 1.35, ["get", "s"]], "icon-allow-overlap": true, "icon-ignore-placement": true },
    paint: { "icon-color": ["get", "col"], "icon-halo-color": "#f0ece4", "icon-halo-width": 1.2 } });
  map.addSource("sel-node", { type: "geojson", data: { type: "FeatureCollection", features: [] }, maxzoom: 12 });
  map.addLayer({ id: "sel-ring", type: "circle", source: "sel-node", paint: { "circle-radius": 8, "circle-color": "rgba(0,0,0,0)", "circle-stroke-color": "#f0ece4", "circle-stroke-width": 1.6, "circle-pitch-alignment": "map" } });
  IDS.push("net-dot", "net-line", "net-dash", "net-hot", "net-ghost", "net-node", "net-node-hot", "sel-ring"); order();
}
// Which parties pass the filter by connections with central banks. Recomputed when the ticks or the filter change.
let NETVIS = null;
function netVis() {
  if (NETVIS) return NETVIS;
  const cbs = new Map();
  NET.links.forEach((l) => { if (!S.netRel.has(l.rel) || !l.cb) return; if (!cbs.has(l.n)) cbs.set(l.n, new Set()); cbs.get(l.n).add(l.cb); });
  const vis = new Set(), all = new Set(NET.links.filter((l) => S.netRel.has(l.rel)).map((l) => l.n));
  all.forEach((n) => { const c = cbs.get(n) || new Set(); if (c.size >= S.netMin && (!S.netCb || c.has(S.netCb))) vis.add(n); });
  let max = 1; cbs.forEach((c) => { if (c.size > max) max = c.size; });
  NETVIS = { vis, max, total: all.size };
  return NETVIS;
}
const linkOK = (l) => S.netRel.has(l.rel) && netVis().vis.has(l.n);
function netFilterOk(l) { return linkOK(l); }
function drawPattern() {
  if (!map.getSource("pat-lines")) {
    map.addSource("pat-lines", { type: "geojson", data: { type: "FeatureCollection", features: [] } });
    map.addLayer({ id: "pat-line", type: "line", source: "pat-lines", layout: { "line-cap": "round" }, paint: { "line-color": "#f0ece4", "line-width": 1.6, "line-opacity": 0.8 } });
    map.addSource("pat-ends", { type: "geojson", data: { type: "FeatureCollection", features: [] } });
    map.addLayer({ id: "pat-end", type: "circle", source: "pat-ends", paint: { "circle-radius": 5, "circle-color": ["coalesce", ["get", "col"], "#f0ece4"], "circle-stroke-color": "#0a0a0a", "circle-stroke-width": 1, "circle-pitch-alignment": "map" } });
    IDS.push("pat-line", "pat-end"); order();
  }
  const l = layer(), pt = l.pat, lf = [], ef = [];
  if (pt) (pt.links || []).forEach((k, i) => { if (k.a && k.b) { lf.push({ type: "Feature", properties: { i }, geometry: { type: "LineString", coordinates: straight(k.a, k.b, 24) } }); ef.push({ type: "Feature", properties: { name: k.from, i }, geometry: { type: "Point", coordinates: k.a } }, { type: "Feature", properties: { name: k.to, i }, geometry: { type: "Point", coordinates: k.b } }); } });
  map.getSource("pat-lines").setData({ type: "FeatureCollection", features: lf });
  map.getSource("pat-ends").setData({ type: "FeatureCollection", features: ef });
}
const cbOfLink = (l) => l.cb === "EMU" ? D.UM.ECB : D.UM[l.cb] ? D.UM[l.cb] : l.cb === "BIS" || !l.cb ? [] : [l.cb];
const linkKey = (l) => l.tn != null ? "n" + l.tn : l.cb;
let HOT = { lines: new Map(), nodes: new Map(), cb: new Map() };
const LINEGEO = new Map();
// every party that has at least one tie, so a switched-off one can still be found and clicked
const GHOSTABLE = new Set(NET.links.flatMap((l) => (l.tn != null ? [l.n, l.tn] : [l.n])));
function drawNet() {
  if (!map.getSource("net-lines")) return;
  if (!S.net) { ["net-lines", "net-nodes", "net-ghosts", "hot-lines", "hot-nodes"].forEach((s) => map.getSource(s).setData({ type: "FeatureCollection", features: [] })); setHot(null); return; }
  const focus = S.ent != null || S.sel != null;
  const hot = (l) => l.n === S.ent || l.tn === S.ent || (S.sel != null && (l.cb === S.sel || (l.cb === "EMU" && P[S.sel] && P[S.sel].u === "ECB")));
  // one line per party and far end, colored by the main kind of tie between them
  const pairs = new Map(), per = new Map();
  NET.links.forEach((l) => {
    if (!linkOK(l)) return;
    const nd = NET.nodes[l.n], b = l.tn != null ? NET.nodes[l.tn].ll : cbPt(l.cb); if (!nd.ll || !b) return;
    const key = l.n + "|" + linkKey(l);
    const e = pairs.get(key) || { n: l.n, tn: l.tn, cb: l.cb, a: nd.ll, b, rel: {}, cnt: 0, hot: false }; e.cnt++; e.rel[l.rel] = (e.rel[l.rel] || 0) + 1; e.hot = e.hot || hot(l); pairs.set(key, e);
    [l.n, l.tn].forEach((m) => { if (m == null) return; const q = per.get(m) || { cbs: new Set(), rel: {}, hot: false }; if (l.cb) q.cbs.add(l.cb); q.rel[l.rel] = (q.rel[l.rel] || 0) + 1; q.hot = q.hot || hot(l); per.set(m, q); });
  });
  const main = (rel) => Object.entries(rel).sort((x, y) => (x[0] === "account") - (y[0] === "account") || y[1] - x[1])[0][0];
  // the more lines on screen, the fainter each one, so the whole set stays readable
  const base = pairs.size < 120 ? 0.55 : pairs.size < 400 ? 0.32 : 0.17;
  const lf = [];
  pairs.forEach((e) => {
    const r = main(e.rel), kinds = Object.keys(e.rel), st = kinds.length === 1 && RELDASH[r] ? RELDASH[r] : "solid";
    lf.push({ type: "Feature", properties: { n: e.n, tn: e.tn == null ? -1 : e.tn, cb: e.cb || "", st, col: RELC(r), w: (e.hot ? 1.8 : 0.8) + Math.min(1.4, Math.log2(e.cnt) * 0.45), o: focus ? (e.hot ? 0.95 : 0.06) : base, kinds: kinds.join(","), cnt: e.cnt }, geometry: { type: "LineString", coordinates: (LINEGEO.get(e.n + "|" + (e.tn == null ? e.cb : "n" + e.tn)) || (LINEGEO.set(e.n + "|" + (e.tn == null ? e.cb : "n" + e.tn), straight(e.a, e.b, 20)), LINEGEO.get(e.n + "|" + (e.tn == null ? e.cb : "n" + e.tn)))) } });
  });
  const nf = []; HOT = { lines: new Map(), nodes: new Map(), cb: new Map() };
  lf.forEach((f) => { if (f.properties.cb) { if (!HOT.cb.has(f.properties.cb)) HOT.cb.set(f.properties.cb, []); HOT.cb.get(f.properties.cb).push(f); } [f.properties.n, f.properties.tn].forEach((m) => { if (m == null || m < 0) return; if (!HOT.lines.has(m)) HOT.lines.set(m, []); HOT.lines.get(m).push(f); }); });
  per.forEach((q, n) => {
    const nd = NET.nodes[n], s = q.cbs.size <= 1 ? 0.56 : Math.min(1.15, 0.56 + 0.11 * Math.sqrt(q.cbs.size));
    const pr = { i: n, col: RELC(main(q.rel)), s, o: focus ? (q.hot ? 1 : 0.3) : 0.95, k: q.cbs.size };
    const ft = { type: "Feature", properties: pr, geometry: { type: "Point", coordinates: nd.ll } }; nf.push(ft); HOT.nodes.set(n, ft);
  });
  // every other party stays on the map as a faint diamond, so nothing is unreachable by clicking
  const gf = [];
  NET.nodes.forEach((nd, i) => { if (!per.has(i) && nd.ll && GHOSTABLE.has(i)) gf.push({ type: "Feature", properties: { i }, geometry: { type: "Point", coordinates: nd.ll } }); });
  map.getSource("net-lines").setData({ type: "FeatureCollection", features: lf });
  map.getSource("net-nodes").setData({ type: "FeatureCollection", features: nf });
  map.getSource("net-ghosts").setData({ type: "FeatureCollection", features: gf });
  setHot(S.hov);
}
// Light up one party's ties and diamond. Only those few features are redrawn; the countries stay as they are.
let HC = null;
function hoverCountry(k) {
  if (k === HC) return; HC = k;
  const so = map.getSource("hov-ctry"), sl = map.getSource("hot-lines"); if (!so || !sl) return;
  const to = new Set(), lines = [];
  if (k) {
    // with the country colors hidden, a country's lines still light up, but no country is outlined
    const e = LK.get(k) || (P[k] && P[k].u === "ECB" ? LK.get("EMU") : null);
    if (e) { e.to.forEach((x) => to.add(x)); lines.push(...e.f); }
    const l = layer();
    if (l.pat) (l.pat.links || []).forEach((x) => { if (x.from_iso3 === k && x.to_iso3 && x.to_iso3 !== k) to.add(x.to_iso3); if (x.to_iso3 === k && x.from_iso3 && x.from_iso3 !== k) to.add(x.from_iso3); });
    if (S.net) { linksOfCountry(k).filter(linkOK).forEach((x) => { const nd = NET.nodes[x.n]; if (nd.iso3 && nd.iso3 !== k) to.add(nd.iso3); }); (HOT.cb.get(k) || []).forEach((f) => lines.push(f)); if (P[k] && P[k].u === "ECB") (HOT.cb.get("EMU") || []).forEach((f) => lines.push(f)); }
  }
  const isos = new Set(); to.forEach((x) => { if (x === "EMU") D.UM.ECB.forEach((m) => isos.add(m)); else if (D.UM[x]) D.UM[x].forEach((m) => isos.add(m)); else isos.add(x); });
  so.setData({ type: "FeatureCollection", features: to.size && S.fillOn ? [...isos].flatMap((x) => GEOBY.get(x) || []) : [] });
  sl.setData({ type: "FeatureCollection", features: lines });
}
function setHot(n) {
  const sl = map.getSource("hot-lines"), sn = map.getSource("hot-nodes"); if (!sl || !sn) return;
  const on = n != null && S.net;
  sl.setData({ type: "FeatureCollection", features: on ? (HOT.lines.get(n) || []) : [] });
  sn.setData({ type: "FeatureCollection", features: on && HOT.nodes.has(n) ? [HOT.nodes.get(n)] : [] });
}
function entityBox(n) {
  const nd = NET.nodes[n], ls = linksOfNode(n), h = [];
  const cbs = [...new Set(ls.filter((l) => l.cb).map((l) => l.cb))].sort((a, b) => cbName(a).localeCompare(cbName(b)));
  const oth = [...new Set(ls.filter((l) => l.tn != null).map((l) => l.n === n ? l.tn : l.n))].filter((x) => x !== n).sort((a, b) => NET.nodes[a].name.localeCompare(NET.nodes[b].name));
  const kinds = REL.filter((r) => ls.some((l) => l.rel === r[0]));
  h.push('<div class="hp-k">' + esc(nd.type || "") + (nd.parent ? " · part of " + esc(nd.parent) : "") + '</div><h3>' + esc(nd.name) + '</h3>');
  h.push('<p class="hp-sub">' + (nd.city ? esc(nd.city) + ", " : "") + esc(P[nd.iso3] ? P[nd.iso3].n : (nd.iso3 || "place not stated")) + (nd.approx ? ' <span class="note">(marker placed at the country, not the exact office)</span>' : '') + '</p>');
  if (D.WR && D.WR["n:" + nd.name]) h.push('<div class="wr">' + lx(D.WR["n:" + nd.name], { t: "e", n }) + '</div>');
  // Round 84: the count of what it is tied to sits in the row that lists them, the same row whether
  // there is one or a hundred, and every row below counts the same thing: banks and parties, not records.
  const tot = cbs.length + oth.length;
  if (tot) h.push(frow({ t: 'Tied to ' + cbs.length + ' central bank' + (cbs.length === 1 ? '' : 's') + (oth.length ? ' and ' + oth.length + ' other part' + (oth.length === 1 ? 'y' : 'ies') : ''),
    fn: esc(preview(cbs.map(cbName).concat(oth.map((x) => NET.nodes[x].name)), 4)), n: tot,
    body: (cbs.length ? '<p class="note">Central bank' + (cbs.length === 1 ? '' : 's') + ', each opens its box: ' + cbs.map(cbLink).join(", ") + '</p>' : '') +
      (oth.length ? '<p class="note">Other part' + (oth.length === 1 ? 'y' : 'ies') + ': ' + oth.map((x) => '<a href="#" class="ent" data-n="' + x + '">' + esc(NET.nodes[x].name) + '</a>').join(", ") + '</p>' : '') }));
  if (kinds.length) h.push('<div class="hp-h">How it is tied</div>' + (kinds.length > 1 ? '<p class="note" style="margin:0 0 4px">Each row counts the central banks and parties tied that way. One tied in more than one way is counted in each of its rows.</p>' : ''));
  kinds.forEach((r) => {
    const g = ls.filter((l) => l.rel === r[0]);
    const names = [...new Set(g.map((l) => otherName(l, n)))];
    const usa = r[0] === "own" && g.some((l) => l.cb === "USA");
    h.push(frow({ sw: RELC(r[0]), t: esc(r[1]), fn: esc(preview(names, 5)), n: names.length,
      body: (g.length !== names.length ? '<p class="note">' + g.length + ' source records about ' + (names.length === 1 ? 'this one' : 'these ' + names.length) + '.</p>' : '') +
        '<ul class="says">' + g.map((l) => srcItem(l, otherName(l, n))).join("") + (usa ? '<li>' + esc(USA_OWN.trim()) + '</li>' : '') + '</ul>' }));
  });
  $("#detBody").innerHTML = h.join("");
}
// The details box: opens centered, can be dragged by its top edge and resized from its corner, and keeps what you set.
const DET = { moved: false, sized: false };
function openDet(mid, low) {
  const el = $("#det"); el.classList.add("open"); el.classList.toggle("mid", !!mid);
  if (!DET.sized) { el.style.height = "auto"; el.style.maxHeight = low ? PAT_BOX_H : mid ? "min(80vh, 860px)" : "min(58vh, 680px)"; }
  navBtns();
  if (!DET.moved) { const r = el.getBoundingClientRect(), fb = freeBox(); el.style.left = (fb.fw >= r.width + 16 ? fb.L + (fb.fw - r.width) / 2 : Math.max(8, (innerWidth - r.width) / 2)) + "px"; el.style.top = (mid ? Math.max(8, (innerHeight - r.height) / 2) : Math.max(8, innerHeight - r.height - 40)) + "px"; }
}
function makeResizable(el, onStart) {
  ["n", "e", "s", "w", "ne", "nw", "se", "sw"].forEach((d) => {
    const h = document.createElement("i"); h.className = "rz rz-" + d; el.appendChild(h);
    h.addEventListener("pointerdown", (e) => {
      e.preventDefault(); e.stopPropagation(); if (onStart) onStart();
      const r = el.getBoundingClientRect(), x0 = e.clientX, y0 = e.clientY, mw = 260, mh = 120;
      Object.assign(el.style, { left: r.left + "px", top: r.top + "px", width: r.width + "px", height: r.height + "px", maxHeight: "none", maxWidth: "none" });
      const mv = (m) => {
        const dx = m.clientX - x0, dy = m.clientY - y0; let L = r.left, T = r.top, W = r.width, H = r.height;
        if (d.includes("e")) W = Math.max(mw, r.width + dx);
        if (d.includes("s")) H = Math.max(mh, r.height + dy);
        if (d.includes("w")) { W = Math.max(mw, r.width - dx); L = r.right - W; }
        if (d.includes("n")) { H = Math.max(mh, r.height - dy); T = r.bottom - H; }
        Object.assign(el.style, { left: L + "px", top: T + "px", width: W + "px", height: H + "px" });
      };
      const up = () => { window.removeEventListener("pointermove", mv); window.removeEventListener("pointerup", up); };
      window.addEventListener("pointermove", mv); window.addEventListener("pointerup", up);
    });
  });
}
// The key at left and the box at right are docked to the edge of the screen, so they resize from
// their free corner and edges only: the key from its right and bottom, the box at right from its
// left and bottom. Round 83: the owner asked for every box to be adjustable by dragging a corner.
function makeDockResizable(el, anchor) {
  const ds = anchor === "left" ? ["e", "s", "se"] : ["w", "s", "sw"];
  ds.forEach((d) => {
    const h = document.createElement("i"); h.className = "rz rz-" + d; el.appendChild(h);
    h.addEventListener("pointerdown", (e) => {
      e.preventDefault(); e.stopPropagation();
      const r = el.getBoundingClientRect(), x0 = e.clientX, y0 = e.clientY;
      const mv = (m) => {
        const dx = m.clientX - x0, dy = m.clientY - y0;
        if (d.includes("e")) el.style.width = Math.max(240, Math.min(innerWidth * 0.6, r.width + dx)) + "px";
        if (d.includes("w")) { el.style.width = Math.max(240, Math.min(innerWidth * 0.6, r.width - dx)) + "px"; el.style.alignSelf = "flex-end"; }
        if (d.includes("s")) { el.style.height = Math.max(120, Math.min(innerHeight - r.top - 12, r.height + dy)) + "px"; el.style.maxHeight = "none"; el.style.flex = "none"; }
      };
      const up = () => { window.removeEventListener("pointermove", mv); window.removeEventListener("pointerup", up); try { if (ready) { recenter(); } } catch (x) {} };
      window.addEventListener("pointermove", mv); window.addEventListener("pointerup", up);
    });
  });
  // these two boxes scroll themselves, so the grips are held in place against the scroll
  const hs = [...el.querySelectorAll(":scope > .rz")];
  el.addEventListener("scroll", () => hs.forEach((h) => { h.style.transform = "translate(" + el.scrollLeft + "px," + el.scrollTop + "px)"; }), { passive: true });
}
setTimeout(() => { makeDockResizable($("#key"), "left"); makeDockResizable($("#side"), "right"); }, 0);
function wireDet() {
  const el = $("#det");
  makeResizable(el, () => { DET.sized = true; DET.moved = true; });
  el.addEventListener("pointerdown", (e) => {
    const r = el.getBoundingClientRect();
    if (e.target.closest("a,button,input,select,summary,li,p,td,th,.wr,.rz") || e.clientY > r.top + 56) return;
    const dx = e.clientX - r.left, dy = e.clientY - r.top; DET.moved = true; e.preventDefault();
    const mv = (m) => { el.style.left = Math.max(0, Math.min(innerWidth - 80, m.clientX - dx)) + "px"; el.style.top = Math.max(0, Math.min(innerHeight - 40, m.clientY - dy)) + "px"; };
    const up = () => { window.removeEventListener("pointermove", mv); window.removeEventListener("pointerup", up); };
    window.addEventListener("pointermove", mv); window.addEventListener("pointerup", up);
  });
}
setTimeout(wireDet, 0);
function patPointBox(name) {
  tip(null); S.sel = null; const pt = layer().pat, ls = (pt.links || []).filter((k) => k.from === name || k.to === name);
  const i = NET.nodes.findIndex((x) => x.name === name);
  $("#detBody").innerHTML = '<div class="hp-k">' + esc(pt.title) + '</div><h3>' + esc(name) + '</h3>' + frow({ t: 'Its connections in this pattern', fn: esc(preview([...new Set(ls.map((k) => k.from === name ? k.to : k.from))], 4)), n: ls.length, open: true, body: '<ul class="says">' + ls.map((k) => '<li>' + esc(k.from) + ' → ' + esc(k.to) + (k.label ? ': ' + esc(k.label) : '') + (k.years ? ' <span class="note">' + esc(k.years) + '</span>' : '') + '</li>').join("") + '</ul>' }) + (i >= 0 ? '<p><a href="#" class="ent" data-n="' + i + '">See everything tied to ' + esc(name) + ' on the map</a></p>' : '') + '<p>' + goLink({ t: "pat", id: S.layer }, "Back to the full pattern") + '</p>';
  openDet(); wireBox(); pushView({ t: "p", name, id: S.layer });
}
// A pattern opens in its own box in the middle of the screen: the key to its colors, the full text,
// and every country in it with each role it holds. Names that have a box of their own are links.
function patBox(id) {
  const l = L.find((x) => x.id === id); if (!l) return; const pt = l.pat;
  tip(null); S.sel = null; S.ent = null; drawSel();
  const rs = ISOS.map((k) => [k, l.get(P[k], S.year)]), h = [];
  h.push('<div class="hp-k">' + (l.sus ? 'Suspected pattern' : 'Pattern behind the scenes') + '</div><h3>' + esc(pt.title) + '</h3>');
  if (l.sus) h.push('<p class="note">Suspected, not established. What is documented and where the evidence stops are set out below.</p>');
  const inIt = rs.filter(([, r]) => rolesOf(r).length).length;
  h.push('<p class="pnow">The map behind this box now shows this pattern alone: ' + inIt + ' place' + (inIt === 1 ? '' : 's') + ' colored by the role each holds in it' + ((pt.links || []).length ? ', and the lines between them' : '') + '. The key to the colors is in the box at left. Drag a corner of this box to make it smaller, or close it, to see more of the map.</p>');
  if (l.sus) h.push(susExtra(pt)); else h.push('<p class="ldesc">' + lx(l.desc) + '</p>' + patExtra(pt));
  const cs = (pt.countries || []).slice().sort((a, b) => (P[a.iso3] ? P[a.iso3].n : a.iso3).localeCompare(P[b.iso3] ? P[b.iso3].n : b.iso3));
  if (cs.length) h.push(frow({ t: 'Where it shows on the map', fn: esc(preview(cs.map((c) => P[c.iso3] ? P[c.iso3].n : (c.iso3 === "EMU" ? "Euro area" : c.iso3)), 5)), n: cs.length, body: '<ul class="says">' + cs.map((c) => { const ro = [c.role, ...(c.also || [])]; return '<li>' + (P[c.iso3] ? ctryLink(c.iso3) : esc(c.iso3 === "EMU" ? "Euro area (European Central Bank)" : c.iso3)) + ' · ' + ro.map((r) => { const i = l.classes.findIndex((x) => x[0] === r); return '<span class="sw" style="display:inline-block;margin:0 4px 0 2px;background:' + (i < 0 ? OTHER : CATC[i]) + '"></span>' + esc(r); }).join("; ") + (c.note ? '. <span class="note">' + lx(c.note, P[c.iso3] ? { t: "c", k: c.iso3 } : null) + '</span>' : '') + '</li>'; }).join("") + '</ul>' }));
  $("#detBody").innerHTML = h.join(""); openDet(false, true); $("#detBody").scrollTop = 0; wireBox(); wireIb(); pushView({ t: "pat", id });
  paint(); drawList();
}
// The global summary: one writeup that puts the whole map together.
function gsumBox() {
  const g = D.GSUM; if (!g) return;
  tip(null); S.sel = null; S.ent = null; drawSel();
  $("#detBody").innerHTML = '<div class="hp-k">Global summary</div><h3>' + esc(g.title) + '</h3>' + (g.sub ? '<p class="note">' + esc(g.sub) + '</p>' : '') +
    g.sections.map((s) => (s.h ? '<div class="hp-h">' + esc(s.h) + '</div>' : '') + s.p.map((x) => '<p>' + lx(x) + '</p>').join("")).join("") +
    (g.foot ? '<p class="hp-src">' + esc(g.foot) + '</p>' : '');
  openDet(true); $("#detBody").scrollTop = 0; wireBox(); pushView({ t: "g" });
  paint(); drawList();
}
function wireIb() { $("#detBody").querySelectorAll(".ib").forEach((b) => { if (b.dataset.w) return; b.dataset.w = "1"; b.addEventListener("click", () => { b.classList.toggle("on"); const n = b.parentNode.nextElementSibling; if (n && n.classList.contains("ipop")) n.classList.toggle("open"); }); }); }
function stackBox(ids) {
  tip(null); S.sel = null;
  const rows = ids.slice().sort((a, b) => NET.nodes[a].name.localeCompare(NET.nodes[b].name));
  $("#detBody").innerHTML = '<div class="hp-k">Parties at this spot</div><h3>' + rows.length + ' parties</h3>' + frow({ t: 'Pick one to see its ties', fn: esc(preview(rows.map((n) => NET.nodes[n].name), 3)), n: rows.length, open: true, body: '<ul class="says">' + rows.map((n) => '<li><a href="#" class="ent" data-n="' + n + '">' + esc(NET.nodes[n].name) + '</a>' + (NET.nodes[n].city ? ' <span class="note">' + esc(NET.nodes[n].city) + '</span>' : '') + '</li>').join("") + '</ul>' });
  openDet(); wireBox(); pushView({ t: "s", ids: ids.slice() });
}
function wireEnt() { $("#detBody").querySelectorAll(".ent").forEach((a) => { if (a.dataset.w) return; a.dataset.w = "1"; a.addEventListener("click", (e) => { e.preventDefault(); selectEntity(+a.dataset.n); }); }); }
function drawSel() {
  const s = map.getSource("sel-node"); if (!s) return;
  const nd = S.ent != null ? NET.nodes[S.ent] : null;
  s.setData({ type: "FeatureCollection", features: nd && nd.ll ? [{ type: "Feature", properties: {}, geometry: { type: "Point", coordinates: nd.ll } }] : [] });
}
function selectEntity(n) {
  // if its ties aren't on the map yet, turn them on: what is opened must be shown
  S.netMin = S.netMin || 1;
  if (!S.net || !netVis().vis.has(n)) {
    const rels = new Set(S.net ? S.netRel : []); linksOfNode(n).forEach((l) => rels.add(l.rel));
    if (isPat(S.layer)) S.layer = S.mainLayer || "all"; S.netRel = rels; S.netMin = 1; S.netCb = ""; S.netDraw = true; NETVIS = null; syncNet(); clearCache(); syncSelect(); buildSide(); drawLegend();
  }
  tip(null); S.ent = n; S.sel = null; entityBox(n); drawSel(); openDet(); $("#detBody").scrollTop = 0; wireBox(); pushView({ t: "e", n });
  paint(); drawList(); drawCharts();
  const nd = NET.nodes[n]; if (nd.ll) { const r = $("#det").getBoundingClientRect(), H = map.getContainer().clientHeight, fb = freeBox(); map.flyTo({ center: nd.ll, zoom: Math.max(map.getZoom(), 5), padding: { left: fb.L, right: fb.R, top: 10, bottom: Math.max(0, Math.min(H - 120, H - r.top + 10)) }, duration: 1000 }); }
}
/* ---------- the details box: back and forward through every box opened ---------- */
const HIST = { list: [], i: -1, nav: false };
function pushView(v) {
  if (HIST.nav) return;
  if (HIST.list[HIST.i] && JSON.stringify(HIST.list[HIST.i]) === JSON.stringify(v)) return;
  HIST.list = HIST.list.slice(0, HIST.i + 1); HIST.list.push(v);
  if (HIST.list.length > 100) HIST.list.shift();
  HIST.i = HIST.list.length - 1; navBtns();
}
function navBtns() { const b = $("#detBack"), f = $("#detFwd"); if (b) b.disabled = HIST.i <= 0; if (f) f.disabled = HIST.i >= HIST.list.length - 1; }
function showView(v) {
  if (v.t === "c") select(v.k, true);
  else if (v.t === "e") selectEntity(v.n);
  else if (v.t === "s") stackBox(v.ids);
  else if (v.t === "p") { if (S.layer !== v.id) choosePattern(v.id); patPointBox(v.name); }
  else if (v.t === "pat") openPattern(v.id);
  else if (v.t === "g") gsumBox();
  else if (v.t === "sw") swapBox(v.i);
  else if (v.t === "an") anchorBox(v.k, v.iss);
  else if (v.t === "hub") hubBox(v.h);
  else if (v.t === "tie") tieBox(v.n, v.tn, v.cb);
}
function goView(d) {
  const j = HIST.i + d; if (j < 0 || j >= HIST.list.length) return;
  HIST.i = j; HIST.nav = true;
  try { showView(HIST.list[j]); } finally { HIST.nav = false; }
  navBtns();
}
// A link inside a box that opens another box, so the back button can return to this one.
const goLink = (v, text) => '<a href="#" data-go="' + esc(JSON.stringify(v)) + '">' + esc(text) + '</a>';
const ctryLink = (k, text) => P[k] ? goLink({ t: "c", k }, text || P[k].n) : esc(text || k);
const cbLink = (cb) => P[cb] ? goLink({ t: "c", k: cb }, cbName(cb)) : esc(cbName(cb));
// Turns every name in a piece of text that has its own box on the map (a party, a central bank or a
// country) into an underlined link that opens that box. The longest name wins, so "Bank of England"
// is one link rather than "England" alone. `self` is the box the text sits in, which is not linked.
let LX = null;
const LX_SKIP = new Set(["DOS", "Government", "Parliament", "Senate", "Treasury", "Ministry of Finance", "Central Bank", "National Bank", "State Bank", "Reserve Bank", "Supreme Court", "High Court", "Court of Appeal", "Constitutional Court", "President", "Other"]);
// Other names a reader meets in the text for the same entries.
const LX_ALIAS = { "Turkey": "TUR", "Federal Reserve": "USA", "ECB": "European Central Bank", "SNB": "Swiss National Bank", "IMF": "International Monetary Fund", "BIS": "Bank for International Settlements", "New York Fed": "Federal Reserve Bank of New York", "G30": "Group of Thirty", "FSB": "Financial Stability Board", "PBoC": "CHN", "Bundesbank": "DEU", "Banque de France": "FRA", "Bank of Japan": "JPN" };
function lxInit() {
  // a short name counts only when it is an acronym or a brand written with capitals (EY, ING, PwC)
  const m = new Map(), add = (nm, v) => { nm = String(nm || "").trim(); if ((nm.length < 4 && !/^[A-Z][A-Za-z&]*[A-Z]$/.test(nm)) || LX_SKIP.has(nm) || m.has(nm)) return; m.set(nm, v); };
  // a country's own name opens the country, not the government listed as a party under that name
  ISOS.forEach((k) => add(P[k].n, { t: "c", k }));
  NET.nodes.forEach((nd, i) => add(nd.name, { t: "e", n: i }));
  ISOS.forEach((k) => { if (P[k].cb) add(P[k].cb, { t: "c", k }); });
  Object.entries(LX_ALIAS).forEach(([a, x]) => { if (P[x]) add(a, { t: "c", k: x }); else { const i = NET.nodes.findIndex((nd) => nd.name === x); if (i >= 0) add(a, { t: "e", n: i }); } });
  const names = [...m.keys()].sort((a, b) => b.length - a.length).map((s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"));
  LX = { m, re: new RegExp("(?<![\\p{L}\\p{N}])(?:" + names.join("|") + ")(?![\\p{L}\\p{N}])", "gu") };
}
function lx(s, self) {
  if (!LX) lxInit();
  const txt = String(s == null ? "" : s); let out = "", last = 0, mt; LX.re.lastIndex = 0;
  while ((mt = LX.re.exec(txt))) {
    const v = LX.m.get(mt[0]); out += esc(txt.slice(last, mt.index));
    // nothing links to the box it sits in: in a country's box that includes its own central bank listed as a party
    const own = self && (self.t === v.t && (v.t === "c" ? self.k === v.k : self.n === v.n) || (self.t === "c" && v.t === "e" && P[self.k] && (NET.nodes[v.n].name === P[self.k].cb || NET.nodes[v.n].name === P[self.k].n)));
    out += v && !own ? goLink(v, mt[0]) : esc(mt[0]);
    last = mt.index + mt[0].length;
  }
  return out + esc(txt.slice(last));
}
function wireBox() {
  wireEnt();
  $("#detBody").querySelectorAll("a[data-go]").forEach((a) => { if (a.dataset.w) return; a.dataset.w = "1"; a.addEventListener("click", (e) => { e.preventDefault(); showView(JSON.parse(a.dataset.go)); }); });
}
// Opens a box that belongs to no country or party: nothing on the map stays selected under it.
function lineBox(html, view) {
  tip(null); S.sel = null; S.ent = null;
  $("#detBody").innerHTML = html; openDet(); $("#detBody").scrollTop = 0; wireBox(); pushView(view);
  drawSel(); paint(); drawList();
}

/* ---------- boxes for swap lines, anchor ties, their end points, and single tie lines ---------- */
const swSide = (iso, cbn) => iso === "EMU" ? { bank: "European Central Bank", k: null, place: "Euro area" } : { bank: cbn || (P[iso] && P[iso].cb) || iso, k: P[iso] ? iso : null, place: P[iso] ? P[iso].n : iso };
const curName = (c) => (CUR[c] && CUR[c].name) || { USD: "US dollar", EUR: "Euro", MEX: "Mexican peso", RUB: "Russian ruble", NOK: "Norwegian krone" }[c] || c;
const IRR_FINE = { 1: "No currency of its own, or in a currency union", 2: "Pre-announced peg or currency board", 3: "Pre-announced band no wider than ±2%", 4: "Peg in practice", 5: "Pre-announced crawling peg", 6: "Pre-announced crawling band no wider than ±2%", 7: "Crawling peg in practice", 8: "Crawling band no wider than ±2% in practice", 9: "Pre-announced crawling band wider than ±2%", 10: "Crawling band no wider than ±5% in practice", 11: "Moving band no wider than ±2%", 12: "Managed float", 13: "Free float", 14: "Freely falling", 15: "Dual market, parallel-market figures missing" };
const SW_ABOUT = "A swap line lets one central bank borrow another’s currency on demand, handing over its own as security, and swap back later. The lending bank picks who gets one.";
const AN_ABOUT = "A country whose currency is fixed to, or held in a band around, another currency has to follow the interest-rate moves of the bank that issues it, so a decision taken there changes borrowing costs here. A country that floats is only measured against it.";
function swapTip(i) { const s = D.SW[i], a = swSide(s.provider_iso3, s.provider_cb), b = swSide(s.counterparty_iso3, s.counterparty_cb); return "<b>Swap line</b>: " + esc(a.bank) + " → " + esc(b.bank) + (s.two_way ? " (both ways)" : "") + "<br><span class=m>" + esc(s.amount || "amount not stated") + "</span>"; }
function swapBox(i) {
  const s = D.SW[i], a = swSide(s.provider_iso3, s.provider_cb), b = swSide(s.counterparty_iso3, s.counterparty_cb), rows = [];
  rows.push(["Lent by", esc(a.bank) + (a.k ? " (" + ctryLink(a.k) + ")" : "")]);
  rows.push(["Lent to", esc(b.bank) + (b.k ? " (" + ctryLink(b.k) + ")" : "")]);
  if (s.currencies) rows.push(["Currencies", esc(s.currencies)]);
  rows.push(["Both ways", s.two_way ? "Yes" : "No, or not stated"]);
  rows.push(["Amount", esc(s.amount || "Not stated")]);
  if (s.signed_or_renewed) rows.push(["Signed or renewed", esc(s.signed_or_renewed)]);
  if (s.expires) rows.push(["Runs to", esc(s.expires)]);
  rows.push(["In force", s.status === "active" ? "Yes" : esc(s.status)]);
  const others = D.SW.filter((x, j) => j !== i && swLive(x) && x.provider_iso3 === s.provider_iso3).length;
  lineBox('<div class="hp-k">Swap line between central banks</div><h3>' + esc(a.bank) + ' → ' + esc(b.bank) + '</h3>' +
    '<table class="kv wrap">' + rows.map((x) => '<tr><th>' + x[0] + '</th><td>' + x[1] + '</td></tr>').join("") + '</table>' +
    (s.note ? '<p>' + esc(s.note) + '</p>' : '') +
    '<p class="note">Source: ' + link(s.source_title, s.source_url) + '</p>' +
    '<p class="ldesc">' + esc(SW_ABOUT) + '</p>' +
    (others ? '<p>' + goLink({ t: "hub", h: [s.provider_iso3] }, "Every swap line in force lent by the " + a.bank.replace(/^the /i, "") + " (" + (others + 1) + ")") + '</p>' : ''),
    { t: "sw", i });
}
function anchorTip(k, iss) { const p = P[k], fl = p.f != null && p.f >= 12; return "<b>" + esc(p.n) + "</b>: currency " + (fl ? "floats, measured against the " : "tied to the ") + esc(curName(iss)) + (p.f != null && IRR_FINE[p.f] ? "<br><span class=m>" + esc(IRR_FINE[p.f]) + "</span>" : ""); }
function anchorBox(k, iss) {
  const p = P[k], fl = p.f != null && p.f >= 12, issIso = ISSUER2[iss] || (CUR[iss] && CUR[iss].iss), reg = L.find((x) => x.id === "reg"), rows = [];
  const all = anchorsOf(p.a);
  rows.push(["Central bank", esc(p.cb || "Not named")]);
  rows.push(["Anchor or reference, Dec 2025", all.map((c) => esc(curName(c))).join(", ") + (all.length > 1 ? ' <span class="note">(' + esc(p.a) + ')</span>' : '')]);
  if (p.f != null) rows.push(["How it behaves", esc(IRR_FINE[p.f] || String(p.f))]);
  if (p.f != null && reg) { const r = reg.get(p); rows.push(["Broad class", esc(r && r.v != null ? (reg.classes.find((c) => c[0] === r.v) || [0, reg.other])[1] : reg.other)]); }
  rows.push(["Issued by", issIso === "EMU" ? "European Central Bank" : (issIso && P[issIso] ? esc(P[issIso].cb || "") + " (" + ctryLink(issIso) + ")" : esc(issIso || "Not stated"))]);
  const tiedN = ISOS.filter((x) => P[x].a && anchorsOf(P[x].a).includes(iss)).length;
  lineBox('<div class="hp-k">Tie to an anchor currency</div><h3>' + esc(p.n) + ' → ' + esc(curName(iss)) + '</h3>' +
    '<p class="hp-sub">' + (fl ? 'Its currency floats; its exchange rate is measured against the ' : 'Its currency is pegged to, or held in a band around, the ') + esc(curName(iss)) + '.</p>' +
    '<table class="kv wrap">' + rows.map((x) => '<tr><th>' + x[0] + '</th><td>' + x[1] + '</td></tr>').join("") + '</table>' +
    '<p class="ldesc">' + esc(AN_ABOUT) + '</p>' +
    '<p>' + ctryLink(k, "Open the box for " + p.n) + (tiedN > 1 ? ' · ' + goLink({ t: "hub", h: [iss] }, "Every place tied to the " + curName(iss) + " (" + tiedN + ")") : '') + '</p>' +
    (reg && reg.src ? '<p class="note">Source: ' + esc(reg.src) + '</p>' : ''),
    { t: "an", k, iss });
}
const hubSwaps = (h) => D.SW.map((s, i) => [s, i]).filter(([s]) => swLive(s) && s.provider_iso3 === h);
const hubTied = (h) => ISOS.filter((x) => P[x].a && anchorsOf(P[x].a).includes(h) && P[x].pt);
function hubTip(h) {
  const sw = S.swaps ? hubSwaps(h) : [], an = S.anchors ? hubTied(h) : [], out = [];
  if (sw.length) out.push("<b>" + esc(swSide(h, sw[0][0].provider_cb).bank) + "</b>: lends through " + sw.length + " swap line" + (sw.length === 1 ? "" : "s") + " in force");
  if (an.length) out.push("<b>" + esc(curName(h)) + "</b>: " + an.length + " place" + (an.length === 1 ? "" : "s") + " tied to it");
  return out.join("<br>") || "<b>" + esc(h) + "</b>";
}
function hubBox(hs) {
  const h = [], nsec = hs.reduce((a, x) => a + (hubSwaps(x).length ? 1 : 0) + (hubTied(x).length ? (hubTied(x).some((k) => P[k].f != null && P[k].f >= 12) ? 1 : 0) + (hubTied(x).some((k) => !(P[k].f != null && P[k].f >= 12)) ? 1 : 0) : 0), 0), op = nsec === 1;
  hs.forEach((x) => {
    const sw = hubSwaps(x), an = hubTied(x);
    if (sw.length) {
      const bank = swSide(x, sw[0][0].provider_cb).bank;
      h.push('<div class="hp-k">Swap lines in force</div><h3>Lent by the ' + esc(bank.replace(/^the /i, "")) + '</h3><p>' + sw.length + ' swap line' + (sw.length === 1 ? '' : 's') + ' in force. Click one for its terms and source.</p>');
      h.push(frow({ t: 'Lent to', fn: esc(preview(sw.map(([s]) => swSide(s.counterparty_iso3, s.counterparty_cb).bank), 4)), n: sw.length, open: op, body: '<ul class="says">' + sw.map(([s, i]) => { const b = swSide(s.counterparty_iso3, s.counterparty_cb); return '<li>' + goLink({ t: "sw", i }, b.bank) + (b.k ? ' <span class="note">' + esc(b.place) + '</span>' : '') + ': ' + esc(s.amount || "amount not stated") + (s.two_way ? ', both ways' : '') + '</li>'; }).join("") + '</ul>' }));
    }
    if (an.length) {
      const pegged = an.filter((k) => !(P[k].f != null && P[k].f >= 12)), floats = an.filter((k) => P[k].f != null && P[k].f >= 12);
      h.push('<div class="hp-k">Anchor currency</div><h3>Tied to the ' + esc(curName(x)) + '</h3><p>' + an.length + ' place' + (an.length === 1 ? '' : 's') + ' measure their currency against it, December 2025.</p>');
      const li = (k) => '<li>' + ctryLink(k) + ' <span class="note">' + goLink({ t: "an", k, iss: x }, IRR_FINE[P[k].f] || "how it is tied") + '</span></li>';
      if (pegged.length) { pegged.sort((a, b) => P[a].n.localeCompare(P[b].n)); h.push(frow({ t: 'Pegged or held in a band', fn: esc(preview(pegged.map((k) => P[k].n), 4)), n: pegged.length, open: op, body: '<ul class="says">' + pegged.map(li).join("") + '</ul>' })); }
      if (floats.length) { floats.sort((a, b) => P[a].n.localeCompare(P[b].n)); h.push(frow({ t: 'Floating, measured against it', fn: esc(preview(floats.map((k) => P[k].n), 4)), n: floats.length, open: op, body: '<ul class="says">' + floats.map(li).join("") + '</ul>' })); }
    }
  });
  if (!h.length) h.push('<p class="note">Nothing drawn at this point with the lines switched on now.</p>');
  lineBox(h.join(""), { t: "hub", h: hs });
}
function tieLinks(n, tn, cb) { return NET.links.filter((l) => l.n === n && (tn != null && tn >= 0 ? l.tn === tn : l.tn == null && l.cb === cb)); }
function tieBox(n, tn, cb) {
  const nd = NET.nodes[n], ls = tieLinks(n, tn, cb), far = tn != null && tn >= 0 ? NET.nodes[tn].name : cbName(cb);
  const farLink = tn != null && tn >= 0 ? goLink({ t: "e", n: tn }, far) : cbLink(cb);
  tip(null); S.sel = null; S.ent = n;
  $("#detBody").innerHTML = '<div class="hp-k">Documented ties between two parties</div><h3>' + esc(nd.name) + ' and ' + esc(far) + '</h3>' +
    '<p class="note">Open ' + goLink({ t: "e", n }, nd.name) + ' or ' + farLink + ' for everything else tied to either.</p>' +
    frow({ t: 'Documented ties', fn: esc(preview([...new Set(ls.map((l) => REL_SHORT[l.rel] ? REL_SHORT[l.rel].split(":")[0] : l.rel))], 3)), n: ls.length, open: true, body: '<ul class="says">' + ls.map((l) => srcItem(l, null)).join("") + '</ul>' });
  openDet(); $("#detBody").scrollTop = 0; wireBox(); pushView({ t: "tie", n, tn: tn != null && tn >= 0 ? tn : -1, cb: cb || "" });
  drawSel(); paint(); drawList();
}

/* ---------- moving the map to what was opened ---------- */
// The country's main landmass and the islands near it, so a far-off territory does not zoom the map out to half the world.
const BOUNDS = new Map();
function countryBounds(k) {
  if (BOUNDS.has(k)) return BOUNDS.get(k);
  const polys = [];
  (GEOBY.get(k) || []).forEach((f) => {
    const g = f.geometry; if (!g) return;
    const ps = g.type === "Polygon" ? [g.coordinates] : g.type === "MultiPolygon" ? g.coordinates : [];
    ps.forEach((p) => {
      const ring = p[0]; if (!ring || ring.length < 3) return;
      let a = 0, x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
      for (let i = 0; i < ring.length; i++) { const [x, y] = ring[i], [x2, y2] = ring[(i + 1) % ring.length]; a += x * y2 - x2 * y; if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
      polys.push({ a: Math.abs(a) / 2, b: [x0, y0, x1, y1], c: [(x0 + x1) / 2, (y0 + y1) / 2] });
    });
  });
  let out = null;
  if (polys.length) {
    polys.sort((p, q) => q.a - p.a); const m = polys[0]; out = m.b.slice();
    polys.slice(1).forEach((p) => { if (Math.abs(p.c[0] - m.c[0]) < 25 && Math.abs(p.c[1] - m.c[1]) < 12 && p.a > m.a * 0.002) { out[0] = Math.min(out[0], p.b[0]); out[1] = Math.min(out[1], p.b[1]); out[2] = Math.max(out[2], p.b[2]); out[3] = Math.max(out[3], p.b[3]); } });
  }
  BOUNDS.set(k, out); return out;
}
const mercY = (lat) => { const s = Math.sin(Math.max(-85, Math.min(85, lat)) * Math.PI / 180); return 0.5 - Math.log((1 + s) / (1 - s)) / (4 * Math.PI); };
// The zoom that fits the country in the open space left by the panels and the box, never closer than city level.
function fitZoom(b, padding) {
  const el = map.getContainer(), W = el.clientWidth - padding.left - padding.right - 40, H = el.clientHeight - padding.top - padding.bottom - 30;
  const dx = Math.max(0.3, b[2] - b[0]) / 360, dy = Math.max(0.0008, mercY(b[1]) - mercY(b[3]));
  return Math.max(1, Math.min(6.2, Math.log2(Math.min(Math.max(80, W) / (512 * dx), Math.max(80, H) / (512 * dy)))));
}
function countryNet(k) {
  const ls = linksOfCountry(k); if (!ls.length && k !== "USA") return "";
  const h = ['<div class="hp-h">Outside parties tied to this central bank</div>'];
  REL.forEach((r) => {
    const g = ls.filter((l) => l.rel === r[0]); if (!g.length) return;
    const names = [...new Set(g.map((l) => l.n))];
    h.push(frow({ sw: RELC(r[0]), t: esc(r[1]), fn: esc(preview(names.map((n) => NET.nodes[n].name), 5)), n: names.length,
      body: '<p class="note">' + names.map((n) => '<a href="#" class="ent" data-n="' + n + '">' + esc(NET.nodes[n].name) + '</a>').join(", ") + (g.length !== names.length ? ' <span class="mute">(' + g.length + ' source records)</span>' : '') + '</p><ul class="says">' + g.map((l) => srcItem(l, null)).join("") + (r[0] === "own" && k === "USA" ? '<li>' + esc(USA_OWN.trim()) + '</li>' : '') + '</ul>' }));
  });
  if (k === "USA" && NET.hist && NET.hist.length) { const nc = NET.hist.filter((x) => x.kind === "confirmed").length;
    h.push(frow({ t: 'Who owned the New York Fed at its founding, and its ties to London', fn: nc + ' confirmed, ' + (NET.hist.length - nc) + ' claimed by authors and not confirmed', n: NET.hist.length,
      body: '<ul>' + NET.hist.map((x) => '<li>' + (x.kind === "confirmed" ? '<b>Confirmed:</b> ' : '<b>Claim per author, not confirmed by primary records:</b> ') + esc(x.claim) + ' <span class="note">' + link(x.source_title, x.source_url) + '</span></li>').join("") + '</ul>' })); }
  h.push('<p class="note">Click a name to see everything tied to it on the map (this switches its kinds of tie back on in the box at right, if they are off).</p>');
  return h.join("");
}
function drawNetWin(w) {
  const okR = (l) => !S.netRel.size || S.netRel.has(l.rel);
  const rows = NET.nodes.map((nd, n) => { const ls = linksOfNode(n).filter(okR); return { n, nd, ls, cbs: new Set(ls.filter((l) => l.cb).map((l) => l.cb)).size, rels: [...new Set(ls.map((l) => l.rel))] }; }).filter((r) => r.ls.length).sort((a, b) => b.cbs - a.cbs || b.ls.length - a.ls.length || a.nd.name.localeCompare(b.nd.name));
  const multi = rows.filter((r) => r.cbs > 1), mixed = rows.filter((r) => r.rels.length > 1);
  w.body.innerHTML = '<div style="padding:10px 14px"><p class="mean" style="margin:0 0 8px">' + rows.length + ' parties tied to central banks. ' + multi.length + ' are tied to more than one central bank; ' + mixed.length + ' are tied in more than one way (for example owning shares and also employing former officials). Sorted by how many central banks each is tied to. Click a row to see its ties on the map.</p>' +
    '<table class="all"><colgroup><col style="width:26%"><col style="width:12%"><col style="width:7%">' + REL.map(() => '<col>').join("") + '</colgroup><thead><tr><th>Party</th><th>Based in</th><th>Central banks</th>' + REL.map((r) => '<th title="' + esc(r[1]) + '"><span class="sw" style="display:inline-block;background:' + RELC(r[0]) + '"></span> ' + esc(r[1].split(/[,:]/)[0]) + '</th>').join("") + '</tr></thead><tbody>' +
    rows.map((r) => '<tr class="r' + (S.ent === r.n ? " sel" : "") + '" data-n="' + r.n + '"><td style="white-space:normal;min-width:180px;max-width:340px">' + esc(r.nd.name) + '</td><td style="white-space:normal">' + esc(P[r.nd.iso3] ? P[r.nd.iso3].n : (r.nd.iso3 || "")) + '</td><td>' + r.cbs + '</td>' + REL.map((x) => { const c = r.ls.filter((l) => l.rel === x[0]).length; return '<td>' + (c || '<span class="mute">–</span>') + '</td>'; }).join("") + '</tr>').join("") + '</tbody></table></div>';
  w.body.querySelectorAll("tr.r").forEach((tr) => tr.addEventListener("click", () => selectEntity(+tr.dataset.n)));
  w.foot.textContent = "Counts only the kinds ticked under 'Who owns, pays and pressures central banks' (all kinds when none are ticked). Ties come from the sources linked in each party's box.";
}

/* ---------- paint ---------- */
const SEEN = new Map();
function setP(id, prop, v) { const k = id + "|" + prop, j = JSON.stringify(v); if (SEEN.get(k) === j) return; SEEN.set(k, j); map.setPaintProperty(id, prop, v); }
function setF(id, v) { const k = id + "|f", j = JSON.stringify(v); if (SEEN.get(k) === j) return; SEEN.set(k, j); map.setFilter(id, v); }
// A diagonal stripe tile in the colors of each role a country holds, drawn once per combination.
function stripeImg(idx) {
  const name = idx.length ? "st-" + BASE + "-" + idx.join("_") : "st-blank";
  if (map.hasImage(name)) return name;
  const n = Math.max(1, idx.length), band = 5, T = band * n, cv = document.createElement("canvas"); cv.width = cv.height = T;
  const g = cv.getContext("2d");
  for (let x = 0; x < T; x++) for (let y = 0; y < T; y++) { if (!idx.length) continue; g.fillStyle = CATC[idx[Math.floor(((x + y) % T) / band)]]; g.fillRect(x, y, 1, 1); }
  map.addImage(name, { width: T, height: T, data: g.getImageData(0, 0, T, T).data });
  return name;
}
const stripeCss = (idx) => "repeating-linear-gradient(135deg," + idx.map((i, j) => CATC[i] + " " + (j * 4) + "px," + CATC[i] + " " + ((j + 1) * 4) + "px").join(",") + ")";
function paint() {
  if (!map.getLayer("c-fill")) return;
  const l = layer(), d = l.kind === "seq" ? dom(l) : null, m = ["match", ["get", "iso3"]];
  ISOS.forEach((k) => { m.push(k, colorOf(l, l.get(P[k], S.year), d, k)); });
  m.push(NODATA);
  setP("c-fill", "fill-color", m);
  setP("c-dots", "circle-color", m);
  // countries holding several roles in an open pattern: striped over their first color; small places get a ring in the second
  const multi = [];
  if (l.pat) ISOS.forEach((k) => { const idx = rolesOf(l.get(P[k], S.year)).map((x) => l.classes.findIndex((c) => c[0] === x)).filter((i) => i >= 0); if (idx.length > 1) multi.push([k, idx]); });
  setF("c-stripe", ["in", ["get", "iso3"], ["literal", multi.map((x) => x[0])]]);
  setP("c-stripe", "fill-pattern", multi.length ? ["match", ["get", "iso3"], ...multi.flatMap(([k, idx]) => [k, stripeImg(idx)]), "st-blank"] : "st-blank");
  setP("c-stripe", "fill-opacity", multi.length && S.fillOn ? ["interpolate", ["linear"], ["zoom"], 0, 0.9, 5, 0.75, 8, 0.5] : 0);
  setP("c-dots", "circle-stroke-color", multi.length ? ["match", ["get", "iso3"], ...multi.flatMap(([k, idx]) => [k, CATC[idx[1]]]), "#0a0a0a"] : "#0a0a0a");
  setP("c-dots", "circle-stroke-width", multi.length ? ["match", ["get", "iso3"], ...multi.map((x) => x[0]).flatMap((k) => [k, 2.6]), 0.8] : 0.8);
  const plain = S.layer === "none" || !S.fillOn;
  setP("c-fill", "fill-opacity", plain ? 0 : ["interpolate", ["linear"], ["zoom"], 0, 0.82, 5, 0.7, 8, 0.45]);
  setP("c-dots", "circle-opacity", plain ? 0 : 1); setP("c-dots", "circle-stroke-opacity", plain ? 0 : 1);
  setP("c-line", "line-opacity", plain ? 0.25 : 0.8);
  const sel = S.sel ? [S.sel] : [], grp = S.sel && P[S.sel] && P[S.sel].u ? (D.UM[P[S.sel].u] || []).filter((x) => x !== S.sel) : [];
  setF("c-sel", ["in", ["get", "iso3"], ["literal", sel]]);
  setF("c-grp", ["in", ["get", "iso3"], ["literal", grp]]);
  drawLinks(); drawNet(); drawPattern();
}

/* ---------- the key ---------- */
/* ---------- the box at right: who each bank answers to, and the patterns behind the scenes ---------- */
const SIDE_GROUPS = ["Who owns, pays and pressures central banks", "Patterns behind the scenes", "Suspected patterns"];
const sideLayer = (id) => { const l = L.find((x) => x.id === id); return !!l && SIDE_GROUPS.includes(l.group); };
const ALLREL = () => new Set(REL.map((r) => r[0]));
const REL_SHORT = { own: "Who owns it: shareholders and governance seats", corrupt: "Paid, bribed, or got money, favors or leaks from it", people: "Shares its people: revolving door, board seats, forum members", inst: "Belongs to the same institutions: BIS, Financial Stability Board", control: "Pressured, fired, prosecuted or froze its money", service: "Other ties: named in a case, prints its money, audits or manages funds", account: "Investigated, charged or tried its officials" };
function clearCache() { CACHE_V.clear(); CACHE_D.clear(); NETVIS = null; }
function setNet(on) { S.net = !!on; if (!S.net && S.ent != null) { S.ent = null; $("#det").classList.remove("open"); } }
const isPat = (id) => { const l = L.find((x) => x.id === id); return !!l && (l.group === "Patterns behind the scenes" || l.group === "Suspected patterns"); };
// Ticking kinds draws the parties and their tie lines; S.netDraw is off only while a pattern is open.
// The switch beside Tick all colors the countries by the ticked ties; off, they keep the color chosen at left.
function syncNet() {
  setNet(S.netDraw && S.netRel.size > 0);
  if (S.netFill && S.netRel.size) S.layer = netColorLayer();
  else if (S.layer === "tiesSel" || S.layer === "own") S.layer = S.mainLayer || "all";
}
// Ticking a kind or switching either one on while a pattern is open closes the pattern, so what was asked for shows.
function leavePattern() { if (isPat(S.layer)) { S.layer = S.mainLayer || "all"; S.netDraw = true; buildSide(); } }
// What colors the countries while kinds are ticked: the owner type when only ownership is ticked, otherwise the count of ticked ties.
function netColorLayer() { return S.netRel.size === 1 && S.netRel.has("own") ? "own" : "tiesSel"; }
function applyNet() {
  clearCache();
  syncNet(); syncSelect(); update();
}
let netTimer = 0;
function applySoon() { markSide(); clearTimeout(netTimer); netTimer = setTimeout(applyNet, 30); }
function toggleKind(k) { leavePattern(); if (S.netRel.has(k)) S.netRel.delete(k); else S.netRel.add(k); NETVIS = null; applySoon(); }
function setKinds(set) { leavePattern(); S.netRel = set; if (!set.size) { S.netMin = 1; S.netCb = ""; } NETVIS = null; applySoon(); }
function choosePattern(id) {
  // a pattern draws its own lines, so the parties and ties step aside while it is open and come back when it closes
  if (S.layer === id) { S.layer = S.mainLayer || "all"; S.netDraw = S.preDraw; S.netFill = S.preFill; syncNet(); }
  else { if (!isPat(S.layer)) { S.preDraw = S.netDraw; S.preFill = S.netFill; } S.netDraw = false; S.netFill = false; S.layer = id; setNet(false); }
  clearCache();
  syncSelect(); const sc = sideScroll(); buildSide(); sideScroll(sc); update();
}
function syncSelect() { const sel = $("#layer"); if (sel) sel.value = sideLayer(S.layer) ? "" : S.layer; }
function showAllTies() { if (!S.net) setKinds(ALLREL()); }
const relSw = (kind) => '<span class="sw ' + (RELDASH[kind] ? 'dash" style="border-top-style:' + (RELDASH[kind] === "dot" ? "dotted" : "dashed") + ';border-color:' : 'ln" style="background:') + RELC(kind) + '"></span>';
// Round 84: the key sits in a pull-down with a short title, pulled up when the map opens.
function sideKey() {
  if (!S.netRel.size) return '<p class="note" style="margin:4px 0 2px">Nothing ticked: no parties are drawn.</p>';
  if (!S.netDraw && !S.netFill) return '<p class="note" style="margin:4px 0 2px">A pattern is open, so the parties step aside. Tick a kind of tie to bring them back.</p>';
  const l = L.find((x) => x.id === S.layer), own = S.layer === "own";
  let h = '<details class="skey" id="skey"' + (S.keyOpen ? ' open' : '') + '><summary>What the map shows</summary><div class="kb">';
  if (!S.netFill) h += '';
  else if (own) h += '<p class="ldesc"><b>Countries</b> are colored by the type of owners their central bank has (key at left).</p>';
  else { const d = dom(l), r = ramp(); h += '<p class="ldesc"><b>Countries</b> are shaded by how many ties of the ticked kinds their central bank has: from ' + fmt(d[0], 0) + ' (dark) to ' + fmt(d[1], 0) + ' (light). Dark grey: none found.</p><div class="ramp">' + r.map((c) => '<span style="background:' + c + '"></span>').join("") + '</div>'; }
  if (!S.netDraw) return h + '</div></details>';
  h += '<p class="ldesc" style="margin-top:6px"><b>Diamonds</b> are the outside parties at their head offices, colored by their main kind of tie; larger ones are tied to more central banks. Each stays on its spot at every zoom. Parties in one city sit a few kilometers apart, so zoom in to separate them, or click a stack to pick from a list.</p>';
  h += '<p class="ldesc"><b>Lines</b> join each party to each central bank it is tied to, one line per pair, colored by the main kind of tie between them. Point at a diamond to light up its ties, and at a country to light up where its lines go. Click a diamond or a country, then click one of its lit lines for the sources behind it.</p>';
  h += '<p class="ldesc"><b>Faint grey diamonds</b> are the parties the ticks and the filter leave out. They are small and dim so the ticked kinds stand out, but they are still there to click: clicking one switches its kinds of tie back on and opens it.</p></div></details>';
  return h;
}
// Only an open section's contents scroll (the titles stay on screen), so keep each section's place across a rebuild.
// Opening one list folds the other two, so the open one gets the room and the three titles stay in view.
function openSide(g, on) { if (on) SIDE_GROUPS.forEach((x) => { S.sideOpen[x] = x === g; }); else S.sideOpen[g] = false; }
function sideScroll(set) {
  const els = [...document.querySelectorAll("#sideBody .sgrp")];
  if (!set) { const o = {}; els.forEach((g) => { const b = g.querySelector(".sbody"); if (b) o[g.dataset.g] = b.scrollTop; }); return o; }
  els.forEach((g) => { const b = g.querySelector(".sbody"); if (b && set[g.dataset.g] != null) b.scrollTop = set[g.dataset.g]; });
}
function buildSide() {
  const open = (g) => !!S.sideOpen[g];
  // Round 84: each kind counts the parties tied that way, the same thing every box counts.
  const counts = {}; { const seen = {}; NET.links.forEach((x) => { const s = seen[x.rel] || (seen[x.rel] = new Set()); s.add(x.n); if (x.tn != null) s.add(x.tn); }); Object.keys(seen).forEach((k) => { counts[k] = seen[k].size; }); }
  const ans = '<p class="ldesc">The outside people, companies, governments and bodies tied to central banks: their shareholders, those who bribed them or were paid by them, firms that hired their officials, governments that pressured them or froze their money, and others. Tick one or more kinds of tie to draw those parties and their lines. A tie is not by itself an accusation.</p>' +
    '<div class="sbtns" style="margin-top:8px"><button type="button" class="btn" data-k="all">Tick all</button><button type="button" class="btn" data-k="none">Clear</button>' +
    '<label class="chk" title="Shade each country by how many ties of the ticked kinds its central bank has. Off: the countries keep the color chosen at left."><input type="checkbox" id="netFill"' + (S.netFill ? ' checked' : '') + '> Color countries by these ties</label></div>' +
    '<div class="sopts"><label class="chk" title="Clear the colors from every country, here and at left, so only the diamonds and lines show."><input type="checkbox" class="noFill"' + (S.fillOn ? '' : ' checked') + '> Hide all country colors: diamonds and lines only</label></div>' +
    REL.map((r) => '<label class="srow' + (S.netRel.has(r[0]) ? ' on' : '') + '" title="' + esc(REL_DESC[r[0]]) + '"><input type="checkbox" data-kind="' + r[0] + '"' + (S.netRel.has(r[0]) ? ' checked' : '') + '>' + relSw(r[0]) + '<span>' + esc(REL_SHORT[r[0]]) + '</span><span class="n">' + (counts[r[0]] || 0) + '</span></label>').join("") +
    '<div class="psec">Filter by connections with central banks</div>' +
    '<label class="flt"><span>Tied to at least <b id="netMinV">' + S.netMin + '</b> central bank<span id="netMinS">' + (S.netMin === 1 ? '' : 's') + '</span></span><input type="range" id="netMin" min="1" max="1" step="1" value="' + S.netMin + '"></label>' +
    '<label class="flt"><span>Tied to this central bank</span><select id="netCb"><option value="">Any central bank</option>' + cbChoices() + '</select></label>' +
    '<p class="note" id="netCnt" style="margin:4px 0 8px"></p>' +
    '<div id="sideKey">' + sideKey() + '</div>';
  const pats = '<p class="ldesc">Pick one to color the countries by their role in it and draw its connections. What it shows opens under its row. Click it again to close it and turn it off.</p>' +
    L.filter((l) => l.group === "Patterns behind the scenes").map((l) => '<button type="button" class="srow' + (S.layer === l.id ? ' on' : '') + '" data-pat="' + l.id + '" title="' + (S.layer === l.id ? 'Showing on the map. Click to close it' : 'Open it in its own box and color the map by it') + '"><span class="sw" style="background:var(--accent-hi);opacity:.75"></span><span>' + esc(l.label) + '</span><span class="arr">' + (S.layer === l.id ? "×" : "›") + '</span></button>').join("");
  const sus = '<p class="ldesc">Structures that researchers, reporters and inquiries describe as emerging or probable, and that are <b>not established</b>. Nothing here is a finding of this map. Each one says what is documented, exactly where the evidence stops and who doubts it, and the record or release that would settle it. Pick one to color the countries by their part in it. A country colored here is not accused of anything.</p>' +
    (L.filter((l) => l.group === "Suspected patterns").length ? "" : '<p class="note">None are filed yet.</p>') +
    L.filter((l) => l.group === "Suspected patterns").map((l) => '<button type="button" class="srow' + (S.layer === l.id ? ' on' : '') + '" data-pat="' + l.id + '" title="' + (S.layer === l.id ? 'Showing on the map. Click to close it' : 'Open it in its own box and color the map by it') + '"><span class="sw" style="background:var(--accent-hi);opacity:.45"></span><span>' + esc(l.label) + '</span><span class="arr">' + (S.layer === l.id ? "×" : "›") + '</span></button>').join("");
  const body = { "Who owns, pays and pressures central banks": ans, "Patterns behind the scenes": pats, "Suspected patterns": sus };
  $("#sideBody").innerHTML = SIDE_GROUPS.map((g) => '<div class="sgrp' + (open(g) ? '' : ' min') + '" data-g="' + esc(g) + '"><button type="button" class="shead" aria-expanded="' + open(g) + '">' + esc(g) + (g === SIDE_GROUPS[0] ? '' : ' <span class="cnt">' + L.filter((l) => l.group === g).length + '</span>') + '<span class="arr">' + (open(g) ? "▴" : "▾") + '</span></button><div class="sbody">' + body[g] + '</div></div>').join("");
  $("#sideBody").querySelectorAll(".shead").forEach((b) => b.addEventListener("click", () => { const g = b.parentNode.dataset.g, sc = sideScroll(); openSide(g, !S.sideOpen[g]); buildSide(); sideScroll(sc); }));
  $("#sideBody").querySelectorAll("[data-kind]").forEach((c) => c.addEventListener("change", () => toggleKind(c.dataset.kind)));
  const nf = $("#netFill");
  if (nf) nf.addEventListener("change", () => { const on = nf.checked; if (on) { leavePattern(); if (isPat(S.layer)) S.layer = S.mainLayer || "all"; if (!S.fillOn) setFillOn(true); } S.netFill = on; if (S.netFill && !S.netRel.size) S.netRel = ALLREL(); NETVIS = null; applySoon(); });
  wireNoFill($("#sideBody"));
  wireKey();
  const nm = $("#netMin"), nc = $("#netCb");
  if (nm) nm.addEventListener("input", () => { if (!S.netRel.size) S.netRel = ALLREL(); S.netMin = +nm.value; NETVIS = null; applySoon(); });
  if (nc) { nc.value = S.netCb; nc.addEventListener("change", () => { if (!S.netRel.size) S.netRel = ALLREL(); S.netCb = nc.value; NETVIS = null; applySoon(); }); }
  syncNetFilter();
  $("#sideBody").querySelectorAll("[data-k]").forEach((b) => b.addEventListener("click", () => setKinds(b.dataset.k === "all" ? ALLREL() : new Set())));
  $("#sideBody").querySelectorAll("[data-pat]").forEach((b) => b.addEventListener("click", () => patRow(b.dataset.pat)));
}
function cbChoices() {
  const keys = [...new Set(NET.links.filter((l) => l.cb).map((l) => l.cb))];
  return keys.map((k) => [k, cbName(k)]).sort((a, b) => (P[a[0]] ? P[a[0]].n : a[1]).localeCompare(P[b[0]] ? P[b[0]].n : b[1])).map(([k, n]) => '<option value="' + esc(k) + '">' + esc(P[k] ? P[k].n + ": " + (P[k].cb || n) : n) + '</option>').join("");
}
function syncNetFilter() {
  const nm = $("#netMin"); if (!nm) return;
  const on = S.netRel.size > 0, v = on ? netVis() : { vis: new Set(), max: 1, total: 0 };
  nm.max = Math.max(v.max, S.netMin); nm.value = S.netMin;
  $("#netMinV").textContent = S.netMin; $("#netMinS").textContent = S.netMin === 1 ? "" : "s";
  const nc = $("#netCb"); if (nc) nc.value = S.netCb;
  const c = $("#netCnt"); if (c) c.textContent = on ? v.vis.size + " of " + v.total + " parties shown. The most connected is tied to " + v.max + " central banks." : "Moving this ticks every kind of tie above.";
}
function markSide() {
  syncNetFilter();
  $("#sideBody").querySelectorAll("[data-kind]").forEach((c) => { c.checked = S.netRel.has(c.dataset.kind); c.parentNode.classList.toggle("on", c.checked); });
  { const c = $("#netFill"); if (c) c.checked = S.netFill; }
  document.querySelectorAll(".noFill").forEach((c) => { c.checked = !S.fillOn; });
  $("#sideBody").querySelectorAll("[data-pat]").forEach((b) => b.classList.toggle("on", b.dataset.pat === S.layer));
  const k = $("#sideKey"); if (k) { k.innerHTML = sideKey(); wireKey(); }
}
function wireKey() { const d = $("#skey"); if (d && !d.dataset.w) { d.dataset.w = "1"; d.addEventListener("toggle", () => { S.keyOpen = d.open; }); } }
// Round 84: one switch, shown at left and in the box at right, clears every country's color and
// outline highlight so only the diamonds and lines show. Both copies always agree.
function setFillOn(v) { S.fillOn = v; if (!v && S.netFill) { S.netFill = false; syncNet(); clearCache(); } document.querySelectorAll(".noFill").forEach((c) => { c.checked = !v; }); const nf = $("#netFill"); if (nf) nf.checked = S.netFill; tip(null); HC = undefined; hoverCountry(null); update(); }
function wireNoFill(root) { root.querySelectorAll(".noFill").forEach((c) => { if (c.dataset.w) return; c.dataset.w = "1"; c.addEventListener("change", () => setFillOn(!c.checked)); }); }
// The index: every party, person, case, event, pattern, layer and chart on the map.
let IDX = null, IDXL = "";
const fold = (s) => String(s || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
function indexItems() {
  if (IDX) return IDX;
  const o = [], where = (k) => P[k] ? P[k].n : (k === "EMU" ? "Euro area" : (D.UM[k] ? k : k));
  const firstPlace = (k) => P[k] ? k : (D.UM[k] && D.UM[k][0]) || (k === "EMU" ? D.UM.ECB[0] : null);
  L.forEach((l) => { if (l.group === "Patterns behind the scenes") o.push({ n: l.label, t: "Pattern", s: l.desc, go: () => openPattern(l.id) }); else if (l.group === "Suspected patterns") o.push({ n: l.label, t: "Suspected pattern", s: l.desc, go: () => openPattern(l.id) }); else if (l.id !== "tiesSel" && !SIDE_GROUPS.includes(l.group)) o.push({ n: l.label.trim(), t: "Map color", s: l.desc, go: () => { if (isPat(S.layer)) S.netDraw = S.preDraw; S.layer = S.mainLayer = l.id; S.netFill = false; syncNet(); clearCache(); syncSelect(); buildSide(); update(); } }); });
  CHARTS.forEach((c) => o.push({ n: c[1], t: "Chart", s: "", go: () => openWin(c[0]) }));
  ISOS.forEach((k) => { if (P[k].cb) o.push({ n: P[k].cb, t: "Central bank", s: P[k].n, sub: P[k].n, go: () => select(k, true) }); });
  NET.nodes.forEach((nd, i) => { o.push({ n: nd.name, t: "Party", sub: [nd.city, P[nd.iso3] ? P[nd.iso3].n : ""].filter(Boolean).join(", "), s: nd.type || "", go: () => selectEntity(i) }); });
  const seen = new Set();
  const person = (rec, tag, k) => String(rec.people || "").replace(/\([^)]*\)/g, "").split(";").forEach((pc) => { const nm = pc.trim(); if (nm.length < 4 || nm.split(" ").length < 2 || /\b(staff|none|unnamed|named in|board|members|officials?|officer|manager|directors?)\b/i.test(nm)) return; const key = nm + "|" + k; if (seen.has(key)) return; seen.add(key); const pl = firstPlace(k); o.push({ n: nm, t: "Person", sub: tag + ", " + where(k), s: rec.summary, go: () => { const j = NET.nodes.findIndex((x) => x.name === nm); if (j >= 0 && NET.nodes[j].ll) selectEntity(j); else if (pl) select(pl, true); } }); });
  D.CC.forEach((c) => { const pl = firstPlace(c.iso3); o.push({ n: c.central_bank + ": " + c.category + ", " + c.years, t: "Case", sub: c.status, s: c.summary + " " + c.people, go: () => { if (pl) select(pl, true); } }); person(c, "case", c.iso3); });
  D.RD.forEach((c) => person(c, "career move", c.iso3));
  D.EV.forEach((e) => { const pl = firstPlace(e.iso3); o.push({ n: where(e.iso3) + ": " + e.kind + ", " + e.date, t: "Event", s: e.summary, go: () => { if (pl) select(pl, true); } }); });
  o.forEach((x) => { x.f = fold(x.n); x.a = fold(x.n + " " + (x.sub || "") + " " + (x.s || "")); });
  o.sort((a, b) => a.f.localeCompare(b.f));
  IDX = o; return o;
}
// Round 83: the box used to open at once over the middle of the screen, so a reader could not see
// that the map behind it had changed to the pattern. Now the box closes, the map turns to the
// pattern and moves the whole world into the space above where the box will sit, and only then
// does the box open, low and shorter, with the map still in view above it.
const PAT_BOX_H = "min(44vh, 470px)";
let PAT_T = 0;
function openPattern(id) {
  openSide(id.indexOf("sus_") === 0 ? "Suspected patterns" : "Patterns behind the scenes", true);
  if (S.layer !== id) choosePattern(id); else buildSide();
  const el = $("#det"); el.classList.remove("open"); tip(null);
  clearTimeout(PAT_T);
  let wait = 250;
  try {
    const fb = freeBox(), boxH = DET.sized ? el.getBoundingClientRect().height || innerHeight * 0.44 : Math.min(innerHeight * 0.44, 470), bottom = Math.max(0, boxH + 40);
    const avail = Math.max(200, Math.min(fb.H - bottom - 20, fb.fw - 20));
    const padding = { left: fb.L, right: fb.R, top: 8, bottom };
    if (proj === "globe") map.flyTo({ center: [12, 20], zoom: Math.max(0.2, Math.log2(0.86 * avail * Math.PI / 512)), padding, duration: 900 });
    else map.flyTo({ center: [10, 22], zoom: Math.max(0, Math.log2(Math.min(fb.fw - 20, avail * 1.55) / 512)), padding, duration: 900 });
    wait = 1250;
  } catch (e) {}
  PAT_T = setTimeout(() => { if (S.layer === id) patBox(id); }, wait);
}
// A pattern's row at right: opens its box; clicking the row of the pattern already open closes it.
function patRow(id) { if (S.layer === id) { choosePattern(id); const cur = HIST.list[HIST.i]; if (cur && cur.t === "pat") $("#detX").click(); } else openPattern(id); }
function drawIndex() {
  const box = $("#ilist"); if (!box) return;
  const q = fold($("#idxq").value).trim(), items = indexItems();
  const hit = q ? items.filter((x) => q.split(/\s+/).every((w) => x.a.includes(w))).sort((a, b) => (b.f.includes(q) - a.f.includes(q))) : IDXL ? items.filter((x) => x.f.charAt(0) === IDXL.toLowerCase()) : items;
  const cap = 200, show = hit.slice(0, cap);
  box.innerHTML = '<p class="note" style="margin:4px 0">' + hit.length + ' entr' + (hit.length === 1 ? 'y' : 'ies') + (hit.length > cap ? '. Showing the first ' + cap + '; type or pick a letter to narrow it.' : '.') + '</p>' + show.map((x, i) => '<div class="ii" data-i="' + i + '"><span class="iin">' + esc(x.n) + (x.sub ? ' <span class="iis">' + esc(x.sub) + '</span>' : '') + '</span><span class="iit">' + esc(x.t) + '</span></div>').join("");
  box.querySelectorAll(".ii").forEach((el) => el.addEventListener("click", () => show[+el.dataset.i].go()));
  document.querySelectorAll("#ibar .ib2").forEach((b) => b.classList.toggle("on", b.dataset.l === IDXL));
}
function buildKey() {
  const groups = [...new Set(L.map((l) => l.group))].filter((g) => !SIDE_GROUPS.includes(g));
  $("#keyBody").innerHTML =
    '<div class="psec" style="margin-top:0">Color the countries by</div>' +
    '<select id="layer" aria-label="What to color the countries by">' + groups.map((g) => '<optgroup label="' + esc(g) + '">' + L.filter((l) => l.group === g).map((l) => '<option value="' + l.id + '">' + esc(l.label.trim()) + '</option>').join("") + '</optgroup>').join("") + '<option value="" disabled hidden>Chosen in the box at right</option></select>' +
    '<div class="lrow"><label class="chk"><input type="checkbox" class="noFill"' + (S.fillOn ? '' : ' checked') + '> Hide all country colors: diamonds and lines only</label><button type="button" class="ib" data-i="fillI" title="What is this?" aria-label="About hiding the country colors">i</button></div>' +
    '<div class="ipop" id="fillI">Tick this to clear the colors and highlights from every country so the diamonds, lines and their end points are easier to see and click. The same switch sits in the box at right. While it is ticked, clicking a country does nothing; open a country from Find a place below, or from a link in any box.</div>' +
    '<div id="ldesc"></div><div id="legend"></div><div id="yrs"></div>' +
    '<div class="psec">Lines</div>' +
    '<div class="lrow"><label class="chk"><input type="checkbox" id="swOn"> Swap lines between central banks</label><button type="button" class="ib" data-i="swI" title="What is this?" aria-label="About swap lines">i</button></div>' +
    '<div class="ipop" id="swI">A swap line lets one central bank borrow another\'s currency on demand, handing over its own as security, and swap back later. The lending bank picks who gets one. The Federal Reserve keeps standing lines with five central banks (Canada, England, Japan, the ECB, Switzerland); in a dollar shortage they can get dollars and others cannot. Lines in force are drawn; lapsed ones are listed in each country\'s box.</div><div id="swLeg"></div>' +
    '<div class="lrow"><label class="chk"><input type="checkbox" id="anOn"> Ties to anchor currencies</label><button type="button" class="ib" data-i="anI" title="What is this?" aria-label="About anchor ties">i</button></div>' +
    '<div class="ipop" id="anI">Many countries hold their currency fixed to, or within a band of, another one. To keep it there, their central bank has to follow the interest-rate moves of the bank that issues the anchor, so a decision in Washington or Frankfurt changes borrowing costs in their country. Solid lines: pegged or held in a band. Dashed: the country floats, but its rate is measured against that currency.</div><div id="anLeg"></div>' +
    '<div class="psec">Find a place</div><input id="find" type="search" placeholder="Country or central bank"><div id="plist" class="scroll"></div>' +
    '<div class="psec">Index</div><input id="idxq" type="search" placeholder="Search parties, people, cases, patterns"><div id="ibar"></div><div id="ilist" class="scroll"></div>';
  $("#layer").value = sideLayer(S.layer) ? "" : S.layer;
  $("#layer").addEventListener("change", (e) => { if (isPat(S.layer)) S.netDraw = S.preDraw; S.layer = S.mainLayer = e.target.value; S.netFill = false; syncNet(); clearCache(); if ($("#sideBody")) buildSide(); update(); });
  wireNoFill($("#keyBody"));
  $("#swOn").addEventListener("change", (e) => { S.swaps = e.target.checked; update(); });
  $("#anOn").addEventListener("change", (e) => { S.anchors = e.target.checked; update(); });
  $("#keyBody").querySelectorAll(".ib").forEach((b) => b.addEventListener("click", () => { const el = $("#" + b.dataset.i); el.classList.toggle("open"); b.classList.toggle("on", el.classList.contains("open")); }));
  $("#find").addEventListener("input", (e) => { S.q = e.target.value.toLowerCase(); drawList(); });
  $("#idxq").addEventListener("input", () => { IDXL = ""; drawIndex(); });
  $("#ibar").innerHTML = "ABCDEFGHIJKLMNOPQRSTUVWXYZ".split("").map((c) => '<button type="button" class="ib2" data-l="' + c + '">' + c + '</button>').join("");
  $("#ibar").querySelectorAll("[data-l]").forEach((b) => b.addEventListener("click", () => { IDXL = IDXL === b.dataset.l ? "" : b.dataset.l; $("#idxq").value = ""; drawIndex(); }));
  drawIndex();
}
function susExtra(pt) {
  const h = [];
  // One readable rundown, not four stacked headings. `body` carries the whole
  // explanation: what it is, what is documented, where the evidence stops and
  // who disagrees, and what would settle it. The older four fields are kept in
  // the data and shown only for an entry that has no body yet.
  if (pt.body) h.push(pt.body.split(/\n\s*\n/).map((p) => '<p class="ldesc">' + lx(p.trim()) + '</p>').join(""));
  else {
    if (pt.summary) h.push('<p class="ldesc">' + lx(pt.summary) + '</p>');
    if (pt.established) h.push('<p class="ldesc">' + lx(pt.established) + '</p>');
    if (pt.not_established) h.push('<p class="ldesc">' + lx(pt.not_established) + '</p>');
    if (pt.test) h.push('<p class="ldesc">' + lx(pt.test) + '</p>');
  }
  if (pt.confirmed_by && pt.confirmed_by.length) h.push('<p class="lsrc">Sources: ' + pt.confirmed_by.map((c) => link(c.title, c.url)).join(" \u00b7 ") + '</p>');
  return h.join("");
}
function patExtra(pt) {
  const h = [];
  if (pt.implications) h.push('<div class="psec">What this means</div><p class="ldesc">' + lx(pt.implications) + '</p>');
  if (pt.series && pt.series.length) {
    const s = pt.series, mx = Math.max(...s.map((x) => x.value), 1), W = 300, H = 70, bw = W / s.length;
    h.push('<div class="psec">' + esc(s[0].label || "Count per year") + '</div><svg viewBox="0 0 ' + W + ' ' + (H + 14) + '" style="width:100%;display:block">' + s.map((x, i) => '<rect x="' + (i * bw + 0.5).toFixed(1) + '" y="' + (H - H * x.value / mx).toFixed(1) + '" width="' + Math.max(1, bw - 1).toFixed(1) + '" height="' + (H * x.value / mx).toFixed(1) + '" rx="1" fill="var(--accent-hi)"><title>' + x.year + ': ' + x.value + '</title></rect>').join("") + '<text x="0" y="' + (H + 12) + '" fill="#a99a78" font-size="10">' + s[0].year + '</text><text x="' + W + '" y="' + (H + 12) + '" text-anchor="end" fill="#a99a78" font-size="10">' + s[s.length - 1].year + '</text></svg>' + (pt.series_note ? '<p class="lsrc">' + esc(pt.series_note) + '</p>' : ''));
  }
  if (pt.links && pt.links.length) h.push(frow({ t: 'Connections drawn', fn: esc(preview(pt.links.map((k) => k.from + ' → ' + k.to), 3)), n: pt.links.length, body: pt.links.map((k) => '<div class="lg" style="display:block">' + lx(k.from) + ' → ' + lx(k.to) + (k.label ? ': ' + lx(k.label) : '') + (k.years ? ' <span class="n">' + esc(k.years) + '</span>' : '') + '</div>').join("") }));
  if (pt.timeline && pt.timeline.length) { const tl = pt.timeline.slice().sort((x, y) => x.year - y.year); h.push(frow({ t: 'Timeline', fn: tl[0].year + (tl.length > 1 ? '–' + tl[tl.length - 1].year : ''), n: tl.length, body: tl.map((t) => '<div class="lg" style="display:block"><b>' + t.year + '</b> ' + lx(t.event) + (t.source_url ? ' <a href="' + esc(t.source_url) + '" target="_blank" rel="noopener">source</a>' : '') + '</div>').join("") })); }
  if (pt.claims_per_author && pt.claims_per_author.length) h.push(frow({ t: 'Claims by authors, not confirmed', fn: esc(preview([...new Set(pt.claims_per_author.map((c) => c.author_work).filter(Boolean))], 3)), n: pt.claims_per_author.length, body: pt.claims_per_author.map((c) => '<div class="lg" style="display:block">' + lx(c.claim) + ' <span class="n">' + link(c.author_work, c.url) + '</span></div>').join("") }));
  if (pt.uncertain) h.push('<p class="lsrc" style="margin-top:6px"><b>Unproven:</b> ' + lx(pt.uncertain) + '</p>');
  if (pt.confirmed_by && pt.confirmed_by.length) h.push('<p class="lsrc">Sources: ' + pt.confirmed_by.map((c) => link(c.title, c.url)).join(" · ") + '</p>');
  return h.join("");
}
const KEYINFO = {
  own: { listed: "Private investors hold shares in the central bank, and those shares trade on a stock exchange.", private: "Private banks or people hold shares in the central bank, but the shares do not trade on an exchange.", mixed: "The statute or annual report names shareholders other than the state. The box gives the terms.", __other: "Every owner found is the state. No private shareholder was found in the bank's statute or reports." },
  arr: { union: "Several countries share one central bank and one currency.", guarantee: "A foreign treasury promises that the currency can be converted at a set rate, under an agreement.", foreign: "The country uses another country's currency as its own money.", board: "By law, money issued must be backed by a foreign currency at a fixed rate, which leaves the bank little room to set policy.", __other: "The country has its own currency and its own central bank." },
  reg: { 1: "The currency is fixed to another, or run by a currency board, or the country has no currency of its own.", 2: "The rate moves slowly along a set path, or stays in a band of up to 2%.", 3: "The rate moves in a wider band, or the central bank steers a float by buying and selling.", 4: "The market sets the rate, with little central bank action.", __other: "Inflation above 40% a year makes the rate fall freely, or an official rate and a street rate exist side by side, so the regime cannot be placed." },
  anc: { USD: "The exchange rate is held to, or measured against, the US dollar.", EUR: "The exchange rate is held to, or measured against, the euro.", one: "The exchange rate is held to, or measured against, one other currency, such as the rand, rupee, Australian or Singapore dollar, renminbi or Swiss franc.", two: "The exchange rate is measured against two currencies or a basket.", __other: "The source lists no anchor for this currency. For Russia and 19 others it prints n.a. These countries have no anchor line, though others may anchor to them." } };
function infoOf(l, c) {
  if (l.pat) return c[0] === "__other" ? "In this pattern, in a role other than the ones named above. Its box says which." : ((l.pat.role_info || {})[c[0]] || "");
  return (KEYINFO[l.id] || {})[c[0]] || "";
}
const lgRow = (col, label, n, info) => '<div class="lg"><span class="sw" style="background:' + col + (col === NODATA ? ';outline:1px solid #555' : '') + '"></span><span class="lgt">' + esc(label) + '</span><span class="n">' + n + '</span>' + (info ? '<button type="button" class="ib" title="What is this?" aria-label="About ' + esc(label) + '">i</button>' : '') + '</div>' + (info ? '<div class="ipop">' + esc(info) + '</div>' : '');
function drawLegend() {
  const l = layer();
  if (l.id === "none") { $("#ldesc").innerHTML = '<p class="ldesc">' + esc(l.desc) + '</p>'; $("#legend").innerHTML = ""; $("#yrs").innerHTML = ""; drawLinesLegend(); return; }
  $("#ldesc").innerHTML = l.pat ? '<p class="ldesc">' + esc(l.label) + '. Countries are colored by their role in it, and striped when they hold more than one. ' + (l.sus ? 'This one is suspected, not established; what is documented and what is not is in its own box, which its row at right reopens.' : 'The full text is in its own box, which its row at right reopens.') + '</p>' : '<p class="ldesc">' + esc(l.desc) + '</p>' + (l.src || l.id === "gold" ? '<p class="lsrc">Source: ' + esc(l.id === "gold" ? (D.META.gold || "") : l.src) + '</p>' : "");
  const rs = ISOS.map((k) => [k, l.get(P[k], S.year)]);
  const nod = rs.filter(([, r]) => !r || (l.kind === "seq" && r.v == null)).length;
  let h = "";
  if (l.kind === "seq") {
    const d = dom(l), r = ramp();
    h += '<div class="ramp">' + r.map((c) => '<span style="background:' + c + '"></span>').join("") + '</div>' +
      '<div class="rampl"><span>' + l.f(d[0]) + (l.dom ? "" : " (lowest)") + '</span>' + (l.log ? '<span>spaced by powers of ten</span>' : '') + '<span>' + l.f(d[1]) + (Array.isArray(l.dom) ? "" : " (highest)") + '</span></div>' + (DIR[l.id] ? '<p class="ldir">' + dirTag(DIR[l.id]) + '</p>' : '');
  } else {
    l.classes.forEach((c, i) => { const n = rs.filter(([, r]) => l.pat ? rolesOf(r).includes(c[0]) : r && r.v === c[0]).length; h += lgRow(CATC[i], c[1], n, infoOf(l, c)); });
    if (l.pat) { const mm = rs.filter(([, r]) => rolesOf(r).length > 1); if (mm.length) h += '<div class="lg"><span class="sw" style="background:' + stripeCss([0, 1]) + '"></span><span class="lgt">Striped: holds more than one role above, in each of their colors</span><span class="n">' + mm.length + '</span></div>'; }
    const nOther = rs.filter(([, r]) => r && r.other).length;
    if (nOther) h += lgRow(OTHER, l.other, nOther, infoOf(l, ["__other", l.other]));
  }
  if (l.blank) {
    const blanks = rs.filter(([, r]) => !r || r.v == null);
    const cnt = (kind) => blanks.filter(([k]) => blankKind(k) === kind).length;
    h += lgRow(BLANK_FREE, "No record found, and the press is free to report", cnt("free"), "Nothing was found for this place in the sources searched, and Reporters Without Borders rates the situation for journalists here as good, satisfactory or problematic. A blank here is more likely to mean little was documented.");
    h += lgRow(BLANK_HARD, "No record found, and reporting is restricted", cnt("hard"), "Nothing was found for this place in the sources searched, and Reporters Without Borders rates the situation for journalists here as difficult or very serious. A blank here cannot be read as nothing happened: court bulletins and press reports that would carry such a record may not exist or may not be publishable.");
    h += lgRow(NODATA, "No record found, press freedom not rated", cnt("unrated"), "Nothing was found for this place, and the Reporters Without Borders index does not cover it. Most of these are very small states.");
    h += '<p class="lsrc" style="margin-top:5px">Blank shades: ' + esc(D.PRESSM && D.PRESSM.source_title ? D.PRESSM.source_title : "Reporters Without Borders") + '.</p>';
  } else {
  const noLbl = l.id === "tiesSel" ? "None of the ticked kinds found" : l.kind === "cat" && l.id !== "reg" && l.id !== "anc" ? "No information" : "No figure from this source";
  h += lgRow(NODATA, noLbl, l.kind === "cat" ? rs.filter(([, r]) => !r).length : nod, l.id === "tiesSel" ? "No documented tie of the ticked kinds is on this map for this place. That doesn't show none exists." : l.kind === "cat" && l.id !== "reg" && l.id !== "anc" ? (l.pat ? (l.sus ? "Not named in the work describing this suspected pattern. That doesn't show it has no part in it." : "Not part of this pattern in the records compiled for this map. That doesn't show it has no such tie.") : "No record for this place in the sources used.") : "The source publishes no figure for this place."); }
  if (rs.some(([, r]) => r && r.via)) h += '<p class="lsrc" style="margin-top:5px">Places in a currency union, or using another country\'s currency, show the figure of the bank or currency they rely on; their boxes say so.</p>';
  $("#legend").innerHTML = h;
  $("#legend").querySelectorAll(".ib").forEach((b) => b.addEventListener("click", (e) => { e.preventDefault(); const el = b.parentNode.nextElementSibling; el.classList.toggle("open"); b.classList.toggle("on", el.classList.contains("open")); }));
  const yrsH = l.years ? '<div class="tline"><input type="range" id="yr" min="' + l.years[0] + '" max="' + l.years[1] + '" step="1" value="' + Math.min(Math.max(S.year, l.years[0]), l.years[1]) + '" aria-label="Year"' + (S.latest ? " disabled" : "") + '><b id="yrv">' + (S.latest ? "latest" : S.year) + '</b></div><label class="chk"><input type="checkbox" id="lat"' + (S.latest ? " checked" : "") + '> Each place\'s latest year</label>' : "";
  const allegH = l.alleg ? '<label class="chk"><input type="checkbox" id="alg"' + (S.alleged ? " checked" : "") + '> Count cases that are allegations alone</label><p class="lsrc" style="margin-top:4px">' + ALLEG_N + ' of the ' + D.CC.length + ' cases are allegations: someone was publicly accused, but no charge was filed, no inquiry has reported and no court has ruled. Clear the box to leave them out of the count, the way acquittals and dismissed cases already are. They stay listed in every box either way.</p>' : "";
  $("#yrs").innerHTML = yrsH + allegH;
  if (l.years) {
    $("#yr").addEventListener("input", (e) => { S.year = +e.target.value; $("#yrv").textContent = S.year; paint(); drawList(); drawLegendCounts(); drawCharts(); });
    $("#lat").addEventListener("change", (e) => { S.latest = e.target.checked; if (!S.latest) S.year = Math.min(Math.max(S.year, l.years[0]), l.years[1]); update(); });
  }
  if (l.alleg) $("#alg").addEventListener("change", (e) => { S.alleged = e.target.checked; clearCache(); update(); });
  drawLinesLegend();
  drawLegendCounts();
}
function drawLinesLegend() {
  $("#swLeg").innerHTML = S.swaps ? PROV.map((x, i) => '<div class="lg"><span class="sw ln" style="background:' + CATC[i] + '"></span>Lent by the ' + esc(x[1]) + '</div>').join("") + '<div class="lg"><span class="sw ln" style="background:' + CATC[3] + '"></span>Lent by other central banks</div>' : "";
  $("#anLeg").innerHTML = S.anchors ? '<div class="lg"><span class="sw ln" style="background:' + CATC[0] + '"></span>US dollar</div><div class="lg"><span class="sw ln" style="background:' + CATC[1] + '"></span>Euro</div><div class="lg"><span class="sw ln" style="background:' + CATC[2] + '"></span>Rand, rupee, Australian or Singapore dollar, renminbi, Swiss franc</div><div class="lg"><span class="sw dash" style="border-color:#c9c6d6"></span>Dashed: floats against it</div>' : "";
  if ($("#netLeg")) $("#netLeg").innerHTML = S.net ? REL.map((r) => { const c = NET.links.filter((l) => l.rel === r[0]).length; return c ? '<label class="lg" style="cursor:pointer"><input type="checkbox" data-rel="' + r[0] + '"' + (S.netRel.has(r[0]) ? ' checked' : '') + '><span class="sw ' + (RELDASH[r[0]] ? 'dash" style="border-top-style:' + (RELDASH[r[0]] === "dot" ? "dotted" : "dashed") + ';border-color:' : 'ln" style="background:') + RELC(r[0]) + '"></span>' + esc(r[1]) + '<span class="n">' + c + '</span></label>' : ""; }).join("") : "";
  if ($("#netLeg")) $("#netLeg").querySelectorAll("[data-rel]").forEach((cb) => cb.addEventListener("change", () => { if (cb.checked) S.netRel.add(cb.dataset.rel); else S.netRel.delete(cb.dataset.rel); drawNet(); drawCharts(); }));
}
function drawLegendCounts() {
  const l = layer(), n = ISOS.filter((k) => { const r = l.get(P[k], S.year); return r && (r.v != null || r.other); }).length;
  const c = $("#cnt") || Object.assign(document.createElement("div"), { id: "cnt" }); $("#legend").appendChild(c);
  c.textContent = n + " of " + ISOS.length + " places have a value" + (l.years && !S.latest ? " in " + S.year : "") + ".";
}
function drawList() {
  const l = layer();
  const rows = ISOS.map((k) => [k, l.get(P[k], S.year)]).filter(([k]) => !S.q || P[k].n.toLowerCase().includes(S.q) || (P[k].cb || "").toLowerCase().includes(S.q));
  if (l.kind === "seq") rows.sort((a, b) => ((b[1] && b[1].v != null ? b[1].v : -1e9) - (a[1] && a[1].v != null ? a[1].v : -1e9)) || P[a[0]].n.localeCompare(P[b[0]].n));
  $("#plist").innerHTML = rows.map(([k, r]) => '<div class="pi' + (S.sel === k ? " sel" : "") + '" data-k="' + k + '"><span class="sw" style="background:' + colorOf(l, r, l.kind === "seq" ? dom(l) : null) + '"></span>' + esc(P[k].n) + '<span class="v">' + (r && r.v != null ? (l.kind === "seq" ? l.f(r.v) : "") : "") + '</span></div>').join("");
  $("#plist").querySelectorAll(".pi").forEach((el) => el.addEventListener("click", () => select(el.dataset.k, true)));
}

/* ---------- the basemap box ---------- */
function buildTr() {
  $("#trBody").innerHTML = '<div class="psec" style="margin-top:0">Basemap</div><div class="bases">' + CulpritsBasemaps.list.map((b) => '<label><input type="radio" name="basemap" value="' + b[0] + '"' + (b[0] === BM.current() ? " checked" : "") + '> ' + esc(b[1]) + '</label>').join("") + '</div>' +
    '<div class="psec">View</div><div class="seg"><button type="button" class="btn on" data-proj="globe">Globe</button><button type="button" class="btn" data-proj="mercator">Flat map</button></div>' +
    '<label class="chk" style="margin-top:8px"><input type="checkbox" id="namesOn" checked> Place names</label>';
  $("#trBody").querySelectorAll("input[name=basemap]").forEach((r) => r.addEventListener("change", () => BM.set(r.value)));
  $("#namesOn").addEventListener("change", (e) => { S.names = e.target.checked; if (S.names) BM.set(BM.current()); else hideNames(); });
  $("#trBody").querySelectorAll("[data-proj]").forEach((b) => b.addEventListener("click", () => { proj = b.dataset.proj; map.setProjection({ type: proj }); freeFlat(); $("#trBody").querySelectorAll("[data-proj]").forEach((x) => x.classList.toggle("on", x === b)); wholeWorld(); }));
}

/* ---------- a place's box ---------- */
function bars(names, vals, max, f) { return '<div class="bars">' + names.map((n, i) => '<span>' + esc(n) + '</span><span class="b"><i style="width:' + (vals[i] == null ? 0 : 100 * vals[i] / max) + '%"></i></span><span>' + (vals[i] == null ? "–" : f(vals[i])) + '</span>').join("") + '</div>'; }
function spark(series, lo, hi, label) {
  const s = series.filter(Boolean); if (!s.length) return "";
  let y0 = Infinity, y1 = -Infinity; s.forEach((x) => { y0 = Math.min(y0, x.s[0]); y1 = Math.max(y1, x.s[0] + x.s.length - 2); });
  const W = 300, H = 52, X = (y) => 4 + (W - 8) * (y - y0) / Math.max(1, y1 - y0), Y = (v) => H - 12 - (H - 18) * (v - lo) / (hi - lo);
  let g = '<line x1="4" x2="' + (W - 4) + '" y1="' + Y(lo) + '" y2="' + Y(lo) + '" class="gl" stroke="rgba(255,255,255,.12)"/>';
  s.forEach((x) => { let d = "", pen = false; x.s.slice(1).forEach((v, i) => { if (v == null) { pen = false; return; } d += (pen ? "L" : "M") + X(x.s[0] + i).toFixed(1) + " " + Y(v).toFixed(1); pen = true; }); g += '<path d="' + d + '" fill="none" stroke="' + x.c + '" stroke-width="1.6" stroke-linejoin="round"/>'; });
  g += '<text x="4" y="' + (H - 1) + '" fill="#a99a78" font-size="10">' + y0 + '</text><text x="' + (W - 4) + '" y="' + (H - 1) + '" text-anchor="end" fill="#a99a78" font-size="10">' + y1 + '</text>';
  return '<div class="spk"><svg viewBox="0 0 ' + W + ' ' + H + '" preserveAspectRatio="none">' + g + '</svg></div>' + (label ? '<p class="note">' + label + '</p>' : "");
}
const link = (t, u) => u ? '<a href="' + esc(u) + '" target="_blank" rel="noopener">' + esc(t || u) + '</a>' : esc(t);
function rankOf(id, k) { const was = S.latest; S.latest = true; try { return rankOf0(id, k); } finally { S.latest = was; } }
function rankOf0(id, k) {
  const l = L.find((x) => x.id === id), seen = new Set(), vals = [];
  ISOS.forEach((i) => { const r = l.get(P[i], 9999); if (r && r.v != null) { const key = r.via || i; if (!seen.has(key)) { seen.add(key); vals.push([key, r.v]); } } });
  vals.sort((a, b) => b[1] - a[1]);
  const me = l.get(P[k], 9999); if (!me || me.v == null) return "";
  const key = me.via || k, i = vals.findIndex((x) => x[0] === key);
  return i < 0 ? "" : ' <span class="note">(' + (i + 1) + ' of ' + vals.length + ')</span>';
}
function detail(k) {
  const p = P[k], u = uni(p), A = D.ARR, h = [];
  h.push('<div class="hp-k">' + esc(p.cb || "Central bank") + '</div><h3>' + esc(p.n) + '</h3>');
  if (D.WR && D.WR["p:" + k]) h.push('<div class="wr">' + lx(D.WR["p:" + k], { t: "c", k }) + (!S.alleged && ccAlleged(p) ? '<p class="note" style="margin:6px 0 0">Any score in this paragraph was written with cases that are allegations alone counted. The score below leaves them out.</p>' : '') + '</div>');
  const cu = (p.cur || []).map((c) => esc(c) + (CUR[c] ? " (" + esc(CUR[c].name) + ")" : "")).join(", ");
  h.push('<p class="hp-sub">' + (cu ? "Currency: " + cu : "No currency listed") + (u ? '<br>Monetary policy set by ' + esc(CB_NAMES[p.u]) + ' for ' + (D.UM[p.u] || []).length + ' members (outlined).' : '') + '</p>');
  const as = allScore(p), G = groups(p);
  h.push('<div class="hp-h">Ulterior influence, all around</div>');
  if (as) {
    h.push('<p><span class="big">' + fmt(as.v, 0) + '</span> of 100' + rankOf("all", k) + ' <span class="note">· 0 = shielded, 100 = fully exposed</span> ' + dirTag("worse", "more exposed to influence") + '</p>');
    { const pr = plainRank(L.find((x) => x.id === "all"), as); const gs = G.map((x) => [x[0], avg(x[1].map((y) => y[1]))]).sort((x, y) => y[1] - x[1]);
      const worst = gs[0], wp = G.find((x) => x[0] === worst[0])[1].slice().sort((x, y) => y[1] - x[1]).filter((y) => y[1] > 0).slice(0, 2).map((y) => y[0].toLowerCase());
      h.push('<p>' + (pr ? pr[0].toUpperCase() + pr.slice(1) + '. ' : '') + 'Its weakest side is ' + esc(worst[0].toLowerCase()) + (wp.length ? ', mainly ' + esc(wp.join(' and ')) : '') + '.</p>'); }
    h.push('<p class="note" style="margin:6px 0 2px">The three parts of that score, each 0 to 100. ' + dirTag("worse", "a longer bar means more exposed") + '</p>' + bars(G.map((x) => x[0]), G.map((x) => avg(x[1].map((y) => y[1]))), 1, (v) => fmt(v * 100, 0)));
    h.push(frow({ t: 'What each of the three parts is made of', fn: 'Every figure here: higher is worse', n: G.reduce((a, x) => a + x[1].length, 0), body: '<table class="kv">' + G.map((x) => '<tr><th colspan="2" style="color:var(--accent-hi);padding-top:6px">' + esc(x[0]) + '</th></tr>' + x[1].map((y) => '<tr><th>' + esc(y[0]) + '<br><span class="note">' + esc(y[2]) + '</span></th><td>' + fmt(y[1] * 100, 0) + '</td></tr>').join("")).join("") + '</table>' }));
  } else h.push('<p class="note">Not scored: fewer than two of outside influence, inside influence, and corruption and secrecy around it have data for this place.</p>');
  // corruption inside and around
  const ccs = (p.cc || []).map((i) => D.CC[i]).sort((a, b) => String(b.years).localeCompare(String(a.years)));
  const rds = (p.rd || []).map((i) => D.RD[i]);
  h.push('<div class="hp-h">Corruption inside and around the bank</div>');
  const crow = [];
  if (p.cpi) crow.push(['Corruption Perceptions Index 2025', fmt(p.cpi.v, 0) + ' of 100' + rankOf("cpi", k).replace("(", "(clean rank ") + ' ' + dirTag("better", "cleaner")]);
  if (p.wgi) crow.push(['World Bank control of corruption, ' + p.wgi.y, fmt(p.wgi.v, 0) + ' of 100 ' + dirTag("better", "more control of corruption")]);
  if (p.aml) crow.push(['Money-laundering risk, Basel AML 2025', fmt(p.aml.v, 2) + ' of 10 (rank ' + p.aml.rank + ' of 177, 1 = riskiest) ' + dirTag("worse", "more risk")]);
  if (p.fsi) crow.push(['Financial secrecy, FSI 2025', fmt(p.fsi.score, 1) + ' of 100 · rank ' + p.fsi.rank + ' of 141 (1 = biggest supplier of secrecy) · ' + fmt(p.fsi.share, 2) + '% of world secrecy ' + dirTag("worse", "more secrecy")]);
  if (crow.length) h.push('<table class="kv">' + crow.map((x) => '<tr><th>' + x[0] + '</th><td>' + x[1] + '</td></tr>').join("") + '</table>');
  if (p.cpi) h.push(spark([{ s: p.cpi.s, c: "#e3d0a6" }], 0, 100, "Corruption Perceptions Index, 2012–2025, 0 to 100 (higher is better: cleaner)"));
  if (ccs.length) h.push(foldBox('<span class="ft"><b>' + ccs.length + '</b> documented case' + (ccs.length > 1 ? 's' : '') + ' at the central bank' + (p.u === "ECB" && ccs.some((c) => c.iso3 === "EMU") ? ' (including the ECB)' : '') + '<span class="fn">' + esc([...new Set(ccs.map((c) => c.category))].slice(0, 3).join("; ")) + (new Set(ccs.map((c) => c.category)).size > 3 ? '; and more' : '') + '</span></span><span class="fc">' + ccs.length + '</span>',
    '<ul>' + ccs.map((c) => '<li><b>' + esc(c.years) + '</b> · ' + esc(c.category) + ' · <i>' + esc(c.status) + '</i>. ' + lx(c.summary, { t: "c", k }) + ' <span class="note">' + link(c.source_title, c.source_url) + (c.weak_source ? ' (Wikipedia)' : '') + (c.update_url ? ' · ' + link(c.update_title, c.update_url) : '') + moreSrc(c) + '</span></li>').join("") + '</ul>'));
  if (!ccs.length) h.push('<p class="note">No documented case at the central bank was found. That is not proof none happened.' + pressNote(k) + '</p>');
  if (rds.length) { const who = [...new Set(rds.map((c) => String(c.people || "").split(/[(;,]/)[0].trim()).filter(Boolean))];
    h.push(foldBox('<span class="ft"><b>' + rds.length + '</b> documented career move' + (rds.length > 1 ? 's' : '') + ' between the bank and private finance, the IMF, the World Bank or politics' + (p.u === "ECB" ? ' (including the ECB)' : '') + '<span class="fn">' + esc(who.slice(0, 4).join(", ")) + (who.length > 4 ? ' and ' + (who.length - 4) + ' more' : '') + '</span></span><span class="fc">' + rds.length + '</span>',
    '<ul>' + rds.slice().sort((a, b) => String(a.people).localeCompare(String(b.people))).map((c) => '<li><b>' + esc(c.people) + '</b>: ' + lx(c.move || '', { t: "c", k }) + '. ' + lx(c.summary, { t: "c", k }) + ' <span class="note">' + link(c.source_title, c.source_url) + (c.weak_source ? ' (Wikipedia)' : '') + moreSrc(c) + '</span></li>').join("") + '</ul>')); }
  const cr = (p.crises || []).slice().sort((a, b) => b.start - a.start);
  if (cr.length) h.push(frow({ t: 'Systemic banking crises since 1970', fn: esc(preview(cr.map((c) => c.start + (c.border ? ' (borderline)' : '')), 5)), n: cr.length, body: '<table class="kv"><tr><th>Years</th><td>Public cost · central bank lending to banks</td></tr>' + cr.map((c) => '<tr><th>' + c.start + '–' + (c.end || '') + (c.border ? ' (borderline)' : '') + '</th><td>' + (c.fis == null ? 'cost not given' : fmt(c.fis, 1) + '% of GDP') + ' · ' + (c.liq == null ? '–' : fmt(c.liq, 1) + '% of deposits') + '</td></tr>').join("") + '</table>' }));
  // law
  const r = p.r, g = p.g;
  h.push('<div class="hp-h">Independence written into law</div>');
  if (r) {
    h.push('<p><span class="big">' + fmt(r.i, 3) + '</span> of 1 on Romelli\'s 42 rules' + rankOf("cbie", k) + ' <span class="note">· law as of ' + r.y + ', last changed ' + r.chg + '</span> ' + dirTag("better", "the law gives the government less hold over the bank") + '</p>');
    h.push(bars(DIM6, r.d, 1, (v) => fmt(v, 2)));
    const QL = D.QL; let qi = 0, rows = "";
    const parts = [[0, 14], [1, 5], [2, 0], [3, 8], [4, 12], [5, 2]];
    parts.forEach(([di, n]) => {
      rows += '<tr><th colspan="2" style="color:var(--accent-hi);padding-top:6px">' + DIM6[di] + '</th></tr>';
      if (di === 2) rows += '<tr><th>' + esc(QL.obj) + '</th><td>' + fmt(r.d[2], 2) + '</td></tr>';
      for (let j = 0; j < n; j++, qi++) rows += '<tr><th>' + esc(QL.q[qi]) + '</th><td>' + (r.q[qi] == null ? "–" : fmt(r.q[qi], 2)) + '</td></tr>';
    });
    h.push(frow({ t: 'All 42 rules in the law', fn: 'Each scored 0 (government holds the power) to 1 (bank holds it); higher is better', n: 42, body: '<table class="kv">' + rows + '</table>' }));
  }
  if (g) h.push('<p style="margin-top:8px"><span class="big">' + fmt(g.w, 3) + '</span> of 1 on the Cukierman method (Garriga)' + rankOf("cwn", k) + ' <span class="note">· ' + g.y + (g.cr ? ' · bank created ' + g.cr : '') + ' · ' + g.nref + ' reforms since 1970 (' + g.up + ' raised, ' + g.down + ' lowered independence)</span> ' + dirTag("better", "more independence in law") + '</p>' + bars(DIM4, g.d, 1, (v) => fmt(v, 2)));
  if (p.rs || p.gs) h.push(spark([p.rs && { s: p.rs, c: "#e3d0a6" }, p.gs && { s: p.gs, c: "#7fb0a8" }], 0, 1, (p.rs ? '<span style="color:#e3d0a6">— Romelli</span> ' : '') + (p.gs ? '<span style="color:#7fb0a8">— Garriga</span>' : '') + ', 0 to 1 (higher is better)'));
  if (!r && !g) h.push('<p class="note">Neither index codes this place' + (u && (u.r) ? '; ' + esc(CB_NAMES[p.u]) + ' scores ' + fmt(u.r.i, 3) + ' on Romelli\'s index.' : '.') + '</p>');
  if (u && u.r && p.u === "ECB") h.push('<p class="note">The European Central Bank itself scores ' + fmt(u.r.i, 3) + ' on Romelli\'s index (' + u.r.y + ').</p>');
  // openness
  const t = own(p, "t");
  h.push('<div class="hp-h">What it tells the public</div>');
  if (t) h.push('<p><span class="big">' + fmt(t.o.ti, 1) + '</span> of 15' + rankOf("ti", k) + ' <span class="note">· ' + t.o.y + (t.via ? ' · ' + esc(CB_NAMES[t.via]) + '\'s score' : '') + '</span> ' + dirTag("better", "the bank tells the public more") + '</p>' + bars(DIM5, t.o.d, 3, (v) => fmt(v, 1)) + spark([{ s: (t.via ? u.ts : p.ts), c: "#e3d0a6" }], 0, 15, "Transparency, 0 to 15 (higher is better)"));
  else h.push('<p class="note">Not scored.</p>');
  // pressure
  h.push('<div class="hp-h">Pressure in practice</div>');
  const pr = own(p, "p");
  if (pr) { const o = pr.o; h.push('<p>Government pressure reported in <b>' + o.n + '</b> of ' + o.q + ' quarters, 2010–2018' + (pr.via ? ' (' + esc(CB_NAMES[pr.via]) + ')' : '') + ' ' + dirTag("worse", "more quarters of pressure") + '.' + (o.n ? ' Pressing to cut rates or ease: ' + o.ease + '; to tighten: ' + o.tight + '. Threats to replace leaders: ' + o.rep + '; to change the law: ' + o.leg + '; demands to print money: ' + o.print + '; in election periods: ' + o.elec + '.' : '') + '</p>'); }
  else h.push('<p class="note">Not covered by Binder\'s 2010–2018 survey.</p>');
  const ev = (p.ev || []).map((i) => D.EV[i]).sort((a, b) => String(b.date).localeCompare(String(a.date)));
  if (ev.length) { const kinds = [...new Set(ev.map((e) => e.kind))];
    h.push(foldBox('<span class="ft"><b>' + ev.length + '</b> documented move' + (ev.length > 1 ? 's' : '') + ' against the bank or its officials<span class="fn">' + esc(kinds.slice(0, 4).join(", ")) + (kinds.length > 4 ? ' and more' : '') + (ev[0].date ? ' · latest ' + esc(ev[0].date) : '') + '</span></span><span class="fc">' + ev.length + '</span>',
    '<ul>' + ev.map((e) => '<li><b>' + esc(e.date) + '</b> · ' + esc(e.kind) + '. ' + lx(e.summary, { t: "c", k }) + ' <span class="note">' + link(e.source_title, e.source_url) + moreSrc(e) + '</span></li>').join("") + '</ul>')); }
  // ownership and arrangements
  if (p.own || (p.arr && p.arr.length) || p.f != null || p.a) {
    h.push('<div class="hp-h">Ownership and outside control</div>');
    if (p.own) { const o = p.own; h.push('<p>' + esc(o.owners) + (o.state_share_pct != null ? ' State share: ' + fmt(o.state_share_pct, 1) + '%.' : '') + (o.exchange ? ' Listed on: ' + esc(o.exchange) + '.' : '') + (o.dividend_or_profit_note ? ' ' + esc(o.dividend_or_profit_note) : '') + ' <span class="note">' + link(o.source_title, o.source_url) + (o.as_of ? ' · ' + esc(o.as_of) : '') + '</span></p>'); }
    (p.arr || []).forEach((i) => { const a = A[i]; h.push(frow({ t: esc(a.name), fn: esc(a.kind), n: a.facts.length, body: '<ul>' + a.facts.map((x) => '<li>' + lx(x, { t: "c", k }) + '</li>').join("") + '</ul><p class="note">' + a.sources.map((s) => link(s.title, s.url)).join(" · ") + '</p>' })); });
    if (p.f != null || p.a) h.push('<p>Exchange rate, December 2025: ' + (p.f != null ? esc(D.REG[p.f]) : 'not classified') + (p.a ? '; measured against ' + esc(p.a === "n.a." ? "no anchor found" : p.a.replace("Freely_falling", "nothing (freely falling)")) : '') + '.</p>');
  }
  // reach
  h.push('<div class="hp-h">Reach beyond its borders</div>');
  const c = curOf(p), rows = [];
  if (c) {
    const via = c.iss !== k ? ' <span class="note">(' + esc(c.name) + ')</span>' : '';
    if (c.fx != null) rows.push(['Share of world currency trading, Apr 2025', fmt(c.fx, 2) + '%' + rankOf("fx", k) + via]);
    if (c.res != null) rows.push(['Share of foreign reserves, 2026 Q2', fmt(c.res, 2) + '%' + rankOf("res", k) + via]);
    if (c.pay != null) rows.push(['Share of Swift payments, Jun 2026', fmt(c.pay, 2) + '%' + rankOf("pay", k) + via]);
    if (c.users > 1) rows.push(['Places using this currency', String(c.users)]);
    if (c.tied && c.iss === k) rows.push(['Countries tied to its currency, Dec 2025', String(c.tied) + rankOf("tied", k)]);
  }
  const bs = own(p, "bs");
  if (bs && bs.o.usd != null) rows.push(['Total assets, end ' + bs.o.y, '$' + fmt(bs.o.usd, 1) + ' bn' + (bs.o.gdp != null ? ' · ' + fmt(bs.o.gdp, 1) + '% of GDP' : '') + (bs.via ? ' <span class="note">(' + esc(CB_NAMES[bs.via]) + ')</span>' : '')]);
  if (u && u.bs && u.bs.usd != null && p.u === "ECB") rows.push(['Eurosystem total assets, end ' + u.bs.y, '$' + fmt(u.bs.usd, 1) + ' bn']);
  // A holding under 0.05 tonnes printed at one decimal reads as "0 tonnes", and a
  // reader takes that for no gold at all. Burundi holds 0.03 tonnes, 1.73% of its
  // reserves; the Comoros writeup said outright that it "holds no gold" for several
  // rounds because the box it was written from showed zero. Give small holdings the
  // decimals they need so a real holding never prints as none.
  if (p.gold) rows.push(['Gold', fmt(p.gold.t, p.gold.t > 0 && p.gold.t < 0.05 ? 2 : 1) + ' tonnes' + (p.gold.pct != null ? ' · ' + fmt(p.gold.pct, 1) + '% of reserves' : '') + rankOf("gold", k)]);
  // The third custody state. Where no custodian is filed, a bare tonnage leaves a reader unable
  // to tell "nobody has looked" from "the bank's own accounts say the gold is abroad and decline
  // to say with whom", and on this row the second is the more telling. Quote the bank's own words.
  if (p.gabs) rows.push(['Where that gold is', esc(p.gabs.w || 'Held abroad, holder not disclosed.') + ' The bank\u2019s own accounts say \u201c' + esc(p.gabs.q) + '\u201d and name no institution <span class="note">(' + (p.gabs.u ? '<a href="' + esc(p.gabs.u) + '" target="_blank" rel="noopener">' + esc(p.gabs.d) + '</a>' : esc(p.gabs.d)) + ')</span>']);
  if (rows.length) h.push('<p class="note" style="margin:2px 0 4px">' + dirTag("reach") + '. Ranks count from 1 = largest.</p><table class="kv">' + rows.map((x) => '<tr><th>' + x[0] + '</th><td>' + x[1] + '</td></tr>').join("") + '</table>');
  const sw = (p.sw || []).map((i) => D.SW[i]);
  if (sw.length) {
    const nm = (iso) => iso === "EMU" ? "European Central Bank" : (P[iso] ? P[iso].n : iso);
    h.push('<details class="fold"><summary><span class="ft"><b>' + sw.length + '</b> swap line' + (sw.length > 1 ? 's' : '') + (p.u === "ECB" && !(p.sw_own) ? ' (through the European Central Bank)' : '') + '<span class="fn">' + esc([...new Set(sw.map((s) => s.provider_iso3 === k ? s.counterparty_iso3 : s.provider_iso3))].slice(0, 5).map((x) => x === "EMU" ? "European Central Bank" : (P[x] ? P[x].n : x)).join(", ")) + '</span></span><span class="fc">' + sw.length + '</span></summary><ul>' + sw.map((s) => '<li>' + esc(nm(s.provider_iso3)) + ' → ' + esc(nm(s.counterparty_iso3)) + (s.two_way ? ' (both ways)' : '') + ': ' + esc(s.amount || "amount not stated") + (s.signed_or_renewed ? ', ' + esc(s.signed_or_renewed) : '') + (s.expires ? ', to ' + esc(s.expires) : '') + (s.status !== "active" ? ' [' + esc(s.status === "unknown" ? "whether it is in force is not known" : s.status) + ']' : '') + (s.note ? ' ' + esc(s.note) : '') + ' <span class="note">' + link(s.source_title, s.source_url) + '</span></li>').join("") + '</ul></details>');
  }
  if (!rows.length && !sw.length) h.push('<p class="note">No reach figures published for this place.</p>');
  h.push(countryNet(k));
  h.push('<div class="hp-src">Sources are listed under About and sources. Figures are as each source publishes them; nothing has been dropped or adjusted.</div>');
  $("#detBody").innerHTML = h.join("");
  wireBox();
}
function select(k, fly) {
  S.ent = null; S.sel = k; drawSel(); detail(k); openDet(); $("#detBody").scrollTop = 0; pushView({ t: "c", k });
  paint(); drawList(); drawCharts();
  const pi = $('#plist .pi[data-k="' + k + '"]'); if (pi && fly) { const pl = $("#plist"); pl.scrollTop = pi.offsetTop - pl.offsetTop - pl.clientHeight / 2; }
  // the box sits in the middle of the map, so the country is moved into the open space above it
  if (P[k].pt) { const r = $("#det").getBoundingClientRect(), H = map.getContainer().clientHeight, fb = freeBox();
    const padding = { left: fb.L, right: fb.R, top: 10, bottom: Math.max(0, Math.min(H - 120, H - r.top + 10)) };
    const b = countryBounds(k);
    if (fly) map.flyTo(b ? { center: [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2], zoom: fitZoom(b, padding), padding, duration: 1100 } : { center: P[k].pt, zoom: 6, padding, duration: 1100 });
    else map.easeTo({ center: P[k].pt, padding, duration: 700 }); }
}
function deselect() { S.sel = null; S.ent = null; $("#det").classList.remove("open"); drawSel(); paint(); drawList(); drawCharts(); map.easeTo({ padding: homePadding(), duration: 500 }); }

/* ---------- chart windows ---------- */
const CHARTS = [["table", "Every place"], ["reach", "Reach compared"], ["time", "Independence in law, 1970–2023"], ["net", "Networks"]];
const WINS = {}; let zTop = 950, cascade = 0;
function buildDock() {
  $("#dockBtns").innerHTML = CHARTS.map((c) => '<button type="button" class="tab" data-w="' + c[0] + '">' + esc(c[1]) + '</button>').join("");
  $("#dockBtns").querySelectorAll("[data-w]").forEach((b) => b.addEventListener("click", () => WINS[b.dataset.w] ? closeWin(b.dataset.w) : openWin(b.dataset.w)));
}
function openWin(id) {
  const def = CHARTS.find((c) => c[0] === id), el = document.createElement("div");
  el.className = "win card";
  el.innerHTML = '<div class="wh"><span class="wt">' + esc(def[1]) + '</span><button type="button" class="wm" title="Fill the screen">⤢</button><button type="button" class="wx" title="Close">×</button></div><div class="wb scroll"></div><div class="wfoot"></div>';
  document.body.appendChild(el); makeResizable(el);
  // every chart window opens in the middle of the screen
  const small = innerWidth < 760, W = small ? innerWidth - 16 : Math.min(id === "table" || id === "net" ? 1400 : 1000, innerWidth - 40), H = small ? Math.min(560, innerHeight - 70) : Math.min(id === "table" || id === "net" ? 760 : 660, innerHeight - 60);
  Object.assign(el.style, { width: W + "px", height: H + "px", left: Math.max(8, (innerWidth - W) / 2) + "px", top: Math.max(8, (innerHeight - H) / 2) + "px", zIndex: ++zTop });
  cascade = (cascade + 1) % 4;
  const w = WINS[id] = { id, el, body: el.querySelector(".wb"), foot: el.querySelector(".wfoot"), sort: null, dir: -1 };
  el.addEventListener("pointerdown", () => { el.style.zIndex = ++zTop; });
  el.querySelector(".wx").addEventListener("click", () => closeWin(id));
  el.querySelector(".wm").addEventListener("click", () => { if (w.prev) { Object.assign(el.style, w.prev); w.prev = null; } else { w.prev = { left: el.style.left, top: el.style.top, width: el.style.width, height: el.style.height }; Object.assign(el.style, { left: "8px", top: "8px", width: (innerWidth - 16) + "px", height: (innerHeight - 16) + "px" }); } });
  const head = el.querySelector(".wh");
  head.addEventListener("pointerdown", (e) => {
    if (e.target.closest("button")) return;
    const r = el.getBoundingClientRect(), dx = e.clientX - r.left, dy = e.clientY - r.top; head.setPointerCapture(e.pointerId);
    const mv = (ev) => { el.style.left = Math.max(-r.width + 80, Math.min(innerWidth - 80, ev.clientX - dx)) + "px"; el.style.top = Math.max(0, Math.min(innerHeight - 36, ev.clientY - dy)) + "px"; };
    const up = () => { head.removeEventListener("pointermove", mv); head.removeEventListener("pointerup", up); };
    head.addEventListener("pointermove", mv); head.addEventListener("pointerup", up);
  });
  let last = ""; w.ro = new ResizeObserver(() => { const kk = w.body.clientWidth + "x" + w.body.clientHeight; if (kk !== last) { last = kk; if (id === "time") drawWin(id); } }); w.ro.observe(w.body);
  $('#dockBtns [data-w="' + id + '"]').classList.add("on");
  drawWin(id);
}
function closeWin(id) { const w = WINS[id]; if (!w) return; w.ro.disconnect(); w.el.remove(); delete WINS[id]; tip(null); $('#dockBtns [data-w="' + id + '"]').classList.remove("on"); }
function drawCharts() { Object.keys(WINS).forEach(drawWin); }
function drawWin(id) { const w = WINS[id]; if (!w) return; if (id === "table") drawTable(w); else if (id === "reach") drawReach(w); else if (id === "net") drawNetWin(w); else drawTime(w); }

const TCOLS = [["n", "Place"], ["all", "Big picture (0–100)"], ["comp", "Outside (0–100)"], ["inside", "Inside (0–100)"], ["cc", "Inside cases"], ["cpi", "CPI (0–100)"], ["aml", "AML risk (0–10)"], ["fsi", "Secrecy (0–100)"], ["cbie", "Law (Romelli, 0–1)"], ["cwn", "Law (Garriga, 0–1)"], ["ti", "Transparency (0–15)"], ["press", "Pressure quarters"], ["ev", "Moves 2019–26"], ["own", "Owners"], ["arr", "Whose money"], ["reg", "Regime"], ["anc", "Anchor"], ["fx", "FX trading %"], ["res", "Reserves %"], ["pay", "Payments %"], ["bs", "Assets $bn"], ["gold", "Gold t"], ["swaps", "Swap lines"]];
function cellVal(id, k) {
  if (id === "n") return P[k].n;
  const l = L.find((x) => x.id === id), r = l.get(P[k], 9999);
  if (!r) return null;
  if (id === "anc") return P[k].a;
  if (id === "reg") return P[k].f != null ? ["", "Peg / none", "Crawl", "Managed", "Float", "Falling", "Dual"][COARSE[P[k].f]] : null;
  const SH = { own: { listed: "Listed", private: "Private, unlisted", mixed: "Other owners", "": "State" }, arr: { union: "Union", guarantee: "Foreign-backed", foreign: "Foreign currency", board: "Currency board", "": "Own" } };
  if (l.kind === "cat") return SH[id][r.v == null ? "" : r.v];
  return r.v;
}
function drawTable(w) {
  const keys = ISOS.slice(), s = w.sort;
  if (s) keys.sort((a, b) => { const x = cellVal(s, a), y = cellVal(s, b); if (x == null && y == null) return 0; if (x == null) return 1; if (y == null) return -1; return (typeof x === "number" ? x - y : String(x).localeCompare(String(y))) * w.dir; });
  const cell = (id, k) => { const v = cellVal(id, k); if (v == null) return '<span class="mute">–</span>'; if (typeof v !== "number") return esc(v); const l = L.find((x) => x.id === id); return id === "press" ? fmt(v, 0) + "%" : l.f(v).replace(" of 100", "").replace(/%$/, "").replace(/^\$/, "").replace(/ (bn|t)$/, ""); };
  w.body.innerHTML = '<table class="all"><colgroup><col style="width:120px">' + TCOLS.slice(1).map(() => '<col>').join("") + '</colgroup><thead><tr>' + TCOLS.map((c) => '<th data-c="' + c[0] + '"' + (s === c[0] ? ' class="on"' : '') + '>' + esc(c[1]) + (s === c[0] ? (w.dir > 0 ? " ▲" : " ▼") : "") + '</th>').join("") + '</tr></thead><tbody>' +
    keys.map((k) => '<tr class="r' + (S.sel === k ? " sel" : "") + '" data-k="' + k + '">' + TCOLS.map((c) => '<td>' + cell(c[0], k) + '</td>').join("") + '</tr>').join("") + '</tbody></table>';
  w.body.querySelectorAll("th").forEach((th) => th.addEventListener("click", () => { const c = th.dataset.c; if (w.sort === c) w.dir = -w.dir; else { w.sort = c; w.dir = c === "n" ? 1 : -1; } drawTable(w); }));
  w.body.querySelectorAll("tr.r").forEach((tr) => tr.addEventListener("click", () => select(tr.dataset.k, true)));
  w.foot.textContent = "Click a heading to sort, a row to open the place. Euro-area and other union members show their union bank's figures where they have none of their own.";
}
function drawReach(w) {
  const curs = Object.keys(CUR);
  const panel = (title, unit, rows, f, mean) => { rows = rows.filter((r) => r[1] != null).sort((a, b) => b[1] - a[1]); const max = Math.max(...rows.map((r) => r[1]), 1e-9);
    return '<div><h4>' + esc(title) + '</h4><div class="u">' + esc(unit) + '</div><p class="mean" style="margin:0 0 7px">' + mean + '</p><div class="hb">' + rows.map((r) => '<span title="' + esc(r[2] || r[0]) + '">' + esc(r[0]) + '</span><span class="b" title="' + esc(r[2] || r[0]) + '"><i style="width:' + (100 * r[1] / max) + '%;background:' + (r[3] ? "#f0ece4" : "var(--accent-hi)") + '"></i></span><span>' + f(r[1]) + '</span>').join("") + '</div></div>'; };
  const selCur = S.sel && curOf(P[S.sel]) ? curOf(P[S.sel]).code : null;
  const cr = (k) => curs.map((c) => [c, CUR[c][k], CUR[c].name, c === selCur]);
  const bsRows = [], goldRows = [], swRows = [];
  ISOS.forEach((k) => { const p = P[k]; if (p.bs && p.bs.usd != null && !p.u) bsRows.push([p.n, p.bs.usd, p.cb, S.sel === k]); if (p.gold) goldRows.push([p.n, p.gold.t, p.cb, S.sel === k]); });
  if (U.ECB && U.ECB.bs) bsRows.push(["Eurosystem", U.ECB.bs.usd, "European Central Bank and the 21 national banks", S.sel && P[S.sel].u === "ECB"]);
  const prov = {}; D.SW.forEach((s) => { if (!swLive(s)) return; prov[s.provider_iso3] = (prov[s.provider_iso3] || 0) + 1; });
  Object.keys(prov).forEach((k) => swRows.push([k === "EMU" ? "Euro area (ECB)" : (P[k] ? P[k].n : k), prov[k], "", S.sel === k]));
  const top = (rows, n) => rows.sort((a, b) => b[1] - a[1]).slice(0, n);
  w.body.innerHTML = '<div class="mult">' +
    panel("World currency trading", "% of daily turnover, April 2025 (sums to 200%)", cr("fx"), (v) => fmt(v, 2),
      "The interest rate a central bank sets moves the price of its currency in every trade it is part of. The dollar is on one side of 89% of trades, so Federal Reserve decisions reach almost every exchange rate.") +
    panel("Foreign reserves held", "% of allocated reserves, 2026 Q2", cr("res"), (v) => fmt(v, 2),
      "Governments keep savings in these currencies to defend their own. Holding them mostly means holding the issuer's government bonds, whose value rides on that issuer's central bank.") +
    panel("International payments", "% of Swift payments by value, June 2026", cr("pay"), (v) => fmt(v, 2),
      "The money cross-border bills are paid in. Payments in a currency settle through banks in its home system, under its laws and its central bank's rules.") +
    panel("Countries tied to it", "countries using it as their money, or pegging or holding a band to it, Dec 2025", curs.map((c) => [c, CUR[c].tied || null, (CUR[c].tiedL || []).join(", "), c === selCur]), (v) => fmt(v, 0),
      "These countries cannot set their own interest rates freely: to keep the tie, they follow the issuing central bank's moves without a say in them. Hover a bar for the list.") +
    panel("Central bank size", "total assets, US$ bn, end 2025 (top 20)", top(bsRows, 20), (v) => fmt(v, 0),
      "Mostly bonds and loans bought with money the bank created. The larger it is, the more created money it has placed into its banks and markets.") +
    panel("Gold", "tonnes (top 20)", top(goldRows, 20), (v) => fmt(v, 0),
      "A reserve no foreign central bank issues. Where it is stored still matters: a 2022 London High Court ruling kept more than $1 billion of Venezuela's gold at the Bank of England out of the Maduro-appointed board's control (see Venezuela's box).") +
    panel("Swap lines given", "lines in force where it lends its own currency", swRows, (v) => fmt(v, 0),
      "Who a central bank will lend its currency to in a crisis. Countries without a line must spend their reserves or borrow from the IMF on its conditions.") +
    '</div>';
  w.foot.textContent = "Each panel has its own scale. The selected place's currency or bank is drawn in white.";
}
function drawTime(w) {
  const Wd = w.body.clientWidth || 800, Ht = w.body.clientHeight || 400, m = { l: 40, r: 16, t: 16, b: 26 };
  const y0 = 1970, y1 = 2023, X = (y) => m.l + (Wd - m.l - m.r) * (y - y0) / (y1 - y0), Y = (v) => m.t + (Ht - m.t - m.b) * (1 - v);
  const med = (sk) => { const out = []; for (let y = y0; y <= y1; y++) { const vs = ISOS.map((k) => atYear(P[k][sk], y)).filter((v) => v != null).sort((a, b) => a - b); out.push(vs.length ? vs[(vs.length - 1) >> 1] : null); } return out; };
  const path = (arr) => arr.map((v, i) => v == null ? "" : (i && arr[i - 1] != null ? "L" : "M") + X(y0 + i).toFixed(1) + " " + Y(v).toFixed(1)).join("");
  const ser = [["Median, Romelli", med("rs"), "#e3d0a6", 2], ["Median, Garriga", med("gs"), "#7fb0a8", 2]];
  if (S.sel) { const p = P[S.sel]; const pick = (sk) => { const a = []; for (let y = y0; y <= y1; y++) a.push(atYear(p[sk], y)); return a; }; if (p.rs) ser.push([p.n + ", Romelli", pick("rs"), "#f0ece4", 2.4]); if (p.gs) ser.push([p.n + ", Garriga", pick("gs"), "#a9cfe6", 2.4]); }
  let g = "";
  [0, .25, .5, .75, 1].forEach((v) => { g += '<line class="gl" x1="' + m.l + '" x2="' + (Wd - m.r) + '" y1="' + Y(v) + '" y2="' + Y(v) + '"/><text x="' + (m.l - 6) + '" y="' + (Y(v) + 3) + '" text-anchor="end">' + v + '</text>'; });
  for (let y = 1970; y <= 2020; y += 10) g += '<text x="' + X(y) + '" y="' + (Ht - 8) + '" text-anchor="middle">' + y + '</text>';
  ser.forEach((s) => { g += '<path d="' + path(s[1]) + '" fill="none" stroke="' + s[2] + '" stroke-width="' + s[3] + '" stroke-linejoin="round"' + (s[0].startsWith("Median") ? '' : ' stroke-dasharray="' + (s[0].endsWith("Garriga") ? "5 3" : "0") + '"') + '/>'; });
  g += '<line id="xh" x1="0" x2="0" y1="' + m.t + '" y2="' + (Ht - m.b) + '" stroke="rgba(255,255,255,.35)" style="display:none"/><rect x="' + m.l + '" y="' + m.t + '" width="' + (Wd - m.l - m.r) + '" height="' + (Ht - m.t - m.b) + '" fill="transparent" id="hz"/>';
  w.body.innerHTML = '<div class="lc"><svg>' + g + '</svg></div>';
  const svg = w.body.querySelector("svg"), xh = svg.querySelector("#xh");
  svg.querySelector("#hz").addEventListener("mousemove", (e) => { const r = svg.getBoundingClientRect(), y = Math.round(y0 + (e.clientX - r.left - m.l) / (Wd - m.l - m.r) * (y1 - y0)); if (y < y0 || y > y1) return; xh.setAttribute("x1", X(y)); xh.setAttribute("x2", X(y)); xh.style.display = ""; tip("<b>" + y + "</b><br>" + ser.map((s) => '<span style="color:' + s[2] + '">●</span> ' + esc(s[0]) + ": " + (s[1][y - y0] == null ? "–" : fmt(s[1][y - y0], 3))).join("<br>"), e.clientX, e.clientY); });
  svg.querySelector("#hz").addEventListener("mouseleave", () => { xh.style.display = "none"; tip(null); });
  w.foot.innerHTML = ser.map((s) => '<span style="color:' + s[2] + '">●</span> ' + esc(s[0])).join(" &nbsp; ") + " · How much independence from government each central bank's law grants on paper, from 0 (none) to 1 (full), each year from 1970 to 2023. The two \"Median\" lines show the middle value across every place coded that year by each of two research teams (Romelli; Garriga). Open a place to add its own lines.";
}

/* ---------- the sky ---------- */
function stars() {
  let seed = 1977; const rnd = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
  const W = 1400, H = 1000, c = document.createElement("canvas"); c.width = W; c.height = H;
  const g = c.getContext("2d"); g.fillStyle = "#03040a"; g.fillRect(0, 0, W, H);
  [[.22, .30, 520, "48,58,92", .10], [.78, .68, 600, "70,52,86", .08], [.58, .14, 420, "42,74,84", .06]].forEach(([x, y, r, rgb, a]) => { const gr = g.createRadialGradient(x * W, y * H, 0, x * W, y * H, r); gr.addColorStop(0, "rgba(" + rgb + "," + a + ")"); gr.addColorStop(1, "rgba(" + rgb + ",0)"); g.fillStyle = gr; g.fillRect(0, 0, W, H); });
  const tints = ["255,255,255", "214,224,255", "236,232,246", "224,236,240"];
  for (let i = 0; i < 2600; i++) { g.beginPath(); g.arc(rnd() * W, rnd() * H, .25 + rnd() * .55, 0, 7); g.fillStyle = "rgba(" + tints[(rnd() * 4) | 0] + "," + (.15 + rnd() * .55) + ")"; g.fill(); }
  const el = $("#map"); el.style.background = '#03040a url(' + c.toDataURL("image/jpeg", .9) + ') repeat'; el.style.backgroundSize = W + "px " + H + "px";
  const drift = () => { const ct = map.getCenter(), z = map.getZoom(); el.style.backgroundPosition = Math.round(-ct.lng * 3) + "px " + Math.round(ct.lat * 3 + z * 6) + "px"; };
  map.on("move", drift); drift();
}

function REPAINT() { SEEN.clear(); if (typeof map !== "undefined" && map && map.getLayer && map.getLayer("c-fill")) setTimeout(() => { buildSide(); update(); }, 0); }
function update() { if ($("#sideBody")) markSide(); drawLegend(); paint(); drawList(); drawCharts(); if (S.sel) detail(S.sel); }
function init() {
  buildKey(); buildTr(); buildDock(); buildSide(); stars();
  fetch(BOUND_URL).then((r) => r.json()).then((geo) => { addLayers(geo); ready = true; update(); }).catch((e) => { console.warn("boundaries", e); });
  $("#detX").addEventListener("click", deselect);
  $("#detBack").addEventListener("click", () => goView(-1));
  $("#detFwd").addEventListener("click", () => goView(1));
  $("#worldBtn").addEventListener("click", wholeWorld);
  const gs = $("#gsum"); if (gs) { if (!D.GSUM) gs.remove(); else { gs.addEventListener("click", gsumBox); gs.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); gsumBox(); } }); } }
  $("#centerBtn").addEventListener("click", recenter);
  $("#zIn").addEventListener("click", () => map.zoomIn({ duration: 300 }));
  $("#zOut").addEventListener("click", () => map.zoomOut({ duration: 300 }));
  $("#toggleKey").addEventListener("click", () => { const p = $("#key"); p.classList.toggle("min"); $("#toggleKey").textContent = p.classList.contains("min") ? "+" : "−"; });
  $("#toggleTr").addEventListener("click", () => { const p = $("#tr"); p.classList.toggle("min"); $("#toggleTr").textContent = p.classList.contains("min") ? "Basemap +" : "−"; });
  if (innerWidth <= 820) { $("#key").classList.add("min"); $("#toggleKey").textContent = "+"; $("#tr").classList.add("min"); $("#toggleTr").textContent = "Basemap +"; }
  drawLegend(); drawList();
  map.jumpTo({ center: [12, 25], zoom: startZoom(), padding: { left: freeBox().L, right: freeBox().R, top: 0, bottom: 0 } });
}

/* ---------- about and sources ---------- */
const info = $("#info");
info.innerHTML = D.ABOUT;
const btn = $("#infoBtn");
const toggle = (open) => { const on = info.classList.toggle("open", typeof open === "boolean" ? open : undefined); btn.textContent = on ? "Close" : "About and sources"; };
document.addEventListener("keydown", (e) => { if (e.key !== "Escape") return; if (info.classList.contains("open")) toggle(false); else if (S.sel) deselect(); });
btn.addEventListener("click", toggle);
$("#infoClose").addEventListener("click", () => toggle(false));
btn.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); toggle(); } });
// Round 83: how much of each row the map has filled, in one small chart under the title.
(function coverageStrip() {
  const c = D.COV, el = document.getElementById("cov"); if (!c || !el) return;
  el.innerHTML = '<div class="covh">How complete each row is <button type="button" class="ib" title="What these figures mean">i</button></div><div class="ipop">' + esc(c.note.replace(/^Round \d+\. /, "").replace(/ Taken from.*$/, "")) + ' As of ' + esc(c.as_of) + '. A row below 100% has places where nothing was found yet; a blank on the map is not proof of nothing.</div>' +
    c.rows.map((r) => '<div class="covr" title="' + esc(r[0] + ": " + r[2]) + '"><span class="covl">' + esc(r[0]) + '</span><span class="covb"><i style="width:' + r[1] + '%"></i></span><span class="covn">' + r[1] + '%</span>' + (/of 192/.test(r[2]) ? '' : '<span class="covd">' + esc(r[2]) + '</span>') + '</div>').join("");
  const b = el.querySelector(".ib"); b.addEventListener("click", () => { b.classList.toggle("on"); el.querySelector(".ipop").classList.toggle("open"); });
})();
})();
