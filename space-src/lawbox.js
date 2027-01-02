/* ---------- space law: one box for the whole picture, the network, and a page for each law and each body ---------- */
const LW = D.law, LAWS = LW.laws, LBOD = LW.bod, LFAM = LW.fams, LPT = LW.pts;
const MONEY = D.money || [], MONOF = {}; MONEY.forEach((s) => s[2].forEach((r) => { if (r[4]) (MONOF[r[4]] = MONOF[r[4]] || []).push([s[0], r]); }));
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
  let hist = [], at = -1, q = "", mq = "", scopeOn = false, lawPan = window.innerWidth > 820; const mopen = new Set();
  const isOpen = () => !$("#bev").classList.contains("min"), page = () => (at >= 0 ? hist[at].p : null), key = (p) => p.join(":");
  // every page opens in the middle of the screen; for a law, body or place the map behind it moves so that the spot shows in the clear strip above the box
  const isPage = (p) => !!p && (p[0] === "law" || p[0] === "body" || p[0] === "place");
  function show(on) { $("#bev").classList.toggle("min", !on); $("#bevShade").classList.toggle("min", !on || isPage(page())); document.body.classList.toggle("law-page", on && isPage(page())); if (!on) mark(null); sync(); }
  function mark(pt) { const t = pt || null, src = map.getSource("lawhi"); if (src) src.setData(FC(t ? [ptF([t[0], t[1]], { n: t[2] })] : [])); }
  function goTo(pt) { mark(pt); if (STORY.f) { TL.free = true; pauseTL(); } snap([pt[0], pt[1]], 8.5, $("#bev")); }
  function sync() {
    const p = isOpen() ? page() : null, m = p && p[0];
    [["#bevBtn", "menu"], ["#webBtn", "web"], ["#monBtn", "money"], ["#bevTabM", "menu"], ["#bevTabW", "web"], ["#bevTabC", "money"]].forEach(([id, k]) => $(id).classList.toggle("on", m === k));
    $("#bevBack").disabled = at <= 0; $("#bevFwd").disabled = at >= hist.length - 1;
  }
  const keep = () => { if (at >= 0 && isOpen()) hist[at].y = $("#bevBody").scrollTop; };
  function go(p) { tip(""); keep(); if (at < 0 || key(hist[at].p) !== key(p)) { hist = hist.slice(0, at + 1); hist.push({ p, y: 0 }); at = hist.length - 1; } show(true); draw(); fly(); }
  function step(d) { if (at + d < 0 || at + d >= hist.length) return; tip(""); keep(); at += d; show(true); draw(); fly(); }
  function fly() { const p = page(); if (!isPage(p)) return mark(null); const t = p[0] === "law" ? LPT[LAWS[p[1]].pt] : p[0] === "place" ? LPT[p[1]] : LBOD[p[1]].ll; if (t) goTo(t); else mark(null); }
  const row = (i, pre, post) => { const x = LAWS[i]; return '<a href="#" class="mi" data-law="' + i + '">' + WEB.ic(x) + '<span>' + (pre ? '<em>' + esc(pre) + '</em> ' : '') + esc(x.n) + (post ? ' <em>' + esc(post) + '</em>' : '') + '</span><u>' + x.y + '</u></a>'; };
  const up = (s) => s.charAt(0).toUpperCase() + s.slice(1);
  function list() {
    const t = q.trim().toLowerCase();
    return LFAM.map((f, fi) => {
      const all = LAWS.filter((x) => x.fam === fi), it = all.filter((x) => WEB.lawOn(x) && (!t || (x.n + " " + x.pl + " " + x.y).toLowerCase().includes(t)));
      if (!it.length) return "";
      return '<div class="lfam"><h4>' + esc(f[0]) + '<span>' + it.length + '</span></h4><div class="mfd">' + esc(f[1]) + '</div>' + it.map((x) => row(x.i)).join("") + '</div>';
    }).join("") || '<div class="bvd">No law matches. Clear the filters or the search to see them all.</div>';
  }
  function draw() {
    const p = page(), el = $("#bevBody"); if (!p) return; $("#bev").classList.toggle("wide", p[0] === "web"); $("#bev").classList.toggle("menu", p[0] === "menu"); $("#bev").classList.toggle("mon", p[0] === "money");
    if (p[0] === "menu") {
      el.innerHTML = '<details id="lawScope"' + (scopeOn ? " open" : "") + '><summary>Scope: what this list covers, and how much of the field that is</summary><div class="lsc scroll">' + LW.scope + '</div></details>' +
        '<div id="lawCtl"><input id="bevFind" type="search" placeholder="Find a law, country or year" aria-label="Find a law" autocomplete="off"><button type="button" id="lawFB">Filters</button><span id="lawN"></span></div>' +
        '<div id="lawRow"><div id="lawF" class="wfp scroll"></div><div id="bevList" class="scroll"></div></div>';
      const inp = $("#bevFind"), fill = () => { const L = $("#bevList"); L.innerHTML = list(); wire(L); const n = $$("a.mi", L).length; $("#lawN").textContent = n === LAWS.length ? "All " + LAWS.length + " laws, rules and rulings" : n + " of " + LAWS.length + " shown"; };
      const side = (on) => { lawPan = on; $("#lawRow").classList.toggle("nof", !on); $("#lawFB").classList.toggle("on", on); };
      inp.value = q; inp.addEventListener("input", () => { q = inp.value; fill(); }); WEB.panel($("#lawF"), fill); fill(); side(lawPan); $("#lawFB").addEventListener("click", () => side(!lawPan));
      const sc = $("#lawScope"); sc.addEventListener("toggle", () => { scopeOn = sc.open; });
    } else if (p[0] === "web") { WEB.draw(el, p[1] || null); }
    else if (p[0] === "money") drawMoney(el);
    else if (p[0] === "law") {
      const x = LAWS[p[1]], lr = (i, t) => '<a href="#" class="rw" data-law="' + i + '"><b>' + esc(LAWS[i].n) + '</b><span>' + esc(t) + '</span></a>';
      const out = x.rel.map((r) => lr(LID[r[0]], "This " + r[1] + " it")), inc = x.in.map((r) => lr(r[0], up(r[1]) + " this"));
      el.innerHTML = cardHtml(x.kind, LSUB[LFAM[x.fam][2]], x.n, facts([["", String(x.y)], ["", esc(LW.st[x.st])], ["made in", esc(x.pl)], ["what it does:", esc(LW.effect.find((t) => t[0] === x.e)[1].toLowerCase())]]) + '<p>' + esc(x.t) + '</p>' +
        (x.edge ? '<div class="edge"><b>Double-edged</b><p><i>What it protects</i>' + esc(x.edge[0]) + '</p><p><i>The door it opens</i>' + esc(x.edge[1]) + '</p></div>' : '') +
        sect("How it connects to other laws", out.concat(inc.length > 8 ? [] : inc)) + (inc.length > 8 ? '<section><details><summary>' + inc.length + ' laws that refer back to it</summary><div class="rows">' + inc.join("") + '</div></details></section>' : '') +
        sect("Who made it, works under it or lobbied on it", x.by.map((k) => '<a href="#" class="rw" data-lbod="' + k + '"><b>' + esc(LBOD[k].n) + '</b><span>' + esc(up((x.why && x.why[k]) || LW.role.find((r) => r[0] === LBOD[k].r)[1])) + '</span></a>')) +
        foot('Source: <a href="' + esc(x.u) + '" target="_blank" rel="noopener">' + esc(host(x.u)) + '</a>', "As of " + LW.asof));
      $$(".cd p", el).forEach(glossify); wire(el);
    } else if (p[0] === "body") {
      const b = LBOD[p[1]], rl = LW.role.find((r) => r[0] === b.r)[1];
      el.innerHTML = cardHtml(rl, LROC[b.r], b.n, '<p>' + esc(b.d) + '</p>' + sect(b.laws.length === 1 ? "The law it is tied to" : "The " + b.laws.length + " laws and rulings it is tied to", b.laws.map((i) => '<a href="#" class="rw" data-law="' + i + '"><b>' + esc(LAWS[i].n) + '</b><span>' + esc((LAWS[i].why && up(LAWS[i].why[p[1]] || "")) || String(LAWS[i].y)) + '</span></a>')) +
        (b.k ? foot('<a href="#" data-lcard="' + b.k + '">Open its card on the map</a>', "") : ""));
      $$(".cd p", el).forEach(glossify); wire(el);
    } else if (p[0] === "place") {
      const t = LPT[p[1]]; el.innerHTML = cardHtml("Where laws are made", "", t[2], sect(t[3].length + " of the laws and rulings were made here", t[3].map((i) => '<a href="#" class="rw" data-law="' + i + '"><b>' + esc(LAWS[i].n) + '</b><span>' + LAWS[i].y + '</span></a>'))); wire(el);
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
  return { start, go, place, isOpen, show, law: (i) => go(["law", i]), scope: () => { scopeOn = true; go(["menu"]); $("#lawScope").open = true; $("#bevBody").scrollTop = 0; } };
})();
/* the network: each subject is a cluster of marks, the treaties sit in the middle, and the bodies are circles between them. A second view shows only the bodies, in a ring, joined where they share a law */
const LSHAPE = { tr: (s) => "M0 " + -s + "L" + s + " 0L0 " + s + "L" + -s + " 0Z", un: (s) => "M" + [0, 1, 2, 3, 4, 5].map((i) => (Math.cos(i * Math.PI / 3) * s).toFixed(2) + " " + (Math.sin(i * Math.PI / 3) * s).toFixed(2)).join("L") + "Z",
  la: (s) => { const a = s * 0.8; return "M" + -a + " " + -a + "H" + a + "V" + a + "H" + -a + "Z"; }, rg: (s) => "M0 " + -s + "L" + s * 0.95 + " " + s * 0.75 + "H" + -s * 0.95 + "Z", or: (s) => "M0 " + s + "L" + s * 0.95 + " " + -s * 0.75 + "H" + -s * 0.95 + "Z",
  ju: (s) => "M" + [0, 1, 2, 3, 4].map((i) => (Math.sin(i * 1.2566) * s).toFixed(2) + " " + (-Math.cos(i * 1.2566) * s).toFixed(2)).join("L") + "Z", ag: (s) => { const a = s * 0.36, b = s * 0.98; return "M" + -a + " " + -b + "H" + a + "V" + -a + "H" + b + "V" + a + "H" + a + "V" + b + "H" + -a + "V" + a + "H" + -b + "V" + -a + "H" + -a + "Z"; },
  ex: (s) => "M" + [0, 1, 2, 3, 4, 5, 6, 7].map((i) => { const r = i % 2 ? s * 0.45 : s * 1.1, a = i * Math.PI / 4; return (Math.sin(a) * r).toFixed(2) + " " + (-Math.cos(a) * r).toFixed(2); }).join("L") + "Z" };
const LSUB = { tr: "#dccdb8", un: "#8db4cf", na: "#a3b394", mo: "#c795a8", or: "#7488c4", cr: "#79b8ab", ha: "#c98a84", ar: "#a05252", ex: "#8f78b0", gr: "#5f8760", mn: "#bdb0d2", wa: "#6f9aa0" };
const LBRC = { int: "#f2eee6", leg: "#6ea3d8", exe: "#d0716b", jud: "#a884dc", exp: "#7fb890" }, LROC = { int: "#c9c2b6", gov: "#5f8a86", leg: "#6c93c4", reg: "#b06a72", age: "#8fa07c", cou: "#9a80c0", com: "#8a6a5c", mil: "#8f4747", lob: "#b583a6", sch: "#7fa3a0" };
const WEB = (function () {
  const W = 1540, H = 1010, N = {}, E = [], Y0 = Math.min(...LAWS.map((x) => x.y)), Y1 = Math.max(...LAWS.map((x) => x.y));
  const fresh = () => ({ sub: new Set(), form: new Set(), branch: new Set(), role: new Set(), tie: new Set(), tier: "", st: "", eff: "", y0: Y0, y1: Y1 });
  let F = fresh(), MODE = "all", T = { k: 1, x: 0, y: 0 }, root = null, foc = null, hov = null, seen = "", VN = [], VE = [], VT = {}, panel = window.innerWidth > 820;
  const STF = { f: (s) => s === "f", p: (s) => s === "d" || s === "w" || s === "s", n: (s) => s === "n", r: (s) => s === "r", e: (s) => s === "e" };
  const lawOn = (x, skip) => (skip === "sub" || !F.sub.has(LFAM[x.fam][2])) && (skip === "form" || !F.form.has(x.f)) && (skip === "branch" || !F.branch.has(x.b)) && (skip === "tie" || !F.tie.has(x.by.length ? "tied" : "free")) &&
    (skip === "tier" || !F.tier || x.r === F.tier) && (skip === "st" || !F.st || STF[F.st](x.st)) && (skip === "eff" || !F.eff || x.e === F.eff) && x.y >= F.y0 && x.y <= F.y1;
  (function layout() {
    const order = ["na", "gr", "mn", "wa", "or", "un", "mo", "cr", "ar", "ex", "ha"], A = { na: 180, gr: 219, ha: 141, mn: 247, ex: 109, wa: 277, ar: 76, or: 309, cr: 47, un: 341, mo: 17 }, c = {};
    c.tr = [W / 2, H / 2]; order.forEach((k) => { const a = A[k] * Math.PI / 180; c[k] = [W / 2 + Math.cos(a) * 570, H / 2 + Math.sin(a) * 405]; });
    LFAM.forEach((f, fi) => { const it = LAWS.filter((x) => x.fam === fi).sort((a, b) => b.big - a.big || a.y - b.y), s = f[2] === "tr" ? 32 : 25, p = c[f[2]];
      it.forEach((x, j) => { const r = s * Math.sqrt(j + 0.4), a = j * 2.39996 + fi; N["l:" + x.i] = { id: "l:" + x.i, x: p[0] + r * Math.cos(a), y: p[1] + r * Math.sin(a), law: x, n: x.n, big: x.big }; });
      N["f:" + fi] = { id: "f:" + fi, fam: 1, fi, n: f[0], x: p[0], y: p[1] - s * Math.sqrt(it.length + 0.4) - 19 }; });
    LBK.forEach((k) => { const ls = LBOD[k].laws.map((i) => N["l:" + i]); let x = 0, y = 0; ls.forEach((l) => { x += l.x; y += l.y; }); x = x / ls.length - W / 2; y = y / ls.length - H / 2;
      const r = Math.hypot(x / 330, y / 235) || 1, g = Math.max(0.72, Math.min(1, r)); N["b:" + k] = { id: "b:" + k, body: k, n: LBOD[k].n, x: W / 2 + x / r * g, y: H / 2 + y / r * g, w: 6 + Math.sqrt(ls.length) * 1.5 }; });
    const bs = Object.values(N).filter((n) => n.body), ls = Object.values(N).filter((n) => n.law);
    for (let t = 0; t < 260; t++) { bs.forEach((a) => { bs.forEach((b) => { if (a === b) return; const dx = a.x - b.x || 0.1, dy = a.y - b.y || 0.1, d = Math.hypot(dx, dy); if (d < 66) { a.x += dx / d * (66 - d) * 0.25; a.y += dy / d * (66 - d) * 0.25; } });
      ls.forEach((b) => { const dx = a.x - b.x, dy = a.y - b.y, d = Math.hypot(dx, dy) || 1, m = a.w + 22; if (d < m) { a.x += dx / d * (m - d) * 0.5; a.y += dy / d * (m - d) * 0.5; } });
      const rx = (a.x - W / 2) / 120, ry = (a.y - H / 2) / 100, q = Math.hypot(rx, ry) || 1; if (q < 1) { a.x = W / 2 + rx / q * 120; a.y = H / 2 + ry / q * 100; } }); }
    const ro = LW.role.map((r) => r[0]), ring = bs.slice().sort((a, b) => ro.indexOf(LBOD[a.body].r) - ro.indexOf(LBOD[b.body].r) || LBOD[b.body].laws.length - LBOD[a.body].laws.length);
    ring.forEach((n, i) => { const a = -Math.PI / 2 + i / ring.length * 2 * Math.PI; n.x2 = W / 2 + Math.cos(a) * 500; n.y2 = H / 2 + Math.sin(a) * 420; });
    LAWS.forEach((x) => { x.rel.forEach((r) => E.push(["l:" + x.i, "l:" + LID[r[0]], r[1], 1])); x.by.forEach((k) => E.push(["l:" + x.i, "b:" + k, "", 1])); });
  })();
  const px = (n) => (MODE === "bodies" && n.body ? n.x2 : n.x), py = (n) => (MODE === "bodies" && n.body ? n.y2 : n.y), pw = (n) => (MODE === "bodies" ? 9 + Math.sqrt(n.c || 1) * 4.2 : n.w);
  function view() {   // what is on screen under the present filters
    const on = new Set(LAWS.filter((x) => lawOn(x)).map((x) => x.i)), bs = MODE === "laws" ? [] : LBK.filter((k) => !F.role.has(LBOD[k].r)).filter((k) => { const c = LBOD[k].laws.filter((i) => on.has(i)).length; N["b:" + k].c = c; return c; });
    VN = (MODE === "bodies" ? [] : [...on].map((i) => N["l:" + i])).concat(bs.map((k) => N["b:" + k]));
    if (MODE === "bodies") { VE = []; bs.forEach((a, i) => bs.slice(i + 1).forEach((b) => { const c = LBOD[a].laws.filter((l) => on.has(l) && LBOD[b].laws.includes(l)).length; if (c) VE.push(["b:" + a, "b:" + b, "", c]); })); }
    else { const has = new Set(VN.map((n) => n.id)); VE = E.filter((e) => has.has(e[0]) && has.has(e[1])); }
    VT = {}; VN.forEach((n) => { VT[n.id] = new Map(); }); VE.forEach((e) => { VT[e[0]].set(e[1], e[3]); VT[e[1]].set(e[0], e[3]); });
    if (foc && !VT[foc]) foc = null; hov = null;
    return on;
  }
  const fams = () => (MODE === "bodies" ? [] : LFAM.map((f, fi) => N["f:" + fi]).filter((n) => VN.some((v) => v.law && v.law.fam === n.fi)));
  const mark = (x, s, w) => '<path d="' + LSHAPE[x.f](s) + '" fill="' + LSUB[LFAM[x.fam][2]] + '" stroke="' + LBRC[x.b] + '" stroke-width="' + w + '"' + (STF.p(x.st) ? ' stroke-dasharray="2.6 1.7"' : '') + '/>';
  function svg() {
    const ln = VE.map((e, i) => { const a = N[e[0]], b = N[e[1]], ax = px(a), ay = py(a), bx = px(b), by = py(b), mx = (ax + bx) / 2, my = (ay + by) / 2, p = MODE === "bodies" ? 0.55 : 0.16, q = MODE === "bodies" ? 0 : 0.05;
      return '<path class="e' + (e[2] ? "" : " b") + '" data-e="' + i + '"' + (MODE === "bodies" ? ' style="stroke-width:' + (0.8 + e[3] * 0.55).toFixed(1) + 'px;stroke-opacity:' + Math.min(0.75, 0.2 + e[3] * 0.08).toFixed(2) + '"' : '') + ' d="M' + ax.toFixed(1) + " " + ay.toFixed(1) + "Q" + (mx + (W / 2 - mx) * p + (by - ay) * q).toFixed(1) + " " + (my + (H / 2 - my) * p - (bx - ax) * q).toFixed(1) + " " + bx.toFixed(1) + " " + by.toFixed(1) + '"/>'; }).join("");
    const nd = VN.map((n) => { const t = ' data-n="' + n.id + '" transform="translate(' + px(n).toFixed(1) + " " + py(n).toFixed(1) + ')"';
      if (n.body) return '<g class="n"' + t + '><circle r="' + pw(n).toFixed(1) + '" fill="' + LROC[LBOD[n.body].r] + '" stroke="#0b1011" stroke-width="1.4"/></g>';
      const s = n.big ? 11.6 : 9; return '<g class="n"' + t + '><circle r="' + (s + 3) + '" fill="transparent"/>' + mark(n.law, s, 2.1) + '</g>'; }).join("");
    return '<svg xmlns="http://www.w3.org/2000/svg" aria-label="Network of space laws and the bodies behind them"><g id="wG"><g>' + ln + '</g><g>' + nd + '</g></g><g id="wL"></g></svg>';
  }
  const box = () => root.getBoundingClientRect();
  function fit() { const b = box(), k = Math.max(0.3, Math.min(b.width / (W - 20), b.height / (H + 20))); T = { k, x: (b.width - W * k) / 2, y: (b.height - H * k) / 2 + 10 }; }
  function paint() { $("#wG", root).setAttribute("transform", "translate(" + T.x + " " + T.y + ") scale(" + T.k + ")"); labels(); }
  function labels() {
    const b = box(), act = hov || foc, near = act ? VT[act] : null, done = [], out = [], q = seen.trim().toLowerCase();
    const pts = VN.map((n) => { const x = px(n) * T.k + T.x, y = py(n) * T.k + T.y, r = (n.body ? pw(n) : 6.5) * T.k; return [x - r, y - r, x + r, y + r, n.id]; });
    const it = VN.concat(fams()).map((n) => { const hit = q && !n.fam && n.n.toLowerCase().includes(q), ts = n.fam ? 0 : VT[n.id].size; let pr = n.fam ? 12 : n.body ? (MODE === "bodies" ? 5 : 2) + Math.min(1, ts / 60) : n.big ? 2.4 + Math.min(1.4, ts / 20) : T.k > 1.15 ? 1 : 0;
      if (act) pr = n.id === act ? 9 : near.has(n.id) ? 7 + ts / 200 : n.fam ? 12 : 0; if (hit) pr = 8; return [pr, n]; }).filter((x) => x[0] > 0).sort((a, c) => c[0] - a[0]);
    for (const [, n] of it) {
      const x = px(n) * T.k + T.x, y = py(n) * T.k + T.y; if (x < -40 || y < -10 || x > b.width + 40 || y > b.height + 10) continue;
      let s = n.n; if (n.law) s = s.replace(/^United States and /, "US and ").replace(/^United States: /, "US: ").replace(/^United Kingdom: /, "UK: ").replace(/^European Union: /, "EU: "); if (s.length > 42 && n.id !== act) s = s.slice(0, 40).replace(/[ ,]+\S*$/, "") + "\u2026";
      const fs = n.fam ? (b.width < 600 ? 10.6 : 13.5) : 11.5, w = s.length * fs * (n.fam ? 0.56 : 0.5) + 6, r = (n.body ? pw(n) : n.fam ? 0 : n.big ? 9 : 7) * T.k; let pos = null;
      const side = MODE === "bodies" && x < b.width / 2, spots = n.fam ? [[Math.max(w / 2 + 2 - x, Math.min(b.width - w / 2 - 2 - x, 0)), 0, "middle"]] : side ? [[-r - 4, 4, "end"], [0, -r - 5, "middle"], [0, r + 13, "middle"], [r + 4, 4, "start"]] : [[r + 4, 4, "start"], [-r - 4, 4, "end"], [0, r + 13, "middle"], [0, -r - 5, "middle"]];
      for (const clear of n.fam || act ? [false] : n.law && T.k < 1 ? [true, false] : [true]) { if (pos) break; for (const [dx, dy, an] of spots) {
        const x0 = an === "start" ? x + dx : an === "end" ? x + dx - w : x - w / 2, R = [x0, y + dy - fs, x0 + w, y + dy + 3]; if (!n.fam && (R[0] < 2 || R[2] > b.width - 2 || R[1] < 2)) continue; if (clear && pts.some((o) => o[4] !== n.id && R[0] < o[2] && R[2] > o[0] && R[1] + 3 < o[3] && R[3] - 3 > o[1])) continue;
        if (!done.some((o) => R[0] < o[2] && R[2] > o[0] && R[1] < o[3] && R[3] > o[1])) { pos = [x + dx, y + dy, an]; done.push(R); break; } } }
      if (pos) out.push('<text class="lab' + (n.fam ? " fam" : n.body ? " bod" : "") + '" x="' + pos[0].toFixed(1) + '" y="' + pos[1].toFixed(1) + '" text-anchor="' + pos[2] + (n.fam ? '" style="font-size:' + fs + 'px' : '') + '">' + esc(s) + '</text>');
    }
    $("#wL", root).innerHTML = out.join("");
  }
  function light() {
    const act = hov || foc, q = seen.trim().toLowerCase(), hot = new Set(); if (act) { hot.add(act); [...VT[act].keys()].forEach((k) => hot.add(k)); } else if (q) VN.forEach((n) => { if (n.n.toLowerCase().includes(q)) hot.add(n.id); });
    root.classList.toggle("foc", hot.size > 0);
    $$(".n", root).forEach((g) => g.classList.toggle("hot", hot.has(g.dataset.n))); $$(".e", root).forEach((g) => { const e = VE[+g.dataset.e]; g.classList.toggle("hot", !!act && (e[0] === act || e[1] === act)); }); labels();
  }
  const nm = (l, k) => (l.find((x) => x[0] === k) || [])[1];
  function ntip(id, x, y) {
    const n = N[id]; let h = '<b>' + esc(n.n) + '</b><br><span class="mute">';
    if (n.law) { const l = n.law; h += esc(l.y + " \u00b7 " + l.pl + " \u00b7 " + LW.st[l.st]) + '<br>' + esc(nm(LW.form, l.f) + " \u00b7 " + nm(LW.branch, l.b) + " \u00b7 " + nm(LW.effect, l.e)) + l.rel.map((r) => '<br>' + esc(r[1].charAt(0).toUpperCase() + r[1].slice(1) + " " + LAWS[LID[r[0]]].n)).join("") + (l.in.length ? '<br>' + l.in.length + (l.in.length === 1 ? " law refers" : " laws refer") + ' back to it' : ''); }
    else { h += esc(nm(LW.role, LBOD[n.body].r)) + '<br>Tied to ' + n.c + (n.c === 1 ? " of the laws shown" : " of the laws and rulings shown"); if (MODE === "bodies") [...VT[id].entries()].sort((a, b) => b[1] - a[1]).slice(0, 4).forEach(([k, c]) => { h += '<br>' + c + " shared with " + esc(N[k].n); }); }
    tip(h + '<br>Click to read.</span>', x, y);
  }
  function zoom(f, cx, cy) { const b = box(); cx = cx == null ? b.width / 2 : cx; cy = cy == null ? b.height / 2 : cy; const k = Math.max(0.3, Math.min(6, T.k * f)); T.x = cx - (cx - T.x) * k / T.k; T.y = cy - (cy - T.y) * k / T.k; T.k = k; paint(); }
  const sw = (inner) => '<svg viewBox="-9 -9 18 18">' + inner + '</svg>';
  function panelHtml(inList) {   // the filters; the list of laws uses the same ones, without the parts that only the network needs
    const mode = inList ? "laws" : MODE;
    const cnt = (k, f) => LAWS.filter((x) => lawOn(x, k) && f(x)).length, all = LAWS.filter((x) => lawOn(x)), tied = all.filter((x) => x.by.length).length;
    const pick = (g, k, label, ic, n, t) => '<button type="button" class="wf' + (F[g].has(k) ? " off" : "") + '" aria-pressed="' + !F[g].has(k) + '" data-g="' + g + '" data-k="' + k + '"' + (t ? ' title="' + esc(t) + '"' : '') + '>' + ic + '<span>' + esc(label) + '</span><u>' + n + '</u></button>';
    const one = (g, opts) => '<div class="wseg">' + opts.map((o) => '<button type="button" data-o="' + g + '" data-k="' + o[0] + '" class="' + (F[g] === o[0] ? "on" : "") + '"' + (o[2] ? ' title="' + esc(o[2]) + '"' : '') + '>' + esc(o[1]) + (o[0] ? ' <u>' + o[3] + '</u>' : '') + '</button>').join("") + '</div>';
    const sec = (t, d, b) => '<div class="wsec"><h5>' + t + (d ? '<em>' + d + '</em>' : '') + '</h5>' + b + '</div>', laws = mode !== "bodies", bods = mode !== "laws";
    return '<div class="wtop"><b>Filters</b><button type="button" data-clear="1">Clear all</button></div>' +
      sec("Subject", "colour of the mark", LFAM.map((f) => pick("sub", f[2], f[0], sw('<rect x="-6.5" y="-6.5" width="13" height="13" fill="' + LSUB[f[2]] + '"/>'), cnt("sub", (x) => LFAM[x.fam] === f), f[1])).join("")) +
      sec("Type of instrument", "shape", LW.form.map((f) => pick("form", f[0], f[1], sw('<path d="' + LSHAPE[f[0]](7.4) + '" fill="#d8d3c8"/>'), cnt("form", (x) => x.f === f[0]))).join("")) +
      sec("Branch of power", "outline colour", LW.branch.map((f) => pick("branch", f[0], f[1], sw('<circle r="6" fill="none" stroke="' + LBRC[f[0]] + '" stroke-width="3"/>'), cnt("branch", (x) => x.b === f[0]))).join("")) +
      sec("Level", "", one("tier", [["", "All"]].concat(LW.tier.map((t) => [t[0], t[1], "", cnt("tier", (x) => x.r === t[0])])))) +
      sec("Status", (inList ? "as of " : "dashed = pending as of ") + LW.asof, one("st", [["", "All"], ["f", "In force"], ["p", "Pending", "Proposed, still under discussion, or signed and waiting to take effect"], ["n", "Not binding", "Agreed without being binding"], ["r", "Decided", "A ruling, vote or settlement"], ["e", "Ended", "No longer in force"]].map((o) => [o[0], o[1], o[2] || "", o[0] ? cnt("st", (x) => STF[o[0]](x.st)) : 0]))) +
      '<div class="wsec"><h5>Enacted or decided<em><span class="wy0">' + F.y0 + '</span> to <span class="wy1">' + F.y1 + '</span></em></h5><div class="wyr"><i style="left:' + (F.y0 - Y0) / (Y1 - Y0) * 100 + '%;right:' + (Y1 - F.y1) / (Y1 - Y0) * 100 + '%"></i><input type="range" min="' + Y0 + '" max="' + Y1 + '" value="' + F.y0 + '" data-y="y0" aria-label="From year"><input type="range" min="' + Y0 + '" max="' + Y1 + '" value="' + F.y1 + '" data-y="y1" aria-label="To year"></div></div>' +
      sec("What the law does", "", one("eff", [["", "All"]].concat(LW.effect.map((t) => [t[0], t[1], t[2], cnt("eff", (x) => x.e === t[0])]))) + '<p>' + (F.eff ? esc(LW.effect.find((t) => t[0] === F.eff)[2]) : "Hover over a word for its meaning.") + ' This is a reading made for this map. It does not say whether a law is good or bad.</p>') +
      (bods ? sec("Role of the body", "circle colour", LW.role.map((f) => pick("role", f[0], f[1], sw('<circle r="6.5" fill="' + LROC[f[0]] + '"/>'), LBK.filter((k) => LBOD[k].r === f[0]).length)).join("")) : "") +
      sec(inList ? "Who is behind it" : "The web", "", pick("tie", "tied", "Laws tied to a body", "", cnt("tie", (x) => x.by.length > 0)) + pick("tie", "free", "Laws tied to no body shown", "", cnt("tie", (x) => !x.by.length), "Most are the law of one country whose lawmakers made nothing else on this list. A few have many authors and no single one.") +
        (inList ? "" : '<div class="wn"><span>' + (mode === "bodies" ? "Pairs of bodies that share a law" : "Links drawn") + '</span><u>' + VE.length + '</u></div><div class="wn"><span>' + (laws ? "Laws and rulings shown" : "Laws and rulings counted") + '</span><u>' + all.length + '</u></div>' + (bods ? '<div class="wn"><span>Bodies shown</span><u>' + VN.filter((n) => n.body).length + '</u></div>' : ''))) +
      (inList ? "" : '<a href="#" class="wsc" data-scope="1">What is on the list, and what is left out</a>');
  }
  function refresh(full) {   // redraw the marks and the panel, keeping the place and the scroll
    view(); const old = $("svg", root), t = document.createElement("div"); t.innerHTML = svg(); root.replaceChild(t.firstChild, old); paint(); light();
    if (full) { const p = $("#webF"), y = p.scrollTop; p.innerHTML = panelHtml(); p.scrollTop = y; wireF(p, refresh); }
    $$("#webMode button").forEach((b) => b.classList.toggle("on", b.dataset.m === MODE));
  }
  function wireF(p, refresh) {
    $$(".wf", p).forEach((b) => { let t = null; const g = b.dataset.g, k = b.dataset.k;
      b.addEventListener("click", () => { clearTimeout(t); t = setTimeout(() => { F[g].has(k) ? F[g].delete(k) : F[g].add(k); refresh(true); }, 200); });
      b.addEventListener("dblclick", () => { clearTimeout(t); const ks = $$('.wf[data-g="' + g + '"]', p).map((x) => x.dataset.k), only = ks.every((x) => (x === k) !== F[g].has(x)); F[g] = new Set(only ? [] : ks.filter((x) => x !== k)); refresh(true); }); });
    $$("[data-o]", p).forEach((b) => b.addEventListener("click", () => { F[b.dataset.o] = b.dataset.k; refresh(true); }));
    $$("[data-y]", p).forEach((r) => { r.addEventListener("input", () => { const v = +r.value, lo = r.dataset.y === "y0"; if (lo) F.y0 = Math.min(v, F.y1); else F.y1 = Math.max(v, F.y0); r.value = lo ? F.y0 : F.y1; $(".wy0", p).textContent = F.y0; $(".wy1", p).textContent = F.y1; const i = $(".wyr i", p); i.style.left = (F.y0 - Y0) / (Y1 - Y0) * 100 + "%"; i.style.right = (Y1 - F.y1) / (Y1 - Y0) * 100 + "%"; refresh(false); }); r.addEventListener("change", () => refresh(true)); });
    $("[data-clear]", p).addEventListener("click", () => { F = fresh(); refresh(true); });
    if ($("[data-scope]", p)) $("[data-scope]", p).addEventListener("click", (e) => { e.preventDefault(); PIC.scope(); });
  }
  function draw(el, f) {
    el.innerHTML = '<div id="webCtl"><div id="webMode" role="group" aria-label="What to show"><button type="button" data-m="all">Both</button><button type="button" data-m="laws">Legal instruments</button><button type="button" data-m="bodies">Responsible bodies</button></div>' +
      '<input id="webFind" type="search" placeholder="Find a law or body" aria-label="Find a law or body" autocomplete="off"><button type="button" id="webFB">Filters</button></div>' +
      '<div id="webRow"><div id="webF" class="wfp scroll"></div><div id="web"><svg></svg><div id="webZoom"><button type="button" data-z="1.4" title="Zoom in" aria-label="Zoom in">+</button><button type="button" data-z="0.714" title="Zoom out" aria-label="Zoom out">\u2212</button><button type="button" data-z="0" title="See all of it" aria-label="See all of it">\u2922</button></div></div></div>' +
      '<div class="webnote">Hover to trace what a law or body is tied to, and click to read about it. Scroll to zoom, drag to move. In the filters, click a line to hide or show it, and double-click to show only that one. <i>Responsible bodies</i> joins the bodies that share a law, with a thicker line for more.</div>';
    root = $("#web"); hov = null; $("#webRow").classList.toggle("nof", !panel); $("#webFB").classList.toggle("on", panel);
    if (f && !N[f]) f = null; const first = !draw.t; if (first) fit(); else T = draw.t; if (f !== draw.f) { foc = f; draw.f = f; if (f) { seen = ""; fit(); } } if (!f) foc = null;
    const inp = $("#webFind"); inp.value = seen; inp.addEventListener("input", () => { seen = inp.value; foc = null; light(); });
    $("#webFB").addEventListener("click", () => { panel = !panel; $("#webRow").classList.toggle("nof", !panel); $("#webFB").classList.toggle("on", panel); fit(); paint(); draw.t = T; });
    $$("#webMode button").forEach((b) => b.addEventListener("click", () => { MODE = b.dataset.m; foc = null; fit(); refresh(true); draw.t = T; }));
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
    refresh(true); draw.t = T;
  }
  window.addEventListener("resize", () => { if (root && root.isConnected && PIC.isOpen()) { fit(); paint(); draw.t = T; } });
  return { draw, N, E, state: () => ({ mode: MODE, F, VN, VE }), lawOn, ic: (x) => '<svg viewBox="-11 -11 22 22" aria-hidden="true">' + mark(x, 8.4, 1.8) + '</svg>', panel: (p, cb) => { const d = (full) => { cb(); if (full) { const y = p.scrollTop; p.innerHTML = panelHtml(true); p.scrollTop = y; wireF(p, d); } }; p.innerHTML = panelHtml(true); wireF(p, d); } };
})();
