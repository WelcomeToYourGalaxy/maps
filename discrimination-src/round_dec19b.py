"""Round of 19 December (second): fixes shared by the Discrimination Map and the
Hate Violence Map, plus the new box for patterns behind the scenes and
reference essays. Run from the repo root:  python3 discrimination-src/round_dec19b.py
Idempotent only in the sense that it refuses to run twice (it checks a marker)."""
import re, sys, colorsys

FILES = ["discrimination.html", "hate_violence.html"]
MARK = "/* ROUND-DEC19B */"


def rep(s, old, new, count=1, name=""):
    n = s.count(old)
    if n != count:
        sys.exit(f"[{name}] expected {count} of {old[:90]!r}, found {n}")
    return s.replace(old, new)


def resub(s, pat, new, count=1, name="", flags=re.S):
    out, n = re.subn(pat, new, s, flags=flags)
    if n != count:
        sys.exit(f"[{name}] expected {count} of /{pat[:90]}/, found {n}")
    return out


# ---------------------------------------------------------------- colours
def shift_hex(h):
    """Purple and violet tones become steel blue or wine; everything else is kept."""
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
    hh, ll, ss = colorsys.rgb_to_hls(r, g, b)
    deg = hh * 360
    if ss < 0.06 or not (245 <= deg <= 336):
        return h
    nd, ns = (212, ss * 0.72) if deg < 300 else (352, ss * 0.8)
    r, g, b = colorsys.hls_to_rgb(nd / 360, ll, ns)
    return "#%02x%02x%02x" % tuple(round(x * 255) for x in (r, g, b))


def shift_rgb(m):
    r, g, b = int(m.group(1)), int(m.group(2)), int(m.group(3))
    h = shift_hex("#%02x%02x%02x" % (r, g, b))
    return f"{m.group(0)[:m.group(0).index('(') + 1]}{int(h[1:3], 16)},{int(h[3:5], 16)},{int(h[5:7], 16)}"


def recolour(text):
    text = re.sub(r"#[0-9a-fA-F]{6}\b", lambda m: shift_hex(m.group(0)), text)
    text = re.sub(r"rgba?\((\d{1,3}),\s*(\d{1,3}),\s*(\d{1,3})", shift_rgb, text)
    return text


def recolour_file(s):
    # leave the long embedded images and shape files alone; recolour every other line
    return "\n".join(l if len(l) > 20000 else recolour(l) for l in s.split("\n"))


NEW_CSS = r"""
/* ROUND-DEC19B: square, plain edges everywhere; no sound row; the panel rolls up to its title */
#side,#legendbox,#infobox,.leaflet-popup-content-wrapper,.gpop .maplibregl-popup-content,#toast,#worldbtn,#viewsw,#viewsw button,.bm,.bm button,
#pullbtn,#alltg,#shadetg,#pointtg,#aboutbtn,#infoclose,#q,.tl,#tlreset,.grp button,.sub2 button,.sub2 select,.yrbox input,.row,.laybar button,.sgall,
.ch-pop .fig,.ch-pop .est,.ch-pop .tag,.leaflet-bar,.leaflet-bar a,.zb,#pbox,#pdet,.pitem,#pdetx{border-radius:2px!important}
@media (max-width:760px){#side{border-radius:0!important}}
#side.rolled header .lede,#side.rolled #aboutbtn{display:none}
#side.rolled header{border-bottom:0;padding-bottom:6px}
#side.rolled h1{margin:0}
.glabel{pointer-events:auto;cursor:pointer}
#tr .zb{background:#181b1f;color:var(--ink);border:1px solid var(--line);width:30px;height:30px;font:17px/1 "Marcellus",Georgia,serif;cursor:pointer;box-shadow:0 1px 5px rgba(0,0,0,.4)}
#tr .zb:hover{background:#21262b}
#legendbox{max-height:min(40vh,420px)}
#side h1 .cap{font-family:"Marcellus",Georgia,serif;font-size:1.08em;letter-spacing:0;margin-right:1px}
/* the box of patterns behind the scenes and reference essays, at right */
#pbox{position:absolute;right:10px;top:56px;z-index:710;width:330px;max-width:calc(100% - 20px);max-height:calc(56vh - 64px);display:flex;flex-direction:column;background:rgba(21,24,27,.96);border:1px solid var(--line);box-shadow:0 8px 28px rgba(0,0,0,.45)}
#pbox[hidden]{display:none}
.psec{display:flex;flex-direction:column;min-height:0}
.psec+.psec{border-top:1px solid var(--line)}
.psec.open{flex:1 1 auto}
.phead{all:unset;cursor:pointer;display:flex;align-items:center;gap:8px;padding:8px 12px;font:400 14px "Marcellus",Georgia,serif;color:var(--ink)}
.phead .ar{color:var(--mute);font-size:11px;width:10px}
.phead .kn{margin-left:auto;color:var(--faint);font-size:12px}
.pbody{overflow:auto;min-height:0;padding:0 6px 8px;scrollbar-width:thin}
.pbody[hidden]{display:none}
.pintro{color:var(--mute);font-size:12px;line-height:1.4;margin:0 6px 6px}
.pitem{display:block;width:100%;text-align:left;background:none;border:0;border-left:2px solid transparent;color:var(--ink);padding:6px 8px;font:13px/1.3 "Marcellus",Georgia,serif;cursor:pointer}
.pitem small{display:block;color:var(--faint);font-size:11.5px;line-height:1.35;margin-top:2px}
.pitem:hover{background:var(--panel2)}
.pitem.on{background:var(--panel2);border-left-color:var(--acc)}
#pdet{position:absolute;z-index:760;left:410px;right:352px;bottom:30px;max-height:min(46vh,540px);display:flex;flex-direction:column;background:var(--panel);border:1px solid var(--line);box-shadow:0 10px 34px rgba(0,0,0,.55)}
#pdet[hidden]{display:none}
#pdetbar{display:flex;align-items:center;gap:10px;padding:8px 14px;border-bottom:1px solid var(--line);flex:none}
#pdetbar .k{flex:1;color:var(--faint);font-size:11.5px;letter-spacing:.07em;text-transform:uppercase}
#pdetx{background:none;border:1px solid var(--line);color:var(--mute);width:28px;height:26px;cursor:pointer;font-size:13px}
#pdetx:hover{color:var(--ink)}
#pdetbody{overflow:auto;padding:12px 20px 18px;font-size:13.5px;line-height:1.55}
#pdetbody h3{font:400 19px/1.25 "Marcellus",Georgia,serif;margin:0 0 6px;color:var(--ink)}
#pdetbody p{margin:7px 0}
#pdetbody .hook{color:var(--ink);font-style:italic}
#pdetbody a{color:var(--link)}
#pdetbody details{border-top:1px solid var(--line);margin-top:10px;padding-top:6px}
#pdetbody summary{cursor:pointer;color:var(--mute);font-size:12.5px}
#pdetbody table.h{border-collapse:collapse;font-size:12.5px;margin-top:6px}
#pdetbody table.h td,#pdetbody table.h th{padding:2px 12px 2px 0;text-align:left;vertical-align:top;font-weight:400}
#pdetbody table.h th{color:var(--faint)}
#pdetbody ul{margin:6px 0 0;padding-left:18px}
#pdetbody li{margin:3px 0}
#pdetbody .where{color:var(--faint);font-size:12px}
.pkey{display:grid;grid-template-columns:14px 1fr;gap:4px 8px;align-items:center;font-size:12.5px;color:var(--mute);margin:8px 0 4px}
.pkey i{width:12px;height:12px;display:block}
.pkey i.ln{height:0;border-top:2px dashed var(--c);width:14px}
.pkey i.dt{border-radius:50%;width:10px;height:10px}
#pdetbody .ess b{color:var(--ink);font-weight:600}
@media (max-width:1100px){#pdet{right:10px}}
@media (max-width:760px){
  #pbox{left:10px;right:10px;top:96px;width:auto;max-height:34vh}
  #pdet{left:6px;right:6px;top:96px;bottom:auto;max-height:44vh}
  #legendbox{top:146px}
}
"""

PTCANVAS_OLD = """  onAdd(m) {
    this._cv = L.DomUtil.create("canvas", "", m.getPane("overlayPane")); this._cv.id = "ptcanvas";
    this._g = this._cv.getContext("2d");
    m.on("moveend zoomend viewreset resize", this._reset, this);
    this._reset();
  },
  onRemove(m) { m.off("moveend zoomend viewreset resize", this._reset, this); L.DomUtil.remove(this._cv); },
  _reset() {
    const m = this._map, size = m.getSize(), pad = 0.5;"""
PTCANVAS_NEW = """  onAdd(m) {
    this._cv = L.DomUtil.create("canvas", "leaflet-zoom-animated", m.getPane("overlayPane")); this._cv.id = "ptcanvas";
    this._g = this._cv.getContext("2d");
    m.on("moveend zoomend viewreset resize", this._reset, this);
    // the dots follow the map while it zooms and pans, instead of waiting for it to stop
    m.on("zoomanim", this._anim, this); m.on("zoom", this._onZoom, this); m.on("move", this._onMove, this);
    this._reset();
  },
  onRemove(m) { m.off("moveend zoomend viewreset resize", this._reset, this); m.off("zoomanim", this._anim, this); m.off("zoom", this._onZoom, this); m.off("move", this._onMove, this); L.DomUtil.remove(this._cv); },
  _anim(e) { this._zooming = true; this._xform(e.center, e.zoom); },
  _onZoom() { this._xform(this._map.getCenter(), this._map.getZoom()); },
  _xform(center, zoom) {
    if (this._c0 == null) return;
    const m = this._map, scale = m.getZoomScale(zoom, this._z0), pad = 0.5;
    const half = m.getSize().multiplyBy(0.5 + pad), cur = m.project(this._c0, zoom);
    const off = half.multiplyBy(-scale).add(cur).subtract(m._getNewPixelOrigin(center, zoom));
    L.DomUtil.setTransform(this._cv, off, scale);
  },
  _onMove() {   // panning: redraw once a frame so dots beyond the first screen appear at once
    if (this._zooming || this._raf) return;
    this._raf = L.Util.requestAnimFrame(() => { this._raf = null; if (!this._zooming && !this._map._animatingZoom) this._reset(); });
  },
  _reset() {
    this._zooming = false;
    const m = this._map, size = m.getSize(), pad = 0.5;
    this._c0 = m.getCenter(); this._z0 = m.getZoom();"""

DRAW_LABEL_OLD = """          if (taken.some((t) => box[0] < t[2] && box[2] > t[0] && box[1] < t[3] && box[3] > t[1])) continue;
          taken.push(box);"""
DRAW_LABEL_NEW = """          if (taken.some((t) => box[0] < t[2] && box[2] > t[0] && box[1] < t[3] && box[3] > t[1])) continue;
          taken.push(box); this._labs.push([box[0], box[1], box[2], box[3], row, i]);"""

HITS_OLD = """  hits(containerPt, tol) {"""
HITS_NEW = """  labelHits(containerPt) {   // the names and figures written beside dots can be clicked like the dots
    const lp = this._map.containerPointToLayerPoint(containerPt), x = lp.x - this._bounds.min.x, y = lp.y - this._bounds.min.y;
    return (this._labs || []).filter((b) => x >= b[0] && x <= b[2] && y >= b[1] - 2 && y <= b[3] + 2 && ON.has(b[4].id)).map((b) => ({ row: b[4], i: b[5] }));
  },
  hits(containerPt, tol) {"""

PULL_OLD = """  const minH = () => head.offsetHeight + grip.offsetHeight + 2;"""
PULL_NEW = """  // rolled up, the panel keeps only its title: the line under it and the About button fold away
  const minH = () => head.querySelector("h1").offsetHeight + 22 + grip.offsetHeight + 2;"""
PULL_T_OLD = """  const setH = (h) => { h = Math.max(minH(), Math.min(maxH(), h)); side.style.height = h + "px"; side.classList.toggle("rolled", h <= minH() + 4); btn.textContent = h <= minH() + 4 ? "Pull down" : "Pull up"; };"""
PULL_T_NEW = """  const setH = (h) => { h = Math.max(minH(), Math.min(maxH(), h)); side.style.height = h + "px"; side.classList.toggle("rolled", h <= minH() + 4); btn.textContent = h <= minH() + 4 ? "Pull down" : "Pull up"; setTimeout(placeBoxes, 260); };"""

GLOBE_LABEL_OLD = """      GLOBE.labels.push(new maplibregl.Marker({ element: el, anchor: "top", offset: [0, s.r[i] * zf + 3] }).setLngLat([s.lon[i], s.lat[i]]).addTo(GLOBE.map));"""
GLOBE_LABEL_NEW = """      el.title = "Click for this record's box";
      el.addEventListener("click", (ev) => { ev.stopPropagation(); const pop = new maplibregl.Popup({ maxWidth: "380px", className: "gpop" }).setLngLat([s.lon[i], s.lat[i]]).setHTML(withLayerBar(boxOf(row, i), row.id)).addTo(GLOBE.map); gFit(pop); });
      GLOBE.labels.push(new maplibregl.Marker({ element: el, anchor: "top", offset: [0, s.r[i] * zf + 3] }).setLngLat([s.lon[i], s.lat[i]]).addTo(GLOBE.map));"""

POINTTG_OLD = re.compile(r'let LAST_PTS = \[\];\ndocument\.getElementById\("pointtg"\)\.addEventListener\("click", \(\) => \{.*?\n\}\);\n', re.S)
POINTTG_NEW = """// Points on / off: every point layer on if any is off, otherwise every point layer off (round of 19 December:
// it used to bring back only the last set that was on, which could be a single group)
document.getElementById("pointtg").addEventListener("click", () => {
  const pts = [...document.querySelectorAll("input[data-row]")].filter((x) => !x.closest("label").hidden && !AREA(ROW[x.dataset.row]));
  const to = !pts.every((x) => x.checked);
  pts.forEach((x) => (x.checked = to));
  if (to) toast("Every point layer is on; the largest take a few seconds to appear.");
  tick();
});
"""

SCALE_JS = r"""
/* ROUND-DEC19B: the scale of every score, written under the figure in its box */
const SCALE = {
  wjp: "on a scale of 0 to 1, where 1 means the least discrimination",
  wjp_2022: "on a scale of 0 to 1, where 1 means the least discrimination",
  wjp_change: "change on WJP's 0 to 1 scale since 2015; below zero, the country scores worse (more discrimination)",
  sigi: "on a scale of 0 to 100, where 0 means no discrimination and 100 the most",
  lit: "a ratio: 1 means young women and men read equally; below 1, young women are behind",
  land: "on a scale of 1 to 6, where 1 means no evidence of legal guarantees and 6 the highest guarantees",
  vdem_wcl: "on a scale of 0 to 1, where 1 means the most civil liberties for women",
  wbl: "on a scale of 0 to 100, where 100 means equal legal rights for women and men in all eight areas",
  gii: "on a scale of 0 to 1, where 0 means women and men are equal and 1 the most unequal",
  vdem_cl: "V-Dem's measurement scale has no fixed ends: 0 is roughly the average country, and higher means social groups enjoy civil liberties more equally",
  landmark: "on a scale of 1 to 4, where 1 means the law fully protects indigenous and community land and 4 not at all",
  pew_gri: "on a scale of 0 to 10, where 0 means no government restrictions on religion and 10 the most",
  pew_shi: "on a scale of 0 to 10, where 0 means no social hostility to religion and 10 the most",
  gdim: "on a scale of 0 to 1, where 0 means children's schooling does not follow their parents' and 1 that it follows it fully",
  gea: "out of 100; 100 would mean the company meets every indicator WBA assesses",
  geb: "out of 100; 100 would mean the company meets every indicator WBA assesses",
};
const scaleLine = (id) => SCALE[id] ? `<div class="meta">Score ${esc(SCALE[id])}</div>` : "";
const withScale = (id, html) => SCALE[id] ? String(html).replace(/(<div class="big"[^>]*>[\s\S]*?<\/div>)/, `$1${scaleLine(id)}`) : html;
"""

WJP_MEASURE_OLD = """      `<p class="where">${esc(x.measure || "")}. ${esc(x.scale || "")}.</p>` + histTable(hist) + srcBlock(r) + `</div>` });"""
WJP_MEASURE_NEW = """      `<p class="where">${esc(String(x.measure || "").replace(/^4\\.1\\s+/, ""))}: the World Justice Project's question 4.1 (the first question under Factor 4, Fundamental Rights, of its Rule of Law Index). The 4.1 is the question's number in WJP's index, not a score.</p>` + histTable(hist) + srcBlock(r) + `</div>` });"""


def common(s, name):
    if MARK in s:
        sys.exit(f"{name}: already patched")
    # --- styles
    s = rep(s, "</style>\n</head>", NEW_CSS + "</style>\n</head>", name=name)
    s = resub(s, r"/\* The basemap's own sound:.*?\.snd \.cr a\{color:inherit\}\n", "", name=name)
    # --- the sound row and its code go
    s = resub(s, r'<div class="snd" id="snd" hidden>.*?</div>\n', "", name=name)
    s = resub(s, r"/\* ---------- the sound of each basemap ---------- \*/.*?(?=/\* ---------- stars behind)", "", name=name)
    s = rep(s, "BASE = b; recolour(); sndFollow();", "BASE = b; recolour();", name=name)
    # --- zoom buttons in the top row; the map can be dragged past its edges, so boxes near them can be scrolled into view
    s = rep(s, '<div class="bm" id="bm">', '<button type="button" class="zb" id="zin" title="Zoom in" aria-label="Zoom in">+</button><button type="button" class="zb" id="zout" title="Zoom out" aria-label="Zoom out">\u2212</button>\n<div class="bm" id="bm">', name=name)
    s = rep(s, """const map = L.map("map", { preferCanvas: true, worldCopyJump: false, zoomControl: false, minZoom: 1, zoomSnap: 0.5,
  maxBounds: [[-89, -330], [89, 330]], maxBoundsViscosity: 0.3 }).setView([22, 10], 2);
L.control.zoom({ position: "topright" }).addTo(map);""",
            """const map = L.map("map", { preferCanvas: true, worldCopyJump: false, zoomControl: false, minZoom: 1, maxZoom: 18, zoomSnap: 0.5 }).setView([22, 10], 2);
// boxes keep clear of the panel at left and the boxes at right when they open
L.Popup.mergeOptions({ autoPanPaddingTopLeft: L.point(20, 70), autoPanPaddingBottomRight: L.point(20, 24), maxWidth: 380 });""", name=name)
    s = rep(s, """GLOBE.map.addControl(new maplibregl.NavigationControl({ showCompass: false }), "top-right");\n""", "", name=name)
    # --- Relief keeps showing at every zoom (its tiles stop at 13 and are enlarged beyond)
    s = rep(s, 'relief: L.tileLayer(ESRI + "World_Shaded_Relief/MapServer/tile/{z}/{y}/{x}", { ...TILE, maxZoom: 13,',
            'relief: L.tileLayer(ESRI + "World_Shaded_Relief/MapServer/tile/{z}/{y}/{x}", { ...TILE, maxNativeZoom: 13, maxZoom: 18,', name=name)
    s = rep(s, 'const LABELS = L.tileLayer(ESRI + "Canvas/World_Dark_Gray_Reference/MapServer/tile/{z}/{y}/{x}", { ...TILE, maxZoom: 16,',
            'const LABELS = L.tileLayer(ESRI + "Canvas/World_Dark_Gray_Reference/MapServer/tile/{z}/{y}/{x}", { ...TILE, maxNativeZoom: 16, maxZoom: 18,', name=name)
    # --- every point layer on at first
    s = rep(s, """for (const r of ROWS) r.on = r.id === "wjp" || (r.shape !== "area" && r.id !== "ucdp_eth");   // the 105,000 battle events are left off at first so the map opens quickly""",
            """for (const r of ROWS) r.on = r.id === "wjp" || r.shape !== "area";   // every point layer is on from the start""", name=name)
    # --- the dot canvas follows zooming and panning; labels can be clicked
    s = rep(s, PTCANVAS_OLD, PTCANVAS_NEW, name=name)
    s = rep(s, "    g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, W, H);", "    g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, W, H); this._labs = [];", name=name)
    s = rep(s, DRAW_LABEL_OLD, DRAW_LABEL_NEW, name=name)
    s = rep(s, HITS_OLD, HITS_NEW, name=name)
    s = rep(s, """  let here = PTS.hits(e.containerPoint, 6).map((h) => ({""",
            """  const lab = PTS.labelHits(e.containerPoint);
  let here = (lab.length ? lab : PTS.hits(e.containerPoint, 6)).map((h) => ({""", name=name)
    s = rep(s, GLOBE_LABEL_OLD, GLOBE_LABEL_NEW, name=name)
    # --- boxes stay on screen
    s = rep(s, """function openBox(html, latlng) { L.popup({ maxWidth: 380, autoPanPaddingTopLeft: L.point(20, 70), autoPanPaddingBottomRight: L.point(20, 20) }).setLatLng(latlng).setContent(html).openOn(map); }""",
            """function padTL() { const sd = document.getElementById("side"), r = sd.getBoundingClientRect(); return L.point(window.innerWidth > 760 && !sd.classList.contains("rolled") ? r.right + 16 : 16, 70); }
function padBR() { const pd = document.getElementById("pdet"), pb = document.getElementById("pbox"); let x = 20, y = 24;
  if (window.innerWidth > 760 && pb && !pb.hidden) x = Math.max(x, window.innerWidth - pb.getBoundingClientRect().left + 12);
  if (pd && !pd.hidden && window.innerWidth > 760) y = Math.max(y, window.innerHeight - pd.getBoundingClientRect().top + 12); return L.point(x, y); }
function openBox(html, latlng) { L.popup({ maxWidth: 380, autoPanPaddingTopLeft: padTL(), autoPanPaddingBottomRight: padBR() }).setLatLng(latlng).setContent(html).openOn(map); }
// on the globe, a box that opens past an edge of the screen moves the globe until the whole box is in view
function gFit(pop) {
  const go = () => { const el = pop.getElement(); if (!el || !GLOBE.map) return;
    const r = el.getBoundingClientRect(), c = GLOBE.map.getContainer().getBoundingClientRect(), tl = padTL(), m = 14;
    const L0 = c.left + tl.x, T0 = c.top + 60, R0 = c.right - m, B0 = c.bottom - m;
    let dx = 0, dy = 0;
    if (r.width < R0 - L0) { if (r.left < L0) dx = r.left - L0; else if (r.right > R0) dx = r.right - R0; }
    if (r.top < T0) dy = r.top - T0; else if (r.bottom > B0) dy = Math.min(r.bottom - B0, r.top - T0);
    if (dx || dy) GLOBE.map.panBy([dx, dy], { duration: 350 }); };
  requestAnimationFrame(() => requestAnimationFrame(go)); setTimeout(go, 700);
}""", name=name)
    s = rep(s, """  const pop = L.popup({ maxWidth: 360 }).setLatLng(e.latlng).setContent(listBox(here)).openOn(map);""",
            """  const pop = L.popup({ maxWidth: 360, autoPanPaddingTopLeft: padTL(), autoPanPaddingBottomRight: padBR() }).setLatLng(e.latlng).setContent(listBox(here)).openOn(map);""", name=name)
    s = rep(s, """  const show = async (h) => { pop.setHTML("<div class='ch-pop'><p class='where'>reading…</p></div>"); let html; try { html = await h.html(); } catch (err) { html = `<div class="ch-pop"><p class="where">This record's box could not be built (${esc(err.message)}).</p></div>`; } pop.setHTML(withLayerBar(html, h.id)); };
  if (here.length === 1) { pop.addTo(GLOBE.map); show(here[0]); return; }""",
            """  const show = async (h) => { pop.setHTML("<div class='ch-pop'><p class='where'>reading…</p></div>"); let html; try { html = await h.html(); } catch (err) { html = `<div class="ch-pop"><p class="where">This record's box could not be built (${esc(err.message)}).</p></div>`; } pop.setHTML(withLayerBar(html, h.id)); gFit(pop); };
  if (here.length === 1) { pop.addTo(GLOBE.map); show(here[0]); return; }""", name=name)
    s = rep(s, """  pop.setHTML(listBox(here)).addTo(GLOBE.map);""", """  pop.setHTML(listBox(here)).addTo(GLOBE.map); gFit(pop);""", name=name)
    # --- Points on / off turns every point layer on or off
    s, n = POINTTG_OLD.subn(POINTTG_NEW, s)
    if n != 1: sys.exit(f"[{name}] pointtg")
    # --- the panel rolls up to its title
    s = rep(s, PULL_OLD, PULL_NEW, name=name)
    s = rep(s, PULL_T_OLD, PULL_T_NEW, name=name)
    s = rep(s, """  const toggle = () => { if (side.classList.contains("rolled")) { side.style.height = full || ""; side.classList.remove("rolled"); btn.textContent = "Pull up"; } else { full = side.style.height || ""; setH(0); } };""",
            """  const toggle = () => { if (side.classList.contains("rolled")) { side.style.height = full || ""; side.classList.remove("rolled"); btn.textContent = "Pull up"; } else { full = side.style.height || ""; side.classList.add("rolled"); setH(0); } setTimeout(placeBoxes, 260); };""", name=name)
    # --- scales under every score
    s = rep(s, "/* ---------- embedded country shapes", SCALE_JS + "\n/* ---------- embedded country shapes", name=name)
    s = rep(s, WJP_MEASURE_OLD, WJP_MEASURE_NEW, name=name)
    s = rep(s, """    feats.push({ iso3, name: x.name, v, col: rp.colourOf(v), box: `<div class="ch-pop"><h3>${esc(x.name)}</h3><div class="meta">${esc(r.boxTitle)}</div><div class="big">${esc(big)}</div>` +""",
            """    feats.push({ iso3, name: x.name, v, col: rp.colourOf(v), box: `<div class="ch-pop"><h3>${esc(x.name)}</h3><div class="meta">${esc(r.boxTitle)}</div><div class="big">${esc(big)}${r.field === "change_since_2015" ? "" : ` <span style="font-size:13px;font-weight:400;color:var(--mute)">out of 1</span>`}</div>${scaleLine(r.id)}` +""", name=name)
    s = rep(s, """    feats.push({ iso3, name: x.name, v: x.v, col: rp.colourOf(x.v), box: `<div class="ch-pop"><h3>${esc(x.name)}</h3><div class="meta">${esc(title)}</div><div class="big">${esc(say(x.v))}</div>` +""",
            """    feats.push({ iso3, name: x.name, v: x.v, col: rp.colourOf(x.v), box: `<div class="ch-pop"><h3>${esc(x.name)}</h3><div class="meta">${esc(title)}</div><div class="big">${esc(say(x.v))}</div>${scaleLine(r.id)}` +""", name=name)
    s = rep(s, """  for (const [iso3, x, v] of vals) feats.push({ iso3, name: x.name || BOUNDS_NAME[iso3] || iso3, v, col: v == null || v === "" ? NEUTRAL : rp.colourOf(v), box: r.box(x, iso3, v) });""",
            """  for (const [iso3, x, v] of vals) feats.push({ iso3, name: x.name || BOUNDS_NAME[iso3] || iso3, v, col: v == null || v === "" ? NEUTRAL : rp.colourOf(v), box: withScale(r.id, r.box(x, iso3, v)) });""", name=name)
    s = rep(s, """    `<div class="meta">${esc(row.boxTitle)}, 2025</div><div class="big">${esc(num(sc, 1))}</div>` +""",
            """    `<div class="meta">${esc(row.boxTitle)}, 2025</div><div class="big">${esc(num(sc, 1))} <span style="font-size:13px;font-weight:400;color:var(--mute)">out of 100</span></div>${scaleLine(row.id)}` +""", name=name)
    s = rep(s, """BANDS.map(([a, b], i) => [String(i), i === 3 ? `score ${a} or more` : `${a} to under ${b}`]), "Score in 2025");""",
            """BANDS.map(([a, b], i) => [String(i), i === 3 ? `score ${a} or more` : `${a} to under ${b}`]), "Score in 2025, out of 100");""", name=name)
    s = rep(s, """i === 3 ? `score ${a} or more` : `score ${a} to under ${b}`]), [pcol(r.pc, 0), "at its headquarters"]""",
            """i === 3 ? `score ${a} or more (out of 100)` : `score ${a} to under ${b} (out of 100)`]), [pcol(r.pc, 0), "at its headquarters"]""", name=name)
    # --- the country colour ramps: none purple
    s = rep(s, """  plum: ["#e6dbe8", "#c7aecd", "#a283ab", "#7b5a86", "#53395e"],
  rose: ["#ecd8dc", "#d0a3ae", "#ad7083", "#86445c", "#5b273b"],""",
            """  plum: ["#e6ddd7", "#ccb0a6", "#a67b70", "#7a4942", "#4d2522"],   // oxblood (was plum)
  rose: ["#dfe3d8", "#b9c2ab", "#8f9b7c", "#66724f", "#424b31"],   // sage (was rose)""", name=name)
    s = rep(s, """  --bg:#100e12; --panel:#17141a; --panel2:#201c24; --line:#342e39; --ink:#ebe7ea; --mute:#aaa2ac; --faint:#81788a;
  --link:#c3b3cc; --acc:#8b7393;""",
            """  --bg:#0f1113; --panel:#15181b; --panel2:#1d2125; --line:#2f353a; --ink:#e8e7e4; --mute:#a7aaad; --faint:#7e8388;
  --link:#a9bdd0; --acc:#7f93a6;""", name=name)
    # --- zoom buttons, placing the boxes at right
    s = rep(s, """document.getElementById("viewsw").addEventListener("click", (e) => { const v = e.target.dataset.v; if (v) setGlobe(v === "globe"); });""",
            """document.getElementById("viewsw").addEventListener("click", (e) => { const v = e.target.dataset.v; if (v) setGlobe(v === "globe"); });
document.getElementById("zin").addEventListener("click", () => { if (GLOBE.on && GLOBE.map) GLOBE.map.zoomIn(); else map.zoomIn(); });
document.getElementById("zout").addEventListener("click", () => { if (GLOBE.on && GLOBE.map) GLOBE.map.zoomOut(); else map.zoomOut(); });""", name=name)
    s = rep(s, "/* ---------- start ---------- */", PATBOX_JS + "\n/* ---------- start ---------- */", name=name)
    s = rep(s, "  setGlobe(true);\n  tick();\n})();", "  setGlobe(true);\n  tick();\n  patInit();\n})();", name=name)
    s = rep(s, '<div id="info" hidden>', PATBOX_HTML + '<div id="info" hidden>', name=name)
    # --- pattern areas, links and places on the globe; pattern places can be clicked there
    s = rep(s, """  GLOBE.map.getSource("pts").setData({ type: "FeatureCollection", features: pts });""",
            """  patGlobe(areas, pts);
  GLOBE.map.getSource("pts").setData({ type: "FeatureCollection", features: pts });""", name=name)
    s = rep(s, """  if (!here.length) here = areasAt(ll.lng, ll.lat);
  if (!here.length) return;
  const pop = new maplibregl.Popup({ maxWidth: "380px", className: "gpop" }).setLngLat(e.lngLat);""",
            """  if (!here.length) { const pp = patPlaceAt(m, e.point); if (pp) { const pop = new maplibregl.Popup({ maxWidth: "380px", className: "gpop" }).setLngLat([pp.lon, pp.lat]).setHTML(pp.html).addTo(m); gFit(pop); return; } }
  if (!here.length) here = areasAt(ll.lng, ll.lat);
  if (!here.length) return;
  const pop = new maplibregl.Popup({ maxWidth: "380px", className: "gpop" }).setLngLat(e.lngLat);""", name=name)
    s = rep(s, """function areasAt(lon, lat) {   // every shaded area under the spot
  const out = [];""", """function areasAt(lon, lat) {   // every shaded area under the spot
  const out = patAreasAt(lon, lat);""", name=name)
    s = rep(s, "<script>\n\"use strict\";", "<script>\n\"use strict\";\n" + MARK, name=name)
    return s


PATBOX_HTML = """<div id="pbox" hidden></div>
<div id="pdet" hidden role="dialog" aria-label="Writeup"><div id="pdetbar"><span class="k" id="pdetk"></span><button type="button" id="pdetx" title="Close" aria-label="Close">\u2715</button></div><div id="pdetbody"></div></div>
"""

PATBOX_JS = r"""
/* ---------- patterns behind the scenes, and reference essays: their own box at right (round of 19 December) ----------
   Not layers: a pattern is opened from the box, colours the countries by their part in it, draws its documented
   links and key places, and opens its writeup in a box low on the screen with the map moved into the space above.
   Opening it again, or the box's ✕, closes it. An essay opens in the same box and leaves the map as it is. */
const PAT_FILE = MAP_KIND === "viol" ? "hate_patterns.json" : "discrimination_patterns.json";
const PAT = { D: null, cur: null, essay: null, open: "pat", layer: null };
const PAT_PAL = () => [RAMP.plum[4], RAMP.teal[3], RAMP.taupe[3], RAMP.slate[3]];
const PAT_LINE = () => (BASE === "night" || BASE === "jurassic" || BASE === "hell") ? "#e8cfc9" : "#4a1c22";
function gcArc(a, b, n = 40) {
  const r = Math.PI / 180, l1 = a[0] * r, p1 = a[1] * r, l2 = b[0] * r, p2 = b[1] * r;
  const d = 2 * Math.asin(Math.sqrt(Math.sin((p2 - p1) / 2) ** 2 + Math.cos(p1) * Math.cos(p2) * Math.sin((l2 - l1) / 2) ** 2)); if (!d) return [a, b];
  const out = []; for (let i = 0; i <= n; i++) { const f = i / n, A1 = Math.sin((1 - f) * d) / Math.sin(d), B1 = Math.sin(f * d) / Math.sin(d);
    const x = A1 * Math.cos(p1) * Math.cos(l1) + B1 * Math.cos(p2) * Math.cos(l2), y = A1 * Math.cos(p1) * Math.sin(l1) + B1 * Math.cos(p2) * Math.sin(l2), z = A1 * Math.sin(p1) + B1 * Math.sin(p2);
    out.push([Math.atan2(y, x) / r, Math.atan2(z, Math.hypot(x, y)) / r]); }
  for (let i = 1; i < out.length; i++) { while (out[i][0] - out[i - 1][0] > 180) out[i][0] -= 360; while (out[i][0] - out[i - 1][0] < -180) out[i][0] += 360; }
  return out;
}
const linkOrSrc = (u, t) => u ? A(u, t) : esc(t);
const paras = (t) => String(t || "").split(/\n\n+/).map((x) => `<p>${esc(x)}</p>`).join("");
function patRoles(P) { return [...new Set((P.countries || []).map((c) => c.role))]; }
function patWrite(P) {
  const pal = PAT_PAL(), roles = patRoles(P), lc = PAT_LINE();
  const sec = (t, h, open) => h ? `<details${open ? " open" : ""}><summary>${esc(t)}</summary>${h}</details>` : "";
  const key = `<div class="pkey">${roles.map((r, i) => `<i style="background:${pal[i % 4]}"></i><span>${esc(r)}</span>`).join("")}` +
    ((P.links || []).length ? `<i class="ln" style="--c:${lc}"></i><span>documented link (click a line for what it is)</span>` : "") +
    ((P.places || []).length ? `<i class="dt" style="background:${lc}"></i><span>key place (click it for what happened there)</span>` : "") + `</div>`;
  return `<h3>${esc(P.title)}</h3><p class="hook">${esc(P.hook || "")}</p>${key}${paras(P.summary)}` +
    sec(`Country by country (${(P.countries || []).length})`, (P.countries || []).length ? `<ul>${P.countries.map((c) => `<li><b>${esc(BOUNDS_NAME[c.iso3] || c.iso3)}</b> · ${esc(c.role)}${c.note ? `: ${esc(c.note)}` : ""}</li>`).join("")}</ul>` : "") +
    sec(`Timeline (${(P.timeline || []).length})`, (P.timeline || []).length ? tbl(["Year", "What happened"], P.timeline.map((t) => [esc(t.year), t.source_url ? `${esc(t.event)} ${A(t.source_url, "source")}` : esc(t.event)])) : "") +
    sec(`Confirmed by (${(P.confirmed_by || []).length})`, (P.confirmed_by || []).length ? `<ul>${P.confirmed_by.map((c) => `<li>${linkOrSrc(c.url, c.title)}</li>`).join("")}</ul>` : "") +
    sec(`One source's word only (${(P.claims_per_author || []).length})`, (P.claims_per_author || []).length ? `<ul>${P.claims_per_author.map((c) => `<li><b>${esc(c.author)}</b>${c.work ? `, ${esc(c.work)}` : ""}: ${esc(c.claim)}${c.status ? ` <span class="where">${esc(c.status)}</span>` : ""}</li>`).join("")}</ul>` : "") +
    sec(`Not proven (${(P.uncertain || []).length})`, (P.uncertain || []).length ? `<ul>${P.uncertain.map((u) => `<li>${esc(u)}</li>`).join("")}</ul>` : "") +
    (P.made_from_layers ? `<p class="where">Counted from this map's own layers, not researched separately.</p>` : "");
}
function essayWrite(E) {
  return `<h3>${esc(E.title)}</h3><p class="hook">${esc(E.kick || "")}</p><div class="ess">${E.html || ""}</div>` +
    ((E.src || []).length ? `<details><summary>Sources (${E.src.length})</summary><ul>${E.src.map((x) => `<li>${linkOrSrc(x.u, x.t)}</li>`).join("")}</ul></details>` : "");
}
function patCountryBox(P, c) {
  return `<div class="ch-pop"><h3>${esc(BOUNDS_NAME[c.iso3] || c.iso3)}</h3><div class="meta">${esc(P.title)} · ${esc(c.role)}</div><p>${esc(c.note || "")}</p><p><a href="#" data-patshow="1">Show the whole writeup</a></p></div>`;
}
function patAreasAt(lon, lat) {
  const P = PAT.cur; if (!P) return [];
  const iso = countryAt(lon, lat), c = iso && (P.countries || []).find((x) => x.iso3 === iso);
  return c ? [{ id: null, name: BOUNDS_NAME[iso] || iso, kind: "Pattern: " + P.title, html: () => patCountryBox(P, c) }] : [];
}
function patDraw() {
  if (PAT.layer) { map.removeLayer(PAT.layer); PAT.layer = null; }
  const P = PAT.cur;
  if (P) {
    const pal = PAT_PAL(), roles = patRoles(P), lc = PAT_LINE(), by = {};
    for (const c of P.countries || []) by[c.iso3] = pal[roles.indexOf(c.role) % 4];
    const g = L.layerGroup();
    L.geoJSON(BOUNDS, { filter: (f) => !!by[f.properties.iso3], interactive: false, pane: "shade", style: (f) => ({ color: "#0e1012", weight: 0.7, fillColor: by[f.properties.iso3], fillOpacity: 0.66 }) }).addTo(g);
    for (const l of P.links || []) { if (!l.a || !l.b) continue; const arc = gcArc(l.a, l.b);
      const pop = `<div class="ch-pop"><h3>${esc(l.from)} \u2192 ${esc(l.to)}</h3><div class="meta">${esc(l.years || "")}</div><p>${esc(l.label || "")}</p>${l.source_url ? `<p>${A(l.source_url, "Source")}</p>` : ""}<p class="where">Part of: ${esc(P.title)}</p></div>`;
      const shifts = [0]; if (arc.some(([x]) => x > 180)) shifts.push(-360); if (arc.some(([x]) => x < -180)) shifts.push(360);
      for (const sh of shifts) L.polyline(arc.map(([x, y]) => [y, x + sh]), { color: lc, weight: 1.8, opacity: 0.9, dashArray: "5 4", bubblingMouseEvents: false }).bindPopup(pop, { maxWidth: 360 }).addTo(g); }
    for (const p of P.places || []) { if (p.lat == null || p.lon == null) continue;
      L.circleMarker([p.lat, p.lon], { radius: 5.5, color: lc === "#4a1c22" ? "#f3efe9" : "#141618", weight: 1.2, fillColor: lc, fillOpacity: 0.95, bubblingMouseEvents: false }).bindPopup(patPlaceHtml(P, p), { maxWidth: 360 }).addTo(g); }
    PAT.layer = g.addTo(map);
  }
  globeSoon();
}
const patPlaceHtml = (P, p) => `<div class="ch-pop"><h3>${esc(p.name)}</h3><div class="meta">${esc(p.year || "")}</div><p>${esc(p.note || "")}</p>${p.source_url ? `<p>${A(p.source_url, "Source")}</p>` : ""}<p class="where">Part of: ${esc(P.title)}</p></div>`;
function patGlobe(areas, pts) {
  const P = PAT.cur; if (!P) return;
  const pal = PAT_PAL(), roles = patRoles(P), lc = PAT_LINE(), shapeOf = {};
  for (const f of BOUNDS.features) shapeOf[f.properties.iso3] = f.geometry;
  for (const c of P.countries || []) if (shapeOf[c.iso3]) areas.push({ type: "Feature", geometry: shapeOf[c.iso3], properties: { c: pal[roles.indexOf(c.role) % 4], lc: "#0e1012", o: 0.62 } });
  for (const l of P.links || []) if (l.a && l.b) areas.push({ type: "Feature", geometry: { type: "LineString", coordinates: gcArc(l.a, l.b) }, properties: { c: lc, lc, o: 0 } });
  for (const p of P.places || []) if (p.lat != null) pts.push({ type: "Feature", geometry: { type: "Point", coordinates: [p.lon, p.lat] }, properties: { r: 5.5, c: lc, fo: 0.95, sc: lc === "#4a1c22" ? "#f3efe9" : "#141618", sw: 1.2 } });
}
function patPlaceAt(m, pt) {
  const P = PAT.cur; if (!P) return null;
  for (const p of P.places || []) { if (p.lat == null) continue; const q = globeOnScreen(m, p.lon, p.lat); if (q && Math.hypot(q.x - pt.x, q.y - pt.y) <= 10) return { lat: p.lat, lon: p.lon, html: patPlaceHtml(P, p) }; }
  return null;
}
function patBounds(P) {
  let w = 180, s = 90, e = -180, n = -90;
  const add = (lon, lat) => { w = Math.min(w, lon); e = Math.max(e, lon); s = Math.min(s, lat); n = Math.max(n, lat); };
  const isos = new Set((P.countries || []).map((c) => c.iso3));
  for (const f of BOUNDS.features) if (isos.has(f.properties.iso3)) { const walk = (c) => { if (typeof c[0] === "number") add(c[0], c[1]); else c.forEach(walk); }; walk(f.geometry.coordinates); }
  for (const p of P.places || []) if (p.lat != null) add(p.lon, p.lat);
  if (e - w > 300) { w = -170; e = 190; }   // spread round the world: show it all
  return w <= e ? [[Math.max(-60, s), w], [Math.min(78, n), e]] : null;
}
function patFit(P) {
  const b = patBounds(P); if (!b) return;
  const tl = padTL(), br = padBR();
  if (GLOBE.on && GLOBE.map) { try { GLOBE.map.fitBounds([[b[0][1], b[0][0]], [b[1][1], b[1][0]]], { padding: { top: 70, left: tl.x, right: br.x, bottom: br.y + 10 }, maxZoom: 4, duration: 1200 }); } catch (err) { /* stays where it is */ } }
  else map.flyToBounds(b, { paddingTopLeft: [tl.x, 70], paddingBottomRight: [br.x, br.y + 10], maxZoom: 5, duration: 1.1 });
}
function showDet(kind, html) {
  const el = document.getElementById("pdet");
  document.getElementById("pdetk").textContent = kind;
  const body = document.getElementById("pdetbody"); body.innerHTML = html; body.scrollTop = 0;
  el.hidden = false;
}
function closeDet() {
  document.getElementById("pdet").hidden = true;
  const had = !!PAT.cur; PAT.cur = null; PAT.essay = null; patBuild();
  if (had) patDraw();
}
async function patData() { if (!PAT.D) PAT.D = await dataFile(PAT_FILE); return PAT.D; }
async function openPattern(id) {
  const D = await patData(), P = (D.patterns || []).find((x) => x.id === id); if (!P) return;
  if (PAT.cur && PAT.cur.id === id) return closeDet();
  map.closePopup(); document.querySelectorAll(".maplibregl-popup").forEach((p) => p.remove());
  PAT.cur = P; PAT.essay = null; PAT.open = "pat";
  showDet("Pattern behind the scenes", patWrite(P)); patBuild(); patDraw();
  setTimeout(() => patFit(P), 60);
}
async function openEssay(id) {
  const D = await patData(), E = (D.essays || []).find((x) => x.id === id); if (!E) return;
  if (PAT.essay && PAT.essay.id === id) return closeDet();
  const had = !!PAT.cur; PAT.cur = null; PAT.essay = E; PAT.open = "essay";
  showDet("Reference essay", essayWrite(E)); patBuild(); if (had) patDraw();
}
const PAT_INTRO = {
  pat: MAP_KIND === "viol"
    ? "The structures behind the violence rather than single events: who organises, inspires, funds, shelters and protects the people behind it, and what may grow next. Pick one to colour the countries by their part in it and draw its documented links; its writeup opens below. Click it again to close it."
    : "The structures behind discrimination rather than single records: laws copied from country to country, policies that travelled, and the institutions that carried them. Pick one to colour the countries by their part in it and draw its documented links; its writeup opens below. Click it again to close it.",
  essay: "Longer essays that each take one of the main criticisms made about discrimination and the law, gather the evidence for it from across this map's layers and sources, and give the reply usually made to it. The last sets out the case made against anti-discrimination law itself.",
};
function patBuild() {
  const D = PAT.D, el = document.getElementById("pbox"); if (!D) return;
  const secs = [["pat", "Patterns behind the scenes", D.patterns || []], ["essay", "Reference essays", D.essays || []]].filter((x) => x[2].length);
  if (!secs.length) { el.hidden = true; return; }
  el.hidden = false;
  el.innerHTML = secs.map(([k, t, list]) => { const open = PAT.open === k;
    return `<div class="psec${open ? " open" : ""}" data-sec="${k}"><button type="button" class="phead" aria-expanded="${open}"><span class="ar">${open ? "\u25be" : "\u25b8"}</span>${esc(t)}<span class="kn">${list.length}</span></button>` +
      `<div class="pbody"${open ? "" : " hidden"}><p class="pintro">${esc(PAT_INTRO[k])}</p>${list.map((x) => { const on = k === "pat" ? PAT.cur && PAT.cur.id === x.id : PAT.essay && PAT.essay.id === x.id;
        return `<button type="button" class="pitem${on ? " on" : ""}" data-${k}="${esc(x.id)}" title="${on ? "Open now. Click to close it" : "Open it"}">${esc(x.title)}<small>${esc(x.hook || x.kick || "")}</small></button>`; }).join("")}</div></div>`; }).join("");
  placeBoxes();
}
function placeBoxes() {
  const tr = document.getElementById("tr"), pb = document.getElementById("pbox"), lg = document.getElementById("legendbox"); if (!tr || !pb) return;
  const mobile = window.innerWidth <= 760, top = Math.round(tr.getBoundingClientRect().bottom + 8);
  pb.style.top = mobile ? "" : top + "px";
  if (!mobile && lg) { const free = window.innerHeight - top - 40; pb.style.maxHeight = Math.max(120, Math.round(free * 0.55)) + "px"; lg.style.maxHeight = Math.max(110, Math.round(free * 0.42)) + "px"; }
  if (!mobile) { const sd = document.getElementById("side"), r = sd.getBoundingClientRect(), pd = document.getElementById("pdet");
    pd.style.left = Math.round(r.right + 12) + "px"; pd.style.right = (window.innerWidth > 1100 ? Math.round(window.innerWidth - pb.getBoundingClientRect().left + 12) : 10) + "px"; }
}
window.addEventListener("resize", placeBoxes);
document.addEventListener("click", (e) => {
  const h = e.target.closest("#pbox .phead"); if (h) { const k = h.parentElement.dataset.sec; PAT.open = PAT.open === k ? "" : k; patBuild(); return; }
  const p = e.target.closest("[data-pat]"); if (p) { e.preventDefault(); openPattern(p.dataset.pat); return; }
  const s = e.target.closest("[data-essay]"); if (s) { e.preventDefault(); openEssay(s.dataset.essay); return; }
  const w = e.target.closest("[data-patshow]"); if (w && PAT.cur) { e.preventDefault(); showDet("Pattern behind the scenes", patWrite(PAT.cur)); return; }
});
document.getElementById("pdetx").addEventListener("click", closeDet);
document.addEventListener("keydown", (e) => { if (e.key === "Escape" && !document.getElementById("pdet").hidden && INFO.hidden) closeDet(); });
async function patInit() {
  if (window.innerWidth <= 760) PAT.open = "";
  try { await patData(); patBuild(); } catch (err) { /* no patterns file beside this map: the box stays hidden */ }
  placeBoxes();
}
"""


def viol_only(s, name):
    # patterns leave the list of layers: no row, no group, no "Open the story" links
    s = resub(s, r"  /\* PATTERNS-ROWS-START \*/.*?/\* PATTERNS-ROWS-END \*/\n", "", name=name)
    s = resub(s, r'  \["patterns", "Patterns behind the scenes",.*?\],\n', "", name=name)
    s = resub(s, r"/\* PATTERNS-CODE-START.*?/\* PATTERNS-CODE-END \*/\n", "", name=name)
    s = rep(s, "const LOADERS = { geo: loadGeo, pattern: loadPattern,", "const LOADERS = { geo: loadGeo,", name=name)
    s = resub(s, r"  for \(const row of ROWS\) \{ const sh = SHADES\[row\.id\]; if \(!sh \|\| !ON\.has\(row\.id\) \|\| !sh\.lines\) continue;   /\* pattern lines and places \*/\n.*?\n.*?\n.*?\n", "", name=name)
    s = rep(s, "(VIOLENCE.has(r.id) || r.g === \"patterns\")", "VIOLENCE.has(r.id)", name=name)
    s = resub(s, r"<p><b>Patterns behind the scenes\.</b>.*?</p>\n",
              "<p><b>Patterns behind the scenes.</b> These are not layers. They sit in their own box at the right of the screen, and each shows a structure behind the violence rather than single events: attackers who copied earlier attackers, networks that cross borders, movements and militias of many kinds and the groups they target, extremists found inside police and armies, havens for fugitives, money and laws exported abroad, broadcasts and rumours that came before killings, spikes after trigger events, and published forecasts of mass killing. Opening one colours the countries by their part in it, draws its documented links and key places, and opens its writeup in a box low on the screen with a timeline and every source. Only what court rulings, inquiries, official records, peer-reviewed studies or two reputable outlets confirm is stated as fact; what rests on one source, and what is suspected but unproven, are listed apart. Two patterns are counted from this map's own layers.</p>\n", name=name)
    s = rep(s, "<h1>Hate Violence Map</h1>", '<h1><span class="cap">H</span>ate Violence Map</h1>', name=name)
    return s


def disc_only(s, name):
    s = resub(s, r"(<p><b>Culprit layers from Wikidata\.</b>)",
              "<p><b>Patterns behind the scenes and reference essays.</b> These are not layers. They sit in their own box at the right of the screen. A pattern shows a structure behind discrimination rather than single records, such as a law copied from one country to many, or a policy that travelled between governments; opening one colours the countries by their part in it, draws its documented links and key places, and opens its writeup in a box low on the screen with a timeline and every source. Only what court rulings, official records, inquiries, peer-reviewed studies or two reputable sources confirm is stated as fact; what rests on one source, and what is unproven, are listed apart. Each reference essay takes one of the main criticisms made about discrimination and the law, gathers the evidence for it, and gives the reply usually made to it; the last sets out the case made against anti-discrimination law itself.</p>\n\\1", name=name)
    return s


for f in FILES:
    s = open(f, encoding="utf-8").read()
    s = common(s, f)
    s = viol_only(s, f) if "hate_violence" in f else disc_only(s, f)
    s = recolour_file(s)
    open(f, "w", encoding="utf-8").write(s)
    print("patched", f, len(s))
