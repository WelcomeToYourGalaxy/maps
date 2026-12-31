# -*- coding: utf-8 -*-
"""Changes made to the shared story-map engine (taken from stock_market.html) for Required by Law.
1. The On the map box narrows when it is folded away.
2. Bodies are drawn at their own coordinates, never fanned in a ring around a city.
3. A data series may be a list of named classes (labs), with its own colours (cols).
4. The law layer: one dot for each place, red when the place holds a red entry; a card that lists every entry there.
5. The whole picture: the menu of every instrument by family, and the list of people, each in a panel opened from the top bar."""

CSS = r'''
<style id="law-css">
body.story-on.leg-view #rcol:has(#legBox.min){width:min(310px,calc(100vw - 24px))}
#rcol #legBox.min{align-self:flex-end;width:178px;max-width:100%;padding:7px 10px 7px 12px}
#rcol #legBox.min .bh{margin-bottom:0}
.btnrow{flex-wrap:wrap}
.btnrow .card{white-space:nowrap}
#bevBtn.on,#pplBtn.on{border-color:var(--accent-hi);color:#f0ece4}
#bev{position:fixed;z-index:1200;left:12px;top:58px;bottom:12px;width:372px;max-width:calc(100vw - 24px);box-sizing:border-box;padding:10px 12px 10px;display:flex;flex-direction:column;box-shadow:0 8px 30px rgba(0,0,0,.55)}
#bev.min{display:none}
#bev .bvh{display:flex;align-items:center;gap:6px}
#bev .bvh .psec{margin:0;flex:1}
#bev .bvd{font-size:11.6px;color:var(--mute);margin:5px 0 6px;line-height:1.45}
#bev .bvd b{font-weight:400;color:#f0ece4}
#bevBody{flex:1;overflow:auto;min-height:0;padding-right:4px}
#bevBody details{border-top:1px solid var(--line2);padding:5px 0}
#bevBody summary{cursor:pointer;font-size:13px;color:#f0ece4;line-height:1.35}
#bevBody summary span{color:var(--mute);font-size:11px;margin-left:4px}
#bevBody summary span i{font-style:normal;color:#d9837f}
#bevBody .mfd{font-size:11.4px;color:var(--mute);line-height:1.4;margin:3px 0 5px 14px}
#bevBody a.mi{display:flex;gap:7px;align-items:baseline;margin:0 0 0 14px;padding:3px 4px;font-size:12.2px;line-height:1.35;color:#c9cfc9;text-decoration:none;border-radius:3px}
#bevBody a.mi:hover{background:rgba(255,255,255,.07)}
#bevBody a.mi i{flex:0 0 8px;width:8px;height:8px;border-radius:50%;background:#7d857d;transform:translateY(-1px)}
#bevBody a.mi.red{color:#f0b8b4}
#bevBody a.mi.red i{background:#c2453d}
#bevBody a.mi.cur{background:rgba(194,69,61,.22)}
#bevBody a.mi u{text-decoration:none;color:var(--mute);font-size:10.6px;margin-left:auto;white-space:nowrap}
#bevBody a.pp{display:flex;gap:7px;align-items:baseline;padding:3px 4px;font-size:12.4px;color:#e6e1ea;text-decoration:none;border-radius:3px;border-top:1px solid var(--line2)}
#bevBody a.pp:hover{background:rgba(255,255,255,.07)}
#bevBody a.pp u{text-decoration:none;color:var(--mute);font-size:10.8px;margin-left:auto;white-space:nowrap}
#bevFind{width:100%;box-sizing:border-box;margin:0 0 6px;padding:5px 7px;background:rgba(255,255,255,.06);border:1px solid var(--line);border-radius:4px;color:#f0ece4;font:inherit;font-size:12.4px}
.lw{border-top:1px solid var(--line2);padding:9px 0 8px;scroll-margin-top:46px}
.lw:first-of-type{border-top:0}
.lw h4{margin:0 0 2px;font-size:15px;font-weight:400;color:#f0ece4;line-height:1.3}
.lw .lt{display:inline-block;font-size:9.6px;letter-spacing:.8px;text-transform:uppercase;padding:1px 6px 1px;border-radius:3px;margin:0 0 4px;border:1px solid #7d857d;color:#c9cfc9}
.lw.red .lt{border-color:#c2453d;color:#f0b8b4;background:rgba(194,69,61,.16)}
.lw.red h4{color:#f6c9c5}
.lw.hit{box-shadow:inset 3px 0 0 var(--accent-hi);padding-left:9px}
.lw .lsub{font-size:11.2px;color:var(--mute);margin:0 0 5px}
.lw .lh{font-size:9.8px;letter-spacing:.8px;text-transform:uppercase;color:var(--accent-hi);margin:7px 0 1px}
.lw .lb{font-size:12.8px;line-height:1.52;color:#e6e1ea}
.lw .lp{font-size:12.2px;line-height:1.45;color:#e6e1ea;margin:2px 0 0;padding-left:14px}
.lw .lp li{margin:0 0 2px}
.lw .lp a,.pr a{color:#f0ece4}
.lw .lr{font-size:11.2px;color:var(--mute);margin-top:6px}
.pr{font-size:12.8px;line-height:1.5;color:#e6e1ea;border-top:1px solid var(--line2);padding:6px 0}
.pr b{font-weight:400;color:#f6c9c5}
#info table.srs{border-collapse:collapse;width:100%;font-size:12.6px;margin:10px 0 6px}
#info table.srs th{text-align:left;font-weight:600;color:var(--mute);border-bottom:1px solid var(--line);padding:4px 10px 5px 0}
#info table.srs td{vertical-align:top;padding:6px 10px 6px 0;border-bottom:1px solid rgba(255,255,255,.06)}
#info table.srs td:last-child{text-align:right;white-space:nowrap}
@media (min-width:1000px){body.bev-open #chapBox{left:calc(50% + 198px);width:min(760px,calc(100% - 436px))}}
@media (max-width:820px){#bev{top:8px;bottom:8px;left:8px;width:auto;right:8px}}
</style>'''

HTML = '''<div id="bev" class="card min"><div class="bvh"><span class="psec" id="bevTitle">The whole picture</span><button id="bevMin" class="tog" type="button" title="Close this panel">&times;</button></div>
<div class="bvd" id="bevDesc"></div><input id="bevFind" type="search" placeholder="Find by name" aria-label="Find by name">
<div id="bevBody" class="scroll"></div></div>
<div id="rcol">'''

JS = r'''
/* ---------- the menu of every instrument, the people, and the card for a place ---------- */
const MENU = D.menu;
function ensureHi() {
  if (!map.getSource("lawhi")) {
    map.addSource("lawhi", { type: "geojson", data: FC([]) });
    map.addLayer({ id: "lawhi", type: "circle", source: "lawhi", paint: { "circle-radius": 13, "circle-color": "rgba(0,0,0,0)", "circle-stroke-color": P.halo, "circle-stroke-width": 2.4, "circle-stroke-opacity": 0.95 } });
  }
}
function lawHi(sites) { try { ensureHi(); map.getSource("lawhi").setData(FC(sites.map((s) => ptF([D.pts[s][0], D.pts[s][1]])))); } catch (e) {} }
function lawCard(si, ii, fly) {
  const p = D.pts[si]; if (!p) return; tip(null);
  navPush(["l", si + (ii != null ? ":" + ii : "")]); S.sel = ["l", si];
  $("#detBody").innerHTML = p[5]; $("#det").classList.add("open"); $("#det").scrollTop = 0;
  wireCard($("#detBody")); wireLaw($("#detBody")); navDraw(); lawHi([si]);
  if (ii != null) { const el = document.getElementById("in-" + ii); if (el) { el.classList.add("hit"); setTimeout(() => { $("#det").scrollTop = Math.max(0, el.offsetTop - 44); }, 40); } }
  if (fly) map.flyTo({ center: [p[0], p[1]], zoom: Math.max(map.getZoom(), 4.2), padding: pad(), duration: 1300, essential: true });
}
function lawOpen(ii, fly) { const it = MENU.inst[ii]; if (it) lawCard(it.s, ii, fly); }
function personCard(pi, fly) {
  const p = MENU.people[pi]; if (!p) return; tip(null);
  navPush(["h", pi]); S.sel = ["h", pi];
  let h = '<div class="hp"><h3 style="margin:0 0 4px">' + esc(p.n) + '</h3><div class="hp-sub">' + p.r.length + (p.r.length === 1 ? " rule in red" : " rules in red") + ' on this map</div>';
  p.r.forEach((r) => { const it = MENU.inst[r[0]]; h += '<div class="pr"><a href="#" data-law="' + r[0] + '"><b>' + esc(it.n) + '</b></a> <span class="mute">' + it.y + '</span><br>' + esc(r[1]) + '</div>'; });
  h += '<div class="hp-src">The role is taken from the record of each rule: the published opinion, the statute or the source linked on its card. Being listed says that this person made, sought or signed the rule. It does not say that the person broke any law.</div></div>';
  $("#detBody").innerHTML = h; $("#det").classList.add("open"); $("#det").scrollTop = 0; wireLaw($("#detBody")); navDraw();
  const sites = Array.from(new Set(p.r.map((r) => MENU.inst[r[0]].s))); lawHi(sites);
  if (fly) { const xs = sites.map((s) => D.pts[s][0]), ys = sites.map((s) => D.pts[s][1]);
    if (sites.length === 1) map.flyTo({ center: [xs[0], ys[0]], zoom: 4, padding: pad(), duration: 1300, essential: true });
    else { const dx = Math.max(...xs) - Math.min(...xs), dy = Math.max(...ys) - Math.min(...ys);
      map.flyTo({ center: [(Math.max(...xs) + Math.min(...xs)) / 2, (Math.max(...ys) + Math.min(...ys)) / 2], zoom: (dx > 50 || dy > 35) ? startZoom() : (dx > 15 || dy > 10) ? 2.8 : 3.8, padding: pad(), duration: 1300, essential: true }); } }
}
function wireLaw(root) {
  $$("[data-law]", root).forEach((a) => a.addEventListener("click", (e) => { e.preventDefault(); lawOpen(+a.dataset.law, true); }));
  $$("[data-person]", root).forEach((a) => a.addEventListener("click", (e) => { e.preventDefault(); personCard(+a.dataset.person, true); }));
}
window.PIC = (function () {
  let mode = "menu", cur = null;
  const isOpen = () => !$("#bev").classList.contains("min");
  function draw() {
    const el = $("#bevBody"), q = ($("#bevFind").value || "").trim().toLowerCase();
    if (mode === "menu") {
      $("#bevTitle").textContent = "The whole picture";
      $("#bevDesc").innerHTML = 'Every legal instrument on the map, in ' + MENU.fams.length + ' families: <b>' + MENU.inst.length + '</b> in all. <b style="color:#f0b8b4">' + MENU.inst.filter((x) => x.f).length + ' in red</b> are the ones whose stated reason fails a test. The rest are listed so the whole field is in view, and are not judged. Click a name to read it and see it on the map.';
      el.innerHTML = MENU.fams.map((f) => {
        const items = f.items.filter((i) => !q || MENU.inst[i].n.toLowerCase().indexOf(q) >= 0); if (q && !items.length) return "";
        const nr = f.items.filter((i) => MENU.inst[i].f).length;
        return '<details' + ((q || (cur && f.ch.indexOf(cur) >= 0)) ? " open" : "") + '><summary>' + esc(f.n) + '<span>' + f.items.length + ' · <i>' + nr + ' red</i></span></summary><div class="mfd">' + esc(f.d) + '</div>' +
          items.map((i) => { const it = MENU.inst[i]; return '<a href="#" class="mi' + (it.f ? " red" : "") + (cur && it.c === cur ? " cur" : "") + '" data-law="' + i + '"><i></i><span>' + esc(it.n) + '</span><u>' + it.y + '</u></a>'; }).join("") + '</details>';
      }).join("") || '<div class="bvd">Nothing on the menu matches.</div>';
    } else {
      $("#bevTitle").textContent = "The people";
      $("#bevDesc").innerHTML = '<b>' + MENU.people.length + '</b> people tied to the rules in red: the judges who wrote or joined a ruling, the legislators who sponsored a statute, the presidents who signed it, and those who asked for it. Listed by the number of red rules each is tied to. Click a name to see the rules on the map.';
      el.innerHTML = MENU.porder.filter((i) => !q || MENU.people[i].n.toLowerCase().indexOf(q) >= 0).map((i) => { const p = MENU.people[i]; return '<a href="#" class="pp" data-person="' + i + '"><span>' + esc(p.n) + '</span><u>' + p.r.length + (p.r.length === 1 ? " rule" : " rules") + '</u></a>'; }).join("") || '<div class="bvd">No name matches.</div>';
    }
    wireLaw(el);
  }
  function toggle(open, m) {
    if (m) mode = m;
    $("#bev").classList.toggle("min", !open); document.body.classList.toggle("bev-open", open);
    $("#bevBtn").classList.toggle("on", open && mode === "menu"); $("#pplBtn").classList.toggle("on", open && mode === "people");
    if (open) { $("#bevFind").value = ""; draw(); }
  }
  function start() {
    [["#bevBtn", "menu"], ["#pplBtn", "people"]].forEach(([id, m]) => { const b = $(id); const go = () => toggle(!(isOpen() && mode === m), m);
      b.addEventListener("click", go); b.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); go(); } }); });
    $("#bevMin").addEventListener("click", () => toggle(false));
    $("#bevFind").addEventListener("input", draw);
    document.addEventListener("keydown", (e) => { if (e.key === "Escape" && isOpen()) toggle(false); });
  }
  function light(id) { cur = id; if (isOpen() && mode === "menu") draw(); }
  return { start, light, toggle };
})();
'''

def apply(h):
    import re
    def sub(a, b, count=1):
        nonlocal h
        assert h.count(a) >= 1, "not found: " + a[:90]
        assert count == 0 or h.count(a) == count, ("count", h.count(a), a[:90])
        h = h.replace(a, b)
    sub("</head>", CSS + "\n</head>")
    sub('<div id="rcol">', HTML)
    sub('<div class="btnrow"><div id="storyBtn"', '<div class="btnrow"><div id="bevBtn" class="card" role="button" tabindex="0" title="Open the menu of every legal instrument on the map, by family">The whole picture</div><div id="pplBtn" class="card" role="button" tabindex="0" title="Open the list of the people tied to the rules in red">The people</div><div id="storyBtn"')
    # 3. a series may carry its own colour for each class; a year is shown only when there is one
    sub("function binCol(i, ser) { const r = P.seq;", "function binCol(i, ser) { if (ser.cols) return ser.cols[i] || \"rgba(0,0,0,0)\"; const r = P.seq;")
    sub("'<span><i class=\"sw\" style=\"background:transparent;border:1px solid var(--line)\"></i>No figure published</span></div>';", "'<span><i class=\"sw\" style=\"background:transparent;border:1px solid var(--line)\"></i>' + esc(ser.none || \"No figure published\") + '</span></div>';")
    sub("esc(fmtv(v[0], ser))) + ' (' + v[1] + ')'", "esc(fmtv(v[0], ser))) + (v[1] ? ' (' + v[1] + ')' : '')")
    # 4. the law layer
    sub("properties: { n: p[2], h: p[3], s: p[4] } }))", "properties: { n: p[2], h: p[3], s: p[4], i: i, r: p[6] } }))")
    sub("features: D.pts.map((p) => ({", "features: D.pts.map((p, i) => ({")
    sub("\"circle-color\": P.sch[1], \"circle-opacity\": 1, \"circle-stroke-color\": P.halo, \"circle-stroke-width\": 1.1, \"circle-stroke-opacity\": 0.9, \"circle-pitch-alignment\": \"map\" } });",
        "\"circle-color\": [\"case\", [\"==\", [\"get\", \"r\"], 1], LAWRED(), P.sch[2]], \"circle-opacity\": 1, \"circle-stroke-color\": P.halo, \"circle-stroke-width\": 1.1, \"circle-stroke-opacity\": 0.9, \"circle-pitch-alignment\": \"map\" }, layout: { \"circle-sort-key\": [\"get\", \"r\"] } });")
    sub("if (map.getLayer(\"schools\")) { map.setPaintProperty(\"schools\", \"circle-color\", P.sch[1]);", "if (map.getLayer(\"schools\")) { map.setPaintProperty(\"schools\", \"circle-color\", [\"case\", [\"==\", [\"get\", \"r\"], 1], LAWRED(), P.sch[2]]);")
    sub("let P = PAL.hell;", "let P = PAL.hell;\nconst LAWRED = () => (P.light ? \"#9c2f2a\" : \"#d9534a\");")
    a = h.index("function schoolHtml(p) {"); b = h.index("\n}\n", a) + 3
    h = h[:a] + "function schoolHtml(p) {\n  return (p.h || '<b>' + esc(p.n || \"Law or ruling\") + '</b>') + '<br><span class=\"mute\">Click to read the reason given for each rule</span>';\n}\n" + h[b:]
    m = re.search(r"""map\.on\("click", "schools".*?, 30\); \}\);""", h, flags=re.S); assert m
    h = h[:m.start()] + """map.on("click", "schools", (e) => { const f = e.features && e.features[0]; if (f) setTimeout(() => lawCard(f.properties.i, null, false), 30); });""" + h[m.end():]
    sub("<span class=\"sw dot\" style=\"background:' + P.sch[1] + ';box-shadow:0 0 0 1px ' + P.halo + '\"></span>Stock exchanges <span", "<span class=\"sw dot\" style=\"background:' + LAWRED() + ';box-shadow:0 0 0 1px ' + P.halo + '\"></span>Laws and rulings <span")
    # the opening view is centred on the Atlantic, so that the Americas, Europe and Africa are all in sight on the globe
    sub("center: [14, 22]", "center: [-38, 30]", count=3)
    # 5. panels, history and start-up
    sub("let RESTORE = false;\n", JS + "\nlet RESTORE = false;\n")
    sub("else if (s[0] === \"m\") openEssay(s[1]); }", "else if (s[0] === \"m\") openEssay(s[1]); else if (s[0] === \"l\") { const q = String(s[1]).split(\":\"); lawCard(+q[0], q[1] != null ? +q[1] : null, false); } else if (s[0] === \"h\") personCard(+s[1], false); }")
    sub("const NAVNAME = { f: \"chapter\", p: \"organisation\", c: \"country\", e: \"record\", m: \"essay\" };", "const NAVNAME = { f: \"chapter\", p: \"organisation\", c: \"country\", e: \"record\", m: \"essay\", l: \"rule\", h: \"person\" };")
    sub("  addLayers(); buildKey(); buildTr(); buildLeg(); wireMap(); wireOverlays(); navDraw(); thrInit(); wireRD();", "  addLayers(); buildKey(); buildTr(); buildLeg(); wireMap(); wireOverlays(); navDraw(); thrInit(); wireRD(); PIC.start();")
    sub("  STORY.f = f; STORY.steps = f.steps; TL.seg = -1; TL.t = 0; lastPaint = \"\";", "  STORY.f = f; STORY.steps = f.steps; TL.seg = -1; TL.t = 0; lastPaint = \"\"; PIC.light(f.id);")
    sub("$(\"#det\").classList.remove(\"open\"); S.sel = null; if (wasEssay", "$(\"#det\").classList.remove(\"open\"); S.sel = null; lawHi([]); if (wasEssay")
    # no essays in this round: the counts and the empty library heading are left out
    sub(" + \" documented records · \" + ESS.length + \" reference essays\")", " + \" documented records\")")
    sub("'<details><summary>Reference Essays (' + ESS.length + ')</summary>' + ESS.map((m) => ixRow([m.title, \"m\", m.id, \"essay \" + (m.i + 1)])).join(\"\") + '</details></details>';", "'</details>';")
    m = re.search(r"  h \+= '<div class=\"psec\">Reference library: .*?</div>';\n", h, flags=re.S); assert m
    h = h[:m.start()] + h[m.end():]
    # the highlighted bodies of a slide stay visible on data slides
    return h
