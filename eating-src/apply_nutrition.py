#!/usr/bin/env python3
"""Step 2 of 2. Put the nutrition layer into the eating page.

    python3 eating-src/apply_nutrition.py slavery_pain_death_free_eating.html

Safe to run any number of times. It rewrites only the block between the
NUTRITION:START and NUTRITION:END markers (and adds one hook to the food row the
first time). It needs no downloads: everything it reads is in eating-src/nutrition/.

The page links each food to the table when it loads, by Latin name or name key, so a
food added to the page later gets its figures without this script being run again.
Run it again only after reference.json, the targets, the hand links or the panel change.
"""
import csv, json, os, re, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ND = os.path.join(HERE, "nutrition")
START, END = "<!-- NUTRITION:START -->", "<!-- NUTRITION:END -->"
SRC_ORDER = ["USDA SR Legacy", "Canadian Nutrient File", "Kuhnlein and Turner, Traditional Plant Foods of Canadian Indigenous Peoples", "FAO/INFOODS West African Food Composition Table 2019",
             "FAO/INFOODS BioFoodComp 4.0", "FAO/INFOODS AnFooD 2.0", "ASEAN Food Composition Database 2014", "Norwegian Food Composition Table 2026", "McCance and Widdowson's Composition of Foods Integrated Dataset 2021",
             "Kalač 2016, Edible Mushrooms: Chemical Composition and Nutritional Value", "Passages checked by hand",
             "Dr. Duke's Phytochemical and Ethnobotanical Databases"]


PAGE_EDITS = [
    ("From an animal found already dead by accident or natural causes, not killed, trapped or farmed.", "From an animal found already dead, not killed, trapped or farmed."),
    ("They pass only from an animal that died by accident or natural causes. Nothing killed", "They pass only from an animal found already dead. Nothing killed"),
    (", since those methods work by keeping some microbes and killing the rest.", "."),
    # lists are shown whole: no "Show the other N in this subcategory" button
    ("const full=state.open.has(k); let ee=ent, rest=0;", "const full=true; let ee=ent, rest=0;"),
]

def energy(p):
    """Where a food has protein, fat and carbohydrate on record but no energy figure, work the energy out
    with the standard factors: 4 kcal per gram of protein and carbohydrate, 9 per gram of fat."""
    v = p["v"]
    if "kcal" not in v and all(k in v for k in ("prot", "fat", "carb")):
        v["kcal"] = float(f"{4 * v['prot'] + 9 * v['fat'] + 4 * v['carb']:.4g}")
        p["e"] = 1
PLAIN = {"fruit": "the fruit as analysed", "flower": "the flower as analysed", "pollen": "the pollen as analysed",
         "exudate": "the gum, resin or sap as analysed", "thallus": "the whole body as analysed",
         "plant": "the whole plant or body as analysed", "mush": "the mushroom as analysed", "seaweed": "the seaweed as analysed"}


def load(name):
    with open(os.path.join(ND, name), encoding="utf8") as f:
        return json.load(f)


def clean_desc(d):
    d = re.sub(r"\s*\((Includes foods for USDA[^)]*|Alaska Native|Shoshone Bannock|Northern Plains Indians)\)", "", d)
    return d[:1].lower() + d[1:] if d and not d[1:2].isupper() else d


def profiles(ref):
    """Merge the source entries for one species and part into one profile."""
    ents = [e for e in ref["entries"] if e["cls"] and e.get("raw", True)]
    parent = {}

    def find(a):
        while parent.setdefault(a, a) != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    for n, e in enumerate(ents):
        ids = [f"{e['cls']}|{k}" for k in e["keys"]] + ([f"{e['cls']}|{e['bin']}"] if e.get("bin") else [])
        e["_ids"] = ids
        for i in ids:
            parent[find(i)] = find(("e", n))
    groups = collections.defaultdict(list)
    for n, e in enumerate(ents):
        if e["_ids"]:
            groups[find(("e", n))].append(e)
    out, prov = [], []
    for g in groups.values():
        # Fresh-weight and dry-weight figures are never mixed. Dry-weight entries are used only when a
        # species has nothing else, and the profile is then marked as dried.
        dry = not any(not e.get("dry") for e in g)
        g = [e for e in g if bool(e.get("dry")) == dry]

        def rank(e):
            d = clean_desc(e["desc"]).lower()
            general = re.search(r"year round average|all commercial varieties|all varieties|all areas|all types|mixed species", d)
            return (SRC_ORDER.index(e["src"]), 0 if re.search(r"\braw\b", d) else 1, 0 if general else 1, len(d), e["id"])
        g.sort(key=rank)
        ids = sorted({i.split("|", 1)[1] for e in g for i in e["_ids"]})
        lead = next((e for e in g if e["n"]), g[0])
        # One species can have several entries in the leading table (cantaloupe, honeydew and casaba are
        # all Cucumis melo). Each becomes its own profile; the page picks the one whose description
        # shares the most words with the food's name, and falls back to the first.
        variants = [e for e in g if e["src"] == lead["src"] and e["n"]] or [lead]
        rest = [e for e in g if e["src"] != lead["src"]]
        first = None
        for e0 in variants:
            v, r, src = {}, {}, {}
            for e in [e0] + rest:
                for k, x in e["n"].items():
                    if k not in v:
                        v[k] = x
                        src[k] = e["id"]
                for k, x in (e.get("ppm") or {}).items():
                    r.setdefault(k, x)
            desc = clean_desc(e0["desc"]) if e0["desc"] and not e0["desc"].startswith("average") else PLAIN[e0["cls"]]
            if e0["desc"].startswith("average"):
                desc = PLAIN[e0["cls"]] + ", " + e0["desc"]
            p = {"i": ids if first is None else [], "c": g[0]["cls"], "d": desc, "v": v}
            rr = {k: x for k, x in r.items() if k not in v}
            if rr:
                p["r"] = rr
            if dry:
                p["b"] = "dry"
            energy(p)
            out.append(p)
            prov.append({"ids": ids, "part": g[0]["cls"], "figures_for": desc, "figures_from": src, "entries": [e0["id"]] + [e["id"] for e in rest]})
            if first is None:
                first = p
            else:
                first.setdefault("a", []).append(len(out) - 1)
    return out, prov


def zone_data(html):
    """World hardiness zones (zones/zones.png) and each plant's zone range (zones/food_zones.json), for the plants
    on the page. Both are made by the scripts in zones/."""
    import base64
    zp, fp = os.path.join(HERE, "zones", "zones.png"), os.path.join(HERE, "zones", "food_zones.json")
    if not os.path.exists(zp):
        return None
    have = {" ".join(str(r[1]).split()[:2]) for r in page_rows(html) if len(r) > 1 and r[1]}
    fz = json.load(open(fp)) if os.path.exists(fp) else {}
    return {"png": base64.b64encode(open(zp, "rb").read()).decode(), "f": {b: v for b, v in fz.items() if b in have}}


def season_data():
    """Months each food is in season (seasons/seasons.json, made by seasons/make_seasons.py), cut down to what the
    page shows: {"Name|kind": [month bits, records counted, "N" or "S"]}. A month counts when it holds at least half
    as many records as the busiest month. Names with fewer than 40 dated records are left out as not known."""
    fp = os.path.join(HERE, "seasons", "seasons.json")
    if not os.path.exists(fp):
        return {}
    out = {}
    for k, (n, c, hemi, _kind) in json.load(open(fp)).items():
        if n < 40:
            continue
        pk = max(c)
        out[k] = [sum(1 << i for i, x in enumerate(c) if x * 2 >= pk), n, hemi]
    return out


def hazard_data(html):
    """What the plant hazard notes name, for the plants on the page (hazards/hazards.json, made by hazards/make_hazards.py)."""
    fp = os.path.join(HERE, "hazards", "hazards.json")
    if not os.path.exists(fp):
        return {}
    have = {" ".join(str(r[1]).split()[:2]) for r in page_rows(html) if len(r) > 1 and r[1]}
    return {k: v for k, v in json.load(open(fp)).items() if k in have}


def rock_data():
    """World grid of limestone-type rock, salt-bearing rock and clay-rich soil (minerals/rocks.png)."""
    import base64
    fp = os.path.join(HERE, "minerals", "rocks.png")
    return base64.b64encode(open(fp, "rb").read()).decode() if os.path.exists(fp) else ""


def page_rows(html):
    i = html.index("[", html.index("const DATA"))
    rows, _ = json.JSONDecoder().raw_decode(html, i)
    return rows


def main():
    path = sys.argv[1]
    html = open(path, encoding="utf8").read()
    # Small standing edits to the page's own text and code, asked for by the owner. Each is safe to apply again.
    for old, new in PAGE_EDITS:
        html = html.replace(old, new)
    ref, targets, regions = load("reference.json"), load("targets.json"), load("regions.json")
    P, prov = profiles(ref)
    byid = {e["id"]: e for e in ref["entries"]}
    M = []
    for r in csv.DictReader(open(os.path.join(ND, "manual_map.csv"), encoding="utf8")):
        # Several ids joined with "+" : the first that has a figure for a nutrient supplies it.
        es = [byid[i] for i in r["reference_id"].split("+")]
        e, v, frm = es[0], {}, {}
        for x in es:
            for k, val in x["n"].items():
                if k not in v:
                    v[k], frm[k] = val, x["id"]
        if e["id"] == "usda:02047" and "na" in v and "cl" not in v:
            # Table salt is sodium chloride: chloride follows from sodium by the weights of the two atoms.
            v["cl"] = float(f"{v['na'] * 35.45 / 22.99:.4g}")
        d = r["figures_are_for"]
        if e["id"].startswith("part:"):
            d = e["desc"] + ("; nutrients not measured in those are from " + d if len(es) > 1 else "")
        P.append({"i": [], "c": "manual", "d": d, "v": v})
        energy(P[-1])
        prov.append({"ids": [], "part": "hand link: " + r["text"], "figures_from": frm, "entries": [x["id"] for x in es]})
        M.append([r["category"], "n" if r["match_on"] == "name" else "p", r["text"].lower(), len(P) - 1])
    # Per-animal figures behind the animal-part rows: [part row, name, Latin, group, subgroup, counted?, note, figures]
    an = ref.get("animals", [])
    rows_, groups_, subs_ = sorted({a["row"] for a in an}), sorted({a["group"] for a in an}), sorted({a["sub"] for a in an})
    D = {"rows": rows_, "groups": groups_, "subs": subs_,
         "A": [[rows_.index(a["row"]), a["name"], a["latin"], groups_.index(a["group"]), subs_.index(a["sub"]), a["use"], a["note"], a["n"]] for a in an]}
    data = {"codes": [n["code"] for n in ref["nutrients"]], "labels": {n["code"]: [n["label"], n["unit"]] for n in ref["nutrients"]},
            "T": {"energy": targets["energy_kcal"], "kg": targets["body_kg"], "min": targets["min"], "perkg": targets["min_per_kg"], "max": targets["max"]},
            "reg": regions, "P": P, "M": M, "fallback": ref.get("fallback", []), "D": D, "Z": zone_data(html), "S": season_data(), "H": hazard_data(html), "ROCK": rock_data(), "MIN": json.load(open(os.path.join(HERE, "minerals", "minerals.json"))) if os.path.exists(os.path.join(HERE, "minerals", "minerals.json")) else {},
            "static": open(os.path.join(ND, "static.html"), encoding="utf8").read(),
            "helpers": open(os.path.join(ND, "helpers.html"), encoding="utf8").read()}
    data["T"]["ref"] = targets.get("reference", {})
    data["guide"] = open(os.path.join(ND, "guide.html"), encoding="utf8").read()
    # Where each plant on the page lives without humans needed (see nutrition/make_wild.py).
    import gzip
    wn = os.path.join(ND, "wild_names.tsv.gz")
    if os.path.exists(wn):
        want = set()
        for r in page_rows(html):
            m = re.match(r"^([A-Z][a-z-]+)\s+(?:[x×]\s*)?([a-z][a-z-]+)", r[1] or "")
            if m:
                want.add(m.group(1) + " " + m.group(2))
        idx = {}
        with gzip.open(wn, "rt", encoding="utf8") as f:
            for ln in f:
                n, i = ln.rstrip("\n").split("\t")
                if n in want:
                    idx[n] = i
        need = set(idx.values())
        dist = {}
        with gzip.open(os.path.join(ND, "wild_dist.tsv.gz"), "rt", encoding="utf8") as f:
            for ln in f:
                i, a_, b_ = ln.rstrip("\n").split("\t")
                if i in need:
                    dist[i] = [a_, b_]
        data["W"] = {n: dist[i] for n, i in sorted(idx.items())}
        areas = load("areas.json")
        data["areas"] = {k: [v[0], v[1], ["GB" if c == "UK" else c for c in v[2]]] for k, v in areas.items()}
        data["CA"] = load("cell_areas.json")   # map squares -> local areas, from make_cell_areas.py
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    block = (START + "\n<style id=\"nutrition-style\">\n" + open(os.path.join(ND, "panel.css"), encoding="utf8").read() + "</style>\n"
             "<script id=\"nutrition-data\" type=\"application/json\">" + blob + "</script>\n"
             "<script id=\"nutrition-code\">\n" + open(os.path.join(ND, "panel.js"), encoding="utf8").read() + "</script>\n"
             "<script id=\"recipes-data\" type=\"application/json\">" + json.dumps(json.load(open(os.path.join(HERE, "recipes", "dishes.json"), encoding="utf8")), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>\n"
             "<script id=\"recipes-code\">\n" + open(os.path.join(HERE, "recipes", "recipes.js"), encoding="utf8").read() + "</script>\n" +
             "<script id=\"sheet-code\">\n" + open(os.path.join(ND, "sheet.js"), encoding="utf8").read() + "</script>\n" + END)
    if START in html:
        html = html[:html.index(START)] + block + html[html.index(END) + len(END):]
    else:
        k = html.rindex("</body>")
        html = html[:k] + block + "\n" + html[k:]
    hook = '${window.nutRow?nutRow(it):""}'
    if hook not in html:
        old = "${rateHtml(it)}\n      </div>`;"
        if html.count(old) != 1:
            sys.exit("Could not find the food row to hook into. The page's row template has changed; update the hook in apply_nutrition.py.")
        html = html.replace(old, "${rateHtml(it)}" + hook + "\n      </div>`;")
    open(path, "w", encoding="utf8").write(html)
    json.dump({"about": "Which source entry each figure in the page came from. Written by apply_nutrition.py.", "profiles": prov},
              open(os.path.join(ND, "provenance.json"), "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
    rows = page_rows(html)
    print(f"{len(P)} nutrition profiles embedded ({len(blob) // 1024} KB); page has {len(rows)} foods")


if __name__ == "__main__":
    main()
