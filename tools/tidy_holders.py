#!/usr/bin/env python3
"""Tidy the posts in holders/ before the page reads them.

Round thirty-nine. The government diagram was full of boxes that were not
offices of the place: groups named "Innovation, & Digital Economy" (a title
cut at its first comma), the same president twice under two titles, and
ambassadors, army commanders, police chiefs, security-service heads,
central bank governors and state-company executives, all of them posts the
OpenSanctions list carries because it lists politically exposed people,
not because they belong on a chart of who makes law.

`tidy(posts)` is called by build_holders.py on every list it writes, so
the weekly rebuild comes out clean. Run on its own it rewrites the files
already in holders/ in place:

  python3 -I tools/tidy_holders.py            # rewrite holders/
  python3 -I tools/tidy_holders.py --dry      # count only

Four things, and nothing else:
  1. Drop a post whose title says it is a foreign mission, a military,
     police or intelligence command, a central bank, a company, or a
     member of someone's staff (private secretary, adviser to, aide).
     A minister or secretary over any of those is kept: the Minister of
     Defence is a member of the government, the army's chief of staff is not.
  2. Re-read the body a title names ("o") with a stricter rule, so a
     comma inside a list of portfolios is no longer taken for one.
  3. Merge two posts held by exactly the same people where the titles are
     the same post written twice ("President" / "President of the Republic
     of Latvia", "Minister for Justice" / "Minister of Justice"). The longer
     title is kept, with any Wikidata id either had.
  4. Move a town's mayor that the source filed under the whole country
     to the town (relocate()).
Titles are not reworded, apart from spelling out a clipped "Min of".
"""
import json, os, re, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
OUT = os.path.join(os.path.dirname(HERE), "holders")

# a minister, secretary or head of government over any of the kinds below
# stays: they sit in the cabinet whatever their portfolio
KEEP = re.compile(r"\bminist|\bsecretary (of|for)\b|\bsecretary of state\b|\bcabinet\b|"
                  r"\bprime minister\b|\bpremier\b|\bpresident of the (republic|country|nation)\b|"
                  r"\bhead of (state|government)\b|\bvice[- ]president\b|"
                  # a provincial cabinet member (South Africa's MECs) and the
                  # head of a federal department (Switzerland's councillors)
                  r"\bexecutive (committee|council)\b|\bfederal dep(t\.?|artment)\b|"
                  r"\b(head|chief) of (the )?dep(t\.?|artment)\b|\bassistant secretary\b", re.I)
DROP = [
    ("envoy", re.compile(r"\bambassador\b|\bhigh commissioner (to|in)\b|\bconsul\b|\bconsulate\b|"
                         r"\bcharg[eé] d'affaires\b|\benvoy\b|\bembassy\b|\bnuncio\b|"
                         r"\bpermanent (representative|mission|delegate)\b|"
                         r"\b(chief |special )?representative (to|in)\b|\bdelegate (to|in)\b|"
                         r"\bdiplomatic\b", re.I)),
    ("military", re.compile(r"\b(army|navy|naval|air force|armed forces|military|gendarmerie|"
                            r"coast ?guard|marine corps|defen[cs]e force|national guard|"
                            r"brigadier|admiral|colonel|lieutenant|major general|"
                            r"chief of (the )?(general|defen[cs]e|joint|army|naval|air) staff|"
                            r"commander|fleet|carrier strike|strike group|task force|navy region|petty officer|joint staff|"
                            # round forty: commands and staff codes the words above missed
                            # ("Director, Maritime Operations, U.S. Pacific Fleet", "J3, U.S. Cyber Command")
                            r"(cyber|africa|central|european|indo-pacific|northern|southern|space|special operations|"
                            r"strategic|transportation|fleet forces|recruiting|personnel|reserve forces|installations|"
                            r"systems) command|N\d{1,3}|J\d)\b", re.I)),
    ("police", re.compile(r"\b(police|policing|constabulary|sheriff|law enforcement|"
                          r"border guard|prison service|penitentiary)\b", re.I)),
    ("intelligence", re.compile(r"(?<!artificial )(?<!threat )\b(intelligence|security service|state security|secret service|"
                                r"counter[- ]?intelligence|national security agency|"
                                r"security bureau|security council|security & defen[cs]e council|"
                                r"security and defen[cs]e council)\b|\(sbu\)|\bfsb\b|\bkgb\b", re.I)),
    ("central bank", re.compile(r"\b(central|national|reserve|people'?s) bank\b|\bmonetary (authority|board)\b|"
                                r"\bgovernor,? (of )?(the )?bank of\b|\bbank of [\w' ]+?,? (deputy )?governor\b|"
                                r"\bfederal reserve\b|\bbundesbank\b|\bbanque (de|du|centrale)\b|"
                                r"\bbanco (central|de)\b", re.I)),
    # a company, by its legal form; a statutory board's chief executive is
    # an agency head and stays
    ("company", re.compile(r"\bstate[- ]owned (company|enterprise)\b|\blimited liability company\b|\bjoint[- ]stock company\b|"
                           r"\b(management|supervisory) board\b|\bd\.d\.|"
                           r"\b(ltd|plc|llc|gmbh|jsc|ojsc|pjsc|d\.o\.o|s\.p\.a)\b\.?|"
                           r"\b(airlines|airways|petroleum company|oil company|railways company)\b", re.I)),
]

# a role word in front of the body: "Judge, Sofia District Court",
# "Head, Office of the President", "Director - Office of Foreign Missions"
ROLE = re.compile(r"^(?:(?:first|second|deputy|vice|acting|assistant|associate|principal|chief|senior|"
                  r"executive|general|lord|"
                  r"co)[ -])*(?:judge|justice|magistrate|chair(?:man|woman|person)?|head|director|"
                  r"secretary|member|president|commissioner|governor|administrator|manager|"
                  r"registrar|clerk|speaker|leader|chief|counsel|inspector|controller|comptroller|"
                  r"auditor|treasurer|ombudsman|prosecutor|advisor|adviser|spokes(?:man|woman|person)|executive|dean|"
                  r"councillor|councilor|mayor|officer|minister)(?: general)?$", re.I)
# a list of portfolios, not a body: "..., Port Services, & Energy"
LIST = re.compile(r",\s*(&|and)\s", re.I)
BODY = re.compile(r"\b(ministry|department|office|agency|authority|board|commission|council|committee|court|"
                  r"cent(re|er)|institute|bureau|service|association|academy|university|college|school|"
                  r"hospital|parliament|assembly|group|corporation|fund|command|directorate|division|unit|"
                  r"secretariat|tribunal|municipality|county|government|cabinet|administration|treasury|"
                  r"inspectorate|registry|archive|library|museum|foundation|chamber)\b", re.I)
SEP = re.compile(r"\s*(?:,| - | – | — )\s*")
PAREN = re.compile(r"\(([^()]{4,})\)\s*$")


def org_of(name):
    """The body a title names after its role, or ''.

    The old rule took everything after the first comma, which turned a
    list of portfolios into a body: "Minister of Communications,
    Innovation, & Digital Economy" gave "Innovation, & Digital Economy".
    Now the part in front must be a bare role (no "of", no "for"), and
    the part after must read as a body, not another role or a list."""
    # Singapore's directory ends a title with the chain of units above
    # it, "(CLS, NHCS, MOH)": the last is the ministry, which is the box
    m = PAREN.search(name)
    if m and "," in m.group(1): return m.group(1).split(",")[-1].strip()
    parts = SEP.split(name, maxsplit=1)
    if len(parts) == 2:
        role = re.sub(r"\s*\([^)]*\)", "", parts[0]).strip()
        rest = parts[1].strip()
        if not rest or rest[:1].islower() or rest.startswith("&") or LIST.search(rest): return ""
        if ROLE.match(SEP.split(rest)[0].strip()) or re.match(r"(minister|deputy)\b", rest, re.I): return ""
        if ROLE.match(role): return rest
        # "Director of Administration, Ministry of Finance": a role with
        # words of its own, followed by something that names a body
        if not re.search(r"\bminist", role, re.I) and (BODY.search(rest) or rest.isupper()): return rest
        return ""
    m = PAREN.search(name)
    if m and "," not in m.group(1) and not re.fullmatch(r"[A-Z]{2,8}", m.group(1).strip()):
        return m.group(1).strip()
    return ""


# a member of someone's staff, whoever they work for: kept off even when
# the title names a minister, because the post is the aide's, not the
# minister's. A parliamentary secretary is a junior minister and stays.
STAFF = re.compile(r"\b(private|personal|press|executive|special|confidential|principal private) "
                   r"(secretary|assistant)s?\b|\bpersonal assistants?\b|\bassistant to\b|"
                   r"\badvis[eo]r to\b|\bchief of staff to\b|(?<!parliamentary )\bsecretary to\b|"
                   r"\bphysician\b|\baide[- ]de[- ]camp\b|\bADC to\b|\b(senior )?aide to\b|"
                   r"\b(spouse|wife|husband) of\b|\bfirst (lady|gentleman)\b", re.I)


def why_drop(title):
    if STAFF.search(title): return "staff"
    if KEEP.search(title): return None
    for name, rx in DROP:
        if rx.search(title): return name
    return None


# the words a country's formal name adds after a title, so "Prime
# Minister of Latvia" and "Prime Minister of the Republic of Latvia" are
# read as one post
RX_STYLE = re.compile(r"\b(the|republic|federal|federation|kingdom|state|states|people|peoples|democratic|"
                      r"islamic|socialist|united|government|commonwealth|principality|grand|duchy|"
                      r"sultanate|emirate|plurinational|bolivarian|arab|cooperative|co operative)\b")


def who(p):
    """the people holding a post, by name: two sources give one person
    different ids ("Mohammed JALLOW" from one list, "Mohammed Jallow" from
    another), never different names"""
    def f(n):
        n = unicodedata.normalize("NFD", str(n).lower())
        n = "".join(c for c in n if not unicodedata.combining(c))
        return " ".join(sorted(w for w in re.split(r"[^\w]+", n) if w))
    return frozenset(f(h[0]) for h in p.get("h", []))


def norm(title):
    s = unicodedata.normalize("NFD", title.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"\bmin\.? (of|for)\b", r"minister \1", s)
    s = re.sub(r"\bfor\b", "of", s)
    s = re.sub(r"[^\w]+", " ", s)
    s = re.sub(r"\b(the|and)\b", " ", s)
    s = RX_STYLE.sub(" ", s)
    s = re.sub(r"\b(of )+", "of ", re.sub(r"\s+", " ", s))
    s = re.sub(r"(\s+of)+\s*$", "", s)
    return " " + re.sub(r"\s+", " ", s).strip() + " "


def same_post(x, y):
    """One title is the other, or the other with the country after it:
    "President" / "President of the Republic of Mozambique", "Minister for
    Justice" / "Minister of Justice". Not "Prime Minister" / "Prime Minister
    and Minister for Finance": those are two posts held by one person."""
    a, b = norm(x), norm(y)
    if a == b: return True
    if len(a) > len(b): a, b = b, a
    return b.startswith(a) and b[len(a):].startswith("of ")


def spell_out(title):
    return re.sub(r"^Min\.? (of|for) ", lambda m: "Minister " + m.group(1) + " ", title)


def tidy(posts, count=None):
    """posts: the list for one country or one place. Returns the kept list."""
    count = count if count is not None else {}
    kept = []
    for p in posts:
        why = why_drop(p.get("l", ""))
        if why:
            count[why] = count.get(why, 0) + 1
            continue
        p = dict(p)
        t = spell_out(p.get("l", ""))
        if t != p.get("l"):
            p["l"] = t; count["spelled out"] = count.get("spelled out", 0) + 1
        if "o" in p:
            o = org_of(p["l"])
            if o != p["o"]:
                count["body re-read"] = count.get("body re-read", 0) + 1
                if o: p["o"] = o
                else: del p["o"]
        kept.append(p)
    # merge: same holders, one title inside the other
    out, whose = [], []
    for p in kept:
        ids = who(p)
        twin = None
        if ids and not p.get("src"):
            for q, qids in zip(out, whose):
                if q.get("src") or qids != ids: continue
                if same_post(p["l"], q["l"]):
                    twin = q; break
        if twin is None:
            out.append(p); whose.append(ids); continue
        count["merged"] = count.get("merged", 0) + 1
        if len(p["l"]) > len(twin["l"]):
            twin["l"] = p["l"]
            if "o" in p: twin["o"] = p["o"]
            elif "o" in twin and not org_of(twin["l"]): del twin["o"]
        if p.get("q") and not twin.get("q"): twin["q"] = p["q"]
        if p.get("hd"): twin["hd"] = 1
        for k in ("lv", "in"):
            if p.get(k) and not twin.get(k): twin[k] = p[k]
    return out


def dumps(x): return json.dumps(x, ensure_ascii=False, separators=(",", ":"), sort_keys=True)


# ---- a town's mayor filed under the whole country ----
# Croatia's 666 mayors and deputy mayors, Brazil's 145 and Austria's 41
# came with no place attached, so they sat on the national chart beside
# the president. The place is in the title; the post moves to it.
RX_MAYOR = re.compile(r"^(?P<role>[^,]*?\b(?:mayor|burgomaster)\b[^,]*?)(?:\s*,\s*|\s+of\s+)(?P<place>[^,]+)$", re.I)
RX_MAYOR_AFTER = re.compile(r"^(?P<place>[^,]+?)\s+mayor$", re.I)
# Brazil writes a town as "TRABIJU-SP"; the state tells one Bom Jesus from the next
BR_UF = {"AC": "Acre", "AL": "Alagoas", "AP": "Amapá", "AM": "Amazonas", "BA": "Bahia", "CE": "Ceará",
         "DF": "Distrito Federal", "ES": "Espírito Santo", "GO": "Goiás", "MA": "Maranhão",
         "MT": "Mato Grosso", "MS": "Mato Grosso do Sul", "MG": "Minas Gerais", "PA": "Pará",
         "PB": "Paraíba", "PR": "Paraná", "PE": "Pernambuco", "PI": "Piauí", "RJ": "Rio de Janeiro",
         "RN": "Rio Grande do Norte", "RS": "Rio Grande do Sul", "RO": "Rondônia", "RR": "Roraima",
         "SC": "Santa Catarina", "SP": "São Paulo", "SE": "Sergipe", "TO": "Tocantins"}


def place_key(s):
    """must fold exactly as build_holders.place_key and the page's holdKey"""
    import build_holders as BH
    return BH.place_key(s)


def mayor_place(p, cq):
    """(key, in) for a national post that is plainly a town's mayor, else None"""
    if p.get("q") or p.get("src"): return None
    t = p.get("l", "")
    m = RX_MAYOR.match(t) or RX_MAYOR_AFTER.match(t)
    if not m: return None
    place = m.group("place").strip()
    if re.search(r"\b(district|association|office|council of)\b", place, re.I): return None
    within = None
    u = re.match(r"^(.+?)\s*-\s*([A-Z]{2})$", place)
    if u and cq == "Q155" and u.group(2) in BR_UF:
        place, within = u.group(1), place_key(BR_UF[u.group(2)])
    k = place_key(place)
    return ("n:" + k, within) if k else None


def relocate(nat, cq, count=None):
    """split a country's national list into what stays and what moves to a town"""
    count = count if count is not None else {}
    stay, move = [], []
    for p in nat:
        hit = mayor_place(p, cq)
        if not hit:
            stay.append(p); continue
        r = {k: v for k, v in p.items() if k not in ("o",)}
        r["lv"] = "m"
        if hit[1]: r["in"] = hit[1]
        move.append((hit[0], r))
        count["mayor moved to its town"] = count.get("mayor moved to its town", 0) + 1
    return stay, move


def fnv(s):
    h = 0x811C9DC5
    for b in s.encode("utf-8"):
        h ^= b
        h = (h * 0x01000193) & 0xFFFFFFFF
    return h


SHARD_BYTES = 180_000


def write_area(cq, A):
    """the same layout build_holders writes: FNV-1a(key) mod shard count"""
    d = os.path.join(OUT, cq)
    if os.path.isdir(d):
        for f in os.listdir(d): os.unlink(os.path.join(d, f))
    if not A:
        if os.path.isdir(d): os.rmdir(d)
        return 0
    os.makedirs(d, exist_ok=True)
    size = sum(len(json.dumps(r, ensure_ascii=False)) for rs in A.values() for r in rs)
    sh = max(1, -(-size // SHARD_BYTES))
    parts = {}
    for k, rs in A.items(): parts.setdefault(fnv(k) % sh, {})[k] = rs
    for i in range(sh):
        P = parts.get(i, {})
        with open(os.path.join(d, f"{i}.json"), "w", encoding="utf-8") as f:
            f.write("{\n" + ",\n".join("%s:%s" % (json.dumps(k), dumps(sorted(P[k], key=lambda r: r["l"])))
                                       for k in sorted(P)) + "\n}\n")
    return sh


def main():
    dry = "--dry" in sys.argv
    count, before, after = {}, 0, 0
    ixp = os.path.join(OUT, "index.json")
    ix = json.load(open(ixp, encoding="utf-8"))
    for cq in sorted(ix["c"]):
        nat = []
        np_ = os.path.join(OUT, cq + ".json")
        if os.path.exists(np_): nat = json.load(open(np_, encoding="utf-8"))["p"]
        A = {}
        ad = os.path.join(OUT, cq)
        if os.path.isdir(ad):
            for sh in os.listdir(ad): A.update(json.load(open(os.path.join(ad, sh), encoding="utf-8")))
        before += len(nat) + sum(len(v) for v in A.values())
        nat, move = relocate(tidy(nat, count), cq, count)
        for k, r in move: A.setdefault(k, []).append(r)
        A = {k: v for k, v in ((k, tidy(v, count)) for k, v in A.items()) if v}
        nat.sort(key=lambda r: (0 if r.get("hd") else 1, r["l"]))
        after += len(nat) + sum(len(v) for v in A.values())
        if dry: continue
        if nat:
            with open(np_, "w", encoding="utf-8") as f:
                f.write('{"q":%s,"p":[\n%s\n]}\n' % (json.dumps(cq), ",\n".join(dumps(r) for r in nat)))
        elif os.path.exists(np_): os.unlink(np_)
        sh = write_area(cq, A)
        ix["c"][cq] = {"n": len(nat), "a": sum(len(x) for x in A.values()), "k": len(A), "sh": sh,
                       "h": sum(len(r["h"]) for r in nat) + sum(len(r["h"]) for rs in A.values() for r in rs)}
    if not dry:
        ix["tidied"] = "round 39"
        with open(ixp, "w", encoding="utf-8") as f:
            json.dump(ix, f, ensure_ascii=False, separators=(",", ":"))
    print(f"posts {before} -> {after}")
    for k, v in sorted(count.items(), key=lambda x: -x[1]): print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
