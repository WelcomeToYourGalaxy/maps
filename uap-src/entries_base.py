# -*- coding: utf-8 -*-
"""Every body, programme, company and person on the map. One e(...) per entry.
k key · n name · t kind · c country · city · lat,lng · a first year · z last year (None = still running)
ppl headcount used for sizing and sorting (None = not published) · pt headcount in words · cases · money
d description · role list of: false, block, gain, promo · why {role: reason} · files [[label,url]] · src [[label,url]] · site · pn note on the pin"""
WP = "https://en.wikipedia.org/wiki/"
KINDS = [
 ["gov", "Government offices, open", "Official bodies that take or study reports today."],
 ["old", "Government programmes, closed", "Official programmes that took or studied reports and ended."],
 ["sec", "Hidden programmes, documented", "Programmes kept secret at the time and since confirmed by released files or official reports."],
 ["mil", "Military, intelligence and lawmakers", "Bodies that hold the sensors and files, set secrecy, or write the law."],
 ["vol", "Volunteer and civilian groups", "Groups that take reports, investigate, or keep archives, mostly unpaid."],
 ["sci", "Science and policy groups", "Universities, foundations and professional groups studying the subject or pressing for release."],
 ["biz", "Companies, media and tourism", "Businesses with income from the subject, or named in the dispute over who holds material."],
 ["per", "People", "Individuals with a documented public role. Pins mark a public place tied to that role, never a home."],
]
ROLES = [
 ["false", "Spread false stories", "Named in official findings, admissions or published reporting as a source of false UFO stories or false evidence."],
 ["block", "Limited disclosure", "Kept records back, or named in reporting as working against a disclosure measure."],
 ["gain", "Something to gain", "Income, contracts or donations tied to the subject or to the outcome of the disclosure fight."],
 ["promo", "Largest promoters", "The widest audience for claims about UFOs."],
]
E = []
def e(k, n, t, c, city, lat, lng, a, z, d, ppl=None, pt="", cases="", money="", role=None, files=(), src=(), site="", pn=""):
    E.append(dict(k=k, n=n, t=t, c=c, city=city, lat=lat, lng=lng, a=a, z=z, d=d, ppl=ppl, pt=pt or "No figure found", cases=cases, money=money or "No figure found",
                  why=role or {}, role=list((role or {}).keys()), files=[list(x) for x in files], src=[list(x) for x in src], site=site, pn=pn))
SKY = ["Sky Canada Project report, 2025", "https://science.gc.ca/site/science/en/office-chief-science-advisor/sky-canada-project/management-public-reporting-unidentified-aerial-phenomena-canada"]
W = lambda t, p: [t + ", Wikipedia", WP + p]
HRR = ["Pentagon historical report, volume 1, 2024", "https://media.defense.gov/2024/Mar/08/2003409233/-1/-1/0/AARO_Historical_Record_Report_Vol_1_2024.pdf"]
DEB = ["The Debrief, on opposition to the 2023 act", "https://thedebrief.org/uap-disclosure-act-receives-pushback-from-lawmakers-on-capitol-hill-as-bipartisan-fight-for-transparency-continues/"]
LIB = ["Liberation Times, December 2026", "https://www.liberationtimes.com/home/ufo-disclosure-act-suffers-fourth-consecutive-setback"]
DIS = W("UFO reports and disinformation", "UFO_reports_and_disinformation")
WSJ = ["Semafor, on the Wall Street Journal report of June 2025", "https://www.yahoo.com/news/pentagon-fueled-ufo-rumors-decades-220519863.html"]
NARA = ["US National Archives, Project Blue Book", "https://www.archives.gov/research/military/air-force/ufos"]
RG615 = ["US National Archives, UAP Records Collection", "https://www.archives.gov/research/topics/uaps/rg-615"]
WAR = ["Department of War file releases", "https://www.war.gov/UFO/"]
UKNA = ["UK National Archives, UFO files", "https://www.nationalarchives.gov.uk/help-with-your-research/research-guides/ufos/"]
BRNA = ["Brazil National Archives, OVNI collection", "https://www.gov.br/arquivonacional/pt-br/canais_atendimento/imprensa/noticias/conheca-o-fundo-sobre-ovnis-do-arquivo-nacional"]
CALAC = ["Library and Archives Canada, UFO records", "https://www.canada.ca/en/library-archives/collection/research-help/science-technology/ufos.html"]
VAULT = "https://www.theblackvault.com/documentarchive/"

