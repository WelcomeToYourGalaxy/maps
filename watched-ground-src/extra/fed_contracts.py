#!/usr/bin/env python3
"""US federal contract obligations to the surveillance companies with a written entry, from USAspending.gov.

    python3 watched-ground-src/extra/fed_contracts.py

For each company, USAspending's recipient search is asked for the names below; a recipient is kept only when its
registered name starts with one of them (so "LONELY MOUNTAIN PALANTIR ENTERPRISES" is not counted as Palantir).
Amounts are contract obligations (award types A to D) from 1 October 2007, the earliest date the search covers.
Paragon is limited to its US arm, "Paragon Solutions (US) Inc" (other firms share the name); Verint and Black Cube are
left out because the matching recipients could not be tied to the companies written up here.
Companies whose federal sales are mostly unrelated to surveillance (Microsoft, Google, Apple, Amazon, AT&T, Meta,
Motorola Solutions, NEC, Huawei, LexisNexis) are not looked up: a total for them would say nothing about surveillance.
Output: extra/raw/fed_contracts.json  {entity id: {"total": dollars, "names": [[recipient name, dollars], ...]}}
"""
import json, pathlib, time, urllib.request, datetime

OUT = pathlib.Path(__file__).resolve().parent / "raw" / "fed_contracts.json"
URL = "https://api.usaspending.gov/api/v2/search/spending_by_category/recipient/"
TERMS = {
 "flocksafety": ["FLOCK GROUP", "FLOCK SAFETY"], "axon": ["AXON ENTERPRISE"], "soundthinking": ["SOUNDTHINKING", "SHOTSPOTTER"],
 "clearviewai": ["CLEARVIEW AI"], "nso": ["NSO GROUP"], "paragon": ["PARAGON SOLUTIONS (US)"], "cellebriteco": ["CELLEBRITE"],
 "palantirco": ["PALANTIR"], "babel": ["BABEL STREET"], "fogds": ["FOG DATA SCIENCE"], "gravy": ["VENNTEL", "GRAVY ANALYTICS"],
 "securus": ["SECURUS TECHNOLOGIES"], "bi": ["BI INCORPORATED", "B.I. INCORPORATED", "B I INCORPORATED"], "drnco": ["VIGILANT SOLUTIONS", "DIGITAL RECOGNITION NETWORK"],
 "kochavaco": ["KOCHAVA"], "sandvineco": ["SANDVINE"], "hackingteamco": ["HACKING TEAM"], "finfisherco": ["FINFISHER"],
 "idemia": ["IDEMIA"], "pss": ["PERSISTENT SURVEILLANCE SYSTEMS"], "shadowdragonco": ["SHADOWDRAGON", "SHADOW DRAGON"],
 "dataminrco": ["DATAMINR"], "cognyteco": ["COGNYTE"], "djico": ["DJI ", "SZ DJI"],
 "hik": ["HIKVISION", "DAHUA"], "intellexa": ["INTELLEXA"], "candiruco": ["CANDIRU"], "geedge": ["GEEDGE"], "watrixco": ["WATRIX"],
 "inqtel": ["IN-Q-TEL"],
}
END = datetime.date.today().isoformat()

def ask(term):
    out, page = [], 1
    while True:
        body = {"filters": {"recipient_search_text": [term.strip()], "time_period": [{"start_date": "2007-10-01", "end_date": END}],
                            "award_type_codes": ["A", "B", "C", "D"]}, "limit": 100, "page": page}
        req = urllib.request.Request(URL, data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "User-Agent": "watched-ground/1.0"})
        for a in range(4):
            try:
                with urllib.request.urlopen(req, timeout=90) as r: j = json.load(r); break
            except Exception as ex:
                if a == 3: raise
                time.sleep(5 * (a + 1))
        out += j["results"]
        if not j["page_metadata"].get("hasNext"): return out
        page += 1

def main():
    res = {}
    for eid, terms in TERMS.items():
        names = {}
        for t in terms:
            for r in ask(t):
                nm = (r.get("name") or "").upper()
                if nm.startswith(t) and r.get("amount"):
                    names[(r["name"], r.get("uei") or r.get("recipient_id"))] = r["amount"]
        rows = sorted(([k[0], round(v)] for k, v in names.items()), key=lambda x: -x[1])
        res[eid] = {"total": sum(x[1] for x in rows), "names": rows}
        print(eid, res[eid]["total"], [x[0] for x in rows][:8], flush=True)
    OUT.write_text(json.dumps({"asof": END, "from": "2007-10-01", "rows": res}, indent=0))

if __name__ == "__main__":
    main()
