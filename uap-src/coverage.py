# -*- coding: utf-8 -*-
"""How much of the field the map holds, measured against lists made by other people. Run: python3 coverage.py
Each list gives the number of bodies it names that belong on this map, and those the map does not hold yet.
A body leaves the missing list when it is added, or when a search finds no source beyond its name (then it goes to NOSOURCE)."""
LISTS = {
 'List of UFO organisations, en-academic (2010)': (120, 'Ufosiana; PSUFOI; VAUFON; UFOS (Russia); UFOKOSMOS; URSA; UWN; Radiokunst; Skywatch; Ufologi; UFO Sightings Report; UFOHQ; UFORNA; UFOSS'),
 'EuroUFO, participating organisations': (21, ''),
 'Live UFO Sightings, list of organisations': (17, ''),
 'Disclosdex, organisations': (57, 'UAP Disclosure Network; DARPA'),
 'UAP News Center, organisations missing from the other lists': (18, 'Korean UAP Research Network; Sky Sightings NI; Emergent Phenomenology Research Consortium'),
}
# searched again one at a time on 2 January 2027. 21 of the 42 names left after round ten could then be described (entries_sixth.py) and
# two were on the map under another name: SUFOR is the Finnish association (fufora) and UFOSIG is GEIPAN.
# Four of those below were found and do not belong here: URSA, DARPA, the Emergent Phenomenology consortium and the UAP Disclosure Network do no UFO research of their own.
NOSOURCE = 'Ufosiana; PSUFOI; VAUFON; UFOS (Russia); UFOKOSMOS; URSA; UWN; Radiokunst; Skywatch; Ufologi; UFO Sightings Report; UFOHQ; UFORNA; UFOSS; UAP Disclosure Network; DARPA; Korean UAP Research Network; Sky Sightings NI; Emergent Phenomenology Research Consortium'.split("; ")
if __name__ == "__main__":
    T = N = G = 0; S = set(NOSOURCE)
    for n, (t, m) in LISTS.items():
        m = [x for x in m.split("; ") if x]; g = [x for x in m if x not in S]; T += t; N += len(m); G += len(g)
        print(f"{t - len(m):4} of {t:4} on the map, {len(m) - len(g):3} searched without result, {len(g):3} left  {n}")
    print(f"{T - N} of {T} names on the map, {round(100 * (T - N) / T)} per cent; {N - G} searched without result; {G} left")
