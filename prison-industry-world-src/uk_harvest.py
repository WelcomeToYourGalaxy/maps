import json, urllib.request, time, re
def post(body):
    r = urllib.request.Request("https://www.contractsfinder.service.gov.uk/api/rest/2/search_notices/json", data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(r, timeout=60))
KW = ["prison", "HMP", "HMPPS", "probation", "young offender", "YOI", "immigration removal centre", "immigration detention", "short term holding facility",
      "secure training centre", "electronic monitoring", "prisoner escort", "custody", "offender", "resettlement", "rehabilitation services", "approved premises", "detainee", "prisoners"]
BUY = re.compile(r"justice|prison|probation|youth custody|home office|offender", re.I)
import os
items = json.load(open("uk_items.json")) if os.path.exists("uk_items.json") else {}
for k in KW:
    for yr in range(2015, 2027):
        body = {"searchCriteria": {"types": ["Contract"], "statuses": ["Awarded"], "keyword": k, "publishedFrom": f"{yr}-01-01", "publishedTo": f"{yr}-12-31"}, "size": 1000}
        for t in range(3):
            try: d = post(body); break
            except Exception as e: print("retry", k, yr, e, flush=True); time.sleep(5)
        else: continue
        n = 0
        for x in d.get("noticeList", []):
            it = x["item"]
            if BUY.search(it.get("organisationName") or ""):
                items[it["id"]] = it; n += 1
        if d.get("hitCount", 0) > 1000: print("CAPPED", k, yr, d["hitCount"], flush=True)
    print(k, len(items), flush=True)
    json.dump(items, open("uk_items.json", "w"))
json.dump(items, open("uk_items.json", "w"))
# details for supplier addresses
det = {}
for i, nid in enumerate(items):
    for t in range(3):
        try:
            det[nid] = json.load(urllib.request.urlopen(f"https://www.contractsfinder.service.gov.uk/api/rest/2/get_published_notice/json/{nid}", timeout=60)).get("awards"); break
        except Exception as e: time.sleep(3)
    if i % 200 == 0: print("detail", i, len(items), flush=True)
json.dump(det, open("uk_awards.json", "w"))
print("done", len(items), len(det))
