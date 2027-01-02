# -*- coding: utf-8 -*-
"""The researched accounts from before 1900, the underwater cases and the cases in the 2026 government files, sorted into the
types in sorts.py. No catalogue code exists for most of them, so each text was read and its type set by hand. The numbers are
positions in data/pre1900.json, data/uso.json and data/wargov.json. Nothing is listed where the text gives no shape or distance."""
import collections as C, json, math, os, re
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
_ = lambda s: [int(x) for x in s.split()]
PRE = {"disc": _("10 12 25 27 48 92"), "orb": _("6 43 68 69 73 82 84 87"), "cigar": _("66 68 78 97"), "fire": _("27 28 30 57 64 72 76 79 89 103"),
  "light": _("4 9 29 31 32 33 35 41 42 45 47 58 59 60 63 64 75 83 85 86 90 91 98 102"),
  "other": _("2 3 5 7 8 11 14 15 16 18 19 21 23 30 35 36 37 39 46 50 51 53 54 55 58 61 62 65 68 80 81 90 95 98 99 100 101 102 104"),
  "ce1": _("95"), "ce2": _("76 89"), "ce3": _("1 2 7 8 14 15 37 49 50 54 65 80 81 93 94 97 99"), "taken": _("49")}
WAR = {"light": _("0 1 9 11 14 15 20 23 27 28 29 33 34 47 48 49 50 53 62 68 74 88 91 116 117 141"), "disc": _("12 19 26 40 58"),
  "orb": _("2 6 11 13 19 21 30 36 41 45 46 51 55 56 60 61 69 72 80 81 84 98 105 111 113 114 133 134 135 141 142"), "cigar": _("65 73 86 92 106 137 139"), "tri": _("58 83 102 131"),
  "fire": _("4 24 47 64 79"), "other": _("6 10 16 31 37 42 52 54 67 73 75 76 78 82 89"), "radar": _("15 22 23 57 61 63 83 90 94 95 96 97 98"),
  "ce1": _("31 106 139"), "ce2": _("73 76 82"), "ce3": _("77 81 82")}
NEAR = {"radar": _("117 122 173 199 224 260 311 313 329 361 363 372 375 381 388 465"), "ce3": _("3 6 81 119 163 171 186 201 248 256 299 322 520"), "taken": _("314 357"),
  "ce2": _("72 105 108 124 129 130 143 154 205 214 273 287 288 289 295 298 306 315 328 358 373 388 399"),
  "ce1": _("12 13 15 17 24 26 38 73 161 190 198 206 211 213 242 257 264 269 277 283 285 317 325 327 333 338 339 349 350 351 359 364 367 369 385 413 415 428 432 440 442 451 453 462 473 474 477 484 487 500 503")}
WORDS = [("disc", r"\bdiscs?\b|saucer|flat round|rounded boxes"), ("cigar", r"cigar|cylinder|elongated|torpedo|long (?:\w+ )?object|very long object|rocket|submarine-like|capsules|columns? of light\b"),
  ("tri", r"triang|wing-shaped|dart-shaped"), ("fire", r"fireball|ball of fire|balls of fire|flaming|burning|fiery|flame-coloured|fire came down"),
  ("orb", r"sphere|globe|\bball\b(?! of fire)|\bballs\b(?! of fire)|\borbs?\b|round (?:\w+ )?(?:object|craft|light|patch)"),
  ("other", r"\boval|\begg|diamond|\bcone|drum|\bdomed?\b|half-round|crescent|\bbell|pear-|teardrop|funnel|\bring\b|ring-shaped|prism|bulb|skittle|half-moon|parachute|temple banner|boat-shaped|boat-like|pointed cylinder|wheels?\b|square|skittle|hollow round boat")]
# the words mislead here: a description of something else, or a different sense of the word
NOT = {"fire": [181], "cigar": [146, 361], "orb": [5, 319], "other": [350]}
SET = {0: ["fire"], 47: ["disc"], 65: ["disc"], 154: ["disc"], 238: ["disc"], 297: ["cigar", "disc"], 303: ["other"], 368: ["disc"], 382: ["other"], 20: ["light"], 52: ["other"], 181: ["fire"], 196: ["disc"], 319: ["disc"]}
def uso(i, text):
    t = {k for k, w in WORDS if re.search(w, text, re.I) and i not in NOT.get(k, [])}
    if "disc" in t and re.search(r"domed disc|disc with", text): t.discard("other")
    if "cigar" in t and "cone" not in text and "pointed cylinder" in text: t.discard("other")
    if not t and re.search(r"\blights?\b|glow|luminous|\bbeams?\b|flare|flash", text, re.I): t.add("light")
    return set(SET.get(i, t)) | {k for k, a in NEAR.items() if i in a}
def add():
    """One list of (kind, number, lat, lng, km across or 0, date, already in the catalogues, types) for all three sets."""
    rd = lambda f: json.load(open(HERE + "data/" + f, encoding="utf-8")); o = []
    f = lambda T, i: {k for k, a in T.items() if i in a}
    for i, p in enumerate(rd("pre1900.json")): o.append(("pre", i, p[1], p[0], 0, "", 0, f(PRE, i)))
    for i, r in enumerate(rd("uso.json")["at"]): o.append(("uso", i, r[3], r[4], r[5], r[0], r[8] != "b", uso(i, r[7])))
    for i, w in enumerate(rd("wargov.json")["at"]): o.append(("war", i, w[0], w[1], 0, "", w[8], f(WAR, i)))
    return o
TWICE = set(_("80 81 84 85 95"))           # accounts from before 1900 that are also underwater cases
def close(a, b): return abs(a[0] - b[0]) < 1.5 and abs((a[1] - b[1] + 180) % 360 - 180) * math.cos(math.radians(a[0])) < 1.5
if __name__ == "__main__":
    a = add(); n = C.Counter((q[0], k) for q in a for k in (q[7] or ["none"])); print({s: {k: v for (x, k), v in n.items() if x == s} for s in ("pre", "uso", "war")})
    U = json.load(open(HERE + "data/uso.json"))["at"]
    for q in a:
        if q[0] == "uso" and (not q[7] - set(NEAR) or len(q[7] - set(NEAR)) > 1): print(q[1], sorted(q[7]), U[q[1]][7])
