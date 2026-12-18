/* Nutrition layer for the eating page. Inlined into the page by apply_nutrition.py.
   It reads the foods the page already holds (the `items` array) and links each one to the
   nutrition table by Latin name or name key, so a food added later is picked up on load. */
(function () {
"use strict";
var holder = document.getElementById("nutrition-data");
if (!holder || typeof items === "undefined") return;
var N = JSON.parse(holder.textContent);
var T = N.T, LAB = N.labels;
var CLS = { A: ["fruit"], B: ["fruit"], C: ["fruit"], D: ["fruit"], E: ["fruit"], F: ["fruit"], H: ["flower"], I: ["pollen"],
            J: ["exudate"], K: ["mush", "fruit", "plant"], L: ["thallus", "plant"], M: ["seaweed", "thallus", "plant"] };
var EVERYWHERE = "RVUO";
var esc_ = function (t) { return String(t).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
var $n = function (id) { return document.getElementById(id); };

// ---------- link foods to the table ----------
var idx = new Map(), man = new Map();
N.P.forEach(function (p, pi) { p.i.forEach(function (id) { var k = p.c + "|" + id; if (!idx.has(k)) idx.set(k, pi); }); });
N.M.forEach(function (m) { man.set(m[0] + "|" + m[1] + "|" + m[2], m[3]); });
function binom(s) { var m = /^([A-Z][a-z-]+)\s+(?:[x×]\s*)?([a-z][a-z-]+)/.exec(s || ""); return m && !/^(sp|spp|var|subsp)$/.test(m[2]) ? m[1] + " " + m[2] : ""; }
function words(t) { return (t || "").toLowerCase().split(/[^a-z]+/).filter(function (w) { return w.length >= 4; }).map(function (w) { return w.slice(0, 4); }); }
function variant(h, it) {
  var alts = N.P[h].a; if (!alts) return h;
  var mine = words(it.n), best = h, bs = -1;
  [h].concat(alts).forEach(function (pi) { var d = words(N.P[pi].d), sc = 0; mine.forEach(function (w) { if (d.indexOf(w) >= 0) sc++; }); if (sc > bs) { bs = sc; best = pi; } });
  return best;
}
var keyNames = {};
items.forEach(function (it) { var b = binom(it.s) || it.s; (it.keys || "").split(",").filter(Boolean).forEach(function (k) { (keyNames[k] = keyNames[k] || new Set()).add(b); }); });
function link(it) {
  var k = man.get(it.c + "|n|" + it.n.toLowerCase()); if (k !== undefined) return k;
  k = man.get(it.c + "|p|" + (it.p || "").toLowerCase()); if (k !== undefined) return k;
  var cl = CLS[it.c]; if (!cl) return -1;
  if (it.c === "I" && !/pollen/i.test(it.p || "")) return -1;
  // The table holds fresh foods. A dried, cured or pressed form of one is a different food by weight.
  if (/\b(dried|cured|pickled|syrup|flour|powder|extract|oil)\b/i.test(it.p || "")) return -1;
  var b = binom(it.s), ids = b ? [b] : [];
  // A name key is used only when every food on the page that carries it has the same Latin name.
  (it.keys || "").split(",").filter(Boolean).forEach(function (q) { if (keyNames[q] && keyNames[q].size === 1) ids.push(q); });
  for (var a = 0; a < cl.length; a++) for (var j = 0; j < ids.length; j++) { var h = idx.get(cl[a] + "|" + ids[j]); if (h !== undefined) return variant(h, it); }
  return -1;
}
items.forEach(function (it) { it.nu = link(it); });
// ---------- where each plant lives without humans needed ----------
var AREAS = N.areas || {}, WILD = N.W || {}, PLANT = "ABCDEFGHIJN", areasOfC = {}, areasOfR = {};
Object.keys(AREAS).forEach(function (a) { AREAS[a][2].forEach(function (c) { (areasOfC[c] = areasOfC[c] || []).push(a); var r = N.reg[c]; if (r) (areasOfR[r] = areasOfR[r] || {})[a] = 1; }); });
items.forEach(function (it) { var w = WILD[binom(it.s)]; it.wa = w ? new Set((w[0] + "," + w[1]).split(",").filter(Boolean)) : null; });
// Which local areas each map square lies in (from make_cell_areas.py), so picked squares can be held to the same test.
var cellArea = {}; Object.keys(N.CA || {}).forEach(function (a) { N.CA[a].split(",").forEach(function (x) { var k = parseInt(x, 16); (cellArea[k] = cellArea[k] || []).push(a); }); });
function areasOfCells() { var s = {}; cells.forEach(function (k) { (cellArea[k] || []).forEach(function (a) { s[a] = 1; }); }); return Object.keys(s); }
// ---------- ratings worked out from the map records ----------
// Availability and "who it can feed" are worked out here for every food with records on the map, so a food
// added to the page later is rated by the same rule. Foods with no records keep the figures typed on their row.
var SEAS = N.S || {}, MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
function seasonOf(it) {
  var kind = "ABCDEFG".indexOf(it.c) >= 0 ? "fr" : "HIJ".indexOf(it.c) >= 0 ? "fl" : it.c === "K" ? "mu" : ""; if (!kind) return null;
  var g = /^([A-Z][a-z-]{2,})\s+spp?\.?$/.exec(it.s || ""), s = SEAS[(binom(it.s) || (g && g[1]) || "") + "|" + kind]; if (!s) return null;
  var ms = []; for (var m = 0; m < 12; m++) if (s[0] >> m & 1) ms.push(m);
  return { n: ms.length, ms: ms, hemi: s[2], kind: kind };
}
var MONTHS_L = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
// "fruits from July to September north of the equator", for the paragraph on each food.
function seasonProse(se) {
  var v = se.kind === "fl" ? "flowers" : se.kind === "mu" ? "comes up" : "fruits";
  if (se.n === 12) return v + " all year";
  var ms = se.ms, has = function (m) { return ms.indexOf((m + 12) % 12) >= 0; }, out = [];
  ms.forEach(function (m) { if (has(m - 1)) return; var e = m; while (has(e + 1) && (e + 1) % 12 !== m) e++; out.push(e === m ? "in " + MONTHS_L[m] : "from " + MONTHS_L[m] + " to " + MONTHS_L[e % 12]); });
  return v + " " + (out.length > 1 ? out.slice(0, -1).join(", ") + " and " + out[out.length - 1] : out[0]) + (se.hemi === "S" ? " south of the equator" : " north of the equator");
}
function monthText(ms) {   // runs of months: "Jul to Sep", "Nov to Feb" across the new year, "Feb to Aug, Oct to Nov"
  if (ms.length === 12) return "all year";
  var has = function (m) { return ms.indexOf((m + 12) % 12) >= 0; }, out = [];
  ms.forEach(function (m) { if (has(m - 1)) return; var e = m; while (has(e + 1) && (e + 1) % 12 !== m) e++; out.push(e === m ? MONTHS[m] : MONTHS[m] + " to " + MONTHS[e % 12]); });
  return out.join(", ");
}
var FEED_NEED = [[3, 1], [4, 2], [5, 3], [6, 4]];   // points for strong and for possible: one person, family, community, beyond
items.forEach(function (it) {
  if (!it.rt || "ABCDEFGHIJKLM".indexOf(it.c) < 0) return;
  var S = it.ce.length; if (!S) return;
  var parts = {}; it.cl.forEach(function (c) { var r = N.reg[c]; if (r) parts[r] = 1; });
  var P = Object.keys(parts).length, find = it.st === "S";
  var av = find ? 1 : S >= 100 && P >= 3 ? 3 : S >= 25 ? 2 : 1;
  it.avw = S.toLocaleString() + (S === 1 ? " map square" : " map squares") + " in " + P + (P === 1 ? " part" : " parts") + " of the world" + (find ? "; set to one because it has to be found" : "");
  var w = [], pts = 0, a;
  a = S >= 300 ? 3 : S >= 100 ? 2 : S >= 25 ? 1 : 0; pts += a; w.push("recorded in " + S.toLocaleString() + (S === 1 ? " map square" : " map squares") + " (" + a + ")");
  var se = seasonOf(it);
  if (se && se.n) { a = se.n >= 6 ? 2 : se.n >= 3 ? 1 : 0; pts += a; w.push((se.kind === "fl" ? "in flower " : se.kind === "mu" ? "found " : "in fruit ") + (se.n === 12 ? "all year" : se.n + (se.n === 1 ? " month" : " months") + " of the year, " + monthText(se.ms) + (se.hemi === "S" ? " south of the equator" : " north of the equator")) + " (" + a + ")"); }
  else w.push("season not known (0)");
  var prep = (it.prep || "").split(", "), dry = prep.indexOf("dried") >= 0, meal = prep.indexOf("flour or meal") >= 0;
  a = dry || meal ? 1 : 0; pts += a; w.push(a ? "keeps when " + (dry && meal ? "dried or ground to meal" : dry ? "dried" : "ground to meal") + " (1)" : "not on record as dried or ground to meal (0)");
  var p = it.nu >= 0 ? N.P[it.nu] : null, kc = p && p.b !== "dry" ? p.v.kcal : undefined;
  if (kc !== undefined) { a = kc >= 100 ? 1 : kc < 30 ? -1 : 0; pts += a; w.push(fmt(kc) + " kcal per 100 g (" + (a > 0 ? "1" : a < 0 ? "\u22121" : "0") + ")"); }
  else w.push("energy not on record (0)");
  var f = FEED_NEED.map(function (n, i) { return find ? (i === 0 && pts >= 1 ? 2 : 1) : pts >= n[0] ? 3 : pts >= n[1] ? 2 : 1; });
  it.rt = av + it.rt[1] + f.join("") + it.rt[6];
  it.fwx = { S: S, find: find, dry: dry, meal: meal, kc: kc, kcT: kc !== undefined ? fmt(kc) : "", seT: se && se.n ? seasonProse(se) : "" };
  it.fw = "<b>" + (pts < 0 ? "\u2212" + -pts : pts) + " of 7 points:</b> " + w.join("; ") + "." + (find ? " It has to be found (washed up, dropped or already dead), so it is set no higher than possible for one person." : "");
});
// ---------- what the plant hazard notes name ----------
var HZ = N.H || {};
function andList(a) { return a.length > 1 ? a.slice(0, -1).join(", ") + " and " + a[a.length - 1] : a[0] || ""; }
items.forEach(function (it) {
  var h = it.haz && HZ[binom(it.s)]; if (!h) return;
  it.hzx = h.map(function (x) { return x[0] + (x[1].length ? " in the " + andList(x[1]) : "") + (x[2].length ? " (" + x[2].join(", ") + ")" : ""); }).join("; ");
});
var linked = items.filter(function (it) { return it.nu >= 0; });
var counted = linked.filter(function (it) { return N.P[it.nu].v.kcal !== undefined; });

// ---------- settings, targets, units ----------
var opt = { kcal: T.energy, kg: T.kg, units: "m", st: { E: true, S: true, Q: false }, scope: "?", nohaz: false, wild: true, limits: true, next: true, capOn: true, dayOn: true, cap: 500, day: 4000, off: {}, out: {} };
var cells = new Set();
function target(code) { if (code === "kcal") return opt.kcal; if (T.min[code] !== undefined) return T.min[code]; if (T.perkg[code] !== undefined) return T.perkg[code] * opt.kg; return null; }
var TCODES = Object.keys(T.min).concat(Object.keys(T.perkg));
function fmt(v) { if (!v) return "0"; var a = Math.abs(v); return a >= 100 ? Math.round(v).toLocaleString() : a >= 10 ? (Math.round(v * 10) / 10).toString() : a >= 1 ? (Math.round(v * 100) / 100).toString() : Number(v.toPrecision(2)).toString(); }
function weight(g) {
  if (opt.units === "m") return g >= 1000 ? (Math.round(g / 10) / 100) + " kg" : (g < 20 ? Math.round(g * 10) / 10 : Math.round(g)).toLocaleString() + " g";
  var oz = g / 28.3495; if (oz < 16) return (oz < 1 ? Math.round(oz * 100) / 100 : Math.round(oz * 10) / 10) + " oz";
  var lb = Math.floor(oz / 16), r = Math.round((oz - lb * 16) * 10) / 10; if (r >= 16) { lb++; r = 0; } return lb + " lb" + (r ? " " + r + " oz" : "");
}
function pctText(p) { return p > 0 && p < 1 ? "under 1%" : Math.round(p).toLocaleString() + "%"; }
// One bar, drawn to scale against the longest bar in its table (top = that bar's percent, at least 100).
// A mark shows 100% of the target; a second mark shows the upper limit when it falls inside the scale.
function bar(pct, limPct, kind, top) {
  top = Math.max(100, top || 100);
  var pos = function (p) { return Math.max(0, Math.min(100, 100 * p / top)); };
  var over = limPct !== null && limPct !== undefined && pct > limPct;
  var cls = over ? " over" : kind === "lim" ? " lim" : pct >= 99 ? " full" : "";
  var h = '<span class="nbar' + cls + '"><i style="width:' + pos(pct) + '%"></i><b class="t100" style="left:' + pos(100) + '%" title="' + (kind === "lim" ? "The upper limit" : kind === "ref" ? "The reference amount" : "100% of the target") + '"></b>';
  if (limPct !== null && limPct !== undefined && kind !== "lim" && limPct <= top) h += '<b class="tlim" style="left:' + pos(limPct) + '%" title="The upper limit"></b>';
  return h + "</span>";
}

// ---------- one food's figures ----------
function basis(p) { return p.b === "dry" ? "100 g dried" : "100 g"; }
window.nutRow = function (it) { return nutRow0(it); };
function nutRow0(it) {
  if (it.nu === undefined || it.nu < 0) return "";
  var p = N.P[it.nu], n = Object.keys(p.v).length, head;
  if (n) head = "Nutrition per " + basis(p) + ": " + (p.v.kcal !== undefined ? fmt(p.v.kcal) + " kcal, " : "") + n + " figures on record";
  else head = "Nutrition: ranges on record, weight basis not stated";
  return '<details class="nud" data-nu="' + it.i + '"><summary>' + head + '</summary><div class="nub"></div></details>';
}
function foodTable(p) {
  var h = "";
  var rows = N.codes.filter(function (c) { return p.v[c] !== undefined; });
  if (rows.length) {
    h += '<table class="ntab"><thead><tr><th>Per ' + basis(p) + '</th><th>Amount</th><th colspan="2">Share of a day\'s target</th></tr></thead><tbody>';
    var ftop = 100; rows.forEach(function (c) { var t = target(c); if (t) ftop = Math.max(ftop, 100 * p.v[c] / t); });
    rows.forEach(function (c) {
      var t = target(c), v = p.v[c], pct = t ? 100 * v / t : null;
      h += "<tr><td>" + LAB[c][0] + "</td><td>" + fmt(v) + " " + LAB[c][1] + "</td><td>" + (pct === null ? "" : pctText(pct)) + "</td><td>" + (pct === null ? "" : bar(pct, null, null, ftop)) + "</td></tr>";
    });
    h += "</tbody></table>";
    var miss = TCODES.filter(function (c) { return p.v[c] === undefined; }).map(function (c) { return LAB[c][0]; });
    if (miss.length) h += '<p class="nnote"><b>No figure on record for:</b> ' + miss.join(", ") + ". A blank is not a zero.</p>";
  }
  if (p.d) h += '<p class="nnote"><b>Figures are for:</b> ' + esc_(p.d) + ".</p>";
  h += spread(p);
  if (p.e) h += '<p class="nnote">The energy figure is worked out from the protein, fat and carbohydrate on record (4, 9 and 4 kcal per gram).</p>';
  var rr = p.r ? N.codes.filter(function (c) { return p.r[c] && p.v[c] === undefined; }) : [];
  if (rr.length) h += '<p class="nnote"><b>Also on record, in parts per million, without saying whether the sample was weighed fresh or dried:</b> ' +
    rr.map(function (c) { var x = p.r[c]; return LAB[c][0] + " " + (x.length > 1 ? fmt(x[0]) + " to " + fmt(x[1]) : fmt(x[0])); }).join("; ") + ". These are shown as recorded and are not counted in the combos.</p>";
  return h;
}
document.addEventListener("toggle", function (e) {
  var d = e.target; if (!d.classList || !d.classList.contains("nud") || !d.open || d.dataset.done) return;
  d.dataset.done = "1"; d.querySelector(".nub").innerHTML = foodTable(N.P[items[+d.dataset.nu].nu]);
}, true);

// ---------- linear programme (two-phase simplex) ----------
function simplex(c, A, types, b) {
  var m = A.length, n = c.length, nart = 0, i, j;
  for (i = 0; i < m; i++) if (types[i] > 0) nart++;
  var W = n + m + nart + 1, Tb = [], basisv = new Int32Array(m), ai = n + m;
  for (i = 0; i < m; i++) { var r = new Float64Array(W); r.set(A[i]); if (types[i] > 0) { r[n + i] = -1; r[ai] = 1; basisv[i] = ai++; } else { r[n + i] = 1; basisv[i] = n + i; } r[W - 1] = b[i]; Tb.push(r); }
  function pivot(l, e, z) {
    var pr = Tb[l], pv = pr[e], k, q;
    for (k = 0; k < W; k++) pr[k] /= pv;
    for (q = 0; q < m; q++) { if (q === l) continue; var f = Tb[q][e]; if (f !== 0) { var rw = Tb[q]; for (k = 0; k < W; k++) rw[k] -= f * pr[k]; } }
    if (z) { var g = z[e]; if (g !== 0) for (k = 0; k < W; k++) z[k] -= g * pr[k]; }
    basisv[l] = e;
  }
  function run(cost, ncols) {
    var z = new Float64Array(W), k, q;
    for (k = 0; k < W - 1; k++) z[k] = cost[k];
    for (q = 0; q < m; q++) { var cb = cost[basisv[q]]; if (cb !== 0) { var rw = Tb[q]; for (k = 0; k < W; k++) z[k] -= cb * rw[k]; } }
    for (var iter = 0; iter < 60000; iter++) {
      var e = -1, best = -1e-9;
      if (iter < 4000) { for (k = 0; k < ncols; k++) if (z[k] < best) { best = z[k]; e = k; } }
      else { for (k = 0; k < ncols; k++) if (z[k] < -1e-9) { e = k; break; } }
      if (e < 0) return -z[W - 1];
      var l = -1, mr = Infinity;
      for (q = 0; q < m; q++) { var a = Tb[q][e]; if (a > 1e-9) { var ratio = Tb[q][W - 1] / a; if (ratio < mr - 1e-12 || (Math.abs(ratio - mr) <= 1e-12 && l >= 0 && basisv[q] < basisv[l])) { mr = ratio; l = q; } } }
      if (l < 0) return -Infinity;
      pivot(l, e, z);
    }
    return NaN;
  }
  if (nart) {
    var c1 = new Float64Array(W - 1); for (j = n + m; j < W - 1; j++) c1[j] = 1;
    var v1 = run(c1, W - 1); if (!(v1 < 1e-7)) return null;
    for (i = 0; i < m; i++) if (basisv[i] >= n + m) { var bj = -1, bv = 1e-7; for (j = 0; j < n + m; j++) if (Math.abs(Tb[i][j]) > bv) { bv = Math.abs(Tb[i][j]); bj = j; } if (bj >= 0) pivot(i, bj, null); }
  }
  var c2 = new Float64Array(W - 1); c2.set(c);
  var v = run(c2, n + m); if (!isFinite(v)) return null;
  var x = new Float64Array(n); for (i = 0; i < m; i++) if (basisv[i] < n) x[basisv[i]] = Tb[i][W - 1];
  return x;
}

// ---------- which foods are in play ----------
function hasAny(set, list) { for (var q = 0; q < list.length; q++) if (set.has(list[q])) return true; return false; }
function inScope(it, o) {
  var scope = o.scope, plant = PLANT.indexOf(it.c) >= 0;
  if (scope === "?") return false;
  // Whole world: a plant counts if it lives wild without humans needed anywhere.
  if (!scope) return !plant || !o.wild || (!!it.wa && it.wa.size > 0);
  if (EVERYWHERE.indexOf(it.c) >= 0 && !it.cl.length) return true;
  if (scope === "S") {
    var inSq = false; for (var q = 0; q < it.ce.length; q++) if (cells.has(it.ce[q])) { inSq = true; break; }
    // Squares: recorded there, and for a plant, also living wild in a local area the squares lie in.
    if (!inSq || !plant || !o.wild) return inSq;
    return !!it.wa && hasAny(it.wa, areasOfCells());
  }
  var code = scope.slice(2), rec, wildAreas;
  if (scope[0] === "A") { var cs = AREAS[code] ? AREAS[code][2] : []; rec = it.cl.some(function (c) { return cs.indexOf(c) >= 0; }); wildAreas = [code]; }
  else if (scope[0] === "C") { rec = it.cl.indexOf(code) >= 0; wildAreas = areasOfC[code] || []; }
  else { rec = it.r === code || it.r === "WW" || it.cl.some(function (c) { return N.reg[c] === code; }); wildAreas = Object.keys(areasOfR[code] || {}); }
  // Fungi, seaweeds and animal foods are counted where they have been recorded. A plant is counted where it
  // is native or lives wild after being introduced; a planted one only for the Plants slavery list (wild: false).
  if (!plant) return rec;
  var wildHere = !!it.wa && hasAny(it.wa, wildAreas);
  return o.wild ? wildHere : (wildHere || rec);
}
function pool(o) {
  var by = new Map();
  counted.forEach(function (it) {
    if (!o.st[it.st] || (it.c === "O" && it.n === "Water") || o.out[it.nu] || (o.nohaz && it.haz) || !inScope(it, o)) return;
    var g = by.get(it.nu); if (!g) by.set(it.nu, g = { pi: it.nu, p: N.P[it.nu], its: [] }); g.its.push(it);
  });
  return Array.from(by.values());
}

// ---------- build one combo ----------
function solve(o, weights) {
  var foods = pool(o), n = foods.length; if (!n) return { foods: [], none: true };
  var mins = [["kcal", o.kcal]].concat(TCODES.filter(function (c) { return !o.off[c]; }).map(function (c) { return [c, T.min[c] !== undefined ? T.min[c] : T.perkg[c] * o.kg]; }));
  var maxs = [["kcal", o.kcal * 1.1]]; if (o.limits) Object.keys(T.max).forEach(function (c) { maxs.push([c, T.max[c]]); });
  // Aim 1% past each target and 1% inside each limit, so that rounding to whole grams cannot tip a combo under.
  var ns = mins.length, nv = n + ns, UP = 1.01, DOWN = 0.99, A = [], ty = [], b = [], k, j, row;
  var val = function (f, code) { return f.p.v[code] || 0; };
  for (k = 0; k < ns; k++) { row = new Float64Array(nv); for (j = 0; j < n; j++) row[j] = val(foods[j], mins[k][0]) / (mins[k][1] * UP); row[n + k] = 1; A.push(row); ty.push(1); b.push(1); }
  for (k = 0; k < maxs.length; k++) { row = new Float64Array(nv); for (j = 0; j < n; j++) row[j] = val(foods[j], maxs[k][0]) / (maxs[k][1] * DOWN); A.push(row); ty.push(-1); b.push(1); }
  if (o.sugarMax > 0) { row = new Float64Array(nv); for (j = 0; j < n; j++) row[j] = (foods[j].p.v.sugar || 0) / (o.sugarMax * DOWN); A.push(row); ty.push(-1); b.push(1); }
  if (o.dayOn) { row = new Float64Array(nv); for (j = 0; j < n; j++) row[j] = 100 / o.day; A.push(row); ty.push(-1); b.push(1); }
  if (o.capOn) for (j = 0; j < n; j++) { row = new Float64Array(nv); row[j] = 100 / o.cap; A.push(row); ty.push(-1); b.push(1); }
  var wj = function (q) { return (weights ? weights[foods[q].pi] || 1 : 1) / 40; };
  // Step 1: find the smallest total shortfall.
  var c = new Float64Array(nv); for (j = 0; j < n; j++) c[j] = wj(j) * 1e-5; for (k = 0; k < ns; k++) c[n + k] = 1;
  var x = simplex(c, A, ty, b); if (!x) return { foods: [], fail: true };
  if (window.nutDebug) window.nutLast = { A: A.map(function (r) { return Array.from(r); }), ty: ty, b: b, c: Array.from(c), x: Array.from(x) };
  var gap = 0; for (k = 0; k < ns; k++) gap += x[n + k];
  // Step 2: keep every target at least as well reached as step 1 managed, and use the least food (by weight, steered
  // by the weights). When something is short this still runs, holding the short targets at what step 1 reached,
  // so that different sets can be drawn even where no set reaches everything.
  var A2 = A.map(function (rw) { return rw.subarray(0, n); }), c2 = new Float64Array(n); for (j = 0; j < n; j++) c2[j] = wj(j);
  // The first set holds them exactly; later sets may fall up to 5% further short on them, which is what lets them differ.
  var b2 = b.slice(); if (gap >= 1e-6) for (k = 0; k < ns; k++) if (x[n + k] > 1e-9) b2[k] = Math.max(0, (1 - x[n + k]) * (weights ? 0.95 : 1) - 1e-7);
  var x2 = simplex(c2, A2, ty, b2); if (x2) x = x2;
  var chosen = []; for (var q = 0; q < n; q++) { var g = x[q] * 100; g = g < 20 ? Math.round(g * 10) / 10 : Math.round(g); if (g >= 0.1) chosen.push({ f: foods[q], g: g }); }
  chosen.sort(function (a, b2) { return b2.g - a.g; });
  var tot = {}; N.codes.forEach(function (cd) { var s = 0; chosen.forEach(function (ch) { s += val(ch.f, cd) * ch.g / 100; }); tot[cd] = s; });
  var cover = mins.map(function (mn) { return { c: mn[0], t: mn[1], v: tot[mn[0]], pct: 100 * tot[mn[0]] / mn[1], have: foods.filter(function (f) { return f.p.v[mn[0]] !== undefined; }).length }; });
  var short = cover.filter(function (cv) { return cv.pct < 99; });
  return { foods: chosen, tot: tot, cover: cover, short: short, complete: !short.length, n: n, pool: foods.map(function (f) { return f.pi; }), weight: chosen.reduce(function (s, ch) { return s + ch.g; }, 0) };
}
window.nutSolve = solve; window.nutOpt = opt; window.nutData = N; window.nutCells = cells;
window.nutApi = { startPick: function (f) { startPick(f); }, cellCount: function () { return cells.size; }, N: N, LAB: LAB, esc: esc_, binom: binom, opt: opt, inScope: inScope, TCODES: TCODES, target: target, weight: weight, solve: solve, fmt: fmt, bar: function (a, b, c, d) { return bar(a, b, c, d); }, pctText: function (x) { return pctText(x); }, T: T };

// ---------- the panels ----------
var REGN = typeof REG !== "undefined" ? REG : {};
var regOpts = ["AF", "AS", "EU", "NA", "LA", "OC"].map(function (r) { return '<option value="R:' + r + '">' + REGN[r] + "</option>"; }).join("");
var ccs = {}; counted.forEach(function (it) { it.cl.forEach(function (c) { ccs[c] = 1; }); });
var ccOpts = Object.keys(ccs).filter(function (c) { return CNAME[c]; }).sort(function (a, b) { return CNAME[a].localeCompare(CNAME[b]); }).map(function (c) { return '<option value="C:' + c + '">' + CNAME[c] + "</option>"; }).join("");
var byCont = {}; Object.keys(AREAS).forEach(function (a) { (byCont[AREAS[a][1]] = byCont[AREAS[a][1]] || []).push(a); });
var areaOpts = Object.keys(byCont).sort().map(function (c) { return '<optgroup label="Local area: ' + c + '">' + byCont[c].sort(function (x, y) { return AREAS[x][0].localeCompare(AREAS[y][0]); }).map(function (a) { return '<option value="A:' + a + '">' + esc_(AREAS[a][0]) + "</option>"; }).join("") + "</optgroup>"; }).join("");
var sec = document.createElement("section"); sec.className = "hpanel"; sec.id = "hp9"; sec.hidden = true;
sec.innerHTML = '<h2>Nutrition and Full-Day Combos</h2><div class="inner nutp">' +
  '<p id="nutLede"></p>' +
  '<div class="nform">' +
  '<label>Place the foods come from<select id="nuScope"><option value="?">Choose your local area</option><optgroup label="Map or whole world"><option value="S">Squares picked on the map</option><option value="">Whole world</option></optgroup>' + areaOpts + '<optgroup label="Part of the world">' + regOpts + '</optgroup><optgroup label="Country">' + ccOpts + "</optgroup></select></label>" +
  '<label>Or mark the place on the map<button class="btn mini" id="nuPick" type="button">Pick squares on the map</button></label>' +
  '<label>Daily Calorie Goal (kcal)<input id="nuKcal" type="number" min="1200" max="4000" step="50" value="' + opt.kcal + '"></label>' +
  '<label><span id="nuKgLab">Body weight (kg)</span><input id="nuKg" type="number" min="30" max="400" step="1" value="' + opt.kg + '"></label>' +
  '<label class="nanim">Animal found (sets the figures used for meat, organs, fat, roe and eggs)<span class="nanw"><input id="nuAnimalQ" type="search" autocomplete="off" spellcheck="false" placeholder="Not known: middle of all animals. Type to search" role="combobox" aria-expanded="false" aria-controls="nuAnimalL"><span class="nanl" id="nuAnimalL" role="listbox" hidden></span></span><select id="nuAnimal" hidden><option value="">Not known: use the middle figure of every wild animal measured</option></select></label>' +
  '<div class="nchk"><span>Use foods marked</span><label><input type="checkbox" id="nuE" checked> Green light</label><label><input type="checkbox" id="nuS" checked> Situational green light</label><label><input type="checkbox" id="nuQ"> Your call</label></div>' +
  '<div class="nchk"><label><input type="checkbox" id="nuNext" checked> If a target cannot be reached, show the next least unethical foods that hold it</label><label><input type="checkbox" id="nuHaz"> Leave out foods with a safety warning</label></div>' +
  '<div class="nchk"><label><input type="checkbox" id="nuLim" checked> Keep every nutrient under its safe upper limit</label></div>' +
  '<details class="ntg nmore"><summary>More settings (all optional)</summary><div class="nform nsub">' +
  '<label>Weights in<select id="nuUnits"><option value="m">kilograms and grams</option><option value="u">pounds and ounces</option></select></label>' +
  '<label><span><input type="checkbox" id="nuCapOn" checked> Most of any one food (g)</span><input id="nuCap" type="number" min="50" max="5000" step="50" value="500"></label>' +
  '<label><span><input type="checkbox" id="nuDayOn" checked> Most food in a day (g)</span><input id="nuDay" type="number" min="1500" max="12000" step="100" value="4000"></label>' +
  '<label><span><input type="checkbox" id="nuSugarOn"> Most sugar in a day (g)</span><input id="nuSugar" type="number" min="1" max="500" step="5" value="55"><span class="nnote">No official ceiling exists for sugar inside whole fruit; 25 to 50 g are the ceilings set for added sugar and juice.</span></label>' +
  '</div></details>' +
  '<details class="ntg"><summary>Targets to reach (untick any you cover another way, such as vitamin D from sunlight)</summary><div id="nuTargets"></div></details>' +
  '<div class="nbtns"><button class="btn" id="nuGo" type="button">Build combos</button><button class="btn" id="nuAgain" type="button">More combos</button><button class="btn mini" id="nuBack" type="button" hidden>Put back the foods I left out</button></div>' +
  "</div>" +
  '<div id="nuGrid"></div><div id="nuOut"></div>' +
  '<h3>Richest foods for each target</h3><p>The five foods with the most of each nutrient per 100 g, among the foods in play above.</p><div id="nuRich"><button class="btn mini" id="nuRichGo" type="button">Show the list</button></div><div id="nuNextOut"></div>' +
  N.static + "</div>";
$n("info").appendChild(sec);
var sec2 = document.createElement("section"); sec2.className = "hpanel"; sec2.id = "hp10"; sec2.hidden = true;
sec2.innerHTML = '<h2>Helpers and Pairings</h2><div class="inner nutp">' + N.helpers + "</div>";
$n("info").appendChild(sec2);
var sec3 = document.createElement("section"); sec3.className = "hpanel"; sec3.id = "hp13"; sec3.hidden = true;
sec3.innerHTML = '<h2>Asking Them: AI and Animal and Plant Communication</h2><div class="inner nutp">' +
'<p><b>Where it stands.</b> No technology can yet ask a nonhuman a question and get its answer back. Current tools read signals: a call that goes with distress, or the electric signal a plant gives off when it is thirsty or cut.</p>' +
'<p><b>Open to anyone now.</b> An open animal-sound model answers plain-language questions about a recording. It names the species, sorts the call type and estimates life stage. It learned mostly from birds. A handheld plant sensor clips to a plant with two probes and reads its electric signals for water and stress.</p>' +
'<p><b>In research only.</b></p><ul>' +
'<li><b>Hoofed animals.</b> A model sorted calls from seven species into positive or negative feeling with 89.49% accuracy. For cows, no system yet translates calls into human language.</li>' +
'<li><b>Zebra finches.</b> Eleven core calls and their meanings have been worked out. A sound model now exchanges calls with live birds in real time.</li>' +
'<li><b>Sperm whales.</b> Two vowel-like sounds have been found in their clicks. What each one means is still unknown.</li>' +
'<li><b>Dolphins.</b> A model trained on wild dolphin recordings produces new dolphin-like sound sequences. Field researchers run it on phones.</li>' +
'<li><b>Plants.</b> Stressed plants give off clicks between 20 and 100 kHz, above human hearing. Software told plant species and stress types apart more than 70% of the time. Female moths choosing where to lay eggs treat the clicks of dried-out plants as a cue.</li></ul>' +
'<p><b>Held privately.</b></p><ul>' +
'<li><b>Pig barns.</b> A commercial system listens for coughs in kept pigs and alerts the farmer. Its stated aims include production efficiency.</li>' +
'<li><b>Crops.</b> One company holds a private record of more than 1.2 million plant-days of electrical signals, and sells growers alerts for drought, nutrient shortage and pests before symptoms show.</li>' +
'<li>No evidence of secret government or military translation programs was found, so none is claimed here.</li></ul>' +
'<p><b>Coming.</b> A US$10 million grand prize waits for the first team to show independent two-way communication. Its founders say that goal is still out of reach.</p>' +
'<p><b>How to use this for a food question.</b></p><ol>' +
'<li>Check whether the being gives a readable distress signal when the food is taken, such as a cut, a pull, or a disturbed nest.</li>' +
'<li>If it does, treat that as a no.</li>' +
'<li>If no tool can read that being yet, the question stays open. Open is not a yes.</li></ol>' +
'</div>';
$n("info").appendChild(sec3);
function topBtn(id, p, text) { var b = document.createElement("button"); b.className = "hbtn"; b.id = id; b.type = "button"; b.dataset.p = p; b.setAttribute("aria-expanded", "false"); b.textContent = text; return b; }
var nb = topBtn("nutBtn", "9", "Nutrition and Full-Day Combos"), hb = topBtn("helpBtn", "10", "Helpers and Pairings"), ab = topBtn("askBtn", "13", "Asking Them");
var wb = $n("whyBtn"), tb = document.createElement("div"); tb.id = "topbtns"; wb.parentNode.insertBefore(tb, wb); tb.appendChild(wb); tb.appendChild(nb); tb.appendChild(hb); tb.appendChild(ab);
nb.addEventListener("click", function () { showInfo("9"); if (!$n("hp9").hidden) lede(); });
hb.addEventListener("click", function () { showInfo("10"); });
ab.addEventListener("click", function () { showInfo("13"); });
$n("nuTargets").innerHTML = TCODES.slice().sort(function (a, b) { return LAB[a][0].localeCompare(LAB[b][0]); }).map(function (c) { return '<label><input type="checkbox" data-t="' + c + '" checked> ' + LAB[c][0] + "</label>"; }).join("");

function readOpt() {
  var num = function (id, lo, hi, d) { var v = +$n(id).value; return isFinite(v) && v >= lo && v <= hi ? v : d; };
  opt.scope = $n("nuScope").value; opt.kcal = num("nuKcal", 1200, 4000, T.energy);
  var u = $n("nuUnits").value;
  if (u !== opt.units) { var cur = +$n("nuKg").value || 0; $n("nuKg").value = Math.round(u === "u" ? cur * 2.20462 : cur / 2.20462); opt.units = u; $n("nuKgLab").textContent = u === "u" ? "Body weight (lb)" : "Body weight (kg)"; }
  var w = +$n("nuKg").value; if (opt.units === "u") w = w / 2.20462; opt.kg = isFinite(w) && w >= 30 && w <= 180 ? w : T.kg;
  opt.st = { E: $n("nuE").checked, S: $n("nuS").checked, Q: $n("nuQ").checked }; opt.nohaz = $n("nuHaz").checked; opt.wild = true; opt.capOn = $n("nuCapOn").checked; opt.dayOn = $n("nuDayOn").checked; opt.cap = num("nuCap", 50, 5000, 500); opt.day = num("nuDay", 1500, 12000, 4000);
  opt.sugarMax = $n("nuSugarOn").checked ? num("nuSugar", 1, 500, 0) : 0; opt.limits = $n("nuLim").checked; opt.next = $n("nuNext").checked;
  opt.off = {}; $n("nuTargets").querySelectorAll("input").forEach(function (i) { if (!i.checked) opt.off[i.dataset.t] = 1; });
}
function lede() {
  readOpt(); var inplay = pool(opt).length;
  $n("nutLede").innerHTML = "<b>" + linked.length.toLocaleString() + "</b> of the " + items.length.toLocaleString() + " foods on this page have nutrition figures on record. Open any of them in the foods box to see its figures. <b>" + counted.length.toLocaleString() + "</b> of them can be used in the sums here. The others have no figures for energy, or for the protein, fat and carbohydrate that energy is worked out from, so there is no way to tell when enough of them has been eaten." +
    "<br><br>Choose your local area and press Build combos. The results come in two parts. The first is a table of all the sets side by side: each column is one set of foods, with how much of each, worked out to cover every daily target, or to come as close as the foods in the place allow. The second, below it, shows one set at a time in full: its foods, then every nutrient it gives and how much of each target it reaches. Click a set's name in the table, or use the buttons at the top of the second part, to choose which set it shows. More combos adds more sets to the table." +
    (opt.scope === "?" ? " <b>No place is chosen yet.</b>" : " With the settings below, <b>" + inplay.toLocaleString() + "</b> different foods can be drawn on" + (opt.scope === "S" ? ", from " + cells.size + (cells.size === 1 ? " square" : " squares") + " picked on the map" : "") + ".");
  var so = $n("nuScope").querySelector('option[value="S"]'); if (so) so.textContent = "Squares picked on the map (" + cells.size + ")";
}
var used = {}, lastR = null, combos = [], pickC = 0, SETS = 6;
// Several different sets at once: the first is the plain answer, each one after it is steered away from the foods
// already used, so the columns differ. Sets that come out the same as an earlier one are dropped.
function build(more) {
  readOpt(); lede();
  if (!more) { used = {}; combos = []; pickC = 0; }
  var want = combos.length + SETS, tries = 0, seen = {};
  combos.forEach(function (r) { seen[key(r)] = 1; });
  while (combos.length < want && tries < SETS * 3) {
    tries++;
    var w = null;
    if (combos.length) { w = {}; N.P.forEach(function (_, pi) { w[pi] = 1 + 3 * Math.random() + 4 * (used[pi] || 0); }); }
    var r = solve(opt, w);
    if (!r.foods || !r.foods.length) { if (!combos.length) { $n("nuGrid").innerHTML = ""; show(r); return; } break; }
    r.foods.forEach(function (ch) { used[ch.f.pi] = (used[ch.f.pi] || 0) + 1; });
    var k = key(r); if (seen[k]) continue; seen[k] = 1; combos.push(r);
  }
  grid(); show(combos[pickC]);
}
function key(r) { return r.foods.map(function (ch) { return ch.f.pi + ":" + Math.round(ch.g); }).sort().join(","); }
function grid() {
  var g = $n("nuGrid"); if (!combos.length) { g.innerHTML = ""; return; }
  var rows = {}, order = [];
  combos.forEach(function (r, ci) { r.foods.forEach(function (ch) { var pi = ch.f.pi; if (!rows[pi]) { rows[pi] = { f: ch.f, g: {} }; order.push(pi); } rows[pi].g[ci] = ch.g; }); });
  // Foods found in the most sets first, then by name.
  order.sort(function (a, b) { return Object.keys(rows[b].g).length - Object.keys(rows[a].g).length || rows[a].f.its[0].n.localeCompare(rows[b].f.its[0].n); });
  var cls = function (ci) { return ci === pickC ? ' class="ncsel"' : ""; };
  var h = '<h3 class="nparth">All sets side by side</h3><p class="nnote">Every set at once. Each column is one set of foods; read down it for the foods and how much of each. A dash means that set does not use the food. Foods used in the most sets are listed first, and each set\'s totals are at the bottom. Click a set\'s name to show it in full below.</p><div class="ngridw"><table class="ntab ngrid"><thead><tr><th>Food</th>' +
    combos.map(function (r, ci) { return "<th" + cls(ci) + '><button class="ncol" type="button" data-c="' + ci + '" data-tip="Set ' + (ci + 1) + '|Shows this set\'s full figures below the table: every nutrient, how much of its target it reaches, and its upper limit.">Set ' + (ci + 1) + "</button></th>"; }).join("") + "</tr></thead><tbody>";
  order.forEach(function (pi) {
    var row = rows[pi], it = row.f.its[0];
    h += '<tr><td><b>' + esc_(it.n) + "</b>" + (it.p ? ' <span class="npart">' + esc_(it.p) + "</span>" : "") + "</td>" +
      combos.map(function (r, ci) { var v = row.g[ci]; return "<td" + cls(ci) + ">" + (v ? weight(v) + (row.f.p.b === "dry" ? " dried" : "") : "–") + "</td>"; }).join("") + "</tr>";
  });
  h += "</tbody><tfoot>" +
    "<tr><td>Total weight</td>" + combos.map(function (r, ci) { return "<td" + cls(ci) + ">" + weight(r.weight) + "</td>"; }).join("") + "</tr>" +
    "<tr><td>Energy</td>" + combos.map(function (r, ci) { return "<td" + cls(ci) + ">" + Math.round(r.tot.kcal).toLocaleString() + " kcal</td>"; }).join("") + "</tr>" +
    "<tr><td>Number of foods</td>" + combos.map(function (r, ci) { return "<td" + cls(ci) + ">" + r.foods.length + "</td>"; }).join("") + "</tr>" +
    "<tr><td>Targets</td>" + combos.map(function (r, ci) { return "<td" + cls(ci) + ">" + (r.complete ? "all reached" : "short on " + r.short.map(function (x) { return LAB[x.c][0]; }).join(", ")) + "</td>"; }).join("") + "</tr>" +
    "</tfoot></table></div>";
  g.innerHTML = h;
}
function nameOf(g) {
  var it = g.its[0], more = g.its.length - 1;
  return "<b>" + esc_(it.n) + "</b>" + (it.s && it.s.toLowerCase() !== it.n.toLowerCase() ? " <i>" + esc_(it.s) + "</i>" : "") + (it.p ? ' <span class="npart">' + esc_(it.p) + "</span>" : "") +
    (more > 0 ? ' <span class="npart">(or any of ' + more + " other " + (more === 1 ? "row" : "rows") + " with the same figures)</span>" : "");
}
function nextBest(short) {
  if (!N.fallback || !N.fallback.length) return "";
  var h = '<h3>Next least unethical foods for the missing nutrients</h3><p>These are the next least unethical foods available if the foods above do not give you every nutrient, or if some of the foods in a combo cannot be found even though they occur in your region. They are grouped by the kind of harm involved, in no order: ' + N.fallback.map(function (t) { return t.name.toLowerCase(); }).join(", ") + '.</p><p>Plants slavery is the one group taken from this page. Whatever place is chosen, the sets above count a plant only where it lives without humans needed: native there, or living wild there after arriving. With squares picked on the map, the plant also has to be recorded in those squares; with Whole world, it has to live wild somewhere. Plants that are in the place only because people plant and tend them are left out of the sets and listed under Plants slavery instead. The other groups are foods that are not on this page.</p><p>For each missing nutrient, each group that holds any of it is shown with its richest foods per 100 g.</p>';
  // Plants slavery: foods on this page that are in the chosen place only because people plant and tend them.
  var wildPi = {}; pool(opt).forEach(function (g) { wildPi[g.pi] = 1; });
  var keptOnly = pool(Object.assign({}, opt, { wild: false })).filter(function (g) { return !wildPi[g.pi]; }), kept = {};
  short.forEach(function (s) { kept[s.c] = keptOnly.filter(function (g) { return g.p.v[s.c] > 0; }).sort(function (a, b) { return b.p.v[s.c] - a.p.v[s.c]; }).slice(0, 5).map(function (g) { return [g.its[0].n, g.p.v[s.c]]; }); });
  short.forEach(function (s) {
    h += "<h4>" + LAB[s.c][0] + "</h4>";
    var any = false;
    N.fallback.forEach(function (t) {
      var top = t.top[s.c];
      if (t.name === "Plants slavery") top = kept[s.c];
      if (!top || !top.length) return; any = true;
      h += '<details class="ngrp"><summary>' + t.name + '</summary><p class="nnote">' + t.why + "</p>" + '<ol class="nlist">' + top.map(function (x) { return "<li>" + esc_(x[0]) + ": " + fmt(x[1]) + " " + LAB[s.c][1] + "</li>"; }).join("") + "</ol></details>";
    });
    if (!any) h += '<p class="nnote">No food in any of these groups has a figure on record for it.</p>';
  });
  return h;
}
function setName(r) { var i = combos.indexOf(r); return i >= 0 ? "Set " + (i + 1) : "This set"; }
function show(r) {
  var o = $n("nuOut");
  if (opt.scope === "?") { o.innerHTML = '<p class="nwarn">Choose a place in the Where list first.</p>'; return; }
  if (r.none) { o.innerHTML = '<p class="nwarn">No food that can be counted is in play here. Widen the place, or tick more kinds of food.</p>'; return; }
  if (r.fail) { o.innerHTML = '<p class="nwarn">The sums did not settle with these settings.</p>'; return; }
  var h = "", ci = combos.indexOf(r);
  if (ci >= 0) h += '<h3 class="nparth">One set at a time: ' + setName(r) + " of " + combos.length + '</h3><p class="nsetnav"><button class="btn mini nsetp" type="button" data-c="' + (ci - 1) + '"' + (ci === 0 ? " disabled" : "") + '>Previous set</button>' +
    combos.map(function (x, k) { return '<button class="ncol' + (k === ci ? " on" : "") + '" type="button" data-c="' + k + '">' + (k + 1) + "</button>"; }).join("") +
    '<button class="btn mini nsetp" type="button" data-c="' + (ci + 1) + '"' + (ci === combos.length - 1 ? " disabled" : "") + '>Next set</button></p><p class="nnote">The foods in this set, then every nutrient they give and how much of each target they reach. The table above shows all the sets together; these buttons switch which one is shown here.</p>';
  if (r.complete) h += '<p class="nok"><b>' + setName(r) + ' covers every ticked target.</b> ' + r.foods.length + " foods, " + weight(r.weight) + " in all, " + Math.round(r.tot.kcal).toLocaleString() + " kcal.</p>";
  else h += '<p class="nwarn"><b>No set here covers every ticked target.</b> ' + setName(r) + ' is among the closest. It falls short on:</p><ul class="nlist">' + r.short.map(function (s) { return "<li>" + LAB[s.c][0] + ": " + Math.round(s.pct) + "% reached. " + s.have + " of the " + r.n + " foods in play have a figure for it.</li>"; }).join("") + "</ul>";
  h += '<table class="ntab ncombo"><thead><tr><th>Food</th><th>Amount</th><th>kcal</th><th></th></tr></thead><tbody>';
  r.foods.forEach(function (ch) {
    var it = ch.f.its[0];
    h += "<tr><td>" + nameOf(ch.f) + ' <span class="pill ' + it.st + '">' + ST[it.st][0] + "</span>" + (it.st !== "E" && it.note ? '<span class="ncond">' + esc_(it.note) + "</span>" : "") + (it.haz ? '<span class="ncond haz">Warning: ' + esc_(it.haz) + "</span>" : "") + "</td><td>" + weight(ch.g) + (ch.f.p.b === "dry" ? " dried" : "") + "</td><td>" + Math.round((ch.f.p.v.kcal || 0) * ch.g / 100) + '</td><td><button class="mapb" data-out="' + ch.f.pi + '" type="button">Leave out</button></td></tr>';
  });
  h += "</tbody></table>";
  h += '<p class="nnote nkey"><span class="nbar full"><i style="width:45%"></i><b class="t100" style="left:30%"></b><b class="tlim" style="left:72%"></b></span> The green mark is 100% of the target. The red mark, where it fits on the scale, is the safe upper limit.</p>';
  var top = 100; r.cover.forEach(function (cv) { top = Math.max(top, cv.pct); });
  h += '<table class="ntab"><thead><tr><th>Over the day</th><th>Amount</th><th>Target</th><th>Reached</th><th>Upper limit, as a share of the target</th><th></th></tr></thead><tbody>';
  // With no animal chosen, the animal foods carry a middle figure. Show how far each total could move:
  // the same combo worked again with the lowest and the highest figure among the animals measured.
  var anF = opt.animal ? [] : r.foods.filter(function (ch) { return ch.f.p.an !== undefined; }), swing = false;
  var span = function (cv) {
    if (!anF.length) return "";
    var lo = cv.v, hi = cv.v, moved = false;
    anF.forEach(function (ch) {
      var xs = kinds(anRows(ch.f.p.an, ""), cv.c), mid = ch.f.p.v[cv.c]; if (xs.length < 2 || mid === undefined) return;
      lo += ch.g / 100 * (Math.min.apply(null, xs) - mid); hi += ch.g / 100 * (Math.max.apply(null, xs) - mid); moved = true;
    });
    if (!moved || Math.round(100 * lo / cv.t) === Math.round(100 * hi / cv.t)) return "";
    swing = true;
    return '<span class="nspan">' + pctText(100 * lo / cv.t) + " to " + pctText(100 * hi / cv.t) + " depending on the animal</span>";
  };
  r.cover.forEach(function (cv) {
    var mx = cv.c === "kcal" ? null : T.max[cv.c], lp = mx ? 100 * mx / cv.t : null;
    h += "<tr><td>" + LAB[cv.c][0] + "</td><td>" + fmt(cv.v) + " " + LAB[cv.c][1] + "</td><td>" + fmt(cv.t) + "</td><td>" + pctText(cv.pct) + span(cv) + (mx && cv.v > mx ? ' <span class="nover">over the limit</span>' : "") + "</td><td>" + (mx ? pctText(lp) : "none set") + "</td><td>" + bar(cv.pct, lp, null, top) + "</td></tr>";
  });
  // Rows that have a limit or a reference amount but no target to reach.
  if (T.max.ret) { var rp = 100 * r.tot.ret / T.max.ret; h += "<tr><td>" + LAB.ret[0] + "</td><td>" + fmt(r.tot.ret) + " µg</td><td>none: a limit only (" + fmt(T.max.ret) + " µg)</td><td>" + pctText(rp) + " of the limit</td><td>100%</td><td>" + bar(rp, 100, "lim", top) + "</td></tr>"; }
  Object.keys(T.ref || {}).forEach(function (c) {
    var v = r.tot[c], p = 100 * v / T.ref[c];
    h += "<tr><td>" + LAB[c][0] + "</td><td>" + fmt(v) + " g</td><td>" + fmt(T.ref[c]) + (c === "sugar" ? " (a label reference for all sugars, fruit sugar included; not a limit)" : " (a label reference, not a need)") + "</td><td>" + pctText(p) + "</td><td>" + (c === "sugar" && opt.sugarMax ? pctText(100 * opt.sugarMax / T.ref[c]) + " (your ceiling)" : "none set") + "</td><td>" + bar(p, c === "sugar" && opt.sugarMax ? 100 * opt.sugarMax / T.ref[c] : null, "ref", top) + "</td></tr>"; });
  h += "</tbody></table>";
  if (swing) h += '<p class="nnote"><b>Animal not chosen.</b> ' + anF.map(function (ch) { return esc_(ch.f.its[0].n); }).join(", ") + ' in this combo ' + (anF.length === 1 ? "uses" : "use") + ' the middle figure of all the wild animals measured. The second line in the Reached column shows where each total would land with the lowest and the highest animal measured. Choose the animal under "Animal found" above and the combo is worked out again from that animal\'s own figures.</p>';
  var off = Object.keys(opt.off); if (off.length) h += '<p class="nnote">Left unticked and not counted: ' + off.map(function (c) { return LAB[c][0]; }).join(", ") + ".</p>";
  if (!opt.limits) h += '<p class="nnote">Upper limits were switched off for this combo. Rows marked over the limit are above the amount held to be safe every day.</p>';
  h += '<p><button class="btn" id="nuDish" type="button">Sort this combo into dishes</button></p><div id="nuDishOut"></div>';
  $n("nuNextOut").innerHTML = !r.complete && opt.next ? nextBest(r.short) : "";
  o.innerHTML = h; lastR = r; $n("nuBack").hidden = !Object.keys(opt.out).length;
}
$n("nuGo").addEventListener("click", function () { build(false); });
function pickSet(k, jump) {
  if (!(k >= 0 && k < combos.length)) return; pickC = k; grid(); show(combos[pickC]);
  var o = $n("nuOut"); if (jump && o.scrollIntoView) o.scrollIntoView({ block: "start", behavior: "smooth" });
}
$n("nuGrid").addEventListener("click", function (e) { var b = e.target.closest(".ncol"); if (b) pickSet(+b.dataset.c, true); });
$n("nuOut").addEventListener("click", function (e) { var b = e.target.closest(".ncol, .nsetp"); if (b && !b.disabled) pickSet(+b.dataset.c, false); });
// ---------- animal foods: which animal the figures are for ----------
// N.D lists every animal measured for each animal-part row. With no animal chosen a row shows the middle figure
// across all of them. Choosing a group or one animal swaps in that group's or that animal's own figures.
var D = N.D || { rows: [], A: [], groups: [], subs: [] }, partPi = {};
D.rows.forEach(function (rn, ri) {
  var it = items.find(function (x) { return "RV".indexOf(x.c) >= 0 && x.n === rn && x.nu >= 0; });
  if (it) { partPi[ri] = it.nu; var p = N.P[it.nu]; p.v0 = p.v; p.d0 = p.d; p.an = ri; }
});
function med(a) { a = a.slice().sort(function (x, y) { return x - y; }); var m = a.length >> 1; return a.length % 2 ? a[m] : (a[m - 1] + a[m]) / 2; }
function anRows(ri, sel) {
  return D.A.filter(function (a) { return a[0] === ri && a[5] && (!sel || (sel[0] === "G" ? D.groups[a[3]] === sel.slice(2) : sel[0] === "S" ? D.subs[a[4]] === sel.slice(2) : a[1] === sel.slice(2))); });
}
// one figure per kind of animal: lines sharing a Latin name (several samples, two sources) are reduced to their middle first
function kinds(rs, c) { var by = {}; rs.forEach(function (a) { if (a[7][c] !== undefined) (by[a[2] || a[1]] = by[a[2] || a[1]] || []).push(a[7][c]); }); return Object.keys(by).map(function (k) { return med(by[k]); }); }
function setAnimal(sel) {
  opt.animal = sel;
  // Where the chosen animal has no figure for a nutrient, take its narrower group, then its broad group, then all animals.
  var one = sel && sel[0] === "N" ? D.A.filter(function (a) { return a[5] && a[1] === sel.slice(2); })[0] : null;
  var grp = sel && sel[0] === "S" ? D.A.filter(function (a) { return a[5] && D.subs[a[4]] === sel.slice(2); })[0] : null;
  var steps = !sel ? [] : [[sel, sel.slice(2)]];
  if (one) steps.push(["S:" + D.subs[one[4]], D.subs[one[4]]], ["G:" + D.groups[one[3]], D.groups[one[3]]]);
  if (grp) steps.push(["G:" + D.groups[grp[3]], D.groups[grp[3]]]);
  Object.keys(partPi).forEach(function (ri) {
    ri = +ri; var p = N.P[partPi[ri]]; p.v = p.v0; p.d = p.d0; if (!sel) return;
    var v = {}, said = [], left = N.codes.slice(); Object.keys(p.v0).forEach(function (c) { v[c] = p.v0[c]; });
    steps.forEach(function (s, si) {
      var rs = anRows(ri, s[0]), k = 0; if (!rs.length) return;
      left = left.filter(function (c) { var xs = kinds(rs, c); if (!xs.length) return true; v[c] = med(xs); k++; return false; });
      if (k) said.push(k + " from " + (si === 0 && one ? s[1] + " itself" : "the middle of " + kinds(rs, "prot").length + " kinds of " + s[1].toLowerCase()));
    });
    if (!said.length) { p.d = "no raw sample of this part is on record for " + sel.slice(2).toLowerCase() + ", so these stay as: " + p.d0; return; }
    p.v = v; p.d = "raw; nutrients: " + said.join(", ") + "; every other nutrient is " + p.d0;
  });
}
function spread(p) {
  if (p.an === undefined) return "";
  var rs = anRows(p.an, opt.animal); if (rs.length < 2) return "";
  var h = '<details class="nsp"><summary>How far the animals measured differ</summary><table class="ntab"><thead><tr><th>Per 100 g</th><th>Lowest</th><th>Middle</th><th>Highest</th><th>Animals with a figure</th></tr></thead><tbody>';
  N.codes.forEach(function (c) {
    var xs = kinds(rs, c); if (!xs.length) return;
    h += "<tr><td>" + LAB[c][0] + "</td><td>" + fmt(Math.min.apply(null, xs)) + " " + LAB[c][1] + "</td><td>" + fmt(med(xs)) + "</td><td>" + fmt(Math.max.apply(null, xs)) + "</td><td>" + xs.length + "</td></tr>";
  });
  return h + '</tbody></table><p class="nnote">The middle figure is the one with as many animals above it as below. It is used because one unusual animal (polar bear liver for vitamin A, for instance) would pull an average far from what most animals hold. Choose the animal in the Nutrition panel to use its own figures instead.</p></details>';
}
(function () {
  var sel = $n("nuAnimal"), use = D.A.filter(function (a) { return a[5]; }), h = "";
  var cnt = function (f) { var s = {}; use.forEach(function (a) { var k = f(a); s[k] = (s[k] || 0) + 1; }); return s; };
  var g = cnt(function (a) { return D.groups[a[3]]; }), sb = cnt(function (a) { return D.subs[a[4]]; }), nm = cnt(function (a) { return a[1]; });
  h += '<optgroup label="A broad group">' + Object.keys(g).sort().map(function (k) { return '<option value="G:' + esc_(k) + '">' + esc_(k) + "</option>"; }).join("") + "</optgroup>";
  h += '<optgroup label="A narrower group">' + Object.keys(sb).sort().map(function (k) { return '<option value="S:' + esc_(k) + '">' + esc_(k) + "</option>"; }).join("") + "</optgroup>";
  h += '<optgroup label="One animal">' + Object.keys(nm).sort().map(function (k) { return '<option value="N:' + esc_(k) + '">' + esc_(k) + "</option>"; }).join("") + "</optgroup>";
  sel.insertAdjacentHTML("beforeend", h);
  // A search box in place of the long list: type part of a name or a group, then click a match.
  var q = $n("nuAnimalQ"), L = $n("nuAnimalL"), subOf = {}, act = -1;
  var kinds_ = {}; use.forEach(function (a) { subOf[a[1]] = D.subs[a[4]]; [D.groups[a[3]], D.subs[a[4]]].forEach(function (k) { (kinds_[k] = kinds_[k] || {})[a[1]] = 1; }); });
  var nk = function (k) { return Object.keys(kinds_[k] || {}).length; };
  var all_ = [{ v: "", t: "Not known: use the middle figure of every wild animal measured", k: "" }]
    .concat(Object.keys(g).sort().map(function (k) { return { v: "G:" + k, t: k, k: "Broad group", n: nk(k) }; }))
    .concat(Object.keys(sb).sort().map(function (k) { return { v: "S:" + k, t: k, k: "Narrower group", n: nk(k) }; }))
    .concat(Object.keys(nm).sort().map(function (k) { return { v: "N:" + k, t: k, k: subOf[k] || "Animal" }; }));
  var label = function (v) { var o = all_.filter(function (x) { return x.v === v; })[0]; return v && o ? o.t : ""; };
  function list() {
    var w = q.value.trim().toLowerCase(), hits = all_.filter(function (x) { return !w || x.v === "" || (x.t + " " + x.k).toLowerCase().indexOf(w) >= 0; });
    var shown = hits.slice(0, 300); act = -1;
    L.innerHTML = shown.map(function (x, i) { return '<span class="nanit' + (x.v === sel.value ? " on" : "") + '" role="option" data-i="' + i + '" data-v="' + esc_(x.v) + '">' + esc_(x.t) + (x.k ? ' <i>' + esc_(x.k) + (x.n ? ", " + x.n + (x.n === 1 ? " kind" : " kinds") + " of animal" : "") + "</i>" : "") + "</span>"; }).join("") +
      (hits.length > shown.length ? '<span class="nanmore">' + (hits.length - shown.length) + " more: type more of the name</span>" : "") + (hits.length < 2 && w ? '<span class="nanmore">No animal or group matches. Try a shorter word.</span>' : "");
    L.hidden = false; q.setAttribute("aria-expanded", "true"); if (typeof hideTip === "function") hideTip();
  }
  function pick(v) { sel.value = v; q.value = label(v); L.hidden = true; q.setAttribute("aria-expanded", "false"); sel.dispatchEvent(new Event("change")); }
  function mark(n) { var its = L.querySelectorAll(".nanit"); if (!its.length) return; act = (n + its.length) % its.length; its.forEach(function (e, i) { e.classList.toggle("act", i === act); }); its[act].scrollIntoView({ block: "nearest" }); }
  q.addEventListener("focus", list); q.addEventListener("input", list);
  q.addEventListener("keydown", function (e) {
    if (e.key === "ArrowDown") { e.preventDefault(); if (L.hidden) list(); mark(act + 1); }
    else if (e.key === "ArrowUp") { e.preventDefault(); mark(act - 1); }
    else if (e.key === "Enter") { e.preventDefault(); var its = L.querySelectorAll(".nanit"), w = q.value.trim(), it = act >= 0 ? its[act] : (!w ? its[0] : its.length > 1 ? its[1] : null); if (it) pick(it.dataset.v); }
    else if (e.key === "Escape") { q.value = label(sel.value); L.hidden = true; }
  });
  L.addEventListener("mousedown", function (e) { var it = e.target.closest(".nanit"); if (!it) return; e.preventDefault(); pick(it.dataset.v); });
  q.addEventListener("blur", function () { setTimeout(function () { L.hidden = true; q.setAttribute("aria-expanded", "false"); if (!q.value.trim() && sel.value) pick(""); else q.value = label(sel.value); }, 150); });
  sel.addEventListener("change", function () {
    setAnimal(sel.value);
    document.querySelectorAll(".nud").forEach(function (d) { delete d.dataset.done; if (d.open) d.querySelector(".nub").innerHTML = foodTable(N.P[items[+d.dataset.nu].nu]); });
    if (typeof render === "function") render();
    if (combos.length) build(false);
  });
})();
window.nutApi.D = D; window.nutApi.basis = basis;
$n("nuAgain").addEventListener("click", function () { build(true); });
$n("nuBack").addEventListener("click", function () { opt.out = {}; build(false); });
$n("nuOut").addEventListener("click", function (e) {
  if (e.target.id === "nuDish" && lastR && window.recApi) { $n("nuDishOut").innerHTML = window.recApi.dishes(lastR); return; }
  var b = e.target.closest("[data-out]"); if (!b) return; opt.out[b.dataset.out] = 1; build(false); });
sec.addEventListener("change", function (e) { if (!e.target.closest(".nform")) return; if (e.target.id === "nuScope" && e.target.value === "S" && !cells.size) startPick("calc"); lede(); });

$n("nuRichGo").addEventListener("click", rich);
function rich() {
  readOpt(); var foods = pool(opt), h = "";
  ["kcal"].concat(TCODES).forEach(function (c) {
    var top = foods.filter(function (f) { return f.p.v[c] > 0; }).sort(function (a, b) { return b.p.v[c] - a.p.v[c]; }).slice(0, 5);
    h += "<h4>" + LAB[c][0] + "</h4>" + (top.length ? '<ol class="nlist">' + top.map(function (f) { return "<li>" + esc_(f.its[0].n) + ": " + fmt(f.p.v[c]) + " " + LAB[c][1] + (f.p.b === "dry" ? " (dried)" : "") + "</li>"; }).join("") + "</ol>" : '<p class="nnote">No food in play has a figure above zero.</p>');
  });
  $n("nuRich").innerHTML = h + '<button class="btn mini" id="nuRichGo2" type="button">Refresh the list</button>';
  $n("nuRichGo2").addEventListener("click", rich);
}

// ---------- picking squares on the map ----------
var picking = false, pb = document.createElement("div"); pb.id = "nutPick"; pb.hidden = true;
pb.innerHTML = '<span id="nutPickTxt"></span><button class="btn mini" id="nutPickDone" type="button">Use these squares</button><button class="btn mini" id="nutPickClear" type="button">Clear</button>';
document.body.appendChild(pb);
// After squares are picked, this bar stays on the map until they are cleared, so the map can always go back to normal.
var pkd = document.createElement("div"); pkd.id = "nutPicked"; pkd.hidden = true;
pkd.innerHTML = '<span id="nutPickedTxt"></span><button class="btn mini" id="nutPickedEdit" type="button" data-tip="Change the squares|Click squares on the map to add or remove them.">Change squares</button>' +
  '<button class="btn mini nclr" id="nutPickedClear" type="button" data-tip="Clear the squares|Takes away every picked square. The map, the foods box, the calculator and the recipes go back to using no squares.">Clear squares: map back to normal</button>';
document.body.appendChild(pkd);
function pickedBar() {
  var by = [];
  if ($n("nuScope") && $n("nuScope").value === "S") by.push("the calculator");
  if ($n("rcScope") && $n("rcScope").value === "S") by.push("the recipes");
  if (typeof fx !== "undefined" && fx.cells) by.push("the foods box");
  pkd.hidden = picking || !cells.size;
  $n("nutPickedTxt").textContent = cells.size + (cells.size === 1 ? " square" : " squares") + " picked" + (by.length ? ", used by " + by.join(" and ").replace(/ and (?=.* and )/, ", ") : "") + ".";
}
function clearPicked() {
  cells.clear(); drawCells(); pickText();
  if ($n("nuScope").value === "S") { $n("nuScope").value = "?"; combos = []; $n("nuGrid").innerHTML = ""; $n("nuOut").innerHTML = ""; $n("nuNextOut").innerHTML = ""; lede(); }
  if ($n("rcScope") && $n("rcScope").value === "S" && window.recApi) window.recApi.place("");
  if (fx.cells) { fx.cells = false; var fp = $n("fPick"); if (fp) fp.textContent = "Pick squares on the map"; }
  if (typeof hideTip === "function") hideTip();
  if (typeof render === "function") render();
  pickedBar();
}
function drawCells() {
  try {
    if (typeof map === "undefined" || !map.getSource("hot")) return;
    if (!map.getLayer("nut-sel")) map.addLayer({ id: "nut-sel", type: "line", source: "hot", filter: ["in", ["get", "k"], ["literal", []]], paint: { "line-color": "#e6cf8f", "line-width": 2.6 } });
    map.setFilter("nut-sel", ["in", ["get", "k"], ["literal", Array.from(cells)]]);
  } catch (e) {}
}
function pickText() { $n("nutPickTxt").textContent = "Click squares on the map to add or remove them. " + cells.size + " picked."; }
var pickFrom = "calc";
function startPick(from) { pickFrom = from === "filter" || from === "recipes" ? from : "calc"; picking = true; showInfo(null); pb.hidden = false; pickText(); drawCells(); pickedBar(); }
$n("nutPickedClear").addEventListener("click", clearPicked);
$n("nuScope").addEventListener("change", pickedBar); window.nutApi.pickedBar = pickedBar;
// The foods box Reset stops the squares being used there; update the bar to match.
document.addEventListener("click", function (e) { if (e.target.id === "reset") setTimeout(pickedBar, 0); });
$n("nutPickedEdit").addEventListener("click", function () { startPick(pickFrom); });
$n("nuPick").addEventListener("click", function () { startPick("calc"); });
$n("nutPickClear").addEventListener("click", function () { cells.clear(); drawCells(); pickText(); });
$n("nutPickDone").addEventListener("click", function () {
  picking = false; pb.hidden = true; setTimeout(pickedBar, 0);
  if (pickFrom === "recipes") { showInfo("11"); if (window.recApi && window.recApi.place) window.recApi.place(cells.size ? "S" : ""); return; }
  if (pickFrom === "filter") { fx.cells = cells.size > 0; var fp = $n("fPick"); if (fp) fp.textContent = cells.size ? "Map squares: " + cells.size + " picked (change)" : "Pick squares on the map"; render(); return; }
  $n("nuScope").value = cells.size ? "S" : "?"; showInfo("9"); lede();
});
try {
  map.on("click", "hot-fill", function (e) {
    if (!picking) return; var k = +e.features[0].properties.k;
    if (cells.has(k)) cells.delete(k); else cells.add(k);
    state.cell = -1; render(); drawCells(); pickText();
  });
  map.on("styledata", function () { if (cells.size) setTimeout(drawCells, 400); });
} catch (e) {}
// ---------- foods box: local area and map squares as filters ----------
var fx = { area: "", cells: false };
(function () {
  var reg = $n("region"); if (!reg) return;
  var sel = document.createElement("select"); sel.id = "fArea"; sel.setAttribute("aria-label", "Local area");
  sel.dataset.tip = "Local area|Shows only foods found in one local area. A plant counts where it is native or lives wild without humans needed. Use Region for a part of the world, or leave both alone for the whole globe.";
  sel.innerHTML = '<option value="">Any local area</option>' + areaOpts; reg.parentNode.insertBefore(sel, reg);
  var pk = document.createElement("button"); pk.type = "button"; pk.className = "btn"; pk.id = "fPick"; pk.textContent = "Pick squares on the map";
  pk.dataset.tip = "Map squares|Click one square or any number of squares on the map, then press Use these squares. The list then shows only foods recorded in them. Press this again to change or clear them.";
  reg.parentNode.insertBefore(pk, reg);
  var base = match;
  match = function (it, skip) {
    if (!base(it, skip)) return false;
    if (fx.area && !inScope(it, { scope: fx.area, wild: true })) return false;
    if (fx.cells && cells.size && skip !== "cc" && !inScope(it, { scope: "S" })) return false;
    return true;
  };
  sel.addEventListener("change", function () { fx.area = sel.value; render(); });
  pk.addEventListener("click", function () { startPick("filter"); });
  var rs = $n("reset"); if (rs) rs.addEventListener("click", function () { fx.area = ""; fx.cells = false; sel.value = ""; pk.textContent = "Pick squares on the map"; });
})();

// ---------- a popup for every control ----------
window.nutTips = function () {
  var T2 = {
    "#whyBtn": "What Passes, What Fails, and Why|Opens the rules of this page and the reasons foods were left off.",
    "#nutBtn": "Nutrition and Full-Day Combos|Opens the calculator that builds sets of foods covering a day's needs from what is found in a place.",
    "#askBtn": "Asking Them|Opens what current AI can and cannot learn from animal and plant signals, and how to use that for a food question.",
    "#helpBtn": "Helpers and Pairings|Opens the list of foods that raise or lower what the body takes up from other foods.",
    "#recBtn": "Recipes|Opens every recipe on this page. Each dish is made only from foods on it.",
    '.hbtn[data-p="4"]': "Completeness|What the list covers and where it is thin.",
    '.hbtn[data-p="1"]': "Verdicts|How green light, situational green light and your call were decided.",
    '.hbtn[data-p="2"]': "Ratings|How availability, who a food can feed and microbe cost were scored.",
    "#worldBtn": "Whole world|Zooms the map back out to show the whole world.",
    ".maplibregl-ctrl-zoom-in": "Zoom in|Brings the map closer.", ".maplibregl-ctrl-zoom-out": "Zoom out|Pulls the map back.",
    "#mproj [data-proj=globe]": "Round|Shows the map as a globe.", "#mproj [data-proj=mercator]": "Flat|Shows the map as a flat sheet.",
    "#rgrip": "Drag|Drag left or right to make the foods box wider or narrower.",
    "#lmenu > summary": "Sort, open and filter|Opens the controls that sort the list, open or close its groups, and narrow it down.",
    "#infoClose": "Close|Closes this box and shows the map again.",
    "#maplegend": "Key|Darker squares hold more of the foods shown.",
    "#nuScope": "Place the foods come from|The place whose foods are used. A local area counts only plants that live there without humans needed.",
    "#nuPick": "Mark the place on the map|Closes this box so you can click squares on the map. Only foods recorded in those squares are then used, and plants only if they also live wild in the local area the squares lie in.",
    "#nuKcal": "Daily Calorie Goal|The calories the combo must reach. It may run up to a tenth over.",
    "#nuUnits": "Weights in|Shows amounts in grams and kilograms, or in ounces and pounds.",
    "#nuKg": "Body weight|Used to set the targets for the protein building blocks, which scale with body weight.",
    "#nuCap": "Most of any one food|No single food may exceed this amount, so a combo is not built on a huge pile of one thing.",
    "#nuDay": "Most food in a day|The whole combo may not weigh more than this.",
    "#nuSugar": "Sugar ceiling|An optional top limit on sugar for the day. Leave blank for none.",
    "#nuCapOn": "Use this cap|Untick to ignore it.", "#nuDayOn": "Use this cap|Untick to ignore it.", "#nuSugarOn": "Use a sugar ceiling|Tick to keep the day's sugar under the figure in the box.", ".nmore > summary": "More settings|Opens the optional settings: units, amount caps and the sugar ceiling.",
    "#nuHaz": "Safety warnings|Leaves out every food that carries a warning.",
    "#nuAnimalQ": "Animal found|The page's animal foods are parts of any animal found dead. Type part of the animal's name, or a group such as fish or seals, and click a match: its own measured figures are then used in place of the middle figure across all animals. Clear the box to go back.",
    "#nuLim": "Upper limits|Keeps each nutrient under the amount held to be safe every day. Untick to see combos without that guard.",
    "#nuNext": "Next least unethical foods|If a target cannot be reached, lists the foods that hold it, grouped by the harm each involves, in no order: microscopic slavery (yeast and fermented foods), plants slavery (planted and tended plants), an animal kept (milk, eggs), a cut the plant survives (leaves, shoots), seeds (nuts, grains, pulses), a whole plant killed (roots, bulbs, tubers) and an animal killed (fish, shellfish, meat).",
    "#nuE": "Green light|Use foods that pass as normally eaten.", "#nuS": "Situational green light|Use foods that pass in one situation, such as fallen flowers or animals found dead.", "#nuQ": "Your call|Use foods whose verdict is left to you.",
    ".ntg > summary": "Targets|Opens the list of nutrients the combo must cover. Untick any you get another way.",
    "#nuGo": "Build combos|Works out " + SETS + " different sets of foods, with how much of each, where every set covers every ticked target with as little food in total as possible. They appear side by side in one table.", "#nuAgain": "More combos|Adds " + SETS + " more sets as new columns in the table, each steered away from the foods the earlier sets used.", "#nuBack": "Put back|Returns the foods you pressed Leave out on.",
    "#nuDish": "Sort into dishes|Sorts the foods and amounts of this combo into dishes for one day.", "#nuRichGo": "Richest foods|Lists the five foods with the most of each nutrient among those in play.",
    "#rcScope": "Where|Everywhere lists every recipe. A place, or squares picked on the map, marks which dishes can be made from the foods found there.", "#rcPick": "Mark the place|Click squares on the map to choose the area. Press Use these squares when done.", "#rcWantSum": "Filter by nutrient|Tick the nutrients you want most. The list then shows only the dishes holding some of them, richest first, with each dish\'s share of each. Open a recipe\'s All essential nutrients drop-down to see what it is low in.", "#rcOrder": "Order|Sorts the recipes by how many of the essential nutrients each holds any of: dishes with all of them first, then the rest in falling order. Keep them grouped by type (salads, soups and so on) or list them all together.", "#rcOnly": "Only these|Hides the dishes that need a food not found in the place chosen.", "#rcKind": "Show|Known dishes are ones people already make. Untested mixes are put together by rule.",
    "#rcFirst": "Put first|Choose whether familiar dishes or the most nourishing ones come first.",
    "#rcE": "Green light|Use foods that pass as normally eaten.", "#rcS": "Situational green light|Use foods that pass in one situation.", "#rcQ": "Your call|Use foods whose verdict is left to you.",
    "#rcRaw": "Raw only|Hides every dish that needs heat.", 
    "#rcMiss": "Missing ingredients|Also shows known dishes that lack one or more ingredients here, and names what is missing.", "#rcHaz": "Safety warnings|Leaves out dishes that use a food with a warning.",
    "#rcGo": "Show recipes|Lists the dishes that can be made with these settings.", "#rcMore": "More untested mixes|Adds another batch of rule-built mixes."
  };
  Object.keys(T2).forEach(function (q) { document.querySelectorAll(q).forEach(function (el) { var t = /^(INPUT|SELECT)$/.test(el.tagName) && el.closest("label") ? el.closest("label") : el; if (!t.dataset.tip) { t.dataset.tip = T2[q]; t.removeAttribute("title"); } }); });
  document.querySelectorAll(".tog").forEach(function (el) { if (!el.dataset.tip) el.dataset.tip = "Fold|Folds this box away, or opens it again."; });
};
window.nutTips();
// The page shows popups only inside its left box. This does the same everywhere else.
document.addEventListener("mouseover", function (e) {
  var d = e.target.closest && e.target.closest("[data-tip]"); if (!d || d.closest(".side")) return;
  // Keep the popup off the animal search while its list of matches is open.
  if (e.target.closest(".nanw") && !$n("nuAnimalL").hidden) { hideTip(); return; }
  if (d !== tipEl) { var p = d.dataset.tip.split("|"); putTip(d, "<b>" + p[0] + "</b>" + (p[1] || "")); }
});
document.addEventListener("mouseout", function (e) {
  var d = e.target.closest && e.target.closest("[data-tip]"); if (!d || d.closest(".side")) return;
  if (!e.relatedTarget || !d.contains(e.relatedTarget)) hideTip();
});

// The verdict box beside each food: hovering shows the reason written for that food.
document.addEventListener("mouseover", function (e) {
  var pl = e.target.closest && e.target.closest(".row > summary > .pill"); if (!pl || pl.dataset.tip) return;
  var row = pl.closest(".row"), fi = items[+row.dataset.f] || {}, k = (pl.className.match(/\b[ESQX]\b/) || [""])[0];
  var why = ((fi.note || "").trim() + (fi.dg ? " Swallowed seeds: " + (fi.dg === "N" ? "no study found on whether they survive digestion." : fi.dgt) : "")).trim();
  if (!why && typeof TILETIP !== "undefined" && TILETIP[k]) why = TILETIP[k];
  pl.dataset.tip = pl.textContent.trim() + "|" + esc_(why || "No reason is written for this food.");
}, true);
// ---------- Safety Warnings: every food that carries a warning ----------
(function () {
  var sec = document.createElement("section"); sec.className = "hpanel"; sec.id = "hp12"; sec.hidden = true;
  var withW = items.filter(function (it) { return it.haz; });
  sec.innerHTML = '<h2>Safety Warnings</h2><div class="inner nutp"><p>' + withW.length.toLocaleString() + " of the " + items.length.toLocaleString() + " foods on this page carry a warning. Each is listed here with its warning, and for " +
    withW.filter(function (it) { return it.hzx; }).length.toLocaleString() + " plants, what their hazard notes name: the harmful substance or effect, the parts it is in, and when it applies. Those were picked out of the notes by keyword, so read them as pointers and check before relying on them. A warning often concerns a part that is not eaten, such as the seeds or leaves; it is listed so you know what to keep out. A food with no warning here is not shown to be safe.</p>" +
    '<div class="nform"><label>Search<input type="search" id="hzQ" placeholder="A food, a Latin name, or a word such as cyanide or seeds"></label></div><div id="hzOut"></div></div>';
  $n("info").appendChild(sec);
  var b = document.createElement("button"); b.className = "hbtn"; b.id = "warnBtn"; b.type = "button"; b.dataset.p = "12"; b.setAttribute("aria-expanded", "false"); b.textContent = "Safety Warnings";
  b.dataset.tip = "Safety Warnings|Opens a list of every food on this page that carries a warning, with what each warning is about.";
  $n("topbtns").appendChild(b);
  var built = false;
  function draw() {
    var q = ($n("hzQ").value || "").trim().toLowerCase(), by = {};
    withW.forEach(function (it) {
      if (q && !q.split(/\s+/).every(function (w) { return (it.n + " " + it.s + " " + it.p + " " + it.haz + " " + (it.hzx || "")).toLowerCase().indexOf(w) >= 0; })) return;
      (by[it.c] = by[it.c] || []).push(it);
    });
    var ks = Object.keys(CATS).filter(function (k) { return by[k]; });
    $n("hzOut").innerHTML = ks.length ? ks.map(function (k) {
      var g = by[k].sort(function (a, c) { return a.n.localeCompare(c.n); });
      return '<details class="hzc"' + (q ? " open" : "") + '><summary><b>' + esc_(CATS[k][0]) + "</b> <span>" + g.length.toLocaleString() + (g.length === 1 ? " food" : " foods") + "</span></summary>" + g.map(function (it) {
        return '<div class="hzr"><div class="hzh"><b>' + esc_(it.n) + "</b>" + (it.s && it.s !== it.n ? "<i>" + esc_(it.s) + "</i>" : "") + (it.p && it.p.toLowerCase() !== it.n.toLowerCase() ? '<span class="hzp">' + esc_(it.p) + "</span>" : "") +
          '<span class="pill ' + it.st + '">' + ST[it.st][0] + "</span></div>" +
          '<div class="hzw">Warning: ' + esc_(it.haz) + "</div>" + (it.hzx ? '<div class="hzn"><b>Named in its hazard notes:</b> ' + esc_(it.hzx) + ".</div>" : "") + "</div>";
      }).join("") + "</details>";
    }).join("") : "<p>Nothing matches.</p>";
  }
  b.addEventListener("click", function () { if (!built) { draw(); built = true; } showInfo("12"); });
  $n("hzQ").addEventListener("input", draw);
})();
// ---------- page furniture ----------
// The map keys (zones, water, ground) stack in one corner so they never sit on top of each other.
function keyHost() {
  var h = document.getElementById("mapKeys");
  if (!h) { h = document.createElement("div"); h.id = "mapKeys"; h.style.cssText = "position:absolute;left:12px;bottom:56px;z-index:6;display:flex;flex-direction:column;gap:8px;max-height:46vh;overflow-y:auto;pointer-events:none"; document.getElementById("map").parentNode.appendChild(h);
    var st = document.createElement("style"); st.textContent = "#mapKeys>div{pointer-events:auto}"; document.head.appendChild(st);
    // The key boxes sit beside the left column, along the bottom of the map.
    var fitK = function () { var c = document.getElementById("lcol"), tb = document.getElementById("topbtns");
      if (c && window.innerWidth > 1100) { var tt = tb ? tb.getBoundingClientRect().bottom + 10 : 170; h.style.left = (c.getBoundingClientRect().right + 10) + "px"; h.style.bottom = "12px"; h.style.maxHeight = Math.max(110, window.innerHeight - 12 - tt) + "px"; }
      else { h.style.left = "12px"; h.style.bottom = "56px"; h.style.maxHeight = "46vh"; } };
    window.addEventListener("resize", fitK); if (window.ResizeObserver && document.getElementById("lcol")) new ResizeObserver(fitK).observe(document.getElementById("lcol")); document.addEventListener("click", function () { setTimeout(fitK, 40); }); fitK();
    var st2 = document.createElement("style");
    st2.textContent = "#mapKeys .kki,#mapKeys .kkw{cursor:grab;user-select:none;-webkit-user-select:none}#mapKeys .kkh{cursor:grab;user-select:none;-webkit-user-select:none}" +
      "#mapKeys .kgrip{flex:none;color:#8a8170;font-size:13px;line-height:1;cursor:grab}#mapKeys .kdrag{opacity:.55;outline:1px dashed #c9a85c;outline-offset:2px}";
    document.head.appendChild(st2);
    kSortable(h, "div:not([hidden])", ".kkh", function () { restackKeys(); });
  }
  return h;
}
// Drag a row (or a whole box by its title) up or down to change the order. sel picks the rows; handle, if given, is where a drag may start.
function kSortable(box, sel, handle, done) {
  box.addEventListener("pointerdown", function (e) {
    if (e.button) return; if (e.target.closest("button,input,select,a,label")) return;
    var it = e.target; while (it && it.parentNode !== box) it = it.parentNode;
    if (!it || !it.matches || !it.matches(sel)) return; if (handle && !e.target.closest(handle)) return;
    e.preventDefault(); e.stopPropagation();
    var moved = false;
    var mv = function (ev) {
      var sib = [].filter.call(box.children, function (x) { return x !== it && x.matches(sel); }), before = null;
      for (var q = 0; q < sib.length; q++) { var r = sib[q].getBoundingClientRect(); if (ev.clientY < r.top + r.height / 2) { before = sib[q]; break; } }
      if (!moved) { moved = true; it.classList.add("kdrag"); if (typeof hideTip === "function") hideTip(); }
      if (before) { if (it.nextSibling !== before) box.insertBefore(it, before); }
      else if (sib.length) { var last = sib[sib.length - 1]; if (last.nextSibling !== it) last.after(it); }
    };
    var up = function () { document.removeEventListener("pointermove", mv); document.removeEventListener("pointerup", up); document.removeEventListener("pointercancel", up); it.classList.remove("kdrag");
      if (moved) done([].filter.call(box.children, function (x) { return x.matches(sel); })); };
    document.addEventListener("pointermove", mv); document.addEventListener("pointerup", up); document.addEventListener("pointercancel", up);
  });
}
// The box and row nearest the top of the bottom-left corner are drawn on top of the map.
function restackKeys() {
  try {
    var h = document.getElementById("mapKeys"); if (!h || typeof map === "undefined") return; var ids = [];
    [].forEach.call(h.children, function (b) { if (!b.hidden && b._layers) ids = ids.concat(b._layers()); });
    for (var i = ids.length - 1; i >= 0; i--) if (map.getLayer(ids[i])) map.moveLayer(ids[i]);
  } catch (e) {}
}
// Plant hardiness zones: the world layer, and each plant's own zones on demand.
(function () {
  var Z = N.Z; if (!Z || typeof map === "undefined") return;
  var W = 1440, H = 720, val = null, ready = [];
  var img = new Image();
  img.onload = function () { var c = document.createElement("canvas"); c.width = W; c.height = H; var g = c.getContext("2d"); g.drawImage(img, 0, 0); val = g.getImageData(0, 0, W, H).data; ready.forEach(function (f) { f(); }); ready = []; };
  img.src = "data:image/png;base64," + Z.png;
  // Zone colours: cold blue through teal and green to plum. No yellow or orange.
  var COL = ["#2b3a6b", "#2f4f86", "#33659c", "#3a7ba8", "#4590a8", "#53a1a1", "#62ab92", "#78b083", "#90ad7c", "#a49a86", "#a88596", "#9a6d93", "#7f5584"];
  function hex(h) { return [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)]; }
  var RGB = COL.map(hex), mode = "all", zoff = {};
  // One colour per plant whose zones are on the map, all different. Earthy and muted; no yellow, orange or neon.
  var PAL = ["#4f7cac", "#a35d6a", "#5f8f6e", "#8b5a8c", "#3f8f8f", "#6b6fb0", "#7d4f5e", "#7a9a5a", "#2f5d7c", "#b07f9e", "#4b6b4b", "#9aa7c7", "#6e4e7e", "#7fb0b5", "#5a5f73", "#c29a9a", "#3d4a7a", "#8f9a8a"], PRGB = PAL.map(hex);
  function freeCol() { for (var q = 0; q < PAL.length; q++) if (!foods.some(function (f) { return f.ci === q; })) return q; return foods.length % PAL.length; }
  // Map tiles drawn on the spot from the zone grid, so the layer works on the globe and the flat map alike.
  function tile(md, z, x, y) {
    var S = 256, n = Math.pow(2, z), px = new Uint8ClampedArray(S * S * 4), lo = 0, hi = 0;
    var all = md === "all" || md.charAt(0) === "z", mask = md.charAt(0) === "z" ? +md.slice(2) : 8191;
    var rs = all ? [] : md.slice(2).split("_").map(function (x) { var q = x.split("."); return [+q[0], +q[1], +(q[2] || 0)]; }), nr = rs.length, hit = [];
    for (var j = 0; j < S; j++) {
      var my = Math.PI * (1 - 2 * (y * S + j + 0.5) / (S * n)), lat = Math.atan(Math.sinh(my)) * 180 / Math.PI, r = Math.min(H - 1, Math.max(0, Math.floor((90 - lat) / 0.25)));
      for (var i = 0; i < S; i++) {
        var lon = (x * S + i + 0.5) / (S * n) * 360 - 180, c = Math.min(W - 1, Math.max(0, Math.floor((lon + 180) / 0.25))), v = val[(r * W + c) * 4]; if (!v) continue;
        var o = (j * S + i) * 4;
        if (all) { var zi = Math.floor((v - 1) / 2); if (!(mask >> zi & 1)) continue; var k = RGB[zi]; px[o] = k[0]; px[o + 1] = k[1]; px[o + 2] = k[2]; px[o + 3] = 255; }
        else { var cnt = 0; for (var q2 = 0; q2 < nr; q2++) if (v >= rs[q2][0] && v <= rs[q2][1]) hit[cnt++] = rs[q2][2];
          // One plant: its own colour. Two or more: diagonal stripes of each of their colours.
          if (cnt) { var pc = PRGB[hit[cnt === 1 ? 0 : Math.floor(((x * S + i) + (y * S + j)) / 7) % cnt] % PRGB.length]; px[o] = pc[0]; px[o + 1] = pc[1]; px[o + 2] = pc[2]; px[o + 3] = 255; } }
      }
    }
    var cv = typeof OffscreenCanvas !== "undefined" ? new OffscreenCanvas(S, S) : Object.assign(document.createElement("canvas"), { width: S, height: S });
    cv.getContext("2d").putImageData(new ImageData(px, S, S), 0, 0);
    if (cv.convertToBlob) return cv.convertToBlob({ type: "image/png" }).then(function (b) { return b.arrayBuffer(); });
    return new Promise(function (res) { cv.toBlob(function (b) { b.arrayBuffer().then(res); }, "image/png"); });
  }
  try {
    maplibregl.addProtocol("zonetile", function (p) {
      var m = /^zonetile:\/\/([^/]+)\/(\d+)\/(\d+)\/(\d+)/.exec(p.url);
      var go = function () { return tile(m[1], +m[2], +m[3], +m[4]).then(function (d) { return { data: d }; }); };
      return val ? go() : new Promise(function (res) { ready.push(function () { go().then(res); }); });
    });
  } catch (e) {}
  function setLayer(md, opacity) {
    try {
      if (map.getLayer("zones")) map.removeLayer("zones"); if (map.getSource("zones")) map.removeSource("zones");
      if (!md) return;
      map.addSource("zones", { type: "raster", tiles: ["zonetile://" + md + "/{z}/{x}/{y}"], tileSize: 256, maxzoom: 7 });
      map.addLayer({ id: "zones", type: "raster", source: "zones", paint: { "raster-opacity": opacity, "raster-resampling": "nearest", "raster-fade-duration": 0 } });
    } catch (e) {}
  }
  var on = false, foods = [], zfold = false, key = document.createElement("div"); key.id = "zoneKey"; key.hidden = true;
  key.style.cssText = "max-width:330px;background:rgba(10,9,7,.96);border:1px solid #3a3121;border-radius:6px;padding:9px 12px;font-size:12.6px;line-height:1.45;color:#d9d6cf;flex:none";
  keyHost().appendChild(key);
  var ABOUT = "A zone is set by the coldest night of the year, averaged over 1991 to 2020. Zone 1 is colder than −46 °C (−50 °F); each zone after it is 10 °F (about 5.6 °C) warmer, up to zone 13, above 16 °C (60 °F). A plant's zones are where it can live through the winter; it does not mean it grows there now.";
  function paintKey() {
    var h = "";
    var zt = function (z) { return z[3] === "k" ? z[0] + " and warmer" : z[0] + (z[1] > z[0] ? "\u2013" + z[1] : ""); };
    if (foods.length) {
      var swz = function (f) { return '<span class="kks" style="display:inline-block;vertical-align:-2px;background:' + PAL[f.ci % PAL.length] + '"></span>'; };
      h += '<b style="display:block;color:#f0ece4">' + (foods.length === 1 ? swz(foods[0]) + " " + esc_(foods[0].n) + ": zones " + zt(Z.f[foods[0].b]) : "Zones of " + foods.length + " plants") + "</b>" +
        (foods.length > 1 ? foods.map(function (f) { return '<div class="kki" data-k="' + esc_(f.b) + '" data-tip="Drag|Drag this plant up or down to change the order of the list."><span class="kgrip">\u2807</span>' + swz(f) + '<b>' + esc_(f.n) + '</b><span style="color:#a8a091">zones ' + zt(Z.f[f.b]) + '</span><button class="selx" type="button" data-zb="' + esc_(f.b) + '" data-tip="Take off|Takes only this plant\u2019s zones off the map.">\u00d7</button></div>'; }).join("") +
          '<p style="margin:7px 0 0">Each plant has its own colour, shaded where the coldest night of the year falls in its zones. Where the zones of two or more plants overlap, their colours are shown as stripes. Drag a plant up or down to reorder the list. Press Show these zones on another plant to add it. '
        : (Z.f[foods[0].b][3] === "k" ? "Killed by cold below about " + Z.f[foods[0].b][4] + " \u00b0C (" + Math.round(Z.f[foods[0].b][4] * 9 / 5 + 32) + " \u00b0F) while dormant, so shown in every zone from " + Z.f[foods[0].b][0] + " up. " : "Shaded in the colour beside its name where the coldest night of the year falls in these zones. ") + "Press Show these zones on another plant to add it beside this one. ") + ABOUT;
    } else if (on) {
      h += '<b style="display:block;color:#f0ece4">Plant hardiness zones</b><div style="display:flex;gap:2px;margin:5px 0">' + COL.map(function (c, i) { var off = zoff[i + 1]; return '<button type="button" class="zsw" data-z="' + (i + 1) + '" aria-pressed="' + !off + '" data-tip="Zone ' + (i + 1) + "|Coldest night of the year " + (i === 0 ? "colder than " + zoneLow(2) : i === 12 ? "warmer than " + zoneLow(13) : "between " + zoneLow(i + 1) + " and " + zoneLow(i + 2)) + '. Click to take this zone off the map, or to put it back." style="flex:1;text-align:center;cursor:pointer;font:inherit;font-size:11px;padding:1px 0;border-radius:2px;border:1px solid ' + (off ? "#3a4a5c" : c) + ";background:" + (off ? "transparent" : c) + ";color:" + (off ? "#77808c" : "#eef") + '">' + (i + 1) + "</button>"; }).join("") + '</div><p style="margin:0 0 5px">Click a number to take that zone off the map or put it back. <button class="mapb" type="button" id="zoneEvery" style="margin:0 0 0 4px" data-tip="All zones|Shows all thirteen zones.">All</button> <button class="mapb" type="button" id="zoneNone" style="margin:0" data-tip="No zones|Clears every zone, so you can switch on only the ones you want.">None</button></p>' + ABOUT;
    }
    key.hidden = !h; if (!h) return;
    var m = /^<b style="display:block;color:#f0ece4">([\s\S]*?)<\/b>([\s\S]*)$/.exec(h);
    key.innerHTML = '<div class="kkh" data-tip="Drag|Drag this box by its title up or down to change the order of the boxes here. The box higher up is drawn on top of the map."><b>' + m[1] + '</b><button class="tog" type="button" id="zoneFold" data-tip="Fold|Folds this box down, or opens it again. The zones stay on the map.">' + (zfold ? "+" : "\u2212") + "</button></div>" +
      (zfold ? "" : m[2] + '<p style="margin:6px 0 0"><button class="mapb" type="button" id="zoneOff" style="margin:0">Take off the map</button></p>');
  }
  function zoneLow(z) { var f = -60 + (z - 1) * 10, c = (f - 32) * 5 / 9; return Math.round(c) + " °C (" + f + " °F)"; }
  function show() {
    if (foods.length) setLayer("f-" + foods.map(function (f) { var z = Z.f[f.b]; return (2 * z[0] - 1) + "." + 2 * z[1] + "." + f.ci; }).join("_"), 0.68);
    else { var mk = 0; for (var zz = 1; zz <= 13; zz++) if (!zoff[zz]) mk |= 1 << (zz - 1); setLayer(on ? (mk === 8191 ? "all" : "z-" + mk) : null, 0.55); }
    paintKey(); mark(); restackKeys();
  }
  // A switch for the world layer, in the Basemap and globe box.
  var lw = document.getElementById("legwrap");
  if (lw) { var l = document.createElement("label"); l.id = "zoneSw"; l.style.cssText = "display:flex;gap:6px;align-items:center;margin:8px 0 2px;font-size:13px;cursor:pointer"; l.innerHTML = '<input type="checkbox" id="zoneAll"> Plant hardiness zones'; l.dataset.tip = "Hardiness zones|Colours the land by how cold its coldest winter night gets. The key that opens at the bottom left lets you switch each zone on or off. Each food with a known range has a button that shows only its own zones."; var mnote = document.getElementById("mapnote"); (mnote || lw).after(l);
    document.getElementById("zoneAll").addEventListener("change", function () { on = this.checked; if (on) foods = []; show(); }); }
  key._layers = function () { return ["zones"]; };
  kSortable(key, ".kki", null, function (rows) { var ord = rows.map(function (r) { return r.dataset.k; }); foods.sort(function (a, b) { return ord.indexOf(a.b) - ord.indexOf(b.b); }); paintKey(); });
  key.addEventListener("click", function (e) {
    var sw = e.target.closest && e.target.closest(".zsw");
    if (sw) { var zn = +sw.dataset.z; if (zoff[zn]) delete zoff[zn]; else zoff[zn] = 1; if (typeof hideTip === "function") hideTip(); show(); return; }
    var zb = e.target.closest && e.target.closest("[data-zb]");
    if (zb) { foods = foods.filter(function (f) { return f.b !== zb.dataset.zb; }); if (typeof hideTip === "function") hideTip(); show(); return; }
    if (e.target.id === "zoneFold") { zfold = !zfold; if (typeof hideTip === "function") hideTip(); paintKey(); return; }
    if (e.target.id === "zoneEvery") { zoff = {}; show(); return; }
    if (e.target.id === "zoneNone") { for (var q = 1; q <= 13; q++) zoff[q] = 1; show(); return; }
    if (e.target.id === "zoneOff") { on = false; foods = []; var c = document.getElementById("zoneAll"); if (c) c.checked = false; show(); } });
  function mark() { document.querySelectorAll(".zoneb").forEach(function (b) { var o = foods.some(function (f) { return f.b === b.dataset.b; }); b.classList.toggle("on", !!o); b.textContent = o ? "Zones on map" : "Show these zones"; }); }
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest(".zoneb"); if (!b) return; e.stopPropagation(); e.preventDefault();
    if (foods.some(function (f) { return f.b === b.dataset.b; })) foods = foods.filter(function (f) { return f.b !== b.dataset.b; }); else foods.push({ b: b.dataset.b, n: b.dataset.n, ci: freeCol() });
    show();
  }, true);
  window.zoneProse = function (it) {
    var b = binom(it.s), z = b && Z.f[b]; if (!z || "ABCDEFGHIJMN".indexOf(it.c) < 0) return "";
    var ann = /annual/i.test(z[2]) && !/perennial/i.test(z[2]);
    var zt = "hardiness zones " + z[0] + (z[3] === "k" ? " and warmer" : z[1] > z[0] ? "\u2013" + z[1] : "");
    return (ann ? "An annual, it can be propagated in " : "It lives through the winter in ") + '<span class="zt" data-tip="Hardiness zones|Where the coldest winter night lets this plant live through the winter.' + (ann ? " It is an annual, which lives one season, so these are the zones it can be propagated in." : "") + '">' + zt + "</span>." +
      '<button class="mapb zoneb" type="button" data-b="' + esc_(b) + '" data-n="' + esc_(it.n) + '" data-tip="Zones on the map|Shades the places whose coldest winter night falls in this plant&#39;s zones.">Show these zones</button>';
  };
  window.zoneRow = function (it) {
    var b = binom(it.s), z = b && Z.f[b]; if (!z || "ABCDEFGHIJMN".indexOf(it.c) < 0) return "";
    var ann = /annual/i.test(z[2]) && !/perennial/i.test(z[2]);
    var txt = z[3] === "k" ? "Hardiness zones " + z[0] + " and warmer" : "Hardiness zones " + z[0] + (z[1] > z[0] ? "–" + z[1] : "");
    return '<span class="zrow"><span data-tip="Hardiness zones|Where the coldest winter night lets this plant live through the winter.' + (ann ? " It is an annual, which lives one season, so these are the zones it can be propagated in." : "") + '">' + txt + (ann ? " (an annual)" : "") + '</span> <button class="mapb zoneb" type="button" data-b="' + esc_(b) + '" data-n="' + esc_(it.n) + '" data-tip="Zones on the map|Shades the places whose coldest winter night falls in this plant&#39;s zones.">Show these zones</button></span>';
  };
  map.on("styledata", function () { if (map.getLayer("zones")) try { map.moveLayer("zones"); restackKeys(); } catch (e) {} });
  if (typeof render === "function") render();
})();
// Keep the open explainer box inside the window whatever the browser zoom: it scrolls inside itself instead.
(function () {
  var info = document.getElementById("info"); if (!info) return;
  function fit() {
    if (info.hidden || getComputedStyle(info).display === "none") return;
    var top = info.getBoundingClientRect().top;
    info.style.maxHeight = Math.max(160, window.innerHeight - Math.max(0, top) - 12) + "px"; info.style.overflowY = "auto";
  }
  new MutationObserver(function () { requestAnimationFrame(fit); }).observe(info, { attributes: true, childList: true, subtree: false });
  window.addEventListener("resize", fit); document.addEventListener("click", function () { setTimeout(fit, 30); });
  fit();
})();
// A draggable line between the foods on the map and the full list below it.
(function () {
  var fb = document.getElementById("foodbox"), sl = document.getElementById("sellist"); if (!fb || !sl) return;
  var st = document.createElement("style");
  st.textContent = "#selSplit{flex:none;height:9px;margin:0 10px 1px;cursor:ns-resize;position:relative;touch-action:none}" +
    "#selSplit::before{content:'';position:absolute;left:38%;right:38%;top:3px;height:3px;border-radius:2px;background:#4a3d26}#selSplit:hover::before,#selSplit.drag::before{background:#c9a85c}" +
    "#selSplit:has(+#foodbox[hidden]),#selSplit:has(+#foodbox.shut){display:none}.mapb.watb{margin-left:0;display:inline-block}.mapb.watb.on{background:#c9a85c;border-color:#c9a85c;color:#0a0907}";
  document.head.appendChild(st);
  var h = document.createElement("div"); h.id = "selSplit"; h.dataset.tip = "Drag|Drag up or down to give more room to the foods on the map or to the full list above. Double-click to reset.";
  fb.parentNode.insertBefore(h, fb);
  var y0 = 0, h0 = 0;
  h.addEventListener("pointerdown", function (e) { e.preventDefault(); h.setPointerCapture(e.pointerId); y0 = e.clientY; h0 = sl.getBoundingClientRect().height; h.classList.add("drag"); });
  h.addEventListener("pointermove", function (e) {
    if (!h.classList.contains("drag")) return;
    var room = window.innerHeight * 0.75, px = Math.max(40, Math.min(room, h0 - (e.clientY - y0)));
    sl.style.maxHeight = px + "px";
  });
  var end = function () { h.classList.remove("drag"); };
  h.addEventListener("pointerup", end); h.addEventListener("pointercancel", end);
  h.addEventListener("dblclick", function () { sl.style.maxHeight = ""; });
})();

// Not-alive foods on the map: fresh water (every lake, river, stream, pond and drinking-water point in
// OpenStreetMap, drawn down to the closest zoom) for Water, and the sea for Sea salt.
(function () {
  if (typeof map === "undefined") return;
  var SRC = "https://tiles.openfreemap.org/planet", on = { fresh: false, sea: false }, MIN = N.MIN || {};
  Object.keys(MIN).forEach(function (f) { on["m:" + f] = false; });
  var ord = [];
  // World areas for three of the not-alive foods, drawn from one small grid (1/8 degree a pixel):
  // bit 1 limestone-type rock, bit 2 salt-bearing rock, bit 4 clay-rich soil.
  var DOTC = { "Rock salt": "#f2efe6", "Slaked lime (cal)": "#d6adc6", "Edible clay": "#c99c80", "Baking soda and natron": "#9cc2c4" }, wfold = false;
  var ROCKBIT = { "Slaked lime (cal)": 1, "Rock salt": 2, "Edible clay": 4 }, ROCKCOL = { 1: [176, 122, 152], 2: [244, 241, 232], 4: [125, 79, 58] }, rockVal = null, rockWait = [];
  if (N.ROCK) {
    var rimg = new Image();
    rimg.onload = function () { var c = document.createElement("canvas"); c.width = 2880; c.height = 1440; var g = c.getContext("2d"); g.drawImage(rimg, 0, 0); rockVal = g.getImageData(0, 0, 2880, 1440).data; rockWait.forEach(function (f) { f(); }); rockWait = []; };
    rimg.src = "data:image/png;base64," + N.ROCK;
    var rockTile = function (bit, z, x, y) {
      var S = 256, n = Math.pow(2, z), px = new Uint8ClampedArray(S * S * 4), col = ROCKCOL[bit];
      for (var j = 0; j < S; j++) {
        var my = Math.PI * (1 - 2 * (y * S + j + 0.5) / (S * n)), lat = Math.atan(Math.sinh(my)) * 180 / Math.PI, r = Math.min(1439, Math.max(0, Math.floor((90 - lat) * 8)));
        for (var i = 0; i < S; i++) {
          var lon = (x * S + i + 0.5) / (S * n) * 360 - 180, c = Math.min(2879, Math.max(0, Math.floor((lon + 180) * 8)));
          if (!(rockVal[(r * 2880 + c) * 4] & bit)) continue;
          var o = (j * S + i) * 4; px[o] = col[0]; px[o + 1] = col[1]; px[o + 2] = col[2]; px[o + 3] = 255;
        }
      }
      var cv = typeof OffscreenCanvas !== "undefined" ? new OffscreenCanvas(S, S) : Object.assign(document.createElement("canvas"), { width: S, height: S });
      cv.getContext("2d").putImageData(new ImageData(px, S, S), 0, 0);
      if (cv.convertToBlob) return cv.convertToBlob({ type: "image/png" }).then(function (b) { return b.arrayBuffer(); });
      return new Promise(function (res) { cv.toBlob(function (b) { b.arrayBuffer().then(res); }, "image/png"); });
    };
    try {
      maplibregl.addProtocol("rocktile", function (p) {
        var m = /^rocktile:\/\/(\d+)\/(\d+)\/(\d+)\/(\d+)/.exec(p.url);
        var go = function () { return rockTile(+m[1], +m[2], +m[3], +m[4]).then(function (d) { return { data: d }; }); };
        return rockVal ? go() : new Promise(function (res) { rockWait.push(function () { go().then(res); }); });
      });
    } catch (e) {}
  }
  var LAYERS = {
    fresh: [
      { id: "wat-fresh", type: "fill", "source-layer": "water", filter: ["match", ["get", "class"], ["lake", "river", "pond"], true, false], paint: { "fill-color": "#7cb8dc", "fill-opacity": 0.85 } },
      { id: "wat-way", type: "line", "source-layer": "waterway", paint: { "line-color": "#7cb8dc", "line-opacity": 0.9,
          "line-width": ["interpolate", ["linear"], ["zoom"], 3, ["match", ["get", "class"], "river", 0.7, 0.25], 10, ["match", ["get", "class"], "river", 2, 0.9], 16, ["match", ["get", "class"], "river", 6, 2.5]] } },
      { id: "wat-tap", type: "circle", "source-layer": "poi", minzoom: 11, filter: ["==", ["get", "class"], "drinking_water"],
        paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 11, 2, 16, 5], "circle-color": "#cfe6f3", "circle-stroke-color": "#2f6f99", "circle-stroke-width": 1 } }],
    sea: [{ id: "wat-sea", type: "fill", "source-layer": "water", filter: ["==", ["get", "class"], "ocean"], paint: { "fill-color": "#4a86b3", "fill-opacity": 0.6 } }]
  };
  var NOTE = { fresh: "<b>Fresh water</b>Every lake, river, stream, pond and drinking-water tap mapped in OpenStreetMap, in pale blue, down to street level. Water from the open ground may need making safe before drinking.",
    sea: "<b>The sea</b>Sea salt can be made from any sea water, shown in blue. Salt is left behind as the water dries off in the sun or over a fire." };
  var key = document.createElement("div"); key.id = "watKey"; key.hidden = true;
  key.style.cssText = "max-width:330px;background:rgba(10,9,7,.96);border:1px solid #3a3121;border-radius:6px;padding:9px 12px;font-size:12.6px;line-height:1.45;color:#d9d6cf;flex:none";
  keyHost().appendChild(key);
  function ensure() {
    Object.keys(MIN).forEach(function (f, i) {
      var id = "min" + i, k = "m:" + f, bit = N.ROCK && ROCKBIT[f], rid = "rock" + bit;
      if (bit) {
        if (on[k] && !map.getSource(rid)) map.addSource(rid, { type: "raster", tiles: ["rocktile://" + bit + "/{z}/{x}/{y}"], tileSize: 256, maxzoom: 7 });
        if (on[k] && !map.getLayer(rid)) map.addLayer({ id: rid, type: "raster", source: rid, paint: { "raster-opacity": 0.8, "raster-resampling": "nearest", "raster-fade-duration": 0 } });
        else if (map.getLayer(rid)) { map.setLayoutProperty(rid, "visibility", on[k] ? "visible" : "none"); if (on[k]) map.moveLayer(rid); }
      }
      if (!map.getSource(id)) map.addSource(id, { type: "geojson", data: { type: "FeatureCollection", features: MIN[f].map(function (c) { return { type: "Feature", properties: {}, geometry: { type: "Point", coordinates: c } }; }) } });
      if (!map.getLayer(id)) map.addLayer({ id: id, type: "circle", source: id, layout: { visibility: on[k] ? "visible" : "none" },
        paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 2.2, 8, 4, 14, 6], "circle-color": DOTC[f] || "#e3ddd0", "circle-stroke-color": "#3b3a45", "circle-stroke-width": 0.8, "circle-opacity": 0.9 } });
      else { map.setLayoutProperty(id, "visibility", on[k] ? "visible" : "none"); map.moveLayer(id); }
    });
    if (!map.getSource("wat")) map.addSource("wat", { type: "vector", url: SRC, maxzoom: 14 });
    Object.keys(LAYERS).forEach(function (k) { LAYERS[k].forEach(function (L) {
      if (!map.getLayer(L.id)) map.addLayer(Object.assign({ source: "wat", layout: { visibility: on[k] ? "visible" : "none" } }, L));
      else { map.setLayoutProperty(L.id, "visibility", on[k] ? "visible" : "none"); map.moveLayer(L.id); }
    }); });
  }
  function paintKey() {
    var ks = ord.filter(function (k) { return on[k]; });
    key.hidden = !ks.length;
    var MTXT = {
      "Slaked lime (cal)": ["Slaked lime is made by burning limestone and wetting it.", "Shaded plum: limestone and chalk at the surface, across the whole world.", "places where limestone, chalk or calcite (the mineral limestone is made of) has been recorded, and limestone quarries"],
      "Rock salt": ["", "Shaded white: rock left by dried-up seas, across the whole world. It holds rock salt, and gypsum too, so not every shaded place has salt.", "places where rock salt (halite) has been recorded, including salt mines, salt flats and salt lakes"],
      "Edible clay": ["", "Shaded brown: soil that is at least 35% clay just below the surface, across the whole world. This is clay-rich soil of any kind, not only the clays people eat.", "places where clay, or a clay mineral such as kaolinite, has been recorded"],
      "Baking soda and natron": ["", "", "places where natron, trona or a related soda mineral has been recorded, including soda lakes. No world map of where soda minerals lie was found, so there is no shading"]
    };
    var NM = { fresh: "Fresh water", sea: "The sea" };
    var desc = function (k) {
      if (k.slice(0, 2) !== "m:") return NOTE[k].replace(/^<b>[^<]*<\/b>/, "");
      var f = k.slice(2), t = MTXT[f] || ["", "", "places where it has been recorded"];
      var us = MIN[f].filter(function (c) { return c[0] > -170 && c[0] < -65 && c[1] > 18 && c[1] < 72; }).length * 2 > MIN[f].length;
      return (t[0] ? t[0] + " " : "") + (N.ROCK && t[1] ? t[1] + " " : "") + "Dots: " + MIN[f].length.toLocaleString() + " " + t[2] + ". The dots are a partial record" + (us ? ", fullest for the United States" : "") + (N.ROCK && t[1] ? "; the shading is the worldwide picture" : "") + ".";
    };
    var sw = function (k) {
      if (k === "fresh") return "background:#7cb8dc"; if (k === "sea") return "background:#4a86b3";
      var f = k.slice(2), bit = ROCKBIT[f], dot = DOTC[f] || "#e3ddd0";
      return bit && N.ROCK ? "background:radial-gradient(circle," + dot + " 0 3px,#3b3a45 3.2px 4px,rgb(" + ROCKCOL[bit].join(",") + ") 4.2px)" : "background:radial-gradient(circle," + dot + " 0 3.5px,#3b3a45 3.7px 4.5px,transparent 4.7px)";
    };
    key.innerHTML = '<div class="kkh" data-tip="Drag|Drag this box by its title up or down to change the order of the boxes here. The box higher up is drawn on top of the map."><b>Not-alive foods on the map (' + ks.length + ')</b><button class="tog" type="button" id="watFold" data-tip="Fold|Folds this box down, or opens it again. Everything in it stays on the map.">' + (wfold ? "+" : "\u2212") + "</button></div>" +
      (wfold ? "" : ks.map(function (k) { return '<div class="kkw" data-k="' + esc_(k) + '" data-tip="Drag|Drag this up or down to change the order. The one higher in the list is drawn on top of the map."><div class="kki"><span class="kgrip">\u2807</span><span class="kks" style="' + sw(k) + '"></span><b>' + esc_(NM[k] || k.slice(2)) + '</b><button class="selx" type="button" data-off="' + esc_(k) + '" data-tip="Take off|Takes only this one off the map.">\u00d7</button></div><p class="kkp">' + desc(k) + "</p></div>"; }).join("") +
      (ks.length > 1 ? '<button class="mapb" type="button" id="watOff" style="margin:2px 0 0">Take all off the map</button>' : ""));
  }
  function setOn(k, v) { on[k] = v; ord = ord.filter(function (x) { return x !== k; }); if (v) ord.unshift(k); try { ensure(); } catch (e) {} paintKey(); mark(); restackKeys(); if (window.onWaterChange) window.onWaterChange(); }
  var MKEYS = Object.keys(MIN);
  key._layers = function () { var ids = []; ord.forEach(function (k) { if (!on[k]) return;
    if (LAYERS[k]) LAYERS[k].slice().reverse().forEach(function (L) { ids.push(L.id); });
    else { var f = k.slice(2); ids.push("min" + MKEYS.indexOf(f)); if (ROCKBIT[f]) ids.push("rock" + ROCKBIT[f]); } }); return ids; };
  kSortable(key, ".kkw", null, function (rows) { ord = rows.map(function (r) { return r.dataset.k; }).concat(ord.filter(function (k) { return !on[k]; })); paintKey(); restackKeys(); });
  key.addEventListener("click", function (e) {
    var x = e.target.closest && e.target.closest("[data-off]"); if (typeof hideTip === "function") hideTip();
    if (x) { setOn(x.dataset.off, false); return; }
    if (e.target.id === "watFold") { wfold = !wfold; paintKey(); return; }
    if (e.target.id === "watOff") Object.keys(on).forEach(function (k) { setOn(k, false); });
  });
  map.on("styledata", function () { if (Object.keys(on).some(function (k) { return on[k]; })) try { ensure(); restackKeys(); } catch (e) {} });
  var WHICH = { "Water": "fresh", "Sea salt": "sea", "Fleur de sel": "sea", "Sel gris": "sea", "Solar sea salt": "sea" };
  function mark() {
    document.querySelectorAll(".row .c1 .nm").forEach(function (nm) {
      var t = nm.textContent.trim(), k = WHICH[t] || (MIN[t] ? "m:" + t : ""); if (!k) return;
      var row = nm.closest(".row"), c1 = (row && row.querySelector(".fbtn")) || nm.parentNode, b = c1.querySelector(".watb");
      if (!b) { b = document.createElement("button"); b.type = "button"; b.className = "mapb watb"; b.dataset.wat = k; c1.appendChild(b); }
      b.textContent = on[k] ? "On map" : "Map"; b.classList.toggle("on", on[k]);
      b.dataset.tip = k === "fresh" ? "Map|Shows every lake, river, stream, pond and drinking-water tap on the map, down to street level." : k === "sea" ? "Map|Shows the sea, which sea salt can be made from." : "Map|Shows where it lies in the ground across the world, with dots on the places it has been recorded.";
    });
  }
  document.addEventListener("click", function (e) { var b = e.target.closest && e.target.closest(".watb"); if (!b) return; e.stopPropagation(); e.preventDefault(); setOn(b.dataset.wat, !on[b.dataset.wat]); }, true);
  var lst = document.getElementById("lst"), t = 0;
  if (lst) new MutationObserver(function () { if (!t) t = requestAnimationFrame(function () { t = 0; mark(); }); }).observe(lst, { childList: true, subtree: true });
  window.nutWater = setOn;
  window.nutWaterKeyOf = function (name) { return WHICH[name] || (MIN[name] ? "m:" + name : ""); };
  window.nutWaterIs = function (k) { return !!on[k]; };
  if (typeof render === "function") render();
})();
// Stars behind the globe and around the flat map. The map draws nothing outside the Earth, so whatever is behind it shows.
(function () {
  var m = document.getElementById("map"); if (!m) return;
  var S = 700, c = document.createElement("canvas"); c.width = c.height = S; var g = c.getContext("2d"), seed = 7;
  var rnd = function () { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
  for (var k = 0; k < 560; k++) {
    var x = rnd() * S, y = rnd() * S, big = rnd(), r = big > 0.985 ? 1.5 : big > 0.92 ? 1.05 : 0.7, a = 0.3 + rnd() * (big > 0.92 ? 0.65 : 0.45);
    var tint = rnd(), col = tint < 0.18 ? "196,214,236" : tint < 0.24 ? "236,228,222" : "232,236,242";
    g.fillStyle = "rgba(" + col + "," + a.toFixed(2) + ")"; g.beginPath(); g.arc(x, y, r, 0, 6.2832); g.fill();
    if (r > 1) { g.fillStyle = "rgba(" + col + ",0.12)"; g.beginPath(); g.arc(x, y, r * 2.6, 0, 6.2832); g.fill(); }
  }
  m.style.backgroundImage = "url(" + c.toDataURL("image/png") + ")"; m.style.backgroundSize = S + "px " + S + "px";
})();
var ms = $n("mapsub"); if (ms && N.guide) ms.insertAdjacentHTML("afterend", N.guide);
(function () {
  var lst = $n("lst"), head = lst && lst.querySelector(".khead .psec"), st = $n("status");
  if (head) head.dataset.tip = "The foods|Every food on this page, grouped into categories and subcategories. Open a group to see its foods. The three boxes below switch each verdict on or off.";
  if (st) st.dataset.tip = "Foods shown|How many foods pass the filters now set, out of all the foods on the page.";
  var sync = function () { document.body.classList.toggle("lstmin", !!lst && lst.classList.contains("min")); };
  if (lst) { new MutationObserver(sync).observe(lst, { attributes: true, attributeFilter: ["class"] }); sync(); }
  // The display font draws a capital H in a shape that reads as lower case. Swap in a plain capital.
  var fixH = function (el) { if (!el || el.dataset.hfix) return; el.dataset.hfix = "1"; el.innerHTML = el.innerHTML.replace(/(^|[\s(>])H(?=[a-z])/g, '$1<span class="capH">H</span>'); };
  var fit = function () {
    document.querySelectorAll("#key h1, #info .hpanel > h2").forEach(fixH);
    var h1 = document.querySelector("#key h1"); if (h1) { var f = 30; h1.style.fontSize = f + "px"; while (f > 12 && h1.scrollWidth > h1.clientWidth) { f -= 0.5; h1.style.fontSize = f + "px"; } }
    var hb = document.querySelectorAll("#key .hbtns .hbtn");
    if (hb.length && hb[0].clientWidth) { var fs = 19; hb.forEach(function (b) { b.style.setProperty("font-size", fs + "px", "important"); });
      while (fs > 11 && [].some.call(hb, function (b) { return b.scrollWidth > b.clientWidth; })) { fs -= 0.5; hb.forEach(function (b) { b.style.setProperty("font-size", fs + "px", "important"); }); } }
    var tbn = $n("topbtns"), inf = $n("info");
    if (tbn) { var tbs = tbn.querySelectorAll(".hbtn"); tbs.forEach(function (b) { b.style.removeProperty("font-size"); b.style.removeProperty("padding"); });
      if (tbs.length && window.innerWidth > 1100) { var tf = parseFloat(getComputedStyle(tbs[0]).fontSize), rh = tbs[0].offsetHeight;
        while (tf > 12 && tbn.offsetHeight > rh * 2 + 10) { tf -= 0.5; tbs.forEach(function (b) { b.style.setProperty("font-size", tf + "px", "important"); b.style.setProperty("padding", Math.round(tf * .42) + "px " + Math.round(tf * .55) + "px", "important"); }); rh = tbs[0].offsetHeight; } } }
    if (tbn && inf && window.innerWidth > 1100) inf.style.top = (tbn.offsetTop + tbn.offsetHeight + 8) + "px";
  };
  fit(); window.addEventListener("resize", fit); setTimeout(fit, 1500);
  if (window.ResizeObserver && $n("rcol")) { var rcw = 0; new ResizeObserver(function () { var w = $n("rcol").offsetWidth; if (w !== rcw) { rcw = w; fit(); } }).observe($n("rcol")); }
  document.addEventListener("click", function (e) { if (e.target.closest && e.target.closest('.tog[data-fold="key"]')) setTimeout(fit, 30); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fit);
  new MutationObserver(function () { document.querySelectorAll("#foodbox h2").forEach(function (e) { delete e.dataset.hfix; }); }).observe(document.body, { attributes: true, attributeFilter: ["style"], subtree: false });
  // Open over Africa and Europe, not the Pacific.
  try { var seen = false; map.once("idle", function () { if (seen) return; seen = true; var c = map.getCenter(); if (c.lng < -60 || c.lng > 90) map.jumpTo({ center: [10, 24] }); }); } catch (e) {}
})();
if (typeof render === "function") render();
})();
