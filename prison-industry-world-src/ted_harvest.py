import json, time, sys
from tedcount import q
TERMS = ["Justizvollzugsanstalt","Justizvollzug","Justizanstalt","Strafvollzug","Gefängnis","Jugendarrest",
 "pénitentiaire","penitentiaire","maison d'arrêt","Penitentiair",
 "penitenziari","penitenziaria","casa circondariale","casa di reclusione",
 "penitenciari","penitenciario","Instituciones Penitenciarias","Centro Penitenciario","Execució Penal",
 "prisionais","prisional",
 "Justitiële Inrichtingen","gevangenis",
 "Służba Więzienna","Zakład Karny","Areszt Śledczy","więzien",
 "Vězeňská služba","Věznice","Väzenstv","väzenskej","Ústav na výkon trestu",
 "Büntetés-végrehajtás","bv. intézet","Börtön","Fegyház",
 "Penitenciar","penitenciarelor",
 "затвор","Изпълнение на наказанията",
 "φυλακ","Κατάστημα Κράτησης","σωφρονιστικ",
 "Kaznionica","Zatvor","zatvorsk","Uprava za zatvorski",
 "izvrševanje kazenskih sankcij","prestajanje kazni",
 "Kalėjimų","pataisos namai","Kalėjim",
 "Ieslodzījuma","cietums",
 "Vangla","Vanglateenistus",
 "Rikosseuraamuslaitos","vankila",
 "Kriminalvården","anstalten",
 "Kriminalforsorgen","fængsel",
 "Kriminalomsorgen","fengsel",
 "Irish Prison Service","Prison","Correctional","penitentiary","Probation","Bewährungshilfe","Service pénitentiaire","Correctional Services Agency"]
FIELDS = ["publication-number","publication-date","buyer-country","organisation-name-buyer","organisation-city-buyer","notice-title","classification-cpv",
 "total-value","total-value-cur","organisation-name-tenderer","organisation-city-tenderer","organisation-country-tenderer","organisation-post-code-tenderer",
 "winner-country","winner-city","winner-post-code","winner-identifier"]
out = {}
for t in TERMS:
    page = 1; got = 0
    while True:
        try:
            d = q(f'buyer-name ~ "{t}" AND form-type = result AND publication-date >= 20221101', FIELDS, 250, page)
        except Exception as e:
            print(t, page, 'ERR', e, flush=True); time.sleep(5)
            try: d = q(f'buyer-name ~ "{t}" AND form-type = result AND publication-date >= 20221101', FIELDS, 250, page)
            except Exception as e2: print('skip', t, page); break
        ns = d.get('notices', [])
        for n in ns:
            n.pop('links', None); n['_term'] = out.get(n['publication-number'], {}).get('_term', t)
            out[n['publication-number']] = n
        got += len(ns)
        if len(ns) < 250 or page * 250 >= min(d.get('totalNoticeCount', 0), 15000): break
        page += 1
    print(t, d.get('totalNoticeCount'), got, len(out), flush=True)
json.dump(out, open('ted_raw.json', 'w'), ensure_ascii=False)
print('total', len(out))
