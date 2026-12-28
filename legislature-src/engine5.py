"""Round 5 engine changes, applied by build.py to the page text.
1. The On the map box narrows when it is folded away.
2. The Reference Library folds up to sit under the title box (and the diagram box) when both are folded.
3. A bird's-eye diagram of the whole story, drawn with Mermaid, with the chapter being read lit up.
4. Selecting a country shows how its legislature is built and who sits in it, read from legislature-members/<ISO3>.json."""

CSS = r'''
<style id="round5-css">
body.story-on.leg-view #rcol:has(#legBox.min){width:min(310px,calc(100vw - 24px))}
#bev{position:fixed;z-index:789;left:12px;top:58px;width:346px;box-sizing:border-box;padding:8px 10px 8px;display:none;flex-direction:column}
body:has(#key.min) #bev{display:flex}
#bev .bvh{display:flex;align-items:center;gap:6px}
#bev .bvh .psec{margin:0;flex:1}
#bev .bvnow{font-size:11.4px;color:var(--mute);line-height:1.4;margin-top:3px}
#bev .bvnow b{font-weight:400;color:#f0ece4}
#bev .bvd{font-size:11px;color:var(--mute);margin:4px 0 5px;line-height:1.4}
#bevBody{flex:1;overflow:auto;min-height:0;overflow-anchor:none;padding-right:3px}
#bev.min #bevBody,#bev.min .bvd{display:none}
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
@media (max-width:820px){#bev{display:none!important}}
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

HTML = '''<div id="bev" class="card min"><div class="bvh"><span class="psec">The whole picture</span><button id="bevMin" class="tog" type="button" title="Open or fold away the diagram of the whole story">+</button></div>
<div class="bvnow" id="bevNow">Every level of the story, top to bottom. Open to see where you are.</div>
<div class="bvd">The story runs from the top of this diagram to the bottom. The chapter you are reading is lit. Click any box to go to it.</div><div id="bevBody" class="scroll"></div></div>
<div id="rcol">'''

JS = r'''
/* ---------- round 5: the bird's-eye diagram of the whole story ---------- */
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
    $$("#bevBody .bve").forEach((g) => { g.title = "Go to this chapter"; g.addEventListener("click", (e) => { e.preventDefault(); e.stopPropagation(); openFlow(g.dataset.n, true, false); }); });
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
    cur = id; const n = G.nodes.find((x) => x.id === id), t = n && G.tiers.find((x) => x[0] === n.t);
    $("#bevNow").innerHTML = n ? 'You are here: <b>' + esc(t[1]) + '</b> &middot; ' + esc(n.n) : 'Every level of the story, top to bottom. Open to see where you are.';
    const el = body(); if (!el || !ready) return;
    el.classList.toggle("has-lit", !!n);
    $$("#bevBody .bve").forEach((g) => g.classList.toggle("cur", g.dataset.n === id));
    const g = el.querySelector('.bve.cur'); if (g && !$("#bev").classList.contains("min")) { const r = g.getBoundingClientRect(), b = el.getBoundingClientRect(); el.scrollTop = Math.max(0, el.scrollTop + r.top - b.top - (el.clientHeight - r.height) / 2); }
  }
  function place() {
    const d = $("#bev"), k = $("#key"), l = $("#lib"); if (!d || !k) return;
    const kmin = k.classList.contains("min"), kr = k.getBoundingClientRect();
    d.style.top = Math.round(kr.bottom + 8) + "px";
    const up = kmin && l && l.classList.contains("min") && innerWidth > 820;
    if (l) l.classList.toggle("up", up);
    const room = innerHeight - (kr.bottom + 8) - (up ? 64 : (l ? l.getBoundingClientRect().height + 30 : 20));
    d.style.maxHeight = Math.max(70, room) + "px";
    if (l) l.style.top = up ? Math.round(d.getBoundingClientRect().bottom + 8) + "px" : "";
  }
  function toggle(open) {
    const d = $("#bev"); d.classList.toggle("min", !open); $("#bevMin").innerHTML = open ? "&minus;" : "+";
    if (open) render();
    place(); setTimeout(() => { place(); light(cur); }, 60);
  }
  function start() {
    $("#bevMin").addEventListener("click", () => toggle($("#bev").classList.contains("min")));
    ["#toggleKey", "#libTog"].forEach((s) => { const b = $(s); if (b) b.addEventListener("click", () => setTimeout(place, 0)); });
    if (window.ResizeObserver) { const ro = new ResizeObserver(place); ro.observe($("#key")); ro.observe($("#bev")); }
    window.addEventListener("resize", place);
    place();
  }
  return { start, light, place, code };
})();

/* ---------- round 5: how a country's legislature is built, and who sits in it ---------- */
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
  const tot = (d.posts || []).reduce((a, p) => a + p.m.length, 0);
  if (!tot) return h + '<div class="hp-h">Members</div><div class="desc">No list of sitting members was found for this country in the sources used: OpenSanctions\' collection of office-holders, and Wikidata.</div>';
  const cnt = {}; d.posts.forEach((p) => p.m.forEach((m) => { if (m.length > 1) cnt[m[1]] = (cnt[m[1]] || 0) + 1; }));
  const ps = Object.keys(cnt).map(Number).sort((a, b) => cnt[b] - cnt[a]), rated = ps.filter((i) => d.parties[i].r);
  h += '<div class="hp-h">Members and their parties &mdash; ' + tot.toLocaleString("en") + ' listed</div>';
  if (rated.length) {
    h += '<div class="lg-note">No worldwide rating of individual members exists. What exists is a rating of each <b>party</b> by country experts, from the V-Party dataset of the V-Dem Institute, for the latest election it covers (2019 at the latest). Each member below carries the rating of the party they sit for. Hover over a column heading for its scale.</div>' +
      '<table class="lg-pt"><tr><th>Party</th><th>Seats listed</th>' + RATE.map((r) => '<th title="' + esc(r[2]) + '">' + esc(r[1]) + '</th>').join("") + '</tr>' +
      ps.slice(0, 40).map((i) => { const p = d.parties[i], r = p.r; return '<tr><td' + (p.vp ? ' title="Rated in V-Party as: ' + esc(p.vp) + ', ' + p.y + '"' : '') + '>' + esc(p.n) + '</td><td>' + cnt[i] + '</td>' + RATE.map((x) => r && r[x[0]] !== undefined ? '<td title="' + esc(x[2]) + '">' + (x[0] === "env" ? Math.round(r.env * 100) + '%' : r[x[0]]) + '</td>' : '<td class="n">&ndash;</td>').join("") + '</tr>'; }).join("") + '</table>' +
      '<div class="lg-note">Environment: the share of experts who named it among the party\'s main issues. LGBT equality and immigration: 0 (strongly opposes) to 4 (strongly supports). Welfare: 0 (opposes public welfare) to 5 (wants it for everyone). Left to right, on the economy: 0 to 6. Favours for votes: 0 (none) to 4 (its main effort). A dash means the party was not rated or could not be matched by name.</div>';
  } else h += '<div class="lg-note">No party of these members could be matched to a rated party. Ratings of parties come from the V-Party dataset of the V-Dem Institute; no worldwide rating of individual members exists.</div>';
  h += '<div class="lg-mem">' + d.posts.map((p) => '<details><summary>' + esc(p.l) + ' &mdash; ' + p.m.length + '</summary><div class="ml2">' + p.m.map((m) => '<div>' + esc(m[0]) + (m.length > 1 ? ' <i>&middot; ' + esc(d.parties[m[1]].n) + '</i>' : '') + '</div>').join("") + '</div></details>').join("") + '</div>' +
    '<div class="lg-note">Names of sitting members: OpenSanctions, Politically Exposed Persons collection (CC BY-NC 4.0), read 24 December 2026, with gaps filled from Wikidata on 28 December 2026. Party of each member: Wikidata. Lists can be out of date or incomplete, and a member with no party shown may still belong to one.</div>';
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
    sub('let RESTORE = false;\n', JS + '\nlet RESTORE = false;\n')
    # the country panel: the legislature first, then the figures
    sub("""  const rows = Object.keys(SER).map((k) => { const s = SER[k], v = s.v[c.iso];""", """  h += '<div id="legInfo" data-iso="' + c.iso + '"><div class="hp-h">How its legislature is built and how it works</div><div class="desc">Loading the description and the list of members…</div></div>';
  const rows = Object.keys(SER).map((k) => { const s = SER[k], v = s.v[c.iso];""")
    sub("""  show('<div class="hp">' + h + '</div>', ["c", name]);
  map.getSource("plinks").setData(FC([]));""", """  show('<div class="hp">' + h + '</div>', ["c", name]); legFill(c.iso);
  map.getSource("plinks").setData(FC([]));""")
    sub("""  STORY.f = f; STORY.steps = f.steps; TL.seg = -1; TL.t = 0; lastPaint = "";""", """  STORY.f = f; STORY.steps = f.steps; TL.seg = -1; TL.t = 0; lastPaint = ""; if (window.BEV) { BEV.light(f.id); setTimeout(BEV.place, 80); }""")
    sub("""  addLayers(); buildKey(); buildTr(); buildLeg(); wireMap(); wireOverlays(); navDraw();""", """  addLayers(); buildKey(); buildTr(); buildLeg(); wireMap(); wireOverlays(); navDraw(); if (window.BEV) BEV.start();""")
    return html
