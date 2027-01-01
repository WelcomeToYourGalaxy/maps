/* ---------- space law: one box for the whole picture, the network, and a page for each law and each body ---------- */
const LW = D.law, LAWS = LW.laws, LBOD = LW.bod, LFAM = LW.fams, LPT = LW.pts;
const MONEY = D.money || [], MONOF = {}; MONEY.forEach((s) => s[2].forEach((r) => { if (r[4]) (MONOF[r[4]] = MONOF[r[4]] || []).push([s[0], r]); }));
function monCard(k) {   // the money and contracts lines on a body's card
  const l = MONOF[k]; if (!l) return "";
  return '<div class="hp-h">Money and Contracts</div>' + l.map(([s, r]) => '<div class="mon-c"><a href="' + esc(r[3]) + '" target="_blank" rel="noopener">' + esc(r[2]) + '</a> ' + esc(r[1] ? r[1] : s) + '</div>').join("");
}
const LID = {}; LAWS.forEach((x, i) => { LID[x.id] = i; x.i = i; x.in = []; });
LAWS.forEach((x) => x.rel.forEach((r) => LAWS[LID[r[0]]].in.push([x.i, r[1]])));
const LBK = Object.keys(LBOD); LBK.forEach((k) => { LBOD[k].laws = LAWS.filter((x) => x.by.includes(k)).map((x) => x.i); });
const lawCol = () => (P.light ? "#6d4a3c" : "#dcc3ae");
function dmdIcon() {
  const s = 48, c = 24, d = new Uint8Array(s * s * 4);
  for (let y = 0; y < s; y++) for (let x = 0; x < s; x++) { const q = (Math.abs(x - c) + Math.abs(y - c) - 15) / 1.414, k = (y * s + x) * 4; d[k] = d[k + 1] = d[k + 2] = 255; d[k + 3] = Math.max(0, Math.min(255, Math.round(255 * (0.75 - q / 8)))); }
  return { width: s, height: s, data: d };
}
function addLaws() {
  map.addImage("dmd", dmdIcon(), { sdf: true, pixelRatio: 2 });
  map.addSource("laws", { type: "geojson", data: FC(LPT.map((p, i) => ptF([p[0], p[1]], { i, n: p[2], c: p[3].length, k: 0.8 + Math.min(0.9, Math.sqrt(p[3].length - 1) * 0.16) }))) });
  addL({ id: "laws", type: "symbol", source: "laws", layout: { visibility: "none", "icon-image": "dmd", "icon-allow-overlap": true, "icon-ignore-placement": true, "symbol-sort-key": ["get", "c"], "icon-size": ["interpolate", ["linear"], ["zoom"], 0.5, ["*", 0.72, ["get", "k"]], 5, ["*", 1.05, ["get", "k"]]] },
    paint: { "icon-color": lawCol(), "icon-halo-color": P.halo, "icon-halo-width": 1.3 } });
  map.addSource("lawhi", { type: "geojson", data: FC([]) });
  addL({ id: "lawhi", type: "circle", source: "lawhi", paint: { "circle-radius": 15, "circle-color": P.ln, "circle-opacity": 0.16, "circle-stroke-color": P.ln, "circle-stroke-width": 2.4 } });
  addL({ id: "lawhi-lab", type: "symbol", source: "lawhi", layout: { "text-field": ["get", "n"], "text-font": ["Jost-Regular"], "text-size": 14, "text-offset": [0, -1.7], "text-anchor": "bottom", "text-max-width": 16, "text-allow-overlap": true, "text-ignore-placement": true }, paint: { "text-color": P.ink, "text-halo-color": P.halo, "text-halo-width": 1.8 } });
}
function restyleLaws() { if (!map.getLayer("laws")) return; map.setPaintProperty("laws", "icon-color", lawCol()); map.setPaintProperty("laws", "icon-halo-color", P.halo); map.setPaintProperty("lawhi", "circle-stroke-color", P.ln); map.setPaintProperty("lawhi", "circle-color", P.ln); map.setPaintProperty("lawhi-lab", "text-color", P.ink); map.setPaintProperty("lawhi-lab", "text-halo-color", P.halo); }
function lawTip(i) { const p = LPT[i], n = p[3].length; return '<b>' + esc(p[2]) + '</b><br><span class="mute">' + p[3].slice(0, 5).map((k) => esc(LAWS[k].n) + ", " + LAWS[k].y).join("<br>") + (n > 5 ? '<br>and ' + (n - 5) + ' more' : '') + '<br>Click to read.</span>'; }
const PIC = (function () {
  let hist = [], at = -1, q = "", mq = ""; const mopen = new Set([0]);
  const isOpen = () => !$("#bev").classList.contains("min"), page = () => (at >= 0 ? hist[at].p : null), key = (p) => p.join(":");
  // a page (law, body or place) sits low and short so the map above it stays in view, and the map moves to where the law was made; the list and the network take the middle of the screen
  const isPage = (p) => !!p && (p[0] === "law" || p[0] === "body" || p[0] === "place");
  function show(on) { $("#bev").classList.toggle("min", !on); $("#bevShade").classList.toggle("min", !on || isPage(page())); document.body.classList.toggle("law-page", on && isPage(page())); if (!on) mark(null); sync(); }
  function mark(pt) { const t = pt || null, src = map.getSource("lawhi"); if (src) src.setData(FC(t ? [ptF([t[0], t[1]], { n: t[2] })] : [])); }
  function goTo(pt) {   // centre the place in the part of the map left clear above the page
    const t = pt; mark(pt); if (STORY.f) { TL.free = true; pauseTL(); }
    const wide = window.innerWidth > 820, b = $("#bev").getBoundingClientRect(), pd = pad(), low = Math.max(0, window.innerHeight - b.top);
    map.flyTo({ center: [t[0], t[1]], zoom: Math.max(5.2, Math.min(map.getZoom(), 9)), padding: { left: wide ? pd.left || 0 : 0, right: wide ? pd.right || 0 : 0, top: 20, bottom: Math.min(low, window.innerHeight * 0.7) }, duration: 1600 });
  }
  function sync() {
    const p = isOpen() ? page() : null, m = p && p[0];
    [["#bevBtn", "menu"], ["#webBtn", "web"], ["#monBtn", "money"], ["#bevTabM", "menu"], ["#bevTabW", "web"], ["#bevTabC", "money"]].forEach(([id, k]) => $(id).classList.toggle("on", m === k));
    $("#bevBack").disabled = at <= 0; $("#bevFwd").disabled = at >= hist.length - 1;
  }
  const keep = () => { if (at >= 0 && isOpen()) hist[at].y = $("#bevBody").scrollTop; };
  function go(p) { tip(""); keep(); if (at < 0 || key(hist[at].p) !== key(p)) { hist = hist.slice(0, at + 1); hist.push({ p, y: 0 }); at = hist.length - 1; } show(true); draw(); fly(); }
  function step(d) { if (at + d < 0 || at + d >= hist.length) return; tip(""); keep(); at += d; show(true); draw(); fly(); }
  function fly() { const p = page(); if (!isPage(p)) return mark(null); const t = p[0] === "law" ? LPT[LAWS[p[1]].pt] : p[0] === "place" ? LPT[p[1]] : LBOD[p[1]].ll; if (t) goTo(t); else mark(null); }
  const row = (i, pre, post) => { const x = LAWS[i]; return '<a href="#" class="mi" data-law="' + i + '"><i></i><span>' + (pre ? '<em>' + esc(pre) + '</em> ' : '') + esc(x.n) + (post ? ' <em>' + esc(post) + '</em>' : '') + '</span><u>' + x.y + '</u></a>'; };
  const up = (s) => s.charAt(0).toUpperCase() + s.slice(1);
  function list() {
    const t = q.trim().toLowerCase();
    return LFAM.map((f, fi) => {
      const all = LAWS.filter((x) => x.fam === fi), it = all.filter((x) => !t || (x.n + " " + x.pl + " " + x.y).toLowerCase().includes(t));
      if (t && !it.length) return "";
      return '<div class="lfam"><h4>' + esc(f[0]) + '<span>' + it.length + '</span></h4><div class="mfd">' + esc(f[1]) + '</div>' + it.map((x) => row(x.i)).join("") + '</div>';
    }).join("") || '<div class="bvd">No law matches.</div>';
  }
  function draw() {
    const p = page(), el = $("#bevBody"); if (!p) return; $("#bev").classList.toggle("wide", p[0] === "web");
    if (p[0] === "menu") {
      el.innerHTML = '<div class="bvd">All <b>' + LAWS.length + '</b> treaties, laws, rules and rulings on this map, listed by subject. Click one to read it, and the map moves to where it was made.</div><input id="bevFind" type="search" placeholder="Find a law, country or year" aria-label="Find a law" autocomplete="off"><div id="bevList"></div>';
      const inp = $("#bevFind"), fill = () => { $("#bevList").innerHTML = list(); wire($("#bevList")); }; inp.value = q; inp.addEventListener("input", () => { q = inp.value; fill(); }); fill();
    } else if (p[0] === "web") { WEB.draw(el, p[1] || null); }
    else if (p[0] === "money") drawMoney(el);
    else if (p[0] === "law") {
      const x = LAWS[p[1]];
      let h = '<div class="pg"><h3>' + esc(x.n) + '</h3><div class="lsub">' + esc([x.kind, x.y, x.pl, LW.st[x.st]].join(" \u00b7 ")) + '</div><p>' + esc(x.t) + '</p><div class="lr"><a href="' + esc(x.u) + '" target="_blank" rel="noopener">Read more</a></div>';
      if (x.rel.length || x.in.length) h += '<div class="pgl">How it connects to other laws</div>' + x.rel.map((r) => row(LID[r[0]], up(r[1]))).join("");
      const inc = x.in.map((r) => row(r[0], "", r[1] + " this")).join(""); h += x.in.length > 8 ? '<details><summary>' + x.in.length + ' laws that refer back to it</summary>' + inc + '</details>' : inc;
      if (x.by.length) h += '<div class="pgl">Who made it or works under it</div>' + x.by.map((k) => '<a href="#" class="mi bd" data-lbod="' + k + '"><i></i><span>' + esc(LBOD[k].n) + '</span><u>' + LBOD[k].laws.length + '</u></a>').join("");
      el.innerHTML = h + '</div>'; $$(".pg p", el).forEach(glossify); wire(el);
    } else if (p[0] === "body") {
      const b = LBOD[p[1]];
      el.innerHTML = '<div class="pg"><h3>' + esc(b.n) + '</h3><p>' + esc(b.d) + '</p>' + (b.k ? '<div class="act"><button type="button" data-lcard="' + b.k + '">Open its card on the map</button></div>' : '') + '<div class="pgl">' + (b.laws.length === 1 ? "The law it made or works under" : "The " + b.laws.length + " laws and rulings it made or works under") + '</div>' + b.laws.map((i) => row(i)).join("") + '</div>';
      $$(".pg p", el).forEach(glossify); wire(el);
    } else if (p[0] === "place") {
      const t = LPT[p[1]]; el.innerHTML = '<div class="pg"><h3>' + esc(t[2]) + '</h3><div class="lsub">' + t[3].length + ' of the laws and rulings were made here.</div>' + t[3].map((i) => row(i)).join("") + '</div>'; wire(el);
    }
    el.scrollTop = hist[at].y || 0; sync();
  }
  function wire(root) {
    const on = (sel, f) => $$(sel, root).forEach((a) => a.addEventListener("click", (e) => { e.preventDefault(); f(a.dataset); }));
    on("[data-law]", (d) => go(["law", +d.law])); on("[data-lbod]", (d) => go(["body", d.lbod]));
    on("[data-lcard]", (d) => { show(false); openPlayer(d.lcard, true); });
  }
  function drawMoney(el) {
    el.innerHTML = '<div class="bvd">Who pays for the space industry and what they pay for. Each amount opens its source. A name with a dotted line opens that body\u2019s card on the map.</div><input id="monFind" type="search" placeholder="Find a company, country or contract" aria-label="Find a company, country or contract" autocomplete="off"><div id="monList"></div>';
    const inp = $("#monFind"), fill = () => {
      const t = mq.trim().toLowerCase();
      $("#monList").innerHTML = MONEY.map((s, i) => { const it = s[2].filter((r) => !t || (r[0] + " " + r[1]).toLowerCase().includes(t)); if (!it.length) return "";
        return '<details class="mon"' + (t || mopen.has(i) ? " open" : "") + ' data-ms="' + i + '"><summary>' + esc(s[0]) + '<span>' + it.length + '</span></summary><div class="mfd">' + esc(s[1]) + '</div>' + it.map((r) => '<div class="mr"><span>' + (r[4] ? '<a href="#" class="mk" data-lcard="' + r[4] + '">' + esc(r[0]) + '</a>' : '<b>' + esc(r[0]) + '</b>') + (r[1] ? '<em>' + esc(r[1]) + '</em>' : '') + '</span><a class="ma" href="' + esc(r[3]) + '" target="_blank" rel="noopener" title="Open the source">' + esc(r[2]) + '</a></div>').join("") + '</details>'; }).join("") || '<div class="bvd">Nothing matches.</div>';
      wire($("#monList")); $$("#monList details").forEach((d) => d.addEventListener("toggle", () => { if (d.open) mopen.add(+d.dataset.ms); else if (!mq) mopen.delete(+d.dataset.ms); }));
    };
    inp.value = mq; inp.addEventListener("input", () => { mq = inp.value; fill(); }); fill();
  }
  const open = (m) => { const p = page(); if (isOpen() && p && p[0] === m) show(false); else go([m]); };
  function place(i) { const t = LPT[i]; if (t[3].length === 1) go(["law", t[3][0]]); else go(["place", i]); }
  function start() {
    [["#bevBtn", "menu"], ["#webBtn", "web"], ["#monBtn", "money"]].forEach(([id, m]) => { const b = $(id); b.addEventListener("click", () => open(m)); b.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); open(m); } }); });
    $("#bevTabM").addEventListener("click", () => go(["menu"])); $("#bevTabW").addEventListener("click", () => go(["web"])); $("#bevTabC").addEventListener("click", () => go(["money"]));
    $("#bevBack").addEventListener("click", () => step(-1)); $("#bevFwd").addEventListener("click", () => step(1));
    $("#bevMin").addEventListener("click", () => show(false)); $("#bevShade").addEventListener("click", () => show(false));
    window.addEventListener("keydown", (e) => { if (!isOpen()) return; if (e.key === "Escape") { show(false); tip(""); } if (/^(Escape|Arrow)/.test(e.key) || (e.key === " " && !/INPUT|BUTTON/.test(e.target.tagName))) e.stopPropagation(); }, true);
  }
  return { start, go, place, isOpen, show, law: (i) => go(["law", i]) };
})();
/* the network: each family is a cluster of diamonds, the treaties sit in the middle, and the bodies are circles between them */
const WEB = (function () {
  const W = 1760, H = 930, N = {}, E = [];
  let T = { k: 1, x: 0, y: 0 }, root = null, foc = null, hov = null, seen = "";
  (function layout() {
    const order = ["na", "gr", "mn", "wa", "or", "un", "mo", "cr", "ar", "ex", "ha"], A = { na: 180, gr: 219, ha: 141, mn: 247, ex: 109, wa: 277, ar: 76, or: 309, cr: 47, un: 341, mo: 17 }, c = {};
    c.tr = [W / 2, H / 2]; order.forEach((k) => { const a = A[k] * Math.PI / 180; c[k] = [W / 2 + Math.cos(a) * 690, H / 2 + Math.sin(a) * 368]; });
    LFAM.forEach((f, fi) => { const it = LAWS.filter((x) => x.fam === fi).sort((a, b) => b.big - a.big || a.y - b.y), s = f[2] === "tr" ? 29 : 20, p = c[f[2]];
      it.forEach((x, j) => { const r = s * Math.sqrt(j + 0.4), a = j * 2.39996 + fi; N["l:" + x.i] = { id: "l:" + x.i, x: p[0] + r * Math.cos(a), y: p[1] + r * Math.sin(a), law: x, n: x.n, big: x.big, ties: new Set() }; });
      N["f:" + fi] = { id: "f:" + fi, fam: 1, n: f[0], x: p[0], y: p[1] - s * Math.sqrt(it.length + 0.4) - 19, ties: new Set() }; });
    LBK.forEach((k) => { const ls = LBOD[k].laws.map((i) => N["l:" + i]); let x = 0, y = 0; ls.forEach((l) => { x += l.x; y += l.y; }); x = x / ls.length - W / 2; y = y / ls.length - H / 2;
      const r = Math.hypot(x / 400, y / 205) || 1, g = Math.max(0.72, Math.min(1, r)); N["b:" + k] = { id: "b:" + k, body: k, n: LBOD[k].n, x: W / 2 + x / r * g, y: H / 2 + y / r * g, w: 6 + Math.sqrt(ls.length) * 1.5, ties: new Set() }; });
    const bs = Object.values(N).filter((n) => n.body), ls = Object.values(N).filter((n) => n.law);
    for (let t = 0; t < 260; t++) { bs.forEach((a) => { bs.forEach((b) => { if (a === b) return; const dx = a.x - b.x || 0.1, dy = a.y - b.y || 0.1, d = Math.hypot(dx, dy); if (d < 66) { a.x += dx / d * (66 - d) * 0.25; a.y += dy / d * (66 - d) * 0.25; } });
      ls.forEach((b) => { const dx = a.x - b.x, dy = a.y - b.y, d = Math.hypot(dx, dy) || 1, m = a.w + 22; if (d < m) { a.x += dx / d * (m - d) * 0.5; a.y += dy / d * (m - d) * 0.5; } });
      const rx = (a.x - W / 2) / 120, ry = (a.y - H / 2) / 100, q = Math.hypot(rx, ry) || 1; if (q < 1) { a.x = W / 2 + rx / q * 120; a.y = H / 2 + ry / q * 100; } }); }
    LAWS.forEach((x) => { x.rel.forEach((r) => E.push(["l:" + x.i, "l:" + LID[r[0]], r[1]])); x.by.forEach((k) => E.push(["l:" + x.i, "b:" + k, ""])); });
    E.forEach((e) => { N[e[0]].ties.add(e[1]); N[e[1]].ties.add(e[0]); });
  })();
  const dia = (s) => "M0 " + -s + "L" + s + " 0L0 " + s + "L" + -s + " 0Z";
  function svg() {
    const ln = E.map((e, i) => { const a = N[e[0]], b = N[e[1]], mx = (a.x + b.x) / 2, my = (a.y + b.y) / 2; return '<path class="e' + (e[2] ? "" : " b") + '" data-e="' + i + '" d="M' + a.x.toFixed(1) + " " + a.y.toFixed(1) + "Q" + (mx + (W / 2 - mx) * 0.16 + (b.y - a.y) * 0.05).toFixed(1) + " " + (my + (H / 2 - my) * 0.16 - (b.x - a.x) * 0.05).toFixed(1) + " " + b.x.toFixed(1) + " " + b.y.toFixed(1) + '"/>'; }).join("");
    const nd = Object.values(N).filter((n) => !n.fam).map((n) => { const t = ' data-n="' + n.id + '" transform="translate(' + n.x.toFixed(1) + " " + n.y.toFixed(1) + ')"';
      if (n.body) return '<g class="n"' + t + '><circle r="' + n.w.toFixed(1) + '" fill="#54706f" stroke="#c4d8d6" stroke-width="1.2"/></g>';
      const x = n.law, s = n.big ? 8.6 : 6.4; return '<g class="n"' + t + '><path d="' + dia(s + 4) + '" fill="transparent"/><path d="' + dia(s) + '" fill="#d9c9b3" stroke="#0b1011" stroke-width="0.8"/></g>'; }).join("");
    return '<svg xmlns="http://www.w3.org/2000/svg" aria-label="Network of space laws and the bodies behind them"><g id="wG"><g>' + ln + '</g><g>' + nd + '</g></g><g id="wL"></g></svg>';
  }
  const box = () => root.getBoundingClientRect();
  function fit() { const b = box(), k = Math.max(0.36, Math.min(b.width / (W - 20), b.height / (H + 20))); T = { k, x: (b.width - W * k) / 2, y: (b.height - H * k) / 2 + 10 }; }
  function paint() { $("#wG", root).setAttribute("transform", "translate(" + T.x + " " + T.y + ") scale(" + T.k + ")"); labels(); }
  function labels() {
    const b = box(), act = hov || foc, near = act ? N[act].ties : null, done = [], out = [], q = seen.trim().toLowerCase();
    const pts = Object.values(N).filter((n) => !n.fam).map((n) => { const x = n.x * T.k + T.x, y = n.y * T.k + T.y, r = (n.body ? n.w : 6) * T.k; return [x - r, y - r, x + r, y + r, n.id]; });
    const it = Object.values(N).map((n) => { const hit = q && !n.fam && n.n.toLowerCase().includes(q); let pr = n.fam ? 12 : n.body ? 2 + Math.min(1, n.ties.size / 60) : n.big ? 2.4 + Math.min(1.4, n.ties.size / 20) : T.k > 1.15 ? 1 : 0;
      if (act) pr = n.id === act ? 9 : near.has(n.id) ? 7 + n.ties.size / 200 : n.fam ? 12 : 0; if (hit) pr = 8; return [pr, n]; }).filter((x) => x[0] > 0).sort((a, c) => c[0] - a[0]);
    for (const [, n] of it) {
      const x = n.x * T.k + T.x, y = n.y * T.k + T.y; if (x < -40 || y < -10 || x > b.width + 40 || y > b.height + 10) continue;
      let s = n.n; if (n.law) s = s.replace(/^United States and /, "US and ").replace(/^United States: /, "US: ").replace(/^United Kingdom: /, "UK: ").replace(/^European Union: /, "EU: "); if (s.length > 42 && n.id !== act) s = s.slice(0, 40).replace(/[ ,]+\S*$/, "") + "\u2026";
      const fs = n.fam ? 13.5 : 11.5, w = s.length * fs * 0.5 + 6, r = (n.body ? n.w : n.fam ? 0 : n.big ? 9 : 7) * T.k; let pos = null;
      const spots = n.fam ? [[0, 0, "middle"]] : [[r + 4, 4, "start"], [-r - 4, 4, "end"], [0, r + 13, "middle"], [0, -r - 5, "middle"]];
      for (const clear of n.fam || act ? [false] : n.law && T.k < 1 ? [true, false] : [true]) { if (pos) break; for (const [dx, dy, an] of spots) {
        const x0 = an === "start" ? x + dx : an === "end" ? x + dx - w : x - w / 2, R = [x0, y + dy - fs, x0 + w, y + dy + 3]; if (!n.fam && (R[0] < 2 || R[2] > b.width - 2 || R[1] < 2)) continue; if (clear && pts.some((o) => o[4] !== n.id && R[0] < o[2] && R[2] > o[0] && R[1] + 3 < o[3] && R[3] - 3 > o[1])) continue;
        if (!done.some((o) => R[0] < o[2] && R[2] > o[0] && R[1] < o[3] && R[3] > o[1])) { pos = [x + dx, y + dy, an]; done.push(R); break; } } }
      if (pos) out.push('<text class="lab' + (n.fam ? " fam" : n.body ? " bod" : "") + '" x="' + pos[0].toFixed(1) + '" y="' + pos[1].toFixed(1) + '" text-anchor="' + pos[2] + '">' + esc(s) + '</text>');
    }
    $("#wL", root).innerHTML = out.join("");
  }
  function light() {
    const act = hov || foc, q = seen.trim().toLowerCase(), hot = new Set(); if (act) { hot.add(act); N[act].ties.forEach((k) => hot.add(k)); } else if (q) Object.values(N).forEach((n) => { if (!n.fam && n.n.toLowerCase().includes(q)) hot.add(n.id); });
    root.classList.toggle("foc", hot.size > 0);
    $$(".n", root).forEach((g) => g.classList.toggle("hot", hot.has(g.dataset.n))); $$(".e", root).forEach((g) => { const e = E[+g.dataset.e]; g.classList.toggle("hot", !!act && (e[0] === act || e[1] === act)); }); labels();
  }
  function ntip(id, x, y) {
    const n = N[id]; let h = '<b>' + esc(n.n) + '</b><br><span class="mute">';
    if (n.law) { const l = n.law; h += esc(l.y + " \u00b7 " + l.pl + " \u00b7 " + LW.st[l.st]) + l.rel.map((r) => '<br>' + esc(r[1].charAt(0).toUpperCase() + r[1].slice(1) + " " + LAWS[LID[r[0]]].n)).join("") + (l.in.length ? '<br>' + l.in.length + (l.in.length === 1 ? " law refers" : " laws refer") + ' back to it' : ''); }
    else h += "Made or works under " + n.ties.size + (n.ties.size === 1 ? " of these laws" : " of these laws and rulings"); tip(h + '<br>Click to read.</span>', x, y);
  }
  function zoom(f, cx, cy) { const b = box(); cx = cx == null ? b.width / 2 : cx; cy = cy == null ? b.height / 2 : cy; const k = Math.max(0.3, Math.min(6, T.k * f)); T.x = cx - (cx - T.x) * k / T.k; T.y = cy - (cy - T.y) * k / T.k; T.k = k; paint(); }
  function draw(el, f) {
    const k = (b) => '<span class="k"><svg viewBox="-9 -9 18 18">' + b + '</svg>';
    el.innerHTML = '<div id="webCtl"><input id="webFind" type="search" placeholder="Find a law or body" aria-label="Find a law or body" autocomplete="off">' + k('<path d="' + dia(7) + '" fill="#d9c9b3"/>') + 'Law or ruling</span>' + k('<circle r="6.5" fill="#54706f" stroke="#c4d8d6" stroke-width="1.5"/>') + 'Body that made it or works under it</span></div>' +
      '<div id="web">' + svg() + '<div id="webZoom"><button type="button" data-z="1.4" title="Zoom in" aria-label="Zoom in">+</button><button type="button" data-z="0.714" title="Zoom out" aria-label="Zoom out">\u2212</button><button type="button" data-z="0" title="See all of it" aria-label="See all of it">\u2922</button></div></div><div class="webnote">Hover to trace what a law or body is tied to, and click to read about it. Scroll to zoom in and out, and drag to move. More names appear as you zoom in.</div>';
    root = $("#web"); hov = null; const first = !draw.t; if (first) fit(); else T = draw.t; if (f !== draw.f) { foc = f; draw.f = f; if (f) { seen = ""; fit(); } } if (!f) foc = null;
    const inp = $("#webFind"); inp.value = seen; inp.addEventListener("input", () => { seen = inp.value; foc = null; light(); });
    $$("#webZoom button").forEach((b) => b.addEventListener("click", () => { if (+b.dataset.z) zoom(+b.dataset.z); else { foc = null; seen = inp.value = ""; fit(); paint(); light(); } draw.t = T; }));
    root.addEventListener("wheel", (e) => { e.preventDefault(); const b = box(); 
      const px = e.deltaY * (e.deltaMode === 1 ? 28 : e.deltaMode === 2 ? 400 : 1), d = Math.max(-140, Math.min(140, px));   // a mouse wheel sends about 100 a notch, a trackpad many small steps, a pinch very small ones
      zoom(Math.exp(-d * (e.ctrlKey ? 0.022 : 0.0052)), e.clientX - b.left, e.clientY - b.top); draw.t = T; }, { passive: false });
    const pt = new Map(); let moved = 0, d0 = 0;
    root.addEventListener("pointerdown", (e) => { if (e.target.closest("#webZoom")) return; pt.set(e.pointerId, [e.clientX, e.clientY]); if (pt.size === 1) moved = 0; d0 = 0; });
    root.addEventListener("pointermove", (e) => {
      if (pt.has(e.pointerId)) { const o = pt.get(e.pointerId), dx = e.clientX - o[0], dy = e.clientY - o[1]; moved += Math.abs(dx) + Math.abs(dy); pt.set(e.pointerId, [e.clientX, e.clientY]);
        if (pt.size === 1) { if (moved > 4) { if (!root.classList.contains("drag")) { root.classList.add("drag"); try { root.setPointerCapture(e.pointerId); } catch (x) {} tip(""); } T.x += dx; T.y += dy; paint(); } }
        else { const v = [...pt.values()], d = Math.hypot(v[0][0] - v[1][0], v[0][1] - v[1][1]), b = box(); if (d0) zoom(d / d0, (v[0][0] + v[1][0]) / 2 - b.left, (v[0][1] + v[1][1]) / 2 - b.top); d0 = d; }
        draw.t = T; if (moved > 4) return; }
      const g = e.target.closest && e.target.closest(".n"), id = g ? g.dataset.n : null; if (id !== hov) { hov = id; light(); } if (id && e.pointerType !== "touch") ntip(id, e.clientX, e.clientY); else tip(""); });
    const end = (e) => { pt.delete(e.pointerId); d0 = 0; setTimeout(() => root && root.classList.remove("drag"), 0); }; root.addEventListener("pointerup", end); root.addEventListener("pointercancel", end);
    root.addEventListener("pointerleave", () => { tip(""); if (hov) { hov = null; light(); } });
    root.addEventListener("click", (e) => { const g = e.target.closest(".n"); if (moved > 4) return; if (!g) { if (foc && !e.target.closest("#webZoom")) { foc = null; light(); } return; } const id = g.dataset.n; draw.t = T; PIC.go(id[0] === "l" ? ["law", +id.slice(2)] : ["body", id.slice(2)]); });
    paint(); light(); draw.t = T;
  }
  window.addEventListener("resize", () => { if (root && root.isConnected && PIC.isOpen()) { fit(); paint(); draw.t = T; } });
  return { draw, N, E };
})();
