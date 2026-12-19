import json, urllib.request, urllib.parse
RID = "fac950c0-00d5-4ec1-a4d3-9cbebf98a305"
F = "reference_number,vendor_name,vendor_postal_code,description_en,contract_value,contract_date,country_of_vendor,owner_org,comments_en"
def page(org, off, q=None):
    p = {"resource_id": RID, "limit": 1000, "offset": off, "fields": F, "filters": json.dumps({"owner_org": org})}
    if q: p["q"] = q
    u = "https://open.canada.ca/data/en/api/3/action/datastore_search?" + urllib.parse.urlencode(p)
    return json.load(urllib.request.urlopen(u, timeout=180))["result"]
out = []
for org, q in [("csc-scc", None), ("cbsa-asfc", "detention"), ("pbc-clcc", None)]:
    off = 0
    while True:
        import time
        for _t in range(4):
            try: r = page(org, off, q); break
            except Exception as e: print("retry", e, flush=True); time.sleep(4)
        recs = r["records"]; out += recs; off += len(recs)
        print(org, r.get("total"), off, flush=True)
        if len(recs) < 1000: break
json.dump(out, open("ca_raw.json", "w"))
print(len(out))
