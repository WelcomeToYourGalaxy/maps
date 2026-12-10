#!/usr/bin/env python3
"""Step 1 of 2. Turn the raw source tables into one small reference file.

Run this only when a source table is added or replaced:

    python3 make_reference.py /path/to/raw_sources

It writes reference.json next to this script. Step 2 (apply_nutrition.py) reads
only reference.json, so the page can be refreshed without the raw tables.

Raw folder layout (see README.md for the download addresses):
    duke/FARMACY_NEW.csv, duke/FNFTAX.csv           Dr. Duke's databases
    usda/srleg/FOOD_DES.txt, NUT_DATA.txt           USDA SR Legacy (ASCII)
    other/biofoodcomp4.xlsx                         FAO/INFOODS BioFoodComp 4.0
    other/wafct2019.xlsx                            FAO/INFOODS West African table 2019

Every figure is per 100 g of the food as analysed, fresh weight.
Nothing is estimated: a nutrient with no figure on record is left out.
"""
import csv, json, os, re, sys, collections, statistics

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = sys.argv[1] if len(sys.argv) > 1 else "raw"

# code: (label, unit)
NUTRIENTS = [
    ("kcal", "Energy", "kcal"), ("water", "Water", "g"), ("prot", "Protein", "g"), ("fat", "Fat", "g"),
    ("carb", "Carbohydrate", "g"), ("fiber", "Fibre", "g"), ("sugar", "Sugars", "g"),
    ("ca", "Calcium", "mg"), ("fe", "Iron", "mg"), ("mg", "Magnesium", "mg"), ("p", "Phosphorus", "mg"),
    ("k", "Potassium", "mg"), ("na", "Sodium", "mg"), ("zn", "Zinc", "mg"), ("cu", "Copper", "mg"),
    ("mn", "Manganese", "mg"), ("se", "Selenium", "µg"),
    ("vita", "Vitamin A", "µg"), ("ret", "Retinol (ready-made vitamin A)", "µg"),
    ("vitc", "Vitamin C", "mg"), ("vitd", "Vitamin D", "µg"), ("vite", "Vitamin E", "mg"), ("vitk", "Vitamin K", "µg"),
    ("b1", "Thiamin (B1)", "mg"), ("b2", "Riboflavin (B2)", "mg"), ("b3", "Niacin (B3)", "mg"),
    ("b5", "Pantothenic acid (B5)", "mg"), ("b6", "Vitamin B6", "mg"), ("fol", "Folate", "µg"),
    ("b12", "Vitamin B12", "µg"), ("chol", "Choline", "mg"),
    ("la", "Linoleic acid (omega-6)", "g"), ("ala", "Alpha-linolenic acid (omega-3)", "g"),
    ("his", "Histidine", "mg"), ("ile", "Isoleucine", "mg"), ("leu", "Leucine", "mg"), ("lys", "Lysine", "mg"),
    ("saa", "Methionine + cystine", "mg"), ("aaa", "Phenylalanine + tyrosine", "mg"),
    ("thr", "Threonine", "mg"), ("trp", "Tryptophan", "mg"), ("val", "Valine", "mg"),
    ("iod", "Iodine", "µg"), ("biot", "Biotin", "µg"), ("cr", "Chromium", "µg"), ("mo", "Molybdenum", "µg"),
    ("cl", "Chloride", "mg"),
]
CODES = [n[0] for n in NUTRIENTS]


def num(x):
    if x is None:
        return None
    if isinstance(x, (int, float)):
        return float(x)
    s = str(x).strip().replace(",", "")
    s = s.strip("[]()")
    s = re.split(r"\s*±", s)[0].strip()
    if not s or s.lower() in ("tr", "nd", "na", "-", "trace"):
        return None
    try:
        return float(s)
    except ValueError:
        return None


def binomial(name):
    """'Prunus persica var. nucipersica (L.) X' -> 'Prunus persica'. Genus-only names give ''."""
    name = re.sub(r"\(.*?\)", " ", name or "").replace("×", "x ").replace(" X ", " x ").strip()
    m = re.match(r"^([A-Z][a-z-]+)\s+(x\s+)?([a-z][a-z-]+)", name)
    if not m or m.group(3) in ("sp", "spp", "species", "var", "subsp", "x"):
        return ""
    return m.group(1) + " " + m.group(3)


def sig(v):
    return float(f"{v:.4g}")


# ---------------------------------------------------------------- USDA SR Legacy
USDA_NUTR = {"208": "kcal", "255": "water", "203": "prot", "204": "fat", "205": "carb", "291": "fiber", "269": "sugar",
             "301": "ca", "303": "fe", "304": "mg", "305": "p", "306": "k", "307": "na", "309": "zn", "312": "cu",
             "315": "mn", "317": "se", "320": "vita", "319": "ret", "401": "vitc", "328": "vitd", "323": "vite",
             "430": "vitk", "404": "b1", "405": "b2", "406": "b3", "410": "b5", "415": "b6", "435": "fol",
             "418": "b12", "421": "chol", "512": "his", "503": "ile", "504": "leu", "505": "lys", "502": "thr",
             "501": "trp", "510": "val"}
USDA_G_TO_MG = {"his", "ile", "leu", "lys", "thr", "trp", "val"}
NOT_RAW = re.compile(r"\b(cooked|canned|frozen|dried|dehydrated|sweetened|syrup|juice|nectar|pickled|boiled|sauce|paste|"
                     r"puree|powder|with salt|stewed|baked|fried|roasted|candied|concentrate|bottled|drained|microwaved|"
                     r"steamed|grilled|stir-fried|sulfured|heated|braised|simmered|broiled|smoked|cured|salted)\b", re.I)
VEG_FRUIT = re.compile(r"\b(tomato|tomatoes|tomatillos?|peppers?|squash|pumpkin|cucumber|eggplant|okra|gourd|melon|"
                       r"chayote|pods?|fruit|zucchini|balsam-pear|plantains?|breadfruit)\b", re.I)
VEG_NOTFRUIT = re.compile(r"\b(leaves|leaf|leafy|greens|roots?|shoots?|sprouts?|seeds?|stalks?|stems?|tubers?|bulbs?|tops|"
                          r"flowers?|tips|sun-dried)\b", re.I)


USDA_RAW = {}


def read_sr(path):
    out = []
    with open(path, encoding="latin-1") as f:
        for line in f:
            out.append([c.strip("~") for c in line.rstrip("\r\n").split("^")])
    return out


def classify(grp, desc):
    """Which part of the plant a table entry is, from its food group and wording, and whether it is raw."""
    cls = None
    low = desc.lower()
    if "mushroom" in low or "fungi" in low:
        cls = "mush"
    elif "seaweed" in low:
        cls = "seaweed"
    elif re.search(r"\b(flowers?|blossoms?)\b", low) and "cauliflower" not in low:
        cls = "flower"
    elif grp == "0900":
        cls = "fruit"
    elif grp == "1100" and VEG_FRUIT.search(low) and not VEG_NOTFRUIT.search(low):
        cls = "fruit"
    return cls, not NOT_RAW.search(low.replace("raw or frozen", "raw"))


def iodine_by_ndb():
    import openpyxl
    p = os.path.join(RAW, "other", "iodine", "Iodine Database_Release 4_Per 100g.xlsx")
    out = {}
    if os.path.exists(p):
        for r in openpyxl.load_workbook(p, read_only=True).active.iter_rows(values_only=True):
            m = re.match(r"^(\d{5})", str(r[1] or ""))
            v = num(r[5]) if len(r) > 5 else None
            if m and v is not None:
                out[m.group(1)] = v
    return out


def usda_entries():
    d = os.path.join(RAW, "usda", "srleg")
    foods = {r[0]: r for r in read_sr(os.path.join(d, "FOOD_DES.txt"))}
    vals = collections.defaultdict(dict)
    for r in read_sr(os.path.join(d, "NUT_DATA.txt")):
        ndb, nut, v = r[0], r[1], num(r[2])
        if v is None:
            continue
        vals[ndb]["u" + nut] = v
    out = []
    IOD = iodine_by_ndb()
    USDA_RAW.update({ndb: (r, vals.get(ndb, {})) for ndb, r in foods.items()})
    for ndb, r in foods.items():
        grp, desc, sci = r[1], r[2], r[9]
        cls, raw = classify(grp, desc)
        v = vals.get(ndb, {})
        n = {}
        for unum, code in USDA_NUTR.items():
            if "u" + unum in v:
                x = v["u" + unum]
                n[code] = x * 1000 if code in USDA_G_TO_MG else x
        # sulphur and aromatic amino acid pairs need both halves
        if "u506" in v and "u507" in v:
            n["saa"] = (v["u506"] + v["u507"]) * 1000
        if "u508" in v and "u509" in v:
            n["aaa"] = (v["u508"] + v["u509"]) * 1000
        # omega-6 / omega-3: the specific isomer where measured, else the undifferentiated figure
        if "u675" in v:
            n["la"] = v["u675"]
        elif "u618" in v:
            n["la"] = v["u618"]
        if "u851" in v:
            n["ala"] = v["u851"]
        elif "u619" in v:
            n["ala"] = v["u619"]
        if ndb in IOD:
            n["iod"] = IOD[ndb]
        out.append({"id": "usda:" + ndb, "src": "USDA SR Legacy", "name": sci, "cls": cls, "raw": raw,
                    "desc": desc, "n": {k: sig(x) for k, x in n.items()}})
    return out


# ---------------------------------------------------------------- Dr. Duke
DUKE_PARTS = {"FR": "fruit", "PC": "fruit", "MC": "fruit", "AR": "fruit", "FL": "flower", "IN": "flower",
              "PO": "pollen", "RE": "exudate", "GU": "exudate", "LX": "exudate", "TH": "thallus", "PL": "plant"}
# chemical: (code, factor from ppm to the code's unit per 100 g)
DUKE_CHEM = {"KILOCALORIES": ("kcal", 0.1), "WATER": ("water", 1e-4), "PROTEIN": ("prot", 1e-4), "FAT": ("fat", 1e-4),
             "CARBOHYDRATES": ("carb", 1e-4), "FIBER": ("fiber", 1e-4), "FIBER(DIETARY)": ("fiber", 1e-4),
             "SUGARS": ("sugar", 1e-4),
             "CALCIUM": ("ca", 0.1), "IRON": ("fe", 0.1), "MAGNESIUM": ("mg", 0.1), "PHOSPHORUS": ("p", 0.1),
             "POTASSIUM": ("k", 0.1), "SODIUM": ("na", 0.1), "ZINC": ("zn", 0.1), "COPPER": ("cu", 0.1),
             "MANGANESE": ("mn", 0.1), "SELENIUM": ("se", 100.0),
             "BETA-CAROTENE": ("vita", 100.0 / 12), "ASCORBIC-ACID": ("vitc", 0.1), "ALPHA-TOCOPHEROL": ("vite", 0.1),
             "THIAMIN": ("b1", 0.1), "THIAMINE": ("b1", 0.1), "RIBOFLAVIN": ("b2", 0.1), "NIACIN": ("b3", 0.1),
             "PANTOTHENIC-ACID": ("b5", 0.1), "VIT-B-6": ("b6", 0.1), "PYRIDOXINE": ("b6", 0.1),
             "FOLACIN": ("fol", 100.0), "CHOLINE": ("chol", 0.1), "PHYLLOQUINONE": ("vitk", 100.0),
             "IODINE": ("iod", 100.0), "BIOTIN": ("biot", 100.0), "CHROMIUM": ("cr", 100.0),
             "MOLYBDENUM": ("mo", 100.0), "CHLORINE": ("cl", 0.1),
             "LINOLEIC-ACID": ("la", 1e-4), "ALPHA-LINOLENIC-ACID": ("ala", 1e-4),
             "HISTIDINE": ("his", 0.1), "ISOLEUCINE": ("ile", 0.1), "LEUCINE": ("leu", 0.1), "LYSINE": ("lys", 0.1),
             "THREONINE": ("thr", 0.1), "TRYPTOPHAN": ("trp", 0.1), "VALINE": ("val", 0.1),
             "METHIONINE": ("_met", 0.1), "CYSTINE": ("_cys", 0.1), "PHENYLALANINE": ("_phe", 0.1),
             "TYROSINE": ("_tyr", 0.1)}


def duke_entries():
    d = os.path.join(RAW, "duke")
    tax = {r["FNFNUM"]: r["TAXON"].strip() for r in csv.DictReader(open(os.path.join(d, "FNFTAX.csv"), encoding="latin-1"))}
    grp = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in csv.DictReader(open(os.path.join(d, "FARMACY_NEW.csv"), encoding="latin-1")):
        if r["PPCO"] not in DUKE_PARTS or r["CHEM"] not in DUKE_CHEM or r["QUANT_UNIT"].strip():
            continue
        lo, hi = num(r["AMT_LO"]), num(r["AMT_OR_HI"])
        if lo is None and hi is None:
            continue
        grp[(r["FNFNUM"], r["PPCO"])][r["CHEM"]].append((lo, hi))
    out = []
    for (fnf, pp), chems in grp.items():
        # Water share, used to tell a fresh-weight figure from a dried-weight one.
        w = None
        if "WATER" in chems:
            ws = [x for lo, hi in chems["WATER"] for x in (lo, hi) if x]
            if ws and max(ws) < 1e6:
                w = statistics.mean(ws) / 1e6
        n, rng, half = {}, {}, {}
        for chem, pairs in chems.items():
            code, fac = DUKE_CHEM[chem]
            lo, hi = pairs[0]
            if lo is not None and hi is not None:
                rng[code] = [sig(lo), sig(hi)]
            else:
                rng[code] = [sig(hi if hi is not None else lo)]
            # A low-high pair in Duke is "fresh weight to dried weight" when the two differ by the
            # water share. Only then is the low figure taken as the fresh-weight amount.
            fresh = None
            if chem == "WATER" and w is not None:
                fresh = w * 1e6
            elif lo and hi and hi > lo and w is not None and 0 < w < 1:
                ratio = (lo / hi) / (1 - w)
                if 0.67 <= ratio <= 1.5:
                    fresh = lo
            if fresh is not None:
                (half if code.startswith("_") else n)[code] = fresh * fac
        if "_met" in half and "_cys" in half:
            n["saa"] = half["_met"] + half["_cys"]
        if "_phe" in half and "_tyr" in half:
            n["aaa"] = half["_phe"] + half["_tyr"]
        rng = {k: v for k, v in rng.items() if not k.startswith("_")}
        out.append({"id": f"duke:{fnf}:{pp}", "src": "Dr. Duke's Phytochemical and Ethnobotanical Databases",
                    "name": tax.get(fnf, ""), "cls": DUKE_PARTS[pp], "raw": True, "desc": "",
                    "n": {k: sig(x) for k, x in n.items()}, "ppm": rng})
    return out


# ---------------------------------------------------------------- FAO/INFOODS tables
BIO_TAGS = [("kcal", ["ENERC(kcal) (original)", "ENERC(kcal)"], 1), ("water", ["WATER(g)"], 1),
            ("prot", ["PROTCNT(g)", "PROTCNA(g)", "PROT-(g)"], 1), ("fat", ["FAT(g)", "FATCE(g)", "FAT-(g)"], 1),
            ("carb", ["CHOAVLDF(g)", "CHOAVLM(g)", "CHOCDF(g)", "CHO-(g)"], 1), ("fiber", ["FIBTG(g)", "FIB-(g)"], 1),
            ("sugar", ["SUGAR(g)", "SUGAR-(g)"], 1),
            ("ca", ["CA(mg)"], 1), ("fe", ["FE(mg)"], 1), ("mg", ["MG(mg)"], 1), ("p", ["P(mg)"], 1), ("k", ["K(mg)"], 1),
            ("na", ["NA(mg)"], 1), ("zn", ["ZN(mg)"], 1), ("cu", ["CU(mg)"], 1), ("mn", ["MN(mg)"], 1), ("se", ["SE(mcg)"], 1),
            ("vita", ["VITA_RAE(mcg)"], 1), ("vitc", ["VITC(mg)", "ASCL(mg)", "VITC-(mg)"], 1),
            ("vite", ["VITE(mg)", "TOCPHA(mg)"], 1), ("b1", ["THIA(mg)"], 1), ("b2", ["RIBF(mg)"], 1),
            ("b3", ["NIA(mg)", "NIA-(mg)"], 1), ("fol", ["FOL(mcg)", "FOL-(mcg)"], 1),
            ("la", ["F18D2N6(g)", "F18D2CN6(g)"], 1), ("ala", ["F18D3N3(g)", "F18D3CN3(g)"], 1),
            ("his", ["HIS(mg)"], 1), ("ile", ["ILE(mg)"], 1), ("leu", ["LEU(mg)"], 1), ("lys", ["LYS(mg)"], 1),
            ("thr", ["THR(mg)"], 1), ("trp", ["TRP(mg)"], 1), ("val", ["VAL(mg)"], 1)]


def biofoodcomp_entries(fname="biofoodcomp4.xlsx", src="FAO/INFOODS BioFoodComp 4.0", pre="bfc"):
    """Reads BioFoodComp, and AnFooD (same layout, slightly different column titles)."""
    import openpyxl
    p = os.path.join(RAW, "other", fname)
    if not os.path.exists(p):
        return []
    wb = openpyxl.load_workbook(p, read_only=True)
    pool = collections.defaultdict(lambda: collections.defaultdict(list))
    names = collections.defaultdict(set)
    for sheet, cls_default in (("06 Fruits", "fruit"), ("05 Vegetables", None)):
        rows = list(wb[sheet].iter_rows(values_only=True))
        head = [str(c).strip() if c is not None else "" for c in rows[0]]
        col = {h: i for i, h in enumerate(head)}
        for alt, std in (("Foodname in English", "Food name in English"), ("Scientific name", "Species/Subspecies")):
            if std not in col and alt in col:
                col[std] = col[alt]
        for r in rows[2:]:
            if not r or r[col["Processing"]] != "r":
                continue
            eng = str(r[col["Food name in English"]] or "")
            low = eng.lower()
            if not re.search(r"\braw\b", low):
                continue
            cls = cls_default
            if re.search(r"\b(seeds?|kernels?|leaf|leaves|nuts?|roots?|bark|shoots?|stems?|tubers?)\b", low) \
                    and not re.search(r"seeds? removed|without seeds?|deseeded|pitted|stoned", low):
                cls = None
            if sheet == "05 Vegetables":
                cls = "fruit" if re.search(r"\b(fruits?|pods?|tomato|pepper|squash|pumpkin|gourd|eggplant|okra)\b", low) \
                    and cls_default is None and not re.search(r"\b(leaf|leaves|seeds?|roots?|shoots?|flowers?)\b", low) else None
                if re.search(r"\bflowers?\b", low):
                    cls = "flower"
            if not cls:
                continue
            sp = binomial(str(r[col["Species/Subspecies"]] or ""))
            if not sp:
                continue
            key = (sp, cls)
            names[key].add(eng)
            for code, tags, fac in BIO_TAGS:
                for t in tags:
                    if t in col:
                        v = num(r[col[t]])
                        if v is not None:
                            pool[key][code].append(v * fac)
                            break
    out = []
    for (sp, cls), d in pool.items():
        nrec = len(names[(sp, cls)])
        out.append({"id": f"{pre}:{sp}:{cls}", "src": src, "name": sp, "cls": cls, "raw": True,
                    "desc": f"average of {nrec} raw sample record{'s' if nrec != 1 else ''}",
                    "n": {k: sig(statistics.mean(v)) for k, v in d.items()}})
    return out


WAF_COLS = {"kcal": 9, "water": 10, "prot": 11, "fat": 12, "carb": 13, "fiber": 14, "ca": 17, "fe": 18, "mg": 19,
            "p": 20, "k": 21, "na": 22, "zn": 23, "cu": 24, "vita": 26, "ret": 27, "vitd": 32, "vite": 33, "b1": 38,
            "b2": 39, "b3": 41, "trp": 42, "b6": 43, "fol": 47, "b12": 48, "vitc": 49, "la": 55, "ala": 56}


def wafct_entries():
    import openpyxl
    p = os.path.join(RAW, "other", "wafct2019.xlsx")
    if not os.path.exists(p):
        return []
    ws = openpyxl.load_workbook(p, read_only=True)["05 NV_sum_57 (per 100g EP)"]
    out, group = [], ""
    for r in ws.iter_rows(values_only=True, min_row=4):
        if r[0] and not r[1]:
            group = str(r[0]).split("/")[0].strip().lower()
            continue
        if not r[0] or not r[3]:
            continue
        eng = str(r[1])
        low = eng.lower()
        if not re.search(r"\braw\b", low) or "*" in eng:
            continue
        cls = None
        if "mushroom" in low:
            cls = "mush"
        elif group.startswith("fruits"):
            cls = "fruit"
        elif group.startswith("vegetables") and re.search(r"\b(fruits?|pods?|tomato|pepper|squash|pumpkin|gourd|eggplant|okra|cucumber)\b", low) \
                and not re.search(r"\b(leaf|leaves|seeds?|roots?|shoots?|flowers?)\b", low):
            cls = "fruit"
        if re.search(r"\b(seeds?|kernels?|nuts?)\b", low) and not re.search(r"without seeds?|seeds? removed", low):
            cls = None
        if re.search(r"\bdried\b", low):
            cls = None
        sp = binomial(str(r[3]))
        if not cls or not sp:
            continue
        n = {}
        for code, i in WAF_COLS.items():
            v = num(r[i]) if i < len(r) else None
            if v is not None:
                n[code] = sig(v)
        out.append({"id": "wafct:" + str(r[0]), "src": "FAO/INFOODS West African Food Composition Table 2019",
                    "name": sp, "cls": cls, "raw": True, "desc": eng, "n": n})
    return out


def cnf_entries():
    """Canadian Nutrient File. Entries copied from the USDA table are skipped; the rest are Canadian analyses."""
    d = None
    for root, _, files in os.walk(os.path.join(RAW, "other", "cnf")):
        if "Food_Name.csv" in files:
            d = root
    if not d:
        return []
    vals = collections.defaultdict(dict)
    for r in csv.DictReader(open(os.path.join(d, "Nutrient_Amount.csv"), encoding="utf-8-sig")):
        v = num(r["Nutrient_Amount"])
        if v is not None:
            vals[r["Food_Code"]]["u" + r["Nutrient_Code"]] = v
    out = []
    for r in csv.DictReader(open(os.path.join(d, "Food_Name.csv"), encoding="utf-8-sig")):
        sci = (r.get("ScientificName") or "").strip()
        if not sci or (r.get("USDA_NDB_Code") or "").strip():
            continue
        grp = "%02d00" % int(r["CNF_Food_Group_Code"]) if (r.get("CNF_Food_Group_Code") or "").isdigit() else ""
        cls, raw = classify(grp, r["Food_Description_EN"])
        v = vals.get(r["Food_Code"], {})
        n = {}
        for unum, code in USDA_NUTR.items():
            if "u" + unum in v:
                n[code] = v["u" + unum] * 1000 if code in USDA_G_TO_MG else v["u" + unum]
        if "u506" in v and "u507" in v:
            n["saa"] = (v["u506"] + v["u507"]) * 1000
        if "u508" in v and "u509" in v:
            n["aaa"] = (v["u508"] + v["u509"]) * 1000
        for a_, b_ in (("la", ("u675", "u618")), ("ala", ("u851", "u619"))):
            for u in b_:
                if u in v:
                    n[a_] = v[u]
                    break
        if cls and n:
            out.append({"id": "cnf:" + r["Food_Code"], "src": "Canadian Nutrient File", "name": sci, "cls": cls, "raw": raw,
                        "desc": r["Food_Description_EN"], "n": {k: sig(x) for k, x in n.items()}})
    return out


COFID_COLS = {"1.3 Proximates": {"Water (g)": "water", "Protein (g)": "prot", "Fat (g)": "fat", "Carbohydrate (g)": "carb",
                                 "Energy (kcal) (kcal)": "kcal", "Total sugars (g)": "sugar", "AOAC fibre (g)": "fiber"},
              "1.4 Inorganics": {"Sodium (mg)": "na", "Potassium (mg)": "k", "Calcium (mg)": "ca", "Magnesium (mg)": "mg",
                                 "Phosphorus (mg)": "p", "Iron (mg)": "fe", "Copper (mg)": "cu", "Zinc (mg)": "zn",
                                 "Chloride (mg)": "cl", "Manganese (mg)": "mn", "Selenium (µg)": "se", "Iodine (µg)": "iod"},
              "1.5 Vitamins": {"Retinol (µg)": "ret", "Vitamin D (µg)": "vitd", "Vitamin E (mg)": "vite",
                               "Vitamin K1 (µg)": "vitk", "Thiamin (mg)": "b1", "Riboflavin (mg)": "b2", "Niacin (mg)": "b3",
                               "Vitamin B6 (mg)": "b6", "Vitamin B12 (µg)": "b12", "Folate (µg)": "fol",
                               "Pantothenate (mg)": "b5", "Biotin (µg)": "biot", "Vitamin C (mg)": "vitc"}}


def checked_entries():
    """Hand-checked passages (checked_passages.json)."""
    p = os.path.join(HERE, "checked_passages.json")
    if not os.path.exists(p):
        return []
    return [{"id": "chk:" + e["latin"], "src": "Passages checked by hand", "name": e["latin"], "cls": e["cls"], "raw": True,
             "desc": e["desc"], "n": e["n"]} for e in json.load(open(p, encoding="utf8"))["entries"]]


ASEAN_COL = {1: "kcal", 2: "water", 3: "prot", 4: "fat", 5: "carb", 6: "fiber", 8: "ca", 9: "p", 10: "na", 11: "k", 12: "fe",
             13: "cu", 14: "zn", 15: "ret", 17: "vita", 18: "b1", 19: "b2", 20: "b3", 21: "vitc"}


def asean_entries():
    """ASEAN Food Composition Database, electronic version 1 (2014), read from the text of its PDF (asean/asean.txt,
    made with `pdftotext -layout`). Each food's row of 22 figures is tied to the food code printed next to it, and the
    code to its English and Latin names from the list at the back. Rows that did not come out as exactly 22 figures
    are skipped rather than guessed. Figures in brackets are the table's own calculated values and are kept;
    '-' and 'tr' (trace) stay blank. Column order checked against the printed headings and against vitamin A
    (retinol plus a twelfth of beta-carotene) on several rows."""
    p = os.path.join(RAW, "asean", "asean.txt")
    if not os.path.exists(p):
        return []
    L = open(p, encoding="utf8").read().split("\n")
    tok = re.compile(r"^(-|tr|\(?\d+(?:\.\d+)?\)?)$")
    nums, codes, names = [], {}, {}
    for i, l in enumerate(L):
        m = re.match(r"^(AA[A-Z]\d+)\b", l)
        if m:
            codes.setdefault(i, m.group(1))
        m = re.match(r"^(AA[A-Z]\d+)\s{2,}(.+?)\s{2,}(\S.+)$", l)
        if m:
            names[m.group(1)] = (m.group(2).strip(), m.group(3).strip())
        run = []
        for x in l.split():
            run = run + [x] if tok.match(x) else []
        if len(run) >= 18:
            nums.append((i, run))
    used, rows = set(), {}
    for i, run in nums:
        j = next((i + d for d in (0, 1, -1, 2, -2, 3, -3, 4, -4, 5, -5) if i + d in codes and i + d not in used), None)
        if j is not None:
            used.add(j)
            if len(run) == 22:
                rows[codes[j]] = run
    pool = collections.defaultdict(lambda: collections.defaultdict(list))
    label = collections.defaultdict(set)
    for code, run in rows.items():
        if code not in names or code[2] not in "DE":
            continue
        eng, latin = names[code]
        if not eng or re.match(r"^[A-Z]{2,4}\d", eng) or re.match(r"^[A-Z]{2,4}\d", latin):
            continue                                   # the name list did not split cleanly on this line
        latin = latin.replace("Salonum ", "Solanum ")  # misprint in the table
        cls, raw = classify("0900" if code[2] == "E" else "1100", eng)
        if not cls or not raw or re.search(r"\b(dried|dry|canned|brine|young coconut|coconut|seeds?|kernel|raisins?|cotyledon)\b", eng.lower()):
            continue
        sp = binomial(latin)
        if not sp:
            continue
        label[(sp, cls)].add(eng)
        for k, c in ASEAN_COL.items():
            v = run[k].strip("()")
            if re.match(r"^\d", v):
                pool[(sp, cls)][c].append(float(v))
    return [{"id": f"asean:{sp}:{cls}", "src": "ASEAN Food Composition Database 2014", "name": sp, "cls": cls, "raw": True,
             "desc": "; ".join(sorted(label[(sp, cls)])), "n": {c: sig(statistics.mean(v)) for c, v in d.items()}} for (sp, cls), d in pool.items()]


# Norwegian table names -> Latin, by hand. Only names that point to one species are listed; mixtures
# ("king boletus, yellow boletus"), hybrids (strawberries) and names that could be several species are left out.
NOR_NAMES = {"Cloudberries, raw": ("Rubus chamaemorus", "fruit"), "Lingonberries, cowberries, raw": ("Vaccinium vitis-idaea", "fruit"),
             "Crowberries, raw": ("Empetrum nigrum", "fruit"), "Blueberries, raw": ("Vaccinium myrtillus", "fruit"),
             "Blueberries, American, raw": ("Vaccinium corymbosum", "fruit"), "Bog blueberries, raw": ("Vaccinium uliginosum", "fruit"),
             "Rowan-berries, raw": ("Sorbus aucuparia", "fruit"), "Sea buckthorn, raw": ("Hippophae rhamnoides", "fruit"),
             "Elderberries, raw": ("Sambucus nigra", "fruit"), "Black chokeberries, raw": ("Aronia melanocarpa", "fruit"),
             "Blackcurrants, raw": ("Ribes nigrum", "fruit"), "Redcurrants, raw": ("Ribes rubrum", "fruit"), "Gooseberries, raw": ("Ribes uva-crispa", "fruit"),
             "Raspberries, raw": ("Rubus idaeus", "fruit"), "Mushroom, chantherelle, raw": ("Cantharellus cibarius", "mush"),
             "Mushroom, trumpet chanterelle, funnel chanterelle, raw": ("Craterellus tubaeformis", "mush"),
             "Mushroom, oyster, raw": ("Pleurotus ostreatus", "mush"), "Mushroom, shiitake, raw": ("Lentinula edodes", "mush"),
             "Mushroom, common, raw": ("Agaricus bisporus", "mush")}
NOR_COLS = {"Kilokalorier (kcal)": "kcal", "Water (g)": "water", "Fat (g)": "fat", "C18:2n-6 (linoleic acid) (g)": "la",
            "C18:3n-3 (alpha-linolenic acid) (g)": "ala", "Carbohydrate (g)": "carb", "Sugar, total (g)": "sugar", "Dietary fibre (g)": "fiber",
            "Protein (g)": "prot", "Vitamin A (RAE) (RAE)": "vita", "Retinol (µg)": "ret", "Vitamin D (µg)": "vitd", "Vitamin E (mg-ATE)": "vite",
            "Vitamin B1 (thiamin) (mg)": "b1", "Vitamin B2 (riboflavin) (mg)": "b2", "Vitamin B3 (niacin) (mg)": "b3", "Vitamin B6 (pyridoxine) (mg)": "b6",
            "Vitamin B9 (folate) (µg)": "fol", "Vitamin B12 (cobalamin) (µg)": "b12", "Vitamin C (askorbic acid) (mg)": "vitc", "Calcium (Ca) (mg)": "ca",
            "Iron (Fe) (mg)": "fe", "Sodium (Na) (mg)": "na", "Potassium (K) (mg)": "k", "Magnesium (Mg) (mg)": "mg", "Zinc (Zn) (mg)": "zn",
            "Selenium (Se) (µg)": "se", "Copper (Cu) (mg)": "cu", "Phosphorus (P) (mg)": "p", "Iodine (I) (µg)": "iod"}


def norway_entries():
    """The Norwegian Food Composition Table 2026 (Mattilsynet), <raw>/norway/mvt2026.xlsx. The table names no Latin
    names, so foods are tied to species by NOR_NAMES above. Every cell carries a source code: figures marked as
    estimated (20, 321a), borrowed or imputed from a similar food (30, 71, MI0232), worked out from cooking losses (87b)
    or missing (10) are left out, and so are figures below the
    limit of measurement (60a-c). A natural zero (50) is kept as zero."""
    import openpyxl
    p = os.path.join(RAW, "norway", "mvt2026.xlsx")
    if not os.path.exists(p):
        return []
    wb = openpyxl.load_workbook(p, read_only=True)
    val = list(wb["Foods (all nutrients)"].iter_rows(values_only=True))
    src = {r[0]: r for r in wb["Sources (all nutrients)"].iter_rows(values_only=True) if r and r[0]}
    head = [str(h) for h in val[0]]
    out = []
    for r in val[1:]:
        if not r or r[1] not in NOR_NAMES:
            continue
        sp, cls = NOR_NAMES[r[1]]
        sr, n = src.get(r[0]), {}
        for h, c in NOR_COLS.items():
            i = head.index(h)
            code = str(sr[i] or "") if sr else ""
            if code in ("10", "20", "30", "71", "87b", "321a", "MI0232") or code.startswith("60"):
                continue
            v = num(str(r[i]).replace(",", ".")) if r[i] not in (None, "") else None
            if v is not None:
                n[c] = sig(v)
        out.append({"id": f"nor:{r[0]}", "src": "Norwegian Food Composition Table 2026", "name": sp, "cls": cls, "raw": True,
                    "desc": r[1][0].lower() + r[1][1:], "n": n})
    return out


def cofid_entries():
    """UK Composition of Foods. It gives no Latin names, so only the foods hand-linked in cofid_names.csv are read."""
    import openpyxl
    p = os.path.join(RAW, "other", "cofid.xlsx")
    if not os.path.exists(p):
        return []
    links = {r["food_code"]: r for r in csv.DictReader(open(os.path.join(HERE, "cofid_names.csv"), encoding="utf8"))}
    wb = openpyxl.load_workbook(p, read_only=True)
    got = collections.defaultdict(dict)
    names = {}
    for sheet, cols in COFID_COLS.items():
        rows = list(wb[sheet].iter_rows(values_only=True))
        head = [str(c).strip() if c is not None else "" for c in rows[0]]
        for r in rows[3:]:
            code = str(r[0]).strip() if r[0] else ""
            if code not in links:
                continue
            names[code] = str(r[1])
            for h, c in cols.items():
                if h in head:
                    v = num(r[head.index(h)])
                    if v is not None:
                        got[code][c] = sig(v)
    return [{"id": "cofid:" + c, "src": "McCance and Widdowson's Composition of Foods Integrated Dataset 2021",
             "name": links[c]["latin_name"], "cls": links[c]["part"], "raw": True, "desc": names[c], "n": n} for c, n in got.items()]


def kalac_entries():
    """Kalač (2016) Edible Mushrooms, Tables 2.1 and 2.2. Proximate figures are per 100 g dry matter. Where a row also
    gives the dry matter share of the fresh mushroom, the row is turned into fresh weight. A species with no
    dry matter share on any row stays on a dry-weight basis and is marked so."""
    p = os.path.join(RAW, "kalac", "k16.txt")
    if not os.path.exists(p):
        return []
    lines = open(p, encoding="utf8").read().replace("\x0c", "").split("\n")
    data = re.compile(r"^(?P<name>.*?)\s{2,}(?P<v>(?:[\d.]+|–)(?:\s+(?:[\d.]+|–)){5})(?:\s+(?P<ref>\S.*))?$")
    rows, cur, need, on = collections.defaultdict(list), None, False, False
    for ln in lines:
        if re.match(r"^Table 2\.[12] Dry matter content", ln):
            on = True
            continue
        if re.match(r"^\s*Table 2\.3 ", ln) or re.match(r"^\s*2\.2\s+Proteins", ln):
            on = False
        if not on:
            continue
        m = data.match(ln)
        name = (m.group("name") if m else ln).rstrip()
        indent = len(name) - len(name.lstrip())
        t = name.strip()
        if t and indent < 12 and len(t) < 40:
            w = t.split()
            if re.match(r"^[A-Z][a-z]+$", w[0]) and not t.startswith(("Species", "Table", "Edible", "Dry", "Reference")):
                if len(w) >= 2 and re.match(r"^[a-z-]+$", w[1]):
                    cur, need = w[0] + " " + w[1], False
                elif len(w) == 1:
                    cur, need = w[0], True
            elif need and re.match(r"^[a-z-]+$", w[0]) and w[0] not in ("var", "syn", "matter", "protein", "fat"):
                full = cur + " " + w[0]
                rows[full].extend(rows.pop(cur, []))
                cur, need = full, False
        if m and cur:
            rows[cur].append([None if x == "–" else float(x) for x in m.group("v").split()])
    out = []
    for sp, rs in rows.items():
        if " " not in sp:
            continue
        fresh = [r for r in rs if r[0]]
        if fresh:
            def avg(f):
                xs = [f(r) for r in fresh if f(r) is not None]
                return sig(sum(xs) / len(xs)) if xs else None
            n = {"water": avg(lambda r: 100 - r[0]), "prot": avg(lambda r: r[0] * r[1] / 100 if r[1] is not None else None),
                 "fat": avg(lambda r: r[0] * r[2] / 100 if r[2] is not None else None),
                 "carb": avg(lambda r: r[0] * r[4] / 100 if r[4] is not None else None),
                 "kcal": avg(lambda r: r[5] / 10 if r[5] is not None else None)}
            e = {"desc": f"the fresh mushroom, average of {len(fresh)} sample{'s' if len(fresh) != 1 else ''}"}
        else:
            def avg(i):
                xs = [r[i] for r in rs if r[i] is not None]
                return sig(sum(xs) / len(xs)) if xs else None
            n = {"prot": avg(1), "fat": avg(2), "carb": avg(4)}
            e = {"desc": f"the dried mushroom, per 100 g of dry weight, average of {len(rs)} sample{'s' if len(rs) != 1 else ''}", "dry": True}
        e.update({"id": "kalac16:" + sp, "src": "Kalač 2016, Edible Mushrooms: Chemical Composition and Nutritional Value",
                  "name": sp, "cls": "mush", "raw": True, "n": {k: v for k, v in n.items() if v is not None}})
        out.append(e)
    return out


KUHN_MAP = {"protein": "prot", "moisture": "water", "fat": "fat", "fibre": "fiber", "carbohydrate": "carb", "energy": "kcal",
            "calcium": "ca", "phosphorus": "p", "iron": "fe", "vitamin C": "vitc", "magnesium": "mg", "potassium": "k",
            "sodium": "na", "riboflavin": "b2", "zinc": "zn", "copper": "cu", "manganese": "mn", "vitamin A": "vita",
            "thiamin": "b1", "niacin": "b3", "chloride": "cl"}
KUHN_OUT = []   # (harm group, label, figures) for parts that are outside the page's rules


def kuhnlein_entries():
    """Kuhnlein & Turner, Traditional Plant Foods of Canadian Indigenous Peoples: the table rows in the
    other chat's export (raw/export/nutrient_figures.csv). Only rows read from the book's own
    'per 100 g fresh weight' tables are used. The export's line-read rows are left out: its own notes say
    a figure can land on the wrong species, and they have not been checked page by page.
    Vitamin A is printed in retinol equivalents; for plants that is twice the retinol activity
    equivalents used here, so it is halved."""
    p = os.path.join(RAW, "export", "nutrient_figures.csv")
    if not os.path.exists(p):
        return []
    pool = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in csv.DictReader(open(p, encoding="utf8")):
        if r["name_found"] != "table row" or r["per_basis"] != "per 100 g fresh" or r["nutrient"] not in KUHN_MAP:
            continue
        sp, v = binomial(r["latin"]), num(r["amount"])
        if not sp or v is None or r["amount"].strip().startswith("<"):
            continue
        code = KUHN_MAP[r["nutrient"]]
        if code == "vita":
            if r["unit"] != "RE":
                continue
            v = v / 2
        pool[(sp, r["part"].strip().lower())][code].append(v)
    out = []
    for (sp, part), d in pool.items():
        if re.search(r"\b(dry|dried|cooked|steamed|parched|flour|meal|syrup|boiled|roasted|canned|frozen)\b", part):
            continue
        n = {k: sig(statistics.mean(v)) for k, v in d.items()}
        cls = tier = None
        if re.search(r"fruit|berr|\bplum\b|\bhips?\b", part):
            cls = "fruit"
        elif re.search(r"^flowers?$", part):
            cls = "flower"
        elif "mushroom" in part:
            cls = "mush"
        elif re.search(r"seaweed|kelp|laver", part):
            cls = "seaweed"
        elif re.search(r"green|leaves|leaf|shoot|stalk|frond|fiddle|needle|twig|sap|bark|cambium|flower-bud", part):
            tier = "A cut the plant survives"
        elif re.search(r"root|bulb|tuber|rhizome|corm", part):
            tier = "A whole plant killed"
        elif re.search(r"seed|grain|nut|acorn|legume|\bpods?\b", part):
            tier = "Seeds"
        if cls:
            out.append({"id": f"kuhnlein:{sp}:{part}", "src": "Kuhnlein and Turner, Traditional Plant Foods of Canadian Indigenous Peoples",
                        "name": sp, "cls": cls, "raw": True, "desc": "the " + part + ", fresh", "n": n})
        elif tier:
            KUHN_OUT.append((tier, sp + ", " + part, n))
    return out


# Groups of foods outside the page's rules, by the kind of harm. They are listed, not ranked.
# (name, what it is, test on food group and description, whether any form counts or only raw)
TIERS = [
    ("Microscopic slavery", "Yeast and fermented foods. Microbes are kept and bred to make them.",
     lambda g, d: re.match(r"^(yeast|leavening agents, yeast|tempeh|miso|natto|sauerkraut|kimchi|kefir|yogurt, plain, whole|vinegar)", d), True),
    ("Plants slavery", "Fruit and other passing parts from plants that live in a place only because people plant and tend them. Tick the box above the Build button to count them.",
     lambda g, d: False, False),
    ("An animal kept", "Milk and eggs. Nothing is killed for them, but the animal is kept.",
     lambda g, d: g == "0100" and re.match(r"^(milk, (whole|sheep|goat)|egg, whole, raw)", d), True),
    ("A cut the plant survives", "Leaves and shoots picked from a living plant. The plant is wounded and lives.",
     lambda g, d: g == "1100" and re.search(r"\b(leaves|leaf|greens|lettuce|spinach|kale|chard|cress|parsley|shoots|tips)\b", d), False),
    ("Seeds", "Seeds, nuts, grains and pulses. A seed is a plant that has not started growing; eating it ends it.",
     lambda g, d: g in ("1200", "1600", "2000"), False),
    ("A whole plant killed", "Roots, bulbs and tubers. Lifting them ends the plant.",
     lambda g, d: g == "1100" and not re.search(r"seed|greens|leaves|tops", d) and re.search(r"\b(roots?|carrots?|beets?|potato(es)?|yam|onions?|garlic|radish(es)?|turnips?|parsnips?|cassava|taro|leeks?)\b", d), False),
    ("An animal killed", "Fish, shellfish and meat.",
     lambda g, d: g in ("1500", "0500", "1000", "1300", "1700"), False),
]


def fallback(codes):
    """For each nutrient, the richest raw foods in each group of foods that fail the page's rules, least harm first."""
    out = []
    for name, why, test, anyform in TIERS:
        top = {}
        pool = []
        for ndb, (r, v) in USDA_RAW.items():
            d = r[2].lower()
            if not test(r[1], d):
                continue
            if not anyform and (NOT_RAW.search(d) or re.search(r"toasted|sprouted|oil|butter|flour|meal|paste", d)
                                or not re.search(r"\braw\b|^(nuts|seeds),", d)):
                continue
            n = {}
            for unum, code in USDA_NUTR.items():
                if "u" + unum in v:
                    n[code] = v["u" + unum] * 1000 if code in USDA_G_TO_MG else v["u" + unum]
            if "u506" in v and "u507" in v:
                n["saa"] = (v["u506"] + v["u507"]) * 1000
            if "u508" in v and "u509" in v:
                n["aaa"] = (v["u508"] + v["u509"]) * 1000
            if "u618" in v:
                n["la"] = v.get("u675", v["u618"])
            if "u619" in v:
                n["ala"] = v.get("u851", v["u619"])
            if ndb in IOD_ALL:
                n["iod"] = IOD_ALL[ndb]
            pool.append((r[2], n))
        pool += [(label, n) for t, label, n in KUHN_OUT if t == name]
        for c in codes:
            best = sorted((x for x in pool if x[1].get(c, 0) > 0), key=lambda x: -x[1][c])[:8]
            if best:
                top[c] = [[d, sig(n[c])] for d, n in best]
        out.append({"name": name, "why": why, "top": top})
    return out


IOD_ALL = {}


TAFI_COLS = {"kCal (unit/100g)": ("kcal", 1), "H2O (g/100g)": ("water", 1), "CHO-T (g/100g)": ("carb", 1), "Protein (g/100g)": ("prot", 1),
             "Fat (g/100g)": ("fat", 1), "Omega-3 18:3n3 (g/100g)": ("ala", 1), "Omega-6 18:2n6 (g/100g)": ("la", 1), "C (mg/100g)": ("vitc", 1),
             "THIA (mg/100g)": ("b1", 1), "RIBO (mg/100g)": ("b2", 1), "NIAC (mg/100g)": ("b3", 1), "BIOT (ug/100g)": ("biot", 1),
             "B5/PA (mg/100g)": ("b5", 1), "B6 (mg/100g)": ("b6", 1), "FOLA (ug/100g)": ("fol", 1), "B12 (ug/100g)": ("b12", 1),
             "Ca (mg/100g)": ("ca", 1), "Fe (mg/100g)": ("fe", 1), "Cu (mg/100g)": ("cu", 1), "Zn (mg/100g)": ("zn", 1), "P (mg/100g)": ("p", 1),
             "Mg (mg/100g)": ("mg", 1), "Na (mg/100g)": ("na", 1), "Mn (mg/100g)": ("mn", 1), "K (mg/100g)": ("k", 1), "Se (mg/100g)": ("se", 1000)}
TAFI_PARTS = {"Muscle meat": {"meat", "muscle", "fillet", "flesh", "dark meat", "light meat", "breast", "breast meat", "leg meat", "lean meat", "muscle, dark meat", "muscle, light meat"},
              "Liver": {"liver"}, "Heart": {"heart"}, "Kidneys": {"kidney", "kidneys"}, "Tongue": {"tongue"}, "Brain and spinal cord": {"brain"},
              "Stomach and intestines": {"stomach", "intestine", "intestines", "gizzard"}, "Lungs and spleen": {"lung", "lungs"}, "Blood": {"blood"},
              "Bone marrow": {"bone marrow", "marrow"}, "Fat": {"fat", "blubber"}, "Skin": {"skin"}, "Eyes": {"eyes", "eye"}}


def tafi_entries():
    """Traditional Animal Foods of Indigenous Peoples of Northern North America (McGill): measured figures per
    100 g for wild animals, by species, body part and preparation. The page's animal rows cover any animal found
    dead, so each row gets the median over species of the raw samples for that part (a species' own samples are
    reduced to their median first; the median keeps one odd sample or one extreme animal from steering the figure). Vitamins A, D and E carry their unit inside each cell (IU, RE, ug, mg) and are converted:
    vitamin A 1 IU = 0.3 ug retinol, vitamin D 40 IU = 1 ug, vitamin E in mg. Selenium is printed in mg and is
    turned to micrograms. Cells reading 'trace', '<x' or 'below detection limit' are left blank, not counted as zero."""
    import html as H, glob
    d = os.path.join(RAW, "tafi")
    files = sorted(glob.glob(os.path.join(d, "nutrients-*.xls")))
    if not files:
        return []

    def cells(r):
        return [H.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", r, re.S)]

    def val(x, units=None):
        x = re.sub(r"\(.*?\)", "", x).strip().replace(",", ".")
        m = re.match(r"^(\d+(?:\.\d+)?)\s*(.*)$", x)
        if not m:
            return None
        u = m.group(2).strip().lower().replace("\u00b5", "u").replace("\u03bc", "u")
        if units is None:
            return float(m.group(1)) if not u else None
        return float(m.group(1)) * units[u] if u in units else None

    VIT = {"A (units/100g)": ("vita", {"re": 1, "ug": 1, "iu": 0.3, "ug re": 1}),
           "D (units/100g)": ("vitd", {"ug": 1, "iu": 0.025}),
           "Vitamin E (units/100g)": ("vite", {"mg": 1, "mg at": 1, "mg ate": 1, "ug": 0.001}),
           "Se (mg/100g)": ("se", {"ug": 1})}

    sp = {}
    for f in files:
        kind = os.path.basename(f).lower()
        rows = re.findall(r"<tr[^>]*>(.*?)</tr>", open(f, encoding="utf8", errors="replace").read(), re.S)
        head = cells(rows[0])
        for r in rows[1:]:
            c = cells(r)
            if len(c) != len(head) or c[6].lower() != "raw" or not c[4]:
                continue
            part, row = c[5].lower(), None
            if "invertebrates" in kind:
                row = "Whole soft body" if part in ("whole", "meat", "muscle", "flesh") else None
            elif "birds" in kind and part in ("eggs", "egg", "whole egg"):
                row = "Unfertilised wild eggs"
            elif "fish" in kind and part in ("eggs", "roe"):
                row = "Roe and eggs found inside the body"
            elif "fish" in kind and part in ("soft roe", "milt"):
                row = "Milt"
            else:
                row = next((k for k, v in TAFI_PARTS.items() if part in v), None)
            if not row:
                continue
            d = sp.setdefault((row, c[4]), {"row": row, "name": c[3], "latin": c[4], "group": c[1], "sub": c[2],
                                            "kept": c[2] == "Domesticated", "codes": collections.defaultdict(list)})
            for h, (code, fac) in TAFI_COLS.items():
                v = val(c[head.index(h)])
                if v is not None:
                    d["codes"][code].append(v * fac)
            for h, (code, units) in VIT.items():
                v = val(c[head.index(h)], units)
                if v is not None:
                    d["codes"][code].append(v)
    out = []
    for d in sp.values():
        d["n"] = {k: sig(statistics.median(v)) for k, v in d.pop("codes").items()}
        if d["n"]:
            ANIMALS.append({"row": d["row"], "name": d["name"], "latin": d["latin"], "group": d["group"], "sub": d["sub"], "n": d["n"],
                            "use": 0 if d["kept"] else 1, "note": "a kept animal, shown for reference and not counted" if d["kept"] else ""})
    for row in sorted({d["row"] for d in sp.values()}):
        wild = [d for d in sp.values() if d["row"] == row and not d["kept"] and d["n"]]
        n = {}
        for code in CODES:
            vals = [d["n"][code] for d in wild if code in d["n"]]
            if vals:
                n[code] = sig(statistics.median(vals))
        names = sorted({d["name"] for d in wild})
        show = ", ".join(names[:4]) + (" and others" if len(names) > 4 else "")
        out.append({"id": "tafi:" + row, "src": "Traditional Animal Foods of Indigenous Peoples of Northern North America", "name": "", "cls": None,
                    "bin": None, "raw": True, "desc": f"raw, the middle figure among {len(names)} kinds of wild animal ({show})", "n": n, "species": len(names)})
    return out


ANIMALS = []
UFISH = {"ENERC(kcal)": "kcal", "WATER(g)": "water", "PROTCNT(g)": "prot", "FAT(g)": "fat", "CHOAVLDF(g)": "carb", "FIBTG(g)": "fiber",
         "CA(mg)": "ca", "CU(mg)": "cu", "FE(mg)": "fe", "K(mg)": "k", "MG(mg)": "mg", "NA(mg)": "na", "P(mg)": "p", "ZN(mg)": "zn",
         "ID(mcg)": "iod", "SE(mcg)": "se", "RETOL(mcg)": "ret", "CHOCAL(mcg)": "vitd", "TOCPHA(mg)": "vite", "THIA(mg)": "b1",
         "RIBF(mg)": "b2", "NIA(mg)": "b3", "PANTAC(mg)": "b5", "VITB6C(mg)": "b6", "FOL(mcg)": "fol", "VITB12(mcg)": "b12",
         "VITC(mg)": "vitc", "HIS(mg)": "his", "ILE(mg)": "ile", "LEU(mg)": "leu", "LYS(mg)": "lys", "THR(mg)": "thr", "TRP(mg)": "trp",
         "VAL(mg)": "val", "F18D2N6(g)": "la", "F18D3N3(g)": "ala"}


def ufish_animals():
    """FAO/INFOODS uFiSh 1.0: raw fish and shellfish, one entry per species (per 100 g edible part). These go to the
    per-animal list only. Farmed entries are kept in the list but marked, since a farmed animal is a kept animal."""
    import openpyxl
    p = os.path.join(RAW, "other", "ufish1.xlsx")
    if not os.path.exists(p):
        return
    wb = openpyxl.load_workbook(p, read_only=True)
    latin = {}
    for r in wb["02 Overview Species"].iter_rows(values_only=True):
        if r[1] and r[4]:
            latin[str(r[1]).strip()] = re.sub(r"\s*[,(].*$", "", str(r[4])).replace("\u2206", "").strip()
    rows = list(wb["04 NV_sum (per 100 g EP)"].iter_rows(values_only=True))
    col = {str(h).strip(): i for i, h in enumerate(rows[0]) if h}
    for r in rows[2:]:
        if r[col["State of food"]] != "r":
            continue
        eng = re.sub(r"\s+", " ", str(r[col["Food name in English"]])).strip()
        low = eng.lower()
        farmed = str(r[col["Habitat"]] or "").strip() == "F" or "farmed" in low
        code = r[col["ISSCAAP"]] or 0
        shell = 40 <= int(code) < 60
        row = "Whole soft body" if shell else "Muscle meat"
        n = {}
        for h, c in UFISH.items():
            v = r[col[h]] if h in col else None
            if isinstance(v, (int, float)):
                n[c] = sig(v)
        g = lambda h: r[col[h]] if h in col and isinstance(r[col[h]], (int, float)) else None
        if g("MET(mg)") is not None and g("CYS(mg)") is not None:
            n["saa"] = sig(g("MET(mg)") + g("CYS(mg)"))
        if g("PHE(mg)") is not None and g("TYR(mg)") is not None:
            n["aaa"] = sig(g("PHE(mg)") + g("TYR(mg)"))
        if "ret" in n:
            n["vita"] = sig(n["ret"] + (g("CARTB(mcg)") or 0) / 12)
        if not n:
            continue
        part = re.sub(r",\s*", ", ", eng)
        ANIMALS.append({"row": row, "name": part, "latin": latin.get(str(r[col["3-Alpha"]] or "").strip(), ""),
                        "group": "Shellfish" if shell else "Fish", "sub": "Shellfish, world table" if shell else "Fish, world table", "n": n,
                        "use": 0 if farmed else 1, "note": "farmed, which is a kept animal: shown for reference and not counted" if farmed else ""})


INSECT_ROWS = ("Whole insect or other small land animal, adult", "Insect larvae, pupae and eggs")


def bfc_meat():
    """The meat sheet of BioFoodComp 4.0: raw insects (wild or underused kinds) and raw wild mammals, birds and reptiles.
    Farm breeds (type B) are kept animals and are not read. Insects: each species is reduced to the median of its
    samples and listed; the two insect rows on the page get the median across species. Wild animals whose Latin
    name is already in the per-animal list for the same part are skipped, since both tables print the same studies."""
    import openpyxl
    p = os.path.join(RAW, "other", "biofoodcomp4.xlsx")
    if not os.path.exists(p):
        return []
    rows = list(openpyxl.load_workbook(p, read_only=True)["07 Meat"].iter_rows(values_only=True))
    col = {str(h).strip(): i for i, h in enumerate(rows[0]) if h}
    extra = BIO_TAGS + [("iod", ["ID(mcg)"], 1), ("cr", ["CR(mcg)"], 1), ("mo", ["MO(mcg)"], 1), ("cl", ["CLD(mg)"], 1), ("ret", ["RETOL(mcg)"], 1),
                        ("b6", ["VITB6A(mg)", "VITB6C(mg)", "VITB6-(mg)"], 1), ("b12", ["VITB12(mcg)"], 1), ("b5", ["PANTAC(mg)"], 1)]
    have = {(a["row"], a["latin"]) for a in ANIMALS}
    sp = {}
    for r in rows[2:]:
        if not r or r[col["Processing"]] != "r" or r[col["Type"]] == "B":
            continue
        eng = re.sub(r"\s+", " ", str(r[col["Food name in English"]] or "")).strip()
        low, latin, sub = eng.lower(), str(r[col["Species/Subspecies"]] or "").strip(), str(r[col["Subgroup"]] or "")
        if "dried" in low:
            continue
        if sub == "Insects":
            young = re.search(r"larva|pupa|nymph|instar|immature|caterpillar|grub|\begg|half-grown|week old", low)
            row, group, subn = INSECT_ROWS[1 if young else 0], "Insects", "Insects, young stages" if young else "Insects, adult"
            name = eng.split(",")[0].strip() + (" (young stage)" if young else "")
        else:
            segs = [x.strip() for x in low.split(",")]
            row = next((k for k, v in TAFI_PARTS.items() if any(x in v for x in segs)), None)
            if not row or (row, latin) in have:
                continue
            group, subn = {"Mammals": "Mammals", "Poultry": "Birds"}.get(sub, "Reptiles"), {"Mammals": "Mammals", "Poultry": "Birds"}.get(sub, "Reptiles") + ", world table"
            name = re.sub(r",\s*raw$", "", eng, flags=re.I)
        d = sp.setdefault((row, latin or name), {"row": row, "name": name, "latin": latin, "group": group, "sub": subn, "codes": collections.defaultdict(list),
                                                 "kept": "domestic" in low})
        for code, tags, fac in extra:
            for t in tags:
                if t in col:
                    v = num(r[col[t]])
                    if v is not None:
                        d["codes"][code].append(v * fac)
                        break
    out = []
    for d in sp.values():
        d["n"] = {k: sig(statistics.median(v)) for k, v in d.pop("codes").items()}
        if d["n"]:
            ANIMALS.append({"row": d["row"], "name": d["name"], "latin": d["latin"], "group": d["group"], "sub": d["sub"], "n": d["n"],
                            "use": 0 if d["kept"] else 1, "note": "a kept animal, shown for reference and not counted" if d["kept"] else ""})
    for row in INSECT_ROWS:
        wild = [d for d in sp.values() if d["row"] == row and not d["kept"] and d["n"]]
        n = {}
        for code in CODES:
            vals = [d["n"][code] for d in wild if code in d["n"]]
            if vals:
                n[code] = sig(statistics.median(vals))
        names = sorted({d["name"] for d in wild})
        if names:
            out.append({"id": "bfcm:" + row, "src": "FAO/INFOODS BioFoodComp 4.0", "name": "", "cls": None, "bin": None, "raw": True,
                        "desc": f"raw, the middle figure among {len(names)} kinds of insect ({', '.join(names[:4])} and others)", "n": n})
    return out


WM_COLS = {"ptn": ("prot", 1), "lip": ("fat", 1), "fe": ("fe", 1000), "zn": ("zn", 1000), "cu": ("cu", 1000), "mn": ("mn", 1000),
           "ca ": ("ca", 1000), "k ": ("k", 1000), "mg": ("mg", 1000), "na": ("na", 1000), "p": ("p", 1000), "se": ("se", 1e6),
           "mo": ("mo", 1e6), "cr": ("cr", 1e6)}
WM_PART = (("f[ií]gado", "Liver", "liver"), ("rim", "Kidneys", "kidney"), ("v[ií]scera", "Stomach and intestines", "organs, kind not stated"),
           ("", "Muscle meat", "muscle"))
WM_CLASS = {"mamifero": "Mammals", "ave": "Birds", "reptil": "Reptiles"}


def wildmeat_animals():
    """A compiled sheet of published wild meat measurements (wet weight). The sheet prints no units. Protein and fat
    read as g per 100 g, and the minerals are taken as g per 100 g too (iron 0.0034 = 3.4 mg), which fits nearly every
    row. Rows are counted like any other animal. WM_FIX lists the cells where the printed number cannot be right even
    on that reading, each checked by eye against the other rows of the same sheet and against what muscle and liver
    hold: a factor means the printed figure is multiplied by it, None means the cell is left empty. Every change is
    written into the row's note, with the printed figure."""
    p = os.path.join(RAW, "wildmeat", "input_data.csv")
    if not os.path.exists(p):
        return
    R = list(csv.DictReader(open(p, encoding="utf8", errors="replace")))
    fl = lambda x: float(x.strip().replace(",", ".")) if re.match(r"^[\d.,eE-]+$", x.strip()) else None
    lab = dict((c, l) for c, l, u in NUTRIENTS)
    for i, r in enumerate(R):
        n, notes = {}, []
        for h, (code, fac) in WM_COLS.items():
            v = fl(r[h])
            if v is None:
                continue
            fix = WM_FIX.get((r["cod_fonte"].strip(), code), WM_FIX.get((i, code), 1))
            if isinstance(fix, tuple):
                fix, why = fix
            else:
                why = ""
            if fix is None:
                notes.append(f"{lab[code].lower()} left empty ({why})")
                continue
            n[code] = sig(v * fac * fix)
            if fix != 1:
                notes.append(f"{lab[code].lower()} printed as {sig(v * fac)}, shown as {n[code]} ({why})")
        if not n:
            continue
        part = r["parte"].strip().lower()
        row, plain = next((b, c) for a, b, c in WM_PART if re.search(a, part))
        land = {"brasil": "Brazil", "espanha": "Spain", "peru": "Peru", "itália": "Italy", "italia": "Italy", "polônia": "Poland",
                "áfrica do sul": "South Africa", "africa do sul": "South Africa", "estados unidos da américa": "United States",
                "eua": "United States", "letónia": "Latvia", "canadá": "Canada", "alemanha": "Germany", "nova zelândia": "New Zealand"}
        c0 = r["pais_coleta"].strip()
        nm = r["nom_art"].strip().capitalize() + ", " + plain + " (" + land.get(c0.lower(), c0) + ")"
        g = WM_CLASS.get(r["classificação"].strip(), "Mammals")
        ANIMALS.append({"row": row, "name": nm, "latin": r["taxon"].strip(), "group": g, "sub": g + ", world table", "n": n, "use": 1,
                        "note": "; ".join(["minerals read as grams per 100 g wet weight (the source sheet prints no unit)"] + notes)})


# (source number in the sheet, nutrient) or (row number, nutrient) -> factor, or (factor or None, reason)
_T10 = (10, "ten times below every other muscle sample in the sheet")
_BAD = (None, "the printed figure does not fit muscle on any reading of the unit")
WM_FIX = {(8, "p"): (100, "100 times below the four deer livers in the same sheet, which hold about 400 mg"),
          (9, "p"): (100, "100 times below the four deer livers in the same sheet, which hold about 400 mg"),
          (8, "k"): (None, "the study behind this row measured no potassium"), (9, "k"): (None, "the study behind this row measured no potassium"),
          (43, "p"): (100, "100 times below the two other samples of the same study, 220 and 235 mg"),
          ("14", "fe"): _T10, ("14", "zn"): _T10, ("14", "cu"): _T10, ("14", "mg"): _T10,
          ("15", "ca"): _BAD, ("15", "p"): _BAD,
          ("19", "ca"): _BAD, ("19", "p"): _BAD, ("19", "k"): _BAD, ("19", "na"): _BAD, ("19", "zn"): _BAD}


def part_entries():
    """One profile per animal-part row: the median across every counted animal in ANIMALS. Lines for the same Latin
    name (several samples, or the same animal in two sources) are first reduced to their own median."""
    out = []
    for row in sorted({a["row"] for a in ANIMALS}):
        by = collections.defaultdict(list)
        for a in ANIMALS:
            if a["row"] == row and a["use"]:
                by[a["latin"] or a["name"]].append(a)
        n = {}
        for code in CODES:
            vals = [statistics.median(x["n"][code] for x in g if code in x["n"]) for g in by.values() if any(code in x["n"] for x in g)]
            if vals:
                n[code] = sig(statistics.median(vals))
        names = sorted({g[0]["name"].split(",")[0] for g in by.values()})
        what = "insect" if row in INSECT_ROWS else "wild animal"
        out.append({"id": "part:" + row, "src": "Animal measurements", "name": "", "cls": None, "bin": None, "raw": True,
                    "desc": (f"raw, measured in one kind of {what} ({names[0]})" if len(by) == 1 else
                             f"raw, the middle figure among {len(by)} kinds of {what} ({', '.join(names[:4])}{' and others' if len(names) > 4 else ''})"), "n": n})
    return out


def gbif_keys(entries):
    """Attach GBIF name keys so old and new Latin names for one species still meet.
    Answers are kept in gbif_names.json, so a rerun only looks up names it has not seen."""
    import urllib.request, urllib.parse, concurrent.futures
    cp = os.path.join(HERE, "gbif_names.json")
    cache = json.load(open(cp, encoding="utf8")) if os.path.exists(cp) else {}

    def look(name):
        for strict in ("true", "false"):
            url = f"https://api.gbif.org/v1/species/match?strict={strict}&name=" + urllib.parse.quote(name)
            j = None
            for _ in range(3):
                try:
                    with urllib.request.urlopen(url, timeout=30) as r:
                        j = json.load(r)
                    break
                except Exception:
                    continue
            if j is None:
                return name, None
            ok = j.get("matchType") == "EXACT" or (j.get("matchType") == "FUZZY" and j.get("confidence", 0) >= 90)
            if ok and j.get("rank") in ("SPECIES", "SUBSPECIES", "VARIETY", "FORM"):
                # GBIF files many crop hybrids under one name (orange, grapefruit and sour orange all sit
                # under Citrus x aurantium). A key like that would join different foods, so it is not used;
                # those species are linked by their Latin name alone.
                if "×" in (j.get("species") or "") or " x " in (j.get("species") or ""):
                    return name, []
                return name, sorted({k for k in (j.get("usageKey"), j.get("acceptedUsageKey"), j.get("speciesKey")) if k})
        return name, []

    alias = {r["name_in_source"]: r["current_name"] for r in csv.DictReader(open(os.path.join(HERE, "name_aliases.csv"), encoding="utf8"))}
    want = set()
    for e in entries:
        e["bin"] = binomial(e["name"])
        e["bin"] = alias.get(e["bin"], e["bin"])
        if e["bin"]:
            want.add(e["bin"])
    todo = [n for n in want if n not in cache]
    with concurrent.futures.ThreadPoolExecutor(8) as ex:
        for name, keys in ex.map(look, todo):
            if keys is not None:
                cache[name] = keys
    json.dump(cache, open(cp, "w", encoding="utf8"), ensure_ascii=False, indent=0, sort_keys=True)
    for e in entries:
        e["keys"] = cache.get(e["bin"], []) if e["bin"] else []


def main():
    entries = usda_entries() + cnf_entries() + kuhnlein_entries() + wafct_entries() + biofoodcomp_entries() + biofoodcomp_entries("anfood2.xlsx", "FAO/INFOODS AnFooD 2.0", "anf") + cofid_entries() + asean_entries() + norway_entries() + checked_entries() + kalac_entries() + duke_entries()
    IOD_ALL.update(iodine_by_ndb())
    tafi_entries()
    ufish_animals()
    bfc_meat()
    wildmeat_animals()
    entries += part_entries()
    manual = {i for r in csv.DictReader(open(os.path.join(HERE, "manual_map.csv"), encoding="utf8")) for i in r["reference_id"].split("+")}
    entries = [e for e in entries if (e["n"] or e.get("ppm")) and (e["cls"] or e["id"] in manual)]
    gbif_keys(entries)
    ref = {"about": "Per 100 g fresh weight of the food as analysed. Built by make_reference.py; do not edit by hand.",
           "nutrients": [{"code": c, "label": l, "unit": u} for c, l, u in NUTRIENTS], "entries": entries,
           "fallback": fallback(CODES), "animals": ANIMALS}
    with open(os.path.join(HERE, "reference.json"), "w", encoding="utf8") as f:
        json.dump(ref, f, ensure_ascii=False, separators=(",", ":"))
    by = collections.Counter((e["src"], e["cls"]) for e in entries)
    for k, v in sorted(by.items(), key=str):
        print(v, k)


if __name__ == "__main__":
    main()
