#!/usr/bin/env python3
"""Turn the plant hazard notes (pfaf_hazards.json, from fetch_pfaf.py) into short lists of what each note names:
the harmful substance or effect, the plant parts it is tied to, and the conditions given. No sentence is copied.

    python3 eating-src/hazards/make_hazards.py RAWDIR/pfaf_hazards.json

Writes hazards.json {binomial: [[what, [parts], [conditions]], ...]} next to this script. A note that only says the
risk is known in related species, not this one, gets the condition "known in related plants". Notes that name nothing
from the lists below are left out, and the food keeps only its own warning line."""
import json, os, re, sys
WHAT = [
    (r"hydrogen cyanide|hydrocyanic|cyanogenic|prussic|\bcyanide", "cyanide-releasing compounds"),
    (r"oxalic|oxalate|oxylate", "oxalic acid or oxalates"),
    (r"saponin", "saponins"), (r"alkaloid", "alkaloids"), (r"solanine|glycoalkaloid", "solanine"),
    (r"cardiac glycoside|cardenolide", "heart-affecting glycosides"), (r"thiaminase", "thiaminase"),
    (r"\bnitrates?\b", "nitrates"), (r"selenium", "selenium"), (r"tannin", "tannins"), (r"\blectin|haemagglutinin|hemagglutinin", "lectins"),
    (r"trypsin inhibitor|protease inhibitor", "trypsin inhibitors"), (r"coumarin", "coumarins"), (r"urushiol", "urushiol"),
    (r"psoralen|furanocoumarin|photosensiti|photodermatitis|photo-sensiti", "sensitivity to sunlight"),
    (r"hypoglycin", "hypoglycin"), (r"latex|milky sap", "latex"), (r"resinoid|\bresins?\b", "resins"),
    (r"allerg", "allergic reactions"), (r"dermatitis|\brash\b|skin irritation|irritate the skin", "skin irritation"),
    (r"hallucinogen|hallucinat", "hallucinations"), (r"carcinogen", "cancer-causing compounds"),
    (r"abortion|abortifacient|miscarri", "miscarriage"), (r"\bhairs\b|glochid|spines|barbed", "irritating hairs or spines"),
    (r"vomit|emetic|nausea", "vomiting"), (r"diarrh|purgative|laxative", "diarrhoea"),
    (r"fish poison|stupefy fish|kill fish", "poisonous to fish"),
    (r"poison|toxic|toxin", "poisonous"), (r"irritant|irritat", "irritation"),
]
PARTS = [(r"\bseed ?pods?\b|\bpods?\b", "pods"), (r"\bseeds?\b|\bkernels?\b|\bstones?\b|\bpits?\b", "seeds"),
         (r"\bleaf\b|\bleaves\b|foliage|needles", "leaves"), (r"\bbark\b", "bark"), (r"\broots?\b|tubers?|rhizome", "roots"),
         (r"\bunripe fruit|green fruit", "unripe fruit"), (r"\bfruits?\b|\bberr(y|ies)\b|\bpulp\b|\bflesh\b", "fruit"),
         (r"\bsap\b|\blatex\b", "sap"), (r"\bflowers?\b|pollen", "flowers or pollen"), (r"\bstems?\b|\bshoots?\b", "stems or shoots"),
         (r"\bskin\b(?! (irrit|rash|reaction|allerg|contact|problem))|\bpeel\b|\brind\b", "skin or peel"), (r"\bhairs?\b|glochids|spines", "hairs or spines"), (r"\bwood\b|sawdust", "wood")]
COND = [(r"\braw\b|uncooked", "raw"), (r"unripe|\bgreen\b(?! leaves)", "unripe"), (r"large quantit|excess|in quantity|large amounts|high doses", "in large amounts"),
        (r"pregnan", "in pregnancy"), (r"some people|sensitive people|susceptible", "in some people"), (r"children", "in children"),
        (r"rheumatism|arthritis|gout|kidney stones|hyperacidity", "for people with gout, arthritis or kidney stones"),
        (r"cooking|cooked|boiling|blanching|leaching|drying", "reduced by cooking, soaking or drying"), (r"handling|contact|touch|gloves", "on handling"),
        (r"sprouting|germinat", "when sprouting"), (r"not (been )?substantiated|unconfirmed|not (been )?confirmed", "not confirmed")]
NOT_THIS = r"no individual reports regarding this species|no specific mention has been seen for this species|no records for this species|not all species are|no reports (have been seen )?(for|regarding) this species"


def parse(txt):
    out, seen, prev = [], set(), None
    related = bool(re.search(NOT_THIS, txt, re.I))
    txt = re.sub(r"\[[^\]]*\]", "", txt).replace("(", ". ").replace(")", ". ")
    for sent in re.split(r"(?<=[.;])\s+|(?<=[a-z])\s+(?=[A-Z][a-z])", txt):
        low = sent.lower()
        # a part that the note says is free of it ("but not in their fruits") is not a part it is in
        low_p = re.sub(r"\b(not|except|excluding|apart from)( in| on)?( the| their| its)?( \w+){0,2}?( (fruits?|seeds?|leaves|flowers?|pulp|flesh|roots?|bark))+", " ", low)
        if re.search(r"used (as|to) |used for|for hunting|arrow", low) and "fish" not in low: continue
        whats = []
        for pat, nm in WHAT:
            if re.search(pat, low) and nm not in whats: whats.append(nm)
        if not whats: continue
        if len(whats) > 1 and "poisonous" in whats: whats.remove("poisonous")
        if len(whats) > 1 and "irritation" in whats: whats.remove("irritation")
        # "This toxin is found mainly in the leaves and seed": the parts belong to what the last sentence named
        if whats == ["poisonous"] and prev and re.match(r"\s*(this|the|these|that) (toxin|poison|substance|compound|chemical)s?\b", low): whats = [prev]
        prev = whats[0]
        parts = [nm for pat, nm in PARTS if re.search(pat, low_p)]
        if "unripe fruit" in parts and "fruit" in parts: parts.remove("fruit")
        if "pods" in parts and "seeds" in parts and re.search(r"seed ?pods?", low): parts.remove("seeds")
        conds = [nm for pat, nm in COND if re.search(pat, low)]
        if related: conds.append("known in related plants")
        for w in whats:
            if w in parts: parts.remove(w)
            if w == "irritating hairs or spines" and "hairs or spines" in parts: parts = [x for x in parts if x != "hairs or spines"]
            key = (w, tuple(parts), tuple(conds))
            if key in seen: continue
            seen.add(key); out.append([w, parts, conds])
    # merge entries that name the same thing
    merged = {}
    for w, p, c in out:
        m = merged.setdefault(w, [w, [], []])
        m[1] += [x for x in p if x not in m[1]]; m[2] += [x for x in c if x not in m[2]]
    return list(merged.values())


def main():
    raw = json.load(open(sys.argv[1]))
    res = {}
    for nm, txt in raw.items():
        if not txt or re.match(r"\s*none known", txt, re.I): continue
        p = parse(txt)
        if p: res[nm] = p
    json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "hazards.json"), "w"), separators=(",", ":"), sort_keys=True)
    print(len(raw), "notes,", len(res), "with something named")


if __name__ == "__main__":
    main()
