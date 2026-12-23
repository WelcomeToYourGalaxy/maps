#!/usr/bin/env python3
"""Per-jurisdiction lists of protected-area and public-land laws for
invasion-of-nonhumans.html (row "lawlist").

Reads the law atlas (WelcomeToYourGalaxy/enviro-atlas: FAOLEX and Climate
Change Laws of the World, one file per jurisdiction) and keeps every entry
whose title names a protected area, a kind of protected area, or public land.
Nothing else is filtered: every level, year, type and source is kept.

  python3 build_lists.py /path/to/enviro-atlas /path/to/maps/pa-laws
"""
import json, os, re, sys, glob, collections

TERMS = r"""protected area|protected natural|protected landscape|protected territor|protected zone|protected site|protected forest|protected wetland|specially protected|national park|natural park|nature park|regional park|provincial park|state park|marine park|country park|peace park|transfrontier park|\bparks? (?:act|law|ordinance|regulation|code|authority|service|board)|nature reserve|natural reserve|forest reserve|game reserve|wildlife reserve|faunal reserve|biosphere reserve|marine reserve|strict reserve|integral reserve|biological reserve|ecological reserve|extractive reserve|hunting reserve|state reserve|national reserve|fishery reserve|fisheries reserve|fish sanctuar|sanctuar|wilderness|conservation area|conservation zone|conserved area|conservancy|conservancies|natural monument|national monument|nature monument|wildlife refuge|wildlife management area|game management area|game controlled area|public land|state land|crown land|national forest|state forest|public forest|communal forest|community forest|public domain|forest domain|forest estate|permanent forest|common land|\bcommons\b|ramsar|world heritage|natural heritage|natura 2000|habitats directive|site of community importance|special area of conservation|special protection area|marine protected|no-take|zapovednik|zakaznik|nature conservation|conservation of nature|protection of nature|nature protection|wetland|indigenous protected|indigenous reserve|indigenous land|indigenous territor|native title|green ?belt|open space|wild and scenic|scenic (?:area|reserve|river)|geopark|landscape protection|buffer zone|ecological corridor|ecological network|ecological station|emerald network|foreshore|seashore|degazett|declassif|parc national|parc naturel|aire prot[ée]g[ée]e|aires prot[ée]g[ée]es|r[ée]serve naturelle|r[ée]serve de faune|r[ée]serve de biosph|domaine public|for[êe]t class[ée]e|parque nacional|parque natural|[áa]rea protegida|[áa]reas protegidas|[áa]rea natural protegida|reserva natural|reserva nacional|reserva de la biosfera|reserva da biosfera|unidade de conserva|unidades de conserva|terras? ind[íi]genas?|territorio ind[íi]gena|santuario|monumento natural|dominio p[úu]blico|tierras p[úu]blicas|terras p[úu]blicas|naturschutz|schutzgebiet|nationalpark|parco nazionale|riserva naturale|area protetta|aree protette"""
RX = re.compile(TERMS, re.I)

def main(atlas, out):
    index = {r["id"]: r for r in json.load(open(os.path.join(atlas, "atlas_index.json")))}
    by_country = collections.defaultdict(lambda: {"nat": [], "sub": {}})
    meta = {"nat": {}, "sub": [], "global": 0, "total": 0, "read": 0}
    for f in sorted(glob.glob(os.path.join(atlas, "atlas_data", "*.json"))):
        jid = os.path.basename(f)[:-5]
        rows = json.load(open(f))
        meta["read"] += len(rows)
        keep = [[r.get("name") or "", str(r.get("year") or ""), r.get("type") or "", r.get("url") or "",
                 "c" if r.get("source") == "cclw" else "f"] for r in rows if RX.search(r.get("name") or "")]
        keep.sort(key=lambda r: r[1], reverse=True)
        meta["total"] += len(keep)
        info = index.get(jid, {})
        if not rows:
            continue
        if jid == "_GLOBAL":
            by_country["_GLOBAL"]["nat"] = keep
            meta["global"] = len(keep)
            continue
        iso2 = jid.split("_")[0]
        nat = index.get(iso2, {})
        iso3 = nat.get("iso3") or info.get("iso3") or iso2
        if "_" in jid:
            name = info.get("name") or jid.split("_", 1)[1].replace("_", " ")
            if keep: by_country[iso3]["sub"][name] = keep
            meta["sub"].append([iso3, name, len(keep), info.get("lon"), info.get("lat"), nat.get("name") or iso2, jid, len(rows)])
        else:
            if keep: by_country[iso3]["nat"] = keep
            yrs = [int(r[1][:4]) for r in keep if r[1][:4].isdigit()]
            meta["nat"][iso3] = [len(keep), min(yrs) if yrs else None, max(yrs) if yrs else None, info.get("name") or iso2, jid, len(rows)]
    # How often: laws on record by region, and those dated in the last ten full years.
    regions = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "un_regions.json")))
    import datetime
    y1 = datetime.date.today().year - 1
    y0 = y1 - 9
    pace = {"years": [y0, y1], "world": [0, 0], "regions": {}}
    for iso3, d in by_country.items():
        if iso3 == "_GLOBAL":
            continue
        reg = regions.get(iso3, "Other")
        rows = d["nat"] + [r for v in d["sub"].values() for r in v]
        recent = sum(1 for r in rows if r[1][:4].isdigit() and y0 <= int(r[1][:4]) <= y1)
        g = pace["regions"].setdefault(reg, [0, 0, 0])
        g[0] += len(rows); g[1] += recent; g[2] += 1
        pace["world"][0] += len(rows); pace["world"][1] += recent
    meta["pace"] = pace
    meta["regionOf"] = {k: regions.get(k, "Other") for k in meta["nat"]}
    os.makedirs(out, exist_ok=True)
    for old in glob.glob(os.path.join(out, "*.json")):
        if os.path.basename(old) in ("press.json", "auto.json", "upkeep.json", "archive.json", "place_names.json",
                                     "fi_bill_titles.json", "ejatlas_pa.json", "ejatlas_state.json"):   # kept by the weekly jobs
            continue
        os.remove(old)
    for iso3, d in by_country.items():
        # GitHub Pages (Jekyll) leaves out files whose names start with "_",
        # so the international list is written as GLOBAL.json (round nh17).
        fn = "GLOBAL" if iso3 == "_GLOBAL" else iso3
        json.dump(d, open(os.path.join(out, f"{fn}.json"), "w"), ensure_ascii=False, separators=(",", ":"))
    meta["jurisdictions"] = sum(1 for v in meta["nat"].values() if v[0]) + sum(1 for v in meta["sub"] if v[2]) + (1 if meta["global"] else 0)
    meta["all"] = len(meta["nat"]) + len(meta["sub"])
    json.dump(meta, open(os.path.join(out, "index.json"), "w"), ensure_ascii=False, separators=(",", ":"))
    print(meta["read"], "entries read;", meta["total"], "kept in", meta["jurisdictions"], "jurisdictions;", len(by_country), "files")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
