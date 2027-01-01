# -*- coding: utf-8 -*-
"""Shared helpers, places and source links for the story of space_industry.html (Who Runs Space)."""
import re

# ---- places used for the camera, pins and lines (longitude, latitude)
P = {
 "Vienna": (16.42, 48.23), "Geneva": (6.14, 46.22), "Washington": (-77.04, 38.90), "Paris": (2.35, 48.86), "Beijing": (116.40, 39.90), "Moscow": (37.62, 55.75),
 "Kigali": (30.06, -1.95), "Nuku'alofa": (-175.20, -21.14), "Luxembourg": (6.13, 49.61), "Abu Dhabi": (54.37, 24.45), "Tokyo": (139.69, 35.69), "New Delhi": (77.21, 28.61),
 "Starbase": (-97.16, 26.00), "Cape Canaveral": (-80.60, 28.52), "Vandenberg": (-120.61, 34.63), "Kourou": (-52.77, 5.24), "Baikonur": (63.31, 45.92), "Plesetsk": (40.58, 62.93),
 "Jiuquan": (100.29, 40.96), "Xichang": (102.03, 28.25), "Taiyuan": (111.61, 38.85), "Wenchang": (110.95, 19.61), "Sriharikota": (80.23, 13.72), "Mahia": (177.87, -39.26),
 "Alcantara": (-44.40, -2.37), "Woomera": (136.50, -30.95), "Kherson": (32.62, 46.64), "Turks and Caicos": (-71.80, 21.80), "Xianqiao": (107.20, 26.55),
 "Ituna": (-103.50, 51.17), "Naples": (-81.79, 26.14), "Mukuku": (37.60, -1.90), "Komorniki": (16.81, 52.34), "Haywood County": (-82.98, 35.56),
 "Chantilly": (-77.43, 38.89), "Huntsville": (-86.59, 34.73), "San Jose": (-84.09, 9.93), "Darmstadt": (8.65, 49.87), "Boulder": (-105.27, 40.01), "Window Rock": (-109.05, 35.68),
 "Colorado Springs": (-104.82, 38.83), "New York": (-74.00, 40.71), "Brasilia": (-47.88, -15.79), "Tucson": (-110.97, 32.22), "Canberra": (149.13, -35.28), "Seattle": (-122.33, 47.61),
 "Miami": (-80.19, 25.76), "Guiyang": (106.63, 26.65), "Shanghai": (121.47, 31.23), "Redmond": (-122.12, 47.67), "Berlin": (13.40, 52.52), "Regina": (-104.62, 50.45), "Great Slave Lake": (-112.0, 62.5), "Alexandria": (-77.05, 38.80),
}
WORLD = ((15, 18), 1.15)


def para(t):
    """Blank-line separated text to the engine's <br><br> paragraphs."""
    t = t.strip()
    t = re.sub(r"\n[ \t]*\n+", "<br><br>", t)
    return re.sub(r"\s*\n\s*", " ", t)


def S(cap, t, p="The whole world", y="Today", at=None, z=None, w=0, reg=False, add=None, arcs=None, pins=None,
      pl=None, ex=None, src="", data=None, net=None, rings=0, top=0, m=None, cam=None, camz=None, ports=0):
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
            "reg": bool(reg), "m": m, "plt": None, "add": dict((k, 0) for k in (add or [])), "arcs": A, "an": AN, "pins": PN,
            "pl": list(pl or []), "ex": list(ex or []), "src": src, "net": net, "data": ({"k": data} if isinstance(data, str) else data),
            "rings": 1 if rings else 0, **({"top": 1} if top else {}), **({"cam": list(cam)} if cam else {}), **({"ports": 1} if ports else {}), **({"camz": camz} if camz else {})}


def F(id, part, title, kick, sum, bridge, rec, steps, src=None, dg=None):
    return {"id": id, "part": part, "scope": "world", "title": title, "kick": kick, "sum": para(sum), "out": "",
            "roles": ["Named on this slide"], "steps": steps, "players": [], "src": src or [], "rec": rec,
            "bridge": bridge, "dg": dg or []}


# ---- source links
CELES = "https://celestrak.org/satcat/search.php"
SFREP = "https://payloadspace.com/breaking-down-the-686b-space-economy/"
SFPDF = "https://www.spacefoundation.org/wp-content/uploads/2026/07/SF-GSE-REPORT-2026July-FOR-RELEASE.pdf"
NOVA25 = "https://nova.space/press-release/global-space-spending-reaches-137b-marking-a-defense-led-era/"
NOVA24 = "https://www.advanced-television.com/2025/01/16/report-government-space-budgets-hit-135bn-in-2024"
NOVACTY = "https://newspaceeconomy.ca/2026/01/26/137-billion-reasons-why-the-space-economy-is-just-getting-started/"
BRYCE = "https://brycetech.com/reports/report-documents/global-orbital-activity-2025/BryceTech_Orbital_Launches_2025.pdf"
FOOL = "https://www.aol.com/articles/spacex-rsquo-market-share-commercial-153006348.html"
XAI = "https://axios.com/2026/02/02/elon-musk-spacex-xai"
IPONPR = "https://www.npr.org/2026/06/12/nx-s1-5855004/stock-ai-spacex-ipo-elon-musk"
IPOCBS = "https://www.cbsnews.com/news/spacex-stock-price-ipo-spcx-initial-public-offering/"
IPOREU = "https://thedailyrecord.com/2026/06/12/spacex-prices-record-ipo/"
FCCODC = "https://docs.fcc.gov/public/attachments/DA-26-113A1.pdf"
MCDOWELL = "https://satnews.com/2026/02/01/musk-wants-another-1-million-satellites/"
CHINA200 = "https://satnews.com/2026/01/23/the-200000-satellite-filing-when-commercial-loopholes-become-state-weapons/"
RWANDA = "https://www.advanced-television.com/2021/10/18/rwanda-files-with-itu-for-327000-satellites"
ESASTAT = "https://sdup.esoc.esa.int/discosweb/statistics/"
ESA26 = "https://www.esa.int/Space_Safety/Space_Debris/ESA_Space_Environment_Report_2026"
ESA25 = "https://www.esa.int/Space_Safety/Space_Debris/ESA_Space_Environment_Report_2025"
CRASH = "https://arxiv.org/abs/2512.09643"
CRASHNEWS = "https://www.theweathernetwork.com/en/news/science/space/crash-clock-tracks-collision-risks-in-low-earth-orbit"
WAPO = "https://www.washingtonpost.com/technology/interactive/2025/elon-musk-business-government-contracts-funding/"
SFBUD = "https://www.govexec.com/management/2026/04/space-force-workers-budget-increase/413033/"
SFBUD2 = "https://www.airandspaceforces.com/space-force-80-percent-funding-boost-2027-budget"
GDOME = "https://www.washingtonexaminer.com/?p=4513894"
OIG = "https://oig.nasa.gov/docs/IG-22-003.pdf"
OIGSLS = "https://oig.nasa.gov/wp-content/uploads/2024/02/IG-23-015.pdf"
ARTEMIS = "https://www.nasa.gov/news-release/nasa-celebrates-as-artemis-accords-surpasses-75-signatories/"
ARTWIKI = "https://en.wikipedia.org/wiki/Artemis_Accords"
ACCTEXT = "https://www.nasa.gov/artemis-accords/"
SWF = "https://www.swfound.org/publications-and-reports/insight-jul2026-copuos-at-a-turning-point-balancing-a-vital-mandate-with-membership-growth-and-global-realities"
UNSTATUS = "https://www.unoosa.org/oosa/en/ourwork/spacelaw/treaties/status/index.html"
OSTTEXT = "https://www.unoosa.org/oosa/en/ourwork/spacelaw/treaties/outerspacetreaty.html"
OSTWIKI = "https://en.wikipedia.org/wiki/Outer_Space_Treaty"
MOONWIKI = "https://en.wikipedia.org/wiki/Moon_Treaty"
MOONTEXT = "https://www.unoosa.org/oosa/en/ourwork/spacelaw/treaties/moon-agreement.html"
ILRSWIKI = "https://en.wikipedia.org/wiki/International_Lunar_Research_Station"
MANEUV = "https://space.com/space-exploration/satellites/every-spacex-starlink-satellite-has-to-dodge-a-collision-almost-weekly-and-experts-fear-the-worst"
SUBS = "https://broadbandbreakfast.com/starlink-reaches-13-6-million-subscribers-globally-as-spacex-revenue-jumps-161/"
ASAT = "https://www.armscontrol.org/act/2021-12/news/russian-asat-test-creates-massive-debris"
ASATCSET = "https://cset.georgetown.edu/publication/mapping-space-debris/"
ASATVC = "https://www.visualcapitalist.com/anti-satellite-weapons/"
NOAA23 = "https://csl.noaa.gov/news/2023/388_1016.html"
NOAA25 = "https://csl.noaa.gov/news/2025/427_0428.html"
ALUMINA = "https://www.scientificamerican.com/article/satellite-mega-constellations-could-jeopardize-ozone-hole-recovery"
STARSHIP = "https://www.rnz.co.nz/news/top/544170/240-flights-disrupted-by-musk-s-latest-starship-failure"
PROPUB = "https://www.propublica.org/article/spacex-faa-launch-airlines-safety-explosions-florida-caribbean"
ALCAN = "https://www.socioambiental.org/en/socio-environmental-news/In-a-historic-decision--Brazil-is-condemned-for-violating-the-rights-of-quilombolas"
ALCANCT = "https://corteidh.or.cr/docs/comunicados/cp_18_2025.pdf"
GAOFCC = "https://www.gao.gov/products/gao-23-105005"
INDEM = "https://sgp.fas.org/crs/space/IF12403.pdf"
HUBBLE = "https://pmc.ncbi.nlm.nih.gov/articles/PMC12675296"
RESLAW = "https://cjil.uchicago.edu/online-archive/who-dares-wins-how-property-rights-space-could-be-dictated-countries-willing-make"
EO13914 = "https://uscode.house.gov/us/usc/119-118/t51/s51302/"
KHERSON = "https://kyivindependent.com/musk-ordered-starlink-shutdown-over-kherson-during-ukraines-2022-counteroffensive-reuters-reports"
INJURY = "https://www.npr.org/2023/11/16/1213401059/at-spacex-worker-injuries-soar-in-elon-musks-rush-to-mars-reuters-reports"
INJURY2 = "https://techcrunch.com/2025/07/18/starbase-injury-rates-outpace-rivals-as-spacex-chases-its-mars-moonshot"
FALLPL = "https://www.space.com/space-exploration/launches-spacecraft/spacex-falcon-9-rocket-debris-creates-dramatic-fireball-over-europe-crashes-in-poland"
FALLSK = "https://www.scientificamerican.com/article/spacex-dropped-space-junk-on-my-neighbors-farm-heres-what-happened-next/"
FALLWIKI = "https://en.wikipedia.org/wiki/List_of_space_debris_fall_incidents"
CHINABOOST = "https://gizmodo.com/china-rocket-booster-crash-leaking-toxic-fuel-1851557049"
LOBBY = "https://political.org/2026/11/20/spacex-hires-five-democratic-lobbyists-from-mehlman-consulting-as-democrats-prepare-probes-of-elon-musks-company/"
STOCK = "https://news.bloomberglaw.com/texas-brief/trump-officials-held-millions-of-dollars-of-spacex-ahead-of-ipo"
STARSHIELD = "https://www.timesofisrael.com/elon-musks-spacex-building-spy-satellite-network-for-us-intel-agency-sources-say/"
OZONE = "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12148926/"
ART2 = "https://www.nasa.gov/news-release/nasa-welcomes-record-setting-artemis-ii-moonfarers-back-to-earth/"
DISPLACE = "https://room.eu.com/article/space-architecture-on-earth"
KOUROU = "https://thecommonsjournal.org/articles/10.5334/ijc.1284"
STARBASE = "https://www.scientificamerican.com/article/elon-musks-spacex-city-starbase-faces-opposition-from-its-texas-neighbors/"
STARBEACH = "https://www.texastribune.org/2025/06/01/texas-legislature-starbase-elon-musk-spacex-beach/"
NAVAJO = "https://www.npr.org/2024/01/07/1223377817/navajo-moon-human-remains"
TONGA = "https://en.wikipedia.org/wiki/Tongasat"
PAPER = "https://www.nyulawglobal.org/globalex/paper_satellites_free_use_outer_space1.html"
GEO82 = "https://cil.nus.edu.sg/?p=98638"
ISAAC = "https://www.cbsnews.com/news/jared-isaacman-confirmed-nasa-administrator"
GEN2 = "https://docs.fcc.gov/public/attachments/DOC-417881A1.pdf"
CONST = "https://keeptrack.space/top-10/10-satellite-constellations-being-built-right-now"
ITUFF = "https://www.itu.int/en/mediacentre/Pages/PR-2025-11-17-Facts-and-Figures.aspx"
SOUTHPOLE = "https://spacenews.com/nasa-and-china-are-eyeing-the-same-landing-sites-near-the-lunar-south-pole/"
HE3 = "https://bluefors.com/press-releases/bluefors-to-source-Helium-3-from-the-moon-with-interlune-to-power-next-phase-of-quantum-industry-growth/"
K954 = "https://en.wikipedia.org/wiki/Kosmos_954"
GPSGOV = "https://www.gps.gov/systems/gps/"
ITUABOUT = "https://www.itu.int/en/ITU-R/space/Pages/default.aspx"
KESSLER = "https://en.wikipedia.org/wiki/Kessler_syndrome"
FCC5 = "https://www.fcc.gov/document/fcc-adopts-new-5-year-rule-deorbiting-satellites"
SITESWP = "https://en.wikipedia.org/wiki/List_of_rocket_launch_sites"
FAASPT = "https://www.faa.gov/space/spaceports_by_state"
SPAMER = "https://www.abqjournal.com/business/spaceport-america-says-virgin-galactic-has-slashed-payments-for-services-hurting-budget/3099677"
CAMDEN = "https://www.gpb.org/news/2023/02/07/georgia-supreme-court-upholds-local-referendum-opposing-spaceport-camden"
CAMDENCOST = "https://www.gpb.org/news/2023/08/23/5-things-spaceport-camden-spending-0"
LL2 = "https://thespacedevs.com/llapi"
P["Upham"] = (-106.97, 32.99); P["Camden County"] = (-81.51, 30.93); P["Jacksonville"] = (-81.88, 30.22); P["Titusville"] = (-80.80, 28.51); P["Houston"] = (-95.16, 29.61); P["Midland"] = (-102.20, 31.94); P["Burns Flat"] = (-99.20, 35.34); P["Watkins"] = (-104.54, 39.79)

# ---- added for the exploration story
P.update({"Goldstone": (-116.89, 35.43), "Madrid": (-4.25, 40.43), "Pasadena": (-118.17, 34.20), "Kent WA": (-122.24, 47.41), "Tanegashima": (130.97, 30.40), "Vostochny": (128.33, 51.88)})
NOVAEXP = "https://nova.space/press-release/novaspace-forecasts-global-space-exploration-investment-to-reach-31-billion-by-2034/"
MOONLIST = "https://en.wikipedia.org/wiki/List_of_missions_to_the_Moon"
HLSOIG = "https://oig.nasa.gov/news/artemis-lander-program-faces-schedule-delays-and-unmitigated-crew-safety-risks"
HLSREP = "https://oig.nasa.gov/wp-content/uploads/2026/03/final-report-ig-26-004-nasas-management-of-the-human-landing-system-contracts.pdf"
HLSBLUE = "https://techcrunch.com/2023/05/19/nasa-picks-blue-origin-led-team-to-build-second-human-landing-system-on-the-moon-joining-spacex"
CLPSOIG = "https://oig.nasa.gov/news/examining-the-commercial-lander-services-powering-nasas-return-to-the-moon/"
ARTPLAN = "https://www.nasa.gov/missions/artemis/nasa-strengthens-artemis-adds-mission-refines-overall-architecture/"
MSR = "https://www.theregister.com/2026/01/16/nasa_science_budget/"
MSRSPACE = "https://www.space.com/astronomy/mars/experts-push-back-against-cancellation-of-nasas-mars-sample-return-project"
MARSFREE = "https://spacenews.com/op-ed-no-mars-is-not-a-free-planet-no-matter-what-spacex-says/"
MARSUT = "https://www.universetoday.com/articles/one-of-the-terms-of-service-for-starlink-is-that-you-recognize-mars-as-a-free-planet"
MAKERS = "https://airbus.com/en/space/exploration"
MAKLM = "https://lockheedmartin.com/en-us/news/features/2021/mission-support-area---drivers-of-discovery.html"
MAKNEC = "https://www.nec.com/en/global/ad/cosmos/hayabusa2/6eyes/index.html"
MAKCAST = "https://cast.cn/english/channel/1673"
MAKTAS = "https://www.thalesgroup.com/en/node/2738862"

# ---- added for the top-down rundown (Who Runs Space)
P.update({"Bremen": (8.80, 53.08), "Toyota City": (137.16, 35.08), "Brampton": (-79.76, 43.70), "JSC": (-95.09, 29.55), "Korolyov": (37.81, 55.91), "Bengaluru": (77.57, 13.03),
          "Tsukuba": (140.13, 36.07), "New Orleans": (-89.91, 30.02), "Promontory": (-112.44, 41.66), "Canoga Park": (-118.60, 34.20), "Golden": (-105.22, 39.76), "Hawthorne": (-118.33, 33.92),
          "New Norcia": (116.19, -31.05), "Cebreros": (-4.37, 40.45), "Malargue": (-69.40, -35.78), "Jiamusi": (130.77, 46.49), "Kashgar": (76.03, 39.51), "Neuquen": (-70.15, -38.19),
          "Usuda": (138.36, 36.13), "Byalalu": (77.37, 12.90), "Star City": (38.11, 55.88), "Cologne": (7.12, 50.85), "KSC": (-80.65, 28.57), "Pittsburgh": (-80.02, 40.45),
          "Cedar Park": (-97.82, 30.52), "Bethesda": (-77.14, 39.03), "Tidbinbilla": (148.98, -35.40), "Helsinki": (24.94, 60.17)})
KAZ = "https://payloadspace.com/ilrs-member-kazakhstan-joins-the-artemis-accords"
ILRS17 = "https://en.people.cn/n3/2025/0424/c90000-20306953.html"
GATEWAY = "https://www.theregister.com/2026/03/24/goodbye_lunar_gateway_nasa_ditches/"
CANARM = "https://www.canada.ca/en/space-agency/news/2026/08/canada-intends-to-repurpose-canadarm3-investments-to-support-the-next-phase-of-lunar-exploration.html"
ESABUD = "https://www.space.com/space-exploration/europe-passes-record-breaking-space-budget-while-nasa-hit-with-deep-cuts"
ESA2026 = "https://www.advanced-television.com/2026/01/12/esa-2026-budget-rises-7-6"
NASABUD = "https://www.planetary.org/articles/analyzing-the-fy-2027-nasa-budget-request"
OVERHAUL = "https://www.cbsnews.com/news/nasa-artemis-moon-program-overhaul/"
ART3CREW = "https://www.nasa.gov/news-release/nasa-marches-toward-artemis-iii-mission-in-2027-names-crew-members/"
CN99 = "https://www.globaltimes.cn/page/202612/1377116.shtml"
CNTEST = "https://www.chinadaily.com.cn/a/202602/11/WS698bf2b4a310d6866eb38a93.html"
CN2027 = "https://global.chinadaily.com.cn/a/202612/25/WS6b2da495e4b03ebf851a4479.html"
LTV = "https://www.geekwire.com/2026/nasa-taps-blue-origin-to-deliver-lunar-rovers-for-moon-base-initiative/"
LTVNASA = "https://www.nasa.gov/news-release/nasa-provides-update-on-moon-base-rovers-landers-missions/"
SUITS = "https://www.scientificamerican.com/article/nasa-reveals-astronauts-who-will-fly-artemis-iii-its-next-step-toward-a-moon-landing/"
CALTECH = "https://www.jpl.nasa.gov/news/caltech-welcomes-astrophysicist-ray-jayawardhana-as-new-president/"
DSNWP = "https://en.wikipedia.org/wiki/NASA_Deep_Space_Network"
ESTRACK = "https://en.wikipedia.org/wiki/ESTRACK"
CDSN = "https://en.wikipedia.org/wiki/Chinese_Deep_Space_Network"
ASTRO32 = "https://abc7.com/story/want-fly-moon-nasa-is-looking-new-astronauts-help-grow-artemis-program/20026559/"
WORKFORCE = "https://www.cbsnews.com/news/nasa-workforce-employees-leave-agency"

# ---- added for the infrastructure rundown: factories, test stands, agency centres
P.update({"Noordwijk": (4.42, 52.22), "Michoud": (-89.92, 30.02), "Stennis": (-89.60, 30.36), "Decatur": (-87.08, 34.63), "McGregor": (-97.46, 31.40), "Van Horn": (-104.76, 31.42),
          "Rocket Park": (-80.69, 28.52), "Les Mureaux": (1.91, 48.99), "Vernon": (1.48, 49.09), "Lampoldshausen": (9.38, 49.29), "Colleferro": (13.00, 41.73), "Tianjin": (117.73, 39.09),
          "Xi'an": (108.95, 34.20), "Samara": (50.28, 53.22), "Khimki": (37.44, 55.90), "Tobishima": (136.78, 35.08), "Thiruvananthapuram": (76.87, 8.53), "Mahendragiri": (77.56, 8.28),
          "Greenbelt": (-76.85, 38.99), "Cleveland": (-81.86, 41.41), "Moffett Field": (-122.06, 37.41), "Hampton": (-76.38, 37.09), "Edwards": (-117.88, 34.95), "Le Havre": (0.11, 49.48), "Sagamihara": (139.40, 35.56)})
ISECG = "https://www.nasa.gov/?p=140748"
CCSDS = "https://ccsds.org/about"
NASAFAC = "https://en.wikipedia.org/wiki/NASA_facilities"
CNMERGE = "https://pandaily.com/change-7-moon-new-chapter-china-lunar-program-aug2026"
ISROCEN = "https://www.nrsc.gov.in/nrscnew/isro_centers.php"
CASCSTR = "https://eng.yidaiyilu.gov.cn/p/1915.html"
ROSSTR = "https://newspaceeconomy.ca/2025/12/13/russia-space-governance/"
MICHOUD = "https://www.nasa.gov/michoud-assembly-facility/"
A6PARTS = "https://cnes.fr/actualites/lanceurs-de-nouvelles-usines-ariane-6"
A6SHIP = "https://esa.int/ESA_Multimedia/Images/2024/02/Ariane_6_rocket_ship_docked"
ARGSITES = "https://ariane.group/?p=1023"
LM5SHIP = "https://spaceflightnow.com/2019/10/31/china-on-pace-to-resume-long-march-5-launches-by-end-of-year/"
H3PLANT = "https://www.mhi.com/business/products-services/space-defense/launch-service/mhi-launch-services"
BLUEFAC = "https://www.blueorigin.com/news/florida-investment-matches-ambitious-growth-plans"
BLUETRUCK = "https://finance.yahoo.com/sectors/technology/articles/blue-origin-announces-600m-florida-204505127.html"
SPXFAC = "https://costar.com/article/1367721202/inside-the-real-estate-supporting-spacexs-growth-ambitions"
STENNIS = "https://www.nasa.gov/centers/stennis/news/image-feature/2021/NASAs-Space-Launch-System-Core-Stage-Heads-to-Kennedy-Space-Center"
UTAHRAIL = "https://www.nasa.gov/?p=55694"
ORIONFAC = "https://www.nasa.gov/?p=1004121"
HAINAN = "https://www.chinaservicesinfo.com/s/202208/09/WS62f20a98498ea274927a06e6/commercial-space-launch-site-begins-construction.html"

# ---- added for the five-level story: smaller agencies, capsules and stations, newer rocket firms, suppliers, training, landing grounds, archives
P.update({"Rome": (12.48, 41.89), "Dubai": (55.31, 25.27), "Sacheon": (128.04, 35.05), "Lod": (34.89, 31.97), "Tehran": (51.39, 35.69), "Adelaide": (138.60, -34.93), "Long Beach": (-118.16, 33.82),
          "Louisville": (-105.15, 39.96), "Ottobrunn": (11.77, 48.10), "Augsburg": (10.90, 48.37), "Elche": (-0.70, 38.27), "Hyderabad": (78.47, 17.37), "Chennai": (80.27, 13.08), "Guangzhou": (113.55, 22.80),
          "Mesa": (-111.66, 33.31), "Manassas": (-77.48, 38.75), "Santa Ana": (-117.87, 33.71), "Oak Ridge": (-84.31, 35.93), "Los Alamos": (-106.30, 35.88), "Idaho Falls": (-112.66, 43.59),
          "San Diego": (-118.60, 32.50), "Zhezkazgan": (69.60, 47.30), "Dugway": (-113.00, 40.20), "Siziwang": (111.50, 42.30), "Baltimore": (-76.62, 39.33), "Villanueva": (-3.95, 40.44),
          "Kapustin Yar": (45.72, 48.57), "Kwajalein": (167.73, 8.72), "Sohae": (124.71, 39.66)})
AGLIST = "https://en.wikipedia.org/wiki/List_of_government_space_agencies"
STATIONS = "https://www.nasaspaceflight.com/2026/02/vast-axiom-2026-pam/"
NEWROCK = "https://newmarketpitch.com/blogs/news/space-launch-services-top-startups"
IFRI = "https://www.ifri.org/sites/default/files/2026-09/ifri_senechal-perrouault_lanceurs_chinois_2026.pdf"
TOURISM = "https://spacedaily.com/t-suborbital-space-tourism-blue-origin-virgin-galactic-pause/"
RTG = "https://en.wikipedia.org/wiki/Multi-mission_radioisotope_thermoelectric_generator"
NBL = "https://en.wikipedia.org/wiki/Neutral_Buoyancy_Laboratory"
LUNLAB = "https://en.wikipedia.org/wiki/Lunar_Sample_Laboratory_Facility"
SIZI = "https://en.wikipedia.org/wiki/Siziwang_Banner"
EXOV = "https://exovera.com/wp-content/uploads/2025/08/Commercial-Launch-Sichuan-Site.pdf"
CNESEXP = "https://centrespatialguyanais.cnes.fr/en/algerie"
JIUQ = "https://www.cna.com.tw/news/acn/201610170050.aspx"
THUMBA = "https://www.onmanorama.com/news/kerala/2019/11/26/latin-church-india-space-mission-vssc-title-deed.html"

# ---- launch sites where a source records that people were moved or bought out: (name in data/spaceports.json, name of its ring or None, what happened, source, link)
MOVED = [
 ("Jiuquan Satellite Launch Center", "Jiuquan", "About 1,400 Mongol herders from more than 300 households, moved from 1958 and several times after", "Central News Agency, quoting the Beijing Times", JIUQ),
 ("Plesetsk Cosmodrome", "Plesetsk", "About 4,000 people living in the area, resettled in 1958", "Wikipedia, Mirny", "https://en.wikipedia.org/wiki/Mirny,_Arkhangelsk_Oblast"),
 ("Kapustin Yar", "Kapustin Yar", "Kazakh villagers of the Urda district, 1946; the report says more than 10,000 people and their descendants and names no archive", "Caravan, a Kazakh newspaper", "https://www.caravan.kz/news/osvoenie-mirovogo-kosmosa-nachalos-s-vyseleniya-kazakhov-832675/"),
 ("Cape Canaveral Space Force Station", "Cape Canaveral and Kennedy Space Center, Florida", "Homes around DeSoto Beach bought or condemned from 1949; the last residents were removed through the courts", "Spaceline, History of Cape Canaveral", "https://spaceline.org/?p=6322"),
 ("Kennedy Space Center", "Cape Canaveral and Kennedy Space Center, Florida", "Citrus growers and workers and small towns on Merritt Island, among them Allenhurst and Shiloh, bought out or condemned from 1962", "University of Maryland thesis on the communities of north Merritt Island", "https://drum.lib.umd.edu/items/87a34829-f1c8-4cb8-b027-f0deb5b83f2a"),
 ("Guiana Space Centre, Kourou", "Kourou, French Guiana", "Creole and Indigenous land expropriated; the village of Malmanoury, 264 people in 1962, emptied in 1964", "French space agency; Wikipedia, Malmanoury", CNESEXP),
 ("Woomera Range Complex", "Woomera", "About 20 Martu women and children taken from the Percival Lakes in 1964, before rocket stages were due to fall there", "Museum of Australian Democracy, Yuwali Nixon", "https://marnti-warajanga.moadoph.gov.au/yuwali_nixon.html"),
 ("Satish Dhawan Space Centre", "Sriharikota", "The Yanadi people of the island, around 1970", "Room: The Space Journal", DISPLACE),
 ("Wenchang Space Launch Site", "Wenchang, Hainan", "More than 3,000 farmers moved to new housing during construction, from 2009", "Alwihda Info, carrying the People's Daily", "https://www.alwihdainfo.com/township-in-s-china-s-hainan-sees-tourism-boom-after-forging-ties-with-aerospace-projects-a96042/"),
 ("Reagan Test Site, Kwajalein Atoll", "Kwajalein Atoll", "Islanders of Roi-Namur, Lib and the 13 inhabited islands in the middle of the atoll, moved to Ebeye and elsewhere in the 1960s", "University of Illinois timeline of Marshallese removals", "https://mste.illinois.edu/users/dildine/lis450/450timeline.pdf"),
 ("Sohae Satellite Launching Station", "Sohae", "The village of Pongdong-ri, on whose ground it was built", "Wikipedia, Sohae Satellite Launching Station", "https://en.wikipedia.org/wiki/Sohae_Satellite_Launching_Station"),
 ("Starbase, Texas", "Starbase, Texas", "Most of the roughly 30 houses of Boca Chica Village bought by SpaceX from 2019. Residents said they feared being forced out; the company says it refused to use compulsory purchase", "NBC News; Business Today", "https://www.nbcnews.com/tech/tech-news/disgruntled-neighbors-dwindling-shorebirds-jeopardize-spacex-expansion-rcna7792"),
 ("Wenchang Commercial Space Launch Site", None, "Residents paid to leave the land of its newest pads, 2025", "China in Space", "https://www.china-in-space.com/p/hainan-and-coastal-launch-facilities"),
 ("Alc\u00e2ntara Space Center", None, "312 families from communities founded by people who had escaped slavery, moved inland in the 1980s", "Inter-American Court of Human Rights", ALCANCT),
 ("Thumba Equatorial Rocket Launching Station", None, "183 fishing families and their church, 1962", "Onmanorama", THUMBA),
 ("Kulasekarapattinam Spaceport", None, "Long-established communities, during construction now under way", "Room: The Space Journal", DISPLACE),
 ("White Sands Missile Range", None, "Ranching families ordered out in 1942 for a bombing range that became the rocket range, and never allowed back", "Rangelands journal", "https://journals.uair.arizona.edu/index.php/rangelands/article/download/11848/11121"),
 ("Peenem\u00fcnde", None, "Most of the village's roughly 500 residents, by 1940", "Wikipedia, Peenem\u00fcnde", "https://en.wikipedia.org/wiki/Peenem%C3%BCnde"),
 ("Pituffik Space Base", None, "Inughuit families moved north in 1953 to clear ground beside the air base; a Danish court later ruled it an expropriation", "Wikipedia, Pituffik Space Base", "https://en.wikipedia.org/wiki/Pituffik_Space_Base"),
 ("Gan Island", None, "The island's inhabitants, moved to neighbouring islands for the British base", "Wikipedia, Gan", "https://en.wikipedia.org/wiki/Gan_(Addu_Atoll)"),
 ("Rocket Propulsion Test Complex", None, "About 700 families and five small towns in Mississippi, cleared in the 1960s for what is now Stennis Space Center", "Wikipedia, Stennis Space Center", "https://en.wikipedia.org/wiki/Stennis_Space_Center"),
]

# ---- added for the chapters on mining, money, contracts and law, and for the guides on the criticisms of the industry
P.update({"Denver": (-104.99, 39.74), "London": (-0.12, 51.50), "Shenzhen": (114.06, 22.54), "Los Angeles": (-118.25, 34.05), "Seal Beach": (-118.07, 33.76), "Arlington": (-77.06, 38.87),
          "Ahmedabad": (72.50, 23.03), "Wellington": (174.78, -41.29), "Great Slave Lake": (-110.50, 62.50), "Colleferro": P.get("Colleferro", (13.00, 41.73)), "Decatur": P.get("Decatur", (-87.08, 34.64))})
PEW = "https://www.pewresearch.org/science/2023/07/20/americans-views-of-space-u-s-role-nasa-priorities-and-impact-of-private-companies/"
MINING = "https://www.orbitalintel.org/technology/asteroid-mining-companies/"
ORIGIN = "https://www.shine.cn/news/nation/2104288084/"
SPXFIN = "https://www.satellitetoday.com/business/2026/05/20/spacexs-ipo-filing-gives-first-look-into-companys-financials/"
RKLB25 = "https://investors.rocketlabcorp.com/node/12026/pdf"
FLY25 = "https://investors.fireflyspace.com/news-releases/news-release-details/firefly-aerospace-announces-fourth-quarter-and-full-year-2025"
LUNR25 = "https://www.fool.com/coverage/better-buy/2026/10/01/intuitive-machines-vs-rocket-lab-which-space-stock-can-send-your-returns-into-orbit-in-2026/"
BLUE10 = "https://au.finance.yahoo.com/news/blue-origin-raises-10b-bezos-205612215.html"
USAS = "https://www.usaspending.gov/"
NSSL3 = "https://www.spaceforce.mil/News/Article-Display/Article/4146459/"
ESF340 = "https://europeanspaceflight.com/arianegroup-to-receive-e340m-per-year-to-operate-ariane-6/"
STARLINER = "https://www.nbcnews.com/business/business-news/boeings-starliner-losses-top-2-billion-spacecraft-program-reports-wors-rcna190673"
P450SRC = "https://www.faa.gov/space/licenses"
