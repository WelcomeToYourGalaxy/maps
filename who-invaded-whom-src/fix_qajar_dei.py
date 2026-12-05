"""Round eighty-nine: no longer needed. build_borders.py swaps the records back (and returns a piece of Iran that the source
also drew inside the Indonesian outline of those years). Kept for the record; it finds nothing to do on the current file.

Round thirty-four. The border set has Iran (Qajar Dynasty) and the Dutch East Indies carrying each other's names for 1895 to 1897.
This swaps the two records back, removes the four false changes of land that the swap produced, and keeps places.json's per-change
country list (mvc) in step. Run once: python3 fix_qajar_dei.py. It does nothing if the data is already fixed."""
import json, io, os
here = os.path.dirname(os.path.abspath(__file__))
B = json.load(io.open(os.path.join(here, "borders.json"), encoding="utf8"))
P = json.load(io.open(os.path.join(here, "places.json"), encoding="utf8"))
N = B["names"]; q = N.index("Qajar Dynasty"); d = N.index("Dutch East Indies")
sw = 0
for r in B["recs"]:
    if r[1] == 1895 and r[2] == 1897 and r[0] in (q, d):
        iran = 40 < r[3] < 65                      # the middle of the outline is in Iran
        want = q if iran else d
        if r[0] != want: r[0] = want; sw += 1
keep = [i for i, m in enumerate(B["moves"]) if not (m[0] in (1895, 1898) and {m[1], m[2]} == {q, d})]
gone = len(B["moves"]) - len(keep)
assert len(P["mvc"]) == len(B["moves"])
B["moves"] = [B["moves"][i] for i in keep]; P["mvc"] = [P["mvc"][i] for i in keep]
json.dump(B, io.open(os.path.join(here, "borders.json"), "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
json.dump(P, io.open(os.path.join(here, "places.json"), "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
print("records renamed", sw, "false changes removed", gone, "changes left", len(B["moves"]))
