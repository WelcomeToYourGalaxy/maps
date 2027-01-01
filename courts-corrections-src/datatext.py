# -*- coding: utf-8 -*-
"""Turns the published figures for a country into running text, in the plain second-person voice of the field guides.
Every number comes from the World Prison Brief, Amnesty International or the World Justice Project; nothing else is asserted
about the country. Sentences that explain how a practice works in general carry no country-specific claim."""
import zlib
WORDS = ['none', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten']
def pick(i, salt, *opts): return opts[zlib.crc32((i + salt).encode()) % len(opts)]
def poss(n): return n + ("'" if n.endswith('s') else "'s")
def intenth(v): return max(0, min(10, int(round(v / 10.0))))

FR = [(3.5, 'one in thirty'), (5, 'one in twenty'), (6.7, 'one in fifteen'), (8.3, 'one in twelve'), (10, 'one in ten'), (12.5, 'one in eight'), (14.3, 'one in seven'), (16.7, 'one in six'), (20, 'one in five'), (25, 'one in four'),
      (33.3, 'one in three'), (40, 'four in ten'), (45, 'nearly half'), (50, 'half')]
def small(n, num): return WORDS[n] if 0 < n <= 10 else num(n)
def frac(v):
    f = min(FR, key=lambda x: abs(x[0] - v) / x[0]); return f[1]
def about(v):
    f = frac(v); return f if f.startswith('nearly') else 'about ' + f

def change(now, then):
    """a plain phrase for the change since 2000"""
    if not then or now is None: return None
    r = now / then
    if r >= 2.8: return 'about %s times what it was in 2000' % (WORDS[int(round(r))] if round(r) <= 10 else '%d' % round(r))
    if r >= 1.8: return 'about double what it was in 2000'
    if r >= 1.4: return 'up by about half since 2000' if r < 1.6 else 'up by around two thirds since 2000'
    if r >= 1.05: return 'up by %d per cent since 2000' % round(100 * (r - 1))
    if r > .95: return 'about the same as in 2000'
    if r > .55: return 'down by %d per cent since 2000' % round(100 * (1 - r))
    return 'less than half of what it was in 2000' if r < .5 else 'about half of what it was in 2000'

MID = '. Half the prison systems in the world lock up more than %s and half lock up fewer, so this is %s.'
def overview(i, d, nm, X):
    """X: helpers and world figures from build.py"""
    w = d.get('wpb') or {}; P = []; Cap = X['Cap']; num = X['num']; pc = X['pc']; circa = X['circa']; dated = X['dated']
    pre = w.get('pre', {}).get('v'); occ = w.get('occ', {}).get('v'); wj = d.get('wjp', {}); dp = d.get('dp'); ex = d.get('ex'); ds = d.get('ds')
    if 'total' in w:
        s = '%s has %s%s people in prison%s.' % (Cap(nm), circa(w['total']), num(w['total']['v']), dated(w['total']))
        if 'rate' in w:
            r = w['rate']['v']; rk = X['rate_rank'](r); N = X['NRATE']; med = num(X['MEDRATE'])
            s += ' That is %s out of every 100,000 people who live there' % num(r)
            if rk == 1: s += ', the highest rate of any prison system in the world.'
            elif rk <= 12: s += '. Of the %d prison systems in the World Prison Brief, only %d lock up a bigger share of their people.' % (N, rk - 1)
            elif r >= 1.35 * X['MEDRATE']: s += MID % (med, 'well above the middle')
            elif r <= .65 * X['MEDRATE']: s += MID % (med, 'well below the middle')
            else: s += MID % (med, 'close to the middle')
            t = X['TREND'].get(i, {}).get('rate')
            ch = change(r, t.get('y00')) if t else None
            if ch: s += ' The rate is %s.' % ch
        if w.get('combined'): s += ' The Brief lists this country\'s prison systems separately, and the figures here add them together.'
        P.append(s)
    else: P.append('The World Prison Brief has no figures for %s, so this map cannot say how many people are locked up there.' % nm)
    L = []
    if pre is not None:
        if pre >= 50: L.append('Most of the people inside (%s) have not been tried, or are still waiting for a final sentence.' % pc(pre) if pre >= 65 else pick(i, 'o1', 'The first thing to know about these prisons is that most of the people in them (%s) are still waiting for a trial or a final sentence.', 'More than half of the people inside (%s) have not been tried, or are still waiting for a final sentence.') % pc(pre))
        elif pre >= 30: L.append('%s of the people inside (%s) are still waiting for a trial or a final sentence.' % (Cap(about(pre)), pc(pre)))
        else: L.append('%s of the people inside are still waiting for a trial or a final sentence (%s), which is %s the world\'s middle figure of %s.' % (Cap(about(pre)) if pre >= 3 else 'Very few', pc(pre), 'below' if pre < X['MEDPRE'] - 1 else 'above' if pre > X['MEDPRE'] + 1 else 'about', pc(X['MEDPRE'])))
    if occ is not None:
        if occ > 200: L.append('The buildings hold more than twice the number of people they were made for.')
        elif occ > 120: L.append('The buildings are badly overfull, with about %d people for every 10 places.' % round(occ / 10.0))
        elif occ > 100: L.append('The buildings are slightly over the number they were made for.')
        elif occ < 75: L.append('The prisons are not full: about %d of every 10 places are in use.' % round(occ / 10.0))
        else: L.append('The prisons are close to full without being over.')
    if 'r8' in wj:
        rk = wj['r8']; N = X['NWJP']
        where = 'near the bottom' if rk > .85 * N else 'in the lower half' if rk > .5 * N else 'near the top' if rk <= .15 * N else 'in the upper half'
        L.append('When households and lawyers there are asked how the criminal courts behave in practice, the answers put the country %s of the World Justice Project\'s list, %s of %d.' % (where, X['ordinal'](rk), N))
    if dp == 'R' and ex: L.append('The state %sputs people to death.' % ('also ' if L else ''))
    elif dp == 'R': L.append('The death penalty is still in the law and can be used.')
    tail = ''
    if pre is not None and occ is not None and pre >= 45 and occ > 110:
        tail = 'These facts feed each other. Slow courts keep people waiting, the people waiting fill the cells, and a full prison is a harder place from which to find a lawyer and prepare a case.'
    elif pre is not None and pre >= 45:
        tail = 'So if you are trying to understand why people are locked up there, look first at who decides on bail and how long the courts take, and only then at the length of sentences.'
    elif occ is not None and occ > 120:
        tail = 'A system this full is usually sending too many people in, or keeping them too long, and either of those can be changed by law without building anything.'
    elif 'rate' in w and w['rate']['v'] >= 1.35 * X['MEDRATE']:
        tail = 'A rate this high normally comes from the sentencing law: how many things are punished with prison, and for how many years.'
    elif wj.get('8', 1) < .4:
        tail = 'So the written law is only part of the story. What matters as much is whether the people applying it can be bought or leaned on.'
    elif 'total' in w and (wj.get('8', 0) >= .6):
        tail = 'On these measures the country does better than most. That makes it a useful place to study what a system looks like when it locks up fewer people or tries them sooner, and it does not mean every person inside is treated fairly.'
    if L or tail: P.append(' '.join(L + ([tail] if tail else [])))
    return P

def sections(i, d, nm, X):
    w = d.get('wpb') or {}; out = {}; Cap = X['Cap']; num = X['num']; pc = X['pc']; circa = X['circa']; dated = X['dated']; ordinal = X['ordinal']
    wj = d.get('wjp', {}); WPBL = X['WPBL']; pn = poss(nm)
    # ------------------------------------------------ jailed before any verdict
    if 'pre' in w:
        f = w['pre']; v = f['v']; k = intenth(v); cnt = ' That is %s people.' % num(f['n']) if f.get('n') else ''
        if v >= 50: a = pick(i, 'p1', 'Pick ten people at random from %s prisons and about %s of them have not been convicted, or are still waiting to hear their sentence.' % (pn, WORDS[k]), 'Most of the people in %s prisons are there without a final verdict. Out of every ten, about %s are still waiting.' % (pn, WORDS[k]))
        elif v >= 15: a = pick(i, 'p1', '%s of the people in %s prisons have not been convicted, or are still waiting to hear their sentence.' % (Cap(about(v)), pn), '%s of the people in %s prisons are there without a final verdict.' % (Cap(about(v)), pn))
        elif v >= 3: a = '%s prisoners in %s is waiting for a trial or a final sentence.' % (Cap(about(v)).replace(' in ', ' in every ') , nm)
        elif v >= 1: a = 'Very few prisoners in %s are recorded as waiting for a trial.' % nm
        else: a = 'Almost nobody in %s prisons is recorded as waiting for a trial.' % pn
        a += ' The World Prison Brief puts the share at %s%s%s.%s' % (circa(f), pc(v), dated(f), cnt)
        t = X['TREND'].get(i, {}).get('pre'); y = t.get('y00') if t else None
        if y is not None:
            if v - y > 3: a += ' In 2000 it was %s, so it has got worse.' % pc(y)
            elif y - v > 3: a += ' In 2000 it was %s, so it has come down.' % pc(y)
            else: a += ' It was much the same in 2000, at %s.' % pc(y)
        reg = X['region_mid'](i, 'pre')
        if reg and abs(reg[1] - v) > 4: a += ' The middle figure for %s is %s.' % (reg[0], pc(reg[1]))
        if v >= 50:
            b = pick(i, 'p2', 'Think about what that means if it is you. You have been arrested, and somebody says you did it. Nobody has proved it. You are in a cell with people who have been convicted, your job will not be kept open, and the rent is still due. If the court is slow, you can sit there longer than the sentence you would have got.',
                         'In daily life it works like this. You are arrested, a judge looks at the file for a few minutes and sends you to jail, and then the waiting starts. Your family loses your wage and has to find money for a lawyer and for visits. Some people wait longer than the longest sentence they could have been given.')
            c = 'It also bends the result. Somebody offered release today in return for a guilty plea will often take it, whether or not they did it, because the other choice is more months of waiting.'
        elif v >= 25:
            b = pick(i, 'p2', 'Each of them has been accused and not yet found guilty. Time in jail at that stage costs the same things a sentence does: the job, the flat, sometimes the children. None of it is given back if the case is dropped.',
                         'They may turn out to be guilty and they may not. In the meantime they lose what anyone in prison loses, starting with the job and the home, and an acquittal does not bring those back.')
            c = 'It matters for the outcome too. From inside a cell it is much harder to find witnesses, meet a lawyer and refuse a bad offer.'
        elif v >= 12:
            b = 'That is a smaller share than in most countries. It can mean that courts let people wait at home, or that they get to trial quickly.'
            c = 'For the people who are held, the cost is the same as anywhere. They lose work and home before anybody has decided whether they did it, so the thing to ask is how long the wait lasts and what reasons the judge has to give.'
        else:
            b = 'Read a figure this low with some care. It can mean that people are allowed to wait at home and are tried quickly. It can also mean that people awaiting trial are kept somewhere that is not counted as a prison, such as police cells, and so never reach this number.'
            c = 'The question to put to the government is where somebody is held between the arrest and the trial, and for how long.'
        t8 = wj.get('8.2')
        if t8 is not None and v >= 12:
            c += ' The World Justice Project scores how quickly and effectively criminal cases are decided in %s at %.2f out of 1%s' % (nm, t8, ', which says the wait is long.' if t8 < .4 else '.' if t8 < .6 else ', which is one of the better results.')
        if v >= 25: c += ' The main United Nations treaty on civil rights says that jailing people before trial must not be the general rule, and that anyone held has a right to be tried within a reasonable time or let go. If someone you know is being held, ask the lawyer two things: when the detention next has to be reviewed, and what the legal limit is.'
        out['pretrial'] = ([a, b + ' ' + c], [WPBL(i)] + ([X['ICCPR']] if v >= 25 else []) + ([X['WJPL']] if t8 is not None and v >= 12 else []))
    # ------------------------------------------------ overcrowding
    if 'occ' in w and w['occ']['v'] > 100:
        f = w['occ']; v = f['v']; ten = int(round(v / 10.0))
        if v >= 200: a = '%s prisons hold more than two people for every place they were built with.' % Cap(pn)
        elif v >= 115: a = pick(i, 'c1', 'For every 10 places in %s prisons there are about %d people.' % (pn, ten), 'Imagine a room in one of %s prisons with 10 beds. On average there are about %d people to put in it.' % (pn, ten))
        else: a = '%s prisons are just over the line, with slightly more people than places.' % Cap(pn)
        a += ' The World Prison Brief gives the occupancy as %s%s%s' % (circa(f), pc(v), dated(f))
        if 'cap' in w and 'total' in w and not w.get('combined') and abs(100.0 * w['total']['v'] / w['cap']['v'] - v) <= 2:
            a += ': %s people in a system the government says is built for %s' % (num(w['total']['v']), num(w['cap']['v']))
        a += '. That number is an average, so some prisons will be much worse than this and some will have room.'
        if v >= 150: b = pick(i, 'c2', 'Prisons this full tend to have the same things wrong with them wherever they are. People sleep on floors and in corridors, or in shifts. A whole room shares one toilet. Scabies and tuberculosis pass from one person to the next, and there are not enough staff to walk the wings, so the strongest prisoners end up in charge.', 'When a prison is this full it usually means people taking turns to lie down, water that runs out, and a long queue for the doctor. With too few guards for the number of people, order inside tends to be kept by whichever group of prisoners is best organised, and new arrivals may have to pay or join.')
        elif v >= 115: b = pick(i, 'c2', 'At this level cells made for one often hold two, and cells made for two hold three. People spend more hours locked in, because there are not enough staff to let everybody out. Visits, classes and medical appointments are the first things to be cancelled.', 'That usually means doubled-up cells, more hours behind the door, and longer waits for a doctor or a visit. Violence tends to go up, for the same reason it would in any building with too many frightened people in it.')
        else: b = 'A small excess like this is easy to shrug off, but it means there is no slack. When one wing closes for repairs, or there is a wave of arrests, people are doubled up at once.'
        pre = w.get('pre', {}).get('v')
        if pre is not None and v * (1 - pre / 100.0) < 100 and pre >= 12:
            b += ' Here is a sum worth doing. If the people still waiting for trial or sentence were not in there, the same buildings would be at about %d per cent, which is within what they were built for. Not all of those people could safely be let go, but it shows where the crowding comes from.' % round(v * (1 - pre / 100.0))
        elif pre is not None and v >= 130: b += ' Releasing people who are waiting for trial would help, but it would not be enough by itself here. The number of people being sentenced to prison would have to fall as well.'
        c = 'Keep in mind that each government decides for itself what counts as a place. %s' % ('Some allow a few square metres for each person and some allow much less, so a prison can look less crowded on paper than it is.')
        out['overcrowd'] = ([a, b + ' ' + c], [WPBL(i)])
    # ------------------------------------------------ the death penalty
    dp = d.get('dp'); ex = d.get('ex'); ds = d.get('ds')
    DIFF = 'The two numbers measure different things. A death sentence is a judge ordering that somebody be killed. An execution is the state carrying that order out. Between the two there can be years of appeals and a plea for mercy, or in some countries only weeks. So the people executed in 2025 are often not the ones who were sentenced in 2025.'
    def n_ex():
        if not ex: return None
        if ex['n'] is None: return 'thousands of people were executed, by its estimate, with the real figure kept secret' if ex['t'] else 'people were executed, though it could not establish how many'
        return '%s%s %s executed' % ('at least ' if ex['p'] else '', small(ex['n'], num), 'person was' if ex['n'] == 1 else 'people were')
    def n_ds():
        if not ds: return None
        if ds['n'] is None: return 'courts sentenced thousands to death' if ds['t'] else 'courts passed death sentences, though it could not establish how many'
        return 'courts sentenced %s%s %s to death' % ('at least ' if ds['p'] else '', small(ds['n'], num), 'person' if ds['n'] == 1 else 'people')
    if dp == 'R':
        bits = [b for b in (n_ds(), n_ex()) if b]
        if bits and ds and ex and ds['n'] is None and ex['n'] is None and not ds['t']:
            a = 'In %s a court can order that you be killed, and it happens. Amnesty International knows that death sentences were passed and carried out in 2025, and could not establish how many of either.' % nm
            b = DIFF + ' '
        elif bits:
            a = 'In %s a court can order that you be killed, and it happens. In 2025, Amnesty International found, %s.' % (nm, ', and '.join(bits))
            b = (DIFF + ' ') if (ds and ex) else ('Nobody is recorded as having been executed that year, but the sentences stand. A person under sentence of death can wait ten or twenty years without knowing whether the order will ever be carried out. ' if ds else 'Amnesty recorded no new death sentences that year, so the people who died had been waiting since earlier ones. ')
        else:
            a = 'The death penalty is part of ordinary criminal law in %s. Amnesty International recorded no death sentence and no execution there in 2025.' % nm
            b = 'That can change without anybody passing a law. While the penalty is on the books, a prosecutor can ask for it and a court can grant it. '
        b += pick(i, 'd1', 'Every other mistake a court makes can be put right to some degree. You can release a person, clear their name and pay them. Here there is nobody left to release.', 'Every criminal court convicts some innocent people. With any other sentence there is time for the mistake to come out. With this one the state has removed the person who most needed it to.')
        if ex or ds:
            if (ex and ex['p'] and ex['n']) or (ds and ds['p'] and ds['n']): b += ' "At least" is there because Amnesty confirmed that many and believes there were more.'
    elif dp == 'P':
        a = 'The law in %s still allows a court to sentence you to death for ordinary crimes such as murder, but nobody has been executed for at least ten years. Amnesty International calls this abolitionist in practice.' % nm
        if ds: a += ' Courts do still use it: in 2025, %s.' % n_ds().replace('courts ', 'they ')
        b = 'If you are the one sentenced, the pause is not much to rely on. You live on death row, usually in stricter conditions than other prisoners, and what keeps you alive is a habit of government and not a law. A new president or a shocking crime can end the habit quickly. That is why campaigners push for the penalty to be taken out of the statute altogether, which also cannot be reversed in an afternoon.'
    elif dp == 'O':
        a = '%s has abolished the death penalty for ordinary crimes such as murder and kept it for exceptional ones, usually crimes under military law or in wartime.' % Cap(nm)
        if ds: a += ' In 2025 %s.' % n_ds()
        b = 'For most people it will never matter. It matters as a door left open, because what counts as an exceptional time is decided by the government of the day.'
    if dp in ('R', 'P', 'O'):
        bb = [x for x in (n_ds(), n_ex()) if x]
        out['death'] = ([a, b], [X['AMNL']], ("In 2025, by Amnesty International's count, %s. " % ', and '.join(bb) if bb else '') + b)   # the third item follows a researched account
    # ------------------------------------------------ bribery, and government pressure
    N = X['NWJP']
    def neigh(k, v):
        r = X['region_ends'](i, k)
        if not r: return ''
        name, best, worst = r; o = []
        if best and best[0] != i: o.append('%s has the best score in %s, %.2f' % (Cap(X['pname'](best[0])), name, best[1]))
        if worst and worst[0] != i: o.append(('and %s the worst, %.2f' if o else '%s has the worst in the region, %.2f') % (X['pname'](worst[0]) if o else Cap(X['pname'](worst[0])), worst[1]))
        return ' ' + ', '.join(o) + '.' if o else ''
    if '8.5' in wj and wj['8.5'] < .65:
        v = wj['8.5']
        a = pick(i, 'b1', 'The World Justice Project asks households and lawyers in each country whether police, prosecutors and judges in criminal cases take bribes or do favours. It turns the answers into a score from 0 to 1, where 1 is clean.', 'How would you know whether a court can be bought? One way is to ask the people who use it. The World Justice Project puts that question to households and lawyers in %d countries and scores the answers from 0 to 1, with 1 meaning clean.' % N)
        a += ' %s gets %.2f, %s of %d.%s' % (Cap(nm), v, ordinal(wj['r85']), N, neigh('8.5', v))
        if v < .35: b = pick(i, 'b2', 'A score that low means people expect to pay. It can come up at any step: the officer who decides whether to write down the arrest, the clerk who can lose a file or find it, the prosecutor who picks the charge, the judge who sets bail. Each of them is a place where money changes what happens to you.', 'At this level, paying is part of how a case moves. An officer may want something to let you go at the roadside, and a clerk something to put your file in front of a judge this month and not next year. The sums can be small, and they still decide who goes home.')
        elif v < .5: b = pick(i, 'b2', 'A score in this range means it is common enough that people plan for it. It is less often an envelope for the judge than something smaller and earlier, such as an officer who will forget the report or a clerk who will move a file to the top.', 'In this range bribery is not in every case, but people know it is there. It mostly happens early on and out of sight, at the police station or in the court office, before a judge has seen anything.')
        else: b = 'A score in this range means most cases are decided without money changing hands, and that enough are not for people to have noticed.'
        b += ' If you have money, this can look like a way out. If you do not, it is the reason somebody with a stronger case against them walked free last week and you did not. It also works against honest people who have been accused, because paying can be quicker than proving your innocence. Keep a note of names, dates and amounts if you are ever asked. Anti-corruption bodies and journalists can do a lot with a pattern and very little with a rumour.'
        if '7.3' in wj: b += ' In the civil courts, where debts, land and divorces are decided, the score is %.2f.' % wj['7.3']
        out['jud_bribe'] = ([a, b], [X['WJPL']])
    if '8.6' in wj and wj['8.6'] < .65:
        v = wj['8.6']
        a = pick(i, 'g1', 'If the government wants you in prison, can a judge say no? The World Justice Project asks that in each country, and scores the answer from 0 to 1, where 1 means the criminal courts are left alone.', 'The World Justice Project also asks whether the government interferes in criminal cases. A score of 1 would mean the courts are left alone to decide, and 0 that they do as they are told.')
        a += ' %s gets %.2f, %s of %d.%s' % (Cap(nm), v, ordinal(wj['r86']), N, neigh('8.6', v))
        if v < .3: b = pick(i, 'g2', 'A score this low means people there do not expect a court to rule against those in power. In an ordinary case, a fight or a theft, you may still get an ordinary hearing. Everything changes if you are a reporter, a union organiser, a landowner in the way of a project or a member of the wrong party.', 'At this level, people take it as given that the result of a political case is known before it starts. You feel it most if you have annoyed somebody: a journalist, a protester, a business rival of a minister.')
        elif v < .5: b = pick(i, 'g2', 'A score in this range means pressure happens, and people see it in the cases that matter to politicians. It seldom takes the form of an order. A judge who rules the wrong way is passed over for promotion or moved to a distant town, and the others draw their own conclusions.', 'In this range the courts manage ordinary cases, and the trouble comes when somebody powerful takes an interest. Nobody has to telephone the judge. It is enough that the government has a say in who is promoted, who is transferred and whose budget is cut.')
        else: b = 'A score in this range means the courts mostly decide for themselves, with exceptions that people have noticed, usually where a minister or a large interest is involved.'
        b += ' To find the lever in any country, look up three things: who appoints the judges, who can remove them, and who decides which judge gets which case. If one office controls all three, the rest of the law on fair trials rests on that office behaving well.'
        out['jud_capture'] = ([a, b], [X['WJPL']])
    return out
