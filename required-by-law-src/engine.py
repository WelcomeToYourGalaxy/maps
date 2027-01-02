# -*- coding: utf-8 -*-
"""Changes made to the shared story-map engine (taken from stock_market.html) for Required by Law.
1. The On the map box narrows when it is folded away.
2. Bodies are drawn at their own coordinates, never fanned in a ring around a city.
3. A data series may be a list of named classes (labs), with its own colours (cols).
4. The law layer: one dot for each place, red when the place holds a red entry.
5. One box in the middle of the map for the whole picture, the people, and a page for each rule and each person, with back and forward buttons.
6. The people: a small figure at the place each person worked from. Figures too close to tell apart are shown as one, standing at one of the true places, with a number.
7. The chapter and slide boxes keep clear of the How the Parts Connect box."""

CSS = r'''
<style id="law-css">
body.story-on.leg-view #rcol:has(#legBox.min){width:min(310px,calc(100vw - 24px))}
#rcol #legBox.min{align-self:flex-end;width:178px;max-width:100%;padding:7px 10px 7px 12px}
#rcol #legBox.min .bh{margin-bottom:0}
@media (max-width:820px){#chapBox,#chapBox.in{transform:none!important;width:auto}}
@media (min-width:821px){
body.story-on #chapBox{--w:max(min(560px,100% - 390px),min(760px,100% - 656px));width:calc(var(--w));left:max(50%,calc(366px + var(--w) / 2))}
#rcol:has(#slide.on){width:min(594px,calc(100vw - 372px))}
#rcol:has(#slide.mini){width:230px}
}
#topc{position:fixed;z-index:960;top:12px;left:50%;transform:translateX(-50%);display:flex;flex-wrap:wrap;justify-content:center;gap:6px;width:max-content;max-width:calc(100vw - 24px)}
#topc .pb{position:relative;padding:8px 15px;font-size:13.4px;cursor:pointer;white-space:nowrap;letter-spacing:.2px}
#topc .pb:hover{border-color:var(--accent-hi);color:#fff}
#topc #rd{position:relative;top:auto;left:auto;bottom:auto;transform:none;padding:4px 6px;display:none}
body.story-on #topc #rd:not(.none){display:flex}
@media (min-width:821px) and (max-width:1330px){#topc .pb{padding:7px 9px;font-size:12.2px}#topc #rd{padding:2px 4px}}
@media (min-width:821px) and (max-width:1160px){body.story-on #topc{max-width:390px}#chapBox{margin-top:36px}}
.btnrow{flex-wrap:nowrap;gap:5px}
.btnrow .card{white-space:nowrap;padding:7px 10px;font-size:12.4px}
@media (max-width:560px){.btnrow{flex-wrap:wrap;justify-content:flex-end}}
#bevBtn.on,#pplBtn.on,#ctyBtn.on{border-color:var(--accent-hi);color:#f0ece4}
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
#bevBody .pg{padding:2px 0 2px}
#bev.pgv{width:min(620px,calc(100vw - 20px));height:auto;max-height:min(640px,calc(100vh - 250px))}
#bev.pgv #bevBody{flex:0 1 auto}
#bevShade.pgv{display:none}
body:has(#bev.pgv:not(.min)) #chapBox{visibility:hidden}
.rb{display:inline-flex;gap:2px;align-items:flex-end;margin-right:8px;transform:translateY(1px)}
.rb s{display:block;width:3px;height:9px;background:#d8d2c4;text-decoration:none}
.rb s.o{opacity:.2}
.rchs{margin:2px 0 9px}
.rch{display:flex;gap:7px;align-items:center;font-size:12.6px;line-height:1.3;padding:2.5px 0;cursor:pointer;color:#e6e1ea}
.rch input{margin:0;flex:none}
.rch .rb{margin-right:0;flex:none}
.rch em{font-style:normal;margin-left:auto;color:var(--mute);font-size:11.4px}
#legBody .rchs{margin:0 0 9px 22px}
#bevBody .pg h3{margin:0 0 4px;font-size:21px;font-weight:400;color:#f0ece4;line-height:1.25}
#bevBody .pg .who{font-size:14px;line-height:1.58;color:#e6e1ea;margin:6px 0 12px}
#bevBody .pg .pgh{font-size:10px;letter-spacing:.8px;text-transform:uppercase;color:var(--accent-hi);margin:12px 0 2px}
#bevBody .pg .note{font-size:11.6px;color:var(--mute);line-height:1.45;margin-top:10px}
#bevBody .pg .pgl{font-size:12.4px;color:var(--mute);margin:12px 0 3px}
#bevBody .pg .lw{border:0;padding:0}
#bevBody .pg .lw h4{font-size:21px;margin:2px 0 4px}
#bevBody .pg .lw .lsub a{color:inherit;text-decoration:underline;text-decoration-color:var(--line);text-underline-offset:2px}
.lw .lsub a:hover{color:#f0ece4}
.lw .lsub{font-size:12px;margin-bottom:8px}
#bevBody .pg .wr p{font-size:14.4px;line-height:1.62;color:#e6e1ea;margin:0 0 11px}
#bevBody .pg .wr a{color:#f0ece4}
#bevBody .pg .lw .lr{font-size:12px;margin-top:12px}
#bevBody .pg a.mi{margin-left:0}
@media (max-width:820px){#bev{width:calc(100vw - 12px);height:calc(100vh - 12px);max-height:none}#bev.pgv{width:calc(100vw - 12px);max-height:62vh}#topc{top:auto;bottom:92px}.btnrow .pb{order:-1}}
.lw{border-top:1px solid var(--line2);padding:9px 0 8px;scroll-margin-top:46px}
.lw:first-of-type{border-top:0}
.lw h4{margin:0 0 2px;font-size:15px;font-weight:400;color:#f0ece4;line-height:1.3}
.lw.red h4{color:#f6c9c5}
.lw.hit{box-shadow:inset 3px 0 0 var(--accent-hi);padding-left:9px}
.lw .lsub{font-size:11.2px;color:var(--mute);margin:0 0 5px}
.pr a{color:#f0ece4}
.lw .lr{font-size:11.2px;color:var(--mute);margin-top:6px}
.lw .lr ul{margin:5px 0 9px;padding-left:16px;line-height:1.5}
.lw .lr li span{opacity:.8}
.pr{font-size:12.8px;line-height:1.5;color:#e6e1ea;border-top:1px solid var(--line2);padding:6px 0}
.pr b{font-weight:400;color:#f6c9c5}
#info table.srs{border-collapse:collapse;width:100%;font-size:12.6px;margin:10px 0 6px}
#info table.srs th{text-align:left;font-weight:600;color:var(--mute);border-bottom:1px solid var(--line);padding:4px 10px 5px 0}
#info table.srs td{vertical-align:top;padding:6px 10px 6px 0;border-bottom:1px solid rgba(255,255,255,.06)}
#info table.srs td:last-child{text-align:right;white-space:nowrap}
</style>'''

HTML = '''<div id="topc"><div id="bevBtn" class="card pb" role="button" tabindex="0" title="Every legal regime on the map, by family">The whole picture</div><div id="pplBtn" class="card pb" role="button" tabindex="0" title="The people who shaped the regimes in red">The people</div><div id="ctyBtn" class="card pb" role="button" tabindex="0" title="How this law works in each country">The countries</div></div>
<div id="bevShade" class="min"></div>
<div id="bev" class="card min" role="dialog" aria-label="The whole picture, the people and the countries"><div class="bvh"><button id="bevBack" type="button" title="Back" aria-label="Back">&#8592;</button><button id="bevFwd" type="button" title="Forward" aria-label="Forward">&#8594;</button>
<button id="bevTabM" class="tab" type="button">The whole picture</button><button id="bevTabP" class="tab" type="button">The people</button><button id="bevTabC" class="tab" type="button">The countries</button><span class="sp"></span><button id="bevMin" type="button" title="Close" aria-label="Close">&times;</button></div>
<div id="bevBody" class="scroll"></div></div>
<div id="rcol">'''

JS = r'''
/* ---------- one box in the middle of the map: the list of every regime, the people, the countries, and a page for each of them ---------- */
const MENU = D.menu;
function ensureHi() {
  if (!map.getSource("lawhi")) {
    map.addSource("lawhi", { type: "geojson", data: FC([]) });
    map.addLayer({ id: "lawhi", type: "circle", source: "lawhi", paint: { "circle-radius": 13, "circle-color": "rgba(0,0,0,0)", "circle-stroke-color": P.halo, "circle-stroke-width": 2.4, "circle-stroke-opacity": 0.95 } });
  }
}
function hiAt(ll) { try { ensureHi(); map.getSource("lawhi").setData(FC(ll.map((p) => ptF(p)))); } catch (e) {} }
function lawHi(sites) { hiAt(sites.map((s) => [D.pts[s][0], D.pts[s][1]])); }
/* the filter by reach: 3 much of the world, 2 several countries or a world market, 1 mostly its own country. One setting for the list, the dots and the people. */
window.RCH = (function () {
  const on = { 1: true, 2: true, 3: true }, LAB = { 3: "Reach much of the world", 2: "Reach several countries or a world market", 1: "Stay mostly in their own country" };
  const has = (i) => on[MENU.inst[i].k], all = () => on[1] && on[2] && on[3];
  const bars = (k) => '<span class="rb" title="' + LAB[k] + '"><s></s><s' + (k < 2 ? ' class="o"' : '') + '></s><s' + (k < 3 ? ' class="o"' : '') + '></s></span>';
  const boxes = () => '<div class="rchs">' + [3, 2, 1].filter((k) => MENU.inst.some((x) => x.k === k)).map((k) => '<label class="rch"><input type="checkbox" data-rch="' + k + '"' + (on[k] ? " checked" : "") + '>' + bars(k) + '<span>' + LAB[k] + '</span><em>' + MENU.inst.filter((x) => x.k === k).length + '</em></label>').join("") + '</div>';
  const one = (i) => { const it = MENU.inst[i]; return '<span style="color:' + (it.f ? "#f0b8b4" : "#c9cfc9") + '">' + (it.f ? "● " : "○ ") + esc(it.n) + ' <span class="mute">' + it.y + '</span></span><br>'; };
  function points() {
    return { type: "FeatureCollection", features: D.pts.map((p, i) => [p, i, p[5].filter(has)]).filter((x) => x[2].length).map(([p, i, ids]) => {
      const same = ids.length === p[5].length, red = ids.filter((j) => MENU.inst[j].f).length;
      return { type: "Feature", geometry: { type: "Point", coordinates: [p[0], p[1]] }, properties: { n: p[2], i: i, r: red ? 1 : 0, s: same ? p[4] : Math.min(1, 0.22 + 0.11 * (ids.length - 1)),
        h: same ? p[3] : "<b>" + esc(p[2]) + "</b><br>" + ids.slice(0, 6).map(one).join("") + (ids.length > 6 ? '<span class="mute">and ' + (ids.length - 6) + ' more</span><br>' : "") } };
    }) };
  }
  function set(k, v) { on[k] = v; $$("[data-rch]").forEach((c) => { c.checked = on[c.dataset.rch]; });
    if (map.getSource("schools")) map.getSource("schools").setData(points()); PPL.draw(true); PIC.refresh(); }
  function wire(root) { $$("[data-rch]", root).forEach((c) => c.addEventListener("change", () => set(+c.dataset.rch, c.checked))); }
  return { has, all, bars, boxes, points, set, wire, person: (i) => all() || MENU.people[i].r.some((r) => has(r[0])) };
})();
/* the people: one small figure for each place, merged on screen only while two places are too close to tell apart */
window.PPL = (function () {
  const NUMS = new Set(); let only = null, lastZ = null;
  function icon(n) {
    const k = 2, W = 34, H = 34, c = document.createElement("canvas"); c.width = W * k; c.height = H * k; const g = c.getContext("2d"); g.scale(k, k);
    const body = P.light ? "#3c3f4a" : "#262a35", line = P.light ? "#f4f1ea" : P.ln;
    g.lineJoin = "round"; g.beginPath(); g.moveTo(17, 32.5); g.lineTo(12.6, 26.6); g.arc(17, 16.5, 11, 1.98, 1.16, false); g.lineTo(17, 32.5); g.closePath();
    g.fillStyle = body; g.fill(); g.lineWidth = 1.3; g.strokeStyle = line; g.stroke();
    g.fillStyle = line; g.beginPath(); g.arc(17, 13.2, 3.1, 0, 7); g.fill();
    g.beginPath(); g.moveTo(11.2, 22.6); g.bezierCurveTo(11.4, 18.4, 14, 17.5, 17, 17.5); g.bezierCurveTo(20, 17.5, 22.6, 18.4, 22.8, 22.6); g.closePath(); g.fill();
    if (n > 1) { const t = String(n), w = n > 99 ? 16 : n > 9 ? 13 : 10.5; g.beginPath(); g.roundRect(34 - w - .6, 1, w, 10.5, 5.2); g.fillStyle = line; g.fill(); g.strokeStyle = body; g.lineWidth = 1; g.stroke();
      g.fillStyle = body; g.font = "600 8.6px Marcellus, Georgia, serif"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(t, 34 - w / 2 - .6, 6.6); }
    return g.getImageData(0, 0, W * k, H * k);
  }
  function need(n) { const id = "ppl-" + n; if (!NUMS.has(n)) { NUMS.add(n); if (!map.hasImage(id)) map.addImage(id, icon(n), { pixelRatio: 2 }); } return id; }
  function group(z) {
    const S0 = 512 * Math.pow(2, z), px = (q) => { const r = Math.sin(q[1] * Math.PI / 180); return [(q[0] + 180) / 360 * S0, (0.5 - Math.log((1 + r) / (1 - r)) / (4 * Math.PI)) * S0]; };
    const items = D.ppts.map((q, i) => ({ i: i, q: q, m: q[3].filter((x) => (!only || only.has(x)) && RCH.person(x)) })).filter((x) => x.m.length).sort((a, b) => b.m.length - a.m.length), out = [];
    items.forEach((x) => { const p = px(x.q), g = out.find((o) => Math.hypot(o.p[0] - p[0], o.p[1] - p[1]) < 25); if (g) g.k.push(x); else out.push({ p: p, q: x.q, k: [x] }); });
    return FC(out.map((o) => { const ids = [].concat(...o.k.map((x) => x.m)); return ptF([o.q[0], o.q[1]], { n: ids.length, img: need(ids.length), k: o.k.map((x) => x.i).join("."), one: ids.length === 1 ? ids[0] : -1,
      lab: ids.length === 1 ? MENU.people[ids[0]].n : ids.length + " people", at: o.k.length === 1 ? "At " + o.q[2] : "At " + o.k.length + " places close together" }); }));
  }
  function draw(force) { if (!map.getSource("people")) return; const z = Math.round(map.getZoom() * 2) / 2; if (!force && z === lastZ) return; lastZ = z; map.getSource("people").setData(group(z)); }
  function add() {
    map.addSource("people", { type: "geojson", data: FC([]) });
    addL({ id: "people", type: "symbol", source: "people", layout: { "icon-image": ["get", "img"], "icon-anchor": "bottom", "icon-offset": [0, 1.5], "icon-size": ["interpolate", ["linear"], ["zoom"], 0, 0.66, 4, 0.82, 8, 1], "icon-allow-overlap": true, "icon-ignore-placement": true, "symbol-sort-key": ["get", "n"] } });
    map.on("zoom", () => draw(false));
    map.on("click", "people", (e) => { const f = e.features && e.features[0]; if (!f) return; const p = f.properties; setTimeout(() => { if (p.one >= 0) PIC.go(["person", p.one]); else PIC.go(["group", p.k]); }, 30); });
    draw(true);
  }
  function step(s) { only = null; if (s && s.in && s.in.length) { only = new Set(); s.in.forEach((i) => MENU.people.forEach((q, k) => { if (q.r.some((r) => r[0] === i)) only.add(k); })); } draw(true); }
  function theme() { NUMS.forEach((n) => { const id = "ppl-" + n; if (map.hasImage(id)) map.updateImage(id, icon(n)); }); }
  return { add, step, theme, draw };
})();
window.PIC = (function () {
  let hist = [], at = -1, cur = null;
  const find = { menu: "", people: "", countries: "" }, LIST = { menu: 1, people: 1, countries: 1 };
  const cname = (n) => (n === "Turkiye" ? "Türkiye" : n === "Cote d'Ivoire" ? "Côte d’Ivoire" : n), BYC = {}; MENU.inst.forEach((x, i) => { x.cs.forEach((c) => { (BYC[c] = BYC[c] || []).push(i); }); });
  const plain = (t) => t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/’/g, "'").toLowerCase();
  const isOpen = () => !$("#bev").classList.contains("min");
  const key = (p) => p.join(":");
  const page = () => (at >= 0 ? hist[at].p : null);
  function show(open) { $("#bev").classList.toggle("min", !open); $("#bevShade").classList.toggle("min", !open); if (!open) ctyHi(null); sync(); }
  function ctyHi(n) { try { if (!map.getLayer("cty-pick")) { if (!n) return; map.addLayer({ id: "cty-pick", type: "line", source: "bounds", paint: { "line-color": P.halo, "line-width": 2.2, "line-opacity": 0.95 } }, map.getLayer("schools") ? "schools" : undefined); } map.setFilter("cty-pick", ["==", ["get", "iso3"], n ? CTY[n].iso : ""]); map.setPaintProperty("cty-pick", "line-color", P.halo); } catch (e) {} }
  function sync() { const p = isOpen() ? page() : null;
    $("#bevBtn").classList.toggle("on", !!p && p[0] === "menu"); $("#pplBtn").classList.toggle("on", !!p && p[0] === "people"); $("#ctyBtn").classList.toggle("on", !!p && p[0] === "countries"); $("#bevTabC").classList.toggle("on", !!p && p[0] === "countries");
    $("#bevTabM").classList.toggle("on", !!p && p[0] === "menu"); $("#bevTabP").classList.toggle("on", !!p && p[0] === "people");
    $("#bevBack").disabled = at <= 0; $("#bevFwd").disabled = at >= hist.length - 1; }
  function go(p) {
    tip(null);
    if (at >= 0 && isOpen()) hist[at].y = $("#bevBody").scrollTop;
    if (at < 0 || key(hist[at].p) !== key(p)) { hist = hist.slice(0, at + 1); hist.push({ p: p, y: 0 }); at = hist.length - 1; }
    show(true); draw();
  }
  function step(d) { if (at + d < 0 || at + d >= hist.length) return; hist[at].y = $("#bevBody").scrollTop; at += d; draw(); }
  const row = (i) => { const it = MENU.inst[i]; return '<a href="#" class="mi' + (it.f ? " red" : "") + (cur && it.c === cur ? " cur" : "") + '" data-law="' + i + '"><i></i><span>' + esc(it.n) + '</span><u>' + bars(it.k) + it.y + '</u></a>'; };
  const bars = RCH.bars; let fill = null;
  function menuList() {
    const q = find.menu.trim().toLowerCase();
    return MENU.fams.map((f) => {
      const items = f.items.filter((i) => RCH.has(i) && (!q || MENU.inst[i].n.toLowerCase().indexOf(q) >= 0)); if (!items.length) return "";
      const nr = items.filter((i) => MENU.inst[i].f).length;
      return '<details' + ((q || (cur && f.ch.indexOf(cur) >= 0)) ? " open" : "") + '><summary>' + esc(f.n) + '<span>' + items.length + ' · <i>' + nr + ' red</i></span></summary><div class="mfd">' + esc(f.d) + '</div>' + items.map(row).join("") + '</details>';
    }).join("") || '<div class="bvd">No regime matches.</div>';
  }
  function peopleList() {
    const q = find.people.trim().toLowerCase();
    return MENU.porder.filter((i) => RCH.person(i)).filter((i) => !q || MENU.people[i].n.toLowerCase().indexOf(q) >= 0).map((i) => { const p = MENU.people[i];
      return '<a href="#" class="pp" data-person="' + i + '"><span>' + esc(p.n) + '<small>' + esc(p.s) + '</small></span><u>' + p.r.length + (p.r.length === 1 ? " law" : " laws") + '</u></a>'; }).join("") || '<div class="bvd">No name matches.</div>';
  }
  let hov = null;
  function hover(n) { if (n === hov || !map.getLayer("cty-hov")) return; hov = n; map.setFilter("cty-hov", ["==", ["get", "iso3"], n ? CTY[n].iso : ""]); }
  const ctyTip = (n) => { const k = (BYC[n] || []).length; return '<b>' + esc(cname(n)) + '</b><br><span class="mute">' + (k ? "Its laws are part of " + k + (k === 1 ? " regime" : " regimes") + " on the map. " : "") + 'Click to read how this law works here</span>'; };
  function countryList() {
    const q = plain(find.countries.trim());
    return D.regions.map((r) => { const ns = Object.keys(CTY).filter((n) => CTY[n].r === r.k && (!q || plain(cname(n)).indexOf(q) >= 0)).sort((a, b) => cname(a).localeCompare(cname(b))); if (!ns.length) return "";
      return '<details' + (q ? " open" : "") + '><summary>' + esc(r.n) + '<span>' + ns.length + '</span></summary>' + ns.map((n) => { const k = (BYC[n] || []).filter(RCH.has).length; return '<a href="#" class="mi" data-country="' + esc(n) + '"><span>' + esc(cname(n)) + '</span><u>' + (k ? k + (k === 1 ? " regime" : " regimes") : "") + '</u></a>'; }).join("") + '</details>'; }).join("") || '<div class="bvd">No country matches.</div>';
  }
  function draw() {
    const p = page(), el = $("#bevBody"); fill = null; if (!p) return;
    let h = "";
    if (LIST[p[0]]) {
      const m = p[0];
      h = '<div class="bvd">' + (m === "menu"
        ? 'Every legal regime on the map, in ' + MENU.fams.length + ' families: <b>' + MENU.inst.length + '</b> in all, <b style="color:#f0b8b4">' + MENU.inst.filter((x) => x.f).length + ' in red</b>, which are those whose stated reason has not held up. Untick a box to hide those regimes, here and on the map.'
        : m === "countries" ? 'How this law works in <b>' + Object.keys(D.cw).length + '</b> countries and territories. Each page opens with the whole of it: company law, land and resources, work, tax and foreign investors, courts, and where the balance lies. The particulars that weigh most follow, and then the regimes on the map that laws or rulings of that country are part of. A click inside a border on the map opens the same page.'
        : '<b>' + MENU.people.length + '</b> people who shaped the regimes in red: judges who wrote a ruling, legislators who sponsored a statute, heads of government who signed it, and those who pushed it through. Only people behind laws still at work are here. Click a name to read who they are.') +
        '</div>' + (m === "menu" ? RCH.boxes() : "") + '<input id="bevFind" type="search" placeholder="Find by name" aria-label="Find by name"><div id="bevList"></div>';
      el.innerHTML = h; const inp = $("#bevFind"); inp.value = find[m];
      RCH.wire(el); fill = () => { $("#bevList").innerHTML = m === "menu" ? menuList() : m === "people" ? peopleList() : countryList(); wire($("#bevList")); };
      inp.addEventListener("input", () => { find[m] = inp.value; fill(); }); fill();
    } else if (p[0] === "law") {
      const it = MENU.inst[p[1]], others = D.pts[it.s][5].filter((i) => i !== p[1]);
      h = '<div class="pg">' + it.h +
        (others.length ? '<div class="pgl">Other regimes that took shape at this place</div>' + others.map(row).join("") : "") + '</div>';
      el.innerHTML = h; wire(el);
    } else if (p[0] === "person") {
      const q = MENU.people[p[1]];
      h = '<div class="pg"><h3>' + esc(q.n) + '</h3><div class="who">' + esc(q.w) + '</div>';
      [...new Set(q.r.map((r) => r[0]))].forEach((i) => { h += '<div class="pr"><a href="#" data-law="' + i + '"><b>' + esc(MENU.inst[i].n) + '</b></a>' + q.r.filter((r) => r[0] === i).map((r) => '<br>' + esc(r[1][0]) + ' <span class="mute">' + r[1][1] + '</span>. ' + esc(r[1][2]) + '.').join("") + '</div>'; });
      h += '<div class="note">Being named says that this person made, sought, signed or ruled on that law, in a public role and on the public record. It does not say that the person broke any law.</div></div>';
      el.innerHTML = h; wire(el);
    } else if (p[0] === "place") {
      const pt = D.pts[p[1]], f0 = pt[5].filter(RCH.has), v = f0.length ? f0 : pt[5];
      h = '<div class="pg"><h3>' + esc(pt[2]) + '</h3><div class="bvd">' + v.length + ' of the regimes ' + (RCH.all() ? '' : 'in the filter ') + 'took shape at this place.</div>' + v.map(row).join("") + '</div>';
      el.innerHTML = h; wire(el);
    }
    else if (p[0] === "country") {
      const n = p[1], all = (BYC[n] || []).slice().sort((a, b) => MENU.inst[b].f - MENU.inst[a].f || MENU.inst[a].y - MENU.inst[b].y), f0 = all.filter(RCH.has), v = f0.length ? f0 : all, own = CTY[n].players;
      h = '<div class="pg"><h3>' + esc(cname(n)) + '</h3><div class="wr">' + D.cw[n].map((t) => '<p>' + esc(t) + '</p>').join("") + '</div>' +
        (v.length ? '<div class="pgl">Regimes on the map that a law or ruling made here is part of</div>' + v.map(row).join("") : '<div class="pgl">None of the laws named on the regime pages was made here. Many of those regimes apply here all the same, as the account above tells.</div>') +
        (own.length ? '<div class="pgl">Organisations here</div><div class="chips">' + own.map((k) => plChip(k)).join("") + '</div>' : "") + '</div>';
      el.innerHTML = h; wire(el); $$("[data-pl]", el).forEach((a) => a.addEventListener("click", () => { show(false); openPlayer(a.dataset.pl, true); }));
    }
    else if (p[0] === "group") {
      const ks = p[1].split("."); let n = 0; ks.forEach((k) => { n += D.ppts[+k][3].length; });
      h = '<div class="pg"><h3>' + n + ' people</h3>' + ks.map((k) => { const q = D.ppts[+k]; return '<div class="pgl">At ' + esc(q[2]) + '</div>' + q[3].map((i) => '<a href="#" class="pp" data-person="' + i + '"><span>' + esc(MENU.people[i].n) + '<small>' + esc(MENU.people[i].s) + '</small></span></a>').join(""); }).join("") + '</div>';
      el.innerHTML = h; wire(el);
    }
    const pv = !LIST[p[0]]; ctyHi(p[0] === "country" ? p[1] : null); $("#bev").classList.toggle("pgv", pv); $("#bevShade").classList.toggle("pgv", pv);
    el.scrollTop = hist[at].y || 0; sync(); if (pv) focus(p);
  }
  /* the box stands in the centre, and the map moves by itself so that the place of the open page shows just above it */
  function focus(p) {
    let ll, z = 4.2;
    if (p[0] === "law") { const q = D.pts[MENU.inst[p[1]].s]; ll = [q[0], q[1]]; }
    else if (p[0] === "place") { const q = D.pts[p[1]]; ll = [q[0], q[1]]; }
    else if (p[0] === "country") { ll = CEN[CTY[p[1]].iso]; z = 3.2; }
    else { const q = p[0] === "person" ? D.ppts[MENU.people[p[1]].pp] : D.ppts[+p[1].split(".")[0]]; ll = [q[0], q[1]]; if (p[0] === "person") z = 7; }
    hiAt(p[0] === "country" || !ll ? [] : p[0] === "law" ? MENU.inst[p[1]].q : [ll]);
    if (TL.playing) $("#tlPlay").click();   /* the story waits while a page is open */
    if (window.innerWidth <= 820) { $("#key").classList.add("min"); $("#toggleKey").textContent = "+"; }
    if (!ll) return;
    const r = $("#bev").getBoundingClientRect(), W = window.innerWidth, H = window.innerHeight, cx = r.left + r.width / 2, y = Math.max(r.top - 26, r.top / 2 + 22);
    map.flyTo({ center: ll, zoom: p[0] === "person" || p[0] === "country" ? z : Math.max(Math.min(map.getZoom(), 7), z), padding: { left: Math.max(0, 2 * cx - W), right: Math.max(0, W - 2 * cx), top: 0, bottom: Math.max(0, H - 2 * y) }, duration: 1400, essential: true });
  }
  function wire(root) {
    $$("[data-law]", root).forEach((a) => a.addEventListener("click", (e) => { e.preventDefault(); go(["law", +a.dataset.law]); }));
    $$("[data-person]", root).forEach((a) => a.addEventListener("click", (e) => { e.preventDefault(); go(["person", +a.dataset.person]); }));
    $$("[data-country]", root).forEach((a) => a.addEventListener("click", (e) => { e.preventDefault(); go(["country", a.dataset.country]); }));
    $$("[data-flow]", root).forEach((a) => a.addEventListener("click", (e) => { e.preventDefault(); show(false); openFlow(a.dataset.flow, true, true); }));
  }
  function open(m) { const p = page(); if (isOpen() && p && p[0] === m) show(false); else go([m]); }
  function place(si) { const pt = D.pts[si]; if (!pt) return; if (pt[5].length === 1) go(["law", pt[5][0]]); else { const v = pt[5].filter(RCH.has); if (v.length === 1) go(["law", v[0]]); else go(["place", si]); } }
  function start() {
    /* on a phone the two buttons join the row of buttons, since the top of the screen holds the title */
    if (window.innerWidth <= 820) { const r = $(".btnrow"); r.prepend($("#bevBtn"), $("#pplBtn"), $("#ctyBtn")); }
    [["#bevBtn", "menu"], ["#pplBtn", "people"], ["#ctyBtn", "countries"]].forEach(([id, m]) => { const b = $(id); const f = () => open(m);
      b.addEventListener("click", f); b.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); f(); } }); });
    $("#bevTabM").addEventListener("click", () => go(["menu"])); $("#bevTabP").addEventListener("click", () => go(["people"])); $("#bevTabC").addEventListener("click", () => go(["countries"]));
    $("#bevBack").addEventListener("click", () => step(-1)); $("#bevFwd").addEventListener("click", () => step(1));
    $("#bevMin").addEventListener("click", () => show(false)); $("#bevShade").addEventListener("click", () => show(false));
    document.addEventListener("keydown", (e) => { if (e.key === "Escape" && isOpen()) show(false); });
  }
  function light(id) { cur = id; }
  return { refresh: () => { if (fill && isOpen()) fill(); }, start, light, open, go, place, show, isOpen, law: (i) => go(["law", i]), person: (i) => go(["person", i]), country: (n) => go(["country", n]), hover, ctyTip };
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
    # the read-aloud control sits beside the two buttons, and is shown only while the story is open
    m = re.search(r'<div id="rd" class="card">.*?</span></div>\n', h, flags=re.S); assert m
    rd = m.group(0).strip(); h = h[:m.start()] + h[m.end():]
    sub('The countries</div></div>\n<div id="bevShade"', 'The countries</div>' + rd + '</div>\n<div id="bevShade"')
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
    h = h[:a] + "function schoolHtml(p) {\n  return (p.h || '<b>' + esc(p.n || \"Legal regime\") + '</b>') + '<br><span class=\"mute\">Click to read</span>';\n}\n" + h[b:]
    m = re.search(r"""map\.on\("click", "schools".*?, 30\); \}\);""", h, flags=re.S); assert m
    h = h[:m.start()] + """map.on("click", "schools", (e) => { if (map.getLayer("people") && map.queryRenderedFeatures(e.point, { layers: ["people"] }).length) return; const f = e.features && e.features[0]; if (f) setTimeout(() => PIC.place(f.properties.i), 30); });""" + h[m.end():]
    sub("<span class=\"sw dot\" style=\"background:' + P.sch[1] + ';box-shadow:0 0 0 1px ' + P.halo + '\"></span>Stock exchanges <span", "<span class=\"sw dot\" style=\"background:' + LAWRED() + ';box-shadow:0 0 0 1px ' + P.halo + '\"></span>Legal regimes <span")
    # the opening view is centred on the Atlantic, so that the Americas, Europe and Africa are all in sight on the globe
    sub("center: [14, 22]", "center: [-38, 30]", count=3)
    sub('const hoverable = ["players", "arcs-hit", "ex", "ex-story", "arcs-now", "dots", "ba", "schools"];', 'const hoverable = ["people", "players", "arcs-hit", "ex", "ex-story", "arcs-now", "dots", "ba", "schools"];')
    sub('({ players: 0, schools: 1,', '({ people: -1, players: 0, schools: 1,')
    sub("""if (f.layer.id === "players") tip('<b>'""", """if (f.layer.id === "people") tip('<b>' + esc(p.lab) + '</b><br><span class="mute">' + esc(p.at) + '</span>', oe.clientX, oe.clientY);\n    else if (f.layer.id === "players") tip('<b>'""")
    sub("""    tip(null);\n    if (fs.length) {\n      const f = fs[0], p = f.properties;\n      if (f.layer.id === "players")""", """    tip(null);\n    if (map.getLayer("people") && map.getLayoutProperty("people", "visibility") !== "none" && map.queryRenderedFeatures(e.point, { layers: ["people"] }).length) return;\n    if (fs.length) {\n      const f = fs[0], p = f.properties;\n      if (f.layer.id === "players")""")
    sub('vis("ex", S.ex); vis("schools", S.schools);', 'vis("ex", S.ex); vis("people", S.people); vis("schools", S.schools);')
    # a slide's place labels sit under the point, because the figure of a person stands above it
    sub('"text-size": 11.5, "text-offset": [0, -1.1], "text-anchor": "bottom", "text-optional": true }', '"text-size": 11.5, "text-offset": [0, 0.75], "text-anchor": "top", "text-optional": true }', count=h.count('"text-size": 11.5, "text-offset": [0, -1.1], "text-anchor": "bottom", "text-optional": true }'))
    sub("const S = { flows: true, players: true,", "const S = { people: true, flows: false, players: true,")
    sub('  setPlayers(); paintOverview(); if (S.noNames) applyNames();', '  PPL.theme(); setPlayers(); paintOverview(); if (S.noNames) applyNames();')
    sub('  STEPDATA.net = s.net ? s.net.k : null;\n', '  STEPDATA.net = s.net ? s.net.k : null; PPL.step(s);\n')
    sub('  hideChap(); clearStepArt(); map.getSource("arcsPast").setData(FC([]));', '  hideChap(); clearStepArt(); PPL.step(null); map.getSource("arcsPast").setData(FC([]));')
    sub("""  h += '<label class="chk"><input type="checkbox" data-lay="ex"'""", """  h += '<label class="chk"><input type="checkbox" data-lay="people"' + (S.people ? " checked" : "") + '><svg width="13" height="14" viewBox="0 0 13 14" style="flex:none" aria-hidden="true"><circle cx="6.5" cy="3.6" r="2.9" fill="currentColor"/><path d="M1 14c0-4 2-6.2 5.5-6.2S12 10 12 14z" fill="currentColor"/></svg>People <span class="n" style="margin-left:auto">' + MENU.people.length + '</span></label>' +\n    '<div class="desc">Each person behind a law in one of the red regimes, at the place where they worked at the time. A number means several people in one building, or in places too close to tell apart until you zoom in. Click a figure to read who they are.</div>';\n  h += '<label class="chk"><input type="checkbox" data-lay="ex"'""")
    i = h.index('data-lay="schools"'); j = h.index("\n", h.index('<div class="desc">', i)); line = h[i:j]; assert line.rstrip().endswith(";"), line[-80:]
    h = h[:j] + "\n  if (GIGA) h += RCH.boxes();" + h[j:]
    sub('  $$("#legBody [data-lay]").forEach(', '  RCH.wire($("#legBody")); $$("#legBody [data-lay]").forEach(')
    # 5. panels, history and start-up; a click on a country opens its page in the same box
    a = h.index("function openCountry(name, fly) {"); b = h.index("\n}\n", a) + 3
    h = h[:a] + "function openCountry(name, fly) { if (CTY[name] && D.cw[name]) { closeDet(); PIC.country(name); } }\n" + h[b:]
    sub("let RESTORE = false;\n", JS + "\nlet RESTORE = false;\n")
    sub("  addLayers(); buildKey(); buildTr(); buildLeg(); wireMap(); wireOverlays(); navDraw(); thrInit(); wireRD();", "  addLayers(); buildKey(); buildTr(); buildLeg(); wireMap(); PPL.add(); wireOverlays(); navDraw(); thrInit(); wireRD(); PIC.start();")
    sub("  STORY.f = f; STORY.steps = f.steps; TL.seg = -1; TL.t = 0; lastPaint = \"\";", "  STORY.f = f; STORY.steps = f.steps; TL.seg = -1; TL.t = 0; lastPaint = \"\"; PIC.light(f.id);")
    sub("$(\"#det\").classList.remove(\"open\"); S.sel = null; if (wasEssay", "$(\"#det\").classList.remove(\"open\"); S.sel = null; lawHi([]); if (wasEssay")
    # no essays in this round: the counts and the empty library heading are left out
    sub(" + \" documented records · \" + ESS.length + \" reference essays\")", " + \" documented records\")")
    sub("'<details><summary>Reference Essays (' + ESS.length + ')</summary>' + ESS.map((m) => ixRow([m.title, \"m\", m.id, \"essay \" + (m.i + 1)])).join(\"\") + '</details></details>';", "'</details>';")
    m = re.search(r"  h \+= '<div class=\"psec\">Reference library: .*?</div>';\n", h, flags=re.S); assert m
    h = h[:m.start()] + h[m.end():]
    # the highlighted bodies of a slide stay visible on data slides

    # 7. organisations are small buildings, never circles, so that they cannot be taken for the dots of the rules
    sub('function diamondIcon() {', 'function buildingIcon() {\n  const s = 48, c = document.createElement("canvas"); c.width = c.height = s; const g = c.getContext("2d");\n'
        '  g.fillStyle = "#fff"; g.beginPath(); g.moveTo(24, 5); g.lineTo(43, 16); g.lineTo(43, 20); g.lineTo(5, 20); g.lineTo(5, 16); g.closePath(); g.fill();\n'
        '  [9, 21, 33].forEach((x) => g.fillRect(x, 22, 6, 13)); g.fillRect(7, 35, 34, 3); g.fillRect(4, 39, 40, 5);\n'
        '  return { width: s, height: s, data: new Uint8Array(g.getImageData(0, 0, s, s).data.buffer) }; }\nfunction diamondIcon() {')
    sub('map.addImage("dia", diamondIcon(), { sdf: true });', 'map.addImage("dia", diamondIcon(), { sdf: true }); map.addImage("bld", buildingIcon(), { sdf: true });')
    a = h.index('  addL({ id: "players", type: "circle"'); b = h.index('  addL({ id: "players-lab"', a)
    bl = lambda i, f, k, col, halo, w: '  addL({ id: "%s", type: "symbol", source: "players",%s layout: { "icon-image": "bld", "icon-size": ["interpolate", ["linear"], ["zoom"], 1, %s, 6, %s, 10, %s], "icon-allow-overlap": true, "icon-ignore-placement": true },\n    paint: { "icon-color": %s, "icon-halo-color": %s, "icon-halo-width": %s } });\n' % ((i, f) + k + (col, halo, w))
    none = ' filter: ["in", ["get", "k"], ["literal", []]],'
    h = h[:a] + bl("players", "", (".36", ".46", ".56"), '["get", "c"]', "P.halo", "1.4") + bl("players-hi", none, (".62", ".74", ".84"), '"#ffffff"', '"rgba(10,12,10,0.8)"', "1.2") + bl("players-top", none, (".44", ".54", ".62"), '["get", "c"]', '"rgba(10,12,10,0.9)"', "1") + h[b:]
    sub('  map.setPaintProperty("players", "circle-stroke-color", P.halo);\n  map.setPaintProperty("players-hi", "circle-stroke-color", "#ffffff");', '  map.setPaintProperty("players", "icon-halo-color", P.halo);')
    sub('<span class="sw dot" style="background:\' + P.p[0] + \'"></span>Organisations', '<span class="sw bld" style="background:\' + P.p[0] + \'"></span>Organisations')
    sub('<span class="sw dot\' + (t[0] === "fp" || t[0] === "mill" ? " ring2" : "") + \'"', '<span class="sw bld"')
    h = h.replace('<i class="sw dot" style="background:\' + typeCol(', '<i class="sw bld" style="background:\' + typeCol(')
    m = re.search(r"    '<label class=\"chk sub2\"><input type=\"checkbox\" data-lay=\"bigOnly\"'.*?\n.*?</div>' ;", h); assert m
    h = h[:m.start()] + "    '';" + h[m.end():]
    svg = "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 48 48'%3E%3Cpath d='M24 4 44 16v4H4v-4zM9 22h6v13H9zM21 22h6v13h-6zM33 22h6v13h-6zM7 35h34v3H7zM4 39h40v6H4z'/%3E%3C/svg%3E\")"
    i = h.index("</style>"); h = h[:i] + "\n.sw.bld,.chip i.bld{width:13px;height:13px;border-radius:0;box-shadow:none;-webkit-mask:" + svg + " center/contain no-repeat;mask:" + svg + " center/contain no-repeat;filter:brightness(2.1)}\n" + h[i:]
    return h
