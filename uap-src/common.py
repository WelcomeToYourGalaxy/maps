# -*- coding: utf-8 -*-
# Nothing to See Here: shared helpers, places and source links. Every figure in the story is tied to a link here.
# %(...)s values are counted from the data by build.py.
WORLD = [15, 18]; USA = [-97, 39]; WASH = [-77.0365, 38.8977]; PENTAGON = [-77.0563, 38.8719]; DAYTON = [-84.0537, 39.8137]
LASVEGAS = [-115.1398, 36.1699]; AREA51 = [-115.8111, 37.2350]; ROSWELL = [-104.5230, 33.3943]; DAVENPORT = [-118.1497, 47.6541]; SKINWALKER = [-109.8885, 40.2585]
TOULOUSE = [1.4442, 43.6047]; LONDON = [-0.1276, 51.5072]; OTTAWA = [-75.6972, 45.4215]; MEXICO = [-99.1332, 19.4326]; LIMA = [-77.0428, -12.0464]
SANTIAGO = [-70.6693, -33.4489]; MONTEVIDEO = [-56.1645, -34.9011]; BUENOSAIRES = [-58.3816, -34.6037]; BRASILIA = [-47.8825, -15.7942]
TOKYO = [139.6917, 35.6895]; BEIJING = [116.4074, 39.9042]; MOSCOW = [37.6173, 55.7558]; CANBERRA = [149.13, -35.2809]; STOCKHOLM = [18.0686, 59.3293]
NEWYORK = [-73.968, 40.7489]; ATLANTIC = [-40, 38]; NAMERICA = [-100, 48]; LATAM = [-66, -22]; EUROPE = [8, 50]

FLOWS = []
def flow(**k): FLOWS.append(k)
def st(y, p, ll, z, cap, t, src, add=None, arcs=None, pins=None, pl=None, ex=None, reg=False, w=0, data=None, note=None, pts=0, dg=None, top=0):
    return dict(y=y, p=p, ll=ll, z=z, cap=cap, t=t, src=src, add=add or {}, arcs=arcs or [], pins=pins or [], pl=pl or [], ex=ex or [], reg=reg, w=w, data=data, note=note, pts=pts, dg=dg or [], top=top)
D = lambda k: {"k": k, "only": None}
NAMED = ["Named in this slide"]

# ---------------------------------------------------------------- sources
WP = "https://en.wikipedia.org/wiki/"
SKY = "https://ised-isde.canada.ca/site/science/en/office-chief-science-advisor/sky-canada-project/management-public-reporting-unidentified-aerial-phenomena-canada"
CTV_SKY = "https://www.ctvnews.ca/canada/article/canadas-top-scientist-releases-new-ufo-report-heres-what-you-need-to-know/"
NUFORC_GH = "https://github.com/planetsig/ufo-reports"; WP_NUFORC = WP + "National_UFO_Reporting_Center"; WP_MUFON = WP + "Mutual_UFO_Network"
WP_IDENT = WP + "Identification_studies_of_UFOs"; WP_UFO = WP + "Unidentified_flying_object"; WP_BB = WP + "Project_Blue_Book"; WP_ROB = WP + "Robertson_Panel"
WP_I22 = WP + "Institute_22"; WP_GEIPAN = WP + "GEIPAN"; CNES = "https://cnes.fr/en/projects/geipan"; WP_CONDIGN = WP + "Project_Condign"
UK_BLOG = "https://blog.nationalarchives.gov.uk/guest-blog-ufo-desk-closed/"; UK_SKY = "https://uk.news.yahoo.com/ufo-desk-why-mod-shut-real-life-x-022221740.html"
UK_PR = "https://cdn.nationalarchives.gov.uk/documents/final-tranche-of-UFO-files-released.pdf"
PHYS_PERU = "https://phys.org/news/2013-10-peru-air-ufo-probe-team.html"; CIAE = "https://desafiospublicos.argentina.gob.ar/sites/default/files/2018/11/informe_ciae_2022.pdf"
WP_AARO = WP + "All-domain_Anomaly_Resolution_Office"; WP_AATIP = WP + "Advanced_Aerospace_Threat_Identification_Program"
BV25 = "https://www.theblackvault.com/documentarchive/aaro-releases-fy2025-uap-report-months-after-statutory-deadline-citing-319-new-cases-and-expanded-satellite-analysis/"
MERI25 = "https://www.meritalk.com/?p=208531"; DEB25 = "https://thedebrief.org/the-intelligence-brief/aaros-latest-uap-report-finds-no-evidence-of-exotic-technology-but-mysteries-remain"; AARO25 = "https://documents2.theblackvault.com/documents/osd/AARO_FY2025_Consolidated_Annual_Report_on_UAP.pdf"
WAR24 = "https://war.gov/News/Releases/Release/Article/3964824/department-of-defense-releases-the-annual-report-on-unidentified-anomalous-phen/"
DSCOOP = "https://defensescoop.com/?p=82765"; YAHOO_BUDGET = "https://news.yahoo.com/congress-requests-more-funds-pentagon-212240739.html"
ROLLCALL = "https://rollcall.com/2023/04/19/gillibrand-looks-to-bolster-ufo-office-budget"; MILTIMES = "https://www.militarytimes.com/news/your-military/2023/03/31/congress-requests-more-funds-for-pentagon-ufo-office-in-budget-request/"
WP_2023 = WP + "2023_high-altitude_object_events"; WP_DRONES = WP + "2024_United_States_drone_sightings"; WP_USO = WP + "Unidentified_submerged_object"
WP_GAIRY = WP + "Eric_Gairy"; WP_NASA = WP + "NASA%27s_UAP_independent_study_team"
WP_VIDEOS = WP + "Pentagon_UFO_videos"; WP_UAPDA = WP + "Unidentified_Anomalous_Phenomena_Disclosure_Act"
GUARD_UAPDA = "https://www.aol.com/news/us-congress-passes-stripped-down-175913972.html"; DEB_UAPDA = "https://thedebrief.org/the-intelligence-brief/the-battle-for-uap-disclosure-in-washington"
HILL_UAPDA = "https://www.aol.com/news/house-lawmakers-demand-transparency-leaders-142146035.html"
PURSUE = "https://meritalk.com/articles/pentagon-begins-release-of-uap-files/"; AP_PURSUE = "https://opb.org/article/2026/05/08/pentagon-ufo-files"
AA_P9 = "https://aa.com.tr/en/world/pentagon-releases-fresh-batch-of-ufo-files/4155925"; ES_P9 = "https://earthsky.org/human-world/pentagon-uap-files-part-9-washington-dc-1952/"
IBT_P9 = "https://www.ibtimes.co.uk/pentagon-ufo-files-reveal-1650-mph-radar-estimate-navy-contact-nevada-vault-plans-1840942"
IBT_DIA = "https://www.ibtimes.co.uk/us-congress-demands-six-withheld-ufo-files-dia-black-triangles-1835978"
POLITICO = "https://news.yahoo.com/u-wants-witnesses-report-ufos-090000944.html"
WSJ_SEM = "https://www.yahoo.com/news/pentagon-fueled-ufo-rumors-decades-220519863.html"; WSJ_FUT = "https://futurism.com/air-force-flying-saucer-area-51"
WSJ_FOX = "https://www.fox4news.com/news/ufo-disinfo-cold-war-stealth-coverup"; WSJ_HILL = "https://www.yahoo.com/news/opinion-did-pentagon-spread-false-123000702.html"
WP_ROSWELL = WP + "Roswell_incident"; WP_U2 = WP + "Lockheed_U-2"; WP_BENN = WP + "Paul_Bennewitz"
WP_MAUSSAN = WP + "Nazca_mummies"; WP_ELIZ = WP + "Luis_Elizondo"; WP_TTS = WP + "To_the_Stars_(company)"; WP_SKIN = WP + "Skinwalker_Ranch"
WP_GRUSCH = WP + "David_Grusch_UFO_whistleblower_claims"
NBC_ASA = "https://www.nbcnews.com/politics/national-security/us-government-expands-ufo-investigations-new-group-forms-pilots-spot-rcna87127"
AIAA = "https://aiaa.org/wp-content/uploads/2025/08/AIAA-UAPIOC-Opinion-Paper-UAP-Occupational-Safety-Reporting_ForPublication_kb.pdf"
