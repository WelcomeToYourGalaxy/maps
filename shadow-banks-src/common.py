# -*- coding: utf-8 -*-
"""Shared helpers and source links for the story files of shadow_banks.html (The Shadow Half)."""
import re

# ---- places used for the camera, pins and lines (longitude, latitude)
P = {
 "Basel": (7.59, 47.56), "Madrid": (-3.70, 40.42), "Paris": (2.35, 48.86), "Washington": (-77.04, 38.90), "New York": (-74.00, 40.71),
 "London": (-0.10, 51.51), "Frankfurt": (8.68, 50.11), "Luxembourg": (6.13, 49.61), "Dublin": (-6.26, 53.35), "George Town": (-81.38, 19.29),
 "Amsterdam": (4.90, 52.37), "Zurich": (8.54, 47.37), "Beijing": (116.40, 39.90), "Shanghai": (121.47, 31.23), "Hong Kong": (114.17, 22.30),
 "Mumbai": (72.88, 19.08), "New Delhi": (77.21, 28.61), "Tokyo": (139.69, 35.69), "Singapore": (103.82, 1.35), "Nassau": (-77.34, 25.05),
 "Boston": (-71.06, 42.36), "Dallas": (-96.80, 32.78), "Detroit": (-83.05, 42.33), "Pontiac": (-83.29, 42.64), "Miami": (-80.19, 25.76),
 "Birmingham AL": (-86.80, 33.52), "Irving": (-96.95, 32.81), "Rochester Hills": (-83.15, 42.66), "Wilmington": (-75.55, 39.74),
 "Chicago": (-87.63, 41.88), "Los Angeles": (-118.24, 34.05), "Toronto": (-79.38, 43.65), "Mexico City": (-99.13, 19.43), "Vienna VA": (-77.27, 38.90),
 "Philadelphia": (-75.17, 39.95), "Brussels": (4.35, 50.85), "Hangzhou": (120.16, 30.27), "Stockholm": (18.07, 59.33),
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
GMR = "https://www.fsb.org/2026/12/global-monitoring-report-on-nonbank-financial-intermediation-2026/"
GMRPDF = "https://www.fsb.org/uploads/P151226-1.pdf"
GMRPR = "https://www.fsb.org/2026/12/fsb-reports-rise-in-nonbank-financial-intermediation-to-298-1-trillion-in-2025/"
GMR25 = "https://www.fsb.org/uploads/P161225.pdf"
PCR = "https://www.fsb.org/uploads/P060526.pdf"
FSBABOUT = "https://www.fsb.org/about/"
FSBMEM = "https://www.fsb.org/about/fsb-members/"
FSBMAR = "https://www.fsb.org/2020/11/holistic-review-of-the-march-market-turmoil/"
FSBLEV = "https://www.fsb.org/2025/07/fsb-publishes-recommendations-to-address-financial-stability-risks-created-by-leverage-in-nonbank-financial-intermediation/"
FSR = "https://www.federalreserve.gov/publications/files/financial-stability-report-20261113.pdf"
FSOCDES = "https://home.treasury.gov/policy-issues/financial-markets-financial-institutions-and-fiscal-service/fsoc/designations"
FSOCMORT = "https://home.treasury.gov/system/files/261/FSOC-2024-Nonbank-Mortgage-Servicing-Report.pdf"
TREMMF = "https://home.treasury.gov/news/press-releases/hp1147"
GAOAIG = "https://www.gao.gov/products/gao-11-616"
GAOFED = "https://www.gao.gov/products/gao-11-696"
GAOMORT = "https://files.gao.gov/reports/GAO-26-107436/index.html"
CIMA = "https://www.cima.ky/investment-statistics"
SECARCH = "https://www.sec.gov/news/press-release/2022-70"
DOJHWANG = "https://www.justice.gov/usao-sdny/pr/founder-and-head-archegos-capital-management-bill-hwang-sentenced-18-years-prison"
DOJSBF = "https://www.justice.gov/archives/opa/pr/samuel-bankman-fried-sentenced-25-years-his-orchestration-multiple-fraudulent-schemes"
FINCENCMLN = "https://www.fincen.gov/news/news-releases/fincen-issues-advisory-and-financial-trend-analysis-chinese-money-laundering"
FINCENIA = "https://www.fincen.gov/news/news-releases/fincen-issues-final-rule-postpone-effective-date-investment-adviser-rule-2028"
FBIBULL = "https://www.occrp.org/en/daily/12814-blueleaks-fbi-aware-large-investment-funds-enable-money-laundering"
BOELDI = "https://www.bankofengland.co.uk/quarterly-bulletin/2023/2023/financial-stability-buy-sell-tools-a-gilt-market-case-study"
BOEBU = "https://bankunderground.co.uk/2023/07/18/lifting-the-lid-on-a-liquidity-crisis/"
NBERNH = "https://www.nber.org/papers/w28474"
BFINH = "https://bfi.uchicago.edu/insight/finding/does-private-equity-investment-in-healthcare-benefit-patients-evidence-from-nursing-homes"
GLOBESTEW = "https://www.bostonglobe.com/2024/04/02/business/cerberus-capital-management-steward-health-care/"
BROOKSTEW = "https://www.brookings.edu/articles/lessons-from-the-collapse-of-steward-health-care/"
FTCIH = "https://www.ftc.gov/legal-library/browse/cases-proceedings/202-3170-invitation-homes-inc-ftc-v"
DOL401 = "https://www.dol.gov/newsroom/releases/ebsa/ebsa20261208"
RBIAPPS = "https://www.jurist.org/news/2021/11/india-central-bank-working-group-recommends-new-law-to-prevent-illegal-digital-lending/"
P2PZERO = "https://english.www.gov.cn/statecouncil/ministries/202011/28/content_WS5fc21393c6d0f72576940d63.html"
P2PLOSS = "https://www.caixinglobal.com/2020-11-07/chinas-3-year-crackdown-leaves-just-3-p2p-lenders-standing-101624086.html"
ZZCAIXIN = "https://www.caixinglobal.com/2026-02-09/china-court-widens-shadow-banking-giant-zhongzhis-bankruptcy-case-102413011.html"
ZZCNN = "https://amp.cnn.com/cnn/2024/01/05/business/chinese-shadow-bank-zhongzhi-bankrupcty"
SEC5TH = "https://www.mofo.com/resources/insights/240612-fifth-circuit-vacates-sec-private-fund-adviser-rules"
DIMON = "https://fortune.com/2025/10/15/jamie-dimon-issues-private-credit-warning-when-you-see-one-cockroach-there-are-probably-more/"
FIRSTB = "https://www.aol.com/finance/wall-street-might-panicking-over-142845492.html"
BLKAUM = "https://www.ai-cio.com/news/blackrock-aum-tops-15-5t/"
ALTSAUM = "https://rankiapro.com/en/insights/largest-alternative-asset-managers/"
REVDOOR = "https://fortune.com/2015/04/16/financial-crisis-bernanke-wallstreet"
REVDOOR2 = "https://www.wsws.org/en/articles/2013/11/21/geit-n21.pdf"
RPFYALE = "https://elischolar.library.yale.edu/journal-of-financial-crises/vol7/iss2/9/"
RPFNEWS = "https://www.investmentnews.com/mutual-funds/huge-money-market-fund-breaks-the-buck/17433"
MCCULLEY = "https://www.imf.org/external/pubs/ft/fandd/2013/06/basics.htm"
LEVLEND = "https://www.whitecase.com/insight-alert/migration-corporate-lending-banks-private-credit-key-drivers-and-market-implications"
HMDA25 = "https://www.spglobal.com/market-intelligence/en/news-insights/articles/2026/7/top-mortgage-lenders-post-big-gains-in-2025-as-originations-grow-103657284"
LORDS = "https://www.hsfkramer.com/en_US/notes/fsrandcorpcrime/2026-posts/private-credit-growing-regulatory-concerns"
BOESWES = "https://www.forvismazars.com/uk/en/insights/financial-services-insights/private-credit-interlinkages-with-banks"
FDIC = "https://www.fdic.gov/resources/deposit-insurance/"
WBGFDD = "https://www.worldbank.org/en/publication/gfdr/data/global-financial-development-database"
