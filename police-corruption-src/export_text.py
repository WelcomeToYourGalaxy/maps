# -*- coding: utf-8 -*-
"""Writes the whole story text of ../police_corruption.html to one Markdown file."""
import json, re, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
h = open(HERE + "../police_corruption.html", encoding="utf-8").read()
m = re.search(r"window\.POLICE_DATA = ", h); D, _ = json.JSONDecoder().raw_decode(h[m.end():])
lede = re.search(r'<p class="lede">(.*?)</p>', h, flags=re.S).group(1)
def plain(x): return re.sub(r"<[^>]+>", "", x.replace("<br><br>", "\n\n")).strip()
o = ["# " + D["meta"]["title"], "", lede, "", "Story text as built on " + D["meta"]["built"] + ": " + str(len(D["parts"])) + " parts, " + str(len(D["flows"])) + " chapters, " + str(sum(len(f["steps"]) for f in D["flows"])) + " slides.", ""]
part = -1
for ci, f in enumerate(D["flows"]):
    if f["part"] != part:
        part = f["part"]; p = D["parts"][part]
        o += ["", "---", "", "# Part " + str(part + 1) + ": " + p["t"], "", p["d"], ""]
    o += ["## Chapter " + str(ci + 1) + ": " + f["title"], "", "*" + f["kick"] + "*", ""]
    if ci and D["flows"][ci - 1].get("rec"): o += ["**So far:** " + D["flows"][ci - 1]["rec"], ""]
    o += [plain(f["sum"]), ""]
    for si, s in enumerate(f["steps"]):
        o += ["### Slide " + str(si + 1) + " of " + str(len(f["steps"])) + ": " + s["cap"], "", "*" + " · ".join(x for x in [s["y"], s["p"]] if x) + "*", "", re.sub(r"\[(\d)\]", r"[\1]", s["t"]), ""]
        for i, x in enumerate(s.get("fn") or []): o += ["[" + str(i + 1) + "] " + x, ""]
        if s.get("m"): o += ["**On the map.** " + s["m"], ""]
        if s.get("pins"): o += ["**Labels on the map:** " + "; ".join(p[2] for p in s["pins"]) + ".", ""]
        if s.get("src"): o += ["Source: " + s["src"], ""]
    if f.get("out"): o += ["**Where this leaves us:** " + f["out"], ""]
    o += ["**Sources for this chapter:**", ""] + ["- " + x["t"] + (" — " + x["u"] if x.get("u") else "") for x in f["src"]] + [""]
out = sys.argv[1] if len(sys.argv) > 1 else HERE + "Standard Procedure - story text.md"
open(out, "w", encoding="utf-8").write("\n".join(o)); print("wrote", out, len(" ".join(o).split()), "words")
