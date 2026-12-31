#!/usr/bin/env python3
"""build_story.py -- fold the story "Chain of Command" into wars_militaries_weapons.html.

    python3 wars-story-src/build_story.py

The text is in story_text.py. This script checks every reference, then places the story's
styles (story.css), its data and its player (story.js) inside the page between the STORY
markers, and adds the two small hooks the player needs. It can be run again after any edit.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PAGE = os.path.join(ROOT, "wars_militaries_weapons.html")
sys.path.insert(0, HERE)
import story_text as T


def rd(n):
    return open(os.path.join(HERE, n), encoding="utf-8").read()


def data(html):
    rows = set(re.findall(r'\{ id: "([a-z_0-9]+)", g: "[a-z]+", title:', html))
    link_rows = set(re.findall(r'\{ id: "([a-z_0-9]+)", g: "[a-z]+", title: "[^"]*", col: "[^"]*", kind: "link"', html))
    keys = {p["k"] for p in T.PLAYERS}
    assert len(keys) == len(T.PLAYERS), "duplicate organisation key"
    types = {t[0] for t in T.TYPES}
    for p in T.PLAYERS:
        assert p["t"] in types, p["k"]
        assert -90 <= p["lat"] <= 90 and -180 <= p["lng"] <= 180, p["k"]
        assert p["url"].startswith("http"), p["k"]
        p["flows"] = []
    pby = {p["k"]: p for p in T.PLAYERS}
    top = [p["k"] for p in T.PLAYERS if p["top"]]
    ids, slides, urls = set(), 0, set()
    for f in T.FLOWS:
        assert f["id"] not in ids, f["id"]; ids.add(f["id"])
        assert 0 <= f["part"] < len(T.PARTS)
        for x in f["src"]: urls.add(x["u"])
        assert "<br" not in f["sum"], (f["id"], "an introduction is one paragraph")
        for s in f["steps"]:
            slides += 1
            if s.pop("top", False): s["pl"] = list(top)
            for k in s["pl"]:
                assert k in keys, (s["cap"], k)
                if f["id"] not in pby[k]["flows"]: pby[k]["flows"].append(f["id"])
            for iso in s["add"]: assert re.fullmatch(r"[A-Z]{3}", iso), (s["cap"], iso)
            for r in s["rows"]: assert r in rows and r not in link_rows, (s["cap"], r)
            for a in s["arcs"]: assert abs(a[0][0] - a[1][0]) < 180, (s["cap"], a)   # no line may cross the Pacific and split the flat map
            for p in s["pins"]: assert len(p) == 3
            assert s["src"] and s["t"] and s["cap"], s.get("cap")
            assert "<br" not in s["t"], (s["cap"], "a slide is one paragraph")
            assert len(s["ll"]) == 2 and -180 <= s["ll"][0] <= 180
            for x in s["src"]: urls.add(x["u"])
        f["nsteps"] = len(f["steps"])
    for p in T.PLAYERS: urls.add(p["url"])
    unused = [p["k"] for p in T.PLAYERS if not p["flows"]]
    assert not unused, "organisations never shown on a slide: %s" % unused
    gloss = dict(T.GLOSS)
    for k in list(gloss):   # so a term at the start of a sentence is found too
        cap = k[0].upper() + k[1:]
        if cap != k and cap not in gloss: gloss[cap] = gloss[k]
    counts = {"parts": len(T.PARTS), "chapters": len(T.FLOWS), "slides": slides, "players": len(T.PLAYERS), "top": len(top)}
    out = {"title": T.TITLE, "lede": T.LEDE, "parts": T.PARTS, "flows": T.FLOWS, "types": T.TYPES, "players": T.PLAYERS,
           "gloss": gloss, "about": T.ABOUT.format(**counts), "counts": counts}
    words = sum(len(re.sub(r"<[^>]+>", " ", s["t"]).split()) for f in T.FLOWS for s in f["steps"]) + sum(len(re.sub(r"<[^>]+>", " ", f["sum"]).split()) for f in T.FLOWS)
    json.dump(sorted(urls), open(os.path.join(HERE, "links.json"), "w"), indent=0)
    print(counts, "words", words, "links", len(urls))
    return out


def put(html, name, new, before):
    pat = re.compile(r"<!--STORY:%s-->.*?<!--/STORY:%s-->\n?" % (name, name), re.S)
    block = "<!--STORY:%s-->\n%s\n<!--/STORY:%s-->\n" % (name, new, name)
    if pat.search(html): return pat.sub(lambda m: block, html, count=1)
    assert html.count(before) == 1, before
    return html.replace(before, block + before)


def main():
    html = open(PAGE, encoding="utf-8").read()
    d = data(html)
    js = json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = put(html, "css", "<style>\n" + rd("story.css") + "\n</style>", "</head>")
    html = put(html, "js", "<script>\nwindow.STORY_DATA = " + js + ";\n</script>\n<script>\n" + rd("story.js").replace("</script", "<\\/script") + "\n</script>", "</body>")
    # Hook 1: while the story plays, a click on the globe belongs to the story.
    A = "async function globeClick(e) {\n"
    H = "  if (window.STORYX && window.STORYX.claim(e)) return;\n"
    assert html.count(A) == 1
    if H not in html: html = html.replace(A, A + H)
    # Hook 2: the map moves the globe up to clear the wars timeline; while the story plays, the story holds the camera.
    A2 = "  if (GLOBE.ready && GLOBE.lastPad !== pad && document.getElementById(\"warcard\").hidden) {"
    B2 = "  if (!document.body.classList.contains(\"story\") && GLOBE.ready && GLOBE.lastPad !== pad && document.getElementById(\"warcard\").hidden) {"
    assert html.count(A2) + html.count(B2) == 1
    html = html.replace(A2, B2)
    open(PAGE, "w", encoding="utf-8").write(html)
    print("wars_militaries_weapons.html", round(len(html) / 1e6, 2), "MB")


if __name__ == "__main__":
    main()
