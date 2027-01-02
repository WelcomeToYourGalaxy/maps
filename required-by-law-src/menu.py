# -*- coding: utf-8 -*-
"""The twelve families of law, the four tests, and the data of the single laws (reference, place, people).
What the page shows as entries are the legal regimes in regimes.txt.

flag 1 = shown in red: the reason its makers gave does not hold, on one of the four tests below.
flag 0 = shown in grey: its reason was put to the same four tests and none is clearly met. "g" says which of four kinds of grey it is.

Each entry: what it does, the reason its makers gave (why), and for a red entry which test it fails and on what evidence (fail).
"wp" is the English Wikipedia article used to check the entry's name, date and, for United States Supreme Court rulings,
the judges in the majority. "wpp" is the Wikipedia article whose coordinates place the entry on the map."""

FAM = [
 ("co", "Companies", "What a company is, who controls it and whose interest it must serve."),
 ("li", "Liability and insolvency", "Who pays when a company cannot or will not: owners, parent companies, lenders or the people harmed."),
 ("pr", "Property: land, minerals and ideas", "Who may own land, what lies under it and what people invent, and when a government may take it."),
 ("ma", "Contracts, credit and markets", "Which promises courts enforce, and the rules for lending, competition and financial markets."),
 ("wk", "Work", "The terms on which one person may be made to work for another."),
 ("ha", "Harm and the courts", "Who may sue over an injury, in which court, against whom and for how much."),
 ("en", "Land, water and air", "What may be released into the environment and taken out of it, and who answers for the damage."),
 ("cr", "Crime and punishment", "What counts as a crime when a company or an official commits it, and what the state may take as punishment."),
 ("po", "Politics and speech", "Who may pay for elections and for influence over lawmakers, and what counts as protected speech."),
 ("st", "The state's own powers", "What a government may do, sell or keep secret, and when it and its officials can be sued."),
 ("tx", "Tax and public money", "Where profit is taxed, at what rate, and what may be hidden from the tax collector."),
 ("xb", "Across borders", "Trade, investment and debt between countries, and the law that follows a company or a government abroad."),
]
FAMK = [f[0] for f in FAM]
KINDS = {"D": "Doctrine", "R": "Court ruling", "S": "Statute or regulation", "T": "Treaty or international text", "C": "Constitutional text"}
TESTS = {
 "A": ("Taken back", "The body that made the rule, or its successor, has since withdrawn the reason, or the rule breaks a commitment the same state has signed."),
 "B": ("Disproved", "The facts the reason rested on turned out to be false, or the benefit it promised did not arrive."),
 "C": ("Stretched", "The rule is applied to cases, or kept for a time, that its reason never covered."),
 "D": ("One-sided", "The reason counts the gain to the rule's maker or to one named group and leaves out a documented, larger cost to people who had no say."),
}
M = []
GREYS = {
 "P": ("A check on the rules in red", "This rule limits what the rules in red allow. Its reason stands."),
 "H": ("Its reason stands", "The reason given was put to the four tests and holds on the evidence I know."),
 "Q": ("Disputed", "People who have studied this rule disagree about its effects, and no test is clearly met either way."),
 "N": ("A building block", "A basic tool of the law that the rules in red and the checks on them both rest on. Its reason stands."),
}
def I(fam, flag, kind, y, n, place, c, wpp, what, why, fail="", test="", wp="", url="", ppl=None, big=0, ll=None, sc=False, ch="", g=""):
    assert fam in FAMK and kind in KINDS and flag in (0, 1), n
    assert (flag == 1) == bool(fail and test), n
    assert all(t in TESTS for t in test), n
    M.append(dict(fam=fam, flag=flag, kind=kind, y=y, n=n, place=place, c=c, wpp=wpp, what=what, why=why, fail=fail, test=test, wp=wp, url=url, ppl=list(ppl or []), big=big, ll=ll, sc=sc, ch=ch, g=g))
