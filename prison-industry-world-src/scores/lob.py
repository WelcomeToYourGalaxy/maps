# total reported U.S. lobbying per Worth Rises company, Oct 2025 - Sep 2026
import json,re,collections
exec(open('m1.py').read().split("L=json.load")[0].replace("print(ns['SUFFIX'])",""))
def ck(n):
    n=re.split(r'\(|formerly|previously|\bfka\b|f/k/a|d/b/a|\bdba\b',n.replace('l.l.c','llc').replace('L.L.C','LLC').replace('U.S.','US'),flags=re.I)[0]
    k=re.sub(r'\b(llp|lp|l l c|l p)\b',' ',key(re.sub(r'^\W*the\s+','',n,flags=re.I)).strip()); return re.sub(r'\s+',' ',k).strip()
base=lambda n:ck(re.sub(r', The\b','',n))
L=json.load(open('lda.json')); C=collections.defaultdict(list)
for x in L:
    if re.search('on behalf of|o/b/o|obo ',x[2],re.I): continue   # subcontracts, already counted by the lead firm
    C[ck(x[2])].append(x)
def total(ks):
    tot=0
    Q=collections.defaultdict(lambda:[0,0])
    for k in ks:
        for x in C[k]: Q[x[5]][0]+=x[3]; Q[x[5]][1]+=x[4]
    return sum(e if e>0 else i for i,e in Q.values())   # a company that files itself already includes what it pays outside firms
ALIAS={}
VAR={ # extra client names hand-checked as the same company
'Shell':['shell usa','shell oil'],'Citigroup':['citigroup washington'],'HSBC':['hsbc technology services','hsbc latin america holdings','hsbc technology and services usa','hsbc technology services usa'],
'Walgreens Pharmacy':['walgreens','walgreen'],'Goldman Sachs':['goldman sachs group'],'BNP Paribas':['bnp paribas rcc'],"Lowe's":['lowe s companies'],'UBS':['ubs group','ubs americas'],
'Barclays':['barclays us gpf','barclays us gfp'],'Allstate':['allstate insurance'],'Marubeni':['marubeni oil gas'],'Veolia':['veolia north america','veolia nuclear solutions','veolia environnement'],
'Travelers Companies, The':['travelers companies and subsidiaries'],'Deloitte Global':['deloitte'],'CRH':['crh americas','crh americas materials'],'ThyssenKrupp':['thyssenkrupp automotive technology n a'],
'Canon':['canon financial services','canon medical systems usa image safely 360'],'Air Liquide':['air liquide usa'],'NTT DATA':['ntt data services federal government'],'Bridgestone':['bridgestone americas','bridgestone americas holding'],
'Nutrien':['nutrien us'],'Fidelity':['fidelity investments','fmr'],'Thales':['thales usa','thales defense security'],'BlackRock':['blackrock fund services group','blackrock funds services group','blackrock funds services'],
'Henkel':['henkel of america'],'NEC Corporation':['nec of america'],'L3Harris (formerly Harris Corporation)':['l3harris technologies'],'Fujifilm':['fujifilm holdings america'],'Aramark':['aramark services'],
'Universal Health Services':['universal health services uhs'],'Teva Pharmaceuticals':['teva pharmaceuticals usa'],'Trane':['trane technologies'],'Consolidated Edison (dba ConEd)':['consolidated edison of new york'],
'RICOH':['ricoh usa'],'Entergy':['entergy services'],'Avis':['avis budget car rental','avis budget group'],'Baxter':['baxter international','baxter healthcare'],'Waste Connections':['waste connections us'],
'Elbit Systems':['elbit systems of america','elbit systems america'],'AtkinsRealis (formerly SNC-Lavalin and Atkins)':['atkinsrealis nuclear secured'],'DuPont (formerly DowDuPont)':['dupont de nemours','dupont specialty products usa'],
'Simplot Grower Solutions':['simplot'],'Pearson':['pearson education'],'Akamai':['akamai technologies'],'Axon (formerly TASER)':['axon enterprise','axon enterprises'],'ManTech':['mantech international'],
'Modivcare (formerly Providence Services)':['modivcare solutions','modivcare buyer'],'Avaya':['avaya government solutions'],'IDEMIA (formerly OT-Morpho)':['idemia identity security usa','idemia civil identity na'],
'NANA':['nana regional'],'Constellis':['constellis holdings'],'Dewberry':['dewberry engineers'],'Smith & Wesson (aka American Outdoor Brands Corp)':['smith wesson brands'],'NIC (aka egov)':['nic federal','nic federal a division of tyler technologies'],
'Codan':['codan communications'],'Clark Construction':['clark construction group'],'Darktrace':['darktrace holdings'],'LexisNexis':['lexisnexis risk solutions fl'],'Beretta':['beretta usa','beretta holding'],'Volvo':['volvo group north america'],
'Gordian':['gordian group'],'Raytheon Technologies (dba RTX)':['rtx','rtx and affiliates'],'Honeywell Technologies':['honeywell international','honeywell'],'RELX Group':['relx'],'Linde Group, The':['linde'],'ABB Group':['abb'],
'WEX Group (dba Wex Bank)':['wex'],'Sandoz Pharmaceuticals':['sandoz'],'Cerberus':['cerberus capital management'],'Thoma Bravo':['thoma bravo'],'Two Sigma':['two sigma investments'],'Avon Protection':['avon protection systems'],
'InVeris Training (formerly Meggitt Training Systems)':['inveris training solutions'],'Johnson & Johnson':['johnson johnson services'],'WW Grainger':['w w grainger'],'Carlyle Group, The':['carlyle investment management'],'Prudential':['prudential financial']}
DENY={'target hospitality','t mobile association','siemens healthineers','siemens energy','siemens medical solutions usa','coca cola bottling united','stride health','snap finance','snap diagnostics'}
NOMATCH={'Noble','Caliburn','United Solutions Company','EQT AB','Sabre'}
_first=collections.defaultdict(list)
for k in C:
    if k: _first[k.split()[0]].append(k)
def lobby(r):
    if r['n'] in NOMATCH: return None
    b=base(r['n']); ks=set(VAR.get(r['n'],[]))
    if b in C:
        ks.add(b); t=b.split(); ks|={k for k in _first[t[0]] if k.split()[:len(t)]==t and k not in DENY and (len(t)>1 or len(b)>4)}
    ks={k for k in ks if k in C}
    if not ks: return None
    return total(ks),sorted({x[2] for k in ks for x in C[k]})
