# -*- coding: utf-8 -*-
"""Cached, polite fetches from Wikipedia, the World Bank and other open sources. Every reply is kept in cache/."""
import json, os, time, hashlib, urllib.request, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
UA = "WelcomeToYourGalaxyMaps/1.0 (https://github.com/WelcomeToYourGalaxy/maps; map research)"
LAST = [0.0]
def get(url, wait=0.0, tries=5, binary=False):
    fn = HERE + "cache/" + hashlib.sha1(url.encode()).hexdigest()[:20]
    if os.path.exists(fn):
        b = open(fn, "rb").read(); return b if binary else b.decode("utf-8", "replace")
    for i in range(tries):
        dt = time.time() - LAST[0]
        if dt < wait: time.sleep(wait - dt)
        try:
            LAST[0] = time.time()
            b = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60).read()
            if b[:40].lstrip().startswith(b"You are making too many"): raise IOError("rate")
            open(fn, "wb").write(b); return b if binary else b.decode("utf-8", "replace")
        except Exception as ex:
            time.sleep((40 if 'wikipedia' in url else 6) * (i + 1)); err = ex
    raise IOError(url + " " + str(err))
def wikitext(title, section=None):
    q = {"action": "parse", "page": title, "prop": "wikitext", "format": "json", "redirects": 1}
    if section is not None: q["section"] = section
    d = json.loads(get("https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(q), wait=7.0))
    if "error" in d: return None, None
    return d["parse"]["title"], d["parse"]["wikitext"]["*"]
def summaries(titles):
    """title -> (resolved title, first sentence, lat, lon) for up to 20 titles a call"""
    out = {}
    for i in range(0, len(titles), 20):
        ch = titles[i:i + 20]
        q = {"action": "query", "titles": "|".join(ch), "prop": "extracts|coordinates|pageprops", "exintro": 1, "explaintext": 1, "exsentences": 2, "exlimit": 20, "colimit": 20, "format": "json", "redirects": 1}
        d = json.loads(get("https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(q), wait=7.0))["query"]
        back = {}
        for n in d.get("normalized", []): back[n["to"]] = n["from"]
        red = {}
        for r in d.get("redirects", []): red[r["to"]] = back.get(r["from"], r["from"])
        for p in d["pages"].values():
            t = p["title"]; src = red.get(t, back.get(t, t))
            co = p.get("coordinates", [{}])[0]
            out[src] = {"title": t, "missing": "missing" in p, "x": p.get("extract", ""), "lat": co.get("lat"), "lon": co.get("lon"), "disambig": "disambiguation" in p.get("pageprops", {})}
    return out
def wb(ind, source=None):
    u = "https://api.worldbank.org/v2/country/all/indicator/%s?format=json&per_page=20000&date=2005:2026" % ind + ("&source=%s" % source if source else "")
    d = json.loads(get(u, wait=1.0)); out = {}
    for r in d[1] or []:
        if r["value"] is None or not r["countryiso3code"]: continue
        iso = r["countryiso3code"]; y = int(r["date"][:4])
        if iso not in out or y > out[iso][1]: out[iso] = [r["value"], y]
    return out
