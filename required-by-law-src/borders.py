# -*- coding: utf-8 -*-
"""Every country's border on the map, and the country under the pointer lit up with its name, so that it is plain where to click."""
import re
LAYERS = '''  addL({ id: "cty-hov", type: "fill", source: "bounds", filter: ["==", ["get", "iso3"], ""], paint: { "fill-color": "#fff6dc", "fill-opacity": 0.2 } });
  addL({ id: "cty-case", type: "line", source: "bounds", paint: { "line-color": "#0b0f10", "line-width": ["interpolate", ["linear"], ["zoom"], 0, 1.8, 4, 3.2, 8, 4.4], "line-opacity": 0.5 } });
  addL({ id: "cty-bord", type: "line", source: "bounds", paint: { "line-color": "#f6ecd2", "line-width": ["interpolate", ["linear"], ["zoom"], 0, 0.7, 4, 1.3, 8, 2], "line-opacity": 0.85 } });
'''
# areas that the boundaries file draws by themselves and that have no page of their own open the page that covers them
AREA = '{ "Somaliland": "Somalia", "Northern Cyprus": "Cyprus", "Cyprus No Mans Area": "Cyprus", "Dhekelia Sovereign Base Area": "Cyprus", "Akrotiri Sovereign Base Area": "Cyprus", "US Naval Base Guantanamo Bay": "Cuba", "Baykonur Cosmodrome": "Kazakhstan", "Saint Pierre and Miquelon": "France", "Wallis and Futuna": "France", "Norfolk Island": "Australia", "Indian Ocean Territories": "Australia", "British Indian Ocean Territory": "Mauritius", "Southern Patagonian Ice Field": "Chile" }'
def apply(h):
    def sub(a, b):
        nonlocal h
        assert h.count(a) == 1, (h.count(a), a[:80]); h = h.replace(a, b)
    m = re.search(r'  addL\(\{ id: "cty-line", [^\n]*\n', h); assert m
    h = h[:m.end()] + LAYERS + h[m.end():]
    sub('tip(null); if (!STORY.f) map.setFilter("arcs-hl", ["==", ["get", "f"], "__none"]); return;', '''if (!STORY.f) map.setFilter("arcs-hl", ["==", ["get", "f"], "__none"]);
      const cf = map.queryRenderedFeatures(e.point, { layers: ["cty-fill"] })[0], cn = cf && nameAt(cf.properties); PIC.hover(cn || null);
      if (cn) { map.getCanvas().style.cursor = "pointer"; tip(PIC.ctyTip(cn), e.originalEvent.clientX, e.originalEvent.clientY); } else tip(null);
      return;''')
    sub('    const f = fs[0], p = f.properties, oe = e.originalEvent;\n', '    PIC.hover(null);\n    const f = fs[0], p = f.properties, oe = e.originalEvent;\n')
    sub("""data-proj="mercator">Flat map</button></div>' +""", """data-proj="mercator">Flat map</button>' +""")
    sub('<label class="chk" style="margin-top:8px"><input type="checkbox" id="namesChk"', '<div class="segchk"><label class="chk"><input type="checkbox" id="namesChk"')
    h = h.replace("</style>", ".segchk{display:flex;flex-direction:column;gap:1px;margin-left:8px;justify-content:center}.segchk .chk{margin:0;white-space:nowrap}</style>", 1)
    sub("""(S.noNames ? '' : ' checked') + '> Place names</label>';""", """(S.noNames ? '' : ' checked') + '> Place names</label><label class="chk"><input type="checkbox" id="bordChk"' + (S.noBord ? '' : ' checked') + '> Country borders</label></div></div>';
  $("#bordChk").addEventListener("change", (e) => { S.noBord = !e.target.checked; ["cty-case", "cty-bord"].forEach((l) => map.setLayoutProperty(l, "visibility", S.noBord ? "none" : "visible")); });""")
    # on a phone the two boxes start folded, one under the other, so that they do not cover each other or the map
    h = h.replace("</style>", "@media (max-width:820px){#rcol #legBox{position:relative;top:auto;left:auto;right:auto;width:auto;max-height:38vh}#rcol #legBox.min{width:178px}#rcol #tr.min{align-self:flex-end}#rcol{bottom:190px!important}}</style>", 1)
    sub('  $("#toggleLeg").addEventListener("click",', '  if (innerWidth <= 820) { [["#tr", "#toggleTr"], ["#legBox", "#toggleLeg"]].forEach(([k, t]) => { $(k).classList.add("min"); $(t).textContent = "+"; }); }\n  $("#toggleLeg").addEventListener("click",')
    # the story's lines are drawn by the story; elsewhere only when their box is ticked
    sub('vis("arcs-hl", !STORY.f);', 'vis("arcs-hl", S.flows && !STORY.f);')
    sub("Each dashed line belongs to one chapter of the story,", "These lines are drawn while the story plays. Tick the box to see all of them at once. Each dashed line belongs to one chapter,")
    sub('const ISO2NAME = {};', 'const AREA = %s, nameAt = (p) => ISO2NAME[p.iso3] || AREA[p.name];\nconst ISO2NAME = {};' % AREA)
    sub('const nm = ISO2NAME[c[0].properties.iso3]; if (nm) return openCountry(nm, false);', 'const nm = nameAt(c[0].properties); if (nm) return openCountry(nm, false);')
    return h
