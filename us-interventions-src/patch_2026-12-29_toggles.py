#!/usr/bin/env python3
"""Patch: make two switches on us_interventions.html do what they say.

Usage: python3 patch_2026-12-29_toggles.py us_interventions.html

1. Place names.  On the Jurassic and Standard basemaps the names are a picture layer
   called "labels", not text layers, so the tick box did not touch them.  It now does.
   Ticking the box again now re-applies the chosen basemap, so names hidden on one basemap
   do not come back on another.
2. The unsourced names from Wayne Madsen's book.  The switch worked, but the dots were
   small, grey and mostly in the United States, on the far side of the globe as it
   opens, so nothing seemed to happen.  The dots are now larger and amber, and switching
   them on turns the map to the United States, where about two thirds of them are.
"""
import sys, json
SRC = sys.argv[1]
h = open(SRC, encoding='utf-8').read()
i = h.index('window.NWD = ') + 13
D, e = json.JSONDecoder().raw_decode(h[i:])
head, tail = h[:i], h[i + e:]
def sub(t, a, b):
    if t.count(a) != 1: raise SystemExit('replace failed (%d): %s' % (t.count(a), a[:80]))
    return t.replace(a, b)
k = next(k for k, s in enumerate(D['xsm']) if s['id'] == 'fco')
D['xsm'][k]['col'] = '#f0c24b'

tail = sub(tail, 'filter((l) => l.type === "symbol" && /^outline-/.test(l.id));',
                 'filter((l) => (l.type === "symbol" && /^outline-/.test(l.id)) || l.id === "labels");')
tail = sub(tail, 'else Object.keys(PNH).forEach((id) => { if (map.getLayer(id)) map.setLayoutProperty(id, "visibility", "visible"); delete PNH[id]; });',
                 'else if (Object.keys(PNH).length) { Object.keys(PNH).forEach((id) => { delete PNH[id]; }); BM.set(BM.current()); if (map.getLayer("outline-places-name")) map.setLayoutProperty("outline-places-name", "visibility", "visible"); }')
tail = sub(tail, 'r.addEventListener("change", () => BM.set(r.value)));', 'r.addEventListener("change", () => { BM.set(r.value); applyPN(); setTimeout(applyPN, 400); }));')
tail = sub(tail, 'const XRAD = (big) => big ? ["interpolate", ["linear"], ["zoom"], 1, 2.1, 3, 2.7, 5, 3.5, 7, 4.5, 10, 6.2] : ["interpolate", ["linear"], ["zoom"], 1, 1.3, 3, 1.7, 5, 2.3, 7, 3.2, 10, 4.9];',
                 'const XFCO = XM.findIndex((m) => m.id === "fco"); const XRAD = (big) => ["interpolate", ["linear"], ["zoom"]].concat((big ? [1, 2.1, 3, 2.7, 5, 3.5, 7, 4.5, 10, 6.2] : [1, 1.3, 3, 1.7, 5, 2.3, 7, 3.2, 10, 4.9]).map((v, j) => j % 2 ? ["case", ["==", ["get", "s"], XFCO], Math.round(v * 17) / 10, v] : v));')
tail = sub(tail, 'if (g.slice(0, 2) === "xs" && XM[+g.slice(2)].opt) reopen(); });',
                 'if (g.slice(0, 2) === "xs" && XM[+g.slice(2)].opt) reopen(); if (g === "xs" + XFCO && S.xs[XFCO]) map.easeTo({ center: [-96, 38], zoom: Math.max(map.getZoom(), 2.2), duration: 1400 }); });')
open(SRC, 'w', encoding='utf-8').write(head + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + tail)
print('patched')
