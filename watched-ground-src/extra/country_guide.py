#!/usr/bin/env python3
"""Country-by-country facts behind two parts of Watched Ground: the national ID and biometrics layer, and the
"what can be done here" guide. Writes ../../watched_ground_guide.json.gz (loaded by the page on demand).

    python3 watched-ground-src/extra/country_guide.py        (needs: openpyxl, pycountry, shapely)

Everything is read from files kept in raw/guide/ (each file records where and when it was fetched):
  ID4D-Global-Dataset-2021-Volume-3-Data.xlsx   World Bank ID4D Global Dataset 2021, Volume 3 (CC BY 3.0 IGO); every column is kept
  rti_rating.json                               Global Right to Information Rating, country table (Access Info Europe / Centre for Law and Democracy)
  cnil_data_protection_world.json               CNIL "Data protection around the world" map data (Licence Ouverte), without the shapes
  constitute_privacy.json, constitute_infoacc.json, constitute_all.json   Constitute Project: constitutions in force, by topic
  untc_iccpr_op1.json                           UN Treaty Collection: parties to the First Optional Protocol to the ICCPR
Three short lists are written out below with their sources: Council of Europe members, states under the
Inter-American Court, and parties to the African Court's Protocol.
Country shapes: Natural Earth 50m, through prep_extra.countries().
"""
import gzip, json, pathlib, re, sys, datetime
import openpyxl, pycountry

HERE = pathlib.Path(__file__).resolve().parent
G = HERE / "raw" / "guide"
sys.path.insert(0, str(HERE))

# Labels as printed in the World Bank's codebook (Dataset-Volume-3-Codebook.pdf), by column name.
IDLAB = {
 "country": "Country name", "country_code": "Country code", "region": "Region", "income": "Income level", "pop": "Population (2021 total)",
 "ID_system": "ID system name", "ID_credential": "Credential name", "ID_authority": "ID authority", "ID_home": "ID authority home institution",
 "ID_home_type": "ID authority home institution type", "ID_website": "ID authority website", "ID_CR_same": "ID and civil registration run by the same authority?",
 "CR_authority": "Civil registration authority", "CR_home": "Civil registration authority home institution", "CR_home_type": "Civil registration authority home institution type",
 "data_name_c": "Full name collected?", "data_dob_c": "Date of birth collected?", "data_sex_c": "Gender or sex collected?", "data_address_c": "Current address collected?",
 "data_nat_c": "Nationality or immigration status collected?", "data_marital_c": "Marital/civil status collected?", "data_race_c": "Race or ethnicity collected?",
 "data_religion_c": "Religion collected?", "data_blood_c": "Blood group collected?", "data_signature_c": "Written signature collected?",
 "data_bio_any": "Any biometrics collected?", "data_fp_c": "Fingerprints collected?", "data_iris_c": "Iris scans collected?", "data_face_c": "Face image collected?",
 "fp_total": "Number of fingerprints collected", "docs_BC_req": "Birth certificate required for registration?", "docs_MC_req": "Marriage certificate required for registration?",
 "docs_alt": "Alternative to documents available?", "docs_alt_dtl": "Details of alternative to documents", "any_dedup": "Any deduplication done?",
 "fp_dedup": "Fingerprints used for deduplication?", "iris_dedup": "Irises used for deduplication?", "face_dedup": "Face used for deduplication?",
 "mandatory": "Registration and/or credential mandatory?", "reg_mandatory": "Registration is mandatory?", "ID_mandatory": "Credential is mandatory?",
 "reg_eligible_age": "Registration eligible age", "reg_mandatory_age": "Registration mandatory age", "ID_eligible_age": "Credential eligible age",
 "ID_mandatory_age": "Credential mandatory age", "nonnat_eligible": "Non-nationals eligible to register", "nonnat_asylum_eligible": "Asylum seekers eligible to register",
 "nonnat_ref_eligible": "Refugees eligible to register", "nonnat_pr_eligible": "Permanent residents eligible to register", "IDfirst_free": "First credential free?",
 "IDfirst_amt": "First credential fee amount", "IDreplace_free": "Replacement credential free?", "IDreplace_amt": "Replacement credential fee amount",
 "subsidy": "Fee waivers/subsidies available?", "subsidy_dtl": "Details of waivers/subsidies", "BR_free": "Birth registration free?", "BR_amt": "Birth registration fee amount",
 "BCfirst_free": "First birth certificate free?", "BCfirst_amt": "First birth certificate fee amount", "BCreplace_free": "Replacement birth certificate free?",
 "BCreplace_amt": "Replacement birth certificate fee amount", "reg_fixed_total": "Fixed registration sites, total", "reg_fixed_dtl": "Details of fixed registration sites",
 "ID_number": "ID number", "ID_number_perm": "ID number is permanent?", "ID_number_digits": "Total digits in ID number", "ID_number_random": "ID number is random?",
 "ID_number_seq": "ID number includes sequential digits?", "ID_number_coded": "ID number includes coded digits?", "coded_dob": "(If coded) number signifies date of birth?",
 "coded_sex": "(If coded) number signifies gender/sex?", "coded_nat": "(If coded) number signifies nationality/citizenship status?", "coded_pob": "(If coded) number signifies place of birth?",
 "coded_res": "(If coded) number signifies place of residence?", "coded_reg": "(If coded) number signifies registration/issuance place and/or date?",
 "coded_other": "(If coded) other info coded, if any?", "ID_number_birth": "ID number assigned at birth?", "ID_number_BC": "ID number recorded on birth certificate?",
 "cred_material": "Credential material", "IDcard_barcode1d": "Credential has 1D barcode?", "IDcard_barcode2d": "Credential has 2D barcode?", "IDcard_chip": "Credential has chip?",
 "data_name_p": "Full name printed/visible?", "data_dob_p": "Date of birth printed/visible?", "data_sex_p": "Gender or sex printed/visible?",
 "data_address_p": "Current address printed/visible?", "data_nat_p": "Nationality or immigration status printed/visible?", "data_marital_p": "Marital/civil status printed/visible?",
 "data_race_p": "Race or ethnicity printed/visible?", "data_religion_p": "Religion printed/visible?", "data_blood_p": "Blood group printed/visible?",
 "data_signature_p": "Written signature printed/visible?", "data_ID_number_p": "ID number printed/visible?", "data_exp_p": "Expiration date printed/visible?",
 "fp_store": "Fingerprints stored on ID?", "iris_store": "Iris stored on ID?", "face_store": "Face stored on ID?",
 "fp_va": "Fingerprints used for verification/authentication?", "iris_va": "Irises used for verification/authentication?", "face_va": "Face used for verification/authentication?",
 "use_bank_a": "Credential accepted to open a deposit account?", "use_sim_a": "Credential accepted to activate a SIM card?",
 "use_social_a": "Credential accepted to register for social assistance?", "use_health_a": "Credential accepted to access public health care?",
 "use_bank_m": "Credential mandatory to open a deposit account?", "use_sim_m": "Credential mandatory to activate a SIM card?",
 "use_social_m": "Credential mandatory to register for social assistance?", "use_health_m": "Credential mandatory to access public health care?",
 "ID_number_govreg": "ID number used across multiple government databases to link records to an individual?", "db_electronic": "Database is electronic?",
 "db_ind_view": "Individuals can view their data in the database?", "IDcard_expire": "Credential expires?", "expire_yrsmaj": "Years credential is valid for (age of majority)",
 "expire_sr": "Credential expiration adjusted for seniors?", "expire_child": "Credential expiration adjusted for children?",
}

# Council of Europe: 46 member states, all party to the European Convention on Human Rights (https://www.coe.int/en/web/portal/46-members-states)
ECHR = "ALB AND ARM AUT AZE BEL BIH BGR HRV CYP CZE DNK EST FIN FRA GEO DEU GRC HUN ISL IRL ITA LVA LIE LTU LUX MLT MDA MCO MNE NLD MKD NOR POL PRT ROU SMR SRB SVK SVN ESP SWE CHE TUR UKR GBR".split()
# Inter-American Court of Human Rights: the twenty states it lists as having recognised its contentious jurisdiction (https://www.corteidh.or.cr/que_es_la_corte.cfm?lang=en)
IACHR = "ARG BRB BOL BRA CHL COL CRI DOM ECU SLV GTM HTI HND MEX NIC PAN PRY PER SUR URY".split()
# African Court on Human and Peoples' Rights: the 34 state parties in its Activity Report for 2024 (EX.CL/1574(XLVI), Table 1).
# Western Sahara (Sahrawi Arab Democratic Republic) is a party; it has no row in the other tables here.
AFC = "DZA BEN BFA COD BDI CMR TCD COG CIV COM GAB GMB GHA GNB KEN LBY LSO MDG MWI MLI MRT MUS MOZ NER NGA RWA ESH SEN ZAF TZA TGO TUN UGA ZMB".split()
# ...of which these seven let individuals and NGOs file directly (Article 34(6) declarations in force, Amnesty International, July 2026;
# Rwanda, Tanzania, Benin, Côte d'Ivoire and Tunisia withdrew theirs).
AFC_DIRECT = "BFA GMB GHA GNB MLI MWI NER".split()

FIX = {"bolivia": "BOL", "bolivia (plurinational state of)": "BOL", "venezuela": "VEN", "venezuela (bolivarian republic of)": "VEN", "iran": "IRN", "iran (islamic republic of)": "IRN",
 "south korea": "KOR", "republic of korea": "KOR", "korea, south": "KOR", "korea (republic of)": "KOR", "north korea": "PRK", "korea (democratic people's republic of)": "PRK",
 "democratic people's republic of korea": "PRK", "russia": "RUS", "russian federation": "RUS", "tanzania": "TZA", "united republic of tanzania": "TZA", "moldova": "MDA",
 "republic of moldova": "MDA", "syria": "SYR", "syrian arab republic": "SYR", "laos": "LAO", "lao people's democratic republic": "LAO", "vietnam": "VNM", "viet nam": "VNM",
 "ivory coast": "CIV", "cote d'ivoire": "CIV", "côte d'ivoire": "CIV", "cote divoire": "CIV", "cape verde": "CPV", "cabo verde": "CPV", "czech republic": "CZE", "czechia": "CZE",
 "macedonia": "MKD", "north macedonia": "MKD", "kosovo": "XKX", "turkey": "TUR", "türkiye": "TUR", "turkiye": "TUR", "swaziland": "SWZ", "eswatini": "SWZ", "east timor": "TLS",
 "timor-leste": "TLS", "timor leste": "TLS", "democratic republic of the congo": "COD", "congo (democratic republic of the)": "COD", "democratic republic of congo": "COD",
 "congo, democratic republic of the": "COD", "dr congo": "COD", "congo": "COG", "republic of the congo": "COG", "congo (republic of the)": "COG", "congo, republic of the": "COG",
 "the gambia": "GMB", "gambia": "GMB", "bahamas": "BHS", "the bahamas": "BHS", "netherlands (kingdom of the)": "NLD", "kingdom of the netherlands": "NLD", "netherlands": "NLD",
 "united states": "USA", "united states of america": "USA", "united kingdom": "GBR", "united kingdom of great britain and northern ireland": "GBR", "micronesia": "FSM",
 "federated states of micronesia": "FSM", "micronesia (federated states of)": "FSM", "st kitts and nevis": "KNA", "saint kitts and nevis": "KNA", "st. kitts and nevis": "KNA",
 "st lucia": "LCA", "saint lucia": "LCA", "st. lucia": "LCA", "st vincent and the grenadines": "VCT", "saint vincent and the grenadines": "VCT", "st. vincent and the grenadines": "VCT",
 "sao tome and principe": "STP", "são tomé and príncipe": "STP", "brunei": "BRN", "brunei darussalam": "BRN", "palestine": "PSE", "state of palestine": "PSE", "burma": "MMR",
 "myanmar": "MMR", "kyrgyz republic": "KGZ", "kyrgyzstan": "KGZ", "slovak republic": "SVK", "slovakia": "SVK", "taiwan": "TWN", "bosnia": "BIH", "bosnia and herzegovina": "BIH",
 "bosnia herzegovina": "BIH", "antigua": "ATG", "trinidad": "TTO", "guinea bissau": "GNB", "guinea-bissau": "GNB", "holy see": "VAT", "vatican": "VAT", "serbia": "SRB",
 "south sudan": "SSD", "sudan": "SDN", "niger": "NER", "nigeria": "NGA", "dominica": "DMA", "dominican republic": "DOM", "guinea": "GIN", "equatorial guinea": "GNQ",
 "cote d ivoire": "CIV", "iran islamic rep of": "IRN", "lao people s democratic republic": "LAO", "the former yugoslav republic of macedonia": "MKD",
 "micronesia fed states of": "FSM", "democratic people s republic of korea": "PRK", "philippines": "PHL", "marshall islands": "MHL", "comoros": "COM",
 "united arab emirates": "ARE", "somaliland": None,
 "papua new guinea": "PNG", "samoa": "WSM", "georgia": "GEO", "ireland": "IRL", "china": "CHN", "india": "IND", "oman": "OMN", "mali": "MLI", "korea": "KOR"}

def iso3(name):
    n = re.sub(r"\s+", " ", re.sub(r"[_]", " ", str(name))).strip()
    n = re.sub(r"\s*\d+(\s*,\s*\d+)*$", "", n).strip()          # UN treaty table footnote numbers
    n = re.sub(r",? the$", "", n, flags=re.I).strip()            # Constitute writes "Bahamas the"
    k = n.lower()
    if k in FIX: return FIX[k]
    try: return pycountry.countries.lookup(n).alpha_3
    except LookupError: pass
    try:
        r = pycountry.countries.search_fuzzy(n)
        if len(r) == 1: return r[0].alpha_3
    except LookupError: pass
    return None

def clean(v):
    if v is None: return ""
    if isinstance(v, float) and v == int(v): v = int(v)
    return re.sub(r"\s+", " ", str(v)).strip()

def main():
    miss = {}
    # ---- national ID systems: every column of the World Bank file
    ws = openpyxl.load_workbook(G / "ID4D-Global-Dataset-2021-Volume-3-Data.xlsx", read_only=True, data_only=True)["Country Data"]
    rows = list(ws.iter_rows(values_only=True))
    cols = [h for h in rows[0] if h]
    assert all(c in IDLAB for c in cols), [c for c in cols if c not in IDLAB]
    ids = {}
    for r in rows[1:]:
        if not r[0] or not r[1]: continue
        ids[clean(r[1])] = [clean(v) for v in r[:len(cols)]]
    names = {k: v[0] for k, v in ids.items()}
    # ---- remedies
    rem = {}
    def R(iso): return rem.setdefault(iso, {})
    rti = json.loads((G / "rti_rating.json").read_text())
    for x in rti["rows"]:
        iso = iso3(x["country"])
        if not iso: miss.setdefault("rti", []).append(x["country"]); continue
        R(iso)["rti"] = [x["year"], x["total"], x["rank"], x["law"], x["page"]]; names.setdefault(iso, x["country"])
    cn = json.loads((G / "cnil_data_protection_world.json").read_text())
    for code, name, lvl, site, addr, _ in cn["rows"]:
        c = pycountry.countries.get(alpha_2=code)
        iso = c.alpha_3 if c else {"XK": "XKX"}.get(code)
        if not iso: miss.setdefault("cnil", []).append(code + " " + name); continue
        R(iso)["dp"] = [lvl, site, (addr or "").split("\n")[0].strip()]; names.setdefault(iso, name)
    allc = {}
    for cid, country, title in json.loads((G / "constitute_all.json").read_text())["rows"]:
        iso = iso3(country)
        if iso: allc[iso] = [cid, title]
        else: miss.setdefault("constitute", []).append(country)
    for key, f in (("cp", "constitute_privacy.json"), ("ci", "constitute_infoacc.json")):
        for cid, country, title in json.loads((G / f).read_text())["rows"]:
            iso = iso3(country)
            if iso: R(iso)[key] = 1
    for iso, v in allc.items():
        R(iso)["con"] = v; R(iso).setdefault("cp", 0); R(iso).setdefault("ci", 0)
    for name, _, date in json.loads((G / "untc_iccpr_op1.json").read_text())["rows"]:
        if "[" in date or not re.search(r"\d{4}", date): continue      # square brackets: the state has since denounced the Protocol
        iso = iso3(name)
        if not iso: miss.setdefault("op1", []).append(name); continue
        R(iso)["op1"] = re.sub(r"\s+[a-zA-Z]$", "", date).strip()
    for iso in ECHR: R(iso)["ct"] = "echr"
    for iso in IACHR: R(iso)["ct"] = "iac"
    for iso in AFC:
        if iso in rem or iso in ids: R(iso)["ct"] = "afd" if iso in AFC_DIRECT else "afp"
    for iso in list(rem) + list(ids):
        if iso not in names:
            c = pycountry.countries.get(alpha_3=iso); names[iso] = c.name if c else iso
    # ---- shapes for every country named above
    import prep_extra
    want = sorted(set(rem) | set(ids))
    feats = prep_extra.countries(set(want) | {"KOS"})
    for f in feats:
        if f["properties"]["iso"] == "KOS": f["properties"]["iso"] = "XKX"
    have = {f["properties"]["iso"] for f in feats}
    out = {"made": datetime.date.today().isoformat(), "idcols": cols, "idlab": [IDLAB[c] for c in cols], "id": ids, "rem": rem, "names": names, "shapes": feats,
           "noshape": sorted(set(want) - have), "dplevels": cn["levels"], "dpupdated": cn["updated"]}
    p = HERE.parent.parent / "watched_ground_guide.json.gz"
    p.write_bytes(gzip.compress(json.dumps(out, ensure_ascii=False, separators=(",", ":")).encode("utf8"), 9))
    print("ID systems", len(ids), "| countries with guide facts", len(rem), "| shapes", len(feats), "| no shape", out["noshape"], "|", p.stat().st_size, "bytes")
    print("not matched to a country code:", miss)

if __name__ == "__main__":
    main()
