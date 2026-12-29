#!/usr/bin/env python3
"""Layout patch for us_interventions.html (29 December 2026).
- left column: the title box and the news wire share one column; when one is folded the other takes the space, and the lower one sits under the upper one
- Whole World button and zoom buttons moved beside the Global Summary box
- Basemap box: a Place names tick box
Usage: python3 ui.py us_interventions.html
"""
import sys
p = sys.argv[1]; h = open(p, encoding='utf-8').read()
def sub(a, b):
    global h
    if h.count(a) != 1: raise SystemExit('anchor count %d: %s' % (h.count(a), a[:80]))
    h = h.replace(a, b)
css = """
/* ---------- columns that close up when a box is folded ---------- */
@media (min-width:821px){
#lcol{position:absolute;z-index:800;top:12px;left:12px;bottom:34px;width:330px;display:flex;flex-direction:column;gap:12px;pointer-events:none}
#lcol>#key,#lcol>#wire{pointer-events:auto;position:relative!important;top:auto!important;left:auto!important;right:auto!important;bottom:auto!important;box-sizing:border-box;width:330px!important}
#lcol>#key{flex:0 1 auto;min-height:0;max-height:none!important}
#lcol>#key.min{flex:0 0 auto;max-width:none}
#lcol>#wire{flex:1 1 0;height:auto!important;min-height:0}
#lcol>#wire.min{flex:0 0 auto}
#lcol:has(#wire:not(.min))>#key:not(.min){max-height:calc(50% - 6px)!important}
#rcol>#legBox{margin-top:0!important}
#rcol>#mapTools{position:absolute!important;top:0;right:100%;margin-right:10px;display:flex;flex-direction:row-reverse;align-items:flex-start;gap:8px;pointer-events:auto}
#mapTools #worldBtn{position:static!important;white-space:nowrap}
#mapTools .maplibregl-ctrl{margin:0!important;float:none!important;pointer-events:auto}
}
"""
sub("</style> </head>" if "</style> </head>" in h else "</style>\n</head>", css + ("</style> </head>" if "</style> </head>" in h else "</style>\n</head>"))
sub("""map.addControl(new maplibregl.NavigationControl({ showCompass: false }), "bottom-right");""",
"""map.addControl(new maplibregl.NavigationControl({ showCompass: false }), "bottom-right");
(function () {
  if (window.innerWidth <= 820) return;
  const q = (s) => document.querySelector(s);
  const rc = q("#rcol"), wb = q("#worldBtn"), k = q("#key"), w = q("#wire");
  if (rc && wb) { const t = document.createElement("div"); t.id = "mapTools"; rc.appendChild(t); t.appendChild(wb); const g = q(".maplibregl-ctrl-bottom-right .maplibregl-ctrl-group"); if (g) t.appendChild(g); }
  if (k && w) { const lc = document.createElement("div"); lc.id = "lcol"; k.parentNode.insertBefore(lc, k); lc.appendChild(k); lc.appendChild(w); }
})();
const PNH = {};
function applyPN() {
  try {
    const ls = (map.getStyle().layers || []).filter((l) => l.type === "symbol" && /^outline-/.test(l.id));
    if (window.__pn === false) ls.forEach((l) => { if ((map.getLayoutProperty(l.id, "visibility") || "visible") !== "none") { map.setLayoutProperty(l.id, "visibility", "none"); PNH[l.id] = 1; } });
    else Object.keys(PNH).forEach((id) => { if (map.getLayer(id)) map.setLayoutProperty(id, "visibility", "visible"); delete PNH[id]; });
  } catch (e) {}
}
map.on("styledata", () => { if (window.__pn === false) applyPN(); });""")
sub("""'</label>').join("") + '</div>' +\n    '<div class="psec">View</div>""",
"""'</label>').join("") + '</div>' + '<label class="chk" style="margin:7px 0 0" title="Show or hide the names of countries, seas and towns on the basemap"><input type="checkbox" id="pnChk"' + (window.__pn === false ? "" : " checked") + '> Place names</label>' +\n    '<div class="psec">View</div>""")
sub("""$$("#trBody input[name=basemap]").forEach((r) => r.addEventListener("change", () => BM.set(r.value)));""",
"""$$("#trBody input[name=basemap]").forEach((r) => r.addEventListener("change", () => BM.set(r.value)));   $("#pnChk").addEventListener("change", (e) => { window.__pn = e.target.checked; applyPN(); });""")
open(p, 'w', encoding='utf-8').write(h); print('ui ok', len(h))
