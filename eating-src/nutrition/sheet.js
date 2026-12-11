/* Spreadsheet view of every food on the page with every nutrition figure on record.
   Inlined by apply_nutrition.py. Reads the same data the calculator uses, so it follows new foods. */
(function () {
"use strict";
var api = window.nutApi; if (!api || typeof items === "undefined") return;
var N = api.N, LAB = api.LAB, D = api.D, esc = api.esc, fmt = api.fmt;
var $ = function (id) { return document.getElementById(id); };
var RH = 27, state = { col: 0, dir: 1, q: "", only: false, animals: false }, rows = [], view = [];

var css = "#sheet{position:fixed;inset:0;z-index:3000;background:var(--bg);color:var(--ink);display:flex;flex-direction:column;font-size:13px}" +
  "#sheet[hidden]{display:none}#shBar{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;padding:10px 14px;border-bottom:1px solid var(--line);background:var(--panel)}" +
  "#shBar h2{font-size:17px;margin:0 8px 0 0;font-weight:500}#shBar input[type=search]{font:inherit;padding:5px 8px;border:1px solid var(--line);border-radius:5px;background:var(--bg);color:var(--ink);width:210px}" +
  "#shBar label{display:flex;gap:5px;align-items:center;cursor:pointer}#shBar .sp{flex:1}#shCount{color:var(--muted)}" +
  "#shNote{padding:6px 14px;color:var(--muted);border-bottom:1px solid var(--line);line-height:1.45}" +
  "#shWrap{flex:1;overflow:auto;position:relative}#shT{border-collapse:separate;border-spacing:0;table-layout:fixed}" +
  "#shT th,#shT td{height:" + RH + "px;box-sizing:border-box;padding:0 8px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;border-bottom:1px solid var(--line);border-right:1px solid var(--line)}" +
  "#shT thead th{position:sticky;top:0;z-index:3;background:var(--panel);cursor:pointer;text-align:left;font-weight:500;height:44px;white-space:normal;line-height:1.2;user-select:none}" +
  "#shT thead th small{display:block;color:var(--muted);font-weight:400}#shT th.on{color:var(--accent)}" +
  "#shT td.n{text-align:right;font-variant-numeric:tabular-nums}#shT td:first-child,#shT thead th:first-child{position:sticky;left:0;background:var(--panel);z-index:2}#shT thead th:first-child{z-index:4}" +
  "#shT tr.an td{color:var(--muted)}#shT tr.an td:first-child{padding-left:20px}#shT tr.sp td{padding:0;border:0}";
var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

var TEXT = [["Food", 230], ["Latin name", 170], ["Kind of food", 170], ["Verdict", 130], ["Part eaten", 150], ["What the figures are for", 300]];
var cols = TEXT.map(function (t) { return { label: t[0], w: t[1] }; }).concat(N.codes.map(function (c) { return { label: LAB[c][0], unit: LAB[c][1], code: c, w: 96 }; }));

function build() {
  rows = items.map(function (it) {
    var p = it.nu >= 0 ? N.P[it.nu] : null, has = p && Object.keys(p.v).length;
    var d = !p ? "" : (p.b === "dry" ? "per 100 g dried: " : "") + (p.d || "") + (has ? "" : " (ranges only, weight basis not stated; nothing to show in the columns)");
    return { t: [it.n, it.s || "", (typeof CATS !== "undefined" && CATS[it.c] ? CATS[it.c][0] : it.c), (typeof ST !== "undefined" && ST[it.st] ? ST[it.st][0] : it.st), it.p || "", d], v: p ? p.v : {}, has: !!has };
  });
  if (state.animals) D.A.forEach(function (a) {
    rows.push({ t: [D.rows[a[0]] + ": " + a[1], a[2], "Animal measured: " + D.subs[a[4]], a[5] ? "" : "Not counted", D.rows[a[0]], a[6] || "raw sample, per 100 g"], v: a[7], has: true, an: 1 });
  });
}
function apply() {
  var q = state.q.toLowerCase(), c = state.col, code = cols[c].code;
  view = rows.filter(function (r) { return (!state.only || r.has) && (!q || (r.t[0] + " " + r.t[1] + " " + r.t[2]).toLowerCase().indexOf(q) >= 0); });
  view.sort(function (a, b) {
    var x = code ? a.v[code] : a.t[c], y = code ? b.v[code] : b.t[c];
    var bx = x === undefined || x === "", by = y === undefined || y === "";
    if (bx || by) return bx && by ? 0 : bx ? 1 : -1;            // blanks always last
    return (code ? x - y : String(x).localeCompare(String(y))) * state.dir;
  });
  $("shCount").textContent = view.length.toLocaleString() + " rows shown, " + view.filter(function (r) { return r.has; }).length.toLocaleString() + " with figures";
  document.querySelectorAll("#shT thead th").forEach(function (th, i) { th.className = i === c ? "on" : ""; th.querySelector("i").textContent = i === c ? (state.dir > 0 ? " ▲" : " ▼") : ""; });
  $("shWrap").scrollTop = 0; paint();
}
function paint() {
  var w = $("shWrap"), first = Math.max(0, Math.floor(w.scrollTop / RH) - 10), last = Math.min(view.length, first + Math.ceil(w.clientHeight / RH) + 30), h = "";
  h += '<tr class="sp"><td colspan="' + cols.length + '" style="height:' + first * RH + 'px"></td></tr>';
  for (var i = first; i < last; i++) {
    var r = view[i]; h += r.an ? '<tr class="an">' : "<tr>";
    for (var j = 0; j < TEXT.length; j++) h += '<td title="' + esc(r.t[j]) + '">' + esc(r.t[j]) + "</td>";
    for (j = 0; j < N.codes.length; j++) { var v = r.v[N.codes[j]]; h += '<td class="n">' + (v === undefined ? "" : fmt(v)) + "</td>"; }
    h += "</tr>";
  }
  h += '<tr class="sp"><td colspan="' + cols.length + '" style="height:' + (view.length - last) * RH + 'px"></td></tr>';
  $("shBody").innerHTML = h;
}
function csv() {
  var q = function (x) { x = String(x === undefined ? "" : x); return /[",\n]/.test(x) ? '"' + x.replace(/"/g, '""') + '"' : x; };
  var out = [cols.map(function (c) { return q(c.label + (c.unit ? " (" + c.unit + ")" : "")); }).join(",")];
  view.forEach(function (r) { out.push(r.t.map(q).concat(N.codes.map(function (c) { return q(r.v[c]); })).join(",")); });
  var a = document.createElement("a"); a.href = URL.createObjectURL(new Blob(["﻿" + out.join("\n")], { type: "text/csv" })); a.download = "nutrition_figures.csv"; document.body.appendChild(a); a.click(); a.remove();
}

var el = document.createElement("div"); el.id = "sheet"; el.hidden = true;
el.innerHTML = '<div id="shBar"><h2>Every food, every nutrition figure</h2>' +
  '<input type="search" id="shQ" placeholder="Find a food or kind" title="Type part of a food name, Latin name or kind of food">' +
  '<label title="Hide the foods that have no nutrition figure on record"><input type="checkbox" id="shOnly"> Only foods with figures</label>' +
  '<label title="Adds one line for every animal measured, under the animal food it belongs to. This is where the single figure for meat, liver and the rest comes from."><input type="checkbox" id="shAn"> List each animal measured on its own line</label>' +
  '<span id="shCount"></span><span class="sp"></span>' +
  '<button class="btn mini" id="shCsv" type="button" title="Saves the rows now showing, in their current order, as a file a spreadsheet program can open">Save as a spreadsheet file</button>' +
  '<button class="btn mini" id="shX" type="button" title="Back to the map">Close</button></div>' +
  '<div id="shNote">Amounts are per 100 g of the raw food unless the “What the figures are for” column says otherwise. Press a column heading to sort by it; press again to reverse. An empty cell means no figure is on record. It does not mean zero. Empty cells always sort to the bottom.</div>' +
  '<div id="shWrap"><table id="shT" style="width:' + cols.reduce(function (s, c) { return s + c.w; }, 0) + 'px"><colgroup>' + cols.map(function (c) { return '<col style="width:' + c.w + 'px">'; }).join("") +
  "</colgroup><thead><tr>" + cols.map(function (c, i) { return '<th data-i="' + i + '" title="Sort by ' + esc(c.label) + '">' + esc(c.label) + "<i></i>" + (c.unit ? "<small>" + c.unit + "</small>" : "") + "</th>"; }).join("") +
  '</tr></thead><tbody id="shBody"></tbody></table></div>';
document.body.appendChild(el);

var tick = 0;
$("shWrap").addEventListener("scroll", function () { if (!tick) { tick = 1; requestAnimationFrame(function () { tick = 0; paint(); }); } });
el.querySelector("thead").addEventListener("click", function (e) {
  var th = e.target.closest("th"); if (!th) return; var i = +th.dataset.i;
  if (state.col === i) state.dir = -state.dir; else { state.col = i; state.dir = cols[i].code ? -1 : 1; }   // numbers start highest first
  apply();
});
$("shQ").addEventListener("input", function () { state.q = this.value.trim(); apply(); });
$("shOnly").addEventListener("change", function () { state.only = this.checked; apply(); });
$("shAn").addEventListener("change", function () { state.animals = this.checked; build(); apply(); });
$("shCsv").addEventListener("click", csv);
function close() { el.hidden = true; }
$("shX").addEventListener("click", close);
document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !el.hidden) close(); });
window.addEventListener("resize", function () { if (!el.hidden) paint(); });

var b = document.createElement("button"); b.className = "hbtn"; b.id = "sheetBtn"; b.type = "button"; b.textContent = "All Nutrition Figures";
b.title = "Opens a sortable table of every food on this page with every nutrition figure on record, including the foods that have none";
$("topbtns").appendChild(b);
// The top buttons in reading order.
(function () { var tb = $("topbtns"); if (!tb) return; var put = function () { ["whyBtn", "nutBtn", "sheetBtn", "helpBtn", "recBtn", "warnBtn", "askBtn"].forEach(function (id) { var e = document.getElementById(id); if (e && e.parentNode === tb) tb.appendChild(e); }); };
  put(); setTimeout(put, 0); })();
b.addEventListener("click", function () { el.hidden = false; build(); apply(); });
})();
