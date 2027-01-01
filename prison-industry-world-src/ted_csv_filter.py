import csv, sys, io, re, json, zipfile
sys.path.insert(0, "/home/claude/glob")
csv.field_size_limit(10**9)
STRICT = re.compile(r"(?<![a-zà-ž])prison|penitentiar|p[eé]nitentiaire|penitenziari|penitenciar|prisiona|justizvollzug|justizanstalt|strafvollzug|\bjva\b|gevangenis|justiti[eë]le inrichting|(?<![a-zà-ž])wi[eę]zien|zak[lł]ad karny|areszt [sś]ledczy|v[eě]ze[nň]|(?<![a-zà-ž])v[aä]zen|v[ýy]kon[ue]? trestu|b[üu]ntet[eé]s.v[eé]grehajt|b[öo]rt[öo]n|fegyh[aá]z|затвор|наказанията|φυλακ|κρ[αά]τησης|σωφρονιστ|kaznionic|\bzatvor(?:a|u|i|e|om|ima|sk\w*|enik\w*)?\b|kazenskih sankcij|prestajanje kazni|kal[eė]jim|pataisos|ieslodz[iī]juma|cietum|vangla|rikosseuraamus|vankila|kriminalv[aå]rd|kriminalforsorg|kriminalomsorg|f[æa]ngsel|fengsel|correctional|probation|reclusione|circondariale|maison d.arr|trabajo penitenciario|reinser[cç][aã]o|\bhmp (?!20\d\d)[a-z]{4,}|hm prison|national offender management|noms\b|youth justice board|immigration removal", re.I)
STRICT_T = re.compile(r"(?<![a-zà-ž])prison|penitentiar|p[eé]nitentiaire|penitenziari|penitenciari|justizvollzug|gevangenis|(?<![a-zà-ž])wi[eę]zien|zak[lł]ad karny|areszt [sś]ledczy|(?<![a-zà-ž])v[eě]znic|(?<![a-zà-ž])v[aä]znic|b[öo]rt[öo]n|fegyh[aá]z|затвор|φυλακ|kaznionic|\bzatvor(?:a|u|i|e|om|ima|sk\w*|enik\w*)?\b|kal[eė]jim|cietum|vangla|vankila|f[äa]ngelse|f[æa]ngsel|fengsel|kriminalv[aå]rd|\bhmp (?!20\d\d)[a-z]{4,}|immigration removal centre|young offender", re.I)
keep = []
for y in sys.argv[1:]:
    z = zipfile.ZipFile(y + ".zip"); fn = z.namelist()[0]
    with z.open(fn) as f:
        rd = csv.DictReader(io.TextIOWrapper(f, encoding="utf-8", errors="ignore"))
        n = 0
        for r in rd:
            if r.get("CANCELLED") == "1": continue
            if not (STRICT.search(r.get("CAE_NAME") or "") or STRICT_T.search(r.get("TITLE") or "")): continue
            if not r.get("WIN_NAME"): continue
            m = re.search(r"NOTICE:(\d+-\d{4})", r.get("TED_NOTICE_URL") or "")
            keep.append({k: r.get(k) for k in ["CAE_NAME", "CAE_TOWN", "CAE_POSTAL_CODE", "ISO_COUNTRY_CODE", "CPV", "TITLE", "DT_DISPATCH", "AWARD_VALUE_EURO", "VALUE_EURO", "WIN_NAME", "WIN_TOWN", "WIN_POSTAL_CODE", "WIN_COUNTRY_CODE"]} | {"pn": m.group(1) if m else ""})
            n += 1
        print(y, n, flush=True)
json.dump(keep, open("old_rows.json", "w"), ensure_ascii=False)
print("total", len(keep))
