# -*- coding: utf-8 -*-
"""Who Runs Space: the reference library.
data/guides.md     four guides begun from the map owner's own text, rewritten in January 2027 so that each makes a criticism.
data/critiques.md  four more on the main criticisms made of the industry, in the same form. {NAME} in a link is a source address from common.py.
Form: '## ' title, '*...*' summary, '### ' section, '**...**' lead-in, '- ' list, '**Sources:** [name](address); ...' and '---' between guides."""
import os, re, html
import common as C
HERE = os.path.dirname(os.path.abspath(__file__)) + "/data/"
INFO = {  # title: (id, the story chapters it goes with)
 "What the Launch Calendar Does Not Tell You": ("narrow", ["sites", "ground"]),
 "The Public Pays and the Company Keeps the Lander": ("publicprivate", ["contracts", "builders"]),
 "The People Moved for Rocket Ranges": ("ground", ["sites"]),
 "The Race to Take the Best of the Moon": ("southpole", ["top", "builders"]),
 "What a Launch Does to Air, Land and Water": ("environment", ["sites", "law"]),
 "Who Gets Hurt": ("harm", ["training", "law"]),
 "Who Controls the Industry": ("control", ["money", "contracts"]),
 "Who Space Is For": ("whose", ["money", "law"]),
}
LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]*(?:\([^)\s]*\)[^)\s]*)*)\)")


def inline(t):
    t = html.escape(t, quote=False)
    t = LINK.sub(lambda m: '<a href="%s" target="_blank" rel="noopener">%s</a>' % (m.group(2), m.group(1)), t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    return re.sub(r"(?<![\w*])\*([^*]+)\*(?![\w*])", r"<i>\1</i>", t)


def read(name):
    txt = re.sub(r"\{([A-Z0-9]+)\}", lambda m: getattr(C, m.group(1)), open(HERE + name, encoding="utf-8").read())
    out = []
    for g in re.split(r"\n---\n", txt):
        bl = [b.strip() for b in re.split(r"\n\s*\n", g) if b.strip()]
        assert bl[0].startswith("## ") and bl[1].startswith("*") and bl[-1].startswith("**Sources:**"), bl[0]
        title = bl[0][3:].strip(); h = []
        for b in bl[2:-1]:
            if b.startswith("### "): h.append("<h4>" + inline(b[4:]) + "</h4>")
            elif b.startswith("- "): h.append("<ul>" + "".join("<li>" + inline(x[2:].strip()) + "</li>" for x in b.split("\n")) + "</ul>")
            else: h.append("<p>" + inline(" ".join(b.split())) + "</p>")
        src = [{"t": m.group(1), "u": m.group(2)} for m in LINK.finditer(bl[-1])]
        assert src and "**" not in "".join(h) and "](" not in "".join(h), title
        out.append({"id": INFO[title][0], "title": title, "kick": bl[1].strip("*"), "html": "".join(h), "src": src, "flows": INFO[title][1]})
    return out


OWNER, CRIT = read("guides.md"), read("critiques.md")
ESSAYS = OWNER + CRIT
assert len(OWNER) == 4 and len(CRIT) == 4
