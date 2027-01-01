# -*- coding: utf-8 -*-
"""What each body falls under, nearest first and ending just below its country. "@key|Name" points to another entry on the map.
A body that is not listed here has no parent that was found, and is called independent."""
W = "@dod|Department of War"; AF = "@usaf|United States Air Force"; CONTRACT = "under contract to the "
P = {
 # open offices
 "aaro": ["Office of the Secretary of War", W], "geipan": ["CNES, the national space agency", "Research, economy and armed forces ministries"], "sefaa": ["Civil aviation directorate (DGAC)", "Chilean Air Force", "Ministry of National Defence"],
 "cridovni": ["Uruguayan Air Force", "Ministry of National Defence"], "ciae": ["Argentine Air Force", "Ministry of Defence"], "difaa": ["Directorate of aerospace interests (DINAE)", "Peruvian Air Force", "Ministry of Defence"], "ami": ["Air Staff", "Italian Air Force", "Ministry of Defence"],
 "pla": ["People's Liberation Army", "Central Military Commission"], "jmod": ["Ministry of Defense"], "comae": ["Aerospace operations command", "Brazilian Air Force", "Ministry of Defence"],
 # closed programmes
 "sweden46": ["Defence Staff", "Swedish Armed Forces"], "bluebook": ["Air technical intelligence, Wright-Patterson", AF, W], "condon": ["University of Colorado", CONTRACT + "Air Force"], "uaptf": ["Office of Naval Intelligence", "@navy|United States Navy", W],
 "nasa": ["Science Mission Directorate", "NASA"], "magnet": ["Department of Transport"], "nrc": ["National Research Council of Canada"], "moddesk": ["Ministry of Defence"], "raaf": ["Royal Australian Air Force", "Department of Defence"],
 "nzdf": ["New Zealand Defence Force"], "spain": ["Spanish Air Force", "Ministry of Defence"], "denmark": ["Royal Danish Air Force", "Ministry of Defence"], "ireland": ["Irish Defence Forces", "Department of Defence"], "sioani": ["Brazilian Air Force"],
 "fin33": ["General Staff", "Finnish Defence Forces"], "swe34": ["Upper Norrland military command", "Swedish Armed Forces"], "finarmy": ["Finnish Defence Forces"], "foa": ["Ministry of Defence"], "norfiles": ["Armed forces, foreign ministry and police security service"],
 "belaf": ["Belgian Air Force", "Ministry of Defence"], "swissaf": ["Swiss Air Force", "Federal defence department"], "portaf": ["Portuguese Air Force", "Ministry of National Defence"], "greece46": ["Hellenic Army"], "greeceaf": ["Hellenic Air Force", "Ministry of National Defence"],
 "romania": ["Ministry of National Defence"], "dosaaf": ["DOSAAF, the volunteer defence society", "Soviet Union"], "anomcom": ["Union of scientific and technical societies", "Soviet Union"], "kgb": ["KGB", "Soviet Union"], "kazakh": ["Kazakh Academy of Sciences"],
 "kuwait78": ["Kuwait Institute for Scientific Research"], "hungary": ["Hungarian Defence Forces"], "cubacad": ["Academy of Sciences of Cuba"], "mufonmaroc": ["@mufon|Mutual UFO Network"],
 "ceifo": ["Ministry of National Defence"], "sedena": ["Mexican Air Force", "Ministry of National Defence (SEDENA)"], "citefa": ["Ministry of Defence"], "lapan": ["Indonesian Air Force and the space agency LAPAN"], "pagasa": ["PAGASA, the weather service", "Department of Science and Technology"],
 "twinkle": [AF, W], "stork": ["@battelle|Battelle", CONTRACT + "Air Force"], "aoimsg": ["Under secretary for intelligence and security", W],
 "iran76": ["Imperial Iranian Air Force"], "atic": [AF, W], "uaforces": ["Ministry of Defence"], "plpetition": ["Petitions committee of the Sejm"], "dhs": ["Executive branch"], "xppac": ["@prg|Paradigm Research Group"], "acern": ["Independent group"], "oufoil": ["@ufoil|UFO Investigators League"],
 # hidden programmes
 "aawsap": ["@dia|Defense Intelligence Agency", W], "konablue": ["Proposed to the Department of Homeland Security"], "yankee": [AF, W], "mogul": ["Army Air Forces, then Air Force", W], "moondust": [AF, W], "area51": ["@cia|Central Intelligence Agency", "with the Air Force"],
 "robertson": ["Office of Scientific Intelligence", "@cia|Central Intelligence Agency"], "bennewitz": ["@afosi|Air Force Office of Special Investigations", AF, W], "inst22": ["Academy of Sciences and Ministry of Defence", "Soviet Union"],
 "condign": ["Defence Intelligence Staff", "Ministry of Defence"], "fswp": ["Ministry of Defence"], "prato": ["First Regional Air Command", "Brazilian Air Force"],
 # military, intelligence, lawmakers
 "dod": ["Executive branch"], "usaf": [W], "afosi": [AF, W], "cia": ["@odni|Director of National Intelligence", "Executive branch"], "dia": [W], "fbi": ["Department of Justice"], "doe": ["Executive branch"], "norad": ["Joint command of the United States and Canada"],
 "congress": ["Legislative branch"], "mexcong": ["Legislative branch"], "skycan": ["Office of the Chief Science Advisor"], "un": ["International body"], "odni": ["Executive branch"], "nsa": [W], "nro": [W], "nga": [W], "navy": [W], "faa": ["Department of Transportation"],
 "nara": ["National Archives and Records Administration"], "taskforce": ["House Oversight Committee", "House of Representatives", "@congress|Congress"], "cadors": ["Transport Canada"], "japleague": ["National Diet"], "euparl": ["European Union"], "frassem": ["Parliament"], "indarmy": ["Ministry of Defence"],
 # states, towns and committees
 "nj_uap": ["Secretary of Higher Education", "State of New Jersey"], "vt_uap": ["House of Representatives", "State of Vermont"], "ct_uap": ["General Assembly", "State of Connecticut"], "nvhwy": ["Department of Transportation", "State of Nevada"],
 "stpaul": ["Town of St. Paul", "Province of Alberta"], "ares": ["Town of Arès"], "chateau": ["Town of Châteauneuf-du-Pape"], "varginha": ["City of Varginha", "State of Minas Gerais"], "hakui": ["City of Hakui", "Ishikawa Prefecture"],
 "lajas": ["Municipality of Lajas", "Puerto Rico"], "denver": ["City of Denver", "State of Colorado"], "capilla": ["Town of Capilla del Monte", "Province of Córdoba"], "sanclem": ["National tourism service (Sernatur)"], "exeter": ["Exeter Kiwanis club"], "emilcin": ["@nautilus|Fundacja Nautilus"],
 "ssci": ["Senate", "@congress|Congress"], "hpsci": ["House of Representatives", "@congress|Congress"], "sasc": ["Senate", "@congress|Congress"], "rusnavy": ["Soviet Navy", "Soviet Union"],
 # universities, societies and hosts
 "galileo": ["Harvard University"], "hessdalen": ["Volunteers, with Østfold University College"], "ifex": ["University of Würzburg"], "sigma2": ["3AF, the French aerospace society"], "kyivobs": ["National Academy of Sciences of Ukraine"], "uapx": ["University at Albany", "State University of New York"],
 "aiaa": ["American Institute of Aeronautics and Astronautics"], "rgs": ["Russian Geographical Society"], "iceu": ["Indian Astrobiology Research Foundation"], "iino": ["City of Fukushima"], "csi": ["Center for Inquiry"], "nids": ["Private institute of Robert Bigelow"],
 # companies
 "baass": ["Bigelow Aerospace", CONTRACT + "Defense Intelligence Agency"], "history": ["A+E Global Media", "Hearst"], "c2c": ["Premiere Networks", "iHeartMedia"], "newsnation": ["Nexstar Media Group"], "ufod": ["Tuttle Capital Management"], "mcmen": ["McMenamins"],
 "istmus": ["@sirius|Sirius UFO Space Sciences Research Center"], "revufo": ["@cbpdv|Brazilian Center for Flying Saucer Research"],
}
ALONE = {"vol": "Independent group", "sci": "Independent group", "biz": "Independent company or organisation"}
def add(E):
    K = {q["k"] for q in E}; assert set(P) <= K, set(P) - K
    for q in E:
        if q["t"] == "per": continue
        up = P.get(q["k"]) or [ALONE[q["t"]]]; q["up"] = []
        for s in up:
            if s[0] == "@": k, s = s[1:].split("|"); assert k in K, k; q["up"].append([s, k])
            else: q["up"].append([s])
