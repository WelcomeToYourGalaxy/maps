import time, pickle, json, gzip, os, sys, collections, geonamescache
D='/home/claude/data'; OUT=D+'/shards'; os.makedirs(OUT,exist_ok=True)
B=pickle.load(open(D+'/built2.pkl','rb'))
S=B['SOURCES']; SCH=B['SCH']; M=B['META']; shards=B['shards']
gc=geonamescache.GeonamesCache()
CONT={}
for cc,c in gc.get_countries().items(): CONT[c['name']]=c['continentcode']
ALIAS={'Türkiye':'Turkey','Hong Kong SAR':'Hong Kong','Czechia':'Czechia','Macao SAR':'Macao',
       'Korea, South':'South Korea','Russia':'Russia'}
REG=[('Multilateral — UN and other global bodies',{'United Nations','Global','Other','?','',None}),
     ('United States',{'United States'}),('European Union institutions',{'European Union'}),
     ('United Kingdom',{'United Kingdom'}),('Canada',{'Canada'}),('Russia & Ukraine',{'Russia','Ukraine'})]
CONTREG={'EU':'Europe — national lists','AS':'Asia & Pacific','OC':'Asia & Pacific',
         'AF':'Africa','SA':'Latin America & Caribbean','NA':'Latin America & Caribbean'}
MENA={'Turkey','Türkiye','Israel','Saudi Arabia','Palestine','Qatar','United Arab Emirates','Iraq','Jordan',
      'Iran','Tunisia','Egypt','Morocco','Algeria','Libya','Lebanon','Syria','Kuwait','Bahrain','Oman','Yemen'}
def region(cl):
    for nm,s in REG:
        if cl in s: return nm
    if cl in MENA: return 'Middle East & North Africa'
    c=CONT.get(ALIAS.get(cl,cl))
    if c: return CONTREG.get(c,'Other authorities')
    return 'Other authorities'
used=set()
for rows in shards.values():
    for r in rows: used.update(r[4])
cnt=collections.Counter()
for rows in shards.values():
    for r in rows:
        for i in r[4]: cnt[i]+=1
groups=collections.defaultdict(list)
for i in sorted(used):
    t=S[i]; m=M.get(t) or {}
    groups[region(m.get('cc') or 'Other')].append(i)
ORDER=['Multilateral — UN and other global bodies','United States','European Union institutions',
       'United Kingdom','Russia & Ukraine','Europe — national lists','Middle East & North Africa',
       'Asia & Pacific','Canada','Africa','Latin America & Caribbean','Other authorities']
COL=['#8f9aa6','#a3524b','#5c6d94','#6e5c7a','#8c6a5b','#77889e','#9a8468','#5f7a66','#4e6f7a','#86707d','#7d6f5a','#8a8279']
GRP=[]
for k in ORDER:
    if groups.get(k): GRP.append([k,COL[ORDER.index(k)%len(COL)],sorted(groups[k])])
for k in sorted(groups):
    if k not in ORDER: GRP.append([k,'#8a8279',sorted(groups[k])])
SRCMETA=[]
for i,t in enumerate(S):
    m=M.get(t) or {}
    SRCMETA.append([t,m.get('sum','')[:260],m.get('pub','')[:80],m.get('url','')[:120]] if i in used else [t,'','',''])
CATS=[['sanctions','Sanctions','Asset freezes, travel bans and trade restrictions imposed by governments or the UN Security Council. A listing is an executive decision by an authority, not a court verdict.'],
 ['crime','Warrants & criminal entities','People and companies wanted by police or prosecutors, including Interpol notices and national most-wanted lists. A warrant is an accusation that has not been tested in court.'],
 ['debarment','Debarment','Companies and people barred from public contracts or development-bank funding, usually after a finding of fraud, corruption or collusion.'],
 ['regulatory','Regulatory watchlists','Firms and individuals flagged by financial regulators — unauthorised firms, investor warnings and licence refusals.'],
 ['wanted','Wanted lists','Police most-wanted and fugitive notices.'],
 ['special_interest','Special-interest watchlists','Lists compiled for one specific concern, such as forced labour in supply chains or companies tied to a military.'],
 ['enforcement','Enforcement actions','Penalties, prosecutions and regulatory notices already issued against a party.']]
SCHD={'Person':'An individual human being.','Organization':'A body such as a group, movement, agency or association.',
 'Company':'A registered commercial company.','LegalEntity':'An entity whose exact legal form the list does not state — a company, body or group.',
 'Vessel':'A ship, named and usually carrying an IMO number.','Airplane':'An aircraft, usually by tail number.',
 'Security':'A tradable financial instrument such as a bond or share that a list restricts dealing in.',
 'CryptoWallet':'A cryptocurrency address an authority has tied to a listed party.',
 'Address':'A place listed in its own right rather than a party.','Asset':'Property other than a company, ship or aircraft.',
 'Position':'A public office, listed rather than the person holding it.','Associate':'A named relationship between two listed parties.',
 'Employment':'A named employment relationship between a person and a body.','Ownership':'A named ownership relationship between parties.',
 'Directorship':'A named directorship held by a person in a body.','Membership':'A named membership of a person in a body.',
 'Family':'A named family relationship between listed people.','Identification':'An identity document recorded against a listed party.',
 'Sanction':'The designation record itself, rather than the party.','Representation':'A named representation relationship.',
 'Payment':'A recorded payment between parties.','Succession':'A recorded succession between bodies.'}
PREC=[['Street address','The list publishes a street address and it resolves to that address.'],
      ['City or locality','The list publishes a town, city or district; the point sits at its centre, not at the entity’s address.'],
      ['State or province','The list publishes no town, but the address names a state or province; the point sits at the centre of that state.'],
      ['Country only','The list publishes only a country, or an address nothing could resolve; the point sits at the centre of the country’s main landmass.']]
COLS=['sanctions','crime','debarment','regulatory','wanted','special_interest','enforcement']
tot=0; shardmeta=[]
for ci,c in enumerate(COLS):
    rows=shards.get(c) or []
    if not rows: 
        shardmeta.append([c,0,0]); continue
    raw=json.dumps(rows,separators=(',',':'),ensure_ascii=False).encode('utf-8')
    gz=gzip.compress(raw,9)
    open(OUT+'/%s.json.gz'%c,'wb').write(gz)
    shardmeta.append([c,len(rows),len(gz)])
    tot+=len(rows)
    print('%-18s %7d rows  raw %5.1fMB  gz %5.1fMB'%(c,len(rows),len(raw)/1e6,len(gz)/1e6),file=sys.stderr)
NAT=B['NAT']
natcnt=collections.Counter(); sevcnt=collections.Counter()
for rows in shards.values():
    for r in rows:
        ns=r[15] or []
        if not ns: natcnt[-1]+=1; sevcnt[0]+=1
        else:
            for n in ns: natcnt[n]+=1
            sevcnt[max(NAT[n][2] for n in ns)]+=1
catcnt=collections.Counter(); qcnt=collections.Counter(); schcnt=collections.Counter()
for rows in shards.values():
    for r in rows:
        qcnt[r[2]]+=1; schcnt[r[3]]+=1
        for ci in r[14]: catcnt[ci]+=1
SEVD=[['Not stated','The lists this party is on do not say what the designation is for, so no band is assigned.'],
 ['1 \u2014 Exclusion from contracts or a licence','Barred from public contracts, a funding programme or a licence. An administrative penalty, usually about money or performance rather than violence.'],
 ['2 \u2014 Restricted trade','Export controls, military-industrial listings and broad country programmes. The restriction is on what may be sold to the party, or on where it operates.'],
 ['3 \u2014 Financial crime, corruption or an untested warrant','Fraud, laundering, bribery, or an arrest warrant whose offence the list does not publish.'],
 ['4 \u2014 Grave harm to people','Drugs, organised crime and violence, trafficking and forced labour, human-rights abuses, cyber attacks.'],
 ['5 \u2014 Terrorism, war or weapons of mass destruction','Counter-terrorism designations, war and territorial aggression, and nuclear, chemical, biological or missile proliferation.']]
GROUPD={
 'Multilateral \u2014 UN and other global bodies':'Lists issued by the UN Security Council and other bodies that are not a single country. UN listings bind every member state, which then copies them into its own law.',
 'United States':'US federal lists: Treasury (OFAC) sanctions, Commerce export controls, State Department designations, plus federal and state exclusion registers for public programmes.',
 'European Union institutions':'Lists adopted by the Council of the EU and published in the Official Journal. They apply across all member states directly.',
 'United Kingdom':'UK lists since it left the EU sanctions regime: the FCDO sanctions list and the Treasury\u2019s investment bans.',
 'Russia & Ukraine':'Ukraine\u2019s national sanctions register and blacklist, built mainly around the invasion, together with Russia\u2019s own retaliatory listings.',
 'Europe \u2014 national lists':'Lists each European country keeps in addition to the EU\u2019s: national asset freezes, terror-financing registers and company restrictions.',
 'Middle East & North Africa':'National terror-financing and asset-freeze registers across the region, several of them implementing UN Security Council Resolution 1373.',
 'Asia & Pacific':'National sanctions, export-control and terror lists across Asia and the Pacific, including Japan\u2019s end-user lists and Taiwan\u2019s high-tech controls.',
 'Canada':'Canadian lists: autonomous sanctions under the Special Economic Measures Act, listed terrorist entities, and named research organisations.',
 'Africa':'National sanctions and terrorism-financing lists published by African states.',
 'Latin America & Caribbean':'National registers from Latin America, including Argentina\u2019s terrorism register and Brazil\u2019s register of suspended companies.',
 'Other authorities':'Lists whose publisher is not tied to one country.'}
GRP=[[g[0],g[1],g[2],GROUPD.get(g[0],'')] for g in GRP]
gcnt=[0]*len(GRP)
for rows in shards.values():
    for r in rows:
        gs=set()
        for si in r[4]:
            gi=None
            for k,g in enumerate(GRP):
                if si in g[2]: gi=k; break
            if gi is not None: gs.add(gi)
        for gi in gs: gcnt[gi]+=1
meta={'nat':[[n[0],n[1],n[2],n[3]] for n in NAT],'natcnt':[natcnt[i] for i in range(len(NAT))],
      'natnone':natcnt[-1],'sev':SEVD,'sevcnt':[sevcnt[i] for i in range(6)],'gcnt':gcnt,
      'src':SRCMETA,'sch':SCH,'schd':[SCHD.get(s,'') for s in SCH],'grp':GRP,'cnt':[cnt[i] for i in range(len(S))],
      'cats':CATS,'catcnt':[catcnt[i] for i in range(len(COLS))],'prec':PREC,'precnt':[qcnt[i] for i in range(4)],
      'schcnt':[schcnt[i] for i in range(len(SCH))],'shards':shardmeta,'total':tot,
      'unmapped':B['stats'].get('unmapped',0),'nlists':len(used),'built':time.strftime('%Y-%m-%d'),'stamp':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),
      'base':'https://welcometoyourgalaxy.github.io/maps/global_sanctions_data/',
      'plate':'https://welcometoyourgalaxy.github.io/maps/global-sanctions-atlas-plate.webp'}
raw=json.dumps(meta,separators=(',',':'),ensure_ascii=False).encode('utf-8')
open(OUT+'/meta.json','wb').write(raw)
print('meta %.2fMB  total points %d  lists %d'%(len(raw)/1e6,tot,len(used)),file=sys.stderr)
print('groups:',[(g[0],len(g[2])) for g in GRP],file=sys.stderr)
