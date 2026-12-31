# -*- coding: utf-8 -*-
"""Turns the downloaded files into data/series.json for first_come_first_served.html.

Inputs (paths are those of the build machine and need adjusting):
  satcat.csv        CelesTrak satellite catalogue, https://celestrak.org/pub/satcat.csv (downloaded 30 December 2026)
  sources.html      CelesTrak list of owner codes, https://celestrak.org/satcat/sources.php
  *.wiki            Wikipedia wikitext of the pages named below (downloaded 30 December 2026)
The raw files are not kept in the repository."""
import csv, json, re, html, collections, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
RAW = sys.argv[1] if len(sys.argv) > 1 else HERE + "raw/"
h = open(HERE + "../offshore.html", encoding="utf-8").read()
TV = "window.OFFSHORE_DATA = "; a = h.index(TV) + len(TV); b = h.index("</script>", a)
CTY = json.loads(h[a:b].strip().rstrip(";"))["cty"]

# ---- CelesTrak owner codes to the map's country names. Organisations and joint owners are not countries and stay unassigned.
OWN = {"ALG": "Algeria", "ANG": "Angola", "ARGN": "Argentina", "ARM": "Armenia", "ASRA": "Austria", "AUS": "Australia", "AZER": "Azerbaijan", "BEL": "Belgium", "BELA": "Belarus",
       "BERM": "Bermuda", "BGD": "Bangladesh", "BHR": "Bahrain", "BHUT": "Bhutan", "BOL": "Bolivia", "BRAZ": "Brazil", "BUL": "Bulgaria", "BWA": "Botswana", "CA": "Canada", "CHLE": "Chile",
       "CIS": "Russia", "COL": "Colombia", "CRI": "Costa Rica", "CZCH": "Czech Republic", "DEN": "Denmark", "DJI": "Djibouti", "ECU": "Ecuador", "EGYP": "Egypt", "EST": "Estonia",
       "ETH": "Ethiopia", "FIN": "Finland", "FR": "France", "GER": "Germany", "GHA": "Ghana", "GREC": "Greece", "GUAT": "Guatemala", "HRV": "Croatia", "HUN": "Hungary", "IND": "India",
       "ISRO": "India", "INDO": "Indonesia", "IRAN": "Iran", "IRAQ": "Iraq", "IRL": "Ireland", "ISRA": "Israel", "IT": "Italy", "JPN": "Japan", "KAZ": "Kazakhstan", "KEN": "Kenya",
       "LAOS": "Laos", "LKA": "Sri Lanka", "LTU": "Lithuania", "LUXE": "Luxembourg", "MA": "Morocco", "MALA": "Malaysia", "MCO": "Monaco", "MDA": "Moldova", "MEX": "Mexico", "MMR": "Myanmar",
       "MNE": "Montenegro", "MNG": "Mongolia", "MUS": "Mauritius", "NETH": "Netherlands", "NIG": "Nigeria", "NKOR": "Korea, DPR", "NOR": "Norway", "NPL": "Nepal", "NZ": "New Zealand",
       "PAKI": "Pakistan", "PERU": "Peru", "POL": "Poland", "POR": "Portugal", "PRC": "China", "PRY": "Paraguay", "QAT": "Qatar", "ROC": "Taiwan", "ROM": "Romania", "RP": "Philippines",
       "RWA": "Rwanda", "SAFR": "South Africa", "SAUD": "Saudi Arabia", "SDN": "Sudan", "SEN": "Senegal", "SING": "Singapore", "SKOR": "Korea, Rep.", "SLB": "Solomon Islands", "SPN": "Spain",
       "SVN": "Slovenia", "SWED": "Sweden", "SWTZ": "Switzerland", "THAI": "Thailand", "TUN": "Tunisia", "TURK": "Turkiye", "UAE": "United Arab Emirates", "UK": "United Kingdom",
       "UKR": "Ukraine", "JOR": "Jordan", "KWT": "Kuwait", "SVK": "Slovakia", "URY": "Uruguay", "US": "United States", "VAT": "Vatican City", "VENZ": "Venezuela", "VTNM": "Vietnam", "ZWE": "Zimbabwe"}
for v in OWN.values(): assert v in CTY, v
s = open(RAW + "sources.html").read()
tds = [html.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<td[^>]*>(.*?)</td>", s, flags=re.S)]
CODES = dict(zip(tds[0::2], tds[1::2]))

R = list(csv.DictReader(open(RAW + "satcat.csv")))
LAST = max(r["LAUNCH_DATE"] for r in R)
onorb = [r for r in R if not r["DECAY_DATE"] and r["ORBIT_CENTER"] == "EA"]
ACTIVE = ("+", "P", "B", "S", "X")
act = [r for r in onorb if r["OBJECT_TYPE"] == "PAY" and r["OPS_STATUS_CODE"] in ACTIVE]
junk = [r for r in onorb if r["OBJECT_TYPE"] in ("DEB", "R/B")]
dead = [r for r in onorb if r["OBJECT_TYPE"] == "PAY" and r["OPS_STATUS_CODE"] not in ACTIVE]
def bycty(rows):
    c = collections.Counter(); un = collections.Counter()
    for r in rows:
        if r["OWNER"] in OWN: c[OWN[r["OWNER"]]] += 1
        else: un[r["OWNER"]] += 1
    return c, un
pay, pay_un = bycty(act); jk, jk_un = bycty(junk); ever, ever_un = bycty([r for r in R if r["OBJECT_TYPE"] == "PAY"])
name = lambda p: sum(r["OBJECT_NAME"].startswith(p) for r in act)
launches = collections.defaultdict(set); paysyr = collections.Counter()
for r in R:
    launches[r["LAUNCH_DATE"][:4]].add(r["OBJECT_ID"][:8])
    if r["OBJECT_TYPE"] == "PAY": paysyr[r["LAUNCH_DATE"][:4]] += 1

# ---- launch sites: (name, country on the map, lng, lat)
SITES = {
 "AFETR": ("Cape Canaveral and Kennedy Space Center, Florida", "United States", -80.60, 28.52), "AFWTR": ("Vandenberg, California", "United States", -120.61, 34.63),
 "PLMSC": ("Plesetsk", "Russia", 40.58, 62.93), "TYMSC": ("Baikonur (Tyuratam)", "Kazakhstan", 63.31, 45.92), "TAISC": ("Taiyuan", "China", 111.61, 38.85),
 "FRGUI": ("Kourou, French Guiana", "France", -52.77, 5.24), "JSC": ("Jiuquan", "China", 100.29, 40.96), "SRILR": ("Sriharikota", "India", 80.23, 13.72),
 "XICLF": ("Xichang", "China", 102.03, 28.25), "TANSC": ("Tanegashima", "Japan", 130.97, 30.40), "WSC": ("Wenchang, Hainan", "China", 110.95, 19.61),
 "VOSTO": ("Vostochny", "Russia", 128.33, 51.88), "RLLB": ("Mahia Peninsula (Rocket Lab)", "New Zealand", 177.87, -39.26), "KYMSC": ("Kapustin Yar", "Russia", 45.76, 48.58),
 "WLPIS": ("Wallops Island, Virginia", "United States", -75.47, 37.84), "KSCUT": ("Uchinoura", "Japan", 131.08, 31.25), "DLS": ("Dombarovsky (Yasny)", "Russia", 59.84, 51.09),
 "STARB": ("Starbase, Texas", "United States", -97.16, 26.00), "HGSTR": ("Hammaguir", "Algeria", -3.03, 30.89), "NSC": ("Naro Space Center", "Korea, Rep.", 127.54, 34.43),
 "KODAK": ("Kodiak, Alaska", "United States", -152.34, 57.44), "YAVNE": ("Palmachim", "Israel", 34.69, 31.88), "SVOBO": ("Svobodny", "Russia", 128.40, 51.70),
 "SEMLS": ("Semnan", "Iran", 53.92, 35.23), "SNMLP": ("San Marco platform, off Kenya", "Kenya", 40.21, -2.94), "SMTS": ("Shahroud", "Iran", 55.33, 36.20),
 "YUN": ("Sohae", "Korea, DPR", 124.71, 39.66), "KWAJ": ("Kwajalein Atoll", "Marshall Islands", 167.74, 9.05), "ANDSP": ("Andoya", "Norway", 16.02, 69.29),
 "WOMRA": ("Woomera", "Australia", 136.50, -30.95),
 # launches from the sea or the air, placed at the usual launch area; not counted for any country
 "YSLA": ("Yellow Sea launch area (China)", None, 123.0, 34.9), "SEAL": ("Sea Launch platform, Pacific", None, -154.0, 0.0), "ERAS": ("Air launch, Atlantic off Florida", None, -78.5, 28.5),
 "WRAS": ("Air launch, Pacific off California", None, -123.0, 36.0), "SCSLA": ("South China Sea launch area (China)", None, 112.5, 20.5), "SUBL": ("Submarine launch, Barents Sea", None, 34.2, 69.5),
 "CAS": ("Air launch, off the Canary Islands", None, -16.5, 27.5), "JJSLA": ("Sea launch area off Jiangsu (China)", None, 121.5, 32.5),
}
all_l = collections.defaultdict(set); new_l = collections.defaultdict(set)
for r in R:
    lid = r["OBJECT_ID"][:8]; all_l[r["LAUNCH_SITE"]].add(lid)
    if r["LAUNCH_DATE"] >= "2020-01-01": new_l[r["LAUNCH_SITE"]].add(lid)
missing = [k for k in all_l if k not in SITES]
print("launch-site codes without coordinates:", {k: len(all_l[k]) for k in missing})
rings = []; lcty = collections.Counter(); lcty_all = collections.Counter()
for k, (nm, c, x, y) in SITES.items():
    if k not in all_l: continue
    rings.append([x, y, len(all_l[k]), nm, "%d since 2020" % len(new_l[k])])
    if c: assert c in CTY, c; lcty[c] += len(new_l[k]); lcty_all[c] += len(all_l[k])
rings.sort(key=lambda z: -z[2])

# ---- treaty and accord lists from Wikipedia wikitext
W = lambda p: open(RAW + p + ".wiki", encoding="utf-8").read()
AL = {"United States of America": "United States", "South Korea": "Korea, Rep.", "North Korea": "Korea, DPR", "Turkey": "Turkiye", "Türkiye": "Turkiye", "Ivory Coast": "Cote d'Ivoire",
      "Côte d'Ivoire": "Cote d'Ivoire", "Cape Verde": "Cabo Verde", "Democratic Republic of the Congo": "Congo, Dem. Rep.", "DR Congo": "Congo, Dem. Rep.", "Republic of the Congo": "Congo, Rep.",
      "The Gambia": "Gambia", "Czechia": "Czech Republic", "People's Republic of China": "China", "Russian Federation": "Russia", "The Bahamas": "Bahamas", "Saint Vincent and the Grenadines": "St. Vincent and the Grenadines",
      "Saint Kitts and Nevis": "St. Kitts and Nevis", "Saint Lucia": "St. Lucia", "Vatican City": "Vatican City", "Holy See": "Vatican City", "São Tomé and Príncipe": "Sao Tome and Principe",
      "East Timor": "Timor-Leste", "Republic of China": "Taiwan", "Burma": "Myanmar", "Swaziland": "Eswatini", "Macedonia": "North Macedonia", "Kingdom of the Netherlands": "Netherlands",
      "Syrian Arab Republic": "Syria", "Lao People's Democratic Republic": "Laos", "Viet Nam": "Vietnam", "Brunei Darussalam": "Brunei", "UAE": "United Arab Emirates", "UK": "United Kingdom", "USA": "United States",
      "US": "United States", "Kyrgyz Republic": "Kyrgyzstan", "Slovak Republic": "Slovakia", "Bolivarian Republic of Venezuela": "Venezuela", "Islamic Republic of Iran": "Iran", "Soviet Union": "Russia",
      "Republic of Korea": "Korea, Rep.", "Republic of Moldova": "Moldova", "State of Palestine": None, "Palestine": None, "Guinea Bissau": "Guinea-Bissau", "Bosnia-Herzegovina": "Bosnia and Herzegovina"}
def norm(n):
    n = n.strip()
    n = AL.get(n, n)
    return n
def flags(t):
    out = []
    for m in re.finditer(r"\{\{\s*(?:[Ff]lag(?:country|icon|u|deco)?|[Ff]lagcountry)\s*\|([^}|]+)", t):
        out.append(m.group(1).strip())
    return out
def section(t, start, end=None):
    i = t.index(start); j = t.index(end, i + len(start)) if end else len(t)
    return t[i:j]
def clean(lst, label):
    ok, bad = [], []
    for n in lst:
        n2 = norm(n)
        if n2 is None: continue
        if n2 in CTY:
            if n2 not in ok: ok.append(n2)
        else: bad.append(n)
    print(label, len(ok), "not on the map:", sorted(set(bad)))
    return ok

aa = W("Artemis_Accords"); ARTEMIS = clean(flags(section(aa, "== List of signatories ==", "== History ==")), "Artemis Accords")
ost = W("Outer_Space_Treaty")
OST_P = clean(flags(section(ost, "==List of parties==", "===Partially recognized state abiding by treaty===")), "OST parties")
OST_S = clean(flags(section(ost, "===States that have signed but not ratified===", "==List of non-parties==")), "OST signed only")
mt = W("Moon_Treaty")
MOON_P = clean(flags(section(mt, "==List of parties==", "==List of signatories==")), "Moon parties")
MOON_S = clean(flags(section(mt, "==List of signatories==", "==List of former parties==")), "Moon signed only")
MOON_F = clean(flags(section(mt, "==List of former parties==", "== See also ==")), "Moon former")
il = W("International_Lunar_Research_Station"); ILRS = clean(flags(section(il, "==Members==", "== Definition and composition ==")), "ILRS")
cp = W("United_Nations_Committee_on_the_Peaceful_Uses_of_Outer_Space"); COPUOS = clean(flags(section(cp, "==Member states==", "== Permanent observers ==")), "COPUOS")

out = {"asof": LAST, "catalogued": len(R), "onorbit": len(onorb), "active": len(act), "debris": sum(r["OBJECT_TYPE"] == "DEB" for r in onorb), "rb": sum(r["OBJECT_TYPE"] == "R/B" for r in onorb),
       "deadpay": len(dead), "pay": dict(pay), "pay_un": {CODES.get(k, k): v for k, v in pay_un.items()}, "junk": dict(jk), "junk_un": {CODES.get(k, k): v for k, v in jk_un.items()},
       "ever": dict(ever), "names": {p: name(p) for p in ["STARLINK", "ONEWEB", "KUIPER", "QIANFAN", "HULIANWANG", "YAOGAN", "USA ", "FLOCK", "LEMUR", "IRIDIUM"]},
       "starlink_launched": sum(r["OBJECT_NAME"].startswith("STARLINK") for r in R), "launches": {y: len(v) for y, v in sorted(launches.items())}, "paysyr": dict(sorted(paysyr.items())),
       "rings": rings, "lcty": dict(lcty), "lcty_all": dict(lcty_all), "artemis": ARTEMIS, "ost_p": OST_P, "ost_s": OST_S, "moon_p": MOON_P, "moon_s": MOON_S, "moon_f": MOON_F, "ilrs": ILRS, "copuos": COPUOS}
json.dump(out, open(HERE + "data/series.json", "w"), ensure_ascii=False, indent=0)
print({k: (v if not isinstance(v, (dict, list)) else len(v)) for k, v in out.items()})
print("active top", pay.most_common(8), "junk top", jk.most_common(6), "launch countries since 2020", lcty.most_common(12))
print("ILRS", ILRS, "\nMoon parties", MOON_P, "signed", MOON_S, "former", MOON_F, "\nOST signed only", OST_S)
