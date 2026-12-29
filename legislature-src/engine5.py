"""Round 5 engine changes, applied by build.py to the page text.
1. The On the map box narrows when it is folded away.
2. The Reference Library folds up to sit under the title box (and the diagram box) when both are folded.
3. A bird's-eye diagram of how legislative power is arranged, drawn with Mermaid, with the parts the chapter covers lit up.
   Round 7: it opens from a button in the top bar as its own panel, and no longer sits under the title box.
4. Selecting a country shows how its legislature is built and how it works, read from legislature-members/<ISO3>.json."""

CSS = r'''
<style id="round5-css">
body.story-on.leg-view #rcol:has(#legBox.min){width:min(310px,calc(100vw - 24px))}
#rcol #legBox.min{align-self:flex-end;width:178px;max-width:100%;padding:7px 10px 7px 12px}
#rcol #legBox.min .bh{margin-bottom:0}
#key{max-height:calc(100% - 46px - var(--libh, 0px) - var(--bevh, 0px))!important}
#bev{position:fixed;z-index:1200;left:12px;top:58px;bottom:12px;width:372px;max-width:calc(100vw - 24px);box-sizing:border-box;padding:10px 12px 10px;display:flex;flex-direction:column;box-shadow:0 8px 30px rgba(0,0,0,.55)}
#bev.min{display:none}
#bevBtn.on{border-color:var(--accent-hi);color:#f0ece4}
.btnrow .card{white-space:nowrap}
#bev .bvh{display:flex;align-items:center;gap:6px}
#bev .bvh .psec{margin:0;flex:1}
#bev .bvnow{font-size:11.4px;color:var(--mute);line-height:1.4;margin-top:3px}
#bev .bvnow b{font-weight:400;color:#f0ece4}
#bev .bvd{font-size:11px;color:var(--mute);margin:4px 0 5px;line-height:1.4}
#bevBody{flex:1;overflow:auto;min-height:0;overflow-anchor:none;padding-right:3px}
#bevBody svg{display:block;margin:0 auto}
#bevBody .edgeLabel,#bevBody .edgeLabel p{font-size:10.5px;color:#9aa79a;background:#0b130d}
.bvtt{font-size:10.3px;letter-spacing:1px;text-transform:uppercase;color:var(--accent-hi);margin:0 0 2px;text-align:center}
.bve{display:block;width:250px;box-sizing:border-box;margin:4px 0 0;padding:4px 7px 5px;border:1px solid var(--line);border-radius:4px;background:rgba(255,255,255,.04);text-align:center;line-height:1.3;white-space:normal;cursor:pointer;transition:opacity .35s,background .35s}
.bve b{display:block;font-weight:400;color:#f0ece4;font-size:12.2px}
.bve span{display:block;font-size:10.4px;color:#c3cbc3;line-height:1.25;margin-top:1px}
#bevBody.has-lit .bve:not(.cur){opacity:.82}
#bevBody .bve.cur{background:var(--accent);border-color:var(--accent-hi);box-shadow:0 0 0 1px var(--accent-hi);opacity:1}
#bevBody .bve.cur span{color:#eef4ee}
#bevBody .bve:hover{border-color:var(--accent-hi);opacity:1}
#bevBody .bvt{border:1px solid var(--line);border-radius:5px;padding:5px 6px;margin:2px 0}
#bevBody .bvt .bve{width:auto}
#bevBody .bva{text-align:center;color:var(--mute);font-size:10.6px;padding:1px 0}
body:has(#key.min) #lib.min.up{bottom:auto;left:12px;width:346px;margin:0;transform:none}
.lg-p p{margin:0 0 7px;font-size:12.8px;line-height:1.55;color:#e6e1ea}
.lg-note{font-size:11px;color:var(--mute);line-height:1.45;margin:4px 0 6px}
.lg-pt{width:100%;border-collapse:collapse;font-size:11.4px;margin:4px 0 2px}
.lg-pt th{font-weight:400;color:var(--accent-hi);text-align:center;font-size:9.6px;letter-spacing:.4px;text-transform:uppercase;padding:2px 3px;border-bottom:1px solid var(--line);vertical-align:bottom}
.lg-pt th:first-child,.lg-pt td:first-child{text-align:left}
.lg-pt td{padding:3px 3px;border-top:1px solid var(--line2);text-align:center;color:#f0ece4;vertical-align:top}
.lg-pt td.n{color:var(--mute)}
.lg-mem summary{cursor:pointer;font-size:12.4px;color:#f0ece4;padding:4px 0;border-top:1px solid var(--line2)}
.lg-mem .ml2{columns:2;column-gap:14px;font-size:11.6px;line-height:1.5;color:#e6e1ea;margin:2px 0 8px}
.lg-mem .ml2 div{break-inside:avoid}
.lg-mem .ml2 i{font-style:normal;color:var(--mute)}
</style>'''

HTML = '''<div id="bev" class="card min"><div class="bvh"><span class="psec">The whole picture</span><button id="bevMin" class="tog" type="button" title="Close the diagram">&times;</button></div>
<div class="bvnow" id="bevNow">How legislative power is arranged across the world, from the top down.</div>
<div class="bvd">This is the architecture itself, not the list of chapters: every level at which law is made or checked, from above the country down to the voter. The parts covered by the chapter you are reading are lit. Click a box to read about that part.</div><div id="bevBody" class="scroll"></div></div>
<div id="rcol">'''

JS = r'''
/* ---------- the bird's-eye diagram: the architecture of legislative power, top down ---------- */
const MERMAID_SRC = "https://cdn.jsdelivr.net/npm/mermaid@11.17.2/dist/mermaid.min.js";
window.BEV = (function () {
  const G = D.bev; if (!G) return null;
  let ready = false, cur = null, asked = false;
  const body = () => $("#bevBody");
  const q = (x) => String(x).replace(/"/g, "#quot;");
  const box = (n) => '<div class="bve" data-n="' + n.id + '"><b>' + esc(n.n) + '</b><span>' + esc(n.s) + '</span></div>';
  function code() {
    let c = "flowchart TB\n";
    G.tiers.forEach((t) => {
      const ns = G.nodes.filter((n) => n.t === t[0]);
      c += "  " + t[0] + '["<div class=bvtt>' + q(t[1]) + "</div>" + ns.map((n) => "<div class=bve data-n=" + n.id + "><b>" + q(n.n) + "</b><span>" + q(n.s) + "</span></div>").join("") + '"]\n  class ' + t[0] + " tier\n";
    });
    G.edges.forEach((e) => { c += "  " + e[0] + ' -->|"' + q(e[2]) + '"| ' + e[1] + "\n"; });
    return c + "  classDef tier fill:#0b130d,stroke:#2c3d2e\n";
  }
  function wire() {
    $$("#bevBody .bve").forEach((g) => { const n = G.nodes.find((x) => x.id === g.dataset.n); if (!n) return; g.title = "Read about this in the chapter: " + (G.titles[n.f[0]] || ""); g.addEventListener("click", (e) => { e.preventDefault(); e.stopPropagation(); openFlow(n.f[0], true, false); }); });
    ready = true; light(cur);
  }
  function fallback() {
    body().innerHTML = G.tiers.map((t, i) => (i ? '<div class="bva">&#9662; ' + esc(G.edges[i - 1][2]) + '</div>' : '') + '<div class="bvt"><div class="bvtt">' + esc(t[1]) + '</div>' + G.nodes.filter((n) => n.t === t[0]).map(box).join("") + '</div>').join("");
    wire();
  }
  function loadLib() {
    return new Promise((res) => {
      if (window.mermaid) return res(true);
      const s = document.createElement("script"); s.src = MERMAID_SRC; s.async = true;
      const t = setTimeout(() => res(false), 9000);
      s.onload = () => { clearTimeout(t); res(!!window.mermaid); }; s.onerror = () => { clearTimeout(t); res(false); };
      document.head.appendChild(s);
    });
  }
  async function render() {
    if (asked) return; asked = true;
    fallback();   // the plain list shows at once; the drawn diagram replaces it when the library arrives
    const ok = await loadLib(); if (!ok) return;
    try {
      mermaid.initialize({ startOnLoad: false, securityLevel: "loose", theme: "base", fontFamily: "Marcellus, Georgia, serif",
        themeVariables: { fontSize: "12.5px", primaryColor: "#101a12", primaryBorderColor: "#2c3d2e", primaryTextColor: "#e8e6e1", lineColor: "#6d8a70", edgeLabelBackground: "#0b130d", tertiaryColor: "#0b130d" },
        flowchart: { htmlLabels: true, useMaxWidth: true, nodeSpacing: 8, rankSpacing: 14, padding: 7, diagramPadding: 4, curve: "basis" } });
      const out = await mermaid.render("bevsvg", code());
      const el = body(); el.innerHTML = out.svg;
      const svg = el.querySelector("svg"), vb = svg && svg.viewBox && svg.viewBox.baseVal;
      if (vb && vb.width) { svg.setAttribute("width", vb.width); svg.setAttribute("height", vb.height); svg.style.width = vb.width + "px"; svg.style.height = vb.height + "px"; svg.style.maxWidth = "none"; }
      wire(); place();
    } catch (e) { console.warn("diagram shown as a list", e); fallback(); }
  }
  function light(id) {
    cur = id; const t = id && G.titles[id], hit = id ? G.nodes.filter((x) => x.f.indexOf(id) >= 0).map((x) => x.id) : [];
    $("#bevNow").innerHTML = t ? 'You are reading: <b>' + esc(t) + '</b>' + (hit.length ? '. The lit boxes are the parts it covers.' : '. It takes in the whole of this picture.') : 'How legislative power is arranged across the world, from the top down.';
    const el = body(); if (!el || !ready) return;
    el.classList.toggle("has-lit", hit.length > 0);
    $$("#bevBody .bve").forEach((g) => g.classList.toggle("cur", hit.indexOf(g.dataset.n) >= 0));
    const g = el.querySelector('.bve.cur'); if (g && !$("#bev").classList.contains("min")) { const r = g.getBoundingClientRect(), b = el.getBoundingClientRect(); el.scrollTop = Math.max(0, el.scrollTop + r.top - b.top - (el.clientHeight - r.height) / 2); }
  }
  function place() {   // the diagram is its own panel now; this only tucks the folded Reference Library under the folded title box
    const k = $("#key"), l = $("#lib"); if (!k) return;
    document.documentElement.style.setProperty("--bevh", "0px");
    const up = k.classList.contains("min") && l && l.classList.contains("min") && innerWidth > 820;
    if (l) { l.classList.toggle("up", up); l.style.top = up ? Math.round(k.getBoundingClientRect().bottom + 8) + "px" : ""; }
  }
  function toggle(open) {
    $("#bev").classList.toggle("min", !open); const b = $("#bevBtn"); if (b) b.classList.toggle("on", open);
    if (open) render();
    setTimeout(() => light(cur), 60);
  }
  function start() {
    const b = $("#bevBtn"), isOpen = () => !$("#bev").classList.contains("min");
    if (b) { b.addEventListener("click", () => toggle(!isOpen())); b.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); toggle(!isOpen()); } }); }
    $("#bevMin").addEventListener("click", () => toggle(false));
    document.addEventListener("keydown", (e) => { if (e.key === "Escape" && isOpen()) toggle(false); });
    ["#toggleKey", "#libTog"].forEach((q) => { const t = $(q); if (t) t.addEventListener("click", () => setTimeout(place, 0)); });
    if (window.ResizeObserver) new ResizeObserver(place).observe($("#key"));
    window.addEventListener("resize", place);
    place();
  }
  return { start, light, place, code };
})();

/* ---------- round 5: how a country's legislature is built and how it works ---------- */
const LEGDIR = ["https://welcometoyourgalaxy.github.io/maps/legislature-members/", "legislature-members/"];
const LEGC = {};
function legGet(iso) {
  if (LEGC[iso]) return LEGC[iso];
  return (LEGC[iso] = (async () => { for (const base of LEGDIR) { try { const r = await fetch(base + iso + ".json"); if (r.ok) return await r.json(); } catch (e) {} } return null; })());
}
const RATE = [["env", "Environment", "Share of experts who named protecting the environment among the party's main issues, per cent"], ["lgbt", "LGBT equality", "0 strongly opposes, 4 strongly supports"],
  ["immig", "Immigration", "0 strongly opposes, 4 strongly supports"], ["welf", "Welfare", "0 opposes public welfare, 5 wants it for everyone"], ["lr", "Left to right", "Economic position: 0 far left, 6 far right"], ["client", "Favours for votes", "0 does not hand out goods or favours for votes, 4 that is its main effort"]];
function legHtml(d) {
  if (!d) return '<div class="desc">No description of this country\'s legislature could be loaded. The files are read from the map\'s repository, so this needs a connection.</div>';
  let h = "";
  if (d.p && d.p.length) {
    h += '<div class="hp-h">How its legislature is built and how it works</div>' + (d.leg ? '<div class="lg-note">' + esc(d.leg) + (d.ch && d.ch.length > 1 ? ': ' + d.ch.map(esc).join(" and ") : '') + '</div>' : '') + '<div class="lg-p">' + d.p.map((p) => '<p>' + esc(p) + '</p>').join("") + '</div>';
    if (d.s && d.s.length) h += '<div class="lg-note">Sources: ' + d.s.map((s) => '<a href="' + esc(s.u) + '" target="_blank" rel="noopener">' + esc(s.l) + '</a>').join("; ") + '.</div>';
  }
  return h;
}
function legFill(iso) {
  const el = $("#legInfo"); if (!el) return;
  legGet(iso).then((d) => { const e2 = $("#legInfo"); if (!e2 || e2.dataset.iso !== iso) return; e2.innerHTML = legHtml(d); glossify(e2.querySelector(".lg-p")); });
}
'''

def apply(html):
    def sub(a, b):
        nonlocal html
        assert html.count(a) >= 1, 'not found: ' + a[:90]
        html = html.replace(a, b, 1)
    sub('</head>', CSS + '\n</head>')
    sub('<div id="rcol">', HTML)
    sub('<div class="btnrow"><div id="storyBtn"', '<div class="btnrow"><div id="bevBtn" class="card" role="button" tabindex="0" title="Open the diagram of how legislative power is arranged, from the top down">The whole picture</div><div id="storyBtn"')
    sub('let RESTORE = false;\n', JS + '\nlet RESTORE = false;\n')
    # the country panel: the legislature first, then the figures
    sub("""  const rows = Object.keys(SER).map((k) => { const s = SER[k], v = s.v[c.iso];""", """  h += '<div id="legInfo" data-iso="' + c.iso + '"><div class="hp-h">How its legislature is built and how it works</div><div class="desc">Loading the description…</div></div>';
  const rows = Object.keys(SER).map((k) => { const s = SER[k], v = s.v[c.iso];""")
    sub("""  show('<div class="hp">' + h + '</div>', ["c", name]);
  map.getSource("plinks").setData(FC([]));""", """  show('<div class="hp">' + h + '</div>', ["c", name]); legFill(c.iso);
  map.getSource("plinks").setData(FC([]));""")
    sub("""  STORY.f = f; STORY.steps = f.steps; TL.seg = -1; TL.t = 0; lastPaint = "";""", """  STORY.f = f; STORY.steps = f.steps; TL.seg = -1; TL.t = 0; lastPaint = ""; if (window.BEV) { BEV.light(f.id); setTimeout(BEV.place, 80); }""")
    sub("""  addLayers(); buildKey(); buildTr(); buildLeg(); wireMap(); wireOverlays(); navDraw();""", """  addLayers(); buildKey(); buildTr(); buildLeg(); wireMap(); wireOverlays(); navDraw(); if (window.BEV) BEV.start();""")
    return html
