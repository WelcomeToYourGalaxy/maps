"""Adds the 'Planted, bought or captured' layers to infiltration.html (moved from wars_militaries_weapons.html). Run: python3 patch.py <infiltration.html> <wars_militaries_weapons.data.json>"""
import sys, json, re, os
path, datap = sys.argv[1], sys.argv[2]; here = os.path.dirname(os.path.abspath(__file__))
s = open(path, encoding="utf8").read(); js = open(os.path.join(here, "capture.js"), encoding="utf8").read()
byc = json.load(open(datap))["by_country"]
js = re.sub(r"/\*BYC\*/.*?/\*BYC\*/", lambda m: "/*BYC*/" + json.dumps(byc, ensure_ascii=False, separators=(",", ":")) + "/*BYC*/", js, count=1, flags=re.S)
block = "\n/*CAPTURE-BEGIN*/\n" + js + "\n/*CAPTURE-END*/\n"
if "/*CAPTURE-BEGIN*/" in s: s = re.sub(r"\n/\*CAPTURE-BEGIN\*/.*?/\*CAPTURE-END\*/\n", lambda m: block, s, count=1, flags=re.S)
else:
    a = 'info.innerHTML = "<h2>What the map shows</h2>'; assert s.count(a) == 1
    s = s.replace(a, block + a)
    a2 = 'info.innerHTML = "<h2>What the map shows</h2>'
    s = s.replace(a2, a2 + "\\n<p><b>Planted, bought or captured.</b> The panel at the top right also holds the case-by-case layers moved here from the Wars, Militaries and Weapons map: officials, lawmakers, judges and companies found working for, paid by or tied to someone else, each marked by what proves it; US foreign-agent registrations; firms barred by development banks; the UK sanctions list; and Polish office holders the communist secret police watched. Each is read from its file when ticked.</p>", 1)
open(path, "w", encoding="utf8").write(s); print("patched", path, round(len(s.encode()) / 1e6, 2), "MB")
