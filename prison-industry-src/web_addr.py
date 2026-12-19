import json, re, os, ssl, urllib.request, html
from concurrent.futures import ThreadPoolExecutor
R = json.load(open("/home/claude/wr/records.json"))
ST = {"Alabama":"AL","Alaska":"AK","Arizona":"AZ","Arkansas":"AR","California":"CA","Colorado":"CO","Connecticut":"CT","Delaware":"DE","District of Columbia":"DC","Washington, D.C.":"DC","Florida":"FL","Georgia":"GA","Hawaii":"HI","Idaho":"ID","Illinois":"IL","Indiana":"IN","Iowa":"IA","Kansas":"KS","Kentucky":"KY","Louisiana":"LA","Maine":"ME","Maryland":"MD","Massachusetts":"MA","Michigan":"MI","Minnesota":"MN","Mississippi":"MS","Missouri":"MO","Montana":"MT","Nebraska":"NE","Nevada":"NV","New Hampshire":"NH","New Jersey":"NJ","New Mexico":"NM","New York":"NY","North Carolina":"NC","North Dakota":"ND","Ohio":"OH","Oklahoma":"OK","Oregon":"OR","Pennsylvania":"PA","Rhode Island":"RI","South Carolina":"SC","South Dakota":"SD","Tennessee":"TN","Texas":"TX","Utah":"UT","Vermont":"VT","Virginia":"VA","Washington":"WA","West Virginia":"WV","Wisconsin":"WI","Wyoming":"WY","Puerto Rico":"PR"}
NAMES = {v: k for k, v in ST.items() if k != "Washington, D.C."}
STRE = "|".join(sorted(set(ST.values()))) + "|" + "|".join(re.escape(n) for n in NAMES.values())
ADDR = re.compile(r"(\d{1,6}[A-Za-z]?\s+[^,<>|\n]{2,60}?(?:,\s*(?:Suite|Ste\.?|Unit|#|Bldg\.?|Building|Floor|Fl\.?)\s*[\w-]+)?)[,\s]+([A-Za-z][A-Za-z .'-]{1,35}),?\s+(" + STRE + r")\.?,?\s+(\d{5})(?:-\d{4})?\b")
ctx = ssl.create_default_context(); ctx.check_hostname = False; ctx.verify_mode = ssl.CERT_NONE
def fetch(u):
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (compatible; WTYG-map-research/1.0)"})
        with urllib.request.urlopen(req, timeout=15, context=ctx) as r:
            b = r.read(1500000)
            return b.decode(r.headers.get_content_charset() or "utf-8", "ignore")
    except Exception:
        return ""
def text(h):
    h = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", h)
    h = re.sub(r"(?i)<br\s*/?>|</(p|div|li|span|td|address|h\d)>", ", ", h)
    h = re.sub(r"<[^>]+>", " ", h); h = html.unescape(h)
    return re.sub(r"[ \t\r\f\v\xa0]+", " ", h)
out = json.load(open("web.json")) if os.path.exists("web.json") else {}
def one(r):
    st = ST.get((r["state"] or "").strip()); w = (r["website"] or "").strip()
    if not st or not w: return r["id"], None
    base = w if w.startswith("http") else "http://" + w
    base = base.rstrip("/")
    for path in ["", "/contact", "/contact-us", "/about", "/about-us", "/locations"]:
        t = text(fetch(base + path))
        if not t: 
            if path == "": break
            continue
        for m in ADDR.finditer(t):
            s = m.group(3); s2 = s if len(s) == 2 else ST.get(s, "")
            if s2 == st:
                street = re.sub(r"\s+", " ", m.group(1)).strip(" ,")
                if len(street) > 70: continue
                return r["id"], {"a": street, "city": m.group(2).strip(" ,"), "st": st, "zip": m.group(4), "url": base + path}
    return r["id"], None
todo = [r for r in R if r["id"] not in out]
print("todo", len(todo), flush=True)
with ThreadPoolExecutor(24) as ex:
    for i, (rid, v) in enumerate(ex.map(one, todo)):
        out[rid] = v
        if i % 250 == 0: print(i, sum(1 for x in out.values() if x), flush=True); json.dump(out, open("web.json", "w"))
json.dump(out, open("web.json", "w")); print("done", sum(1 for x in out.values() if x), "of", len(out))
