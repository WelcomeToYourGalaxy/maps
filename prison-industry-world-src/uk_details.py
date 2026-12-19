import json, os, re, urllib.request, time
from concurrent.futures import ThreadPoolExecutor
items = json.load(open("uk_items.json"))
det = json.load(open("uk_awards.json")) if os.path.exists("uk_awards.json") else {}
UKREL = re.compile(r"prison|\bhmp\b|\byoi\b|probation|offender|custod|detain|detention|removal centre|secure training|electronic monitoring|escort|approved premises|resettlement|hmpps", re.I)
todo = [nid for nid, it in items.items() if nid not in det and (re.search(r"prison|probation|youth custody|hmpps", it.get("organisationName") or "", re.I) or UKREL.search((it.get("title") or "") + " " + (it.get("description") or "")))]
print("todo", len(todo), flush=True)
def get(nid):
    for t in range(3):
        try: return nid, json.load(urllib.request.urlopen(f"https://www.contractsfinder.service.gov.uk/api/rest/2/get_published_notice/json/{nid}", timeout=40)).get("awards")
        except Exception: time.sleep(2)
    return nid, None
with ThreadPoolExecutor(8) as ex:
    for i, (nid, aw) in enumerate(ex.map(get, todo)):
        if aw is not None: det[nid] = aw
        if i % 250 == 0: print(i, flush=True); json.dump(det, open("uk_awards.json", "w"))
json.dump(det, open("uk_awards.json", "w")); print("done", len(det))
