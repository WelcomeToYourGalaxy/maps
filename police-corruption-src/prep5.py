# -*- coding: utf-8 -*-
"""Adds data/series5.json: police officers per 100,000 people, by country.
Source: the table in Wikipedia's "List of countries and dependencies by number of police officers" as it stood on 20 November 2026
(saved in data/raw/police_officers_list.wiki), which gives each country's active force, the population used, the year and its own
source (national police bodies, Eurostat, the United Nations). The rate is recomputed here from the two numbers in each row.
Every row that names a country on this map's country list is kept; dependencies and rows without both numbers are not."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"; W = os.environ.get("WORK", "/home/claude/work/")
ISO = json.load(open(W + "cty_iso.json"))
AL = {"South Korea": "Korea, Rep.", "North Korea": "Korea, Dem. People's Rep.", "Republic of the Congo": "Congo, Rep.", "Democratic Republic of the Congo": "Congo, Dem. Rep.", "Ivory Coast": "Cote d'Ivoire", "Côte d'Ivoire": "Cote d'Ivoire",
      "Gambia": "Gambia, The", "The Gambia": "Gambia, The", "Bahamas": "Bahamas, The", "The Bahamas": "Bahamas, The", "Venezuela": "Venezuela, RB", "Slovakia": "Slovak Republic", "Czechia": "Czech Republic", "Turkey": "Turkiye", "Türkiye": "Turkiye",
      "Vietnam": "Viet Nam", "Russia": "Russian Federation", "Iran": "Iran, Islamic Rep.", "Egypt": "Egypt, Arab Rep.", "Syria": "Syrian Arab Republic", "Yemen": "Yemen, Rep.", "Kyrgyzstan": "Kyrgyz Republic", "Laos": "Lao PDR", "Brunei": "Brunei Darussalam",
      "Cape Verde": "Cabo Verde", "East Timor": "Timor-Leste", "Saint Lucia": "St. Lucia", "Saint Kitts and Nevis": "St. Kitts and Nevis", "Saint Vincent and the Grenadines": "St. Vincent and the Grenadines", "Micronesia": "Micronesia, Fed. Sts.",
      "Hong Kong": "Hong Kong SAR, China", "Macau": "Macao SAR, China", "People's Republic of China": "China", "São Tomé and Príncipe": "Sao Tome and Principe", "Eswatini": "Eswatini"}
t = open(HERE + "data/raw/police_officers_list.wiki", encoding="utf-8").read()
rows = re.split(r"\n\|-", t); out = {}; miss = []; uk = [0, 0.0, 0]  # the table lists England and Wales, Scotland and Northern Ireland separately; they are added together
for r in rows:
    m = re.search(r"\{\{flagg\|[^|]*\|([^|}]+)", r); n = re.search(r"\{\{n\+p\|[^}]*?\|%=\|([\d,. ]+)\|([\d,. ]+)\}\}", r)
    if not m or not n: continue
    name = m.group(1).strip(); num = int(re.sub(r"[^\d]", "", n.group(1).split(".")[0])); pop = float(n.group(2).replace(",", "").strip())
    yrs = re.findall(r"\b(19[89]\d|20[0-2]\d)\b", re.sub(r"<ref.*?(</ref>|/>)", "", r.split("}}", 2)[-1], flags=re.S)); yr = int(yrs[-1]) if yrs else 0
    if name in ("UK", "Scotland", "Northern Ireland"): uk[0] += num; uk[1] += pop; uk[2] = max(uk[2], yr); continue
    k = ISO.get(name) or ISO.get(AL.get(name, name))
    if not k: miss.append(name); continue
    if pop <= 0 or num <= 0: continue
    out[k] = [round(num / (pop * 1000) * 1e5), yr, format(num, ",") + " officers"]
out[ISO["United Kingdom"]] = [round(uk[0] / (uk[1] * 1000) * 1e5), uk[2], format(uk[0], ",") + " officers"]
print(len(out), "not on the country list:", miss)
for k, want in [("USA", 242), ("RUS", 525), ("CHN", 258), ("IND", 155), ("BRA", 242), ("DEU", 349), ("GBR", 238), ("AUS", 264)]: assert abs(out[k][0] - want) <= 2, (k, out[k])
json.dump({"polrate": out}, open(HERE + "data/series5.json", "w"), separators=(",", ":"))
v = sorted(out.items(), key=lambda x: x[1][0]); print(v[:6], v[-8:])
import statistics; print("median", statistics.median(x[0] for x in out.values()), "under100", sum(1 for x in out.values() if x[0] < 100), "over400", sum(1 for x in out.values() if x[0] >= 400))
