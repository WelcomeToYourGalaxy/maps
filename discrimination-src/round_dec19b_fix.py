"""Follow-up to round_dec19b.py (same round): while a pattern is open the other layers are dimmed so its
colours read, the writeup box is shorter, and the globe's fit never asks for more padding than the screen has."""
import sys

FILES = ["discrimination.html", "hate_violence.html"]


def rep(s, old, new, name):
    n = s.count(old)
    if n != 1:
        sys.exit(f"[{name}] expected 1 of {old[:80]!r}, found {n}")
    return s.replace(old, new)


for f in FILES:
    s = open(f, encoding="utf-8").read()
    if "PATMODE" in s:
        print("already", f); continue
    s = rep(s, 'map.createPane("shade").style.zIndex = 300;',
            'map.createPane("shade").style.zIndex = 300;\nmap.createPane("patshade").style.zIndex = 310;   // PATMODE: a pattern\'s own colours, above the dimmed shadings', f)
    s = rep(s, "#pdet{position:absolute;z-index:760;left:410px;right:352px;bottom:30px;max-height:min(46vh,540px);",
            "#mapwrap.patmode #ptcanvas{opacity:.22}#mapwrap.patmode .leaflet-shade-pane{opacity:.18}\n#pdet{position:absolute;z-index:760;left:410px;right:352px;bottom:30px;max-height:min(38vh,430px);", f)
    s = rep(s, """    L.geoJSON(BOUNDS, { filter: (f) => !!by[f.properties.iso3], interactive: false, pane: "shade",""",
            """    L.geoJSON(BOUNDS, { filter: (f) => !!by[f.properties.iso3], interactive: false, pane: "patshade",""", f)
    s = rep(s, """    PAT.layer = g.addTo(map);
  }
  globeSoon();""", """    PAT.layer = g.addTo(map);
  }
  document.getElementById("mapwrap").classList.toggle("patmode", !!P);
  globeSoon();""", f)
    # globe: other points and shadings fade while a pattern is open
    s = rep(s, '"circle-stroke-opacity": 0.95,', '"circle-stroke-opacity": ["coalesce", ["get", "so"], 0.95],', f)
    s = rep(s, """properties: { r: s.r[i] * zf, c: s.col[i], fo: ring ? 0.14 : row.soft ? 0.62 : 0.95, sc: ring ? s.col[i] : edge, sw: ring ? 1.3 : 0.7 } });""",
            """properties: { r: s.r[i] * zf, c: s.col[i], fo: (ring ? 0.14 : row.soft ? 0.62 : 0.95) * PK, so: 0.95 * PK, sc: ring ? s.col[i] : edge, sw: ring ? 1.3 : 0.7 } });""", f)
    s = rep(s, """function globeData() {
  const pts = [], areas = [], zf = 0.9;""", """function globeData() {
  const pts = [], areas = [], zf = 0.9, PK = PAT.cur ? 0.2 : 1;""", f)
    s = rep(s, """  patGlobe(areas, pts);""", """  if (PAT.cur) for (const a of areas) a.properties.o *= 0.2;
  patGlobe(areas, pts);""", f)
    # the globe's fit: padding cut down to what the screen can give
    s = rep(s, """  if (GLOBE.on && GLOBE.map) { try { GLOBE.map.fitBounds([[b[0][1], b[0][0]], [b[1][1], b[1][0]]], { padding: { top: 70, left: tl.x, right: br.x, bottom: br.y + 10 }, maxZoom: 4, duration: 1200 }); } catch (err) { /* stays where it is */ } }""",
            """  if (GLOBE.on && GLOBE.map) {
    const c = GLOBE.map.getContainer(), W = c.clientWidth, H = c.clientHeight;
    let pl = tl.x, pr = br.x, pt = 70, pb = br.y + 10;
    const kx = Math.min(1, (W - 160) / Math.max(1, pl + pr)), ky = Math.min(1, (H - 140) / Math.max(1, pt + pb));
    pl *= kx; pr *= kx; pt *= ky; pb *= ky;
    try { GLOBE.map.fitBounds([[b[0][1], b[0][0]], [b[1][1], b[1][0]]], { padding: { top: pt, left: pl, right: pr, bottom: pb }, maxZoom: 4, duration: 1200 }); } catch (err) { /* stays where it is */ }
  }""", f)
    s = rep(s, """  return `<h3>${esc(P.title)}</h3><p class="hook">${esc(P.hook || "")}</p>${key}${paras(P.summary)}` +""",
            """  return `<h3>${esc(P.title)}</h3><p class="hook">${esc(P.hook || "")}</p>${key}<p class="where">The other layers are dimmed while this is open; close it with \u2715 to bring them back.</p>${paras(P.summary)}` +""", f)
    open(f, "w", encoding="utf-8").write(s)
    print("fixed", f)
# (applied by hand after the first run: lighter pattern colours with pale borders, and the globe turns to the
#  middle of a world-wide pattern instead of shrinking to fit it; see the commit for the exact lines)
