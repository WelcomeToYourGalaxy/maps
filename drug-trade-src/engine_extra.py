# ---- dots and routes: easier to see, outlined in the basemap's halo colour; click opens a group's or route's note
rep('"line-width": ["interpolate", ["linear"], ["zoom"], 1, 0.7, 5, 1.3, 8, 2], "line-opacity": 0.42', '"line-width": ["interpolate", ["linear"], ["zoom"], 1, 1.5, 4, 2.2, 8, 3.2], "line-opacity": 0.8')
rep('"circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 1.6, 4, 2.6, 7, 4, 10, 6], "circle-color": P.ln, "circle-opacity": ["interpolate", ["linear"], ["zoom"], 1, 0.5, 5, 0.7, 8, 0.85],',
    '"circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 3, 4, 4, 7, 5.5, 10, 7.5], "circle-color": P.ln, "circle-opacity": 0.95,')
rep('"circle-stroke-color": P.halo, "circle-stroke-width": 0.6, "circle-stroke-opacity": 0.7,', '"circle-stroke-color": P.halo, "circle-stroke-width": 1.2, "circle-stroke-opacity": 0.95,')
rep("lineF(r.p, { n: r.n })", "lineF(r.p, { n: r.n, i: r.i })")
rep("Named criminal group, from official and research reports</span>", "Named criminal group. Click for what the reports say.</span>")
rep('const hoverable = ["players", "arcs-hit", "ex", "ex-story", "arcs-now", "dots", "ba", "schools"];', 'const hoverable = ["players", "arcs-hit", "ex", "ex-story", "arcs-now", "dots", "ba", "routes", "schools"];')
rep('    else if (f.layer.id === "schools") tip(schoolHtml(p), oe.clientX, oe.clientY);',
    '    else if (f.layer.id === "schools") tip(schoolHtml(p), oe.clientX, oe.clientY);\n    else if (f.layer.id === "routes") tip(\'<b>\' + esc(p.n) + \'</b><br><span class="mute">Trafficking route. Click for what the reports say.</span>\', oe.clientX, oe.clientY);')
rep('let fs = map.queryRenderedFeatures(near(e, 9), { layers: ["players", "ex-story", "ex", "arcs-hit"].filter(',
    'let fs = map.queryRenderedFeatures(near(e, 9), { layers: ["players", "ex-story", "ex", "arcs-hit", "ba", "routes"].filter(')
rep('      if (f.layer.id === "arcs-hit") return openFlow(p.f, true, true);',
    '      if (f.layer.id === "arcs-hit") return openFlow(p.f, true, true);\n      if (f.layer.id === "ba") return openGroup(+p.c);\n      if (f.layer.id === "routes") return openRoute(+p.i);')
rep('const NAVNAME = { f: "chapter", p: "organisation", c: "country", e: "record", m: "essay", l: "list" };',
    'const NAVNAME = { f: "chapter", p: "organisation", c: "country", e: "record", m: "essay", l: "list", g: "group", r: "route" };')
rep('else if (s[0] === "l") openList(s[1]); }', 'else if (s[0] === "l") openList(s[1]); else if (s[0] === "g") openGroup(+s[1]); else if (s[0] === "r") openRoute(+s[1]); }')
rep('function openEssay(id) {', open(HERE + "engine_cards.js").read() + 'function openEssay(id) {')
rep("""  if (c.ex.length) h += '<div class="hp-h">Documented records here</div>'""",
    """  const cnt = (D.cnotes || {})[name]; if (cnt) h += '<div class="hp-h">What the record shows</div><div class="hp-desc">' + esc(cnt.d) + '</div>' + (cnt.c ? '<div class="hp-src">' + esc(cnt.c) + '</div>' : '');\n  if (c.ex.length) h += '<div class="hp-h">Documented records here</div>'""")
