# -*- coding: utf-8 -*-
"""Write-ups from worldwide legal and survey sources (data/world.json, made by tools/world/world.py).
Each function returns None (no data), ('ok', short phrase for the closing paragraph) or ('bad', [paragraphs], [sources]).
The first paragraph holds what the source says about the country; the second explains what a rule like that does anywhere."""
import re, zlib, statistics
import constread as CR
WORDS = ['no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen']
def W_(n): return WORDS[n] if 0 <= n < len(WORDS) else str(n)
def pick(i, salt, *o): return o[zlib.crc32((i + salt).encode()) % len(o)]
def join(l, w='and'): return l[0] if len(l) == 1 else ', '.join(l[:-1]) + ' ' + w + ' ' + l[-1]
CCPS = ['Comparative Constitutions Project, Characteristics of National Constitutions, version 5', 'https://comparativeconstitutionsproject.org/download-data/']
VD = ['V-Dem Institute, Varieties of Democracy dataset, version 16 (expert answers for 2025)', 'https://v-dem.net/data/the-v-dem-dataset/']
ECP = lambda u: ['End Corporal Punishment, country report', u]
WK = lambda t, u: ['Wikipedia, ' + t + ' (each entry there cites its own source)', 'https://en.wikipedia.org/wiki/' + u]
def con(W, i):
    c = W[i].get('con')
    if not c: return None
    return [c['title'], c['url']] if 'url' in c else ['Constitute, ' + c['title'], 'https://www.constituteproject.org/constitution/%s' % c['id']]
def csrc(W, i): return [con(W, i)] if 'url' in (W[i].get('con') or {}) else [CCPS] + ([con(W, i)] if con(W, i) else [])   # the constitution, and who read it
# hours read one by one from the constitutions in force
HOURS = {24: 'BGD BOL CHL CPV CYP DNK ECU GRC IND IRQ KEN MKD MYS NPL NRU PAK PRY ROU SSD SYC TWN WSM YEM MMR MDV ISL', 36: 'COL',
         48: 'ALB AND ATG BEL BEN BLZ COD DOM DZA ERI EST ETH FJI GEO GHA GNB HTI KGZ LBR LSO LTU MLI MLT MWI NAM NIC PER POL PRT RUS SGP SOM SRB SVK SWZ TUR UGA UZB VEN XKX ZAF ZWE',
         72: 'ARM DMA ESP GMB GUY KNA LCA MDA SLE SLV UKR'}
HR = {i: h for h, s in HOURS.items() for i in s.split()}
for _i, _e in CR.T.items():
    HR.pop(_i, None)
    if _e['hr']: HR[_i] = _e['hr']
WHO = {1: 'the head of state', 2: 'the prime minister', 3: 'the cabinet', 4: 'parliament', 5: 'the upper house of parliament', 6: 'a judicial council or commission', 7: 'the judges themselves'}

NOCON = {'GBR', 'NZL', 'ISR', 'SAU', 'FRA', 'CAN', 'SWE', 'AUT'}   # the rights sit in several texts, or there is no single constitution to read
# countries whose Comparative Constitutions Project entry is out of date or missing; constread.py takes its place
STALE = {'AFG', 'GNB'} | set(CR.T)
COE = set('ALB AND ARM AUT AZE BEL BIH BGR HRV CYP CZE DNK EST FIN FRA GEO DEU GRC HUN ISL IRL ITA LVA LIE LTU LUX MLT MDA MCO MNE NLD MKD NOR POL PRT ROU SMR SRB SVK SVN ESP SWE CHE TUR UKR GBR'.split())
def who_picks(i, W, X):
    if i in CR.PICK: return ('bad',) + CR.PICK[i]
    c = W[i].get('ccp')
    if not c: return None
    nom = [k for k in range(1, 8) if c.get('supnom_%d' % k) == 1]; ap = [k for k in range(1, 8) if c.get('supap_%d' % k) == 1]
    nm = X['pname'](i); src = csrc(W, i)
    alls = set(nom) | set(ap)
    life = c.get('supterm') == 100 or c.get('supterm') == 88
    if not alls:
        if c.get('supnom_90') == 1 or c.get('supnom_98') == 1 or c.get('supap_98') == 1:
            a = 'The constitution of %s does not say who chooses the judges of the top court. It leaves that to ordinary law or to custom.' % nm
            b = 'A constitution is hard to change and an ordinary law is not. Whoever has a majority in parliament this year can change the way judges get the job. A government that the courts have annoyed will think of it quickly. If a bill with a dull name like "judicial service amendment" turns up, this is the part to read.'
            return ('bad', [a, b], src)
        return None
    if alls <= {1, 2, 3}:
        who = join([WHO[k] for k in sorted(alls)])
        a = pick(i, 'w1', 'In %s, %s alone can choose the judges of the top court. The constitution gives nobody else a vote on it: no parliament, no independent commission.' % (nm, who), 'Who picks the judges of the top court in %s? According to the constitution, %s, and nobody else has to agree.' % (nm, who))
        b = pick(i, 'w2', 'Think about the day one of those judges has to decide a case against the person who appointed them. Nobody needs to make a threat. Whoever appoints them will have picked somebody who is unlikely to cause trouble. Every judge lower down who hopes for the job can see what kind of judge gets it.', 'So the government gets to choose its own referee. When your case is against a neighbour that may make no difference. When it is against a ministry, a police force or a friend of the president, the person deciding it owes their job to the other side.')
        return ('bad', [a, b + ' Many countries have repaired this with a commission of judges, lawyers and members of the public. It has to publish its shortlist, and the government has to explain in public if it rejects a name.'], src)
    if alls <= {4, 5} or (alls <= {1, 2, 3, 4, 5} and 6 not in alls and 7 not in alls):
        who = (join([WHO[k] for k in sorted(nom)]) + ' puts names forward and ' + join([WHO[k] for k in sorted(ap)]) + ' has to agree') if nom and ap and nom != ap else join([WHO[k] for k in sorted(alls)]) + (' makes the choice' if len(alls) == 1 else ' make the choice')
        a = 'Politicians choose the judges of the top court in %s. Under the constitution, %s.' % (nm, who)
        b = 'Having two hands on it is better than one, and it works when they belong to different parties. When the same party holds both, the second vote is a formality, and a few years in power is enough to fill the court with its own people. They then stay long after that party has lost an election. Before you trust a top court, look up who was in power when each judge got the job.'
        return ('bad', [a, b], src)
    return ('ok', 'the constitution gives %s a say in choosing the top judges' % join([WHO[k] for k in sorted(alls) if k in (6, 7)]))

def jud_immunity(i, W, X):
    v = W[i].get('vd', {}).get('juaccnt')
    if v is None: return None
    nm = X['pname'](i)
    if v >= 3: return ('ok', 'according to the specialists V-Dem asks, the authorities %s discipline a judge who has done something seriously wrong' % ('always' if v == 4 else 'usually'))
    a = 'When a judge in %s does something seriously wrong, does anyone remove or punish that judge? The V-Dem project puts that question to specialists on each country. For 2025 their answer was: %s.' % (nm, {0: 'never', 1: 'seldom', 2: 'about half of the time'}[v])
    b = pick(i, 'j1', 'You do not get to choose your judge. If one takes money, shouts at witnesses or jails people out of temper, and nothing happens to them, the next person in front of that bench gets the same. Complaints usually go to a council made up mostly of other judges, and they often never say what they decided.', 'For you this means that winning an appeal is as far as it goes. The judge who treated you unlawfully is back in court the next morning with somebody else\'s life in front of them. Look for a judicial council or an inspectorate, ask in writing how many complaints it received last year and how many judges it disciplined, and publish the answer. If nobody answers, publish that.')
    return ('bad', [a, b], [VD])

def torture(i, W, X):
    v = W[i].get('vd', {}).get('cltort'); c = W[i].get('ccp') or {}
    if v is None: return None
    nm = X['pname'](i)
    if v == 4: return ('ok', 'according to the specialists V-Dem asks, officials do not torture people')
    sil = c.get('miranda') == 2
    if v == 3:
        return ('ok', 'according to the specialists V-Dem asks, officials torture people only in isolated cases') if not sil else ('ok?', '')
    a = {0: 'In %s officials torture people as a matter of routine. According to specialists the V-Dem project asked about 2025, the country\'s leaders approve of it and encourage it.', 1: 'Officials often torture people in %s. According to specialists the V-Dem project asked about 2025, the country\'s leaders do not always order it, but they do nothing serious to stop it.', 2: 'According to specialists the V-Dem project asked about 2025, officials in %s torture people now and then, usually without approval from the top.'}[v] % nm
    b = pick(i, 't1', 'Officers do much of this to close a case. A commander wants a robbery solved, and there is somebody in the cell. A signed confession ends the matter for everyone except the person who signed. People who are being hurt will say whatever makes it stop, so the confession tells you very little about who did it.', 'It usually happens in the first hours, at the police station, before a lawyer or a judge has seen the person. That is when the prisoner signs the confession. Later, in court, the prisoner says that the police beat it out of them. The officer denies it, and the only paper in the file is the confession.')
    b += ' We know what protects people, and it does not cost much. A doctor examines you on arrival. A lawyer comes before the first question. Somebody records the interview. You see a judge within a day or two. If the police take somebody you know, send a lawyer or a relative to the station the same day. Ask the officer on duty to write the person\'s name in the book.'
    if sil: b += ' The constitution here does not promise a right to stay silent, which would help.'
    return ('bad', [a, b], [VD] + ([CCPS] if sil else []))

def lawyer(i, W, X):
    vd = W[i].get('vd', {}); m, w = vd.get('clacjstm'), vd.get('clacjstw'); c = W[i].get('ccp') or {}
    if m is None: return None
    v = min(m, w if w is not None else m); nm = X['pname'](i); w71 = X['IND'].get(i, {}).get('wjp', {}).get('7.1')
    if v >= 3 and (w71 is None or w71 >= .55): return ('ok', 'according to the specialists V-Dem asks, most people can get a fair hearing and a lawyer')
    if v >= 3: a = 'On paper, and mostly in practice, people in %s can bring a case, have a lawyer and appeal.' % nm
    else: a = {0: 'A fair hearing is close to impossible to get in %s.', 1: 'Most people in %s cannot count on a fair hearing, a lawyer or an appeal.', 2: 'Whether you get a fair hearing in %s depends on who you are and where you are.'}[v] % nm + ' That is the picture from the specialists the V-Dem project asked about 2025.'
    if w is not None and w < m: a += ' They rate it worse for women than for men.'
    if w71 is not None: a += ' The World Justice Project, which asks households whether they can get legal advice and afford the courts, gives the country %.2f out of 1.' % w71
    src = [VD] + ([X['WJPL']] if w71 is not None else [])
    if i in NOCON: b = ''
    elif c.get('couns') == 2: b = 'The constitution does not promise you a lawyer after an arrest.'; src.append(CCPS)
    elif c.get('couns') == 1 and c.get('counscos') == 1: b = 'The constitution does promise a lawyer, paid for by the state if you have no money. Whether a lawyer actually comes depends on how much the state spends on legal aid.'; src.append(CCPS)
    elif c.get('couns') == 1: b = 'The constitution gives you the right to a lawyer, and does not say the state will pay for one. Most people the police arrest cannot afford one.'; src.append(CCPS)
    else: b = ''
    b += pick(i, 'l1', ' Without a lawyer you are up against a professional who does this every day, in a language of forms and deadlines. Without one you will not know which questions you can refuse to answer or which papers not to sign. You may have ten days to appeal, and learn about it on the eleventh.', ' Where lawyers are paid by the state they often have far too many cases, and may meet you for the first time in the corridor outside the court. That is the point at which people plead guilty to things they did not do.')
    b += ' If the police arrest you, in any country, the words to remember are "I want a lawyer before I answer". Law schools, unions and churches sometimes run free clinics that the police will not tell you about.'
    return ('bad', [a, b.strip()], src)

def hold(i, W, X):
    c = W[i].get('ccp'); k = W[i].get('con')
    if i in CR.LEFT: return ('ok?', '')
    if not k or not c or i in NOCON: return None
    nm = X['pname'](i); h = HR.get(i); src = csrc(W, i)
    if i in COE: return ('ok', 'the European Convention on Human Rights obliges the police to take anyone they arrest to a judge quickly')
    if h and h <= 48 and c.get('habcorp') == 1: return ('ok', 'the constitution gives the police %d hours to take somebody they arrest to a judge' % h)
    if h and h > 48:
        a = 'In %s the constitution lets the police keep you for up to %d hours before a court has to look at the case. Many others say 24 or 48.' % (nm, h)
    elif c.get('habcorp') != 1:
        a = 'The constitution of %s has no clear ban on locking people up without good reason, and does not say how soon an arrested person must see a judge.' % nm
    else:
        a = ('The charter that Niger\'s officers adopted in 2025' if i == 'NER' else 'The constitution of %s' % nm) + ' says that the police may not lock people up without good reason. It does not put a number on how many hours the police can hold you before a judge has to see you, as the constitutions of %d other countries do.' % len(HR)
    b = 'The police are most likely to beat you or push you into a confession in those first hours. Nobody outside knows where you are. You are tired and frightened, and an officer wants you to sign something. A judge who sees you the next day can notice bruises, ask why you were arrested and send you home.'
    if not h: b += ' The criminal procedure law may set a limit. Look it up, because the police have to obey it even if they do not mention it. But parliament can stretch a limit like that with one vote, and it usually does so in a terrorism law.'
    return ('bad', [a, b], src)

LEFTC = {   # what it means for a person when the promise is missing
 'falseimp': 'If a court convicts you by mistake, you may come out after years with no home and no savings. Then you have to sue the state that locked you up. Where an ordinary law does allow a claim, look for the deadline first, because it can run out while you are still getting used to being free.',
 'examwit': 'If you cannot question the people who accuse you, you cannot show the court that one of them owes you money, or was in another town that day. This comes up most in terrorism, drug and spying cases, where the police say that naming a source would put a life in danger.',
 'miranda': 'If you have no right to stay silent, the court can treat your silence as a sign of guilt. People who are frightened tend to talk. Some of them confess to things they did not do.',
 'speedtri': 'If there is no promise of a prompt trial, a case can wait for years. The witnesses move away and forget, and the accused may spend all that time in a cell.',
 'prerel': 'If the constitution says nothing about going home before the trial, the judge decides, and often money does. Ordinary papers help at that first hearing: a rental contract or a letter from an employer. So does a relative in the room who can say where you live.',
 'pubtri': 'If a court can hold the trial in secret, nobody outside can check what the witnesses said or how the judge behaved.',
 'appeal': 'If there is no promise that a higher court will look again, one judge\'s mistake can cost you twenty years.',
 'presinoc': 'If the constitution does not say that you are innocent until proven guilty, a later law can make you prove that you did not do it, which is often impossible.',
 'debtors': 'If nothing forbids jail for a debt, a court can lock somebody up over unpaid rent or a cheque that the bank refused. A person in a cell cannot earn the money to pay.'}
LEFTN = [('presinoc', 'the right to count as innocent until a court finds you guilty'), ('miranda', 'the right to stay silent'), ('speedtri', 'a trial without long delay'), ('pubtri', 'a trial that the public can watch'), ('examwit', 'a chance to question the people who accuse you'),
         ('appeal', 'a second look by a higher court'), ('prerel', 'the chance to go home while you wait for the trial'), ('falseimp', 'compensation if a court convicts you by mistake'), ('debtors', 'a ban on prison for debt')]
def missing(i, W):
    c = W[i].get('ccp') or {}; o = [k for k, t in LEFTN if k not in ('examwit', 'appeal') and c.get(k) in (2, 98)]
    if c.get('examwit') == 4: o.append('examwit')
    if (W[i].get('con') or {}).get('appeal') is False: o.append('appeal')
    return o
def promises(i, W, X):
    if i in CR.LEFT: return ('bad',) + CR.LEFT[i]
    c = W[i].get('ccp')
    if not c or i in NOCON: return None
    nm = X['pname'](i); m = missing(i, W); doc = {'NER': 'The charter that the officers who took power have put in place of the constitution', 'SYR': 'The constitutional declaration that Syria adopted in March 2025', 'SDN': 'The constitutional document that Sudan adopted in 2019'}.get(i)
    if i in COE: return ('ok', 'the European Convention on Human Rights gives people on trial the basic rights. They can take the country to the court in Strasbourg if it ignores them')
    if len(m) < 3: return ('ok', 'the constitution spells out nearly all the basic rights of a person on trial')
    miss = [t for k, t in LEFTN if k in m]
    first, rest = (miss[:4], miss[4:]) if len(miss) > 5 else (miss, [])
    a = ('%s leaves out some basic rights.' % doc if doc else 'The constitution of %s leaves out some basic rights.' % nm) + ' It does not promise a person on trial any of these: %s.' % join(first, 'or') + (' It also leaves out %s.' % join(rest, 'and') if rest else '')
    y = X['TR']['iccpr'].get(i)
    b = ('The main United Nations treaty on civil rights contains everything on that list, and %s joined it in %d. So the country has already promised these things to other governments.' % (nm, y) if y else
         'The main United Nations treaty on civil rights contains everything on that list. %s has %s.' % (nm[0].upper() + nm[1:], 'signed it but never joined' if y == 0 else 'not joined it'))
    b += ' An ordinary law probably covers most of them, so check the criminal procedure code, the book of rules for criminal trials. The weakness is that the next parliament can change an ordinary law. Parliaments tend to do that after a shocking crime, when few people object.'
    k = [x for x in ('examwit', 'falseimp', 'miranda', 'prerel', 'speedtri', 'appeal', 'presinoc', 'pubtri', 'debtors') if x in m]
    z = zlib.crc32((i + 'lc').encode()) % len(k); two = [k[z], k[(z + 1) % len(k)]]
    e = c.get('excrim'); t = ' '.join(LEFTC[x] for x in two)
    if e in (1, 98): t += ' %s also %s about when the government may hand somebody to another country for trial.' % ({'NER': 'The charter', 'SYR': 'The declaration', 'SDN': 'The document'}.get(i, 'The constitution'), 'sets no conditions' if e == 1 else 'says nothing')
    return ('bad', [a, b, t], csrc(W, i) + [X['ICCPR']])

def comp(i, W, X):
    c = W[i].get('ccp')
    if not c or c.get('falseimp') is None or i in NOCON: return None
    return ('ok', 'the constitution promises something to make up for it if the state jails somebody by mistake') if c['falseimp'] == 1 else ('ok?', '')

def special_courts(i, W, X):
    c = W[i].get('ccp')
    if not c or c.get('judcrts_4') is None: return None
    nm = X['pname'](i)
    if c['judcrts_4'] != 1: return None
    a = 'The constitution of %s sets up military courts, where the judges are officers or answer to the army.' % nm
    b = 'For a soldier who deserts that may make sense. There are two places where it goes wrong. One is when the law lets the army try civilians, for insulting soldiers, for protesting near a base, or during an emergency. An officer who has to please a general is then deciding your case. The other is when officers try their own colleagues for shooting or beating civilians, and give them a light sentence or none. To find out which applies, read the military justice law and look for the words "civilian" and "jurisdiction".'
    return ('bad', [a, b], csrc(W, i))

def prison_labour(i, W, X):
    k = W[i].get('con'); c = W[i].get('ccp')
    if not k or not c: return None
    nm = X['pname'](i)
    if not k.get('lab'): return None
    a = 'The constitution of %s bans forced labour, and then makes an exception for people serving a sentence. So the state can make prisoners work.' % nm
    b = pick(i, 'pl', 'Work can be a good thing in prison, where the days are long. The trouble starts when you cannot refuse, when it pays nothing or next to nothing, and when somebody else makes money out of it. People then leave with no savings, having worked full weeks for years, and go back to families who have been supporting them all that time.', 'Many constitutions have this exception. Countries copied it from each other, often from a colonial text. It often means that the ordinary rules on wages, hours and safety do not cover work done in prison. If you lose a finger on a machine in there, you may find that you were never a worker in the eyes of the law.')
    b += ' Ask the prison service three questions. What is the hourly rate? Who buys the goods? What happens to somebody who refuses?'
    return ('bad', [a, b], [con(W, i)])

def children(i, W, X):
    g = W[i].get('age')
    if not g or g.get('lo') is None: return None
    nm = X['pname'](i); lo, full = g['lo'], g.get('full')
    src = [WK('Age of criminal responsibility', 'Age_of_criminal_responsibility'), X['AGESRC']]
    if lo >= 14: return ('ok', 'the law does not let anyone put a child under %d on trial' % lo)
    if lo <= 0: a = 'The law in %s sets no clear age below which a court cannot try a child.' % nm
    else: a = pick(i, 'a1', 'In %s the police can arrest a child of %s and a court can put them on trial.', 'In %s the police can arrest a child of %s and put them on trial.') % (nm, W_(lo))
    if full and 0 < lo < full <= 21: a += ' At that age it is only for some crimes or with lighter penalties, and the ordinary rules start at %d.' % full
    a += ' United Nations experts on the rights of the child say the age should be at least 14 everywhere.'
    if lo <= 10: b = 'Picture %s-year-old you know. %s are still losing milk teeth, believe most of what adults tell them, and will agree to nearly anything if it means going home. In a police room, an adult can talk a child of that age into confessing in minutes.' % (('an ' if max(lo, 7) == 8 else 'a ') + W_(max(lo, 7)), 'Children of that age')
    else: b = 'At %s most children cannot follow a court hearing, let alone give instructions to a lawyer. They will often say yes to whatever an adult in uniform suggests, because that is what adults have taught them to do.' % W_(lo)
    b += ' Locking up a child takes them out of school and puts them among older offenders. Raising the age does not mean doing nothing about a child who steals or hurts somebody. It means that social services deal with it and not the police.'
    return ('bad', [a, b], src)

CORP = {  # read one by one from the country reports
 'AFG': 'Courts can order flogging under Islamic law.', 'ARE': 'The law allows courts to order flogging.', 'BGD': 'The code of criminal procedure, which dates from 1898, still lets a court have men whipped with up to 30 strokes, and boys under 16 with up to 15.',
 'BRN': 'Whipping is a lawful sentence for a wide range of offences, and a 2018 order sets out the material for the rod.', 'BWA': 'A court can have a man or boy caned for crimes that include assault, robbery and travelling by train without a ticket.',
 'DMA': 'A law from 1881 still lets a High Court judge have a boy under 14 privately whipped, with up to 12 strokes of a tamarind rod.', 'ERI': 'The penal code lets courts have young offenders caned.', 'IRN': 'Flogging is a lawful sentence under the Islamic penal code.',
 'LBY': 'The law prescribes lashes for some offences under Islamic law.', 'MDV': 'Flogging is lawful as a sentence for offences under Islamic law.', 'MRT': 'The criminal code provides for amputation and flogging.', 'QAT': 'Flogging is lawful as a sentence under Islamic law, including for people aged 16 and 17.',
 'SAU': 'Both flogging and amputation are lawful as sentences.', 'SOM': 'Corporal punishment is lawful as a sentence under Islamic law.', 'TON': 'The Criminal Offences Act of 1926 still lets a court have men whipped with up to 26 strokes, and boys under 16 with up to 20.',
 'TUV': 'An island court may still be able to have a boy caned in place of another sentence, under a law of 1965.', 'TZA': 'On the mainland, courts can have men and boys caned, and for some offences a minimum-sentence law requires it.', 'YEM': 'The criminal code provides for amputation, flogging and injuring the offender in return.',
 'MYS': 'Caning is a lawful sentence in the ordinary courts, and the Islamic courts can order it as well.', 'PAK': 'Whipping has not been completely removed from the law.'}
def corporal(i, W, X):
    e = W[i].get('ecp'); nm = X['pname'](i)
    if not e or not e.get('sent'): return None
    u = ECP('https://endcorporalpunishment.org/reports-on-every-state-and-territory/')
    if i in CORP:
        a = 'In %s a court can sentence you to a beating. %s' % (nm, CORP[i]) if i not in ('PAK', 'TUV') else 'In %s a court may still be able to order a beating. %s' % (nm, CORP[i])
        b = 'An official does it as part of the job, on a date and at a place that a written order gives. A higher court can cut a prison term short. It cannot undo a beating. International law forbids cruel, inhuman and degrading punishment, and a deliberate beating ordered by a court is about as plain an example as there is.'
        return ('bad', [a, b], [u])
    if re.search(r'(?i)unlawful|prohibited|abolished|not available|no provision|not a permitted', e['sent'][:400]): return ('ok', 'no court can order a beating for a child')
    return None

GAYX = {'RUS', 'LBN', 'IDN', 'EGY', 'IRQ', 'SWZ'}
def gay(i, W, X):
    g = W[i].get('gay'); nm = X['pname'](i)
    if not g: return None
    u = WK('LGBTQ rights by country or territory', 'LGBTQ_rights_by_country_or_territory')
    S = {'RUS': 'Sex between men has been legal in Russia since 1993. In Chechnya, which is part of Russia, officers have rounded up men they believed to be gay, and killed some of them, without using any law at all.',
         'LBN': 'Prosecutors in Lebanon have used Article 534 of the penal code against gay people. Some judges have refused to apply it. No higher court has settled the question, so the answer depends on which judge you get.',
         'IDN': 'Being gay is not a crime in most of Indonesia. In the province of Aceh it is, and police use morality laws against people elsewhere.',
         'EGY': 'No law in Egypt names it. Courts jail people for it all the same, mostly under a law on debauchery. Sentences can run to many years.',
         'IRQ': 'Iraq made it a crime to be gay in 2024. The sentence is 10 to 15 years in prison.', 'SWZ': 'Sex between men is a crime in Eswatini under the old common law. The country has talked about repealing it, and the police do not enforce it.'}
    if i in S: a = S[i]
    elif re.search(r'(?i)illegal|criminal|penalty', g) and '[No]' in g:
        male = bool(re.search(r'(?i)\bmale illegal', g)); men = 'for men to have sex with men' if male else 'to have sex with somebody of your own sex'
        since = re.search(r'since (?:\d+ \w+ )?(\d{4})', g); pen = re.search(r'(?i)penalty[^:|]*[:|]\s*([^;{]*)', g)
        a = 'In %s it is a crime %s' % (nm, men)
        if since: a += ', and has been since %s' % since.group(1)
        a += '.'
        p = (pen.group(1) if pen else '') ; q = re.sub(r'\([^)]*\)?', '', p).strip(' .')
        if re.search(r'(?i)death|capital|execution|stoning', g): a += ' The law allows the death penalty for it.'
        elif re.search(r'(?i)life (imprisonment|sentence)|to life', p): a += ' The sentence can be life in prison.'
        else:
            n = [int(x) for x in re.findall(r'(\d+)[ -]?(?:years?|year prison)', q)] or [int(x) for x in re.findall(r'(\d+)(?= ?years?)', q)]
            if n: a += ' You can get up to %s in prison.' % ('a year' if max(n) == 1 else W_(max(n)) + ' years')
        if re.search(r'(?i)not enforced|unenforced|in abeyance|unenforceable', g): a += ' The police do not enforce it at the moment.'
        elif re.search(r'(?i)rarely|occasionally', g): a += ' Prosecutors use it now and then.'
        if since and int(since.group(1)) < 1965 and i not in ('ERI', 'ETH') and (re.search(r'\(as |\(Colony|Protectorate', g) or int(since.group(1)) < 1900): a += ' Foreign rulers brought the law in, and nobody has taken it out.'
    else: return ('ok', 'being gay is not a crime')
    b = pick(i, 'g1', 'A law like this does damage even when nobody is in court. It hands every police officer, landlord and angry relative something to use against you. People pay to keep a name out of a file. They do not report a robbery or a rape, because to explain how it happened they would have to confess to a crime.', 'Two adults at home are harming nobody, so the police look for evidence somewhere else. They search a phone, set up a fake date or listen to a neighbour. Even where cases are rare, doctors, employers and schools behave as if the law were watching.')
    b += ' More and more countries have dropped such laws, often because one person took a case to the top court. A lawyer can point to those judgments.'
    return ('bad', [a, b], [u])

def blasph(i, W, X):
    k = W[i].get('bl'); nm = X['pname'](i)
    if not k: return ('ok?', '')
    sev, yr, url = k; src = [['End Blasphemy Laws campaign, country page (last updated %s)' % yr, url]]
    if sev == 'Repealed': return ('ok', 'the country has dropped its law against insulting religion')
    a = {'Death': 'In %s a court can sentence you to death for insulting religion or for leaving it.', 'Prison': 'You can go to prison in %s for insulting a religion.', 'Legal / Defacto': '%s still has a law against insulting religion, though the penalty is usually a fine or another lesser one.', 'Local Restrictions': 'Parts of %s still have laws against insulting religion.'}[sev] % nm
    b = pick(i, 'b1', 'Who decides what counts as an insult? In practice, whoever makes the complaint. It can be a joke, a drawing, a question in a classroom or a post shared by somebody else. People often use these laws to settle other scores, such as a quarrel over land or envy of a shop that is doing well. An accusation is easy to make and hard to answer.', 'These laws are said to protect believers. Most of the people they catch belong to a smaller faith or to none. Others belong to the main one and see it differently. In court the case usually turns on whether somebody says that it offended them.')
    if sev == 'Death': b += ' Where the penalty is death the accusation alone is dangerous, because in several countries crowds have killed people before any trial.'
    else: b += ' Even if the judge throws the case out, it costs months, a lawyer and sometimes a home.'
    return ('bad', [a, b], src)

def abort(i, W, X):
    g = W[i].get('abort'); nm = X['pname'](i)
    if not g: return None
    life, health, rape, fetal, soc, req = [str(x) for x in g]; P = lambda x: bool(re.match(r'(?i)prohibited', x))
    u = WK('Abortion law, table by country', 'Abortion_law')
    if not P(req): return ('ok', 'a woman can choose an abortion early in pregnancy') if re.search(r'(?i)week|limit|permit|day|month|trimester', req) else None
    if not P(soc): return ('ok?', '')
    if P(life): a = 'Abortion is a crime in %s in every case, including when the pregnancy is going to kill the woman.' % nm
    else:
        al = [t for x, t in ((health, 'to protect her health'), (rape, 'after a rape'), (fetal, 'when the foetus has a serious condition'), (soc, 'for economic or social reasons')) if not P(x)]
        no = [t for x, t in ((health, 'to protect her health'), (rape, 'after a rape')) if P(x)]
        a = 'In %s abortion is a crime unless it is done to save the woman\'s life%s.' % (nm, ((', ' if len(al) > 1 else ' or ') + join(al, 'or')) if al else '')
        if no: a += ' The law does not allow it %s.' % join(no, 'or')
    b = pick(i, 'ab', 'When abortion is a crime, hospital staff can report you to the police. A doctor cannot tell a woman who is bleeding after a miscarriage from one who has taken a pill. In some countries hospital staff have reported both. So people arrive late or not at all.', 'Laws like this fall on the people without money. Somebody who can pay travels to another country for a weekend. Somebody who cannot pay goes to whoever will do it, and if it goes wrong has to choose between a doctor who may report her and staying at home.')
    b += ' Prosecutors in some places charge the woman, in others the doctor or the friend who drove her, and in some all three. It is worth finding out before you need to know, and an organisation that works on women\'s health there can tell you without taking your name.'
    return ('bad', [a, b], [u])

def drugs(i, W, X):
    c = W[i].get('can'); nm = X['pname'](i); un = W[i].get('un') or {}
    if not c: return None
    u = WK('Legality of cannabis, table by country', 'Legality_of_cannabis'); src = [u]
    r = c[0]
    def share(k):
        a = un.get('Persons held|' + k); t = un.get('Persons held|Total') ; s = un.get('Persons held|Sentenced')
        if not a: return None
        y, n = a[0]; d = dict(t or []).get(y) or dict(s or []).get(y)
        return (n, y, 100.0 * n / d) if d and n and n < d else None
    sh = share('Acts involving controlled psycho-active substances') or None; po = share('Drug possession')
    ill = bool(re.match(r'(?i)\s*(illegal|prohib)', r)); dec = bool(re.search(r'(?i)decrim', r)); leg = bool(re.match(r'(?i)\s*legal', r))
    if leg: a0 = None
    elif dec: a0 = None
    elif ill: a0 = 'Cannabis, the drug the police find most often, is illegal in %s%s.' % (nm, ', though the police often do not enforce the law' if re.search(r'(?i)unenforced|often', r) else '')
    else: a0 = None
    if not sh and not po and not a0: return ('ok', 'the law %s a little cannabis for your own use' % ('allows' if leg else 'does not make a crime of having')) if (leg or dec) else None
    a = a0 or ('Cannabis is %s in %s, and drug cases still fill a lot of cells.' % ('legal' if leg else 'no longer treated as a crime in small amounts', nm) if (leg or dec) else 'Drug cases fill a lot of cells in %s.' % nm)
    if sh and sh[2] >= 3: a += ' In %s its prisons held %s people for drug offences. That is %s of everyone inside.' % (sh[1], X['num'](sh[0]), X['about'](sh[2]) if sh[2] >= 4 else 'a small share'); src.append(X['UNP'])
    if po and po[2] >= 1: a += ' Having drugs, as opposed to selling them, accounts for %s of them.' % X['num'](po[0]) if sh and sh[2] >= 3 and po[1] == sh[1] and po[0] < sh[0] else ' In %s %s held %s people for having drugs, as opposed to selling them.' % (po[1], 'they' if sh and sh[2] >= 3 else 'its prisons', X['num'](po[0])); src.append(X['UNP']) if X['UNP'] not in src else None
    b = pick(i, 'dr', 'Most of the people caught are at the bottom: users, and people paid a little to carry or hold something. They are easy to find, and the people who run the trade are not. When the police lock up a courier, the sellers find another one the same week. The courier comes out with a criminal record, which makes ordinary work harder to get.', 'Many people meet the police for the first time during a search for drugs. Whom the police choose to search depends on where people live and what they look like. Something the size of a teabag can then decide whether they get a job, a visa or a flat for years afterwards.')
    b += ' The thing to look up is the line between using and dealing. In some countries it is a weight written in the law, and in others it is whatever the officer writes down.'
    return ('bad', [a, b], src)

def migrants(i, W, X):
    g = W[i].get('gdp'); nm = X['pname'](i)
    if not g: return None
    cr = [x for x in g.get('cr') or []]; mx = g.get('mx'); mx = mx if mx and mx[0].isdigit() else None
    if not cr and not mx: return None
    src = [['Global Detention Project, country data', 'https://www.globaldetentionproject.org/countries']]
    def dur(d):
        d = int(d)
        if d >= 700 and d % 365 < 30: return W_(d // 365) + ' years'
        if 355 <= d <= 370: return 'a year'
        if d >= 60: return '%s months' % W_(round(d / 30.4)) if round(d / 30.4) < 19 else '%s months' % round(d / 30.4)
        return '%d days' % d
    a = ''
    if cr:
        kinds = {'entry': 'crossing the border without permission', 'stay': 'staying on without permission', 're-entry': 'coming back after officials sent you away', 'exit': 'leaving without permission'}
        ks = []; 
        for x in cr:
            w = x[0].split()[-1].lower(); t = kinds.get(w)
            if t and t not in ks: ks.append(t)
        top = max(x[1] for x in cr)
        if ks: a = 'In %s a court can send you to prison for %s.' % (nm, join(ks, 'or')) + (' The longest sentence on record is %s, for %s.' % (dur(top), kinds[[x[0].split()[-1].lower() for x in cr if x[1] == top][0]]) if top and [x[0].split()[-1].lower() for x in cr if x[1] == top][0] in kinds else '')
    if mx:
        m = 'Officials can hold you for up to %s while they decide whether to send you away. That was the limit in %s, the last year on record' % (dur(mx[0]), mx[1])
        a += (' ' if a else 'In %s officials can lock you up if you have no papers, even if nobody accuses you of a crime. ' % nm) + m + '.' 
    if not a: return None
    b = pick(i, 'mg', 'This is prison without most of the protections prison comes with. There is often no free lawyer, no fixed end date, and nobody has to prove you did anything except arrive. People who fled a war sit beside people who overstayed a visa, sometimes with their children.', 'Some of the people inside are families. Some are refugees whom the government later accepts. Many say that the hardest part is not knowing when it will end. Somebody convicted of theft has a release date, and they do not.')
    b += ' If this happens to someone you know, ask for the detention order in writing. It has to give a reason, and there is nearly always a deadline for challenging it. Some of these records are several years old, so check the current law.'
    return ('bad', [a, b], src)

def race(i, W, X):
    f = (X['IND'].get(i, {}).get('wpb') or {}).get('for'); m = W[i].get('mig'); nm = X['pname'](i)
    if not f or not m or m[0] < .3: return None
    v, p = f['v'], m[0]; r = v / p
    if v < 8 or r < 1.6: return ('ok?', '')
    a = 'People born abroad make up about %s per cent of everyone living in %s. In its prisons, foreigners make up %s per cent.' % (X['num'](p, 1), nm, X['num'](v, 1))
    a += ' (Some people born abroad are citizens by now, so the real gap is wider.)'
    a += ' That is %s the share you would expect.' % ('about one and a half times' if r < 1.75 else 'about twice' if r < 2.4 else 'about %s times' % W_(int(round(r))) if r < 18 else 'many times')
    b = 'It does not follow that foreigners commit more crime. Look at what happens to one of them at each stage. The police stop them more often, because of how they look or because checking papers is the job. At the bail hearing they have no fixed address and no family nearby, so the judge keeps them in. They may not understand the questions. Courts do not always give them the community sentence that a local would get. Some are inside only because of their papers. Others never lived there, because the police arrested them at the airport. Each step adds a few more, and the last step is the prison count.'
    b += ' If you meet somebody in this position, tell them to ask for their consulate, the office that looks after their country\'s citizens abroad. The police have to call it if they ask, and it can sometimes pay for an interpreter.'
    return ('bad', [a, b], [X['WPBL'](i), ['World Bank, International migrant stock (% of population), {}'.format(m[1]), 'https://data.worldbank.org/indicator/SM.POP.TOTL.ZS']])

def deaths_rate(i, W, X):
    u = W[i].get('un') or {}; d = u.get('d:Total')
    if not d: return None
    held = dict(u.get('Persons held|Total') or [])
    for y, n in d:
        h = held.get(y)
        if h and h >= 300 and n: return (n, y, 1000.0 * n / h, h)
    return None
def deaths(i, W, X):
    r = deaths_rate(i, W, X); nm = X['pname'](i)
    if not r: return None
    n, y, rt, h = r; med = X['MEDDEATH']
    u = W[i]['un']; su = dict(u.get('d:Deaths due to external causes: by suicide') or []).get(y); hom = dict(u.get('d:Deaths due to external causes: by intentional homicide') or []).get(y)
    a = '%s people died in the prisons of %s in %s, out of about %s held there.' % (X['num'](n) if n > 18 else X['Cap'](W_(n)), nm, y, X['num'](h)) if n != 1 else 'One person died in the prisons of %s in %s, out of about %s held there.' % (nm, y, X['num'](h))
    a += ' That is %s in every thousand, %s the middle figure of %s among the countries that report it to the United Nations.' % (X['num'](rt, 1), 'well above' if rt > 1.5 * med else 'above' if rt > 1.1 * med else 'close to' if rt > .9 * med else 'below', X['num'](med, 1))
    ex = []
    if su: ex.append('%s killed themselves' % (X['num'](su) if su > 18 else W_(su)) if su > 1 else 'one died by suicide')
    if hom: ex.append('other people killed %s' % (X['num'](hom) if hom > 18 else W_(hom)))
    if ex: e = join(ex); a += ' ' + e[0].upper() + e[1:] + '.'
    b = pick(i, 'de', 'When you lock somebody up you take over their safety completely. They cannot go to a doctor, leave a room with a violent person in it, or open a window. So every death inside needs an explanation from the state. "Natural causes" often covers an infection that nobody treated. It can also mean a heart attack, with a cellmate shouting for help through the door for an hour.', 'Most prisoners are young adults, an age at which few people die. Some of these deaths follow days of asking for a doctor. Suicides are most likely in the first days after an arrest and after bad news. An officer with ten cells to watch has a better chance of noticing than one with a hundred.')
    b += ' Ask for the inquest or the investigation report on each one, and if there is none, ask why. Countries count these deaths differently. Some send people to hospital to die and then leave them out of the count.'
    return ('bad', [a, b], [X['UND']])

def women(i, W, X):
    w = X['IND'].get(i, {}).get('wpb') or {}; f = w.get('fem'); nm = X['pname'](i)
    if not f or not w.get('total'): return None
    n = w['total']['v'] * f['v'] / 100.0
    if n < 15: return None
    u = (W[i].get('un') or {}).get('Persons held|Total|F') or []
    a = 'About %s of the people in prison in %s are women, %s per cent of the total.' % (X['num'](round(n, -1 if n < 1000 else -2)), nm, X['num'](f['v'], 1))
    med = X['MEDFEM']
    a += ' The middle figure worldwide is %s per cent, so this is %s.' % (X['num'](med, 1), 'high' if f['v'] > 1.35 * med else 'low' if f['v'] < .7 * med else 'ordinary')
    b = pick(i, 'wo', 'Being so few is a problem in itself. Governments plan prisons around men. Women get the spare wing, or one prison for the whole country, sometimes hundreds of kilometres from their children. Clothes, searches, health care and training are all set up for somebody else. Asking for a sanitary towel can mean asking a male guard.', 'Most women in prison have children, and when a mother goes in, the home usually goes with her. Babies may stay in the cell for the first months or years, depending on the country. Then the prison hands them to a relative at the gate. Because there are so few women\'s prisons, a visit can take a whole day\'s travel, and many children simply stop coming.')
    b += ' The United Nations agreed a set of rules for women prisoners in 2010, called the Bangkok Rules. They ask courts to keep a pregnant woman or a mother of small children out of prison wherever they can, and to give a sentence such as community work. Ask whether the judges here have to consider it.'
    return ('bad', [a, b], [X['WPBL'](i), X['BKK']])

def status_crimes(i, W, X):
    v = W[i].get('vd', {}); d, j = v.get('cldiscm'), v.get('meharjrn')
    if d is None or j is None: return None
    dd = min(d, v.get('cldiscw', d)); nm = X['pname'](i)
    if dd >= 3 and j >= 3: return ('ok', 'according to the specialists V-Dem asks, people can talk politics and report the news without much risk of arrest')
    A = {0: 'In %s the state punishes people quickly and harshly for saying what they think about politics, even in private.', 1: 'In %s officials often harass people for giving a political opinion, or do worse.', 2: 'In %s people sometimes get into trouble for giving a political opinion.'}
    a = (A[dd] % nm) if dd in A else 'Most people in %s can say what they think. Reporters are less safe.' % nm
    a += {0: ' No reporter dares to offend the powerful, because something bad would be certain to follow.', 1: ' Reporters who offend the powerful are nearly always harassed, arrested or beaten, and in the end forced to stop.', 2: ' Some reporters who offend the powerful have to stop, and others manage to keep going.', 3: ' Reporters are seldom touched.', 4: ' Reporters are left alone.'}[j]
    a += ' These are the answers specialists gave the V-Dem project about 2025.'
    b = pick(i, 'sp', 'The charge is hardly ever "criticising the government". It is insulting an official, spreading false news, tax evasion, or something to do with extremism. A prosecutor does not have to win. A year of hearings, a seized laptop and a ban on travelling will stop most people, and everybody who knows them.', 'Look for crimes with loose wording. A prosecutor can make words like "false news", "insult", "disturbing public order" and "national unity" fit almost any sentence. The looser the words, the more the prosecutor decides who has broken the law.')
    b += ' If you write about somewhere like this, keep copies outside the country. Agree with a friend when you will check in. Write a lawyer\'s number on paper, and not only in your phone.'
    return ('bad', [a, b], [VD])

def capture_extra(i, W, X):
    """a paragraph added to the section on government pressure"""
    v = W[i].get('vd', {})
    if not v: return None
    s = []
    if v.get('jupurge') in (0, 1, 2): s.append({0: 'In 2025 there was a mass purge of judges', 1: 'In 2025 the government removed a small number of important judges for political reasons', 2: 'In 2025 the government removed a few judges without good reason'}[v['jupurge']])
    if v.get('jupoatck') in (0, 1, 2): s.append({0: 'members of the government attacked the courts in public every day or every week', 1: 'members of the government attacked the courts in public nearly every month', 2: 'members of the government publicly attacked the courts more than once'}[v['jupoatck']])
    if v.get('juhccomp') in (0, 1, 2): s.append({0: 'the government never obeys the top court when it disagrees with a ruling', 1: 'the government seldom obeys the top court when it disagrees with a ruling', 2: 'the government ignores about half of the top court rulings it does not like'}[v['juhccomp']])
    if v.get('juhcind') in (0, 1) : s.append({0: 'when a case matters to the government, the top court always rules its way', 1: 'when a case matters to the government, the top court usually rules its way'}[v['juhcind']])
    if not s: return None
    t = '. '.join(x[0].upper() + x[1:] for x in s) + '.'
    return ['Specialists asked by the V-Dem project about 2025 describe it like this. ' + t, [VD]]

UNC = ['United Nations Office on Drugs and Crime, criminal cases by stage, by country', 'https://data.unodc.org/datareport/cjs-process']
def conv_rate(i, W, X):
    c = W[i].get('conv'); nm = X['pname'](i)
    if not c: return None
    a_, b_, y = c; r = 100.0 * a_ / b_
    if r < 85: return ('ok?', '')
    a = 'In %s, %s people came before the criminal courts in %s, and the courts convicted %s. That is %s in every hundred.' % (y, X['num'](b_), nm, X['num'](a_), X['num'](r, 1 if r > 98 else 0))
    b = pick(i, 'cv', 'If the courts convict nearly everyone, the decision that counts is the one to charge somebody. A prosecutor makes that decision without a judge. Part of the reason may be that prosecutors drop weak cases, which is good. Part of it is that judges trust the file the police hand them and that most people plead guilty. You cannot tell from outside, so ask how many people the courts acquit after they say that they did not do it.', 'A number like that can mean the police nearly always find the right person. It can also mean that the court has stopped checking. The way to tell is to look at the people who said they were innocent and insisted on a trial, and count how many of those walked free. If the ministry of justice does not publish it, that is a good question for a member of parliament to ask.')
    b += ' Countries count these stages in different ways, so treat the exact figure with care.'
    return ('bad', [a, b], [UNC])

LIFE = {'ARG': 35, 'AZE': 25, 'BEL': 15, 'BGR': 20, 'CAN': 25, 'CHN': 13, 'CZE': 20, 'DNK': 12, 'EST': 30, 'FIN': 12, 'GRC': 20, 'IRL': 12, 'LBN': 10, 'LTU': 25, 'ROU': 20, 'SGP': 20, 'SVK': 25, 'SVN': 25, 'NLD': 0, 'NGA': 0, 'SRB': 27, 'POL': 30}
NOLIFE = {'BRA', 'HRV', 'GNB', 'PRT', 'URY', 'NOR'}
# University of San Francisco, appendix by country, 2012: countries whose law allowed life without parole, and the ones it did not cover
USFY = set('ALB BRN BDI COM CUB GHA HUN ISR KAZ KEN LAO LSO LBR MLT MHL NAM NZL PLW SYC SLE SLB SWE TJK TZA TUR UKR UZB ZWE GBR AUS'.split())
USF = ['University of San Francisco School of Law, Cruel and Unusual: U.S. Sentencing Practices in a Global Context (2012), appendix by country', 'https://www.ussc.gov/sites/default/files/pdf/amendment-process/public-comment/20120815/Solter_priorities_comment.pdf']
def life_nopar(i, W, X):
    nm = X['pname'](i); u = WK('Life imprisonment, overview by country', 'Life_imprisonment')
    if i not in LIFE and i not in NOLIFE:
        if i in USFY:
            return ('bad', ['Lawyers at the University of San Francisco went through the sentencing laws of 193 countries in 2012. Fewer than 40 allowed prison for life with no chance of parole, which is early release under supervision, and %s was one of them. The law may have changed since.' % nm,
                'Parole is a hearing where somebody has to look at who a person is now. Take it away and the only way out is a pardon from a politician, who has little to gain from giving one. Somebody who goes in at twenty can still be there at seventy, in a wheelchair. Nobody has to ask whether that makes sense. It also takes away a reason to behave, which makes the prison harder for everyone, staff included. A hearing is not a promise of release. Parole boards often say no.'], [USF])
        return ('ok?', '') if i in X['UN193'] else None
    if i in NOLIFE: return ('ok', 'no civilian court can sentence anybody to prison for life')
    if i not in LIFE: return None
    y = LIFE[i]
    if y == 0: a = 'A life sentence in %s means life. You never get a date on which you can ask to go home. The only way out is a pardon.' % nm
    else: a = 'In %s a person serving life has to wait %s years%s before anybody can consider letting them out.' % (nm, W_(y), ' or more, depending on the crime,' if i in ('CAN', 'BEL', 'CZE', 'CHN', 'POL', 'SRB') else '')
    b = 'People change a great deal in that time, and young people commit most crimes of violence. ' if y >= 20 else ''
    b += 'The point of a hearing is that somebody has to look at who the person is now, and not only at what they did then. Without one, prisons slowly fill with old people who are a danger to nobody and need nursing. It also takes away the reason to behave, which makes the place harder for everyone, staff included. A hearing is not a promise of release. Parole boards often say no.'
    if 0 < y < 15: return ('ok?', '')
    return ('bad', [a, b], [u])

# longest time in a punishment cell, in days, and the longer limit where one applies
SOLD = {'ALB': 14, 'ARG': (15, 'up to 42 for serious offences'), 'AUT': 28, 'BEL': 14, 'BOL': 10, 'BRA': 30, 'CHE': 30, 'CHL': 10, 'COL': 15, 'CZE': 28, 'DNK': 28, 'ESP': 14, 'EST': 90, 'FRA': 30, 'HRV': (14, 'up to three months in very serious cases'),
        'HUN': 25, 'IND': (30, 'and up to three months for people with long sentences'), 'IRL': 3, 'ISR': (7, 'and they can repeat it after a break of a week'), 'ITA': (15, 'and they can impose it again and again'), 'JPN': (30, 'and they can stretch it to 60'), 'LKA': 15, 'MEX': 15, 'NLD': 14,
        'PER': (30, 'and they can stretch it to 45'), 'POL': 28, 'PRI': (45, 'and up to 135 for people who have broken the rules before'), 'ROU': 10, 'SRB': (15, 'and they can stretch it to 30'), 'SVN': 14, 'TUR': 20, 'UKR': 90, 'URY': (10, 'or up to 90 in your own cell'), 'VEN': 15, 'ZAF': (7, 'or 42 if a disciplinary official orders it')}
SOLX = {'HUN': ' Nobody may visit you, and there is no television, radio or newspaper.', 'JPN': ' You may not read, write or get letters, and you go outside for 30 minutes a week.', 'MEX': ' Inspectors have found that in practice people are kept there for much longer.', 'DNK': ' Stays of more than 15 days went from 7 in 2015 to 705 in 2019.', 'CHL': ' There are no visits and no phone calls.', 'POL': ' There are no visits and no phone calls.', 'ROU': ' There are no visits and no phone calls.', 'AUT': ' There are no visits and no phone calls.'}
SHAL = ['Sharon Shalev, Mapping Solitary Confinement (2024), published by the Association for the Prevention of Torture', 'https://www.apt.ch/sites/default/files/2024-01/mapping-solitary-confinement-shalev.pdf']
def solitary(i, W, X):
    d = SOLD.get(i); nm = X['pname'](i)
    if not d: return None
    n, more = d if isinstance(d, tuple) else (d, '')
    if n <= 15 and not more: return ('ok', 'the law limits a stay in a punishment cell to %d days' % n)
    a = 'If you break a rule in a prison in %s, the staff can shut you in a cell alone for up to %s%s.' % (nm, 'three months' if n == 90 else '%d days' % n, ', ' + more if more else '') + SOLX.get(i, '')
    b = 'The United Nations rules for prisons say nobody should be held like this for more than 15 days in a row. After about that long, being alone for 22 hours a day begins to do lasting harm to the mind. People talk to themselves, cannot sleep, and hurt themselves. The prison usually orders it, and not a judge. The offence can be as small as talking back.'
    b += ' These are the limits for punishment. Being kept alone "for security" or "for your own protection" often has no limit at all, so ask about that separately.'
    return ('bad', [a, b], [SHAL, X['MANDELA']])

# ---------------------------------------------------------------- second batch: inspection, survey scores, court costs, trial rights
APT = ['Association for the Prevention of Torture, OPCAT database', 'https://www.apt.ch/knowledge-hub/opcat']
UNOP = ['United Nations Treaty Collection, Optional Protocol to the Convention against Torture', 'https://treaties.un.org/pages/ViewDetails.aspx?src=TREATY&mtdsg_no=IV-9-b&chapter=4&clang=_en']
DB20 = ['World Bank, Doing Business 2020, enforcing contracts (the last edition)', 'https://archive.doingbusiness.org/en/data/exploretopics/enforcing-contracts']
ACE = ['ACE Electoral Knowledge Network, comparative data, restrictions on voting', 'https://aceproject.org/epic-en/CDTable?view=country&question=VR003']

def inspect(i, W, X):
    if i not in X['UN193'] and i != 'PSE' or i in ('TWN', 'XKX'): return None
    n = W[i].get('npm'); nm = X['pname'](i)
    if i == 'BEL': return ('ok?', '')
    b = pick(i, 'in1', 'Only two groups see what happens inside a prison. One is the prisoners, and people often do not believe them. The other is the staff, who may not want to report each other. A visitor who can walk in on a Sunday night without calling first sees what an invited guest does not. There may be a bucket in the corner, a prisoner who has not left the cell since Tuesday, or an empty medicine cupboard.',
             'Staff behave differently when somebody might come through the door. That is most of what inspection does. Prisoners also get one person to talk to who does not work for the prison. And there is a written report that a family or a journalist can ask for.')
    if n and n[0]:
        y = n[0][-4:]; d = n[1] or ''
        if not d or 'nder consideration' in d.lower() or d == 'N/A':
            if int(y) >= 2025: return ('ok?', '')
            a = '%s signed up in %s to a United Nations treaty that lets independent inspectors walk into any prison or police cell. Every country that joins has to choose its own team of inspectors within a year. According to the Association for the Prevention of Torture, which keeps the list, this one has not got a team yet.' % (X['Cap'](nm), y)
            return ('bad', [a, b + ' The government has already made the promise, so you can ask a member of parliament two short questions. Who are the inspectors? When do they start?'], [APT, UNOP])
        return ('ok', 'the country has joined the United Nations treaty on prison inspection and has chosen its inspectors')
    a = 'There is a United Nations treaty under which independent inspectors can walk into any prison or police cell, unannounced, and talk to prisoners in private. Nearly 100 countries have joined it. %s has not%s.' % (X['Cap'](nm), ', although it signed and said it would' if n else '')
    c = ' There may still be somebody who visits, such as an ombudsman, a judge or the Red Cross. Find out three things about them. Can they arrive without warning? Can they speak to a prisoner alone? Can the public read what they write?'
    if i in ('IRL', 'AND', 'SMR', 'MCO'): c = ' Inspectors sent by the Council of Europe do come every few years and publish what they find if the government agrees. Somebody based in the country could come every month.'
    return ('bad', [a, b + c], [APT, UNOP])

def _rk(k, i, X):
    v = [d['wjp'][k] for d in X['IND'].values() if k in d.get('wjp', {})]
    x = (X['IND'].get(i, {}).get('wjp') or {}).get(k)
    return (None, None, None) if x is None else (x, X['ordinal'](1 + sum(1 for q in v if q > x)), len(v))

def investig(i, W, X):
    x, r, n = _rk('8.1', i, X); nm = X['pname'](i)
    if x is None: return None
    if x >= .6: return ('ok', 'according to the World Justice Project survey, the police investigate most serious crimes properly')
    a = 'If somebody robs or attacks you in %s, will anyone find out who did it? The World Justice Project asks households and lawyers whether the police catch criminals, and whether the police and prosecutors have the skills and the money to do it. The answers come to %.2f, %s of %d.' % (nm, x, r, n)
    b = {0: 'This low, most people do not expect an investigation at all. They report a theft only if the insurance asks for the paper. When somebody is killed, the family often has to look for witnesses itself. Some neighbourhoods pay their own guards or take revenge.',
         1: 'In this range the police solve some cases and not many others. Victims with money, time or a relative who knows someone do better. Often an officer opens a file and nobody works on it.',
         2: 'This is a middling result. The police solve cases that have an obvious suspect. The ones that need patient work, such as fraud, trafficking or a killing with no witness, are where things stall.'}[0 if x < .3 else 1 if x < .45 else 2]
    b += pick(i, 'iv', ' Bad police work hurts innocent suspects as well. Police who cannot gather evidence still have to produce results, so they fall back on a confession or on whoever was nearby. If you report a crime, ask for the number of the report and the name of the officer, and keep both.',
              ' Poor investigation also puts the wrong people in prison. If nobody collects fingerprints, phone records or camera footage, the case rests on what one person says they saw, and people are poor at recognising strangers. Keep your own copy of anything you hand in.')
    return ('bad', [a, b], [X['WJPL']])

def rehab(i, W, X):
    x, r, n = _rk('8.3', i, X); nm = X['pname'](i)
    if x is None: return None
    if x >= .6: return ('ok', 'according to the World Justice Project survey, the prisons succeed more often than most in turning people away from crime')
    a = 'A prison sentence ends one day, for nearly everyone, and then the person is your neighbour again. The World Justice Project asks whether the prisons in each country are safe, treat people lawfully and leave them less likely to commit another crime. %s gets %.2f, %s of %d.' % (X['Cap'](nm), x, r, n)
    b = pick(i, 'rh', 'Look at it from the week of release. You have a bus ticket, a phone that no longer works and no papers. Employers ask about your record. The only people whose numbers you have are the ones you shared a cell with. Whether you manage depends on the years before. It helps if you learned to read properly or got a trade, stayed in touch with your family, and got off whatever you were taking.',
             'Most people in prison left school early, and many were drinking, using drugs or ill before they came in. A few hours of class a day, a real job and treatment would cost less than locking the same person up a second time. In crowded prisons these are the first things to go, because there are not enough staff to walk people from the cell to the classroom.')
    b += ' Ask the prison service what share of people come back within two years. Many governments do not count.' if x < .45 else ' Ask the prison service what share of people come back within two years, and what each prison does in the last month of a sentence.'
    return ('bad', [a, b], [X['WJPL']])

def unequal(i, W, X):
    x, r, n = _rk('8.4', i, X); nm = X['pname'](i)
    if x is None: return None
    if x >= .65: return ('ok', 'according to the World Justice Project survey, the police and the courts treat most people alike')
    a = 'Two people do the same thing on the same night. Do they get the same treatment? The World Justice Project asks people in each country about this. It wants to know whether police and judges treat you worse if you are poor, foreign, female or gay, or if you belong to the wrong group or religion. %s gets %.2f, %s of %d.' % (X['Cap'](nm), x, r, n)
    b = {0: 'That is one of the lowest scores.', 1: 'That is a poor score.', 2: 'That is in the middle.'}[0 if x < .35 else 1 if x < .5 else 2] + pick(i, 'uq', ' Nobody writes most of this down. It shows in whom the police stop and whom they let off with a warning. It shows in whose word a judge believes and whom a judge sends home to wait for the trial. Each officer and each judge can explain the single decision. You see the pattern only when you put a few thousand of them side by side.',
         ' The unfairness adds up. Being stopped more often means a longer record. A longer record means no bail. No bail means pleading guilty to get out, and the next judge sees a person with convictions and gives a longer sentence. By the end the figures seem to show that one group commits more crime.')
    b += pick(i, 'uq2', ' If you want to test it where you live, ask for the number of stops, arrests and prison sentences by neighbourhood or by nationality. If they say they do not keep it, ask why not.', ' If it happens to you, write down the time, the place, the badge number and exactly what was said, the same day. A complaint without those details is easy to dismiss.')
    return ('bad', [a, b], [X['WJPL']])

def costs(i, W, X):
    d = W[i].get('db'); nm = X['pname'](i)
    if not d or 'cost' not in d: return None
    c, y = d['cost'], d.get('days') or 0
    if c < 25 and y < 600: return ('ok', 'somebody who took an unpaid debt to court paid about %s per cent of the sum in costs when the World Bank last checked' % X['num'](round(c)))
    a = 'Say somebody in %s owes you money and will not pay. The World Bank worked through a case like that in each country, for a sum equal to two years of average income. Lawyers, court fees and the cost of making the other side pay came to %s per cent of what was owed%s. It took %s days to get the money after filing the case.' % (nm, X['num'](round(c)), ', which is more than you would win' if c > 100 else '', X['num'](round(y)))
    if d.get('court') and d.get('att'): a += ' The court fees alone were %s per cent, and the lawyer %s per cent.' % (X['num'](round(d['court'])) if d['court'] >= 1 else 'under 1', X['num'](round(d['att'])) if d['att'] >= 1 else 'under 1')
    b = pick(i, 'cs', 'For a small sum the share is usually bigger, because fees do not shrink with the claim. Think of a cleaner whose employer has not paid her for a month, or a tenant who wants a deposit back. They do the sum and give up, and employers and landlords know it.',
             'Delay helps whoever can afford to wait. A company can carry a case for years. Somebody owed a month of wages cannot, and will take half the money today. The court records that as a settlement, which means that the two sides agreed.')
    b += ' Before you pay anyone, look for a small claims court, a labour court or legal aid. These are often free or close to it, and few people hear about them.'
    b += ' These figures are from 2019. The Bank stopped the report in 2021, after it found that ' + ('its staff had changed this country\'s own numbers in one or more editions, so treat them with care.' if i in ('CHN', 'SAU', 'ARE', 'AZE') else 'its staff had changed the numbers for four other countries. It has not published these figures in the same form since.')
    return ('bad', [a, b], [DB20])

LAYLAW = {'GBR', 'FRA', 'NZL', 'DEU', 'SWE', 'NOR', 'FIN', 'JPN', 'KOR', 'TWN', 'HKG'}   # by ordinary law: Wikipedia, Jury trial and Lay judge
JURYASK = set('ATG BRB BLZ BHS DMA GRD GUY JAM KNA LCA TTO VCT MLT CHN EST HRV SVK MKD MNE LIE CHE'.split())   # the law may well provide for jurors or lay judges; not checked, so nothing is said
def jury(i, W, X):
    c = W[i].get('ccp')
    nm = X['pname'](i)
    if i in LAYLAW: return ('ok', 'ordinary people help to decide serious criminal cases, as members of a jury or beside the judge')
    if not c or i in NOCON or i in JURYASK or c.get('jury') not in (1, 2): return None
    return ('ok', 'the constitution gives ordinary people a part in criminal trials, as members of a jury or beside the judge') if c['jury'] == 1 else None

# what the constitution says on these is told in the section on promises; here they are only counted
def witnesses(i, W, X):
    c = W[i].get('ccp')
    if not c or i in NOCON or c.get('examwit') not in (1, 2, 3, 4): return None
    return ('ok', 'the constitution lets people on trial see the evidence or question the witnesses against them') if c['examwit'] != 4 else ('ok?', '')

def extradition(i, W, X):
    c = W[i].get('ccp'); e = (c or {}).get('excrim')
    if not c or i in NOCON or e not in (1, 2, 3, 90, 98): return None
    return ('ok', 'the constitution forbids sending people abroad for trial') if e == 2 else ('ok', 'the constitution limits whom the government can send abroad for trial, and for what') if e == 3 else ('ok?', '')

def release(i, W, X):
    if i in I2.BAILH:
        b = pick(i, 'bh', 'Bail is money or a promise that lets you go home while you wait for the trial. You get the money back if you turn up. When the sum is out of reach, two people accused of the same thing get different treatment: one sleeps at home and one sleeps in a cell. The one in the cell loses the job, and is more likely to say guilty just to get out. Ask the court to set the sum by what you earn. Bring a payslip or a letter from an employer.',
            'The point of bail, which lets you go home until the trial, is to make sure that you come back. A sum that you could never raise does not do that. It keeps you in jail, and it does so because you are poor. Judges can use other ways, such as reporting to a police station each week or handing in a passport. A lawyer can ask for one of those instead.')
        return ('bad', [y21(I2.BAILH[i][1]), b], [USE(i, X)])
    c = W[i].get('ccp')
    if not c or i in NOCON or c.get('prerel') not in (1, 2): return None
    return ('ok', 'the constitution says that you can ask for bail, which means going home while you wait for a trial') if c['prerel'] == 1 else ('ok?', '')

# ---------------------------------------------------------------- the 2012 table of sentencing law (data/usf.json) and disappearances (data/wgeid.json)
def _usf(i, k, X): return ((X['USF'].get(i) or {}).get(k) or '').strip().lower()
def adult_court(i, W, X):
    v = _usf(i, 'adult', X); nm = X['pname'](i)
    if re.match(r'no\b', v): return ('ok', 'according to a 2012 survey of the law, adult courts do not try children')
    if not v.startswith('yes'): return None
    soft = 'still appl' in v or 'provisions apply' in v
    a = 'In %s an adult court can try somebody under 18. That was the finding of lawyers at the University of San Francisco, who compared the laws of 193 countries in 2012.%s' % (nm, ' Some of the protections for children still apply there.' if soft else '')
    b = pick(i, 'ad', 'Nobody designed an adult court for a fifteen-year-old. The hearing is usually public, the words are hard to follow, and nobody\'s job is to find out what has been going on at home. A name in the newspaper or on a criminal record at that age can follow a person into every job interview.',
             'A court for children can ask why it happened and order help: school, treatment, a family placement. An adult court mostly chooses between kinds of punishment. Children moved there are also more likely to wait for the trial among adults, who can hurt them.')
    b += ' The law may have changed since 2012. Ask who decides to move the case to an adult court, whether that person listens to the child first, and whether the child can appeal.'
    return ('bad', [a, b], [USF])

def stacking(i, W, X):
    v = _usf(i, 'stack', X); nm = X['pname'](i)
    if re.match(r'(concurrent(?! or)|one sentence)', v): return ('ok', 'according to a 2012 survey of the law, somebody who breaks several laws with one act serves the sentences at the same time, and not one after the other')
    if not re.match(r'(concurrent or consecutive|consecutive)', v): return None
    cap = re.search(r'capped at (\d+) years', v); only = 'only for' in v
    if only: return None
    a = 'One act can break several laws at once: a punch in a shop can be an assault, a disturbance and damage to property. In %s a court %s add the sentences together, so that one starts when the other ends%s. That is how the law stood in 2012, when lawyers at the University of San Francisco compared 193 countries. In most countries they run side by side.' % (nm, 'can choose to' if v.startswith('concurrent or') else 'can', ', up to a total of %s years' % cap.group(1) if cap else '')
    b = pick(i, 'st', 'This gives prosecutors a lot of power before the trial even begins. They can list every offence that fits, show somebody a possible total of forty years, and offer five for a guilty plea. People who did nothing have accepted offers like that.',
             'The total can end up longer than the punishment for a much worse crime. Somebody who wrote ten bad cheques can be facing more years than somebody who seriously injured a person.')
    b += ' If the prosecutor charges you with several things for one act, ask the lawyer early on whether the court would add the sentences up, and whether there is a limit.'
    return ('bad', [a, b], [USF])

def oldlaw(i, W, X):
    v = _usf(i, 'lighter', X); nm = X['pname'](i)
    if v.startswith('yes'): return ('ok', 'according to a 2012 survey of the law, when parliament makes a punishment lighter, people who are already waiting for trial get the lighter one too')
    if not re.match(r'no\b', v): return None
    a = 'Suppose parliament decides that the sentence for an offence is too harsh and cuts it from ten years to two. What happens to the people who are already waiting for trial, or already in prison for it? Lawyers at the University of San Francisco compared 193 countries in 2012. They found that no rule in %s gives those people the lighter sentence. About two thirds of countries have such a rule.' % nm
    b = pick(i, 'ol', 'So two people can share a cell for the same act, one with two years and one with ten, and the only difference is the date on the charge sheet.', 'So people go on serving a sentence that the country itself has decided was wrong, and the only way out is usually a pardon.')
    b += ' When a bill to shorten sentences comes up, read the last few articles, where the dates are. If they do not say that it covers people already sentenced, that is the sentence to ask for.'
    return ('bad', [a, b], [USF, X['ICCPR']])

# year plea deals were written into law or approved by the top court, typed from Langer's table 1; 0 = none found
PLEA = {'AGO': 0, 'ARG': 1997, 'AUS': 1996, 'BEL': 2016, 'BOL': 1999, 'BIH': 2003, 'BRA': 0, 'BGR': 1999, 'CAN': 1995, 'CHL': 2000, 'CHN': 2012, 'COL': 1991, 'CRI': 1996, 'HRV': 2002, 'CZE': 2012, 'ECU': 2000, 'SLV': 1998, 'GBR': 1970, 'EST': 1996, 'FRA': 2004,
        'GEO': 2004, 'DEU': 2009, 'GTM': 1992, 'HND': 1999, 'HUN': 1998, 'IND': 2005, 'IDN': 0, 'ISR': 1972, 'ITA': 1988, 'JPN': 2004, 'LVA': 2004, 'MKD': 2010, 'MYS': 2010, 'MDA': 2003, 'MNE': 2009, 'NZL': 2011, 'NIC': 2001, 'NGA': 2002, 'PAN': 2008, 'PER': 1994,
        'PHL': 1940, 'POL': 1997, 'ROU': 2010, 'RUS': 2001, 'SRB': 2009, 'SVN': 2012, 'ZAF': 1999, 'ESP': 1882, 'CHE': 2007, 'TWN': 2003, 'UKR': 2012, 'USA': 1970, 'URY': 2016, 'VEN': 1993}
PENAL = {'NLD': 2006, 'PRT': 1987, 'KOR': 1954, 'SWE': 1942, 'ARE': 2018}   # no plea deals, but a prosecutor can propose a sentence in writing that stands unless you object
LANG = ['Langer, Plea Bargaining, Conviction Without Trial, and the Global Administratization of Criminal Convictions, Annual Review of Criminology (2021), table 1', 'https://escholarship.org/uc/item/99n2c6vn']
def plea(i, W, X):
    nm = X['pname'](i)
    if i in PENAL:
        a = 'In %s a prosecutor can propose a sentence for a less serious offence in writing. If the court approves it and you do not object in time, you have a conviction without a hearing. The law has allowed it since %d.' % (nm, PENAL[i])
        b = 'It saves everyone a trip to court when the facts are not in dispute. The risk is that you do not open the envelope, or do not understand the letter. It may use legal language, or a language that you do not read. Then you have a criminal record before you have spoken to anybody. If a prosecutor or a court writes to you, look first for the last day on which you can object. Take the letter to a legal advice office before then.'
        return ('bad', [a, b], [LANG])
    y = PLEA.get(i)
    if y is None: return None
    if not y: return ('ok', 'a comparison of 60 countries found no system for trading a guilty plea for a lighter sentence')
    w = {'GBR': 'In England', 'USA': 'In the United States'}.get(i, 'In ' + nm)
    a = '%s the law has allowed plea deals since %d. You admit the crime, or accept the sentence on offer. In return the prosecutor, the lawyer who brings the case for the state, asks for a lighter punishment or drops some of the charges. There is no full trial. The year comes from a law professor at the University of California who compared 60 countries. In 1970 about one in five of them had a way to convict people without a trial. By 2018 almost all of them did.' % (w, y)
    b = pick(i, 'pb', 'A deal can be a relief for somebody who did it and wants to get it over with. Somebody who did not do it faces a different choice. They get two years for certain if they sign, or perhaps ten if they go to trial and the court does not believe them. If you are in jail while you decide, signing may also be the quickest way home. Innocent people do sign.',
             'Nobody checks the case any more. Nobody questions the officer, asks how the police got the confession, or looks at whether they collected the evidence lawfully. A conviction like this is also hard to overturn later, because it rests on your own signature.')
    b += ' Before you accept one, ask the lawyer to show you the evidence and not only the offer. Ask what else you would lose with a conviction, such as your job, your vote or your right to stay in the country.'
    return ('bad', [a, b], [LANG])

# jail for an unpaid fine: every line below is in the 2023 article or its notes
POV = ['Poverty Penalties as Human Rights Problems, American Journal of International Law (2023)', 'https://www.cambridge.org/core/journals/american-journal-of-international-law/article/poverty-penalties-as-human-rights-problems/2C4FFED59EFF533F6CD0CF97CB708E41']
FINES = {
 'JOR': 'In Jordan you go to prison if you do not pay a fine: one day for every ten dinars, for up to a year.',
 'QAT': 'In Qatar you go to prison if you do not pay a fine: one day for every hundred riyals, for up to six months.',
 'DNK': 'In Denmark a court counts a fine in days of your income. Each day that you do not pay for becomes a day in prison.',
 'HUN': 'In Hungary a court counts a fine in days of your income. Each day that you do not pay for becomes a day in prison.',
 'FRA': 'In France a court can give a fine counted in days, and each day you do not pay for becomes a day in prison.',
 'HRV': 'In Croatia a court counts a fine in days of your income. Each day that you do not pay for becomes a day in prison.',
 'ROU': 'In Romania a court counts a fine in days of your income. Each day that you do not pay for becomes a day in prison.',
 'CHE': 'In Switzerland a court counts a fine in days of your income. Each day that you do not pay for becomes a day in prison. About half of all the people who enter Swiss prisons are there over an unpaid fine.',
 'AUT': 'In Austria a court counts a fine in days of your income. Every two days that you do not pay for become a day in prison.',
 'ESP': 'In Spain a court counts a fine in days of your income. Every two days that you do not pay for become a day in prison.',
 'POL': 'In Poland a court counts a fine in days of your income. Every two days that you do not pay for become a day in prison.',
 'FIN': 'In Finland a court counts a fine in days of your income. Every three days that you do not pay for become a day in prison.',
 'GHA': 'In Ghana a judge can keep somebody who does not pay a fine in prison until they pay it. A charity there, the Crime Check Foundation, has raised money since 2018 to pay the fines of people who were serving between three and twelve months for this.',
 'KEN': 'In Kenya a judge can order prison for somebody who does not pay a fine. The country\'s own guidelines for judges admit that many fines are too high. They say that poor people usually cannot pay even a small one and go to prison as a result.',
 'IND': 'In India a judge can order prison for somebody who does not pay a fine, on top of any other sentence.',
 'KOR': 'In South Korea somebody who does not pay a fine has to work in a prison workhouse, for up to three years. In August 2022 the prosecution service said that about 93 per cent of the people held for this had been unable to pay a fine of 5 million won or less, and about 60 per cent a fine of 1 million won or less.',
 'NGA': 'In Nigeria the law tells judges to look at what a person can afford before setting a fine. In practice people are commonly sent to prison because they could not pay.',
 'COD': 'In the Democratic Republic of Congo people who cannot pay their fine often stay in prison with no end date. The United States State Department reported this for 2021.'}
def fines_jail(i, W, X):
    if i not in FINES: return None
    b = pick(i, 'fj', 'The court had decided that the offence was not serious enough for prison. Somebody with savings pays and goes home. Somebody without them goes to prison for the same act. They can lose a job or a room over it, and then the next bill is harder to pay as well.',
             'So two people can do the same thing and get the same fine. One of them has the money and goes home. The other goes to prison. Keeping somebody in a cell also usually costs the state more than the fine was worth.')
    b += ' If you cannot pay a fine, do not wait for the police. Write to the court before the date on the letter and say what you earn. Ask to pay in parts or to do community work. Many countries allow that if you ask in time.'
    return ('bad', [FINES[i], b], [POV])

FIXLIFE = {'CAN', 'GBR', 'IRL', 'FIN', 'TUR'}
def mand_min(i, W, X):
    nm = X['pname'](i)
    if i in ('NLD', 'MLT'): return ('ok', 'according to a 2012 survey of the law, a judge can choose the sentence freely, even for murder')
    if i not in FIXLIFE: return None
    return ('bad', ['In %s the law fixes the sentence for murder in advance. It is life in prison, with a chance of parole, and the judge cannot choose anything else. That is how the law stood in 2012, when lawyers at the University of San Francisco compared it in 28 western countries. In the Netherlands and Malta the judge was free to decide.' % nm,
        'Murder covers very different acts. It can be a killing for money, and it can be somebody in their eighties who ends the life of a husband or wife in great pain. A judge who has heard the whole case can tell one from the other, and with a fixed sentence has to give both the same one. So the prosecutor decides instead, by calling it murder or something less. So if you are following a case like that, the charge is the thing to watch.'], [USF])

WGD = ['United Nations Working Group on Enforced or Involuntary Disappearances, report A/HRC/60/35 (2025), annex II', 'https://documents.un.org/api/symbol/access?s=A/HRC/60/35&l=en']
def vanish(i, W, X):
    if i not in X['UN193'] and i not in X['WG']: return None
    g = X['WG'].get(i); nm = X['pname'](i)
    if not g or not g[0]: return ('ok?', '')
    n, t = g[0], g[1]; num = X['num']
    a = 'The United Nations keeps a list of people whom officials, or somebody acting for them, took away. Nobody has seen them since. For %s there %s %s on it that nobody has explained%s. Cases go back as far as 1980.' % (nm, 'is' if n == 1 else 'are', ('one case' if n == 1 else '%s cases' % (W_(n) if n < 11 else num(n))), ', out of %s it has received' % num(t) if t > n else '')
    b = pick(i, 'va', 'A case gets onto the list only if a relative, or a group working with them, sends in the details. So the real number is higher in places where people are afraid to ask. For the family there is no body, no death certificate and no date. They cannot sell the house, claim a pension or hold a funeral, and some go on visiting police stations for thirty years.',
             'The list depends on families who dare to write, so a short list does not show that it is rare. It usually begins like an ordinary arrest, except that the police station says it has never heard of the person. That is why the first hours matter. If officials take somebody, go to every police station the same day and ask to see the detention book. Get a lawyer to ask a court to order the police to bring the person before a judge.')
    b += ' Families can send a case to the Working Group themselves, without a lawyer and free of charge, and it will put the question to the government.'
    return ('bad', [a, b], [WGD])

ACEX = {'CAN', 'AUT'}   # entries out of date: both countries have since stopped banning prisoners as a group
def disenfranch(i, W, X):
    c = W[i].get('ccp') or {}; nm = X['pname'](i); e = W[i].get('ace') if i not in ACEX else None
    k = e[0] if e else []; has = 'inc' in k or 'prev' in k; cc = c.get('votelim_2') == 1 and i not in NOCON
    if not has and not cc: return ('ok?', '') if e and int(e[1]) >= 2012 else None
    a = []; s = []
    if cc: a.append('In %s the constitution itself allows the state to take the vote away from people with a conviction.' % nm); s += csrc(W, i)
    if has:
        who = 'some or all people serving a prison sentence' if 'inc' in k else 'some people with a conviction'
        t = ('The ACE Electoral Knowledge Network, which keeps a record of election rules, lists %s as shut out of voting' if cc else 'According to the ACE Electoral Knowledge Network, which keeps a record of election rules, %s in ' + nm.replace('%', '%%') + ' cannot vote') % who
        x = []
        if 'inc' in k and 'prev' in k: x.append('some people who have already served their time')
        if 'det' in k: x.append('people who are in jail and have not had a trial')
        t += ('. It also lists %s.' % join(x, 'and')) if x else '.'
        t += ' Its entry was last checked in %s%s.' % (e[1], ', so ask whether the rule has changed since' if int(e[1]) < 2015 else '')
        a.append(t); s.append(ACE)
    b = 'So people who know the police, the courts and the prisons at first hand cannot vote on how they are run. A government can also use it against an opponent, since a conviction can take somebody off the electoral roll and often off the ballot as well. Check three things in the electoral law. Which crimes does it cover? Does it last only as long as the sentence? Does the vote come back by itself, or do you have to apply for it? Many people can vote again and do not know it, because nobody tells them.'
    return ('bad', [' '.join(a), b], s)

def wrongful(i, W, X):
    return ('ok?', '') if X['IND'].get(i, {}).get('dp') == 'A' else None   # nobody can be wrongly sentenced to death where the penalty is gone

# ---------------------------------------------------------------- round 5: inside prisons and police stations (inside.py)
import inside as IN, inside21 as I2, json as _j, os as _o
US_ID = _j.load(open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'data', 'usdos.json')))
def USD(i, X): return ['United States Department of State, human rights report for 2023: %s (copy kept by ecoi.net)' % X['pname'](i), 'https://www.ecoi.net/en/document/%d.html' % US_ID[i]]
SALC = ['Southern Africa Litigation Centre, Vagrancy-related provisions in criminal laws in Africa (January 2018)', 'https://icj-kenya.org/wp-content/uploads/2018/01/Vagrancy-laws-in-Africa-by-Southern-Africa-Litigation-Center-SALC.pdf']
COEA = ['Council of Europe, replies of governments on judgments in absentia, PC-OC (2013) 01 Rev.3', 'https://rm.coe.int/168008a6ab']
SP25 = ['Council of Europe, SPACE I 2025, table 14, people held on 31 January 2025', 'https://wp.unil.ch/space/files/2026/06/260626_rapport-space-i-2025.pdf']
AM25 = ['Amnesty International, Death Sentences and Executions 2025', 'https://www.amnesty.org/en/wp-content/uploads/2026/05/ACT5007782026ENGLISH.pdf']
US21 = _j.load(open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'data', 'usdos21.json')))
def USE(i, X): return ['United States Department of State, human rights report for 2021: %s (copy kept by ecoi.net)' % X['pname'](i), 'https://www.ecoi.net/en/document/%d.html' % US21[i]]
US21SAYS = 'according to a United States government report for 2021, '
def y21(t): return t if '2021' in t or '2020' in t or '2025' in t else t + ' That was the position in 2021.'
def two(i, k, X):
    """the line for a country and its source: the report for 2023 first, then the one for 2021"""
    a, b = getattr(IN, k, {}), getattr(I2, k, {})
    if i in a: return y23(a[i][1]), USD(i, X) if i in US_ID else None, a[i][0]
    if i in b: return y21(b[i][1]), USE(i, X), b[i][0]
def y23(t): return t if '2023' in t or '2024' in t or '2022' in t else t + ' That was the position in 2023.'

def health(i, W, X):
    if i in IN.HEALTH_OK: return ('ok', 'according to a United States government report for 2023, the prisons had no serious problem with food, water or medical care')
    if i in I2.HEALTH_OK: return ('ok', US21SAYS + 'nobody raised serious concerns about conditions in the prisons')
    if not two(i, 'HEALTH', X): return None
    a, sr, k = two(i, 'HEALTH', X)
    if k == 'M': b = pick(i, 'hm', 'Inside, you cannot go to a doctor on your own. You tell an officer, the officer decides whether to pass it on, and then somebody has to find a car and two guards to take you. A chest infection or a bad tooth that would be a nuisance at home can turn dangerous in that time. If somebody you know is ill in prison, get the name of the illness and of the medicine in writing. Give a copy to the prison, and keep one with the date on it.',
        'Almost everybody in prison goes home one day, so tuberculosis or scabies that nobody treats in a cell goes home with them. Three questions tell you most of what you need to know about a prison. Is there a doctor on the staff? How long do people wait for a hospital appointment? Who pays for the medicine? If the answer to the last one is the family, people without a family go without.',
        'The person who is ill has no other doctor to go to and no chemist to walk to. That is why the rules say that the state has to provide the care, free, and of the same standard as outside. When a prison says that it asked for an ambulance, ask for the time of the request and the time the ambulance came. Those two numbers are in a logbook somewhere.')
    elif k == 'F': b = pick(i, 'hf', 'When a prison does not feed people properly, what you eat depends on who visits you. Somebody whose family lives near and has a little money gets by. A person from the other end of the country, or a foreigner, goes hungry. So does somebody whose family has given up on them. The family pays as well, in bus fares, food and days off work, for a sentence that only one of them received. If you send food, ask the other families at the gate what gets through and on which day.',
        'A judge can take away your freedom. No judge sentences anybody to be hungry. People who are weak from hunger catch whatever is going round, and in a crowded cell something usually is. Some also end up owing favours to the prisoners who do have food, and pay for it in other ways. Local churches and charities often know which prison is short, and what the guards will let in.')
    else: b = pick(i, 'hw', 'Picture one tap and one toilet for fifty people in hot weather. Stomach illness and skin disease go through a cell like that in days, and nobody can move away from it. A working toilet and a water pipe cost very little next to what a prison costs to run. If you visit somebody, write down what they tell you about the water and the toilets, with the date. An inspector can use that, and cannot do much with a general complaint.',
        'People locked in a room cannot fetch their own water or step outside when the toilet overflows. So dirty water that would make one family ill makes a whole block ill. Ask who tests the water, how many people share each toilet, and how many hours a day the tap runs. A prison that is run properly can answer all three.')
    return ('bad', [a, b], [sr, X['MANDELA']])

def incom(i, W, X):
    if i in IN.INCOM_OK: return ('ok', 'according to a United States government report for 2023, somebody the police arrest can usually see a lawyer soon')
    if i in I2.LAWYER_OK: return ('ok', US21SAYS + ('somebody the police arrest can usually see a lawyer soon' if I2.LAWYER_OK[i] == 'A' else 'the law gives you a lawyer from the moment of the arrest'))
    t = two(i, 'INCOM', X)
    if not t: return None
    b = pick(i, 'ic', 'The first days matter most to the case. Somebody who is tired, frightened and alone will sign a great deal, and many courts give a signed statement more weight than anything the person says later. A lawyer in the room changes how the questions are asked. If the police take somebody you know, write down the time, the place and any names or numbers on the uniforms. Go to the police station, a lawyer and a human rights group on the same day.',
        'From the outside it looks like this. Somebody does not come home. The police station says that it has nobody of that name. The family goes from office to office with a photograph. Meanwhile nobody can bring the medicine that the person takes, and there is no witness if they are hurt. Keep asking, and ask in writing. An officer who has to sign for a letter with a name on it has a reason to be careful with that person.',
        'If you do not know where somebody is, you cannot send a lawyer there. So the questioning goes on with nobody checking it, and by the time the family finds the person there may already be a confession. Most countries have a court order, often called habeas corpus, that makes the police bring a person before a judge and explain the arrest. A relative can usually ask for it without waiting for the person to sign anything.')
    return ('bad', [t[0], b], [t[1]])

def admin(i, W, X):
    if i in I2.LAWFUL_OK: return ('ok', US21SAYS + 'the government generally kept to the law against locking people up without a legal reason')
    t = two(i, 'ADMIN', X)
    if not t: return None
    b = pick(i, 'ad', 'A charge is what lets you defend yourself. Once you know what you are supposed to have done, you can find the person who saw you somewhere else that day, or show that the signature is not yours. Without one there is nothing to answer and no trial to wait for. Governments say that they need this for terrorism or spying, where the evidence is secret. The trouble is that nobody outside can check whether there is any.',
        'Officials may tell you only that you are a danger. You cannot prove that you are not going to do something. Ask three things about a power like this. Who signs the order? How soon does a judge look at it? How many times can the government renew it? Suppose that an official signs it, no judge ever looks, and there is no limit. Then the government can use it on somebody who organised a strike as easily as on somebody who built a bomb.')
    return ('bad', [t[0], b], [t[1]])

def sexual(i, W, X):
    t = two(i, 'SEX', X)
    if not t: return None
    b = pick(i, 'sx', 'Somebody in a cell cannot leave, cannot lock the door from the inside, and may have to report it to the colleague of the person who did it. So most people never report it, and a small official number says little about how much there is. A complaint to a body outside the prison, such as an ombudsperson or a women\'s group, is safer than one to the officer on duty. A doctor\'s examination in the first three days gives the strongest evidence.',
        'The United Nations rules say that women should guard women prisoners, and that prisoners must be able to complain without the staff reading it. Both are there because of cases like these. If somebody tells you that this happened to them, believe them, and write down their words with the date. Ask them what they want to do before you tell anyone else.')
    return ('bad', [t[0], b], [t[1]])

def solitary2(i, W, X):
    r = solitary(i, W, X)
    t = two(i, 'SOLI', X)
    if not t or (r and r[0] == 'bad'): return r
    b = pick(i, 's2', 'The United Nations rules for prisons say that nobody should be kept alone for more than 15 days in a row. After about that long, 22 hours a day with no one to talk to begins to do lasting harm to the mind. People talk to themselves, cannot sleep, and hurt themselves. The prison usually orders it, and not a judge. The offence can be as small as talking back.',
        'Being alone for a day may sound like a rest in a crowded prison. After two weeks it stops being one. People lose track of the time and hear things. They find it hard to be around others when they come out, and that may be the day they go home. The United Nations rules for prisons set the limit at 15 days in a row for that reason. Ask the prison for its register: every stay should be in it, with the date it began, the date it ended and the reason.')
    return ('bad', [t[0], b], [t[1], X['MANDELA']])

def deaths2(i, W, X):
    r = deaths(i, W, X)
    t = two(i, 'DEAD', X)
    if r or not t: return r
    b = pick(i, 'd2', 'When you lock somebody up you take over their safety completely. They cannot go to a doctor, leave a room with a violent person in it, or open a window. So every death inside needs an explanation from the state, and this country does not give the United Nations a yearly count that could be compared with others. Ask for the investigation report on each death, and if there is none, ask why.',
        'This country does not give the United Nations a yearly count of deaths in prison, so all that we know comes from families, charities and the occasional official. That means that the real number is probably higher. A family has the right to ask for the medical file and for an examination by a doctor who does not work for the prison. The family has to ask quickly, before the burial.')
    return ('bad', [t[0], b], [t[1]])

def prison_labour2(i, W, X):
    r = prison_labour(i, W, X)
    t = two(i, 'LABOUR', X)
    if i in I2.LABOUR_OK: return ('ok', I2.LABOUR_OK[i])
    if r or not t: return r
    b = 'Work can be a good thing in prison, where the days are long. It is different when the work is the punishment. The United Nations rules for prisons say that prison work must not be there to hurt people. It should be useful, safe and paid. Ask the prison service three questions. What is the hourly rate? Who buys the goods? What happens to somebody who refuses?'
    return ('bad', [t[0], b], [t[1], X['MANDELA']])

def special_courts2(i, W, X):
    r = special_courts(i, W, X)
    t = two(i, 'CIVMIL', X)
    if not r and i in I2.CIVMIL_OK: return ('ok', US21SAYS + 'military courts do not try civilians')
    if not t: return r
    b = 'The judge in a military court is an officer, and an officer has a commander. That is a poor position from which to decide a case that the army cares about. The public often cannot attend the hearings. The army may have to approve the lawyer, and the appeal can go to another military court. If anyone tells you that your case is going there, ask in writing for an ordinary court before you answer anything else. It is much harder to move a case later.'
    return ('bad', [t[0], b], [t[1]] + (r[2] if r else []))

def absentia(i, W, X):
    if i in IN.ABSENT_OK:
        return ('ok', 'the courts do not hold a trial for a serious crime without the accused, or do so only in rare cases' if IN.ABSENT_OK[i] == 'C' else 'the law gives people the right to be at their own trial')
    if i in I2.PRESENT: return ('ok', US21SAYS + 'the law gives people the right to be at their own trial')
    t = two(i, 'ABSENT', X)
    if not t: return None
    k = t[2]; a = IN.ABSENT[i][1] + ' That is how the government described its law to the Council of Europe in 2013.' if k == 'C' else t[0]
    b = pick(i, 'ab', 'You might find out years later, at an airport or when you renew a passport. The court never heard that you were in hospital that week, or that the witness owed you money, because nobody there knew. Somebody who runs away should not be able to stop a trial for ever, and few people would disagree with that. Two things matter: whether anyone told you about the trial, and whether you get a new one if they did not. If you move house while a case is open, give the court the new address in writing and keep the receipt.',
        'A trial without the accused is quick, and it nearly always ends in a conviction. The one person who could explain is missing. Sometimes they are hiding. Sometimes the letter went to an old address. Ask two things about any judgment like this: how was the person told, and can they have the whole trial again? If the answer to the second is no, one lost letter can cost somebody years.')
    return ('bad', [a, b], [COEA if k == 'C' else t[1]])

def vagrancy(i, W, X):
    if i in IN.VAGR_OK: return ('ok', 'according to a 2018 survey of African laws, the penal code does not punish people for being homeless')
    if i not in IN.VAGR: return None
    a = IN.VAGR[i][1] + ' That comes from a survey published in January 2018, and parliament may have changed the law since.'
    if i in ('LBY', 'TUN'): b = 'People beg because they need to eat that day. A fine they cannot pay or a night in a cell leaves them poorer, and the next day they are back. The money spent on the arrest, the cell and the hearing would pay for a good many meals.'
    else: b = pick(i, 'vg', 'Nobody has to have stolen anything or hurt anyone. It is enough to be poor in a place where a police officer can see you. Laws like this came from Europe, where governments used them to force people to take work. The colonial powers brought them along. Today the police use them on street sellers, sex workers, people with a mental illness, and anyone who cannot pay the officer to look away. If an officer stops you under one of them, ask which section of the law it is and what you are supposed to have done.',
        'So the police can arrest you for what you are and not for anything you did. It is hard to defend yourself against that, because there is no act to deny. A few nights in a cell can also cost somebody the small job they had. These laws came with the colonial powers, and several countries in Africa have already dropped them without any harm.')
    return ('bad', [a, b], [SALC])

def aftersent(i, W, X):
    if i not in IN.AFTER: return None
    n, p = IN.AFTER[i]; nm = X['pname'](i)
    a = 'In %s the prisons held %s people as "dangerous offenders" on 31 January 2025, %s. This is not the same as a sentence. A court has decided that they may do something in the future. The state can keep them in for that reason, in some cases after they have served the time for what they did.' % (nm, X['num'](n), 'about one prisoner in six' if p > 15 else '%s in every thousand prisoners' % X['num'](p * 10) if p >= .2 else 'a very small part of all prisoners')
    b = 'Some of these people have done terrible things and might do them again. Nobody can measure that exactly. If an official lets somebody out and it goes wrong, people will blame that official, so it is easier to say no. Since there is no end date, everything depends on the reviews. Ask how often the review takes place, whether the person gets a lawyer and an independent doctor for it, and how many people went home last year.'
    return ('bad', [a, b], [SP25])

def deathrow(i, W, X):
    dp = X['IND'].get(i, {}).get('dp'); nm = X['pname'](i)
    if i == 'USA':
        a = 'In the United States fewer than 2,000 people were under sentence of death at the end of 2025. Amnesty International said that its count had never been that low before. Courts had reduced some sentences, and some of the people had died in prison of natural causes.'
    elif i in IN.ROW:
        n, mn = IN.ROW[i]
        a = 'According to Amnesty International, %s had %s on death row at the end of 2025.%s' % (nm, ('at least ' if mn else '') + 'one person' if n == 1 else '%s%s people' % ('at least ' if mn else 'about ' if i == 'IDN' else '', X['num'](n)), IN.ROWX.get(i, ''))
    elif i in IN.ROWPLUS:
        a = 'According to Amnesty International, %s had people on death row at the end of 2025. It could not find out how many%s.' % (nm, ', because the figure is a state secret' if i == 'CHN' else '')
    elif i in IN.ROW0: return ('ok', 'according to Amnesty International, the country had nobody on death row at the end of 2025')
    elif dp == 'A': return ('ok', '')
    else: return None
    b = pick(i, 'dr', 'After the sentence come the appeals, where higher courts look at the case again. Then comes a request for mercy. It can all take ten or twenty years. Through that time the person does not know whether this is the year. Some stop sleeping or become seriously ill in the mind, and some give up their appeals to get it over with. A child who was small at the time of the trial can be an adult by the time it ends.',
        'People on death row are often kept apart from other prisoners, with little to do and few visits. Some of them did not commit the crime. It can take many years for a mistake to come out, so the waiting that wears people down is also what gives an innocent person a chance. Ending the death penalty would take away the one without taking away the other.')
    b += ' If you want to help, letters get through to death row in many countries, and abolition groups can tell you who has asked for one.'
    return ('bad', [a, b], [AM25])

def nobail(i, W, X):
    if i in I2.BAIL_OK: return ('ok', US21SAYS + 'the system for bail works, so many people can go home while they wait for a trial') if i in I2.BAIL_WORKS else ('ok?', '')
    if i in I2.BAILH: return ('ok?', '')
    if i in I2.BAIL and I2.BAIL[i][0] == 'R':
        b = pick(i, 'br', 'Bail means that you go home while you wait for the trial, usually after you hand over money or make a promise. When a judge hardly ever allows it, the accusation alone costs you months of work, the rent and time with your children. Even people whom the court later clears do not get that back. Ask the lawyer to put the request for bail in writing, so that the judge has to give a reason for saying no.',
            'A right to bail is worth something only if judges use it. Bail lets somebody go home and wait for the trial, with a sum of money or a promise as a guarantee. Without it, people lose the job first and then the flat. They also find it harder to prepare the case, because they cannot look for witnesses from a cell. A lawyer can usually ask again when something changes, for instance when the police finish the investigation.')
        return ('bad', [y21(I2.BAIL[i][1]), b], [USE(i, X)])
    if i not in IN.NOBAIL and i not in I2.BAIL: return None
    b = pick(i, 'nb', 'So the police officer who writes down the charge has also decided where you will spend the next year or two. The judge may see that the evidence is thin, that you have small children and have never been in trouble, and still has no choice. If the prosecutor agrees to a less serious charge, bail may become possible. That is the first thing for a lawyer to look at.',
        'The reason given is that serious crimes need a firm answer. But no court has convicted anyone yet. A judge who could look at each case could still keep a dangerous person in, and could let out the one whom the police arrested by mistake. Anyone in this position should ask the lawyer whether the charge fits the facts, because everything else depends on it.')
    return ('bad', [y23(IN.NOBAIL[i][1]), b], [USD(i, X)]) if i in IN.NOBAIL else ('bad', [y21(I2.BAIL[i][1]), b], [USE(i, X)])

def needs(i, W, X):
    t = two(i, 'NEEDS', X)
    if not t: return None
    b = pick(i, 'nd', 'A prison is built for somebody who can climb to a top bunk, hear an order and stand in a queue. Somebody who cannot do those things comes late, or falls, or gets a punishment for not obeying. They also need help to wash and eat. The help comes from other prisoners, and those prisoners can ask for something in return. A family can send the prison a letter from a doctor that says exactly what the person needs: a lower bed, a cell on the ground floor, a hearing aid with batteries.',
        'Some people are in more danger from the prisoners around them than others are, and the staff usually know who. Moving them somewhere safe is part of the job. Locking them up alone "for their own protection" is a punishment for something they did not do. Anyone at risk can ask in writing, on the first day, which cell they will get and who else will be in it.')
    return ('bad', [t[0], b], [t[1], X['MANDELA']])

def visits(i, W, X):
    if i in I2.VISITS_OK: return ('ok', US21SAYS + 'people in prison can usually see visitors')
    t = two(i, 'VISITS', X)
    if not t: return None
    b = 'A visit is how a family finds out that somebody has a broken tooth, has lost ten kilos or has been moved. It is also what people go back to when they get out, and those who have kept in touch are less likely to return to prison. When visits stop, both of those go. If the prison refuses a visit, ask for the reason in writing and keep a list of the dates. A lawyer or an ombudsperson can do something with a list.'
    return ('bad', [t[0], b], [t[1], X['MANDELA']])

def strip(i, W, X):
    if i in I2.STRIP_OK: return ('ok', 'according to a United States government report for 2023, staff may make somebody undress completely for a search only if they have reason to suspect that the person is hiding something')
    if i not in I2.STRIP: return None
    y, a = I2.STRIP[i]
    b = pick(i, 'st', 'Prisons do have to stop knives and drugs from coming in. There are ways to do that without making people undress, such as a scanner. When staff search the same person again and again, or do it in front of others, they are not looking for anything. They are showing who is in charge. Somebody who has been through a rape can live through it again each time. If it happens to you, write down the date, who was in the room and the reason they gave.',
        'A search like this should be rare. The United Nations rules say that staff should do it only when they really have to, in private, and that the person who does it should be the same sex as you. When it is a routine, it keeps families away too, because a visitor can be made to undress at the gate. You can ask for the written record of the search. The rules say that the prison has to keep one.')
    return ('bad', [a, b], [USD(i, X) if y == '2023' else USE(i, X), X['MANDELA']])

def private(i, W, X):
    if i not in IN.PRIVATE: return None
    a, s = IN.PRIVATE[i]
    b = 'A company that runs a prison has to make money from it, and most of the cost is staff. So there is always a reason to have one officer fewer on the landing, or to pay a little less than the public service does. The other trouble is the length of the contract. A government that wants to send fewer people to prison may find that it has promised to pay for the places for another fifteen years. Ask to see the contract, and look for the number of prisoners that is guaranteed and the penalty for each thing that goes wrong.'
    return ('bad', [a, b], [s, ['The Captive Market, the map of companies that make money from prisons', 'https://welcometoyourgalaxy.github.io/maps/prison_industry_world.html']])

GENS = dict(strip_search=strip, auto_remand=nobail, needs=needs, visits=visits, private_prisons=private, health=health, incommunicado=incom, admin_det=admin, sexual=sexual, absentia=absentia, vagrancy=vagrancy, aftersent=aftersent, deathrow=deathrow, fines_jail=fines_jail, mand_min=mand_min, plea=plea, adult_court=adult_court, stacking=stacking, oldlaw=oldlaw, vanish=vanish, inspect=inspect, investig=investig, rehab=rehab, unequal=unequal, costs=costs, jury=jury, witnesses=witnesses, extradition=extradition, money_bail=release, wrongful=wrongful, solitary=solitary2, conv_rate=conv_rate, life_nopar=life_nopar, who_picks=who_picks, jud_immunity=jud_immunity, torture=torture, lawyer=lawyer, hold=hold, promises=promises, comp=comp, special_courts=special_courts2, prison_labour=prison_labour2,
            disenfranch=disenfranch, children=children, corporal=corporal, gay=gay, blasph=blasph, abort=abort, drugs=drugs, migrants=migrants, race=race, deaths=deaths2, women=women, status_crimes=status_crimes)
