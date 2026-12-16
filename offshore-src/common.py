# -*- coding: utf-8 -*-
"""Shared helpers and source links for the story files of offshore.html (Legally Elsewhere)."""
import re

# ---- places used for the camera, pins and lines (longitude, latitude)
P = {
 "George Town": (-81.38, 19.29), "Wilmington": (-75.55, 39.74), "Road Town": (-64.62, 18.43), "Hamilton": (-64.78, 32.29),
 "London": (-0.10, 51.51), "St Helier": (-2.10, 49.19), "St Peter Port": (-2.54, 49.46), "Douglas": (-4.48, 54.15),
 "Gibraltar": (-5.35, 36.14), "Zurich": (8.54, 47.37), "Geneva": (6.14, 46.20), "Luxembourg": (6.13, 49.61),
 "Dublin": (-6.26, 53.35), "Cork": (-8.47, 51.90), "Amsterdam": (4.90, 52.37), "Vaduz": (9.52, 47.14), "Monaco": (7.42, 43.74),
 "Valletta": (14.51, 35.90), "Nicosia": (33.37, 35.17), "Dubai": (55.27, 25.20), "Port Louis": (57.50, -20.16),
 "Victoria": (55.45, -4.62), "Singapore": (103.82, 1.35), "Hong Kong": (114.17, 22.30), "Labuan": (115.24, 5.28),
 "Avarua": (-159.78, -21.21), "Alofi": (-169.92, -19.06), "Apia": (-171.77, -13.83), "Port Vila": (168.32, -17.73),
 "Majuro": (171.38, 7.09), "Nauru": (166.93, -0.53), "Panama City": (-79.52, 8.98), "Nassau": (-77.34, 25.05),
 "Charlestown": (-62.62, 17.14), "Basseterre": (-62.72, 17.30), "St John's": (-61.85, 17.12), "Willemstad": (-68.93, 12.11),
 "Bridgetown": (-59.61, 13.10), "Belize City": (-88.19, 17.50), "Monrovia": (-10.80, 6.30), "Dulles": (-77.45, 38.95),
 "Reston": (-77.36, 38.96), "Sioux Falls": (-96.73, 43.55), "Cheyenne": (-104.82, 41.14), "Reno": (-119.81, 39.53),
 "New York": (-74.00, 40.71), "Washington": (-77.04, 38.90), "Cupertino": (-122.03, 37.32), "Mountain View": (-122.08, 37.39),
 "Los Angeles": (-118.24, 34.05), "Miami": (-80.19, 25.76), "Paris": (2.35, 48.86), "Brussels": (4.35, 50.85),
 "Moscow": (37.62, 55.75), "Chisinau": (28.86, 47.01), "Riga": (24.11, 56.95), "Tallinn": (24.75, 59.44), "Copenhagen": (12.57, 55.68),
 "Baku": (49.87, 40.41), "Kuala Lumpur": (101.69, 3.14), "Luanda": (13.23, -8.84), "Lisbon": (-9.14, 38.72),
 "Abuja": (7.49, 9.06), "Lusaka": (28.28, -15.42), "Kinshasa": (15.31, -4.32), "Dakar": (-17.47, 14.69), "Nairobi": (36.82, -1.29),
 "Mumbai": (72.88, 19.08), "Beirut": (35.50, 33.89), "Roatan": (-86.52, 16.33), "Guantanamo Bay": (-75.13, 19.90),
 "Manus": (147.27, -2.04), "Buenos Aires": (-58.38, -34.60), "Tema": (0.01, 5.63), "Macondo": (-88.37, 28.74),
 "Galicia": (-9.9, 42.9), "Manila": (120.98, 14.60), "Tirana": (19.82, 41.33), "Kigali": (30.06, -1.94),
 "Frankfurt": (8.68, 50.11), "Piraeus": (23.65, 37.94), "Shanghai": (121.47, 31.23), "Tokyo": (139.69, 35.69),
 "Caracas": (-66.90, 10.49), "Santo Domingo": (-69.93, 18.47), "Roseau": (-61.39, 15.30), "Sark": (-2.36, 49.43),
 "Bern": (7.45, 46.95), "Addis Ababa": (38.76, 8.98), "Stockholm": (18.07, 59.33), "Malmo": (13.00, 55.60), "Tegucigalpa": (-87.19, 14.07), "Canberra": (149.13, -35.28),
}
WORLD = ((15, 18), 1.15)


def para(t):
    """Blank-line separated text to the engine's <br><br> paragraphs."""
    t = t.strip()
    t = re.sub(r"\n[ \t]*\n+", "<br><br>", t)
    return re.sub(r"\s*\n\s*", " ", t)


def S(cap, t, p="The whole world", y="Today", at=None, z=None, w=0, reg=False, add=None, arcs=None, pins=None,
      pl=None, ex=None, src="", data=None, net=None, rings=0, top=0, m=None):
    """One slide. `at` is a place name in P or a (lng, lat) pair; arcs are pairs of place names; pins are place names
    or (name, label) pairs."""
    if at is None:
        ll, zz = WORLD
    else:
        ll = P[at] if isinstance(at, str) else at
        zz = 4.2
    if z is not None:
        zz = z
    A, AN = [], []
    for a in (arcs or []):
        A.append([list(P[a[0]]), list(P[a[1]])]); AN.append([a[0], a[1]])
    PN = []
    for q in (pins or []):
        if isinstance(q, str):
            PN.append([P[q][0], P[q][1], q])
        else:
            PN.append([P[q[0]][0], P[q[0]][1], q[1]])
    return {"y": y, "p": p, "ll": list(ll), "z": zz, "cap": cap, "t": para(t), "w": 1 if w else 0, "nosrc": False,
            "reg": bool(reg), "m": m, "plt": None, "add": dict(add or {}), "arcs": A, "an": AN, "pins": PN,
            "pl": list(pl or []), "ex": list(ex or []), "src": src, "net": net, "data": ({"k": data} if isinstance(data, str) else data),
            "rings": 1 if rings else 0, **({"top": 1} if top else {})}


def F(id, part, title, kick, sum, bridge, rec, steps, src=None, dg=None):
    return {"id": id, "part": part, "scope": "world", "title": title, "kick": kick, "sum": para(sum), "out": "",
            "roles": ["Place of this example"], "steps": steps, "players": [], "src": src or [], "rec": rec,
            "bridge": bridge, "dg": dg or []}


# ---- source links
SOTJ = "https://taxjustice.net/reports/the-state-of-tax-justice-2026/"
SOTJ25 = "https://taxjustice.net/reports/the-state-of-tax-justice-2025/"
FSI = "https://fsi.taxjustice.net/full-list/"
ATLAS = "https://atlas-offshore.world/"
GTER = "https://www.taxobservatory.eu/publication/global-tax-evasion-report-2024/"
ICIJDB = "https://offshoreleaks.icij.org/"
GAO = "https://www.gao.gov/products/gao-08-778"
UNCTADFLEET = "https://unctadstat.unctad.org/datacentre/dataviewer/US.MerchantFleet"
W = "https://en.wikipedia.org/wiki/"
