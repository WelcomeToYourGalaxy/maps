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
function scopeOpt() { return Object.assign({}, api.opt, { scope: $n("rcScope").value, wild: !$n("rcKept").checked, st: ro.st }); }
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
function nutrition(parts) {
  var tot = {}, blank = [];
  parts.forEach(function (p) { if (!p.it) return; var v = prof(p.it); if (v.kcal === undefined && "O".indexOf(p.it.c) < 0) blank.push(p.it.n); Object.keys(v).forEach(function (c) { tot[c] = (tot[c] || 0) + v[c] * p.g / 100; }); });
  var cov = api.TCODES.map(function (c) { var t = api.target(c); return { c: c, pct: t ? 100 * (tot[c] || 0) / t : 0 }; });
  var avg = cov.reduce(function (s, x) { return s + Math.min(100, x.pct); }, 0) / cov.length;
  return { tot: tot, cov: cov, avg: avg, blank: blank };
}
function card(d) {
  var nu = nutrition(d.parts), top = nu.cov.filter(function (x) { return x.pct >= 20; }).sort(function (a, b) { return b.pct - a.pct; }).slice(0, 8);
  var h = '<div class="rcard"><div class="rhead"><b>' + esc_(d.n) + '</b><span class="pill ' + (d.k === "raw" ? "E" : "S") + '">' + (d.k === "raw" ? "Raw" : "Cooked") + "</span>" +
    (d.known ? "" : '<span class="pill Q">Untested mix</span>') + (d.miss.length ? '<span class="pill X">Missing here: ' + esc_(d.miss.join(", ")) + "</span>" : "") + "</div>";
  h += '<ul class="rlist">' + d.parts.map(function (p) {
    if (!p.it) return "<li>" + esc_(p.label) + ", " + api.weight(p.g) + " <i>(not on this page)</i></li>";
    return "<li>" + esc_(p.it.n) + (p.it.p && p.it.p.toLowerCase() !== p.it.n.toLowerCase() ? ' <span class="npart">' + esc_(p.it.p) + "</span>" : "") + ", " + api.weight(p.g) + (p.opt ? " (can be left out)" : "") +
      ' <span class="pill ' + p.it.st + '">' + ST[p.it.st][0] + "</span>" + (p.it.st !== "E" && p.it.note ? '<span class="ncond">' + esc_(p.it.note) + "</span>" : "") + (p.it.haz ? '<span class="ncond haz">Warning: ' + esc_(p.it.haz) + "</span>" : "") + "</li>";
  }).join("") + "</ul>";
  h += '<ol class="rsteps">' + d.s.map(function (s) { return "<li>" + esc_(s) + "</li>"; }).join("") + "</ol>";
  h += '<p class="nnote"><b>' + Math.round(nu.tot.kcal || 0).toLocaleString() + " kcal.</b> Across all daily targets it covers " + Math.round(nu.avg) + "% on average." +
    (top.length ? " Most covered: " + top.map(function (x) { return LAB[x.c][0] + " " + Math.round(x.pct) + "%"; }).join(", ") + "." : "") +
    (nu.blank.length ? " No figures on record for: " + esc_(nu.blank.join(", ")) + ", so the real totals are higher." : "") +
    (d.k === "cooked" ? " Cooking kills the microbes on the food, which raises its microbe cost. Frying, roasting and grilling at high heat also form compounds, in browned starchy foods and in charred meat, that cause cancer in animal tests; studies of what people eat have not settled how much risk they add. Boiling and steaming do not form them." : "") + "</p></div>";
  d.avg = nu.avg; d.html = h; return d;
}

// ---------- known dishes ----------
function known(o) {
  return R.dishes.map(function (d) {
    var parts = [], miss = [];
    d.i.forEach(function (x) { var f = find(x[0], o); if (!f.ok && x[2]) return; if (!f.ok) miss.push(f.it ? f.it.n : f.label); parts.push({ it: f.it, g: x[1], opt: !!x[2], label: f.label }); });
    return { n: d.n, k: d.k, s: d.s, parts: parts, miss: miss, known: true };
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
function fromCombo(o) {
  var r = api.solve(Object.assign({}, o, { out: {} }), null); if (!r.foods || !r.foods.length) return { html: '<p class="nwarn">No combo could be built here. Open Nutrition and Full-Day Combos to see why.</p>' };
  // Each food goes to the first dish whose test it meets. Oil, salt and honey are shared out afterwards.
  var starch = function (it) { var p = prof(it); return /plantain|breadfruit/i.test(it.n) || (p.carb >= 20 && (p.sugar || 0) < p.carb / 2 && "ABCDEF".indexOf(it.c) >= 0); };
  var groups = [
    ["Cooked animal foods", "cooked", ["Use only what the rows for these foods allow, and heed their warnings.", "Cook everything right through, in water or in any oil from the list.", "Salt to taste."], function (it) { return it.c === "R" || (it.c === "V" && /egg/i.test(it.n)); }],
    ["Pan-cooked mushrooms", "cooked", ["Cut the mushrooms into even pieces. Soak any dried ones in water first.", "Cook them over a high heat until browned, in oil if the list has any.", "Salt them."], function (it) { return it.c === "K"; }],
    ["Roast or boiled starchy fruit", "cooked", ["Peel, and take out any core or seeds.", "Roast, boil or fry until soft.", "Salt to taste."], starch],
    ["Stew", "cooked", ["Take the seeds out and cut everything up.", "Simmer in a little water until tender."], function (it) { return it.c === "E" && !it.ro.salad; }],
    ["Raw salad", "raw", ["Take the seeds out and slice or cube everything.", "Dress with any sour juice, oil and salt from the list."], function (it) { return (it.c === "E" && it.ro.salad) || it.c === "M" || (it.ro.fat && "ABCDEF".indexOf(it.c) >= 0); }],
    ["Fruit bowl", "raw", ["Take out every stone, pip and seed.", "Cut the fruit up and mix it."], function (it) { return "ABCDF".indexOf(it.c) >= 0; }],
    ["On the side", "raw", ["Eat these as they are, or stir them into any dish above."], function (it) { return true; }]];
  var buckets = groups.map(function () { return []; }), extras = [];
  r.foods.forEach(function (ch) { var it = ch.f.its[0], pt = { it: it, g: ch.g };
    if (it.ro.oil || it.ro.salt || it.ro.sweetener) { extras.push(pt); return; }
    for (var g = 0; g < groups.length; g++) if (groups[g][3](it)) { buckets[g].push(pt); break; } });
  // A big fruit bowl is split in two so it reads as two meals.
  var fb = 5; if (buckets[fb].length > 4) { var half = Math.ceil(buckets[fb].length / 2); groups.splice(fb + 1, 0, ["Second fruit bowl", "raw", groups[fb][2], null]); buckets.splice(fb + 1, 0, buckets[fb].splice(half)); }
  // Oil and salt go to the first cooked dish or the salad; honey goes to the fruit bowl.
  extras.forEach(function (pt) { var want = pt.it.ro.sweetener ? [5, 6, 4] : [1, 0, 2, 3, 4, 5], put = false;
    for (var w = 0; w < want.length && !put; w++) if (buckets[want[w]] && buckets[want[w]].length) { buckets[want[w]].push(pt); put = true; }
    if (!put) buckets[buckets.length - 1].push(pt); });
  var h = (r.complete ? '<p class="nok"><b>These dishes together cover every daily target.</b> ' : '<p class="nwarn"><b>These dishes come from the closest combo, which falls short on:</b> ' + r.short.map(function (s) { return LAB[s.c][0] + " " + Math.round(s.pct) + "%"; }).join(", ") + ". ") + "The amounts come from the calculator and are for one day.</p>";
  groups.forEach(function (g, i) { if (buckets[i].length) h += card({ n: g[0], k: g[1], s: g[2], parts: buckets[i], miss: [], known: true }).html; });
  return { html: h };
}

// ---------- the panel ----------
var sec = document.createElement("section"); sec.className = "hpanel"; sec.id = "hp11"; sec.hidden = true;
sec.innerHTML = '<h2>Recipes</h2><div class="inner nutp"><p>Dishes made only from foods on this page. <b>Known dishes</b> are ones people already make, with anything outside the rules left out. <b>Untested mixes</b> are put together by rule from whatever is found where you are: nobody has vouched for how they taste. Every dish shows what it covers of a day\'s needs.</p>' +
  '<div class="nform"><label>Where<select id="rcScope"></select></label>' +
  '<label>Show<select id="rcKind"><option value="both">Known dishes and untested mixes</option><option value="known">Known dishes only</option><option value="mix">Untested mixes only</option></select></label>' +
  '<label>Put first<select id="rcFirst"><option value="taste">Taste: known dishes first, mixes drawn at random</option><option value="nutrients">Nutrients: the dishes that cover most, mixes drawn from the richest foods</option></select></label>' +
  '<div class="nchk"><span>Use foods marked</span><label><input type="checkbox" id="rcE" checked> Green light</label><label><input type="checkbox" id="rcS" checked> Situational green light</label><label><input type="checkbox" id="rcQ"> Your call</label></div>' +
  '<div class="nchk"><label><input type="checkbox" id="rcRaw"> Raw dishes only</label><label><input type="checkbox" id="rcKept"> A plant kept: also count plants that are there only because people plant and tend them</label><label><input type="checkbox" id="rcMiss"> Also show known dishes with an ingredient missing here</label><label><input type="checkbox" id="rcHaz"> Leave out foods with a safety warning</label></div>' +
  '<div class="nbtns"><button class="btn" id="rcGo" type="button">Show recipes</button><button class="btn" id="rcMore" type="button">More untested mixes</button><button class="btn" id="rcCombo" type="button">Turn a full combo into dishes</button></div></div><div id="rcOut"></div>' +
  '<p class="nnote">Seeds, stones and pips come out of every dish, as the rules of this page require. No dish uses onion, garlic, leaves, grains, nuts or spice seeds, because taking them cuts or ends a plant. No dish is fermented.</p></div>';
$n("info").appendChild(sec);
var b = document.createElement("button"); b.className = "hbtn"; b.id = "recBtn"; b.type = "button"; b.dataset.p = "11"; b.setAttribute("aria-expanded", "false"); b.textContent = "Recipes";
$n("topbtns").appendChild(b);
$n("rcScope").innerHTML = $n("nuScope").innerHTML.replace(/<option value="S">[^<]*<\/option>/, '<option value="S">Squares picked on the map</option>');
b.addEventListener("click", function () { $n("rcScope").value = $n("nuScope").value; showInfo("11"); });
function read() { ro.st = { E: $n("rcE").checked, S: $n("rcS").checked, Q: $n("rcQ").checked }; ro.raw = $n("rcRaw").checked; ro.kind = $n("rcKind").value; ro.first = $n("rcFirst").value; ro.missing = $n("rcMiss").checked; ro.nohaz = $n("rcHaz").checked; }
function go(moreOnly) {
  read(); var o = scopeOpt(), out = $n("rcOut");
  if (o.scope === "?") { out.innerHTML = '<p class="nwarn">Choose a place in the Where list first.</p>'; return; }
  var h = "";
  if (ro.kind !== "mix" && !moreOnly) {
    var ks = known(o).filter(function (d) { return (!ro.raw || d.k === "raw") && (ro.missing || !d.miss.length) && !(ro.nohaz && d.parts.some(function (p) { return p.it && p.it.haz; })); }).map(card);
    var can = ks.filter(function (d) { return !d.miss.length; });
    if (ro.first === "nutrients") ks.sort(function (a, c) { return (a.miss.length - c.miss.length) || (c.avg - a.avg); }); else ks.sort(function (a, c) { return a.miss.length - c.miss.length; });
    h += "<h3>Known dishes</h3><p>" + can.length + " of the " + R.dishes.length + " known dishes can be made from what is found here.</p>" + ks.map(function (d) { return d.html; }).join("");
  }
  if (ro.kind !== "known") {
    var ms = mixes(o, 2).map(card); if (ro.first === "nutrients") ms.sort(function (a, c) { return c.avg - a.avg; });
    h += "<h3>Untested mixes</h3>" + (ms.length ? ms.map(function (d) { return d.html; }).join("") : '<p class="nnote">Too few foods are found here to fill any mix.</p>');
  }
  if (moreOnly) out.insertAdjacentHTML("beforeend", h); else out.innerHTML = h;
}
$n("rcGo").addEventListener("click", function () { go(false); });
$n("rcMore").addEventListener("click", function () { $n("rcKind").value === "known" ? go(false) : go(true); });
$n("rcCombo").addEventListener("click", function () { read(); var o = scopeOpt(); if (o.scope === "?") { $n("rcOut").innerHTML = '<p class="nwarn">Choose a place in the Where list first.</p>'; return; } $n("rcOut").innerHTML = fromCombo(o).html; });
window.recApi = { known: known, mixes: mixes, card: card, ro: ro };
if (window.nutTips) window.nutTips();
})();
