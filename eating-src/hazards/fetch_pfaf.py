#!/usr/bin/env python3
"""Fetch the "Known Hazards" note from Plants For A Future for every plant on the page that carries a warning.

    python3 eating-src/hazards/fetch_pfaf.py slavery_pain_death_free_eating.html RAWDIR

Saves each page's hazard note (plain text) to RAWDIR/pfaf_hazards.json {binomial: text, or "" when the page has none}.
Skips names already there, so it can be stopped and run again. The raw notes stay out of the repo; make_hazards.py
turns them into short lists of what is named (toxins, parts, conditions) for the page."""
import json, os, re, sys, time, html, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
page, raw = sys.argv[1], sys.argv[2]
out_p = os.path.join(raw, "pfaf_hazards.json")
s = open(page, encoding="utf8").read()
data = json.loads(next(l for l in s.split("\n") if l.startswith("const DATA = "))[len("const DATA = "):].rstrip().rstrip(";"))
want = set()
for r in data:
    if r[8] and r[2] in "ABCDEFGHIJKLMN":
        m = re.match(r"^([A-Z][a-z-]+)\s+(?:[x×]\s*)?([a-z][a-z-]+)", r[1] or "")
        if m and m.group(2) not in ("sp", "spp", "var", "subsp"): want.add(m.group(1) + " " + m.group(2))
done = json.load(open(out_p)) if os.path.exists(out_p) else {}
todo = sorted(want - set(done)); print(len(want), "names,", len(todo), "to fetch", flush=True)
def one(nm):
    u = "https://pfaf.org/user/Plant.aspx?LatinName=" + urllib.parse.quote_plus(nm)
    for t in range(4):
        try:
            h = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "welcometoyourgalaxy-eating-page/1.0"}), timeout=40).read().decode("utf8", "replace")
            m = re.search(r'id="ContentPlaceHolder1_lblKnownHazards"[^>]*>(.*?)</span>', h, re.S)
            return nm, html.unescape(re.sub(r"<[^>]+>", " ", m.group(1))).strip() if m else ""
        except Exception:
            time.sleep(3 * (t + 1))
    return nm, None
n = 0
with ThreadPoolExecutor(4) as ex:
    for nm, txt in ex.map(one, todo):
        if txt is not None: done[nm] = re.sub(r"\s+", " ", txt)
        n += 1
        if n % 100 == 0: json.dump(done, open(out_p, "w")); print(n, flush=True)
json.dump(done, open(out_p, "w"), sort_keys=True); print("done", len(done))
