# -*- coding: utf-8 -*-
"""How much of the field the map holds, measured against lists made by other people. Run: python3 coverage.py
Each list gives the number of bodies it names that belong on this map, and those the map does not hold yet.
A body leaves the missing list when it is added, or when a search finds no source beyond its name (then it goes to NOSOURCE)."""
LISTS = {
 "List of UFO organisations, en-academic (2010)": (120, """Ufosiana; PSUFOI; Association of Ecology Unknown; Stalker; Uran; VAUFON; AIPUFO; UFOS (Russia); UFOKOSMOS; BUFON; Calestia; KPUFO; SUFOR; URSA; UFO Finland; UFOSIG; IGAP; UWN; Radiokunst; Skywatch;
   Zetetic; Centro Ufologico Taranto; USAC; Programme for UFO Study; APO; RUFON; CIFE; UFORM; PRUFO; HUFOS; BUFOS; NCAS; IDRC EIBC; UFODOS; Ufologi; ASEPI; APEN; ECETI; ICIS; Maryland team; UFO Sightings Report; UFOHQ; UFORNA; UFOSS; MORA; UFOIL; UNIFA; Infa; AUP; UFO Research NSW; ACERN; UFOESA"""),
 "EuroUFO, participating organisations": (21, "CUCO"),
 "Live UFO Sightings, list of organisations": (17, ""),
 "Disclosdex, organisations": (57, "UAP Disclosure Network; DARPA; Air Technical Intelligence Center; Department of Homeland Security"),
 "UAP News Center, organisations missing from the other lists": (18, "UAP Medical Coalition; UAP Media UK; UFO Political Action Committee; Korean UAP Research Network; Sky Sightings NI; Journal of Hispanic Ufology; Emergent Phenomenology Research Consortium; NHIR Institute; Consciousness and Contact Research Institute; Alternative Propulsion Engineering"),
}
NOSOURCE = []
if __name__ == "__main__":
    T = M = 0
    for n, (t, m) in LISTS.items():
        m = [x for x in m.replace("\n", " ").split(";") if x.strip()]; T += t; M += len(m); print(f"{t - len(m):4} of {t:4}  {n}")
    print(f"{T - M:4} of {T:4}  all lists, {round(100 * (T - M) / T)} per cent; {M} still missing")
