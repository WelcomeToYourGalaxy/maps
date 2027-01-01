# -*- coding: utf-8 -*-
"""How much of the field the map holds, measured against lists made by other people. Run: python3 coverage.py
Each list gives the number of bodies it names that belong on this map, and those the map does not hold yet.
A body leaves the missing list when it is added, or when a search finds no source beyond its name (then it goes to NOSOURCE)."""
LISTS = {
 'List of UFO organisations, en-academic (2010)': (120, 'Ufosiana; PSUFOI; Stalker; Uran; VAUFON; AIPUFO; UFOS (Russia); UFOKOSMOS; BUFON; KPUFO; SUFOR; URSA; UFOSIG; UWN; Radiokunst; Skywatch; Zetetic; Centro Ufologico Taranto; USAC; Programme for UFO Study; RUFON; CIFE; PRUFO; HUFOS; BUFOS; Ufologi; ASEPI; Maryland team; UFO Sightings Report; UFOHQ; UFORNA; UFOSS; UNIFA; Infa; AUP; UFOESA'),
 'EuroUFO, participating organisations': (21, ''),
 'Live UFO Sightings, list of organisations': (17, ''),
 'Disclosdex, organisations': (57, 'UAP Disclosure Network; DARPA'),
 'UAP News Center, organisations missing from the other lists': (18, 'UAP Media UK; Korean UAP Research Network; Sky Sightings NI; Emergent Phenomenology Research Consortium'),
}
# searched in rounds nine and ten (January 2027), some of them several to a search, and nothing was found that describes the body. The Emergent Phenomenology consortium was found, but does not study UFOs.
# DARPA was found too, but no source for UFO work of its own.
NOSOURCE = 'Ufosiana; PSUFOI; Stalker; Uran; VAUFON; AIPUFO; UFOS (Russia); UFOKOSMOS; BUFON; KPUFO; SUFOR; URSA; UFOSIG; UWN; Radiokunst; Skywatch; Zetetic; Centro Ufologico Taranto; USAC; Programme for UFO Study; RUFON; CIFE; PRUFO; HUFOS; BUFOS; Ufologi; ASEPI; Maryland team; UFO Sightings Report; UFOHQ; UFORNA; UFOSS; UNIFA; Infa; AUP; UFOESA; UAP Disclosure Network; DARPA; UAP Media UK; Korean UAP Research Network; Sky Sightings NI; Emergent Phenomenology Research Consortium'.split("; ")
if __name__ == "__main__":
    T = N = G = 0; S = set(NOSOURCE)
    for n, (t, m) in LISTS.items():
        m = [x for x in m.split("; ") if x]; g = [x for x in m if x not in S]; T += t; N += len(m); G += len(g)
        print(f"{t - len(m):4} of {t:4} on the map, {len(m) - len(g):3} searched without result, {len(g):3} left  {n}")
    print(f"{T - N} of {T} names on the map, {round(100 * (T - N) / T)} per cent; {N - G} searched without result; {G} left")
