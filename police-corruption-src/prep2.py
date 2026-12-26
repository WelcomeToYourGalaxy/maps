# -*- coding: utf-8 -*-
"""Adds three country series to data/series2.json (26 December 2026).
 - polcor: share of people who say most or all police are corrupt. Afrobarometer Policy Paper 112, Table 2 (38 countries, 2024/2025) and the
   'corruption by institution' block of Transparency International's Global Corruption Barometer country cards (Asia 2020, Latin America and the
   Caribbean 2019, European Union 2021). Parsed by ../../work/polcor.py from the report texts.
 - duty: what courts have ruled about a duty on police to protect a person (categories; see pages.py Method).
 - solved: people convicted per ten homicide victims, by region (UNODC Global Study on Homicide 2023, three regional figures)."""
import json, os, re
HERE=os.path.dirname(os.path.abspath(__file__))+"/"; W=os.environ.get("WORK","/home/claude/work/")
ISO=json.load(open(W+"cty_iso.json"))
AL={"South Korea":"Korea, Rep.","Congo-Brazzaville":"Congo, Rep.","Côte d'Ivoire":"Cote d'Ivoire","São Tomé and Príncipe":"Sao Tome and Principe","Gambia":"Gambia, The","Bahamas":"Bahamas, The","Venezuela":"Venezuela, RB",
    "Slovakia":"Slovak Republic","Czechia":"Czech Republic","Türkiye":"Turkiye","Vietnam":"Viet Nam","Cabo Verde":"Cabo Verde"}
def iso(n):
    for c in (AL.get(n,n), n):
        if c in ISO: return ISO[c]
    raise KeyError(n)
p=json.load(open(W+"polcor.json")); polcor={}
SRC={"afr":"Afrobarometer 2024/2025","asia":"GCB Asia 2020","lac":"GCB Latin America and the Caribbean 2019","eu":"GCB European Union 2021"}
for k in ["eu","lac","asia","afr"]:
    for n,v in p[k].items(): polcor[iso(n)]=[v[0],v[1],SRC[k]]
assert len(p["afr"])==38 and round(sum(v[0] for v in p["afr"].values())/38)==48
assert polcor[iso("Thailand")][0]==37 and polcor[iso("Sierra Leone")][0]==73 and polcor[iso("Mexico")][0]==69
COE="Albania, Andorra, Armenia, Austria, Azerbaijan, Belgium, Bosnia and Herzegovina, Bulgaria, Croatia, Cyprus, Czechia, Denmark, Estonia, Finland, France, Georgia, Germany, Greece, Hungary, Iceland, Ireland, Italy, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Moldova, Monaco, Montenegro, Netherlands, North Macedonia, Norway, Poland, Portugal, Romania, San Marino, Serbia, Slovakia, Slovenia, Spain, Sweden, Switzerland, Türkiye, Ukraine, United Kingdom".split(", ")
IAC="Argentina, Barbados, Bolivia, Brazil, Chile, Colombia, Costa Rica, Dominican Republic, Ecuador, El Salvador, Guatemala, Haiti, Honduras, Mexico, Nicaragua, Panama, Paraguay, Peru, Suriname, Uruguay".split(", ")
assert len(COE)==46 and len(IAC)==20
duty={}; miss=[]
def put(d,n,v,y,tip):
    try: d[iso(n)]=[v,y,tip]
    except KeyError: miss.append(n)
for n in COE: put(duty,n,2,1998,"bound by the European Court of Human Rights, Osman v. United Kingdom")
for n in IAC: put(duty,n,2,2009,"accepts the Inter-American Court of Human Rights, which ruled in the Cotton Field case against Mexico")
put(duty,"Canada",1,1998,"Jane Doe v. Metropolitan Toronto Police: police held liable for not warning women of a known serial rapist")
put(duty,"South Africa",1,2001,"Carmichele v. Minister of Safety and Security: the state can be liable for failing to protect")
put(duty,"United Kingdom",3,2015,"Michael v. Chief Constable of South Wales Police: no duty of care in negligence; a human rights claim may still be brought")
put(duty,"United States",4,2005,"Castle Rock v. Gonzales: no constitutional right to have a protection order enforced")
hom=open(HERE+"../homicide.html",encoding="utf-8").read(); m=re.search(r"const D = ",hom); hd,_=json.JSONDecoder().raw_decode(hom[m.end():])
solved={}; REGV={"Europe":1,"Asia":2,"Americas":3}
for c in hd["countries"]:
    if c["region"] in REGV and len(c["code"])==3: solved[c["code"]]=[REGV[c["region"]],2021,c["region"]]
print("polcor",len(polcor),"duty",len(duty),"solved",len(solved),"missing",miss)
print({k:sum(1 for v in duty.values() if v[0]==k) for k in (1,2,3,4)}, {k:sum(1 for v in solved.values() if v[0]==k) for k in (1,2,3)})
json.dump({"polcor":polcor,"duty":duty,"solved":solved},open(HERE+"data/series2.json","w"),ensure_ascii=False,separators=(",",":"))
