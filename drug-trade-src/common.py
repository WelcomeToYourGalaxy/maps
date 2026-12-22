# -*- coding: utf-8 -*-
"""Shared helpers and source links for the story of drug_trade.html (The Banned Market: Illegal Drugs Worldwide)."""
import re

# ---- places used for the camera, pins and lines (longitude, latitude)
P = {
 "Vienna": (16.42, 48.23), "Geneva": (6.14, 46.21), "New York": (-74.00, 40.71), "Washington": (-77.04, 38.90), "Paris": (2.35, 48.86), "London": (-0.10, 51.51),
 "The Hague": (4.31, 52.08), "Lisbon": (-9.14, 38.72), "Brussels": (4.35, 50.85), "Antwerp": (4.40, 51.25), "Rotterdam": (4.14, 51.95), "Zurich": (8.54, 47.37),
 "Canton": (113.26, 23.13), "Calcutta": (88.36, 22.57), "Hong Kong": (114.17, 22.30), "Shanghai": (121.47, 31.23), "Beijing": (116.40, 39.90), "Wuhan": (114.30, 30.59),
 "San Francisco": (-122.42, 37.77), "Ottawa": (-75.70, 45.42), "Brisbane": (153.03, -27.47), "Tegucigalpa": (-87.21, 14.07), "Mexico City": (-99.13, 19.43),
 "Culiacan": (-107.39, 24.81), "Caracas": (-66.90, 10.49), "Bogota": (-74.07, 4.71), "Panama City": (-79.52, 8.98), "Paramaribo": (-55.20, 5.85), "Bissau": (-15.60, 11.86),
 "Damascus": (36.29, 33.51), "Kabul": (69.17, 34.53), "Kandahar": (65.71, 31.61), "Lima": (-77.04, -12.05), "La Paz": (-68.12, -16.50), "Tirana": (19.82, 41.33),
 "Guayaquil": (-79.89, -2.19), "Quito": (-78.47, -0.18), "Marseille": (5.37, 43.30), "Vientiane": (102.63, 17.97), "Long Tieng": (102.92, 19.11), "Managua": (-86.25, 12.13),
 "Los Angeles": (-118.24, 34.05), "Miami": (-80.19, 25.76), "Charlotte": (-80.84, 35.23), "Cherry Hill": (-75.03, 39.93), "Toronto": (-79.38, 43.65), "Stamford": (-73.54, 41.05),
 "Philadelphia": (-75.17, 39.95), "Cincinnati": (-84.51, 39.10), "Vancouver": (-123.12, 49.28), "Macau": (113.54, 22.20), "Dubai": (55.27, 25.20), "Sinaloa": (-107.39, 24.81),
 "Medellin": (-75.57, 6.25), "Reggio Calabria": (15.65, 38.11), "Sao Paulo": (-46.63, -23.55), "Shan State": (97.75, 21.5), "Istanbul": (28.98, 41.01), "Manila": (120.98, 14.60),
 "Tehran": (51.39, 35.69), "Riyadh": (46.68, 24.71), "Singapore": (103.82, 1.35), "Baltimore": (-76.61, 39.29), "Chicago": (-87.63, 41.88), "Salem": (-123.04, 44.94),
 "Peten": (-90.0, 16.9), "Olancho": (-85.7, 14.9), "Putumayo": (-76.6, 0.6), "Bekaa": (36.0, 33.85), "Leverkusen": (6.98, 51.03), "Montevideo": (-56.16, -34.90),
 "Abuja": (7.49, 9.06), "Arlington": (-77.05, 38.86), "Langley": (-77.15, 38.95), "Naypyidaw": (96.13, 19.75), "Lyon": (4.85, 45.78), "Manzanillo": (-104.32, 19.05),
 "Buenaventura": (-77.03, 3.88), "Santos": (-46.33, -23.96), "Algeciras": (-5.45, 36.13), "Kuwait City": (47.98, 29.38), "Jakarta": (106.85, -6.21), "Hanoi": (105.83, 21.03),
 "Richmond": (-77.44, 37.54), "Uraba": (-76.65, 7.88), "Guatemala City": (-90.51, 14.63), "Portland": (-122.68, 45.52), "Kingston": (-76.79, 17.99), "Newark": (-74.17, 40.74), "Berlin": (13.40, 52.52), "Bangkok": (100.50, 13.76), "Nuevo Laredo": (-99.51, 27.48),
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
            "roles": ["Country named on this slide"], "steps": steps, "players": [], "src": src or [], "rec": rec,
            "bridge": bridge, "dg": dg or []}



# ---- source links
WDR26 = "https://www.unodc.org/unodc/frontpage/2026/june/wdr26-findings.html"
WDR26UN = "https://news.un.org/en/story/2026/06/1167817"
WDR26HL = "https://www.drugsandalcohol.ie/46007/1/WDR26_Highlights.pdf"
IFF = "https://www.unodc.org/unodc/en/press/releases/2011/October/unodc-estimates-that-criminals-may-have-laundered-usdollar-1.6-trillion-in-2009.html"
IFFOJP = "https://www.ojp.gov/ncjrs/virtual-library/abstracts/estimating-illicit-financial-flows-resulting-drug-trafficking-and"
GITOC = "https://ocindex.net/"
GITOCPR = "https://globalinitiative.net/wp-content/uploads/2025/10/EN-GOCI25-PR.pdf"
GITOCREP = "https://globalinitiative.net/wp-content/uploads/2025/11/Global-Organized-Crime-Index-2025-Crime-at-a-Crossroads-GI-TOC-November-2025.pdf"
GITOCCND = "https://globalinitiative.net/?p=43192"
WHOALC = "https://www.who.int/news/item/25-06-2024-over-3-million-annual-deaths-due-to-alcohol-and-drug-use-majority-among-men"
NUTT = "https://www.thelancet.com/journals/lancet/article/PIIS0140-6736(10)61462-6/fulltext"
HARPERS = "https://harpers.org/archive/2016/04/legalize-it-all/"
HRI = "https://hri.global/flagship-research/death-penalty/the-death-penalty-for-drug-offences-global-overview-2025/"
HRIPDF = "https://hri.global/wp-content/uploads/2026/03/HRI-GO-Death-penalty-drugs-2025-FINAL.pdf"
CND2020 = "https://news.un.org/en/story/2020/12/1079132"
PANEL = "https://www.unodc.org/unodc/en/press/releases/2026/March/commission-on-narcotic-drugs-establishes-expert-panel-for-2029-global-drug-policy-review.html"
IDPCPANEL = "https://idpc.net/our-work/un-level-engagement/cnd-expert-panel"
UNODCDON = "https://www.unodc.org/unodc/ar/donors/partners.html"
MAJORS27 = "https://www.whitehouse.gov/briefings-statements/2026/09/president-trump-designates-the-2027-majors-list/"
MAJORS26 = "https://www.govinfo.gov/content/pkg/DCPD-202500905/html/DCPD-202500905.htm"
CRSCOL = "https://www.congress.gov/crs_external_products/IN/PDF/IN12610/IN12610.2.pdf"
FTO = "https://www.state.gov/designation-of-international-cartels/"
BOATS = "https://pbs.org/newshour/nation/u-s-forces-strike-vessel-in-pacific-killing-2-accused-of-trafficking-drugs"
BOATSAJ = "https://www.aljazeera.com/news/2026/3/17/us-confirms-157-killed-in-maritime-strikes-experts-call-extrajudicial"
MADURO = "https://www.jurist.org/news/2026/07/new-york-court-sets-june-1-trial-date-for-venezuelan-president-nicolas-maduro/"
MADURONPR = "https://www.npr.org/2026/01/04/nx-s1-5666351/nicolas-maduro-new-york-court-charges"
JOH = "https://www.npr.org/2025/12/02/nx-s1-5628382/trump-pardons-honduran-ex-president-juan-orlando-hernandez"
JOHPBS = "https://www.pbs.org/newshour/world/former-honduras-president-hernandez-freed-from-prison-after-trump-pardon"
HSBC = "https://www.justice.gov/archives/opa/pr/hsbc-holdings-plc-and-hsbc-bank-usa-na-admit-anti-money-laundering-and-sanctions-violations"
HSBCICIJ = "https://www.icij.org/?p=17950"
TBTJ = "https://financialservices.house.gov/uploadedfiles/07072016_oi_tbtj_sr.pdf"
WACH = "https://www.theguardian.com/world/2011/apr/03/us-bank-mexico-drug-gangs"
COSTA = "https://www.theguardian.com/global/2009/dec/13/drug-money-banks-saved-un-cfief-claims"
TD = "https://www.justice.gov/opa/pr/td-bank-pleads-guilty-bank-secrecy-act-and-money-laundering-conspiracy-violations-18b"
FINCEN = "https://www.fincen.gov/news/news-releases/fincen-issues-advisory-and-financial-trend-analysis-chinese-money-laundering"
PURDUE = "https://www.justice.gov/archives/opa/pr/justice-department-announces-global-resolution-criminal-and-civil-investigations-opioid"
MCK = "https://www.justice.gov/archives/opa/pr/justice-department-announces-resolution-criminal-and-civil-investigations-mckinsey-companys"
CDC25 = "https://cdc.gov/nchs/pressroom/releases/20260513.html"
CDC24 = "https://cdc.gov/nchs/pressroom/releases/20250514.html"
KERRY = "https://nsarchive2.gwu.edu/NSAEBB/NSAEBB2/index.html"
SIGAR = "https://www.sigar.mil/pdf/lessonslearned/SIGAR-18-52-LL.pdf"
PRI = "https://www.penalreform.org/global-prison-trends-2022/"
PRI2 = "https://dpnsee.org/tag/global-prison-trends-2022/"
ACLU = "https://www.aclu.org/publications/tale-two-countries-racially-targeted-arrests-era-marijuana-reform"
FBI19 = "https://ucr.fbi.gov/crime-in-the-u.s/2019/crime-in-the-u.s.-2019/topic-pages/persons-arrested"
ICC = "https://www.icc-cpi.int/philippines"
CFR = "https://www.cfr.org/backgrounder/mexicos-long-war-drugs-crime-and-cartels"
SESNIE = "https://doi.org/10.1088/1748-9326/aa6fff"
SESNIE2 = "https://phys.org/news/2017-05-narco-deforestation-links-loss-central-american.pdf"
IJ = "https://ij.org/report/policing-for-profit-3/"
GCDP = "https://www.globalcommissionondrugs.org/reports/the-war-on-drugs"
ATLAS = "https://globalinitiative.net/wp-content/uploads/2018/09/Atlas-Illicit-Flows-FINAL-WEB-VERSION-copia-compressed.pdf"
EUROPORT = "https://www.europol.europa.eu/publication-events/main-reports/criminal-networks-in-eu-ports-risks-and-challenges-for-law-enforcement"
CHIQ = "https://www.justice.gov/archive/opa/pr/2007/March/07_nsd_161.html"
PORTUGAL = "https://transformdrugs.org/blog/drug-decriminalisation-in-portugal-setting-the-record-straight"
AMNESTY = "https://www.amnesty.org/en/what-we-do/drug-policy-reform/"
TRANSFORM26 = "https://transformdrugs.org/blog/un-world-drug-report-problems-but-no-solutions"
CAPTURE = "https://welcometoyourgalaxy.github.io/capture/"
WDR26F = "https://www.unodc.org/unodc/frontpage/2026/june/wdr26-findings.html"
WDRPWID = "https://data.unodc.org/wdr2026?page=103"
WDRCAN = "https://data.unodc.org/wdr2026?page=116"
WHOCOCA = "https://who.int/news/item/23-04-2026-un-drug-policy-body-acts-on-who-recommendations-to-control-new-psychoactive-substances-and-considers-coca-leaf-review"
GFI = "https://gfintegrity.org/report/transnational-crime-and-the-developing-world/"
INCBPAIN = "https://unis.unvienna.org/unis/en/pressrels/2021/unisnar1436.html"
WHOPAIN = "https://www.who.int/news/item/16-06-2023-people-with-medical-needs-are--left-behind-in-pain--reveals-new-report"
DECRIM = "https://idpc.net/press/2020/01/how-can-we-end-the-war-on-drug-users-ask-the-50-jurisdictions-worldwide-that-have-decriminalised-drug-use"
GSHR = "https://hri.global/flagship-research/the-global-state-of-harm-reduction/the-global-state-of-harm-reduction-2024/"
HRIAID = "https://hri.global/wp-content/uploads/2023/09/HRI_Aid-for-the-War-on-Drugs_Final-1.pdf"
HRIAIDN = "https://filtermag.org/drug-war-foreign-aid/"
USCANN = "https://usafacts.org/articles/how-marijuana-laws-are-different-between-states/"
CDET = "https://www.unodc.org/roseap/uploads/archive/documents/press-release/2022/UNODC_UNAIDS_compulsory_treatment_joint_PRESS_RELEASE.pdf"
RELEASE16 = "https://idpc.net/publications/2016/03/a-quiet-revolution-drug-decriminalisation-across-the-globe"
RELEASE16PDF = "https://old.idhdp.com/media/531832/release-a-quiet-revolution-2016.pdf"
EUDACAN = "https://www.euda.europa.eu/publications/faqs/cannabis-laws-in-europe-faq_en"
BINANCE = "https://www.justice.gov/opa/pr/binance-and-ceo-plead-guilty-federal-charges-4b-resolution"
