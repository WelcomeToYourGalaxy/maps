# -*- coding: utf-8 -*-
"""Write-ups from worldwide legal and survey sources (data/world.json, made by tools/world/world.py).
Each function returns None (no data), ('ok', short phrase for the closing paragraph) or ('bad', [paragraphs], [sources]).
The first paragraph holds what the source says about the country; the second explains what a rule like that does anywhere."""
import re, zlib, statistics
WORDS = ['no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen']
def W_(n): return WORDS[n] if 0 <= n < len(WORDS) else str(n)
def pick(i, salt, *o): return o[zlib.crc32((i + salt).encode()) % len(o)]
def join(l, w='and'): return l[0] if len(l) == 1 else ', '.join(l[:-1]) + ' ' + w + ' ' + l[-1]
CCPS = ['Comparative Constitutions Project, Characteristics of National Constitutions, version 5', 'https://comparativeconstitutionsproject.org/download-data/']
VD = ['V-Dem Institute, Varieties of Democracy dataset, version 16 (expert answers for 2025)', 'https://v-dem.net/data/the-v-dem-dataset/']
ECP = lambda u: ['End Corporal Punishment, country report', u]
WK = lambda t, u: ['Wikipedia, ' + t + ' (each entry there cites its own source)', 'https://en.wikipedia.org/wiki/' + u]
def con(W, i): c = W[i].get('con'); return ['Constitute, ' + c['title'], 'https://www.constituteproject.org/constitution/%s' % c['id']] if c else None
# hours read one by one from the constitutions in force
HOURS = {24: 'BGD BOL CHL CPV CYP DNK ECU GRC IND IRQ KEN MKD MYS NPL NRU PAK PRY ROU SSD SYC TWN WSM YEM MMR MDV ISL', 36: 'COL',
         48: 'ALB AND ATG BEL BEN BLZ COD DOM DZA ERI EST ETH FJI GEO GHA GNB HTI KGZ LBR LSO LTU MLI MLT MWI NAM NIC PER POL PRT RUS SGP SOM SRB SVK SWZ TUR UGA UZB VEN XKX ZAF ZWE',
         72: 'ARM DMA ESP GMB GUY KNA LCA MDA SLE SLV UKR'}
HR = {i: h for h, s in HOURS.items() for i in s.split()}
WHO = {1: 'the head of state', 2: 'the prime minister', 3: 'the cabinet', 4: 'parliament', 5: 'the upper house of parliament', 6: 'a judicial council or commission', 7: 'the judges themselves'}

NOCON = {'GBR', 'NZL', 'ISR', 'SAU', 'FRA', 'CAN', 'SWE', 'AUT'}   # the rights sit in several texts, or there is no single constitution to read
# constitutions suspended, replaced or not in use since the Comparative Constitutions Project read them: nothing is claimed from them
STALE = {'AFG', 'BFA', 'GAB', 'GIN', 'KAZ', 'MLI', 'MMR', 'NER', 'SDN', 'SYR'}
COE = set('ALB AND ARM AUT AZE BEL BIH BGR HRV CYP CZE DNK EST FIN FRA GEO DEU GRC HUN ISL IRL ITA LVA LIE LTU LUX MLT MDA MCO MNE NLD MKD NOR POL PRT ROU SMR SRB SVK SVN ESP SWE CHE TUR UKR GBR'.split())
def who_picks(i, W, X):
    c = W[i].get('ccp')
    if not c: return None
    nom = [k for k in range(1, 8) if c.get('supnom_%d' % k) == 1]; ap = [k for k in range(1, 8) if c.get('supap_%d' % k) == 1]
    nm = X['pname'](i); src = [CCPS] + ([con(W, i)] if con(W, i) else [])
    alls = set(nom) | set(ap)
    life = c.get('supterm') == 100 or c.get('supterm') == 88
    if not alls:
        if c.get('supnom_90') == 1 or c.get('supnom_98') == 1 or c.get('supap_98') == 1:
            a = 'The constitution of %s does not say who chooses the judges of the top court. That is left to ordinary law or to custom.' % nm
            b = 'A constitution is hard to change and an ordinary law is not. Whoever has a majority in parliament this year can rewrite how judges are picked, and a government that is annoyed by the courts will think of it quickly. If a bill with a dull name like "judicial service amendment" turns up, this is the part to read.'
            return ('bad', [a, b], src)
        return None
    if alls <= {1, 2, 3}:
        who = join([WHO[k] for k in sorted(alls)])
        a = pick(i, 'w1', 'In %s the judges of the top court are chosen by %s. The constitution gives nobody else a vote on it: no parliament, no independent commission.' % (nm, who), 'Who picks the judges of the top court in %s? Going by the constitution, %s, with nobody else required to agree.' % (nm, who))
        b = pick(i, 'w2', 'Think about the day one of those judges has to decide a case against the person who appointed them. Nobody needs to make a threat. People are chosen in the first place because they are not expected to cause trouble, and everyone lower down the ladder who hopes for the job can see what kind of judge gets it.', 'So the government gets to choose its own referee. When your case is against a neighbour that may make no difference. When it is against a ministry, a police force or a friend of the president, the person deciding it owes their job to the other side.')
        return ('bad', [a, b + ' The usual repair is a commission that includes judges, lawyers and the public, has to publish its shortlist, and cannot be overruled in private.'], src)
    if alls <= {4, 5} or (alls <= {1, 2, 3, 4, 5} and 6 not in alls and 7 not in alls):
        who = (join([WHO[k] for k in sorted(nom)]) + ' puts names forward and ' + join([WHO[k] for k in sorted(ap)]) + ' has to agree') if nom and ap and nom != ap else 'the choice is made by ' + join([WHO[k] for k in sorted(alls)])
        a = 'The judges of the top court in %s are chosen by politicians. Under the constitution, %s.' % (nm, who)
        b = 'Having two hands on it is better than one, and it works when they belong to different parties. When the same party holds both, the second vote is a formality, and a few years in power is enough to fill the court with its own people. They then stay long after that party has lost an election. Before you trust a top court, look up who was in power when each of its judges was chosen.'
        return ('bad', [a, b], src)
    return ('ok', 'the constitution gives %s a say in choosing the top judges' % join([WHO[k] for k in sorted(alls) if k in (6, 7)]))

def jud_immunity(i, W, X):
    v = W[i].get('vd', {}).get('juaccnt')
    if v is None: return None
    nm = X['pname'](i)
    if v >= 3: return ('ok', 'judges found guilty of serious misconduct are %s disciplined, according to the specialists V-Dem asks' % ('always' if v == 4 else 'usually'))
    a = 'When a judge in %s is found to have done something seriously wrong, are they removed or punished? The V-Dem project puts that question to specialists on each country. For 2025 their answer was: %s.' % (nm, {0: 'never', 1: 'seldom', 2: 'about half of the time'}[v])
    b = pick(i, 'j1', 'A bad judge is not like a bad shopkeeper, because you cannot take your business elsewhere. If one takes money, shouts at witnesses or jails people out of temper, and nothing happens to them, the next person in front of that bench gets the same. Complaints usually go to a council made up mostly of other judges, and they often never say what they decided.', 'For you this means that winning an appeal is as far as it goes. The judge who treated you unlawfully is back in court the next morning with somebody else\'s life in front of them. Look for a judicial council or an inspectorate, ask in writing how many complaints it received last year and how many judges it disciplined, and publish the answer, including if the answer is silence.')
    return ('bad', [a, b], [VD])

def torture(i, W, X):
    v = W[i].get('vd', {}).get('cltort'); c = W[i].get('ccp') or {}
    if v is None: return None
    nm = X['pname'](i)
    if v == 4: return ('ok', 'specialists asked by V-Dem say torture by officials does not happen')
    sil = c.get('miranda') == 2
    if v == 3:
        return ('ok', 'torture by officials is limited to isolated cases, according to the specialists V-Dem asks') if not sil else ('ok?', '')
    a = {0: 'In %s torture is systematic. Specialists asked by the V-Dem project about 2025 say it is encouraged and approved by the people at the top.', 1: 'Torture is frequent in %s. Specialists asked by the V-Dem project about 2025 say the country\'s leaders often do not order it, and do not do anything serious to stop it.', 2: 'Torture happens now and then in %s, according to the specialists the V-Dem project asked about 2025, usually without approval from the top.'}[v] % nm
    b = pick(i, 't1', 'Most of it is not about hatred. It is about getting a case closed. An officer is told to solve a robbery, somebody is in the cell, and a signed confession ends the matter for everyone except the person who signed. People who are being hurt will say whatever makes it stop, so the confession tells you very little about who did it.', 'It usually happens in the first hours, at the police station, before a lawyer or a judge has seen the person. That is when the confession gets signed. Later in court the prisoner says it was beaten out of them, the officer says it was not, and the only paper in the file is the confession.')
    b += ' The cheapest protection is time and witnesses: a doctor on arrival, a lawyer before the first question, a recording of the interview, and a judge within a day or two. If somebody you know is taken in, get a lawyer or a relative to the station the same day and ask for their name to be written in the book.'
    if sil: b += ' The constitution here does not promise a right to stay silent, which would help.'
    return ('bad', [a, b], [VD] + ([CCPS] if sil else []))

def lawyer(i, W, X):
    vd = W[i].get('vd', {}); m, w = vd.get('clacjstm'), vd.get('clacjstw'); c = W[i].get('ccp') or {}
    if m is None: return None
    v = min(m, w if w is not None else m); nm = X['pname'](i); w71 = X['IND'].get(i, {}).get('wjp', {}).get('7.1')
    if v >= 3 and (w71 is None or w71 >= .55): return ('ok', 'most people can get a fair hearing and a lawyer, according to the specialists V-Dem asks')
    if v >= 3: a = 'On paper, and mostly in practice, people in %s can bring a case, have a lawyer and appeal.' % nm
    else: a = {0: 'A fair hearing is close to impossible to get in %s.', 1: 'Most people in %s cannot count on a fair hearing, a lawyer or an appeal.', 2: 'Whether you get a fair hearing in %s depends on who you are and where you are.'}[v] % nm + ' That is the picture from the specialists the V-Dem project asked about 2025.'
    if w is not None and w < m: a += ' They rate it worse for women than for men.'
    if w71 is not None: a += ' The World Justice Project, which asks households whether they can get legal advice and afford the courts, gives the country %.2f out of 1.' % w71
    src = [VD] + ([X['WJPL']] if w71 is not None else [])
    if i in NOCON: b = ''
    elif c.get('couns') == 2: b = 'The constitution does not promise you a lawyer when you are arrested.'; src.append(CCPS)
    elif c.get('couns') == 1 and c.get('counscos') == 1: b = 'The constitution does promise a lawyer, paid for by the state if you have no money. A promise like that is only as good as the budget behind it.'; src.append(CCPS)
    elif c.get('couns') == 1: b = 'The constitution gives you the right to a lawyer, and does not say the state will pay for one. For most people a right to hire somebody they cannot afford is no help.'; src.append(CCPS)
    else: b = ''
    b += pick(i, 'l1', ' Without one you are up against a professional who does this every day, in a language of forms and deadlines. You will not know which question you can refuse, which paper not to sign, or that you had ten days to appeal until the eleventh.', ' Where lawyers are paid by the state they often have far too many cases, and may meet you for the first time in the corridor outside the court. That is the point at which people plead guilty to things they did not do.')
    b += ' If you are arrested anywhere, the sentence worth learning is "I want a lawyer before I answer". Law schools, unions and churches sometimes run free clinics that the police will not tell you about.'
    return ('bad', [a, b.strip()], src)

def hold(i, W, X):
    c = W[i].get('ccp'); k = W[i].get('con')
    if not k or not c or i in NOCON: return None
    nm = X['pname'](i); h = HR.get(i); src = [con(W, i), CCPS]
    if h and h <= 48 and c.get('habcorp') == 1: return ('ok', 'the constitution says a person who is arrested must see a judge within %d hours' % h)
    if h and h > 48:
        a = 'In %s the constitution lets the police keep you for up to %d hours before a court has to be involved. Many others say 24 or 48.' % (nm, h)
    elif c.get('habcorp') != 1:
        a = 'The constitution of %s has no clear ban on locking people up without good reason, and sets no time by which an arrested person must see a judge.' % nm
    else:
        a = 'The constitution of %s says people may not be locked up without good reason. It does not put a number on how many hours the police can hold you before a judge has to see you, as the constitutions of %d other countries do.' % (nm, len(HR))
    b = 'The number matters because those hours are when things go wrong. Nobody outside knows where you are. You are tired and frightened and being asked to sign something. A judge who sees you the next day can notice bruises, ask why you were arrested and send you home.'
    if not h: b += ' There may be a limit in the criminal procedure law, and it is worth finding, because the police are bound by it even if they do not mention it. But a limit that sits in an ordinary law can be stretched by the next one, and terrorism laws are where that is usually done.'
    return ('bad', [a, b], src)

def promises(i, W, X):
    c = W[i].get('ccp')
    if not c or i in NOCON: return None
    nm = X['pname'](i); P = [('presinoc', 'that you are innocent until proven guilty'), ('miranda', 'that you may stay silent'), ('speedtri', 'a trial without long delay'), ('pubtri', 'a trial held in public'), ('debtors', 'that nobody is jailed for a debt')]
    miss = [t for k, t in P if c.get(k) in (2, 98)]
    if (W[i].get('con') or {}).get('appeal') is False: miss.append('a second look by a higher court')
    if len(miss) < 3: return ('ok', 'the constitution spells out nearly all the basic rights of a person on trial')
    a = 'Here is what the constitution of %s does not promise you if you are put on trial: %s.' % (nm, join(miss, 'or'))
    b = 'Most countries have these in an ordinary law somewhere, or have signed treaties that contain them, so leaving them out does not mean they are always denied. What it means is that they can be taken away without much trouble. A right in the constitution lets a judge strike down a bad law. A right in an ordinary law disappears when a later law says something different, and that tends to happen after a shocking crime, when few people object.'
    b += ' If you are working on reform, this list is a ready-made agenda, and %s.' % pick(i, 'pr', 'each item can be a single sentence', 'the wording can be borrowed from a neighbour that already has it')
    return ('bad', [a, b], [CCPS] + ([con(W, i)] if con(W, i) else []))

def comp(i, W, X):
    c = W[i].get('ccp')
    if not c or c.get('falseimp') is None or i in NOCON: return None
    nm = X['pname'](i)
    if c['falseimp'] == 1: return ('ok', 'the constitution promises some redress to people jailed by mistake')
    a = 'If a court in %s locks you up by mistake, the constitution does not say that anybody owes you anything.' % nm
    b = pick(i, 'cp', 'You come out after two years, or ten, with no home, no savings and a gap in your life that employers ask about. The person who really did it was never looked for. Some countries have a separate compensation law. Where there is one, it often has a short deadline, a low ceiling, and a rule that you get nothing if you confessed, even if the confession was forced out of you.', 'An apology is rare and a cheque is rarer. People who have been cleared usually have to sue the state that jailed them, which takes money and years they do not have. Where the law does allow a claim, look for the deadline first, because it can run out while the person is still getting used to being free.')
    b += ' The main United Nations treaty on civil rights says that somebody wrongly convicted must be compensated, so if the country has signed it, quote it. A state that has to pay for its mistakes has a reason to count them.'
    return ('bad', [a, b], [CCPS, X['ICCPR']] + ([con(W, i)] if con(W, i) else []))

def special_courts(i, W, X):
    c = W[i].get('ccp')
    if not c or c.get('judcrts_4') is None: return None
    nm = X['pname'](i)
    if c['judcrts_4'] != 1: return None
    a = 'The constitution of %s sets up military courts, where the judges are officers or answer to the army.' % nm
    b = 'For a soldier who deserts that may make sense. There are two places where it goes wrong. One is when the law lets civilians be sent there, for insulting the army, for protesting near a base, or during an emergency. An officer who has to please a general is then deciding your case. The other is when soldiers who have shot or beaten civilians are tried by their own colleagues, and come out with a light sentence or none. To find out which applies, read the military justice law and look for the words "civilian" and "jurisdiction".'
    return ('bad', [a, b], [CCPS] + ([con(W, i)] if con(W, i) else []))

def prison_labour(i, W, X):
    k = W[i].get('con'); c = W[i].get('ccp')
    if not k or not c: return None
    nm = X['pname'](i)
    if not k.get('lab'): return None
    a = 'The constitution of %s bans forced labour and then makes an exception for people who have been sentenced by a court. Prisoners can be made to work.' % nm
    b = pick(i, 'pl', 'Work can be a good thing in prison, where the days are long. The trouble starts when you cannot refuse, when it pays nothing or next to nothing, and when somebody else makes money out of it. People then leave with no savings, having worked full weeks for years, and go back to families who have been supporting them all that time.', 'This exception is common, and it was copied from country to country, often from a colonial text. It means the ordinary rules on wages, hours and safety stop at the prison gate. If you lose a finger on a machine in there, you may find that you were never a worker in the eyes of the law.')
    b += ' Questions to put to the prison service: what is the hourly rate, who buys what is made, and what happens to somebody who says no?'
    return ('bad', [a, b], [con(W, i)])

def children(i, W, X):
    g = W[i].get('age')
    if not g or g.get('lo') is None: return None
    nm = X['pname'](i); lo, full = g['lo'], g.get('full')
    src = [WK('Age of criminal responsibility', 'Age_of_criminal_responsibility'), X['AGESRC']]
    if lo >= 14: return ('ok', 'children under %d cannot be prosecuted' % lo)
    if lo <= 0: a = 'There is no clear lower age in %s below which a child cannot be put on trial.' % nm
    else: a = pick(i, 'a1', 'A child can be prosecuted in %s from the age of %s.', 'In %s a child of %s can be arrested and put on trial.') % (nm, W_(lo))
    if full and 0 < lo < full <= 21: a += ' At that age it is only for some crimes or with lighter penalties, and the ordinary rules start at %d.' % full
    a += ' United Nations experts on the rights of the child say the age should be at least 14 everywhere.'
    if lo <= 10: b = 'Picture %s-year-old you know. %s are still losing milk teeth, believe most of what adults tell them, and will agree to nearly anything if it means going home. Put in a police room, a child that age can be talked into confessing in minutes.' % (('an ' if max(lo, 7) == 8 else 'a ') + W_(max(lo, 7)), 'Children of that age')
    else: b = 'At %s most children cannot follow a court hearing, let alone give instructions to a lawyer. They will often say yes to whatever an adult in uniform suggests, because that is what adults have taught them to do.' % W_(lo)
    b += ' It rarely works, either. A child who steals is usually a child nobody is looking after, and locking them up introduces them to older ones and takes them out of school. Raising the age costs nothing. It moves the child from the police to social services, which is where the problem was to begin with.'
    return ('bad', [a, b], src)

CORP = {  # read one by one from the country reports
 'AFG': 'Courts can order flogging under Islamic law.', 'ARE': 'The law allows courts to order flogging.', 'BGD': 'The code of criminal procedure, which dates from 1898, still lets a court have men whipped with up to 30 strokes, and boys under 16 with up to 15.',
 'BRN': 'Whipping is a lawful sentence for a wide range of offences, and a 2018 order sets out what the rod must be made of.', 'BWA': 'A court can order a man or boy to be caned for crimes that include assault, robbery and travelling by train without a ticket.',
 'DMA': 'A law from 1881 still lets a High Court judge have a boy under 14 privately whipped, with up to 12 strokes of a tamarind rod.', 'ERI': 'The penal code allows young offenders to be caned.', 'IRN': 'Flogging is a lawful sentence under the Islamic penal code.',
 'LBY': 'The law prescribes lashes for some offences under Islamic law.', 'MDV': 'Flogging is lawful as a sentence for offences under Islamic law.', 'MRT': 'The criminal code provides for amputation and flogging.', 'QAT': 'Flogging is lawful as a sentence under Islamic law, including for people aged 16 and 17.',
 'SAU': 'Both flogging and amputation are lawful as sentences.', 'SOM': 'Corporal punishment is lawful as a sentence under Islamic law.', 'TON': 'The Criminal Offences Act of 1926 still allows men to be whipped with up to 26 strokes, and boys under 16 with up to 20.',
 'TUV': 'An island court may still be able to have a boy caned in place of another sentence, under a law of 1965.', 'TZA': 'On the mainland, courts can order men and boys to be caned, and for some offences a minimum-sentence law requires it.', 'YEM': 'The criminal code provides for amputation, flogging and injuring the offender in return.',
 'MYS': 'Caning is a lawful sentence in the ordinary courts, and the Islamic courts can order it as well.', 'PAK': 'Whipping has not been completely removed from the law.'}
def corporal(i, W, X):
    e = W[i].get('ecp'); nm = X['pname'](i)
    if not e or not e.get('sent'): return None
    u = ECP('https://endcorporalpunishment.org/reports-on-every-state-and-territory/')
    if i in CORP:
        a = 'In %s a court can sentence you to be beaten. %s' % (nm, CORP[i]) if i not in ('PAK', 'TUV') else 'In %s a court may still be able to order a beating. %s' % (nm, CORP[i])
        b = 'It is done by an official as part of the job, on a date and at a place written on an order. Unlike a prison term, it cannot be cut short on appeal once it has happened. International law forbids cruel, inhuman and degrading punishment, and a deliberate beating ordered by a court is about as plain an example as there is.'
        return ('bad', [a, b], [u])
    if re.search(r'(?i)unlawful|prohibited|abolished|not available|no provision|not a permitted', e['sent'][:400]): return ('ok', 'no court can sentence a child to be beaten')
    return None

GAYX = {'RUS', 'LBN', 'IDN', 'EGY', 'IRQ', 'SWZ'}
def gay(i, W, X):
    g = W[i].get('gay'); nm = X['pname'](i)
    if not g: return None
    u = WK('LGBTQ rights by country or territory', 'LGBTQ_rights_by_country_or_territory')
    S = {'RUS': 'Sex between men has been legal in Russia since 1993. In Chechnya, which is part of Russia, men believed to be gay have been rounded up, and some killed, without any law being used at all.',
         'LBN': 'Article 534 of the penal code in Lebanon has been used against gay people. Some judges have refused to apply it. The question has never been settled, so the answer depends on which judge you get.',
         'IDN': 'Being gay is not a crime in most of Indonesia. In the province of Aceh it is, and morality laws are used against people elsewhere.',
         'EGY': 'No law in Egypt names it, and people are jailed for it all the same, mostly under a law on debauchery. Sentences can run to many years.',
         'IRQ': 'Iraq made it a crime to be gay in 2024. The sentence is 10 to 15 years in prison.', 'SWZ': 'Sex between men is a crime in Eswatini under the old common law. The country has talked about repealing it, and the rule is not being enforced.'}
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
        if re.search(r'(?i)not enforced|unenforced|in abeyance|unenforceable', g): a += ' It is not being enforced at the moment.'
        elif re.search(r'(?i)rarely|occasionally', g): a += ' People are prosecuted now and then.'
        if since and int(since.group(1)) < 1965 and i not in ('ERI', 'ETH') and (re.search(r'\(as |\(Colony|Protectorate', g) or int(since.group(1)) < 1900): a += ' The law was brought in under foreign rule and never taken out.'
    else: return ('ok', 'being gay is not a crime')
    b = pick(i, 'g1', 'A law like this does damage even when nobody is in court. It hands every police officer, landlord and angry relative something to use against you. People pay to keep a name out of a file. They do not report being robbed or raped, because explaining how it happened would mean confessing to a crime.', 'Two adults at home are harming nobody, so the evidence has to come from somewhere else: a phone that was searched, a fake date set up by police, a neighbour. Unpaid blackmail turns into arrests. Even where cases are rare, doctors, employers and schools behave as if the law were watching.')
    b += ' More and more countries have struck such laws down, often through one person taking a case to the top court, so the way out is well mapped.'
    return ('bad', [a, b], [u])

def blasph(i, W, X):
    k = W[i].get('bl'); nm = X['pname'](i)
    if not k: return ('ok?', '')
    sev, yr, url = k; src = [['End Blasphemy Laws campaign, country page (last updated %s)' % yr, url]]
    if sev == 'Repealed': return ('ok', 'the law against blasphemy has been repealed')
    a = {'Death': 'In %s you can be sentenced to death for insulting religion or for leaving it.', 'Prison': 'You can go to prison in %s for insulting a religion.', 'Legal / Defacto': 'There is still a law in %s under which you can be punished for insulting religion, though the penalty is usually a fine or another lesser one.', 'Local Restrictions': 'Parts of %s still have laws against insulting religion.'}[sev] % nm
    b = pick(i, 'b1', 'Who decides what counts as an insult? In practice, whoever makes the complaint. It can be a joke, a drawing, a question in a classroom or a post shared by somebody else. These laws are often used to settle other scores, such as a quarrel over land or a shop that is doing too well, because an accusation is easy to make and hard to answer.', 'These laws are said to protect believers. The people they catch are mostly from smaller faiths, or have none, or belong to the main one and see it differently. Since God does not appear in court, the case comes down to whether somebody says they were offended.')
    if sev == 'Death': b += ' Where the penalty is death the accusation alone is dangerous, as crowds do not wait for a verdict.'
    else: b += ' Even a case that is thrown out costs months, a lawyer and sometimes a home.'
    return ('bad', [a, b], src)

def abort(i, W, X):
    g = W[i].get('abort'); nm = X['pname'](i)
    if not g: return None
    life, health, rape, fetal, soc, req = [str(x) for x in g]; P = lambda x: bool(re.match(r'(?i)prohibited', x))
    u = WK('Abortion law, table by country', 'Abortion_law')
    if not P(req): return ('ok', 'abortion is allowed on request in early pregnancy') if re.search(r'(?i)week|limit|permit|day|month|trimester', req) else None
    if not P(soc): return ('ok?', '')
    if P(life): a = 'Abortion is a crime in %s in every case, including when the pregnancy is going to kill the woman.' % nm
    else:
        al = [t for x, t in ((health, 'to protect her health'), (rape, 'after a rape'), (fetal, 'when the foetus has a serious condition'), (soc, 'for economic or social reasons')) if not P(x)]
        no = [t for x, t in ((health, 'to protect her health'), (rape, 'after a rape')) if P(x)]
        a = 'In %s abortion is a crime unless it is done to save the woman\'s life%s.' % (nm, ((', ' if len(al) > 1 else ' or ') + join(al, 'or')) if al else '')
        if no: a += ' It is not allowed %s.' % join(no, 'or')
    b = pick(i, 'ab', 'When something is a crime, the hospital becomes a place where you can be reported. A woman who is bleeding after a miscarriage looks the same to a doctor as one who has taken a pill, and nurses have called the police in both cases. So people arrive late or not at all.', 'Laws like this fall on the people without money. Somebody who can pay travels to another country for a weekend. Somebody who cannot pay goes to whoever will do it, and if it goes wrong has to choose between a doctor who may report her and staying at home.')
    b += ' Who can be charged differs from place to place: the woman, the doctor, the friend who drove her, or all three. It is worth finding out before you need to know, and an organisation that works on women\'s health there can tell you without taking your name.'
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
    elif ill: a0 = 'Cannabis, the drug the police find most often, is illegal in %s%s.' % (nm, ', though the law is often not enforced' if re.search(r'(?i)unenforced|often', r) else '')
    else: a0 = None
    if not sh and not po and not a0: return ('ok', 'having a little cannabis for yourself is %s' % ('legal' if leg else 'not treated as a crime')) if (leg or dec) else None
    a = a0 or ('Cannabis is %s in %s, and drug cases still fill a lot of cells.' % ('legal' if leg else 'no longer treated as a crime in small amounts', nm) if (leg or dec) else 'Drug cases fill a lot of cells in %s.' % nm)
    if sh and sh[2] >= 3: a += ' %s people were in prison there for drug offences in %s, which is %s of everyone inside.' % (X['num'](sh[0]), sh[1], X['about'](sh[2]) if sh[2] >= 4 else 'a small share'); src.append(X['UNP'])
    if po and po[2] >= 1: a += ' Having drugs, as opposed to selling them, accounts for %s of them.' % X['num'](po[0]) if sh and sh[2] >= 3 and po[1] == sh[1] and po[0] < sh[0] else ' %s people were in prison there in %s for having drugs, as opposed to selling them.' % (X['num'](po[0]), po[1]); src.append(X['UNP']) if X['UNP'] not in src else None
    b = pick(i, 'dr', 'Most of the people caught are at the bottom: users, and people paid a little to carry or hold something. They are easy to find, and the people who run the trade are not. Locking up a courier leaves a vacancy that is filled the same week, while the courier comes out with a record that makes ordinary work harder to get.', 'Searches for drugs are how many people meet the police for the first time, and who gets searched depends on where they live and what they look like. Something the size of a teabag can then decide whether they get a job, a visa or a flat for years afterwards.')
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
        kinds = {'entry': 'crossing the border without permission', 'stay': 'staying on without permission', 're-entry': 'coming back after being sent away', 'exit': 'leaving without permission'}
        ks = []; 
        for x in cr:
            w = x[0].split()[-1].lower(); t = kinds.get(w)
            if t and t not in ks: ks.append(t)
        top = max(x[1] for x in cr)
        if ks: a = 'In %s you can be jailed as a criminal for %s.' % (nm, join(ks, 'or')) + (' The longest sentence recorded is %s, for %s.' % (dur(top), kinds[[x[0].split()[-1].lower() for x in cr if x[1] == top][0]]) if top and [x[0].split()[-1].lower() for x in cr if x[1] == top][0] in kinds else '')
    if mx:
        m = 'You can be held for up to %s while the authorities decide whether to send you away' % dur(mx[0])
        a += (' ' if a else 'In %s, if you have no papers, you can be locked up without being accused of a crime. ' % nm) + m + ', going by the limit recorded in %s.' % mx[1]
    if not a: return None
    b = pick(i, 'mg', 'This is prison without most of the protections prison comes with. There is often no free lawyer, no fixed end date, and nobody has to prove you did anything except arrive. People who fled a war are held beside people who overstayed a visa, sometimes with their children.', 'Having no papers hurts nobody, and the people held for it include families, and refugees whose claims are later accepted. Not knowing when it will end is what they say is hardest. A convicted thief has a release date to count towards and they do not.')
    b += ' If someone you know is being held, ask for the detention order in writing, because it has to give a reason and there is nearly always a deadline for challenging it. This data is collected country by country and some of it is several years old, so check the current law.'
    return ('bad', [a, b], src)

def race(i, W, X):
    f = (X['IND'].get(i, {}).get('wpb') or {}).get('for'); m = W[i].get('mig'); nm = X['pname'](i)
    if not f or not m or m[0] < .3: return None
    v, p = f['v'], m[0]; r = v / p
    if v < 8 or r < 1.6: return ('ok?', '')
    a = 'People born abroad make up about %s per cent of everyone living in %s. In its prisons, foreigners are %s per cent.' % (X['num'](p, 1), nm, X['num'](v, 1))
    a += ' (Some people born abroad are citizens by now, so the real gap is wider.)'
    a += ' That is %s the share you would expect.' % ('about one and a half times' if r < 1.75 else 'about twice' if r < 2.4 else 'about %s times' % W_(int(round(r))) if r < 18 else 'many times')
    b = 'Before you conclude that foreigners commit more crime, follow one of them through the system. The police stop them more often, because of how they look or because checking papers is the job. At the bail hearing they have no fixed address and no family nearby, so the judge keeps them in. They may not understand the questions. They cannot always get the community sentence a local would get, and some are inside only because of their papers, or were arrested at the airport and never lived there at all. Each step adds a few more, and the last step is the prison count.'
    b += ' If you meet somebody in this position, their consulate has to be told if they ask for it, and can sometimes pay for an interpreter.'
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
    if su: ex.append('%s %s suicide' % (X['num'](su) if su > 18 else W_(su), 'was a' if su == 1 else 'were') if su == 1 else '%s of the deaths were suicides' % (X['num'](su) if su > 18 else W_(su)))
    if hom: ex.append('%s %s killed by another person' % (X['num'](hom) if hom > 18 else W_(hom), 'was' if hom == 1 else 'were'))
    if ex: e = join(ex); a += ' ' + e[0].upper() + e[1:] + '.'
    b = pick(i, 'de', 'When you lock somebody up you take over their safety completely. They cannot go to a doctor, leave a room with a violent person in it, or open a window. So every death inside needs an explanation from the state. "Natural causes" often covers an infection nobody treated, or a heart attack that was reported through a cell door for an hour.', 'Prisoners are mostly young adults, who should hardly ever die. Many of these deaths have something in common with each other: the person had been asking for help. The first days after arrest and the days after bad news are when suicides happen, and a guard with ten cells to watch can notice while a guard with a hundred cannot.')
    b += ' Ask for the inquest or the investigation report on each one. If there is none, that is the story. Countries count these deaths differently, and low numbers sometimes mean that people are sent to hospital to die and are left out.'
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
    b = pick(i, 'wo', 'Being so few is a problem in itself. Prisons are planned around men, so women get the spare wing, or one prison for the whole country, sometimes hundreds of kilometres from their children. Clothes, searches, health care and training are all set up for somebody else. Asking for a sanitary towel can mean asking a male guard.', 'Most women in prison have children, and when a mother goes in, the home usually goes with her. Babies may stay in the cell for the first months or years, depending on the country, and then be handed to a relative at the gate. Because there are so few women\'s prisons, a visit can take a whole day\'s travel, and many children simply stop coming.')
    b += ' The United Nations agreed a set of rules for women prisoners in 2010, called the Bangkok Rules. They say a pregnant woman or a mother of small children should be given a sentence outside prison wherever that is possible. Ask whether the courts here are told to consider it.'
    return ('bad', [a, b], [X['WPBL'](i), X['BKK']])

def status_crimes(i, W, X):
    v = W[i].get('vd', {}); d, j = v.get('cldiscm'), v.get('meharjrn')
    if d is None or j is None: return None
    dd = min(d, v.get('cldiscw', d)); nm = X['pname'](i)
    if dd >= 3 and j >= 3: return ('ok', 'people can talk politics and report the news without much risk of arrest')
    A = {0: 'In %s people are punished quickly and harshly for saying what they think about politics, even in private.', 1: 'People in %s are often harassed or worse for giving a political opinion.', 2: 'In %s people sometimes get into trouble for giving a political opinion.'}
    a = (A[dd] % nm) if dd in A else 'Most people in %s can say what they think. Reporters are less safe.' % nm
    a += {0: ' No reporter dares to offend the powerful, because something bad would be certain to follow.', 1: ' Reporters who offend the powerful are nearly always harassed, arrested or beaten, and in the end forced to stop.', 2: ' Some reporters who offend the powerful are forced to stop, and others manage to keep going.', 3: ' Reporters are seldom touched.', 4: ' Reporters are left alone.'}[j]
    a += ' These are the answers specialists gave the V-Dem project about 2025.'
    b = pick(i, 'sp', 'The charge is hardly ever "criticising the government". It is insulting an official, spreading false news, tax evasion, or something to do with extremism. A prosecutor does not have to win. A year of hearings, a seized laptop and a ban on travelling will stop most people, and everybody who knows them.', 'Look at which crimes are written loosely. Words like "false news", "insult", "disturbing public order" and "national unity" can be made to fit almost any sentence. Loose words in a criminal law are useful to whoever decides which cases to bring.')
    b += ' If you write about somewhere like this, keep copies outside the country, agree with a friend when you will check in, and have a lawyer\'s number that is not only in your phone.'
    return ('bad', [a, b], [VD])

def capture_extra(i, W, X):
    """a paragraph added to the section on government pressure"""
    v = W[i].get('vd', {})
    if not v: return None
    s = []
    if v.get('jupurge') in (0, 1, 2): s.append({0: 'In 2025 there was a mass purge of judges', 1: 'In 2025 a small number of important judges were removed for political reasons', 2: 'In 2025 a few judges were removed without good reason'}[v['jupurge']])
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
    a = 'In %s, %s people were brought before the criminal courts in %s and %s were convicted. That is %s in every hundred.' % (y, X['num'](b_), nm, X['num'](a_), X['num'](r, 1 if r > 98 else 0))
    b = pick(i, 'cv', 'If nearly everyone who is charged is convicted, the real decision is made earlier, by a prosecutor in an office, with no judge and no audience. Part of it may be that weak cases are dropped, which is good. Part of it is that judges trust the file the police hand them and that most people plead guilty. From outside you cannot tell which, so ask how many people are acquitted after saying they did not do it.', 'A number like that can mean the police nearly always find the right person. It can also mean that the court has stopped checking. The way to tell is to look at the people who said they were innocent and insisted on a trial, and count how many of those walked free. If the ministry of justice does not publish it, that is a good question for a member of parliament to ask.')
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
            return ('bad', ['When lawyers at the University of San Francisco went through the sentencing laws of 193 countries in 2012, %s was one of fewer than 40 that allowed prison for life with no chance of parole. The law may have changed since.' % nm,
                'Parole is a hearing where somebody has to look at who a person is now. Take it away and the only way out is a pardon from a politician, who has little to gain from giving one. People go in at twenty and are wheeled about at seventy. It also takes away any reason to behave, which makes the prison harder for everyone, staff included. Parole boards can and do say no. All a hearing gives you is the right to be asked.'], [USF])
        return ('ok?', '') if i in X['UN193'] else None
    if i in NOLIFE: return ('ok', 'no civilian court can sentence anybody to prison for life')
    if i not in LIFE: return None
    y = LIFE[i]
    if y == 0: a = 'A life sentence in %s means life. There is no date at which you can ask to be let out, and the only way is a pardon.' % nm
    else: a = 'In %s a person serving life has to wait %s years%s before anybody can consider letting them out.' % (nm, W_(y), ' or more, depending on the crime,' if i in ('CAN', 'BEL', 'CZE', 'CHN', 'POL', 'SRB') else '')
    b = 'Think of what you were doing that many years ago. People change a great deal in that time, and most crimes of violence are committed by the young. ' if y >= 20 else ''
    b += 'The point of a hearing is that somebody has to look at who the person is now, and not only at what they did then. Without one, prisons slowly fill with old people who are a danger to nobody and need nursing. It also takes away the reason to behave, which makes the place harder for everyone, staff included. Parole boards can and do say no. All a hearing date gives you is the right to be asked.'
    if 0 < y < 15: return ('ok?', '')
    return ('bad', [a, b], [u])

# longest time in a punishment cell, in days, and the longer limit where one applies
SOLD = {'ALB': 14, 'ARG': (15, 'up to 42 for serious offences'), 'AUT': 28, 'BEL': 14, 'BOL': 10, 'BRA': 30, 'CHE': 30, 'CHL': 10, 'COL': 15, 'CZE': 28, 'DNK': 28, 'ESP': 14, 'EST': 90, 'FRA': 30, 'HRV': (14, 'up to three months in very serious cases'),
        'HUN': 25, 'IND': (30, 'and up to three months for people with long sentences'), 'IRL': 3, 'ISR': (7, 'and it can be repeated after a break of a week'), 'ITA': (15, 'and it can be imposed again and again'), 'JPN': (30, 'and it can be stretched to 60'), 'LKA': 15, 'MEX': 15, 'NLD': 14,
        'PER': (30, 'and it can be stretched to 45'), 'POL': 28, 'PRI': (45, 'and up to 135 for people who have broken the rules before'), 'ROU': 10, 'SRB': (15, 'and it can be stretched to 30'), 'SVN': 14, 'TUR': 20, 'UKR': 90, 'URY': (10, 'or up to 90 in your own cell'), 'VEN': 15, 'ZAF': (7, 'or 42 if a disciplinary official orders it')}
SOLX = {'HUN': ' Nobody may visit you, and there is no television, radio or newspaper.', 'JPN': ' You may not read, write or get letters, and you go outside for 30 minutes a week.', 'MEX': ' Inspectors have found that in practice people are kept there for much longer.', 'DNK': ' Stays of more than 15 days went from 7 in 2015 to 705 in 2019.', 'CHL': ' There are no visits and no phone calls.', 'POL': ' There are no visits and no phone calls.', 'ROU': ' There are no visits and no phone calls.', 'AUT': ' There are no visits and no phone calls.'}
SHAL = ['Sharon Shalev, Mapping Solitary Confinement (2024), published by the Association for the Prevention of Torture', 'https://www.apt.ch/sites/default/files/2024-01/mapping-solitary-confinement-shalev.pdf']
def solitary(i, W, X):
    d = SOLD.get(i); nm = X['pname'](i)
    if not d: return None
    n, more = d if isinstance(d, tuple) else (d, '')
    if n <= 15 and not more: return ('ok', 'nobody can be kept in a punishment cell for more than %d days' % n)
    a = 'If you break a rule in a prison in %s, you can be shut in a cell alone for up to %s%s.' % (nm, 'three months' if n == 90 else '%d days' % n, ', ' + more if more else '') + SOLX.get(i, '')
    b = 'The United Nations rules for prisons say nobody should be held like this for more than 15 days in a row. After about that long, being alone for 22 hours a day begins to do lasting harm to the mind. People talk to themselves, cannot sleep, and hurt themselves. It is usually ordered by the prison and not by a judge, and the offence can be as small as talking back.'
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
    b = pick(i, 'in1', 'Prisons are closed buildings, and that is the difficulty. Whatever happens inside, the only people who can describe it are the prisoners, who are not believed, and the staff, who work with each other every day. A visitor with a right to walk in on a Sunday night without calling first sees the bucket in the corner, the prisoner who has not been let out since Tuesday, and the medicine cupboard with nothing in it.',
             'Staff behave differently when somebody might come through the door. That is most of what inspection does. It also gives prisoners one person to tell who is not paid by the prison, and it puts on paper what the prison service already knows and would rather not publish.')
    if n and n[0]:
        y = n[0][-4:]; d = n[1] or ''
        if not d or 'nder consideration' in d.lower() or d == 'N/A':
            if int(y) >= 2025: return ('ok?', '')
            a = '%s signed up in %s to a United Nations treaty that lets independent inspectors walk into any prison or police cell. Every country that joins is supposed to choose its own team of inspectors within a year. According to the Association for the Prevention of Torture, which keeps the list, this one has not got a team yet.' % (X['Cap'](nm), y)
            return ('bad', [a, b + ' If you want to push for it, the promise has already been made, so the question for a member of parliament is short: who are the inspectors, and when do they start?'], [APT, UNOP])
        return ('ok', 'the country has joined the United Nations treaty on prison inspection and has named a body to do it')
    a = 'There is a United Nations treaty under which independent inspectors can walk into any prison or police cell, unannounced, and talk to prisoners in private. Nearly 100 countries have joined it. %s has not%s.' % (X['Cap'](nm), ', although it signed and said it would' if n else '')
    c = ' There may still be somebody who visits, such as an ombudsman, a judge or the Red Cross. Find out three things about them: whether they can arrive without warning, whether they can speak to a prisoner alone, and whether what they write is published.'
    if i in ('IRL', 'AND', 'SMR', 'MCO'): c = ' Inspectors sent by the Council of Europe do come every few years and publish what they find if the government agrees. Somebody based in the country could come every month.'
    return ('bad', [a, b + c], [APT, UNOP])

def _rk(k, i, X):
    v = [d['wjp'][k] for d in X['IND'].values() if k in d.get('wjp', {})]
    x = (X['IND'].get(i, {}).get('wjp') or {}).get(k)
    return (None, None, None) if x is None else (x, X['ordinal'](1 + sum(1 for q in v if q > x)), len(v))

def investig(i, W, X):
    x, r, n = _rk('8.1', i, X); nm = X['pname'](i)
    if x is None: return None
    if x >= .6: return ('ok', 'most serious crimes are investigated properly, going by the World Justice Project survey')
    a = 'When something is done to you in %s, will anyone find out who did it? The World Justice Project asks households and lawyers whether criminals are caught and charged, and whether the police and prosecutors have the skills and the money to do it. The answers come to %.2f, %s of %d.' % (nm, x, r, n)
    b = {0: 'This low, most people do not expect an investigation at all. They report a theft only if the insurance asks for the paper. Families of people who were killed end up looking for witnesses themselves, and some neighbourhoods pay their own guards or take revenge.',
         1: 'In this range some cases are solved and many are not, and which ones depends a good deal on whether the victim has money, time or a relative who knows someone. The file is opened, and then it sits.',
         2: 'This is a middling result. Cases with an obvious suspect get solved. The ones that need patient work, such as fraud, trafficking or a killing with no witness, are where things stall.'}[0 if x < .3 else 1 if x < .45 else 2]
    b += pick(i, 'iv', ' It matters for people who are accused as well. Police who cannot gather evidence still have to produce results, so they fall back on a confession or on whoever was nearby. If you report a crime, ask for the number of the report and the name of the officer, and keep both.',
              ' There is a second victim in a bad investigation, which is the wrong person who gets picked up. If nobody collects fingerprints, phone records or camera footage, the case rests on what one person says they saw, and people are poor at recognising strangers. Keep your own copy of anything you hand in.')
    return ('bad', [a, b], [X['WJPL']])

def rehab(i, W, X):
    x, r, n = _rk('8.3', i, X); nm = X['pname'](i)
    if x is None: return None
    if x >= .6: return ('ok', 'prisons do fairly well at keeping people from offending again, going by the World Justice Project survey')
    a = 'A prison sentence ends one day, for nearly everyone, and then the person is your neighbour again. The World Justice Project asks whether the prisons in each country are safe, treat people lawfully and leave them less likely to commit another crime. %s gets %.2f, %s of %d.' % (X['Cap'](nm), x, r, n)
    b = pick(i, 'rh', 'Look at it from the week of release. You have a bus ticket, no phone that works, no papers, a record that employers ask about, and the telephone numbers of the people you shared a cell with. Whether you manage depends on what happened in the years before: whether you learned to read properly or got a trade, stayed in touch with your family, and got off whatever you were taking.',
             'Most people in prison left school early, and many were drinking, using drugs or ill before they came in. A few hours of class a day, a real job and treatment would cost less than locking the same person up a second time. In crowded prisons these are the first things to go, because there are not enough staff to walk people from the cell to the classroom.')
    b += ' Ask the prison service what share of people come back within two years. Many governments do not count.' if x < .45 else ' Ask the prison service what share of people come back within two years, and what each prison does in the last month of a sentence.'
    return ('bad', [a, b], [X['WJPL']])

def unequal(i, W, X):
    x, r, n = _rk('8.4', i, X); nm = X['pname'](i)
    if x is None: return None
    if x >= .65: return ('ok', 'the police and courts mostly treat people alike, going by the World Justice Project survey')
    a = 'Two people do the same thing on the same night. Do they get the same treatment? The World Justice Project asks whether police and judges in each country treat people worse for being poor, foreign, female, gay, or from the wrong group or religion. %s gets %.2f, %s of %d.' % (X['Cap'](nm), x, r, n)
    b = {0: 'That is one of the lower scores.', 1: 'That is a poor score.', 2: 'That is in the middle.'}[0 if x < .35 else 1 if x < .5 else 2] + pick(i, 'uq', ' Very little of this is written down anywhere. It is in who gets stopped, who is let off with a warning, whose word is believed and who is sent home to wait for trial. Each officer and each judge can explain the single decision. You only see the pattern when you put a few thousand of them side by side.',
         ' The unfairness adds up. Being stopped more often means a longer record. A longer record means no bail. No bail means pleading guilty to get out, and the next judge sees a person with convictions and gives a longer sentence. By the end the figures seem to show that one group commits more crime.')
    b += pick(i, 'uq2', ' If you want to test it where you live, ask for the number of stops, arrests and prison sentences by neighbourhood or by nationality. If they say they do not keep it, ask why not.', ' If it happens to you, write down the time, the place, the badge number and exactly what was said, the same day. Complaints that fail usually fail for want of those four things.')
    return ('bad', [a, b], [X['WJPL']])

def costs(i, W, X):
    d = W[i].get('db'); nm = X['pname'](i)
    if not d or 'cost' not in d: return None
    c, y = d['cost'], d.get('days') or 0
    if c < 25 and y < 600: return ('ok', 'taking an ordinary unpaid debt to court cost about %s per cent of the sum when the World Bank last checked' % X['num'](round(c)))
    a = 'Say somebody in %s owes you money and will not pay. The World Bank worked through a case like that in each country, for a sum equal to two years of average income. Lawyers, court fees and getting the judgment carried out came to %s per cent of what was owed%s. It took %s days from filing to being paid.' % (nm, X['num'](round(c)), ', which is more than you would win' if c > 100 else '', X['num'](round(y)))
    if d.get('court') and d.get('att'): a += ' The court fees alone were %s per cent, and the lawyer %s per cent.' % (X['num'](round(d['court'])) if d['court'] >= 1 else 'under 1', X['num'](round(d['att'])) if d['att'] >= 1 else 'under 1')
    b = pick(i, 'cs', 'For a small sum the share is usually bigger, because fees do not shrink with the claim. So a cleaner who was not paid for a month, or a tenant who wants a deposit back, does the sum and gives up, and employers and landlords know it.',
             'The one who can wait wins. A company can carry a case for years. Somebody owed a month of wages cannot, and will take half the money today. It is called a settlement, and it goes into the records as agreement.')
    b += ' Look for a small claims court, a labour court or legal aid before you pay anyone, since these are often free or close to it and are rarely advertised.'
    b += ' These figures are from 2019. The Bank stopped the report in 2021 after finding that ' + ('this country\'s own numbers had been tampered with in one or more editions, so treat them with care.' if i in ('CHN', 'SAU', 'ARE', 'AZE') else 'numbers for four other countries had been changed, and has not published these figures in the same form since.')
    return ('bad', [a, b], [DB20])

LAYLAW = {'GBR', 'FRA', 'NZL', 'DEU', 'SWE', 'NOR', 'FIN', 'JPN', 'KOR', 'TWN', 'HKG'}   # by ordinary law: Wikipedia, Jury trial and Lay judge
JURYASK = set('ATG BRB BLZ BHS DMA GRD GUY JAM KNA LCA TTO VCT MLT CHN EST HRV SVK MKD MNE LIE CHE'.split())   # the law may well provide for jurors or lay judges; not checked, so nothing is said
def jury(i, W, X):
    c = W[i].get('ccp')
    nm = X['pname'](i)
    if i in LAYLAW: return ('ok', 'ordinary people sit on serious criminal cases, as jurors or lay judges')
    if not c or i in NOCON or i in JURYASK or c.get('jury') not in (1, 2): return None
    if c['jury'] == 1: return ('ok', 'the constitution gives ordinary people a part in criminal trials, as jurors or lay judges')
    a = 'The constitution of %s does not give ordinary people any part in deciding criminal cases, as jurors or as lay judges sitting beside the professional. The constitutions of %d countries do.' % (nm, sum(1 for w in W.values() if (w.get('ccp') or {}).get('jury') == 1))
    b = pick(i, 'ju', 'Most countries manage without juries and many do it well, so this is not a fault by itself. It becomes one where the judges are under pressure from the government. Twelve strangers picked from a list are harder to threaten or promote than one judge with a career and a mortgage.',
             'People argue about juries, and with reason. They can be prejudiced, and they do not have to explain themselves. What they bring is somebody in the room who has never done this before and is still shocked by things a judge stopped noticing years ago.')
    b += ' An ordinary law may still provide for them, as it does in a number of countries, so check the criminal procedure code. Where there are none, the next best protection is that the trial is open, so go and sit in on one. In most countries you can walk in.'
    return ('bad', [a, b], [CCPS] + ([con(W, i)] if con(W, i) else []))

def witnesses(i, W, X):
    c = W[i].get('ccp')
    if not c or i in NOCON or c.get('examwit') not in (1, 2, 3, 4): return None
    nm = X['pname'](i)
    if i in COE and c['examwit'] == 4: return ('ok', 'the European Convention on Human Rights, which binds the country, gives people on trial the right to question witnesses')
    if c['examwit'] != 4: return ('ok', 'the constitution lets people on trial see the evidence or question the witnesses against them')
    a = 'If you are put on trial in %s, the constitution does not promise that you can see the evidence or put questions to the people who accuse you.' % nm
    b = pick(i, 'wt', 'Imagine being told that somebody saw you there, and not being told who, or what they said, or where they were standing. You cannot say that the person owes you money or was in another town that day. This comes up most in terrorism, drug and spying cases, where the police say that naming the source would put a life in danger. Sometimes that is true. It is also what somebody would say if the source were invented.',
             'A statement read out from a file cannot be asked anything. A witness standing in the room can: how far away were you, was it dark, what did the police offer you? Lawyers win cases on the answers to small questions like these. Without them a court is mostly checking that the paperwork is complete.')
    b += ' The right is usually in the criminal procedure law, and the main United Nations treaty on civil rights contains it, so there is something to quote. Ask for the whole file in writing, and ask the court to write down any refusal.'
    return ('bad', [a, b], [CCPS, X['ICCPR']] + ([con(W, i)] if con(W, i) else []))

def extradition(i, W, X):
    c = W[i].get('ccp'); e = (c or {}).get('excrim')
    if not c or i in NOCON or e not in (1, 2, 3, 90, 98): return None
    nm = X['pname'](i)
    if e == 2: return ('ok', 'the constitution forbids sending people abroad for trial')
    if e == 3: return ('ok', 'the constitution limits who can be sent abroad for trial, and for what')
    a = {1: 'The constitution of %s allows people to be handed over to another country to be tried or to serve a sentence, and sets no conditions.', 90: 'The constitution of %s leaves it to ordinary laws to decide when somebody can be handed to another country for trial.', 98: 'The constitution of %s says nothing about when you can be handed to another country for trial.'}[e] % nm
    b = pick(i, 'ex', 'There are good reasons to send people back, since otherwise anyone with a plane ticket could get away with murder. But the judge at home usually looks at the papers only, and not at whether you did it. Then you are in a country where you may not speak the language, have no visitors and cannot get bail because you are a foreigner.',
             'Governments also use it to reach people who have left. A journalist or an opposition politician in exile is charged with fraud at home, and a request goes out to every airport in the world. Some countries check what is behind such a request, and others put the person on the plane.')
    b += ' What to look for in the extradition law is short: does it refuse when the person could be executed or tortured, when the charge is really about politics, or when the person is a citizen? %s constitutions have at least one of those limits.' % X['Cap'](str(sum(1 for w in W.values() if (w.get('ccp') or {}).get('excrim') == 3)))
    return ('bad', [a, b], [CCPS] + ([con(W, i)] if con(W, i) else []))

def release(i, W, X):
    c = W[i].get('ccp')
    if not c or i in NOCON or c.get('prerel') not in (1, 2): return None
    nm = X['pname'](i)
    if i in COE and c['prerel'] == 2: return ('ok', 'the European Convention on Human Rights says people held before trial must be tried within a reasonable time or released')
    if c['prerel'] == 1: return ('ok', 'the constitution mentions release before trial as something a person can ask for')
    a = 'The constitution of %s does not mention letting people out while they wait for a trial. %d others do.' % (nm, sum(1 for w in W.values() if (w.get('ccp') or {}).get('prerel') == 1))
    b = pick(i, 're', 'So it depends on ordinary law and on the judge. In many places that comes down to money: pay the sum and go home, or stay in because you do not have it. Two people charged with the same thing wait in very different places, and the one in the cell is more likely to plead guilty, because that can be the quickest way home.',
             'Release is then a favour and not something you are owed. Judges rarely get into trouble for keeping somebody in, and they can lose their job over the one person who was let out and did something terrible. So when nothing in the law pulls the other way, they keep people in.')
    b += ' What helps at that first hearing is ordinary paper: a rental contract, a letter from an employer, a relative in the room who can say where you live. If someone you know is arrested, that is the most useful thing you can do on the first day.'
    return ('bad', [a, b], [CCPS] + ([con(W, i)] if con(W, i) else []))

ACEX = {'CAN', 'AUT'}   # entries out of date: both countries have since stopped banning prisoners as a group
def disenfranch(i, W, X):
    c = W[i].get('ccp') or {}; nm = X['pname'](i); e = W[i].get('ace') if i not in ACEX else None
    k = e[0] if e else []; has = 'inc' in k or 'prev' in k; cc = c.get('votelim_2') == 1 and i not in NOCON
    if not has and not cc: return ('ok?', '') if e and int(e[1]) >= 2012 else None
    a = []; s = []
    if cc: a.append('In %s the constitution itself allows the vote to be taken away from people who have been convicted.' % nm); s += [CCPS] + ([con(W, i)] if con(W, i) else [])
    if has:
        who = 'some or all people serving a prison sentence' if 'inc' in k else 'some people with a conviction'
        t = ('The ACE Electoral Knowledge Network, which keeps a record of election rules, lists %s as shut out of voting' if cc else 'In ' + nm.replace('%', '%%') + ', %s cannot vote, according to the ACE Electoral Knowledge Network, which keeps a record of election rules') % who
        x = []
        if 'inc' in k and 'prev' in k: x.append('some people who have already served their time')
        if 'det' in k: x.append('people who are only being held')
        t += ('. It also lists %s.' % join(x, 'and')) if x else '.'
        t += ' Its entry was last checked in %s%s.' % (e[1], ', so ask whether the rule has changed since' if int(e[1]) < 2015 else '')
        a.append(t); s.append(ACE)
    b = 'So the people who have seen the police, the courts and the prisons from the inside are the ones who cannot vote on them. It also gives a government a tool. Convict an opponent, on almost anything, and they are off the electoral roll and usually off the ballot as well. Check three things in the electoral law: which crimes it covers, whether it lasts only as long as the sentence, and whether the vote comes back by itself or has to be applied for. Many people who could vote again are never told.'
    return ('bad', [' '.join(a), b], s)

def wrongful(i, W, X):
    return ('ok?', '') if X['IND'].get(i, {}).get('dp') == 'A' else None   # nobody can be wrongly sentenced to death where the penalty is gone

GENS = dict(inspect=inspect, investig=investig, rehab=rehab, unequal=unequal, costs=costs, jury=jury, witnesses=witnesses, extradition=extradition, money_bail=release, wrongful=wrongful, solitary=solitary, conv_rate=conv_rate, life_nopar=life_nopar, who_picks=who_picks, jud_immunity=jud_immunity, torture=torture, lawyer=lawyer, hold=hold, promises=promises, comp=comp, special_courts=special_courts, prison_labour=prison_labour,
            disenfranch=disenfranch, children=children, corporal=corporal, gay=gay, blasph=blasph, abort=abort, drugs=drugs, migrants=migrants, race=race, deaths=deaths, women=women, status_crimes=status_crimes)
