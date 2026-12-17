# Shared helpers for the story files.
# Each slide: title, text, then what the map does (date, place, camera, shaded countries, labelled points, lines,
# ringed organisations, records), its source and the chart boxes it lights. Checked facts are in notes.md.
def W(t): return "https://en.wikipedia.org/wiki/" + t
def s(cap, t, y="", p="", ll=None, z=None, add=None, pins=None, arcs=None, pl=None, ex=None, src="", data=None, reg=False, w=0, top=0, m=None, dg=None):
    return dict(cap=cap, t=t, y=y, p=p, ll=ll, z=z, add=add or {}, pins=pins or [], arcs=arcs or [], pl=pl or [], ex=ex or [], src=src, data=data, reg=reg, w=w, top=top, m=m, ov=0, dg=dg or [])
def ch(id, part, title, kick, sum, bridge, rec, steps, src, dgc="m"):
    return dict(id=id, part=part, title=title, kick=kick, sum=sum, bridge=bridge, rec=rec, roles=["Country or territory named on this slide"], steps=steps, src=[{"t": a, "u": b} for a, b in src], dgc=dgc)

FSB26 = "https://www.fsb.org/2026/12/global-monitoring-report-on-nonbank-financial-intermediation-2026/"
FSB26P = "https://www.fsb.org/uploads/P151226-1.pdf"
FSBN = "Financial Stability Board, Global Monitoring Report on Nonbank Financial Intermediation 2026"
US, UK = {"United States": 0}, {"United Kingdom": 0}
HAND = "<b>What this rung hands down.</b> "
