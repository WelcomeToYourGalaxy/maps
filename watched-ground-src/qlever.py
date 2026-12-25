"""Ask QLever's OpenStreetMap endpoint a SPARQL query; return rows as lists of strings (TSV, header dropped).

QLever (University of Freiburg) holds the whole of OpenStreetMap, updated about daily:
https://qlever.dev/osm-planet
"""
import json, re, time, urllib.error, urllib.parse, urllib.request

URL = "https://qlever.dev/api/osm-planet"
UA = "watched-ground/1.0 (+https://welcometoyourgalaxy.github.io/maps/watched-ground.html)"

def ask(q, tries=6, timeout=900):
    last = None
    for attempt in range(tries):
        try:
            req = urllib.request.Request(URL, data=urllib.parse.urlencode({"query": q}).encode(),
                                         headers={"User-Agent": UA, "Accept": "text/tab-separated-values"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                t = r.read().decode("utf8", "replace")
            lines = t.split("\n")
            if not lines or not lines[0].startswith("?"):
                raise RuntimeError("unexpected answer: %r" % t[:200])
            return [l.split("\t") for l in lines[1:] if l]
        except urllib.error.HTTPError as ex:
            # QLever answers 429 with "Please retry in Ns" when a client's query-time budget is used up
            body = ex.read().decode("utf8", "replace")
            m = re.search(r"retry in (\d+)s", body)
            last = "%s %s" % (ex, body[:300])
            if ex.code == 403:      # refused outright (seen from GitHub runners): waiting does not help
                raise RuntimeError("QLever refused the request: %s" % last)
            time.sleep(min(int(m.group(1)) + 5, 900) if m else 30 * (attempt + 1))
        except Exception as ex:
            last = ex
            time.sleep(30 * (attempt + 1))
    raise RuntimeError("QLever gave no answer: %s" % last)
