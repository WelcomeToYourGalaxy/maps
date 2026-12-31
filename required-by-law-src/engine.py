# -*- coding: utf-8 -*-
"""Changes made to the shared story-map engine (taken from stock_market.html) for Required by Law.
1. The On the map box narrows when it is folded away.
2. Bodies are drawn at their own coordinates, never fanned in a ring around a city.
3. A data series may be a list of named classes (labs), with its own colours (cols).
4. The law layer: one dot for each place, red when the place holds a red entry.
5. One box in the middle of the map for the whole picture, the people, and a page for each rule and each person, with back and forward buttons."""

CSS = r'''
<style id="law-css">
body.story-on.leg-view #rcol:has(#legBox.min){width:min(310px,calc(100vw - 24px))}
#rcol #legBox.min{align-self:flex-end;width:178px;max-width:100%;padding:7px 10px 7px 12px}
#rcol #legBox.min .bh{margin-bottom:0}
.btnrow{flex-wrap:nowrap;gap:5px}
.btnrow .card{white-space:nowrap;padding:7px 10px;font-size:12.4px}
@media (max-width:560px){.btnrow{flex-wrap:wrap;justify-content:flex-end}}
#bevBtn.on,#pplBtn.on{border-color:var(--accent-hi);color:#f0ece4}
#bevShade{position:fixed;inset:0;z-index:1190;background:rgba(6,10,12,.34)}
#bevShade.min{display:none}
#bev{position:fixed;z-index:1200;left:50%;top:50%;transform:translate(-50%,-50%);width:min(700px,calc(100vw - 20px));height:min(78vh,740px);max-height:calc(100vh - 20px);box-sizing:border-box;padding:10px 14px 12px;display:flex;flex-direction:column;box-shadow:0 14px 44px rgba(0,0,0,.5)}
#bev.min{display:none}
#bev .bvh{display:flex;align-items:center;gap:6px;padding-bottom:8px;border-bottom:1px solid var(--line2);margin-bottom:8px}
#bev .bvh button{font:inherit;background:rgba(255,255,255,.06);border:1px solid var(--line);color:#f0ece4;border-radius:4px;cursor:pointer;height:28px;min-width:30px;padding:0 8px;font-size:13px;line-height:1}
#bev .bvh button:hover:not(:disabled){border-color:var(--accent-hi)}
#bev .bvh button:disabled{opacity:.32;cursor:default}
#bev .bvh .tab{font-size:12.2px;padding:0 10px}
#bev .bvh .tab.on{border-color:var(--accent-hi);background:rgba(255,255,255,.13)}
#bev .bvh .sp{flex:1}
#bev .bvd{font-size:12.4px;color:var(--mute);margin:0 0 8px;line-height:1.5}
#bev .bvd b{font-weight:400;color:#f0ece4}
#bevBody{flex:1;overflow:auto;min-height:0;padding-right:6px}
#bevBody details{border-top:1px solid var(--line2);padding:6px 0}
#bevBody summary{cursor:pointer;font-size:14px;color:#f0ece4;line-height:1.35}
#bevBody summary span{color:var(--mute);font-size:11.4px;margin-left:5px}
#bevBody summary span i{font-style:normal;color:#d9837f}
#bevBody .mfd{font-size:12px;color:var(--mute);line-height:1.4;margin:3px 0 6px 14px}
#bevBody a.mi{display:flex;gap:8px;align-items:baseline;margin:0 0 0 14px;padding:4px 5px;font-size:13px;line-height:1.35;color:#c9cfc9;text-decoration:none;border-radius:3px}
#bevBody a.mi:hover,#bevBody a.pp:hover{background:rgba(255,255,255,.07)}
#bevBody a.mi i{flex:0 0 8px;width:8px;height:8px;border-radius:50%;background:#7d857d;transform:translateY(-1px)}
#bevBody a.mi.red{color:#f0b8b4}
#bevBody a.mi.red i{background:#c2453d}
#bevBody a.mi.cur{background:rgba(194,69,61,.2)}
#bevBody a.mi u,#bevBody a.pp u{text-decoration:none;color:var(--mute);font-size:11px;margin-left:auto;white-space:nowrap;padding-left:8px}
#bevBody a.pp{display:flex;gap:8px;align-items:baseline;padding:5px 5px;font-size:13.4px;color:#e6e1ea;text-decoration:none;border-radius:3px;border-top:1px solid var(--line2)}
#bevBody a.pp small{display:block;font-size:11.2px;color:var(--mute);margin-top:1px}
#bevFind{width:100%;box-sizing:border-box;margin:0 0 8px;padding:6px 8px;background:rgba(255,255,255,.06);border:1px solid var(--line);border-radius:4px;color:#f0ece4;font:inherit;font-size:13px}
#bevBody .pg{max-width:600px;margin:0 auto;padding:2px 0 8px}
#bevBody .pg h3{margin:0 0 4px;font-size:21px;font-weight:400;color:#f0ece4;line-height:1.25}
#bevBody .pg .who{font-size:14px;line-height:1.58;color:#e6e1ea;margin:6px 0 12px}
#bevBody .pg .pgh{font-size:10px;letter-spacing:.8px;text-transform:uppercase;color:var(--accent-hi);margin:12px 0 2px}
#bevBody .pg .note{font-size:11.6px;color:var(--mute);line-height:1.45;margin-top:10px}
#bevBody .pg .act{margin:14px 0 2px}
#bevBody .pg .act button{font:inherit;font-size:12.6px;background:rgba(255,255,255,.07);border:1px solid var(--line);color:#f0ece4;border-radius:4px;cursor:pointer;padding:6px 12px}
#bevBody .pg .act button:hover{border-color:var(--accent-hi)}
#bevBody .pg .lw{border:0;padding:0}
#bevBody .pg .lw h4{font-size:21px;margin:2px 0 4px}
#bevBody .pg .lw .lsub{font-size:12px;margin-bottom:8px}
#bevBody .pg .lw .lh{font-size:10px;margin-top:12px}
#bevBody .pg .lw .lb{font-size:14px;line-height:1.58}
#bevBody .pg .lw .lp{font-size:13.2px}
#bevBody .pg .lw .lr{font-size:12px;margin-top:12px}
#bevBody .pg a.mi{margin-left:0}
@media (max-width:820px){#bev{width:calc(100vw - 12px);height:calc(100vh - 12px);max-height:none}}
.lw{border-top:1px solid var(--line2);padding:9px 0 8px;scroll-margin-top:46px}
.lw:first-of-type{border-top:0}
.lw h4{margin:0 0 2px;font-size:15px;font-weight:400;color:#f0ece4;line-height:1.3}
.lw .lt{display:inline-block;cursor:default;font-size:9.6px;letter-spacing:.8px;text-transform:uppercase;padding:1px 6px 1px;border-radius:3px;margin:0 0 4px;border:1px solid #7d857d;color:#c9cfc9}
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
</style>'''

HTML = '''<div id="bevShade" class="min"></div>
<div id="bev" class="card min" role="dialog" aria-label="The whole picture and the people"><div class="bvh"><button id="bevBack" type="button" title="Back" aria-label="Back">&#8592;</button><button id="bevFwd" type="button" title="Forward" aria-label="Forward">&#8594;</button>
<button id="bevTabM" class="tab" type="button">The whole picture</button><button id="bevTabP" class="tab" type="button">The people</button><span class="sp"></span><button id="bevMin" type="button" title="Close" aria-label="Close">&times;</button></div>
<div id="bevBody" class="scroll"></div></div>
<div id="rcol">'''

JS = r'''
/* ---------- one box in the middle of the map: the menu of every instrument, the people, and a page for each rule and each person ---------- */
const MENU = D.menu;
function ensureHi() {
  if (!map.getSource("lawhi")) {
    map.addSource("lawhi", { type: "geojson", data: FC([]) });
    map.addLayer({ id: "lawhi", type: "circle", source: "lawhi", paint: { "circle-radius": 13, "circle-color": "rgba(0,0,0,0)", "circle-stroke-color": P.halo, "circle-stroke-width": 2.4, "circle-stroke-opacity": 0.95 } });
  }
}
function lawHi(sites) { try { ensureHi(); map.getSource("lawhi").setData(FC(sites.map((s) => ptF([D.pts[s][0], D.pts[s][1]])))); } catch (e) {} }
window.PIC = (function () {
  let hist = [], at = -1, cur = null;
  const find = { menu: "", people: "" };
  const isOpen = () => !$("#bev").classList.contains("min");
  const key = (p) => p.join(":");
  const page = () => (at >= 0 ? hist[at].p : null);
  function show(open) { $("#bev").classList.toggle("min", !open); $("#bevShade").classList.toggle("min", !open); sync(); }
  function sync() { const p = isOpen() ? page() : null;
    $("#bevBtn").classList.toggle("on", !!p && p[0] === "menu"); $("#pplBtn").classList.toggle("on", !!p && p[0] === "people");
    $("#bevTabM").classList.toggle("on", !!p && p[0] === "menu"); $("#bevTabP").classList.toggle("on", !!p && p[0] === "people");
    $("#bevBack").disabled = at <= 0; $("#bevFwd").disabled = at >= hist.length - 1; }
  function go(p) {
    tip(null);
    if (at >= 0 && isOpen()) hist[at].y = $("#bevBody").scrollTop;
    if (at < 0 || key(hist[at].p) !== key(p)) { hist = hist.slice(0, at + 1); hist.push({ p: p, y: 0 }); at = hist.length - 1; }
    show(true); draw();
  }
  function step(d) { if (at + d < 0 || at + d >= hist.length) return; hist[at].y = $("#bevBody").scrollTop; at += d; draw(); }
  const row = (i) => { const it = MENU.inst[i]; return '<a href="#" class="mi' + (it.f ? " red" : "") + (cur && it.c === cur ? " cur" : "") + '" data-law="' + i + '"><i></i><span>' + esc(it.n) + '</span><u>' + esc(it.t) + ' · ' + it.y + '</u></a>'; };
  function menuList() {
    const q = find.menu.trim().toLowerCase();
    return MENU.fams.map((f) => {
      const items = f.items.filter((i) => !q || MENU.inst[i].n.toLowerCase().indexOf(q) >= 0); if (q && !items.length) return "";
      const nr = f.items.filter((i) => MENU.inst[i].f).length;
      return '<details' + ((q || (cur && f.ch.indexOf(cur) >= 0)) ? " open" : "") + '><summary>' + esc(f.n) + '<span>' + f.items.length + ' · <i>' + nr + ' red</i></span></summary><div class="mfd">' + esc(f.d) + '</div>' + items.map(row).join("") + '</details>';
    }).join("") || '<div class="bvd">Nothing on the menu matches.</div>';
  }
  function peopleList() {
    const q = find.people.trim().toLowerCase();
    return MENU.porder.filter((i) => !q || MENU.people[i].n.toLowerCase().indexOf(q) >= 0).map((i) => { const p = MENU.people[i];
      return '<a href="#" class="pp" data-person="' + i + '"><span>' + esc(p.n) + '<small>' + esc(p.s) + '</small></span><u>' + p.r.length + (p.r.length === 1 ? " rule" : " rules") + '</u></a>'; }).join("") || '<div class="bvd">No name matches.</div>';
  }
  function draw() {
    const p = page(), el = $("#bevBody"); if (!p) return;
    let h = "";
    if (p[0] === "menu" || p[0] === "people") {
      const m = p[0];
      h = '<div class="bvd">' + (m === "menu"
        ? 'Every legal instrument on the map, in ' + MENU.fams.length + ' families: <b>' + MENU.inst.length + '</b> in all, <b style="color:#f0b8b4">' + MENU.inst.filter((x) => x.f).length + ' in red</b>.'
        : '<b>' + MENU.people.length + '</b> people tied to the rules in red: the judges who wrote or joined a ruling, the legislators who sponsored a statute, the heads of government who signed it, and those who asked for it or acted against it. Click a name to read who they are.') +
        '</div><input id="bevFind" type="search" placeholder="Find by name" aria-label="Find by name"><div id="bevList"></div>';
      el.innerHTML = h; const inp = $("#bevFind"); inp.value = find[m];
      const fill = () => { $("#bevList").innerHTML = m === "menu" ? menuList() : peopleList(); wire($("#bevList")); };
      inp.addEventListener("input", () => { find[m] = inp.value; fill(); }); fill();
    } else if (p[0] === "law") {
      const it = MENU.inst[p[1]], others = D.pts[it.s][5].filter((i) => i !== p[1]);
      h = '<div class="pg">' + it.h + '<div class="act"><button type="button" data-showlaw="' + p[1] + '">Show on the map</button></div>' +
        (others.length ? '<div class="pgh">Also made or decided at this place</div>' + others.map(row).join("") : "") + '</div>';
      el.innerHTML = h; wire(el);
    } else if (p[0] === "person") {
      const q = MENU.people[p[1]];
      h = '<div class="pg"><h3>' + esc(q.n) + '</h3><div class="who">' + esc(q.w) + '</div><div class="pgh">On this map</div>';
      q.r.forEach((r) => { const it = MENU.inst[r[0]]; h += '<div class="pr"><a href="#" data-law="' + r[0] + '"><b>' + esc(it.n) + '</b></a> <span class="mute">' + it.y + '</span><br>' + esc(r[1]) + '</div>'; });
      h += '<div class="act"><button type="button" data-showperson="' + p[1] + '">Show ' + (q.r.length === 1 ? "this rule" : "these rules") + ' on the map</button></div>' +
        '<div class="note">Being named says that this person made, sought, signed or ruled on the rule, in a public role and on the public record. It does not say that the person broke any law.</div></div>';
      el.innerHTML = h; wire(el);
    } else if (p[0] === "place") {
      const pt = D.pts[p[1]];
      h = '<div class="pg"><h3>' + esc(pt[2]) + '</h3><div class="bvd">' + pt[5].length + ' entries of the menu were made or decided at this place.</div>' + pt[5].map(row).join("") + '</div>';
      el.innerHTML = h; wire(el);
    }
    el.scrollTop = hist[at].y || 0; sync();
  }
  function flyTo(sites) {
    show(false); lawHi(sites);
    const xs = sites.map((s) => D.pts[s][0]), ys = sites.map((s) => D.pts[s][1]);
    if (sites.length === 1) { map.flyTo({ center: [xs[0], ys[0]], zoom: Math.max(map.getZoom(), 4.2), padding: pad(), duration: 1300, essential: true }); return; }
    const dx = Math.max(...xs) - Math.min(...xs), dy = Math.max(...ys) - Math.min(...ys);
    map.flyTo({ center: [(Math.max(...xs) + Math.min(...xs)) / 2, (Math.max(...ys) + Math.min(...ys)) / 2], zoom: (dx > 50 || dy > 35) ? startZoom() : (dx > 15 || dy > 10) ? 2.8 : 3.8, padding: pad(), duration: 1300, essential: true });
  }
  function wire(root) {
    $$("[data-law]", root).forEach((a) => a.addEventListener("click", (e) => { e.preventDefault(); go(["law", +a.dataset.law]); }));
    $$("[data-person]", root).forEach((a) => a.addEventListener("click", (e) => { e.preventDefault(); go(["person", +a.dataset.person]); }));
    $$("[data-flow]", root).forEach((a) => a.addEventListener("click", (e) => { e.preventDefault(); show(false); openFlow(a.dataset.flow, true, true); }));
    $$("[data-showlaw]", root).forEach((a) => a.addEventListener("click", () => flyTo([MENU.inst[+a.dataset.showlaw].s])));
    $$("[data-showperson]", root).forEach((a) => a.addEventListener("click", () => flyTo(Array.from(new Set(MENU.people[+a.dataset.showperson].r.map((r) => MENU.inst[r[0]].s))))));
  }
  function open(m) { const p = page(); if (isOpen() && p && p[0] === m) show(false); else go([m]); }
  function place(si) { const pt = D.pts[si]; if (!pt) return; lawHi([si]); if (pt[5].length === 1) go(["law", pt[5][0]]); else go(["place", si]); }
  function start() {
    [["#bevBtn", "menu"], ["#pplBtn", "people"]].forEach(([id, m]) => { const b = $(id); const f = () => open(m);
      b.addEventListener("click", f); b.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); f(); } }); });
    $("#bevTabM").addEventListener("click", () => go(["menu"])); $("#bevTabP").addEventListener("click", () => go(["people"]));
    $("#bevBack").addEventListener("click", () => step(-1)); $("#bevFwd").addEventListener("click", () => step(1));
    $("#bevMin").addEventListener("click", () => show(false)); $("#bevShade").addEventListener("click", () => show(false));
    document.addEventListener("keydown", (e) => { if (e.key === "Escape" && isOpen()) show(false); });
  }
  function light(id) { cur = id; }
  return { start, light, open, go, place, show, isOpen, law: (i) => go(["law", i]), person: (i) => go(["person", i]) };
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
    sub('<div class="btnrow"><div id="storyBtn"', '<div class="btnrow"><div id="bevBtn" class="card" role="button" tabindex="0" title="Every legal instrument on the map, by family">The whole picture</div><div id="pplBtn" class="card" role="button" tabindex="0" title="The people tied to the rules in red">The people</div><div id="storyBtn"')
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
    h = h[:a] + "function schoolHtml(p) {\n  return (p.h || '<b>' + esc(p.n || \"Law or ruling\") + '</b>') + '<br><span class=\"mute\">Click to read</span>';\n}\n" + h[b:]
    m = re.search(r"""map\.on\("click", "schools".*?, 30\); \}\);""", h, flags=re.S); assert m
    h = h[:m.start()] + """map.on("click", "schools", (e) => { const f = e.features && e.features[0]; if (f) setTimeout(() => PIC.place(f.properties.i), 30); });""" + h[m.end():]
    sub("<span class=\"sw dot\" style=\"background:' + P.sch[1] + ';box-shadow:0 0 0 1px ' + P.halo + '\"></span>Stock exchanges <span", "<span class=\"sw dot\" style=\"background:' + LAWRED() + ';box-shadow:0 0 0 1px ' + P.halo + '\"></span>Laws and rulings <span")
    # the opening view is centred on the Atlantic, so that the Americas, Europe and Africa are all in sight on the globe
    sub("center: [14, 22]", "center: [-38, 30]", count=3)
    # 5. panels, history and start-up
    sub("let RESTORE = false;\n", JS + "\nlet RESTORE = false;\n")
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
