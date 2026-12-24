#!/usr/bin/env python3
"""The US '100-mile border zone': land within 100 air miles of the external boundary (8 CFR 287.1), drawn the way the ACLU maps it:
land borders, ocean coasts and the Great Lakes shores all count as external boundary. Built from Natural Earth 1:50m
country outlines with the Great Lakes cut out (ne_50m_admin_0_countries_lakes). Inland lakes that are holes in the outline
(such as the Great Salt Lake) are not treated as boundaries. Each area is buffered in its own equidistant projection.

    python3 border_zone.py ne_50m_admin_0_countries_lakes.geojson out.json
"""
import json, sys
from shapely.geometry import shape, Polygon, MultiPolygon, mapping
from shapely.ops import transform, unary_union
from pyproj import Transformer

MILE = 1609.344
src, out = sys.argv[1], sys.argv[2]
G = json.load(open(src))
parts = []
for f in G["features"]:
    p = f["properties"]
    if p.get("ADM0_A3") in ("USA", "PRI", "VIR", "GUM", "MNP", "ASM"):
        g = shape(f["geometry"])
        parts += list(g.geoms) if isinstance(g, MultiPolygon) else [g]

def zone(poly):
    c = poly.representative_point()
    fwd = Transformer.from_crs("EPSG:4326", "+proj=aeqd +lat_0=%f +lon_0=%f +datum=WGS84 +units=m" % (c.y, c.x), always_xy=True).transform
    back = Transformer.from_crs("+proj=aeqd +lat_0=%f +lon_0=%f +datum=WGS84 +units=m" % (c.y, c.x), "EPSG:4326", always_xy=True).transform
    P = transform(fwd, poly)
    edge = P.exterior                      # outer edge only: coasts, land borders, Great Lakes shores
    z = edge.buffer(100 * MILE, resolution=8).intersection(Polygon(P.exterior))
    return transform(back, z)

# the lower 48 is one big polygon; buffer it in an Albers-like setting by splitting the work per polygon
zs = [zone(p) for p in parts if p.area > 0]
Z = unary_union(zs).simplify(0.01, preserve_topology=True)
def rnd(c):
    if isinstance(c[0], (int, float)): return [round(c[0], 3), round(c[1], 3)]
    return [rnd(x) for x in c]
gj = mapping(Z)
json.dump({"type": gj["type"], "coordinates": rnd(gj["coordinates"])}, open(out, "w"), separators=(",", ":"))
print("zone written", out)
