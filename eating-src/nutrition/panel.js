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

// ---------- link foods to the table ----------
var idx = new Map(), man = new Map();
N.P.forEach(function (p, pi) { p.i.forEach(function (id) { var k = p.c + "|" + id; if (!idx.has(k)) idx.set(k, pi); }); });
N.M.forEach(function (m) { man.set(m[0] + "|" + m[1] + "|" + m[2], m[3]); });
function binom(s) { var m = /^([A-Z][a-z-]+)\s+(?:[x×]\s*)?([a-z][a-z-]+)/.exec(s || ""); return m && !/^(sp|spp|var|subsp)$/.test(m[2]) ? m[1] + " " + m[2] : ""; }
function link(it) {
  var k = man.get(it.c + "|n|" + it.n.toLowerCase()); if (k !== undefined) return k;
  k = man.get(it.c + "|p|" + (it.p || "").toLowerCase()); if (k !== undefined) return k;
  var cl = CLS[it.c]; if (!cl) return -1;
  if (it.c === "I" && !/pollen/i.test(it.p || "")) return -1;
  // The table holds fresh foods. A dried, cured or pressed form of one is a different food by weight.
  if (/\b(dried|cured|pickled|syrup|flour|powder|extract|oil)\b/i.test(it.p || "")) return -1;
  var b = binom(it.s), ids = b ? [b] : [];
  // A name key is used only when every food on the page that carries it has the same Latin name.
  (it.keys || "").split(",").filter(Boolean).forEach(function (k) { if (keyNames[k] && keyNames[k].size === 1) ids.push(k); });
  for (var a = 0; a < cl.length; a++) for (var j = 0; j < ids.length; j++) { var h = idx.get(cl[a] + "|" + ids[j]); if (h !== undefined) return variant(h, it); }
  return -1;
}
function words(t) { return (t || "").toLowerCase().split(/[^a-z]+/).filter(function (w) { return w.length >= 4; }).map(function (w) { return w.slice(0, 4); }); }
function variant(h, it) {
  var alts = N.P[h].a; if (!alts) return h;
  var mine = words(it.n), best = h, bs = -1;
  [h].concat(alts).forEach(function (pi) { var d = words(N.P[pi].d), sc = 0; mine.forEach(function (w) { if (d.indexOf(w) >= 0) sc++; }); if (sc > bs) { bs = sc; best = pi; } });
  return best;
}
var keyNames = {};
items.forEach(function (it) { var b = binom(it.s) || it.s; (it.keys || "").split(",").filter(Boolean).forEach(function (k) { (keyNames[k] = keyNames[k] || new Set()).add(b); }); });
items.forEach(function (it) { it.nu = link(it); });
var linked = items.filter(function (it) { return it.nu >= 0; });
var counted = linked.filter(function (it) { return N.P[it.nu].v.kcal !== undefined; });

// ---------- targets ----------
var opt = { kcal: T.energy, kg: T.kg, cap: 500, day: 4000, st: { E: true, S: true, Q: false }, scope: "", nohaz: false, off: {}, out: {} };
function target(code) { if (code === "kcal") return opt.kcal; if (T.min[code] !== undefined) return T.min[code]; if (T.perkg[code] !== undefined) return T.perkg[code] * opt.kg; return null; }
var TCODES = Object.keys(T.min).concat(Object.keys(T.perkg));
function fmt(v) { if (v === 0) return "0"; var a = Math.abs(v); return a >= 100 ? Math.round(v).toLocaleString() : a >= 10 ? (Math.round(v * 10) / 10).toString() : a >= 1 ? (Math.round(v * 100) / 100).toString() : Number(v.toPrecision(2)).toString(); }
function bar(pct, over) { var w = Math.max(0, Math.min(100, pct)); return '<span class="nbar' + (over ? " over" : pct >= 99.5 ? " full" : "") + '"><i style="width:' + w + '%"></i></span>'; }

// ---------- one food's figures ----------
window.nutRow = function (it) {
  if (it.nu === undefined || it.nu < 0) return "";
  var p = N.P[it.nu], n = Object.keys(p.v).length, head;
  if (n) head = "Nutrition per 100 g: " + (p.v.kcal !== undefined ? fmt(p.v.kcal) + " kcal, " : "") + n + " figures on record";
  else head = "Nutrition: ranges on record, weight basis not stated";
  return '<details class="nud" data-nu="' + it.i + '"><summary>' + head + '</summary><div class="nub"></div></details>';
};
function foodTable(p) {
  var h = "";
  var rows = N.codes.filter(function (c) { return p.v[c] !== undefined; });
  if (rows.length) {
    h += '<table class="ntab"><thead><tr><th>Per 100 g</th><th>Amount</th><th colspan="2">Share of a day\'s target</th></tr></thead><tbody>';
    rows.forEach(function (c) {
      var t = target(c), v = p.v[c], pct = t ? 100 * v / t : null;
      h += "<tr><td>" + LAB[c][0] + "</td><td>" + fmt(v) + " " + LAB[c][1] + "</td><td>" + (pct === null ? "" : (pct < 1 && pct > 0 ? "under 1" : Math.round(pct)) + "%") + "</td><td>" + (pct === null ? "" : bar(pct)) + "</td></tr>";
    });
    h += "</tbody></table>";
    var miss = TCODES.filter(function (c) { return p.v[c] === undefined; }).map(function (c) { return LAB[c][0]; });
    if (miss.length) h += '<p class="nnote"><b>No figure on record for:</b> ' + miss.join(", ") + ". A blank is not a zero.</p>";
  }
  if (p.d) h += '<p class="nnote"><b>Figures are for:</b> ' + esc_(p.d) + ".</p>";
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
  var W = n + m + nart + 1, Tb = [], basis = new Int32Array(m), ai = n + m;
  for (i = 0; i < m; i++) { var r = new Float64Array(W); r.set(A[i]); if (types[i] > 0) { r[n + i] = -1; r[ai] = 1; basis[i] = ai++; } else { r[n + i] = 1; basis[i] = n + i; } r[W - 1] = b[i]; Tb.push(r); }
  function pivot(l, e, z) {
    var pr = Tb[l], pv = pr[e], k, q;
    for (k = 0; k < W; k++) pr[k] /= pv;
    for (q = 0; q < m; q++) { if (q === l) continue; var f = Tb[q][e]; if (f !== 0) { var rw = Tb[q]; for (k = 0; k < W; k++) rw[k] -= f * pr[k]; } }
    if (z) { var g = z[e]; if (g !== 0) for (k = 0; k < W; k++) z[k] -= g * pr[k]; }
    basis[l] = e;
  }
  function run(cost, ncols) {
    var z = new Float64Array(W), k, q;
    for (k = 0; k < W - 1; k++) z[k] = cost[k];
    for (q = 0; q < m; q++) { var cb = cost[basis[q]]; if (cb !== 0) { var rw = Tb[q]; for (k = 0; k < W; k++) z[k] -= cb * rw[k]; } }
    for (var iter = 0; iter < 60000; iter++) {
      var e = -1, best = -1e-9;
      if (iter < 4000) { for (k = 0; k < ncols; k++) if (z[k] < best) { best = z[k]; e = k; } }
      else { for (k = 0; k < ncols; k++) if (z[k] < -1e-9) { e = k; break; } }
      if (e < 0) return -z[W - 1];
      var l = -1, mr = Infinity;
      for (q = 0; q < m; q++) { var a = Tb[q][e]; if (a > 1e-9) { var ratio = Tb[q][W - 1] / a; if (ratio < mr - 1e-12 || (Math.abs(ratio - mr) <= 1e-12 && l >= 0 && basis[q] < basis[l])) { mr = ratio; l = q; } } }
      if (l < 0) return -Infinity;
      pivot(l, e, z);
    }
    return NaN;
  }
  if (nart) {
    var c1 = new Float64Array(W - 1); for (j = n + m; j < W - 1; j++) c1[j] = 1;
    var v1 = run(c1, W - 1); if (!(v1 < 1e-7)) return null;
    for (i = 0; i < m; i++) if (basis[i] >= n + m) { for (j = 0; j < n + m; j++) if (Math.abs(Tb[i][j]) > 1e-9) { pivot(i, j, null); break; } }
  }
  var c2 = new Float64Array(W - 1); c2.set(c);
  var v = run(c2, n + m); if (!isFinite(v)) return null;
  var x = new Float64Array(n); for (i = 0; i < m; i++) if (basis[i] < n) x[basis[i]] = Tb[i][W - 1];
  return x;
}

// ---------- which foods are in play ----------
function inScope(it, scope) {
  if (!scope) return true;
  if (scope === "F") return match(it);
  if (EVERYWHERE.indexOf(it.c) >= 0 && !it.cl.length) return true;
  if (scope[0] === "C") return it.cl.indexOf(scope.slice(2)) >= 0;
  var r = scope.slice(2); return it.r === r || it.r === "WW" || it.cl.some(function (c) { return N.reg[c] === r; });
}
function pool(o) {
  var by = new Map();
  counted.forEach(function (it) {
    if (!o.st[it.st] || it.c === "O" || o.out[it.nu] || (o.nohaz && it.haz) || !inScope(it, o.scope)) return;
    var g = by.get(it.nu); if (!g) by.set(it.nu, g = { pi: it.nu, p: N.P[it.nu], its: [] }); g.its.push(it);
  });
  return Array.from(by.values());
}

// ---------- build one day ----------
function solve(o, weights) {
  var foods = pool(o), n = foods.length; if (!n) return { foods: [], none: true };
  var mins = [["kcal", o.kcal]].concat(TCODES.filter(function (c) { return !o.off[c]; }).map(function (c) { return [c, T.min[c] !== undefined ? T.min[c] : T.perkg[c] * o.kg]; }));
  var maxs = [["kcal", o.kcal * 1.1]].concat(Object.keys(T.max).map(function (c) { return [c, T.max[c]]; }));
  // Aim 1% past each target and 1% inside each limit, so that rounding to whole grams cannot tip a day under.
  var ns = mins.length, nv = n + ns, capped = {}, x = null, UP = 1.01, DOWN = 0.99;
  for (var round = 0; round < 25; round++) {
    var A = [], ty = [], b = [], k, j, row;
    for (k = 0; k < ns; k++) { row = new Float64Array(nv); for (j = 0; j < n; j++) row[j] = (foods[j].p.v[mins[k][0]] || 0) / (mins[k][1] * UP); row[n + k] = 1; A.push(row); ty.push(1); b.push(1); }
    for (k = 0; k < maxs.length; k++) { row = new Float64Array(nv); for (j = 0; j < n; j++) row[j] = (foods[j].p.v[maxs[k][0]] || 0) / (maxs[k][1] * DOWN); A.push(row); ty.push(-1); b.push(1); }
    row = new Float64Array(nv); for (j = 0; j < n; j++) row[j] = 100 / o.day; A.push(row); ty.push(-1); b.push(1);
    Object.keys(capped).forEach(function (q) { var rw = new Float64Array(nv); rw[+q] = 100 / o.cap; A.push(rw); ty.push(-1); b.push(1); });
    var c = new Float64Array(nv); for (j = 0; j < n; j++) c[j] = (weights ? weights[foods[j].pi] || 1 : 1) * 100 / o.day; for (k = 0; k < ns; k++) c[n + k] = 1e4;
    x = simplex(c, A, ty, b); if (!x) return { foods: [], fail: true };
    var more = false; for (j = 0; j < n; j++) if (x[j] * 100 > o.cap * 1.0001 && !capped[j]) { capped[j] = 1; more = true; }
    if (!more) break;
  }
  var chosen = []; for (var q = 0; q < n; q++) { var g = Math.round(x[q] * 100); if (g >= 1) chosen.push({ f: foods[q], g: g }); }
  chosen.sort(function (a, b2) { return b2.g - a.g; });
  var tot = {}; N.codes.forEach(function (cd) { var s = 0; chosen.forEach(function (ch) { s += (ch.f.p.v[cd] || 0) * ch.g / 100; }); tot[cd] = s; });
  var cover = mins.map(function (mn) { return { c: mn[0], t: mn[1], v: tot[mn[0]], pct: 100 * tot[mn[0]] / mn[1] }; });
  var short = cover.filter(function (cv) { return cv.pct < 99.5; });
  return { foods: chosen, tot: tot, cover: cover, short: short, complete: !short.length, n: n, weight: chosen.reduce(function (s, ch) { return s + ch.g; }, 0) };
}
window.nutSolve = solve; window.nutOpt = opt; window.nutData = N;

// ---------- the panel ----------
var REGN = typeof REG !== "undefined" ? REG : {};
var sec = document.createElement("section"); sec.className = "hpanel"; sec.id = "hp9"; sec.hidden = true;
var regOpts = ["AF", "AS", "EU", "NA", "LA", "OC"].map(function (r) { return '<option value="R:' + r + '">' + REGN[r] + "</option>"; }).join("");
var ccs = {}; counted.forEach(function (it) { it.cl.forEach(function (c) { ccs[c] = 1; }); });
var ccOpts = Object.keys(ccs).filter(function (c) { return CNAME[c]; }).sort(function (a, b) { return CNAME[a].localeCompare(CNAME[b]); }).map(function (c) { return '<option value="C:' + c + '">' + CNAME[c] + "</option>"; }).join("");
sec.innerHTML = '<h2>Nutrition and Full-Day Combos</h2><div class="inner nutp">' +
  '<p id="nutLede"></p>' +
  '<div class="nform">' +
  '<label>Where<select id="nuScope"><option value="">Whole world</option><option value="F">Only the foods showing in the foods box (follows its filters and the map square)</option><optgroup label="Part of the world">' + regOpts + '</optgroup><optgroup label="Recorded growing in">' + ccOpts + "</optgroup></select></label>" +
  '<label>Energy for the day (kcal)<input id="nuKcal" type="number" min="1200" max="4000" step="50" value="' + opt.kcal + '"></label>' +
  '<label>Body weight (kg), for the protein building blocks<input id="nuKg" type="number" min="30" max="150" step="1" value="' + opt.kg + '"></label>' +
  '<label>Most of any one food (g)<input id="nuCap" type="number" min="50" max="2000" step="50" value="' + opt.cap + '"></label>' +
  '<label>Most food in a day (g)<input id="nuDay" type="number" min="1500" max="8000" step="100" value="' + opt.day + '"></label>' +
  '<div class="nchk"><span>Use foods marked</span><label><input type="checkbox" id="nuE" checked> Green light</label><label><input type="checkbox" id="nuS" checked> Situational green light</label><label><input type="checkbox" id="nuQ"> Your call</label><label><input type="checkbox" id="nuHaz"> Leave out foods with a safety warning</label></div>' +
  '<details class="ntg"><summary>Targets to reach (untick any you cover another way, such as vitamin D from sunlight)</summary><div id="nuTargets"></div></details>' +
  '<div class="nbtns"><button class="btn" id="nuGo" type="button">Build a full day</button><button class="btn" id="nuAgain" type="button">Another one</button><button class="btn mini" id="nuBack" type="button" hidden>Put back the foods I left out</button></div>' +
  "</div>" +
  '<div id="nuOut"></div>' +
  '<h3>Part of the world by part of the world</h3><p>Whether a full day can be put together from the foods with figures on record in each place, using the settings above. The first column uses green light foods alone. The second adds situational green light foods, which is where the parts of animals found dead, wild honey and eggs that would never hatch come in.</p><div id="nuRegions"><button class="btn mini" id="nuRegGo" type="button">Work it out</button></div>' +
  '<h3>Richest foods for each target</h3><p>The five foods with the most of each nutrient per 100 g, among the foods in play above.</p><div id="nuRich"><button class="btn mini" id="nuRichGo" type="button">Show the list</button></div>' +
  N.static +
  "</div>";
document.getElementById("info").appendChild(sec);
var nb = document.createElement("button"); nb.className = "hbtn"; nb.id = "nutBtn"; nb.type = "button"; nb.dataset.p = "9"; nb.setAttribute("aria-expanded", "false"); nb.textContent = "Nutrition and Full-Day Combos";
var wb = document.getElementById("whyBtn"), tb = document.createElement("div"); tb.id = "topbtns"; wb.parentNode.insertBefore(tb, wb); tb.appendChild(wb); tb.appendChild(nb);
nb.addEventListener("click", function () { showInfo("9"); if (!document.getElementById("hp9").hidden) lede(); });
var $n = function (id) { return document.getElementById(id); };
$n("nuTargets").innerHTML = TCODES.map(function (c) { return '<label><input type="checkbox" data-t="' + c + '" checked> ' + LAB[c][0] + "</label>"; }).join("");

function readOpt() {
  var num = function (id, lo, hi, d) { var v = +$n(id).value; return isFinite(v) && v >= lo && v <= hi ? v : d; };
  opt.scope = $n("nuScope").value; opt.kcal = num("nuKcal", 1200, 4000, T.energy); opt.kg = num("nuKg", 30, 150, T.kg); opt.cap = num("nuCap", 50, 2000, 500); opt.day = num("nuDay", 1500, 8000, 4000);
  opt.st = { E: $n("nuE").checked, S: $n("nuS").checked, Q: $n("nuQ").checked }; opt.nohaz = $n("nuHaz").checked;
  opt.off = {}; $n("nuTargets").querySelectorAll("input").forEach(function (i) { if (!i.checked) opt.off[i.dataset.t] = 1; });
}
function lede() {
  readOpt(); var inplay = pool(opt).length;
  $n("nutLede").innerHTML = "<b>" + linked.length.toLocaleString() + "</b> of the " + items.length.toLocaleString() + " foods on this page have nutrition figures on record, and <b>" + counted.length.toLocaleString() + "</b> of those have an energy figure, which a food needs before it can be counted into a day. Open any of them in the foods box to see its figures. " +
    "This box takes the foods that grow where you choose and works out amounts that together reach every daily target at once, without going over the safe upper limits. With the settings below, <b>" + inplay.toLocaleString() + "</b> different foods are in play. There is no fixed number of combos, because any day that fits can be shifted by a few grams and still fit; each press of Another one draws a different day.";
}
var used = {}, last = null;
function build(again) {
  readOpt(); lede();
  var w = null;
  if (again) { w = {}; N.P.forEach(function (_, pi) { w[pi] = 1 + 3 * Math.random() + 4 * (used[pi] || 0); }); }
  else used = {};
  var r = solve(opt, w); last = r; show(r);
  if (r.foods) r.foods.forEach(function (ch) { used[ch.f.pi] = (used[ch.f.pi] || 0) + 1; });
}
function nameOf(g) {
  var it = g.its[0], more = g.its.length - 1;
  return "<b>" + esc_(it.n) + "</b>" + (it.s && it.s.toLowerCase() !== it.n.toLowerCase() ? " <i>" + esc_(it.s) + "</i>" : "") + (it.p ? ' <span class="npart">' + esc_(it.p) + "</span>" : "") +
    (more > 0 ? ' <span class="npart">(or any of ' + more + " other " + (more === 1 ? "row" : "rows") + " with the same figures)</span>" : "");
}
function show(r) {
  var o = $n("nuOut");
  if (r.none) { o.innerHTML = '<p class="nwarn">No food with an energy figure on record is in play here. Widen the place, or tick more kinds of food.</p>'; return; }
  if (r.fail) { o.innerHTML = '<p class="nwarn">The sums did not settle. Try a higher limit for food in a day.</p>'; return; }
  var h = "";
  if (r.complete) h += '<p class="nok"><b>A full day.</b> These ' + r.foods.length + " foods, in these amounts, reach every target that is ticked. " + r.weight.toLocaleString() + " g of food, " + Math.round(r.tot.kcal).toLocaleString() + " kcal.</p>";
  else h += '<p class="nwarn"><b>No full day can be made here with these settings.</b> This is the closest. It falls short on: ' + r.short.map(function (s) { return LAB[s.c][0] + " (" + Math.round(s.pct) + "%)"; }).join(", ") + ".</p>";
  h += '<table class="ntab ncombo"><thead><tr><th>Food</th><th>Grams</th><th>kcal</th><th></th></tr></thead><tbody>';
  r.foods.forEach(function (ch) {
    var it = ch.f.its[0];
    h += "<tr><td>" + nameOf(ch.f) + ' <span class="pill ' + it.st + '">' + ST[it.st][0] + "</span>" + (it.st !== "E" && it.note ? '<span class="ncond">' + esc_(it.note) + "</span>" : "") + (it.haz ? '<span class="ncond haz">Warning: ' + esc_(it.haz) + "</span>" : "") + "</td><td>" + ch.g.toLocaleString() + "</td><td>" + Math.round((ch.f.p.v.kcal || 0) * ch.g / 100) + '</td><td><button class="mapb" data-out="' + ch.f.pi + '" type="button">Leave out</button></td></tr>';
  });
  h += "</tbody></table>";
  h += '<table class="ntab"><thead><tr><th>Over the day</th><th>Amount</th><th>Target</th><th colspan="2">Reached</th></tr></thead><tbody>';
  r.cover.forEach(function (cv) {
    var mx = cv.c === "kcal" ? null : T.max[cv.c];
    h += "<tr><td>" + LAB[cv.c][0] + "</td><td>" + fmt(cv.v) + " " + LAB[cv.c][1] + "</td><td>" + fmt(cv.t) + (mx ? " (limit " + fmt(mx) + ")" : "") + "</td><td>" + Math.round(cv.pct) + "%</td><td>" + bar(cv.pct) + "</td></tr>";
  });
  ["ret", "na", "sugar", "fat", "carb"].forEach(function (c) { h += "<tr><td>" + LAB[c][0] + "</td><td>" + fmt(r.tot[c]) + " " + LAB[c][1] + "</td><td>" + (T.max[c] ? "limit " + fmt(T.max[c]) : "") + "</td><td></td><td></td></tr>"; });
  h += "</tbody></table>";
  var off = Object.keys(opt.off); if (off.length) h += '<p class="nnote">Left unticked and not counted: ' + off.map(function (c) { return LAB[c][0]; }).join(", ") + ".</p>";
  o.innerHTML = h; $n("nuBack").hidden = !Object.keys(opt.out).length;
}
$n("nuGo").addEventListener("click", function () { build(false); });
$n("nuAgain").addEventListener("click", function () { build(true); });
$n("nuBack").addEventListener("click", function () { opt.out = {}; build(false); });
$n("nuOut").addEventListener("click", function (e) { var b = e.target.closest("[data-out]"); if (!b) return; opt.out[b.dataset.out] = 1; build(false); });
sec.addEventListener("change", function (e) { if (e.target.closest(".nform")) lede(); });

$n("nuRegGo").addEventListener("click", regions);
function regions() {
  readOpt();
  var scopes = [["", "Whole world"]].concat(["AF", "AS", "EU", "NA", "LA", "OC"].map(function (r) { return ["R:" + r, REGN[r]]; }));
  var h = '<table class="ntab nreg"><thead><tr><th>Place</th><th>Green light foods alone</th><th>With situational green light foods</th></tr></thead><tbody>';
  scopes.forEach(function (s) {
    h += "<tr><td>" + s[1] + "</td>";
    [{ E: true }, { E: true, S: true }].forEach(function (st) {
      var o = Object.assign({}, opt, { scope: s[0], st: st, out: {} }), r = solve(o, null);
      h += "<td>" + (r.none ? "No foods with figures" : r.complete ? '<span class="pill E">Full day possible</span> from ' + r.n + " foods in play"
        : '<span class="pill X">Falls short</span> ' + r.n + " foods in play. Short on: " + r.short.sort(function (a, b) { return a.pct - b.pct; }).map(function (x) { return LAB[x.c][0] + " " + Math.round(x.pct) + "%"; }).join(", ")) + "</td>";
    });
    h += "</tr>";
  });
  $n("nuRegions").innerHTML = h + '</tbody></table><button class="btn mini" id="nuRegGo2" type="button">Work it out again</button>';
  $n("nuRegGo2").addEventListener("click", regions);
}
$n("nuRichGo").addEventListener("click", rich);
function rich() {
  readOpt(); var foods = pool(opt), h = '<table class="ntab nreg"><tbody>';
  ["kcal"].concat(TCODES).forEach(function (c) {
    var top = foods.filter(function (f) { return f.p.v[c] > 0; }).sort(function (a, b) { return b.p.v[c] - a.p.v[c]; }).slice(0, 5);
    h += "<tr><td>" + LAB[c][0] + "</td><td>" + (top.length ? top.map(function (f) { return esc_(f.its[0].n) + " (" + fmt(f.p.v[c]) + " " + LAB[c][1] + ")"; }).join("; ") : "No food in play has a figure above zero.") + "</td></tr>";
  });
  $n("nuRich").innerHTML = h + '</tbody></table><button class="btn mini" id="nuRichGo2" type="button">Refresh the list</button>';
  $n("nuRichGo2").addEventListener("click", rich);
}
if (typeof render === "function") render();
})();
