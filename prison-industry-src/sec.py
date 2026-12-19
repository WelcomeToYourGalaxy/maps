import json, urllib.request, re, time
UA = {"User-Agent": "WelcomeToYourGalaxy maps research contact@welcometoyourgalaxy.com"}
R = json.load(open("/home/claude/wr/records.json")); web = json.load(open("web.json"))
tk = json.load(urllib.request.urlopen(urllib.request.Request("https://www.sec.gov/files/company_tickers_exchange.json", headers=UA)))
idx = {row[2].upper(): row[0] for row in tk["data"]}
import os
out = json.load(open("sec.json")) if os.path.exists("sec.json") else {}
for r in R:
    if web.get(r["id"]) or not r["ticker"] or r["id"] in out: continue
    m = re.match(r"^(NYSE|NASDAQ|NYSEAMERICAN|AMEX|NYSE ?MKT|OTC\w*|NYSEARCA)\s*:\s*([A-Z.\-]+)", r["ticker"].upper())
    if not m: continue
    cik = idx.get(m.group(2).replace(".", "-")) or idx.get(m.group(2))
    if not cik: continue
    try:
        d = json.load(urllib.request.urlopen(urllib.request.Request(f"https://data.sec.gov/submissions/CIK{int(cik):010d}.json", headers=UA), timeout=30))
    except Exception as e: print("err", r["name"], e); continue
    b = (d.get("addresses") or {}).get("business") or {}
    if b.get("stateOrCountry") and b.get("zipCode"):
        out[r["id"]] = {"a": b.get("street1"), "city": b.get("city"), "st": b.get("stateOrCountry"), "zip": (b.get("zipCode") or "")[:5], "url": f"https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK={int(cik)}", "cc": b.get("stateOrCountryDescription")}
    time.sleep(0.7)
json.dump(out, open("sec.json", "w")); print(len(out))
