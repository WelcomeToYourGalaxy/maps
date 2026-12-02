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


def read_sr(path):
    out = []
    with open(path, encoding="latin-1") as f:
        for line in f:
            out.append([c.strip("~") for c in line.rstrip("\r\n").split("^")])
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
    for ndb, r in foods.items():
        grp, desc, sci = r[1], r[2], r[9]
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
        raw = not NOT_RAW.search(low.replace("raw or frozen", "raw"))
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


def biofoodcomp_entries():
    import openpyxl
    p = os.path.join(RAW, "other", "biofoodcomp4.xlsx")
    if not os.path.exists(p):
        return []
    wb = openpyxl.load_workbook(p, read_only=True)
    pool = collections.defaultdict(lambda: collections.defaultdict(list))
    names = collections.defaultdict(set)
    for sheet, cls_default in (("06 Fruits", "fruit"), ("05 Vegetables", None)):
        rows = list(wb[sheet].iter_rows(values_only=True))
        head = [str(c).strip() if c is not None else "" for c in rows[0]]
        col = {h: i for i, h in enumerate(head)}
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
        out.append({"id": f"bfc:{sp}:{cls}", "src": "FAO/INFOODS BioFoodComp 4.0", "name": sp, "cls": cls, "raw": True,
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
    entries = usda_entries() + wafct_entries() + biofoodcomp_entries() + duke_entries()
    manual = {r["reference_id"] for r in csv.DictReader(open(os.path.join(HERE, "manual_map.csv"), encoding="utf8"))}
    entries = [e for e in entries if (e["n"] or e.get("ppm")) and (e["cls"] or e["id"] in manual)]
    gbif_keys(entries)
    ref = {"about": "Per 100 g fresh weight of the food as analysed. Built by make_reference.py; do not edit by hand.",
           "nutrients": [{"code": c, "label": l, "unit": u} for c, l, u in NUTRIENTS], "entries": entries}
    with open(os.path.join(HERE, "reference.json"), "w", encoding="utf8") as f:
        json.dump(ref, f, ensure_ascii=False, separators=(",", ":"))
    by = collections.Counter((e["src"], e["cls"]) for e in entries)
    for k, v in sorted(by.items(), key=str):
        print(v, k)


if __name__ == "__main__":
    main()
