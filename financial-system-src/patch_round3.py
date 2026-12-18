# -*- coding: utf-8 -*-
# Round 3 changes to the engine, exec'd by engine_patch.py: stars behind the globe and the flat map,
# a list when several markers sit on one spot, and the essays' counter-argument folded away.

# ---- stars in the space behind the globe and the flat map (as on the stock market map)
import random as _rnd
_r = _rnd.Random(11)
_sv = ['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1000" viewBox="0 0 1600 1000"><rect width="1600" height="1000" fill="#040a12"/>']
for _i in range(340):
    _x, _y = round(_r.uniform(0, 1600), 1), round(_r.uniform(0, 1000), 1)
    _rr = round(_r.choice([0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.3, 1.6]) * (1.5 if _r.random() < 0.05 else 1), 2)
    _o = round(_r.uniform(0.18, 0.5) + (0.3 if _rr > 1.2 else 0), 2)
    _c = _r.choice(["#e9eef4", "#e9eef4", "#dfe8f2", "#f0ece2", "#cdd9e6"])
    _sv.append('<circle cx="%s" cy="%s" r="%s" fill="%s" opacity="%s"/>' % (_x, _y, _rr, _c, min(_o, 0.82)))
_sv.append("</svg>")
sub("#map{position:absolute;inset:0;background:#040a12}", "#map{position:absolute;inset:0;background:#040a12 url(\"data:image/svg+xml;base64," + base64.b64encode("".join(_sv).encode()).decode() + "\") center/cover no-repeat}")

# ---- clicking where several markers overlap opens a list of all of them
sub('''  map.on("click", (e) => {
    const fs = map.queryRenderedFeatures(e.point, { layers: ["players", "ex-story", "ex", "arcs-hit"].filter((l) => map.getLayer(l) && map.getLayoutProperty(l, "visibility") !== "none") });
    tip(null);
    if (fs.length) {''', '''  map.on("click", (e) => {
    const lays = ["players", "ex-story", "ex", "arcs-hit"].filter((l) => map.getLayer(l) && map.getLayoutProperty(l, "visibility") !== "none");
    const fs = map.queryRenderedFeatures(e.point, { layers: lays });
    tip(null);
    // every marker drawn within a few pixels of the click, so that markers stacked on one spot can all be reached
    const R = 6, near = map.queryRenderedFeatures([[e.point.x - R, e.point.y - R], [e.point.x + R, e.point.y + R]], { layers: lays.filter((l) => l !== "arcs-hit") });
    const its = []; near.forEach((g) => { const t = g.layer.id === "players" ? "p:" + g.properties.k : "e:" + g.properties.i; if (its.indexOf(t) < 0) its.push(t); });
    if (its.length > 1) return openList(its.join("|"));
    if (fs.length) {''')
sub('''const NAVNAME = { f: "chapter", p: "organisation", c: "country", e: "record", m: "essay" };''', '''const NAVNAME = { f: "chapter", p: "organisation", c: "country", e: "record", m: "essay", l: "list" };
function openList(key) {
  const items = String(key).split("|").filter(Boolean).map((t) => { const c = t.indexOf(":"); return [t.slice(0, c), t.slice(c + 1)]; });
  let h = '<div class="hp-k">At this spot · ' + items.length + '</div><h3>' + items.length + ' entries here</h3><div class="desc">These markers sit on or beside one another at this zoom. Choose one to open it; Back returns to this list.</div>';
  items.forEach(([t, v]) => {
    if (t === "p" && PBY[v]) h += '<div class="rec stk" data-pl="' + esc(v) + '"><div class="rh"><b><i class="sw dot" style="background:' + typeCol(PBY[v].t) + '"></i>' + esc(PBY[v].n) + '</b><span class="n">' + esc(PBY[v].city) + '</span></div></div>';
    else if (t === "e" && EX[+v]) h += '<div class="rec stk" data-ex="' + v + '"><div class="rh"><b>' + esc(EX[+v].n) + '</b><span class="n">' + EX[+v].y + '</span></div></div>';
  });
  show('<div class="hp">' + h + '</div>', ["l", key]);
}''')
sub('''else if (s[0] === "m") openEssay(s[1], false); }''', '''else if (s[0] === "m") openEssay(s[1], false); else if (s[0] === "l") openList(s[1]); }''')

# ---- the essays' counter-argument folds away, closed until the reader opens it
sub('''  if (m.why) h += '<div class="hp-h">What the evidence does not show, and the other side</div><div class="bts"><p>' + m.why + '</p></div>';''',
    '''  if (m.why) h += '<details class="why"><summary class="hp-h">What the evidence does not show, and the other side</summary><div class="bts"><p>' + m.why + '</p></div></details>';''')
sub('@media (max-width:820px){#dg{display:none}}', '@media (max-width:820px){#dg{display:none}}\n'
    'details.why{margin:10px 0 0}\ndetails.why>summary{cursor:pointer;list-style:none}\ndetails.why>summary::-webkit-details-marker{display:none}\n'
    'details.why>summary::before{content:"\\25B8\\00a0";color:var(--accent-hi)}\ndetails.why[open]>summary::before{content:"\\25BE\\00a0"}')

# ---- a definition pop-up closes when the text under it is replaced (a new slide or box)
sub('function glossify(root) {\n  if (!GL_RE || !root) return;', 'function glossify(root) {\n  tip(null);\n  if (!GL_RE || !root) return;')
