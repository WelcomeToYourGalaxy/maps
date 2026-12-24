#!/usr/bin/env python3
"""Data brokers registered in Vermont, Texas, Oregon and California's earlier Attorney General registry
-> raw/other_registries.json (read by prep_extra.py)

Source: the unified registry compiled by Privacy Rights Clearinghouse with the Electronic Frontier Foundation
from every US state data broker registry in early April 2025 ("Appendix B - Data Broker Full Registry 2025",
https://www.eff.org/document/appendix-b-databrokerfullregistry2025), saved as
raw/eff_prc_data_broker_registries_2025-04.xlsx. One row per registration; rows for the same company share
GroupUUID_Combined. (Vermont's own registry search now requires a reCAPTCHA for every query, Texas and Oregon
offer name searches only, so this compilation is the complete public list.)

Each company is matched to the current California (CPPA) registry already on the map by name or website; a
match adds its other registrations to that dot. Companies not in the CPPA file get their own dot, placed at
the street address they registered (US Census batch geocoder), or at their town (OpenStreetMap Nominatim)
when the address cannot be matched.

    python watched-ground-src/extra/brokers_other.py
"""
import csv, io, json, pathlib, re, time, urllib.parse, urllib.request, uuid
import openpyxl

RAW = pathlib.Path(__file__).resolve().parent / "raw"
SRC = RAW / "eff_prc_data_broker_registries_2025-04.xlsx"
OUT = RAW / "other_registries.json"
CACHE = RAW / "other_registries_geocoded.json"
REG = {"California (California Privacy Protection Agency)": 0, "California (Attorney General)": 1, "Vermont": 2, "Texas": 3, "Oregon": 4}
FLAGS = [("CollectsNames", "names"), ("CollectsAddresses", "home addresses"), ("CollectsDOB", "dates of birth"), ("CollectsPOB", "places of birth"),
         ("CollectsMMN", "mothers' maiden names"), ("CollectsBiometricData", "biometric data"), ("CollectsSSNGovID", "Social Security or other government ID numbers"),
         ("CollectsMinorsData", "information about children"), ("CollectsReproductiveHealthData", "reproductive health data"),
         ("CollectsEmploymentData", "employment data"), ("CollectsNetworkData", "internet activity data"), ("CollectsCommercialData", "purchase and commercial data")]
UA = "watched-ground/1.0 (+https://welcometoyourgalaxy.github.io/maps/watched-ground.html)"

def norm(s):
    s = (s or "").lower()
    s = re.sub(r"\b(inc|llc|l\.l\.c|ltd|corp|corporation|co|company|lp|llp|plc|gmbh|the)\b\.?", " ", s)
    return re.sub(r"[^a-z0-9]+", "", s)

def dom(u):
    u = (u or "").strip().lower()
    if not u: return ""
    if "://" not in u: u = "http://" + u
    h = urllib.parse.urlparse(u).netloc
    return h[4:] if h.startswith("www.") else h

def census_batch(rows):
    """rows: [(id, street, city, state, zip)] -> {id: (lat, lon)}"""
    out = {}
    for i in range(0, len(rows), 1000):
        buf = io.StringIO(); csv.writer(buf).writerows(rows[i:i + 1000])
        b = "----wg" + uuid.uuid4().hex
        body = ("--%s\r\nContent-Disposition: form-data; name=\"benchmark\"\r\n\r\nPublic_AR_Current\r\n"
                "--%s\r\nContent-Disposition: form-data; name=\"addressFile\"; filename=\"a.csv\"\r\nContent-Type: text/csv\r\n\r\n%s\r\n--%s--\r\n") % (b, b, buf.getvalue(), b)
        req = urllib.request.Request("https://geocoding.geo.census.gov/geocoder/locations/addressbatch", data=body.encode(),
                                     headers={"Content-Type": "multipart/form-data; boundary=" + b, "User-Agent": UA})
        t = urllib.request.urlopen(req, timeout=600).read().decode("utf8", "replace")
        for r in csv.reader(io.StringIO(t)):
            if len(r) >= 6 and r[2] == "Match" and r[5]:
                lon, lat = r[5].split(",")
                out[r[0]] = (round(float(lat), 5), round(float(lon), 5))
    return out

def nominatim(q):
    u = "https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode({"q": q, "format": "json", "limit": 1})
    try:
        j = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=60).read())
        time.sleep(1.1)
        if j: return (round(float(j[0]["lat"]), 5), round(float(j[0]["lon"]), 5))
    except Exception:
        time.sleep(2)
    return None

def main():
    ws = openpyxl.load_workbook(SRC, read_only=True)["Data Brokers"]
    rows = list(ws.iter_rows(values_only=True)); H = {h: i for i, h in enumerate(rows[0])}
    groups = {}
    for r in rows[1:]:
        groups.setdefault(r[H["GroupUUID_Combined"]], []).append(r)
    ca = list(csv.reader(open(RAW / "ca_data_broker_registry.csv", encoding="utf-8-sig", errors="replace")))[1:]
    by_name = {norm(x[1]): x[0] for x in ca}; by_name.update({norm(x[2]): x[0] for x in ca if x[2].strip()})
    by_dom = {dom(x[3]): x[0] for x in ca if dom(x[3])}
    cache = json.load(open(CACHE)) if CACHE.exists() else {}
    comp, todo = [], []
    for g, rs in groups.items():
        regs = sorted({REG[r[H["RegistrySource"]]] for r in rs if r[H["RegistrySource"]] in REG})
        def first(col):
            for r in rs:
                v = r[H[col]]
                if v not in (None, ""): return str(v).strip()
            return ""
        name, web = first("Name"), first("WebsiteURL")
        match = by_name.get(norm(name)) or by_dom.get(dom(web))
        fl = []
        for j, (col, lab) in enumerate(FLAGS):
            if any(str(r[H[col]]) == "1" for r in rs): fl.append(j)
        c = {"g": g, "name": name, "web": web, "optout": first("OptOutURL") or first("PrivacyPolicyURL"), "regs": regs, "flags": fl,
             "street": ", ".join(v for v in (first("Address"), first("AddressLine4")) if v), "city": first("City"), "state": first("State"),
             "zip": first("ZipCode")[:5], "country": first("Country") or "United States", "ca": match}
        comp.append(c)
        if not match and g not in cache and c["street"] and c["country"] == "United States":
            todo.append((g, c["street"], c["city"], c["state"], c["zip"]))
    print(len(comp), "companies,", sum(1 for c in comp if c["ca"]), "matched to the CPPA file;", len(todo), "addresses to geocode")
    if todo:
        got = census_batch(todo)
        for g, ll in got.items(): cache[g] = [ll[0], ll[1], "address"]
        print("census matched", len(got))
    for c in comp:
        if c["ca"] or c["g"] in cache: continue
        q = ", ".join(v for v in (c["city"], c["state"], c["country"]) if v)
        if not q.strip(", "): continue
        ll = nominatim(q)
        if ll: cache[c["g"]] = [ll[0], ll[1], "town"]
    json.dump(cache, open(CACHE, "w"))
    for c in comp:
        p = cache.get(c["g"])
        c["ll"] = p
    json.dump({"source": "Privacy Rights Clearinghouse and EFF, unified data broker registry, April 2025",
               "registries": ["California (CPPA)", "California (Attorney General, 2019 to 2024)", "Vermont", "Texas", "Oregon"],
               "flags": [f[1] for f in FLAGS], "companies": comp}, open(OUT, "w"), ensure_ascii=False)
    print("placed", sum(1 for c in comp if c["ll"]), "of", sum(1 for c in comp if not c["ca"]), "unmatched companies")

if __name__ == "__main__":
    main()
