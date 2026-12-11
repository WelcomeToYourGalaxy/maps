/* Recipes for the eating page. Inlined by apply_nutrition.py after panel.js.
   Every dish is made from foods on the page, found by Latin name or by role, so the list
   follows the foods on the page and the place chosen. Nothing here needs editing when foods are added. */
(function () {
"use strict";
var api = window.nutApi, holder = document.getElementById("recipes-data");
if (!api || !holder) return;
var R = JSON.parse(holder.textContent), N = api.N, LAB = api.LAB, esc_ = api.esc;
var $n = function (id) { return document.getElementById(id); };
var FRUIT = "ABCDEFG", byBin = {}, byName = {};
items.forEach(function (it) {
  byName[it.n.toLowerCase()] = byName[it.n.toLowerCase()] || it;
  var b = api.binom(it.s); if (!b) return;
  if ("HIJN".indexOf(it.c) >= 0) return;                 // flowers, pollen, sap and fallen parts are not the fruit
  (byBin[b] = byBin[b] || []).push(it);
});
var ro = { st: { E: true, S: true, Q: false }, raw: false, kind: "both", first: "taste", missing: false };
function here(it, o) { return o.st[it.st] && api.inScope(it, o); }

// ---------- what part a food can play in a dish ----------
function prof(it) { return it.nu >= 0 ? N.P[it.nu].v : {}; }
function roles(it) {
  var r = {}, p = prof(it), prep = it.prep || "", nm = (it.n + " " + it.p).toLowerCase(), raw = /\braw\b/.test(prep), cooked = /\bcooked\b/.test(prep);
  if (it.c === "K") r.mush = 1;
  if (it.c === "M") r.seaweed = 1;
  if (it.c === "O" && /salt/.test(nm)) r.salt = 1;
  if (it.c === "O" && it.n === "Water") r.water = 1;
  if (it.c === "G" && /\boil\b/.test(nm)) { r.oil = 1; r.fat = 1; }
  if (it.c === "V" && /honey/.test(nm) || it.c === "G" && /syrup|molasses/.test(nm)) r.sweetener = 1;
  if ("ABCD".indexOf(it.c) >= 0 && raw) r.sweet = 1;
  if (it.c === "E" && raw) r.salad = 1;
  if (it.c === "E" && (cooked || !raw)) r.cook = 1;
  if ("ABCDF".indexOf(it.c) >= 0 && cooked) r.bake = 1;
  if ("ABCDEF".indexOf(it.c) >= 0 && p.fat >= 10) r.fat = 1;
  if (it.c === "C" || /\b(lemon|lime|tamarind|sour)\b/.test(nm)) r.sour = 1;
  return r;
}
items.forEach(function (it) { it.ro = roles(it); });
// How much of a day's targets 100 g of a food covers, averaged over the targets. Used only to rank.
function density(it) { var p = prof(it), s = 0, n = 0; api.TCODES.forEach(function (c) { var t = api.target(c); if (!t) return; n++; if (p[c]) s += Math.min(1, p[c] / t); }); return n ? s / n : 0; }

// ---------- find the food for an ingredient ----------
function find(ref, o) {
  var alts = ref.split("|"), first = null;
  for (var a = 0; a < alts.length; a++) {
    var list = alts[a][0] === "=" ? (byName[alts[a].slice(1).toLowerCase()] ? [byName[alts[a].slice(1).toLowerCase()]] : []) : (byBin[alts[a]] || []);
    for (var q = 0; q < list.length; q++) { if (!first) first = list[q]; if (here(list[q], o)) return { it: list[q], ok: true }; }
  }
  return { it: first, ok: false, label: alts[0].replace(/^=/, "") };
}
// How well a dish covers the nutrients looked for: the average share of their targets, each counted up to 100%.
function wantScore(nu) { var w = wantList(); if (!w.length) return 0; var s = 0; nu.cov.forEach(function (x) { if (want[x.c]) s += Math.min(100, x.pct); }); return s / w.length; }
function wantLine(nu) { var w = wantList(); if (!w.length) return ""; return '<span class="rwant">' + nu.cov.filter(function (x) { return want[x.c]; }).map(function (x) { return LAB[x.c][0] + " " + (x.pct > 0 ? api.pctText(x.pct) : "none"); }).join(" · ") + "</span>"; }
function nutrition(parts) {
  var tot = {}, blank = [];
  parts.forEach(function (p) { if (!p.it) return; var v = prof(p.it); if (v.kcal === undefined && "O".indexOf(p.it.c) < 0) blank.push(p.it.n); Object.keys(v).forEach(function (c) { tot[c] = (tot[c] || 0) + v[c] * p.g / 100; }); });
  var cov = api.TCODES.map(function (c) { var t = api.target(c); return { c: c, pct: t ? 100 * (tot[c] || 0) / t : 0 }; });
  var avg = cov.reduce(function (s, x) { return s + Math.min(100, x.pct); }, 0) / cov.length;
  // How many of the essential nutrients the dish holds any of at all: used to order the recipes.
  var has = cov.filter(function (x) { return x.pct > 0; }).length;
  return { tot: tot, cov: cov, avg: avg, blank: blank, has: has };
}
// Nutrients the viewer is looking for (the "Looking for" filter). Empty: no filter.
var want = {};
function wantList() { return api.TCODES.filter(function (c) { return want[c]; }); }
// Every essential nutrient in one dish: amount, daily target, share of the target.
function allTable(nu) {
  var by = {}; nu.cov.forEach(function (x) { by[x.c] = x; });
  var codes = api.TCODES.slice().sort(function (a, b) { return LAB[a][0].localeCompare(LAB[b][0]); });
  var top = 100; nu.cov.forEach(function (x) { top = Math.max(top, x.pct); });
  var h = '<details class="nsp rall"><summary>All ' + codes.length + ' essential nutrients in this dish</summary><p class="nnote">Tick <b>Look for</b> on any row this dish is low in, and the list of recipes is filtered to the dishes richest in it.</p><table class="ntab"><thead><tr><th>Nutrient</th><th>Amount</th><th>Daily target</th><th>Reached</th><th></th><th>Look for</th></tr></thead><tbody>';
  codes.forEach(function (c) {
    var x = by[c], t = api.target(c), v = nu.tot[c];
    h += "<tr><td>" + LAB[c][0] + "</td><td>" + (v > 0 ? api.fmt(v) + " " + LAB[c][1] : '<span class="nnote">no figure on record</span>') + "</td><td>" + (t ? api.fmt(t) + " " + LAB[c][1] : "") + "</td><td>" + (v > 0 && t ? api.pctText(x.pct) : "") + "</td><td>" + (v > 0 && t ? api.bar(x.pct, null, null, top) : "") + '</td><td><input type="checkbox" class="rcw" data-c="' + c + '"' + (want[c] ? " checked" : "") + ' aria-label="Look for dishes rich in ' + LAB[c][0] + '"></td></tr>';
  });
  return h + "</tbody></table></details>";
}
function card(d) {
  var nu = nutrition(d.parts), top = nu.cov.filter(function (x) { return x.pct >= 20; }).sort(function (a, b) { return b.pct - a.pct; }).slice(0, 8);
  var h = '<details class="rcard"' + (d.open ? " open" : "") + '><summary class="rhead"><b>' + esc_(d.n) + '</b><span class="pill ' + (d.k === "raw" ? "E" : "S") + '">' + (d.k === "raw" ? "Raw" : "Cooked") + "</span>" +
    (d.known ? "" : '<span class="pill Q">Untested mix</span>') + (d.miss.length ? '<span class="pill X">Missing here: ' + esc_(d.miss.join(", ")) + "</span>" : "") + '<span class="rsum">' + d.parts.length + (d.parts.length === 1 ? " food, " : " foods, ") + Math.round(nu.tot.kcal || 0).toLocaleString() + " kcal, " + nu.has + " of " + nu.cov.length + " nutrients</span>" + wantLine(nu) + "</summary>";
  h += '<ul class="rlist">' + d.parts.map(function (p) {
    if (!p.it) return "<li>" + esc_(p.label) + ", " + api.weight(p.g) + " <i>(not on this page)</i></li>";
    return "<li>" + esc_(p.it.n) + (p.it.p && p.it.p.toLowerCase() !== p.it.n.toLowerCase() ? ' <span class="npart">' + esc_(p.it.p) + "</span>" : "") + ", " + api.weight(p.g) + (p.opt ? " (can be left out)" : "") +
      ' <span class="pill ' + p.it.st + '">' + ST[p.it.st][0] + "</span>" + (p.it.st !== "E" && p.it.note ? '<span class="ncond">' + esc_(p.it.note) + "</span>" : "") + (p.it.haz ? '<span class="ncond haz">Warning: ' + esc_(p.it.haz) + "</span>" : "") + "</li>";
  }).join("") + "</ul>";
  // Cooking kills seeds. In a cooked dish every live seed has to come out first; say so, and say when that is hard.
  if (d.k === "cooked") {
    var seedy = d.parts.filter(function (p) { return p.it && p.it.sd === "SM" && p.it.dg !== "Z"; });
    var hard = seedy.filter(function (p) { return HARDSEED.test(p.it.n); }), easy = seedy.filter(function (p) { return !HARDSEED.test(p.it.n); });
    var nm = function (a) { var w = a.map(function (p) { return esc_(p.it.n.toLowerCase()); }); return w.length > 1 ? w.slice(0, -1).join(", ") + " and " + w[w.length - 1] : w[0]; };
    if (hard.length) h += '<p class="rcond"><b>Only if every seed is taken out first.</b> Cooking kills the seeds of ' + nm(hard) + ", and they sit spread through the flesh, so taking them all out is hard. If they cannot all come out, " +
      (hard.some(function (p) { return p.g >= Math.max.apply(null, d.parts.map(function (q) { return q.g; })); }) ? "do not make this dish." : "leave " + nm(hard) + " out of the dish.") + "</p>";
    if (easy.length) h += '<p class="nnote">Take the seeds out of ' + nm(easy) + " before cooking: cooking kills them.</p>";
  }
  h += '<ol class="rsteps">' + d.s.map(function (s) { return "<li>" + esc_(s) + "</li>"; }).join("") + "</ol>";
  h += '<p class="nnote"><b>' + Math.round(nu.tot.kcal || 0).toLocaleString() + " kcal.</b> It holds some of " + nu.has + " of the " + nu.cov.length + " essential nutrients" + (nu.has < nu.cov.length ? " (none on record for: " + nu.cov.filter(function (x) { return !(x.pct > 0); }).map(function (x) { return LAB[x.c][0]; }).join(", ") + ")" : "") + ". Across all daily targets it covers " + Math.round(nu.avg) + "% on average." +
    (top.length ? " Most covered: " + top.map(function (x) { return LAB[x.c][0] + " " + Math.round(x.pct) + "%"; }).join(", ") + "." : "") +
    (nu.blank.length ? " No figures on record for: " + esc_(nu.blank.join(", ")) + ", so the real totals are higher." : "") +
    (d.k === "cooked" ? " Cooking kills the microbes on the food, which raises its microbe cost." : "") + "</p>" + allTable(nu) + "</details>";
  d.avg = nu.avg; d.has = nu.has; d.score = wantScore(nu); d.html = h; return d;
}

// Fruits whose small seeds are spread through the flesh rather than held in a core or cavity.
var HARDSEED = /eggplant|aubergine|okra|luffa|tamarillo|kiwi|guava|\bfig\b|strawberr|gooseberr|passion|prickly pear|dragon fruit|pitaya|raspberr|blackberr|blueberr|cranberr|currant|tomatillo|pomegranate/i;
// ---------- known dishes ----------
function known(o) {
  return R.dishes.map(function (d) {
    var parts = [], miss = [];
    d.i.forEach(function (x) { var f = find(x[0], o); if (!f.ok && x[2]) return; if (!f.ok) miss.push(f.it ? f.it.n : f.label); parts.push({ it: f.it, g: x[1], opt: !!x[2], label: f.label }); });
    return { n: d.n, k: d.k, s: d.s, t: d.t, parts: parts, miss: miss, known: true };
  });
}
// ---------- untested mixes: fill each template's roles from the foods found here ----------
function mixes(o, count) {
  var pool = items.filter(function (it) { return here(it, o) && !(ro.nohaz && it.haz); }), by = {};
  pool.forEach(function (it) { Object.keys(it.ro).forEach(function (r) { (by[r] = by[r] || []).push(it); }); });
  if (ro.first === "nutrients") Object.keys(by).forEach(function (r) { by[r].sort(function (a, b) { return density(b) - density(a); }); });
  var out = [];
  for (var c = 0; c < count; c++) R.templates.forEach(function (t) {
    if (ro.raw && t.k !== "raw") return;
    var usedIt = {}, parts = [], ok = true;
    t.r.forEach(function (x) {
      var list = (by[x[0]] || []).filter(function (it) { return !usedIt[it.i]; }); if (!list.length) { if ("sour salt oil water sweetener fat".indexOf(x[0]) < 0) ok = false; return; }
      // Nutrients first: draw from the richest fifth. Otherwise draw from all of them.
      var span = ro.first === "nutrients" ? Math.max(1, Math.ceil(list.length / 5)) : list.length, it = list[Math.floor(Math.random() * span)];
      usedIt[it.i] = 1; parts.push({ it: it, g: x[1] });
    });
    if (ok && parts.length >= 2) out.push({ n: t.n, k: t.k, s: t.s, parts: parts, miss: [], known: false });
  });
  return out;
}
// ---------- a full combo turned into dishes ----------
function dishes(r) {
  if (!r || !r.foods || !r.foods.length) return "";
  // Each food goes to the first dish whose test it meets. Oil, salt and honey are shared out afterwards.
  var starch = function (it) { var p = prof(it); return /plantain|breadfruit/i.test(it.n) || (p.carb >= 20 && (p.sugar || 0) < p.carb / 2 && "ABCDEF".indexOf(it.c) >= 0); };
  var groups = [
    ["Cooked animal foods", "cooked", ["Use only what the rows for these foods allow, and heed their warnings.", "Cook everything right through, in water or in any oil from the list.", "Salt to taste."], function (it) { return it.c === "R" || (it.c === "V" && /egg/i.test(it.n)); }],
    ["Pan-cooked mushrooms", "cooked", ["Cut the mushrooms into even pieces. Soak any dried ones in water first.", "Cook them over a high heat until browned, in oil if the list has any.", "Salt them."], function (it) { return it.c === "K"; }],
    ["Roast or boiled starchy fruit", "cooked", ["Peel, and take out any core or seeds.", "Roast, boil or fry until soft.", "Salt to taste."], starch],
    ["Stew", "cooked", ["Take the seeds out and cut everything up.", "Simmer in a little water until tender."], function (it) { return it.c === "E" && !it.ro.salad; }],
    ["Raw salad", "raw", ["Take the seeds out and slice or cube everything.", "Dress with any sour juice, oil and salt from the list."], function (it) { return (it.c === "E" && it.ro.salad) || it.c === "M" || (it.ro.fat && "ABCDEF".indexOf(it.c) >= 0); }],
    ["Fruit bowl", "raw", ["Take out every stone, pip and seed.", "Cut the fruit up and mix it."], function (it) { return "ABCDF".indexOf(it.c) >= 0; }],
    ["To drink", "raw", ["Drink these as they are."], function (it) { return /milk|juice|nectar|\bdrink\b/i.test(it.n + " " + it.p); }],
    ["On the side", "raw", ["Eat these as they are, or stir them into any dish above."], function (it) { return true; }]];
  var buckets = groups.map(function () { return []; }), extras = [];
  r.foods.forEach(function (ch) { var it = ch.f.its[0], pt = { it: it, g: ch.g };
    if (it.ro.oil || it.ro.salt || it.ro.sweetener) { extras.push(pt); return; }
    for (var g = 0; g < groups.length; g++) if (groups[g][3](it)) { buckets[g].push(pt); break; } });
  // A big fruit bowl is split in two so it reads as two meals.
  var fb = 5; if (buckets[fb].length > 4) { var half = Math.ceil(buckets[fb].length / 2); groups.splice(fb + 1, 0, ["Second fruit bowl", "raw", groups[fb][2], null]); buckets.splice(fb + 1, 0, buckets[fb].splice(half)); }
  // Oil and salt go to the first cooked dish or the salad; honey goes to the fruit bowl.
  extras.forEach(function (pt) { var want = pt.it.ro.sweetener ? [5, 6, 4] : [1, 0, 2, 3, 4], put = false;
    for (var w = 0; w < want.length && !put; w++) if (buckets[want[w]] && buckets[want[w]].length) { buckets[want[w]].push(pt); put = true; }
    if (!put) buckets[buckets.length - 1].push(pt); });
  var h = '<p class="nnote">The foods and amounts of the combo above, sorted into dishes for one day.</p>';
  groups.forEach(function (g, i) { if (buckets[i].length) h += card({ n: g[0], k: g[1], s: g[2], parts: buckets[i], miss: [], known: true, open: true }).html; });
  return h;
}

// ---------- the panel: every recipe on the page ----------
var ROLE = { sweet: "a raw sweet fruit", sour: "a sour fruit such as lemon, lime or tamarind", salad: "a fruit eaten raw as a vegetable, such as tomato or cucumber",
  fat: "a rich fruit such as avocado or olive", salt: "salt", water: "water", oil: "a fruit oil", mush: "a mushroom", cook: "a fruit eaten cooked as a vegetable, such as squash or eggplant",
  bake: "a fruit for baking", sweetener: "honey or a syrup", seaweed: "a seaweed" };
function ruleCard(t) {
  var h = '<details class="rcard"><summary class="rhead"><b>' + esc_(t.n) + '</b><span class="pill ' + (t.k === "raw" ? "E" : "S") + '">' + (t.k === "raw" ? "Raw" : "Cooked") + '</span><span class="pill Q">Mix by rule</span><span class="rsum">' + t.r.length + " parts</span></summary>";
  h += '<ul class="rlist">' + t.r.map(function (x) { return "<li>" + ROLE[x[0]] + ", " + api.weight(x[1]) + "</li>"; }).join("") + "</ul>";
  return h + '<ol class="rsteps">' + t.s.map(function (s) { return "<li>" + esc_(s) + "</li>"; }).join("") + '</ol><p class="nnote">Any food on this page that fits each line can fill it. Nobody has vouched for how a given mix tastes.</p></details>';
}
var sec = document.createElement("section"); sec.className = "hpanel"; sec.id = "hp11"; sec.hidden = true;
sec.innerHTML = '<h2>Recipes</h2><div class="inner nutp"><div class="nform"><label>Where<select id="rcScope"></select></label>' +
  '<label>Or mark the place on the map<button class="btn mini" id="rcPick" type="button">Pick squares on the map</button></label>' +
  '<details class="ntg" id="rcWantBox"><summary id="rcWantSum">Looking for: any nutrient (tick one or more to filter)</summary><p class="nnote">Tick the nutrients you most want. Only dishes that hold some of them are shown, richest first, and each dish shows its share of each one. <button class="btn mini" id="rcWantClear" type="button">Clear</button></p><div id="rcWant"></div></details>' +
  '<label>Order<select id="rcOrder"><option value="t">By type, most nutrients first within each</option><option value="n">Most nutrients first, all types together</option></select></label>' +
  '<div class="nchk" id="rcOnlyWrap" hidden><label><input type="checkbox" id="rcOnly" checked> Only show the dishes that can be made from what is found there</label></div></div><div id="rcOut"></div></div>';
$n("info").appendChild(sec);
var b = document.createElement("button"); b.className = "hbtn"; b.id = "recBtn"; b.type = "button"; b.dataset.p = "11"; b.setAttribute("aria-expanded", "false"); b.textContent = "Recipes";
$n("topbtns").appendChild(b);
var built = false;
$n("rcScope").innerHTML = '<option value="">Everywhere: every recipe</option>' + $n("nuScope").innerHTML.replace(/<option value="\?"[^>]*>[^<]*<\/option>/, "").replace(/<option value="S"[^>]*>[^<]*<\/option>/, '<option value="S">Squares picked on the map</option>');
$n("rcScope").value = "";
$n("rcScope").addEventListener("change", function () { if (this.value === "S" && !api.cellCount()) { api.startPick("recipes"); return; } all(); });
$n("rcPick").addEventListener("click", function () { api.startPick("recipes"); });
$n("rcOnly").addEventListener("change", function () { all(); });
$n("rcOrder").addEventListener("change", function () { all(); });
$n("rcWant").innerHTML = api.TCODES.slice().sort(function (a, b) { return LAB[a][0].localeCompare(LAB[b][0]); }).map(function (c) { return '<label><input type="checkbox" data-c="' + c + '"> ' + LAB[c][0] + "</label>"; }).join("");
function setWant(c, on) {
  if (on) want[c] = 1; else delete want[c];
  $n("rcWant").querySelectorAll("input").forEach(function (i) { i.checked = !!want[i.dataset.c]; });
  var w = wantList(); $n("rcWantSum").textContent = w.length ? "Looking for: " + w.map(function (c) { return LAB[c][0]; }).join(", ") : "Looking for: any nutrient (tick one or more to filter)";
  // Keep open whatever recipes were open.
  var open = {}; $n("rcOut").querySelectorAll("details.rcard[open]").forEach(function (d) { open[d.querySelector("summary b").textContent] = 1; });
  all();
  $n("rcOut").querySelectorAll("details.rcard").forEach(function (d) { if (open[d.querySelector("summary b").textContent]) d.open = true; });
}
$n("rcWant").addEventListener("change", function (e) { if (e.target.dataset.c) setWant(e.target.dataset.c, e.target.checked); });
$n("rcWantClear").addEventListener("click", function () { want = {}; setWant("", false); });
$n("rcOut").addEventListener("change", function (e) { if (e.target.classList.contains("rcw")) setWant(e.target.dataset.c, e.target.checked); });
api.pickedBar && $n("rcScope").addEventListener("change", function () { setTimeout(api.pickedBar, 0); });
function all() {
  var where = $n("rcScope").value, o = Object.assign({}, api.opt, { scope: where, wild: true, st: { E: true, S: true, Q: true } });
  var ks = known(o).map(card), types = R.types || [], can = ks.filter(function (d) { return !d.miss.length; });
  $n("rcOnlyWrap").hidden = !where;
  var placeLine = where ? "<p><b>" + can.length + " of the " + ks.length + " known dishes</b> can be made from what is found in the place chosen, counting only plants that live there without humans needed." + ($n("rcOnly").checked ? " Only those are shown below; untick the box above to see the rest, each marked with what is missing." : " The others are marked with what is missing there.") + "</p>" : "";
  if (where && $n("rcOnly").checked) ks = can;
  var looking = wantList().length;
  if (looking) ks = ks.filter(function (d) { return d.score > 0; });
  var h = "<p>Every recipe on this page: " + R.dishes.length + " known dishes and " + R.templates.length + " mixes built by rule" + ($n("rcOrder").value === "n" || looking ? "." : ", sorted by type.") + " Known dishes are ones people already make, with anything outside the rules left out. Click a recipe\'s name to open it: it lists its foods, the verdict of each food, the steps, and what the dish covers of a day\'s needs.</p>" +
    "<p>Raw dishes follow each fruit\'s own verdict: small seeds that are normally swallowed may stay in where that fruit\'s verdict allows it, and every other seed, stone and pip comes out. Cooking kills seeds, so in a cooked dish every live seed comes out first, and each cooked dish says where that is hard to do. No dish uses onion, garlic, leaves, grains, nuts or spice seeds, because taking them cuts or ends a plant. No dish is fermented.</p>" +
    "<p>After a combo is built, a “Sort this combo into dishes” button appears under it.</p>" +
    "<p>Each recipe’s bar shows how many of the " + api.TCODES.length + " essential nutrients it holds any of, going by the figures on record. Dishes that hold all of them come first, then the rest in falling order. Mixes by rule have no fixed foods, so they have no figures and come last.</p>" + placeLine;
  var by = {}; types.forEach(function (t) { by[t] = []; });
  var rank = function (a, c) { return ((a.rule ? 1 : 0) - (c.rule ? 1 : 0)) || (looking ? (c.score || 0) - (a.score || 0) : 0) || ((c.has || 0) - (a.has || 0)) || ((c.avg || 0) - (a.avg || 0)) || a.n.localeCompare(c.n); };
  if (looking) h += "<p><b>Looking for " + wantList().map(function (c) { return LAB[c][0]; }).join(", ") + ":</b> " + ks.length + (ks.length === 1 ? " dish holds" : " dishes hold") + " some. They are listed all together, richest first, while this filter is on. Mixes by rule have no fixed foods, so they are left out while this filter is on.</p>";
  if ($n("rcOrder").value === "n" || looking) {
    var flat = ks.map(function (d) { return { n: d.n, has: d.has, avg: d.avg, score: d.score, html: d.html }; }).sort(rank);
    h += '<p class="rjump"><button class="btn mini" id="rcAll" type="button" data-tip="All recipes|Opens or closes every recipe at once. Click a recipe\'s name to open or close just that one.">Open all recipes</button></p>' +
      "<h3>Known dishes, " + (looking ? "richest in what you are looking for first" : "most nutrients first") + "</h3>" + flat.map(function (d) { return d.html; }).join("") +
      (looking ? "" : "<h3>Mixes by rule</h3>" + R.templates.map(ruleCard).join(""));
    $n("rcOut").innerHTML = h; built = true; return;
  }
  ks.forEach(function (d) { (by[d.t] = by[d.t] || []).push({ n: d.n, raw: d.k === "raw", has: d.has, avg: d.avg, score: d.score, html: d.html }); });
  if (!looking) R.templates.forEach(function (t) { (by[t.t] = by[t.t] || []).push({ n: t.n, raw: t.k === "raw", html: ruleCard(t), rule: true }); });
  var order = types.concat(Object.keys(by).filter(function (t) { return types.indexOf(t) < 0; }));
  h += '<p class="rjump"><button class="btn mini" id="rcAll" type="button" data-tip="All recipes|Opens or closes every recipe at once. Click a recipe\'s name to open or close just that one.">Open all recipes</button> Jump to: ' + order.filter(function (t) { return by[t].length; }).map(function (t, i) { return '<a href="#rcT' + i + '">' + esc_(t) + " (" + by[t].length + ")</a>"; }).join(" · ") + "</p>";
  order.filter(function (t) { return by[t].length; }).forEach(function (t, i) {
    by[t].sort(rank);
    h += '<h3 id="rcT' + i + '">' + esc_(t) + "</h3>" + by[t].map(function (d) { return d.html; }).join("");
  });
  $n("rcOut").innerHTML = h; built = true;
}
$n("rcOut").addEventListener("click", function (e) {
  if (e.target.id === "rcAll") { var op = e.target.textContent.indexOf("Open") === 0; $n("rcOut").querySelectorAll("details.rcard").forEach(function (d) { d.open = op; }); e.target.textContent = op ? "Close all recipes" : "Open all recipes"; return; }
  var a = e.target.closest(".rjump a"); if (!a) return; e.preventDefault(); var t = $n(a.getAttribute("href").slice(1)); if (t) t.scrollIntoView({ block: "start" }); });
b.addEventListener("click", function () { if (!built) all(); showInfo("11"); });
function place(v) { $n("rcScope").value = v; var so = $n("rcScope").querySelector('option[value="S"]'); if (so) so.textContent = "Squares picked on the map (" + api.cellCount() + ")"; all(); }
window.recApi = { place: place, known: known, mixes: mixes, card: card, ro: ro, dishes: dishes };
if (window.nutTips) window.nutTips();
})();
