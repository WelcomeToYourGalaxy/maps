"""Packs the castles and forts that have no date in their record into forts_undated.json, each with a span of years set by its TYPE.
Run: python3 build_forts.py path/to/forts.geojson   (the file the Wars map reads: culprits-tiles-more/military/kinds/forts.geojson)

A record with no date cannot be placed on the timeline by its own facts. Instead each is shown for the years when works of its kind
were generally being built and used. The spans below were written from general knowledge and have NOT been checked against sources;
they are rough by design (a "castle" is shown 900 to 1650 whether it was built in 950 or 1400).
The first rule whose pattern matches the record's kind is used. Kinds that name no period (fort, fortress, walls, gates, towers)
take the start year of their region instead, because a town wall in Iraq and one in Germany are thousands of years apart."""
import json, re, sys, io, os
here = os.path.dirname(os.path.abspath(__file__))
RULES = [  # pattern, first year, last year, what the span is
 (r"nuragh", -1800, -238, "Nuraghi, the stone towers of Bronze Age Sardinia, were built from about 1800 BCE; Rome took the island in 238 BCE"),
 (r"milecastle|hadrian", 122, 410, "Hadrian's Wall was built from 122 CE and held until Rome left Britain about 410"),
 (r"castrum|castellum|burgus|vigilarium", -300, 476, "Roman forts and watch posts, from the Republic's expansion to the end of the western empire"),
 (r"oppidum", -200, 50, "Oppida, the fortified towns of Iron Age Europe, in the two centuries before Rome conquered them"),
 (r"\bdava\b", -500, 106, "Dacian hill settlements, up to Rome's conquest of Dacia in 106 CE"),
 (r"castelliere", -1500, -200, "The castellieri of the north-east Adriatic, Bronze and Iron Age"),
 (r"\bcastro\b", -900, 100, "The castros of north-west Iberia, late Bronze Age to the Roman conquest"),
 (r"crannog", -800, 1600, "Crannogs, lake dwellings of Scotland and Ireland, built and reused from the Iron Age to about 1600"),
 (r"\bdun\b", -700, 500, "Duns, the small stone forts of Iron Age and early medieval Scotland and Ireland"),
 (r"acropolis", -1300, -146, "Greek citadels, from the Mycenaean palaces to the Roman conquest of Greece"),
 (r"german promontory fort", 900, 1650, "Spur castles of the German lands, built in the Middle Ages"),
 (r"hillfort|contour fort|promontory fort|hillslope fort|level terrain fort|multiple enclosure|circular rampart", -1200, 100, "Hillforts of Bronze and Iron Age Europe, most abandoned by the Roman period"),
 (r"\bgord\b", 700, 1250, "Gords, the timber-and-earth strongholds of the early Slavs"),
 (r"motte|ringwork", 950, 1250, "Earth-and-timber castles of the tenth to thirteenth centuries"),
 (r"japan", 1300, 1871, "Japanese castles, from the wars of the fourteenth century to the abolition of the domains in 1871"),
 (r"gusuku", 1100, 1879, "Gusuku, the stone castles of the Ryukyu Islands, until Japan annexed the kingdom in 1879"),
 (r"\bpā\b", 1500, 1870, "Māori pā, fortified villages, from about 1500 to the end of the New Zealand Wars"),
 (r"diaolou", 1600, 1940, "Diaolou, the fortified tower houses of southern China, most built by the 1930s"),
 (r"ksar|kasbah", 1000, 1900, "Fortified villages and citadels of the Maghreb"),
 (r"czechoslovak", 1936, 1945, "Czechoslovakia's border bunkers, built 1936 to 1938 and out of use after the Second World War"),
 (r"royal observer", 1955, 1991, "British Cold War monitoring posts, 1955 to 1991"),
 (r"pillbox|bunker|air-raid|anti-aircraft|civil defense|infantry casemate|trench|defense line", 1914, 1991, "Concrete defences of the two world wars and the Cold War"),
 (r"casemate", 1850, 1945, "Armoured gun rooms of the age of rifled artillery"),
 (r"martello", 1796, 1870, "Martello towers, small coastal forts built across the British Empire from 1796"),
 (r"sconce|bastion|redoubt|battery|sea fort|blockhouse|coastal tower|powder tower|defence work|outpost", 1500, 1918, "Works of the age of cannon, from the first bastions to the First World War"),
 (r"tower house|peel tower|bastle|fortified house|fortified manor|fortified tower|castle farm", 1200, 1650, "Fortified houses and towers of the later Middle Ages"),
 (r"church|monastery", 1200, 1700, "Churches and monasteries walled for defence, mostly in the later Middle Ages"),
 (r"kremlin", 1100, 1700, "The walled centres of Russian towns"),
 (r"landwehr", 1300, 1600, "Border ditches and banks of late medieval German territories"),
 (r"castle|rocca|keep|bergfried|zwinger|burgstall|\bborg\b", 900, 1650, "Castles: private fortresses of lords and kings, built from about 900 and made obsolete by cannon by about 1650"),
]
# kinds that name no period: start year by region, end year by kind
WALLS = r"wall|gate|rampart|moat|enceinte|watchtower|tower|fortified town|fortified settlement|city fortification|citadel|fortified palace"
NEAR_EAST = "Iraq Syria Turkey Iran Egypt Israel Palestine Lebanon Jordan Armenia Georgia Azerbaijan Cyprus Saudi Arabia Yemen Oman United Arab Emirates Kuwait Bahrain Qatar Sudan".split(" ")
NEAR_EAST = set(["Iraq","Syria","Turkey","Iran","Egypt","Israel","Palestine","State of Palestine","Lebanon","Jordan","Armenia","Georgia","Azerbaijan","Cyprus","Saudi Arabia","Yemen","Oman","United Arab Emirates","Kuwait","Bahrain","Qatar","Sudan","Afghanistan","Turkmenistan","Uzbekistan","Tajikistan"])
ASIA = set(["China","People's Republic of China","India","Pakistan","Bangladesh","Sri Lanka","Nepal","South Korea","North Korea","Vietnam","Thailand","Myanmar","Cambodia","Laos","Taiwan","Mongolia","Kazakhstan","Kyrgyzstan","Indonesia","Malaysia","Philippines","Bhutan"])
MED = set(["Greece","Italy","Spain","Portugal","Malta","Tunisia","Libya","Algeria","Morocco","Albania","North Macedonia","Bulgaria","Croatia","Montenegro","France","Ethiopia","Eritrea"])
EUROPE = set(["Germany","United Kingdom","Austria","Switzerland","Belgium","Netherlands","Kingdom of the Netherlands","Luxembourg","Czech Republic","Czechia","Slovakia","Poland","Hungary","Romania","Serbia","Slovenia","Bosnia and Herzegovina","Denmark","Sweden","Norway","Finland","Estonia","Latvia","Lithuania","Ukraine","Belarus","Russia","Ireland","Moldova","Liechtenstein","Kosovo","Iceland"])
def region_start(country):
    c = (country or "").split(",")[0].strip()
    if c in NEAR_EAST: return -3000, "the Near East, where walled towns go back to about 3000 BCE"
    if c in ASIA: return -1500, "South and East Asia, where walled towns go back to about 1500 BCE"
    if c in MED: return -700, "the Mediterranean, where walled towns spread from about 700 BCE"
    if c in EUROPE: return 200, "northern and central Europe, where stone defences begin with Rome's frontier"
    return 1500, "a region where most recorded works of this kind date from after 1500"
def span(kind, country):
    k = (kind or "").lower()
    for pat, a, b, why in RULES:
        if re.search(pat, k): return a, b, why
    a, where = region_start(country)
    if re.search(WALLS, k): return a, 1850, "Town walls, gates and towers; this one is in " + where + ". Most towns pulled their walls down by about 1850"
    return a, 1918, "A fort or fortification with no type more exact than that; it is in " + where + ". Shown until the First World War"
if __name__ == "__main__":
    g = json.load(io.open(sys.argv[1], encoding="utf8"))
    kinds, countries, spans, rows = {}, {}, {}, []
    ix = lambda d, v: d.setdefault(v, len(d))
    for f in g["features"]:
        p, gm = f["properties"], f["geometry"]
        if not gm or gm["type"] != "Point" or p.get("opened") or p.get("closed"): continue
        a, b, why = span(p.get("kind"), p.get("country"))
        q = (p.get("wikidata") or "").rsplit("/", 1)[-1]
        rows.append("%.4f\t%.4f\t%d\t%d\t%d\t%s\t%s" % (gm["coordinates"][0], gm["coordinates"][1], ix(spans, (a, b, why)), ix(kinds, p.get("kind") or ""), ix(countries, p.get("country") or ""), q, (p.get("name") or "").replace("\t", " ").replace("\n", " ")))
    out = {"spans": [list(k) for k in spans], "kinds": list(kinds), "countries": list(countries), "rows": "\n".join(rows)}
    io.open(os.path.join(here, "forts_undated.json"), "w", encoding="utf8").write(json.dumps(out, ensure_ascii=False, separators=(",", ":")))
    print(len(rows), "records,", len(spans), "spans")
    from collections import Counter
    c = Counter(); 
    for r in rows: c[int(r.split("\t")[2])] += 1
    for k, i in spans.items(): print(c[i], k[0], k[1], k[2][:70])
