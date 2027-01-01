# -*- coding: utf-8 -*-
"""What the place words and codes of the UFO catalogues mean: region("ENGL") -> {("GB", "")}. A word can have two meanings, such as NT, and the caller settles it."""
import re, unicodedata
import pycountry
def key(s):
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\(.*?\)", " ", s); s = re.sub(r"['`]", "", s); s = re.sub(r"[^a-z0-9]+", " ", s).strip()
    s = re.sub(r"^(st|saint|ste) ", "st ", s); s = re.sub(r"^mt ", "mount ", s); return re.sub(r"^ft ", "fort ", s)
M = {}
def put(names, *v):
    for n in names.split("|"): M.setdefault(key(n), set()).update(v)
STATE = {s.code[3:]: s.name for s in pycountry.subdivisions.get(country_code="US")}; PROV = {s.code[3:]: s.name for s in pycountry.subdivisions.get(country_code="CA")}
TWO = {}                                                       # two-letter codes, read differently by each catalogue
for c, n in STATE.items(): TWO[c] = ("US", c); put(n, ("US", c))
for c, n in PROV.items(): TWO.setdefault(c, ("CA", c)); put(n, ("CA", c))
for a, c in {"ALA": "AL", "ARIZ": "AZ", "ARK": "AR", "CALIF": "CA", "COLO": "CO", "CONN": "CT", "DEL": "DE", "FLA": "FL", "ILL": "IL", "IND": "IN", "KAN": "KS", "KANS": "KS", "MASS": "MA", "MICH": "MI", "MINN": "MN", "MISS": "MS", "MONT": "MT", "NEB": "NE", "NEBR": "NE", "NEV": "NV", "N.H.": "NH", "N.J.": "NJ", "N.M.": "NM", "N MEX": "NM", "N.Y.": "NY", "N.C.": "NC", "N.D.": "ND", "N DAK": "ND", "OKLA": "OK", "ORE": "OR", "OREG": "OR", "PENN": "PA", "PENNA": "PA", "R.I.": "RI", "S.C.": "SC", "S.D.": "SD", "S DAK": "SD", "TENN": "TN", "TEX": "TX", "WASH": "WA", "W.VA": "WV", "WVA": "WV", "W VIRGINIA": "WV", "WISC": "WI", "WIS": "WI", "WYO": "WY", "D.C.": "DC", "WASHINGTON DC": "DC", "WASHINGTON D.C.": "DC"}.items(): put(a, ("US", c))
for a, c in {"ONT": "ON", "QUE": "QC", "QBC": "QC", "QB": "QC", "ALTA": "AB", "SASK": "SK", "SSK": "SK", "MAN": "MB", "MANIT": "MB", "MBA": "MB", "NFLD": "NL", "NFL": "NL", "NF": "NL", "NEWFOUNDLAND": "NL", "LAB": "NL", "LABRADOR": "NL", "N.S.": "NS", "N.B.": "NB", "B.C.": "BC", "PEI": "PE", "YK": "YT", "YKN": "YT", "YUKON": "YT", "YUKON TERRITORY": "YT", "NWT": "NT", "NUV": "NU"}.items(): put(a, ("CA", c))
for a, c in {"NSW": "NSW", "NEW SOUTH WALES": "NSW", "QLD": "QLD", "QUEENSLAND": "QLD", "VIC": "VIC", "VCT": "VIC", "SAU": "SA", "SOUTH AUSTRALIA": "SA", "SOUTH AUSTR": "SA", "SOUTH AUST": "SA", "SOUTH AUS": "SA", "WAU": "WA", "WESTERN AUSTRALIA": "WA", "WEST AUSTRALIA": "WA", "WEST AUSTR": "WA", "WEST AUS": "WA", "WEST AUST": "WA", "TAS": "TAS", "TASMANIA": "TAS", "TASM": "TAS", "ACT": "ACT", "NORTHERN TERRITORY": "NT"}.items(): put(a, ("AU", c))
put("VICTORIA", ("AU", "VIC"), ("CA", "BC"))
for c in pycountry.countries:
    for n in {c.name, getattr(c, "common_name", c.name), c.name.split(",")[0]}: put(n, (c.alpha_2, ""))
    put(c.alpha_3, (c.alpha_2, ""))
M[key("Georgia")] = {("US", "GA"), ("GE", "")}; M["ind"] = {("US", "IN"), ("IN", "")}; M["can"] = {("CA", "")}; M["niger"] = {("NE", "")}; M["korea"] = {("KR", ""), ("KP", "")}; M["congo"] = {("CD", ""), ("CG", "")}; M["per"] = {("PE", "")}
M["can"] = {("CA", "")}; M["mar"] = {("MA", "")}; M["col"] = {("CO", "")}; M["guinea"] = {("GN", "")}; M["ant"] = set()
for a, c in {"UK|ENGLAND|SCOTLAND|WALES|ENGL|ENG|GREAT BRITAIN|BRITAIN|GBR|NI|NORTHERN IRELAND|NORTH IREL|SCOT|SCT|NORTH WALES|SOUTH WALES|U.K.": "GB", "USA|U.S.A.|U.S.": "US", "RUSSIA|RUS|USSR|SOVIET UNION": "RU", "BRZ|BRAS|BRASIL": "BR", "ITL|IT": "IT", "GERM|GER|WEST GERMANY|EAST GERMANY|HOL GERMANY|BAVARIA": "DE", "SWD": "SE", "SWZ|SUI|SWITZ|SWZL": "CH", "RSA|SAF|S. AFRICA|SOUTH AFR": "ZA", "JP|JAPON|OKINAWA|WESTERN JAPAN": "JP", "VNZ|VNZL|VENEZULA|VENEZUELA": "VE", "FINL": "FI", "CHI": "CL", "SPN|SP": "ES", "AUST|AUSTR|AU|AUS": "AU", "DEN": "DK", "POR|PORT|PORTGL|PRT|AZO|AZORES|MADEIRA ISLANDS": "PT", "CNI|CANARY ISLANDS": "ES",
  "NED|HOL|HOLLAND|NETH|NETHL": "NL", "IREL|EIRE": "IE", "ICEL": "IS", "NORW|NRWY": "NO", "ROMN|ROMANIA": "RO", "GRE|GRC": "GR", "TURK|TURKEY": "TR", "HUNG": "HU", "BULG|BUL": "BG", "LITH": "LT", "CZK|CZE|CZECHOSLOVAKIA|CZECH REPUBLIC": "CZ", "YUG|YUGO|YUGOSLAVIA|SER|SERBIA": "RS", "CRO": "HR", "SLO": "SI", "SLK": "SK", "KOS": "XK", "MAC": "MK", "LAT": "LV", "BOS|BOSNIA": "BA", "MON": "ME", "ALG": "DZ", "MOR|MAROC|FR. MOROCCO|FRENCH MOROCCO": "MA", "LBA": "LY", "ZIM|ZIMB|RHODESIA|RHOD|RHD": "ZW", "ZAM|NORTH RHODESIA": "ZM", "ANG": "AO", "TAN": "TZ", "NIG": "NG", "MAD": "MG", "REU|REUNION": "RE", "CIV|IVORY COAST": "CI", "BOT": "BW", "CHA": "TD", "GAM": "GM", "MRS": "MH",
  "URU|URUG|URG|URAGUAY": "UY", "PAR": "PY", "BLV": "BO", "GUAT|GUA": "GT", "HON": "HN", "NCA": "NI", "CRC|C.RICA": "CR", "DOM.REP|DOMINICAN REP": "DO", "TRI": "TT", "BAH": "BS", "BER": "BM", "PHI": "PH", "MAL|MLYS": "MY", "INA": "ID", "VIE|VIETNAM": "VN", "THA": "TH", "TPE|TAIWAN": "TW", "SRI": "LK", "BRM|BURMA": "MM", "CAM": "KH", "MGL": "MN", "NEP": "NP", "IRN|IRAN": "IR", "KSA": "SA", "KUW": "KW", "UAE": "AE", "LEB": "LB", "SYR|SYRIA": "SY", "PNG|NEW GUINEA|PAPUA-NG": "PG", "FIJ": "FJ", "SOL": "SB", "TAHITI|FNC": "PF", "KAZAK|KAZAKH": "KZ", "UZBEK": "UZ", "KIRGHIZ|KYR": "KG", "BELORUS": "BY", "GEORGIAN SSR|GEO": "GE", "NORTH KOREA": "KP", "SOUTH KOREA": "KR", "BOLIVIA": "BO", "TANZANIA": "TZ", "MOLDOVA|MLD": "MD", "LAOS": "LA", "BRUNEI": "BN", "ISRL": "IL", "MIC": "FM", "GUM": "GU", "ISV": "VI", "MLT": "MT", "GRL": "GL", "CORSICA": "FR", "SARDINIA|SICILY": "IT", "TIBET|TIB": "CN", "ROM": "RO", "LIT": "LT", "BRU": "BN", "HAI": "HT", "NGR": "NG", "GDL": "GP", "FGU|FRP": "GF", "BUR": "BF", "TOG": "TG", "TAJ": "TJ", "TUK": "TM", "SUD": "SD", "BAN": "BD", "SIN": "SG", "LES": "LS", "BAR": "BB", "BVI": "VG", "EGU": "SV", "MAW": "MW", "VAN": "VU", "OMA": "OM", "MAU": "MU", "MX": "MX", "AND": "AD", "CMR": "CM", "CAF": "CF", "CGO": "CD", "BLZ": "BZ", "ESA": "SV", "NMI": "MP"}.items():
    for n in a.split("|"): M[key(n)] = {(c, "")}
M["uk"] = {("GB", "")}; M["an"] = set(); M["kor"] = M["korea"]
for c in "WILTS KENT LANCS DERBYSHIRE HAMPS NORFOLK SUFFOLK NOTTS STAFFS LEICS SHROPS OXFORDS DORSET DEVON CHESHIRE SOMERSET HUMBERSIDE CORNWALL GLOUCS SURREY SUSSEX LINCS HERTFS BEDFORDS YORKS BERKS HAMPSHIRE CUMBRIA NORTHAMPS LANCASHIRE MERSEYSIDE STAFFORDS WARWICKSHIRE WILTSHIRE ESSEX HERTFORDSHIRE YORKSHIRE AVON BUCKS LINCOLNSHIRE".split(): M.setdefault(c.lower(), {("GB", "")})
for c in ("west yorks", "north yorks", "south yorks", "west sussex", "east sussex", "west midlands", "greater manchester"): M[c] = {("GB", "")}
SEA = {"P", "A", "GM", "PG", "M", "I", "CS", "SJ", "CB", "N", "EC", "BS", "IS", "AA", "FE", "XX", "W", "LUN", "AFR", "EUR", "US"}   # seas, Antarctica, space and whole continents in UFOCAT
def region(s, source=""):
    """the (country, state) pairs the word can mean; state is filled for the US, Canada and Australia"""
    s = str(s or "").strip().strip("."); k = key(s)
    if not k or k in ("null", "none"): return set()
    if re.fullmatch("[A-Za-z]{2}", s) and s.upper() == s:
        if source == "UPDB": return {(s, "")}
        if source == "UFOCAT" and s in SEA: return set()
        if source == "UFO-search":                             # Hatch writes CH for China, FR and SP for countries, and state codes otherwise
            x = {"CH": "CN", "FR": "FR", "SP": "ES", "DK": "DK", "NZ": "NZ", "UK": "GB", "AU": "AU", "MX": "MX", "JP": "JP", "US": "US", "IT": "IT", "RS": "BR", "QB": None}.get(s)
            if x: return {(x, "")}
        if s == "NI" and source == "UFOCAT": return {("GB", "")}
        if s == "NT": return {("CA", "NT"), ("AU", "NT")}
        if s == "NF": return {("CA", "NL")}
        if s in TWO: return {TWO[s]}
    if k in M: return M[k]
    if re.fullmatch("[A-Z]{2}", s) and pycountry.countries.get(alpha_2=s): return {(s, "")}
    return set()
