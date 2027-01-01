# -*- coding: utf-8 -*-
"""Where each entry's marker sits, and how exactly that is known. build.py calls add().
at  b  on its own building, base or campus
    h  on the building of the body it belonged to, or that holds its files (the note says which)
    v  on a public place tied to a person or event (the note in the entry says which)
    c  only the town is known, so the marker is at the town's centre
    n  only the country is known
Buildings marked OSM come from OpenStreetMap, through the offices files of the executive-map repo.
An address that is somebody's home is never used: such a group is placed at its town."""
import json, math, os
PENT = (38.8710, -77.0559); CAPI = (38.8899, -77.0091); HOLL = (32.8525, -106.1070); MODUK = (51.5039, -0.1249)
ON = "The marker is on "
B = {  # own building. None keeps the position given in the entry
 "aaro": PENT, "dod": PENT, "usaf": PENT, "navy": PENT, "aoimsg": PENT, "yankee": PENT,
 "geipan": None, "ciae": (-34.5856, -58.3710), "ami": None, "jmod": (35.6928, 139.7288), "bluebook": None, "condon": None, "nasa": (38.8829, -77.0164),
 "magnet": None, "nrc": None, "moddesk": MODUK, "spain": None, "denmark": None, "aawsap": None, "mogul": HOLL, "twinkle": HOLL, "area51": None,
 "bennewitz": None, "afosi": None, "cia": (38.9517, -77.1467), "robertson": (38.9517, -77.1467), "dia": None, "fbi": (38.8947, -77.0250), "doe": (38.8867, -77.0254), "norad": None,
 "congress": CAPI, "mexcong": (19.4302, -99.1174), "skycan": (45.4205, -75.7018), "un": None, "nicap": (38.9108, -77.0437), "galileo": None,
 "baass": (36.2116, -115.1650), "lockheed": (39.0246, -77.1290), "gaia": (39.9868, -105.1460), "skinwalker": None, "roswellmus": (33.3936, -104.5231),
 "belaf": None, "romania": (44.4277, 26.0778), "kgb": None, "citefa": None, "pagasa": (14.6442, 121.0442), "atic": None, "plpetition": None, "dhs": None, "stork": (39.9890, -83.0190), "battelle": (39.9890, -83.0190),
 "odni": (38.9324, -77.2052), "nsa": None, "nro": None, "nga": None, "faa": (38.8869, -77.0229), "nara": None, "taskforce": (38.8867, -77.0105), "cadors": (45.4199, -75.7047),
 "japleague": (35.6759, 139.7449), "euparl": (50.8388, 4.3749), "frassem": (48.8618, 2.3179), "sobeps": None, "hessdalen": None, "ifex": None, "kyivobs": None, "uapx": None,
 "nj_uap": None, "vt_uap": None, "ct_uap": None, "ssci": None, "hpsci": CAPI, "sasc": None,
 "mitre": None, "northrop": None, "rtx": None, "aether": (51.4747, -0.2057), "unarius": (32.7940, -116.9621), "giantrock": None, "sedena": None, "iino": None,
}
H = {  # the body it belonged to
 "sefaa": ((-33.4333, -70.6167), "the civil aviation directorate in Providencia, which SEFAA belongs to. The position is good to about 2 km."),
 "cridovni": ((-34.8909, -56.1606), "the Ministry of National Defence, which the air force belongs to."),
 "difaa": ((-12.0653, -77.0406), "the Ministry of Defence, which the air force belongs to."),
 "comae": ((-15.7952, -47.8722), "the headquarters of the Brazilian Air Force."),
 "raaf": ((-35.2977, 149.1510), "Russell Offices, the headquarters of the Australian armed forces."),
 "nzdf": ((-41.2781, 174.7750), "the Ministry of Defence."),
 "konablue": ((38.8540, -77.0000), "the Department of Homeland Security, where the programme was proposed."),
 "condign": (MODUK, "the Ministry of Defence, which ran the study."), "fswp": (MODUK, "the Ministry of Defence, which set up the group."),
 "fin33": ((60.1637, 24.9496), "the headquarters of the Finnish Defence Forces."),
 "finarmy": ((60.1637, 24.9496), "the headquarters of the Finnish Defence Forces. The files are in the National Archives."),
 "norfiles": ((59.9059, 10.7429), "the Ministry of Defence."), "swissaf": ((46.9465, 7.4459), "the defence ministry."),
 "portaf": ((38.7043, -9.2067), "the Ministry of National Defence."), "ceifo": ((-0.2310, -78.5122), "the Ministry of Defence, which the commission belonged to."),
 "indarmy": ((28.6130, 77.2069), "the Ministry of Defence."), "cometa": ((48.8525, 2.3035), "the École militaire, home of the defence institute where its members had studied."),
 "hungary": ((47.5042, 19.0278), "the Museum of Military History."), "lapan": (None, "the air force base at Halim."), "kuwait78": (None, "the Institute for Scientific Research."),
 "cubacad": (None, "the Capitol, then the seat of the Academy of Sciences."),
}
V = {k: CAPI for k in "p_rogers p_turner p_elizondo p_grusch p_graves p_schumer p_rounds p_reid p_luna p_burchett p_burlison".split()}
V.update({"p_hamada": (35.6759, 139.7449), "p_doty": (35.0402, -106.5490), "p_loeb": None, "p_nolan": None, "p_vallee": None, "p_rock": None, "p_lazar": None, "sol": None, "ukdg": None, "kaokala": None, "uapafrique": None, "uforia": None})
V.update({k: None for k in "p_hynek p_keyhoe p_ruppelt p_mcdonald p_menzel p_pope p_kean p_hellyer p_benitez p_gillibrand p_kirkpatrick p_adamski p_hill p_corso p_michel p_maccabee p_hall p_jacobs p_hastings p_sheehan p_balducci".split()})
AREA = {"mufon": ((39.1033, -84.4186), "Its office is near Lunken Airport, where the marker is. The street address was not found."),
        "nufohrc": ((35.2334, -106.6645), "It is at Martin Luther King Jr. Elementary School in Rio Rancho. The marker is at the centre of the town."),
        "nuforc": (None, "It works from a bunker at a former missile site about 50 miles west of Spokane. The marker is at the centre of Davenport."),
        "tufos": (None, "The society meets at a telescope shop in Taipei. The marker is at the centre of the city."),
        "istmus": (None, "The museum was in Beyoğlu and has closed. The marker is at the centre of the district."),
        "iufoc": (None, "It is an event and has no office. The marker is at the centre of the city."), "citd": (None, "It is an event and has no office. The marker is at the centre of the town."),
        "nvhwy": (None, "The marker is at Rachel, the only settlement on the road."), "sanclem": (None, "The marker is at the centre of the town. The trail runs into the mountains east of it."),
        "emilcin": (None, "The marker is at the centre of the village."), "ummo": (None, "The marker is at the centre of Madrid, where the first letters appeared."),
        "ashtar": (None, "The marker is at Landers, beside Giant Rock."), "storm51": (None, "The marker is at Rachel, where the music festival was held."),
        "capilla": (None, "It is a yearly event. The marker is at the centre of the town."), "roswellfest": (None, "It is a yearly event. The marker is at the centre of the town."), "exeter": (None, "It is a yearly event. The marker is at the centre of the town."),
        "p1947": (None, "No public office was found, so the marker is at the town."), "figu": (None, "The marker is at the village."),
        "fate": (None, "The marker is at the centre of Chicago, where it was founded."),
        "igap": (None, "The marker is at the village near which Adamski lived and worked."), "cuco": (None, "The marker is at Santander, where the foundation that took it over was based."),
        "ufoil": (None, "The marker is at the town of the post box it used in 1990."), "onapos": (None, "No public office was found, so the marker is at the centre of the city."),
        "heaven": (None, "The marker is at the centre of the town.")}
def add(E, centres):
    """centres: data/centres.json, entry key to the centre of its town, from GeoNames (made by centres())"""
    for q in E:
        k = q["k"]; pos = None
        if k in B: q["at"], pos = "b", B[k]; q["pn"] = ""
        elif k in H: q["at"], pos = "h", H[k][0]; q["pn"] = ON + H[k][1]
        elif k in V: q["at"], pos = "v", V[k]
        elif k in AREA: q["at"] = "c"; pos = AREA[k][0] or centres.get(k); q["pn"] = AREA[k][1]
        elif k in centres:
            q["at"], pos = "c", centres[k]
            if q["t"] != "per": q["pn"] = ("No public office was found" if q["t"] in ("vol", "sci", "biz") else "Its building was not found") + ", so the marker is at the centre of the city."
        else: q["at"] = "n"; assert q["pn"], k
        if q["at"] == "v": assert q["pn"] or q["t"] == "vol", k
        q["pn"] = q["pn"].replace("The pin marks", "The marker is at").replace("the pin marks", "the marker is at").replace("The pin is", "The marker is").replace("the pin is", "the marker is")
        if pos: q["lat"], q["lng"] = pos
def centres(E, cities):
    """town centres from a GeoNames cities500 file, for every entry not placed above"""
    C = json.load(open(cities)); C = list(C.values()) if isinstance(C, dict) else C; out = {}; miss = []
    for q in E:
        if q["k"] in B or q["k"] in H or q["k"] in V or q["city"] == q["c"] and q["city"] != "Hong Kong": continue
        name = q["city"].split(",")[0].lower(); best = None
        for c in C:
            d = math.hypot(float(c["latitude"]) - q["lat"], (float(c["longitude"]) - q["lng"]) * math.cos(math.radians(q["lat"]))) * 111
            if d < 30 and (c["name"].lower() == name or name in [str(a).lower() for a in c.get("alternatenames", [])]) and (best is None or c["population"] > best[0]): best = (c["population"], round(float(c["latitude"]), 4), round(float(c["longitude"]), 4))
        if best: out[q["k"]] = best[1:]
        else: miss.append((q["k"], q["city"], q["c"]))
    return out, miss
if __name__ == "__main__":
    import sys, entries
    o, m = centres(entries.E, sys.argv[1]); json.dump(o, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data/centres.json"), "w"), separators=(",", ":")); print(len(o), "towns; not found:", m)
