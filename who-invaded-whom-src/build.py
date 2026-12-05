"""Builds who_invaded_whom.html from the parts in this folder. Run: python3 build.py [output path]"""
import sys, os, io
here = os.path.dirname(os.path.abspath(__file__))
rd = lambda p: io.open(os.path.join(here, p), encoding="utf8").read()
page = rd("page.html")
data = "\n".join(rd("data/" + f) for f in ["events1.js", "events2.js", "events3.js", "events4.js", "events5.js", "events6.js", "events7.js", "events8.js", "events9.js", "events10.js", "events11.js", "events12.js", "events13.js", "events14.js", "events15.js", "events16.js", "events17.js", "events18.js", "events19.js", "events20.js", "revise1.js", "revise2.js", "revise3.js", "revise4.js", "revise5.js", "revise6.js", "revise7.js", "revise8.js", "revise9.js", "revise10.js", "revise11.js", "now2.js", "eras.js", "entities.js", "people.js", "extra_ents.js", "progress.js", "progress2.js", "now4.js", "notes.js", "now3.js", "links.js", "inv.js", "evmv.js", "evfall.js", "hand.js", "hand2.js", "hand3.js", "hand4.js", "hand5.js", "hand6.js", "hand7.js", "hand8.js", "hand9.js", "hand10.js", "hand11.js", "hand12.js", "hand13.js", "hand14.js", "hand15.js", "hand16.js", "hand17.js", "hand18.js", "hand19.js", "sounds.js", "kinds.js", "states1.js", "states2.js", "states3.js", "states4.js", "states5.js", "states6.js", "states7.js", "states8.js", "states9.js", "states10.js", "states11.js", "states12.js", "states13.js", "states14.js", "states15.js", "states16.js", "states17.js", "states18.js", "states19.js", "states20.js", "states21.js", "states22.js", "states23.js", "states24.js", "states25.js", "states26.js", "states27.js", "states28.js", "states29.js", "states30.js", "states31.js", "states32.js", "states33.js", "states34.js", "states35.js", "states36.js", "states37.js", "states38.js", "states39.js", "states40.js", "states41.js", "states42.js", "states43.js", "states44.js", "states45.js", "states46.js", "moves1.js", "moves2.js", "moves3.js", "moves4.js", "moves5.js", "moves6.js", "moves7.js", "moves8.js", "moves9.js", "moves10.js", "moves11.js", "moves12.js", "moves13.js", "moves14.js", "moves15.js", "moves16.js", "moves17.js", "moves18.js", "moves19.js", "moves20.js", "moves21.js", "moves22.js", "moves23.js", "moves24.js", "moves25.js", "moves26.js", "moves27.js", "moves28.js", "moves29.js", "moves30.js", "moves31.js", "moves32.js", "moves33.js", "moves34.js", "moves35.js", "moves36.js", "moves37.js", "moves38.js", "moves39.js", "moves40.js", "moves41.js", "moves42.js", "moves43.js", "moves44.js", "moves45.js", "moves46.js", "moves47.js", "mvkind.js", "mvyear.js", "mvname.js", "mvalias.js", "fixes.js", "figures.js", "scenes.js", "cities.js"])

# round fifty-nine: every account must have been reviewed for the border changes it covers (data/evmv.js), even if the answer is none.
import re as _re, glob as _glob
_ids = []
for _f in sorted(_glob.glob("data/events*.js")): _ids += _re.findall(r'^\{ ?id: "([^"]+)"', open(_f).read(), _re.M)
_have = set(_re.findall(r'^"([^"]+)": \[', open("data/evmv.js").read(), _re.M))
_miss = [i for i in _ids if i not in _have]
if _miss: print("WARNING: accounts not yet reviewed for their border changes in data/evmv.js:", ", ".join(_miss))
out = (page.replace("/*CSS*/", rd("style.css")).replace("/*ENGINE*/", rd("engine.html"))
       .replace("/*SNAPS*/", rd("snaps_early.json")).replace("/*BORDERS*/", rd("borders.json")).replace("/*EXTRA*/", rd("extra.json")).replace("/*PLACES*/", rd("places.json")).replace("/*ROUTES*/", rd("routes.json")).replace("/*DATA*/", data).replace("/*LIB*/", rd("lib/polygon-clipping.js")).replace("/*APP*/", rd("app.js")))
dest = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "..", "who_invaded_whom.html")
io.open(dest, "w", encoding="utf8").write(out)
print("wrote", dest, round(len(out.encode("utf8")) / 1e6, 2), "MB")
