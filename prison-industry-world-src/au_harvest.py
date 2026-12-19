import json, urllib.request, re, time, datetime as dt, os
from concurrent.futures import ThreadPoolExecutor
REL = re.compile(r"detention|detainee|immigration detention|correctional|prison|custod|regional processing|christmas island|villawood|nauru|manus|transit accommodation|alternative place of detention", re.I)
AG = re.compile(r"home affairs|immigration and border protection|immigration and citizenship|australian border force", re.I)
def months():
    d = dt.date(2016, 1, 1)
    while d < dt.date(2026, 12, 19):
        e = (d.replace(day=28) + dt.timedelta(days=4)).replace(day=1)
        yield d, min(e, dt.date(2026, 12, 19)); d = e
def run(win):
    a, b = win; fn = f"m_{a}.json"
    if os.path.exists(fn): return fn, -1
    url = f"https://api.tenders.gov.au/ocds/findByDates/contractPublished/{a}T00:00:00Z/{b}T00:00:00Z"; keep = []; n = 0
    while url:
        for t in range(4):
            try: d = json.load(urllib.request.urlopen(url, timeout=45)); break
            except Exception: time.sleep(5)
        else: break
        for r in d.get("releases", []):
            n += 1
            pe = [p for p in r.get("parties", []) if "procuringEntity" in p.get("roles", [])]
            pen = pe[0]["name"] if pe else ""
            txt = " ".join((c.get("description") or "") + " " + (c.get("title") or "") for c in r.get("contracts", []))
            if REL.search(txt) or (AG.search(pen) and REL.search(txt + " " + pen)) or re.search(r"correctional|corrective|prison|justice and community safety", pen, re.I):
                keep.append(r)
        url = (d.get("links") or {}).get("next")
        if not d.get("releases"): break
    json.dump(keep, open(fn, "w")); return fn, n
with ThreadPoolExecutor(4) as ex:
    for fn, n in ex.map(run, list(months())): print(fn, n, flush=True)
