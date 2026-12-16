# Small helpers for writing chapters and slides.
def W(t): return "https://en.wikipedia.org/wiki/" + t
def U(u): return u
def s(cap, t, y="", p="", ll=None, z=None, add=None, pins=None, arcs=None, pl=None, ex=None, src="", data=None, reg=False, w=0, top=0, m=None):
    return dict(cap=cap, t=t, y=y, p=p, ll=ll, z=z, add=add or {}, pins=pins or [], arcs=arcs or [], pl=pl or [], ex=ex or [], src=src, data=data, reg=reg, w=w, top=top, m=m)
def ch(id, part, title, kick, sum, bridge, rec, roles, steps, src, dg):
    return dict(id=id, part=part, title=title, kick=kick, sum=sum, bridge=bridge, rec=rec, roles=roles, steps=steps, src=[{"t": a, "u": b} for a, b in src], dg=dg)
