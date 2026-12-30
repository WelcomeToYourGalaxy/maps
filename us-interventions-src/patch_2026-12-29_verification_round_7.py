#!/usr/bin/env python3
"""Verification round, 29 December 2026: round 7, 40 explanations: from Cuba and the missiles to religion (failures, drugs, courts, press, books, oversight).
Each item: t = title, sub = [(old, new)] text corrections, then one of
  v  = links for "Checked against outside sources" (vn = note on what was and was not confirmed)
  vs = looked for outside sources, central claim found in none (vl = links for what was confirmed)
  vo = note-only, no outside event to check
vd is the date shown. Entries without vd were checked on 28 November 2026.
Usage: python3 patch_2026-12-29_verification_round_7.py us_interventions.html
"""
import sys, json, re
p = sys.argv[1]; h = open(p, encoding='utf-8').read()
D = "29 December 2026"
W = "https://en.wikipedia.org/wiki/"
def w(name, slug): return ["Wikipedia, " + name, W + slug]
R = []
def add(t, sub=(), **k): R.append((t, sub, k))

NED = ["The Endowment's own timeline of its grants", "https://webdoc.sub.gwdg.de/ebook/p/2005/NED/www.ned.org/about/nedTimeline.html"]
CH8 = ["Senate Church Committee, 1976, Book I, on covert action", "https://aarclibrary.org/publib/church/reports/book1/pdf/ChurchB1_8_CovertAction.pdf"]
CHILE = ["Senate Church Committee, 1975, Covert Action in Chile", "https://www.intelligence.senate.gov/sites/default/files/94chile.pdf"]
HINCHEY = ["CIA report to Congress on its activities in Chile, 2000", "https://irp.fas.org/cia/product/chile/index.html"]
HILL = ["CIA, The Agency and the Hill", "https://www.cia.gov/resources/csi/static/The-Agency-and-Hill.pdf"]
KOR = ["Senate report on friendly intelligence services in the United States, 1978", "https://www.intelligence.senate.gov/sites/default/files/publications/95friendly.pdf"]
DRUGS = w("allegations of CIA drug trafficking", "Allegations_of_CIA_drug_trafficking")
IC = w("Iran\u2013Contra affair", "Iran%E2%80%93Contra_affair")
def frus(name, path): return ["State Department, Foreign Relations series, " + name, "https://history.state.gov/historicaldocuments/" + path]
add("Cuba: Wrong About the Uprising, Late on the Missiles", [
 ("The brigade had been there since 1962 with Washington's knowledge and had been forgotten.", "Soviet ground troops had possibly been there since 1962 and been forgotten, but the CIA's director told the President that the evidence was too thin to say when the unit had arrived.")],
 v=[w("Bay of Pigs Invasion", "Bay_of_Pigs_Invasion"), w("Cuban Missile Crisis", "Cuban_Missile_Crisis"), frus("the CIA director to President Carter on the brigade, 1979", "frus1977-80v23/d69")],
 vn="The limits placed on the U-2 flights in September 1962, the number of Soviet troops and the short-range nuclear weapons were confirmed. The text on the Soviet brigade was corrected, because its history was less certain than the notes say. The shutting out of the CIA's own analysts comes from the notes.")
add("Intelligence Failures: Events the United States Did Not See Coming",
 v=[["Congressional Research Service on India's nuclear tests, 1998", "https://www.everycrsreport.com/reports/98-672.html"], ["Brookings on the failure to foresee China's entry into the Korean War", "https://www.brookings.edu/articles/catastrophe-on-the-yalu-americas-intelligence-failure-in-korea/"]],
 vn="The surprise over the invasion of South Korea in 1950 and India's tests of 1974 and 1998 was confirmed. The other cases named in the text were not checked one by one here. The judgement that every major event since 1960 was a surprise is one writer's opinion.")
add("China: Dissidents, Tiananmen and Operation Yellow Bird", [
 ("Businessmen, smugglers and Western diplomats took part, and the notes say President Bush authorised the CIA to help.", "Businessmen, smugglers and Western diplomats took part. The notes say President Bush authorised the CIA to help, and outside accounts also describe CIA help, though the American ambassador of the time played it down.")],
 v=[w("Operation Yellowbird", "Operation_Yellowbird"), NED],
 vn="The rescue of more than 400 people through Hong Kong and the part of smugglers and Western intelligence services were confirmed. President Bush's order, Deng's remark and the arrests come from the notes.")
add("Cuba: The Programme of March 1960, and Raids That Continued Into the 1990s",
 v=[frus("CIA Inspector General's survey of the Cuban operation", "frus1961-63v10-12mSupp/d273a"), ["Christian Science Monitor on the landing of December 1991", "https://csmonitor.com/1992/0123/23031.html"]],
 vn="The programme of 1960, the landing of three armed men from Miami in December 1991, the execution of their leader the next month and the tightening of the embargo were confirmed. The other two had their death sentences reduced to prison terms. The Secretary of State's appeal for mercy comes from the notes.")
add("The Soviet Bloc: Reagan's Strategy and the Years of Collapse",
 v=[["Kirkus review of Peter Schweizer, Victory", "https://kirkusreviews.com/book-reviews/peter-schweizer/victory"], ["Moscow Times on the same book", "https://www.themoscowtimes.com/archive/did-reagan-plot-the-end-of-the-cold-war"]],
 vn="The book and its claims about Poland, Afghanistan, Saudi oil and technology were confirmed. The linked review doubts its main argument and says it rests on a handful of interviews. The Lithuanian leader's remarks, the spending on exile groups and the claim about new parties come from the notes.")
add("Covert Action: The Smaller Cases",
 v=[frus("CIA programmes in Japan", "frus1964-68v29p2/d1"), w("Hughes\u2013Ryan Amendment", "Hughes%E2%80%93Ryan_Amendment")],
 vn="The law of 1974 on presidential findings was confirmed. So was the money for Japan's conservative politicians, which the State Department has admitted. The other cases listed, from Mexico to Vietnam, come from single notes and were not confirmed here.")
add("Robert Gates and the Fight Over His Nomination",
 v=[w("Robert Gates", "Robert_Gates")],
 vn="Both nominations, the withdrawal in 1987, the testimony of former CIA analysts in 1991 and his confirmation that November were confirmed. The report of 1985 on the shooting of the Pope as an example of slanting comes from the notes.")
add("Personnel: Who Served Where", vo=1)
add("Mexico: The Secret Police, the Traffickers and the Murder of a Drug Agent", [
 ("The CIA denied it. In 1990", "The CIA denied it. Some former American officers and journalists have since claimed that the CIA was involved in the murder itself, which it also denies and which no court has found. In 1990"),
 ("A judge later acquitted him for lack of evidence.", "A judge later acquitted him for lack of evidence. One of the traffickers, Rafael Caro Quintero, was sent to the United States in 2025, and at the end of 2026 he had not been tried.")],
 v=[w("Kiki Camarena", "Kiki_Camarena"), w("the Federal Security Directorate", "Direcci%C3%B3n_Federal_de_Seguridad"), w("Humberto \u00c1lvarez Macha\u00edn", "Humberto_%C3%81lvarez_Macha%C3%ADn")],
 vn="The secret police's ties to the CIA and to the traffickers, the murder, the kidnapping of the doctor and his acquittal were confirmed. Later claims and the case against Caro Quintero were added. The radio installer's account of Contra training comes from the notes.")
add("The Andes: A Drug War Fought With Soldiers", [
 ("was later found to have shipped cocaine to the United States itself.", "was later found to have shipped about a ton of cocaine to the United States in 1990. American officials called it a serious mistake and not a conspiracy, and one CIA officer resigned.")],
 v=[["Deseret News, 1993, on the Venezuelan shipment", "https://www.deseret.com/1993/11/20/19077451/cia-brought-ton-of-coke-into-the-u-s/"], ["United States Air Force museum on the attack of April 1992", "https://www.nationalmuseum.af.mil/Visit/Museum-Exhibits/Fact-Sheets/Display/Article/197520/casualty-of-the-war-on-drugs/"]],
 vn="The attack by Peruvian fighters that killed a crewman in April 1992 and the Venezuelan shipment were confirmed. The size of the shipment and the official explanation were added. The crash of 1994, the pause in radar flights and the claim about the Magdalena valley come from the notes.")
add("South-east Asia: Opium, Allies and the CIA's Airlines", [
 ("and it was carried on aircraft of the agency's airline.", "and by McCoy's account it was carried on aircraft of the agency's airline. Some aviation historians dispute that the airline knowingly carried it."),
 ("and the agency looked away and sometimes carried the cargo.", "and by McCoy's account the agency looked away and sometimes carried the cargo.")],
 v=[w("The Politics of Heroin in Southeast Asia", "The_Politics_of_Heroin_in_Southeast_Asia"), w("Phao Siyanon", "Phao_Siyanon"), DRUGS],
 vn="McCoy's book and its claims, the Thai police chief's trafficking with CIA equipment, and the link between Nationalist Chinese troops and opium were confirmed. The dispute over the airline was added. The attempt to stop the book comes from the notes.")
add("Afghanistan and Pakistan: Heroin and the War Against the Soviets",
 v=[["Alfred McCoy, summary of his article on the CIA and heroin", "https://ojp.gov/ncjrs/virtual-library/abstracts/cia-connection"], DRUGS],
 vn="McCoy's finding that the region became a major supplier of heroin to the world during the secret war was confirmed. The loaded trucks, the half share of the American market and the seventeen drug agents come from the notes.")
add("Drugs: The Smaller Cases",
 v=[DRUGS],
 vn="The general pattern, in which secret alliances with armed groups also protected traffickers, is described in the linked account together with the denials. The scattered cases in this group, including Lebanon and the Cuban documentary, come from single notes and were not confirmed here.")
add("Vietnam: McGehee's Own File",
 v=[w("Civil Operations and Revolutionary Development Support", "Civil_Operations_and_Revolutionary_Development_Support"), w("Operation Ivory Coast, the Son Tay raid", "Operation_Ivory_Coast"), w("the Vietnam War POW/MIA issue", "Vietnam_War_POW/MIA_issue")],
 vn="The strategic hamlets, the joint agency known as CORDS, the raid on the empty prison camp in 1970 and the Senate committee's finding on missing prisoners were confirmed. The count of 12,722 hamlets and the size of the CIA station come from the notes.")
add("Iran: The Captured Embassy Files and the Lost Agents",
 v=[["Internet Archive, the published embassy documents", "https://archive.org/details/DocumentsFromTheUSEspionageDen"], ["Christian Science Monitor, 1981, on the damage", "https://www.csmonitor.com/1981/1222/122223.html"]],
 vn="The capture and publication of the files in dozens of volumes, the rebuilding of shredded papers, and the exposure of sources in Iran were confirmed. The executions, the study of Israel's services, and the network broken up in 1989 come from the notes.")
add("Flaps: Exposures, Expulsions and Embarrassments",
 v=[["Christian Science Monitor on the French expulsions of 1995", "https://csmonitor.com/1995/0310/10181.html"], w("Sharon Scranage", "Sharon_Scranage")],
 vn="Two of the cases were confirmed: France's request in 1995 that five Americans leave, and the affair in Ghana in 1985 that exposed the CIA's local agents. The others, including those in India, Singapore and Libya, come from single notes and were not confirmed here.")
add("Agents: The People the CIA Recruits", [
 ("a CIA officer held in China from 1951,", "two CIA officers held in China after their aircraft was shot down in 1952, one of them until 1973,")],
 v=[w("John T. Downey", "John_T._Downey"), ["Christian Science Monitor, 1997, on the CIA's informants", "https://csmonitor.com/1997/0501/050197.opin.opin.2.html"]],
 vn="The two officers held in China were confirmed and the date was corrected to 1952. A newspaper of 1997 says the number of agents was cut substantially after a review, but gives no figure. The other cases, such as the Berlin advertisements and the defectors, come from the notes.")
add("The Soviet Threat: Estimates Shaped by What Leaders Wanted",
 v=[w("Missile gap", "Missile_gap"), w("Team B", "Team_B"), w("Robert Gates", "Robert_Gates"), ["CIA, Watching the Bear, chapter on the Soviet economy", "https://www.cia.gov/resources/csi/static/Watching-the-Bear-2-Chap2-TheEconomy.pdf"]],
 vn="The missile gap that did not exist, Team B's work and the leak of its findings, and the later complaints about slanted reports under Casey were confirmed. The pressure over the Soviet missile in 1969 and Casey's liking for the book on terrorism come from the notes.")
add("Intelligence and Policy: When the Answer Came First", [
 ("A panel appointed by the White House concluded it probably was not.", "A panel appointed by the White House concluded it probably was not. Many researchers today believe it was an Israeli test.")],
 v=[w("David MacMichael", "David_MacMichael"), ["Tom Griffin on John Horton", "https://intelligencehistory.substack.com/p/john-r-horton"], w("Vela incident", "Vela_incident")],
 vn="MacMichael's and Horton's reasons for leaving, and the flash of September 1979 with the panel's finding, were confirmed. The present view of the flash was added. The overruled analysts on Iran come from the notes.")
add("The \"October Surprise\": Did Reagan's Campaign Delay the Hostages' Release?", [
 ("and the argument has continued.", "and the argument has continued. In 2023 a former lieutenant governor of Texas, Ben Barnes, said that in the summer of 1980 he had travelled with a former Texas governor, John Connally, who asked Arab leaders to pass word to Iran that it would get a better deal from Reagan. His account has not been proved.")],
 v=[w("1980 October Surprise theory", "1980_October_Surprise_theory"), ["Axios on Ben Barnes's account, 2023", "https://www.axios.com/2023/03/19/report-former-texas-governor-sabotaged-carter-in-iran-hostage-crisis"], w("Inslaw", "Inslaw"), w("Danny Casolaro", "Danny_Casolaro")],
 vn="Who made the allegation, the two inquiries by Congress and their finding of no credible evidence, the Inslaw dispute and Casolaro's death were confirmed. Barnes's account of 2023 was added. The allegation itself remains unproved.")
add("Opening Americans' Mail",
 v=[w("HTLINGUAL", "HTLINGUAL")],
 vn="The years 1952 to 1973, the 215,000 opened letters and the well-known people whose mail was read were confirmed. In all, about 28 million items were looked at. The refusal by the head of the postal service comes from the notes.")
add("Domestic Operations: The CIA Inside the United States",
 v=[w("Operation CHAOS", "Operation_CHAOS"), KOR, w("SAVAK", "SAVAK")],
 vn="Operation Chaos and its dates, the watch kept by Iran's secret police on students, and South Korea's influence campaign were confirmed. The figure of 7,200 files and the lobbying groups come from the notes. The Arkansas claims were never proved, as the text says.")
add("Magazines, Newspapers and Books Paid For in Secret",
 v=[w("Congress for Cultural Freedom", "Congress_for_Cultural_Freedom"), CH8],
 vn="The Congress for Cultural Freedom, its magazine Encounter, the exposure of its funding and the Senate's figure of well over a thousand books were confirmed. The newspaper in Rome and the radio programme in Colombia come from the notes.")
add("Think Tanks and Business Institutes",
 v=[CHILE],
 vn="The Senate confirmed that the CIA paid over 75 per cent of the budget of an opposition research organisation in Chile in 1973, and that its staff drafted many of the opposition's bills. The report does not name the institute. The name and the comparison with Brazil come from the notes.")
add("Iraq: From Helping Saddam Hussein to Containing Him",
 v=[w("Banca Nazionale del Lavoro", "Banca_Nazionale_del_Lavoro"), ["Congressman Gonzalez on the bank affair, 1993", "https://irp.fas.org/congress/1993_cr/h930121-bnl.htm"]],
 vn="The unauthorised loans of more than four billion dollars, the diversion of money to weapons and the CIA's reports on the bank were confirmed. Gonzalez called the special investigator's finding of no crime a whitewash. The satellite intelligence and the directive of 1989 come from the notes.")
add("Policy: The Thinking Behind the Operations",
 v=[w("George F. Kennan", "George_F._Kennan"), frus("Kennan's planning paper of February 1948", "frus1948v01p2/d4")],
 vn="The telegram of February 1946 and the paper of 1948 were confirmed. The paper says the United States had \"about 50% of the world's wealth but only 6.3% of its population\". The newspaper reports from the 1980s and 1990s were not checked one by one.")
add("Iran-Contra in Court",
 v=[["Brown University on the Iran-Contra prosecutions", "https://webhelper.brown.edu/cheit/Understanding_the_Iran_Contra_Affair/prosecutions.php"], IC, w("Joseph F. Fernandez", "Joseph_F._Fernandez")],
 vn="The overturned convictions of North and Poindexter, the dropping of the Fernandez case in 1989, the verdicts on Fiers and George, and the six pardons of 24 December 1992 were confirmed. The La Penca lawsuit and Costa Rica's request come from the notes.")
add("Law: The CIA in the Courts", [
 ("In 1977 he pleaded no contest to a minor charge of failing to testify fully,", "In 1977 he pleaded no contest to two minor charges of failing to testify fully,")],
 v=[w("Richard Helms", "Richard_Helms"), w("Graymail", "Graymail"), CHILE],
 vn="Helms's testimony, plea, fine and suspended sentence were confirmed, and the number of charges was corrected to two. The ITT case and the Italian inquiries come from the notes.")
add("Libya: Hit Teams, Planted Stories, a Former CIA Man and Lockerbie", [
 ("One was convicted in 2001 and the other acquitted.", "One was convicted in 2001 and the other acquitted. A third Libyan, accused of building the bomb, is awaiting trial in an American court, which is set to begin in January 2027.")],
 v=[w("1986 West Berlin discotheque bombing", "1986_West_Berlin_discotheque_bombing"), w("Edwin P. Wilson", "Edwin_P._Wilson"), w("Pan Am Flight 103", "Pan_Am_Flight_103"), ["Nacionale on the date of the Lockerbie trial", "https://www.nacionale.com/en/articles/has-lockerbie-bombing-trial-started-masud-trial-date-january-2027-pan-am-103"]],
 vn="The Berlin bombing and the German verdict, Wilson's sales and the false statement that undid his conviction, and the Lockerbie verdicts were confirmed. The coming trial was added. A former official told Newsweek the reports of the 1981 assassination teams described only a suspected plot. The plan of August 1986 to plant stories comes from the notes.")
add("Deception: Forgeries, Staged Incidents and False Stories", [
 ("It was a fabrication, and a Senate inquiry found that writers paid by the CIA had helped prepare the book that presented it.", "The CIA itself judged that it was probably invented by the new government. The agency later told Congress that Chileans who had worked with it helped prepare the book that presented the plot, though not on its orders."),
 ("that a missile defence test had succeeded when, by later reports, it had been rigged,", "that a missile defence test had succeeded when, by later reports, it had been rigged (Congress's auditors found that steps had been taken to make it easier, but that a plan to deceive Moscow had not changed the result),")],
 v=[HINCHEY, w("Bay of Pigs Invasion", "Bay_of_Pigs_Invasion"), w("Yellow rain", "Yellow_rain"), ["Congress's auditors on the missile test of 1984", "https://www.gao.gov/products/NSIAD-94-219"]],
 vn="The false defector of April 1961 and the ambassador who was misled, and the doubts about yellow rain, were confirmed. Independent scientists found the yellow samples to be bee droppings. Two points were corrected, on the Chilean plan and on the missile test. Agee's forgeries, the Mexican stories and the Contra incident come from the notes.")
add("Terrorism: Attacks on Americans, and Attacks by America's Allies",
 v=[w("1993 World Trade Center bombing", "1993_World_Trade_Center_bombing"), w("Omar Abdel-Rahman", "Omar_Abdel-Rahman"), w("Cubana de Aviaci\u00f3n Flight 455", "Cubana_de_Aviaci%C3%B3n_Flight_455")],
 vn="The New York bombing, Abdel Rahman's conviction and the reports that the CIA was behind his visas, and the bombing of the Cuban airliner that killed 73 were confirmed. The CIA study ranking the exile groups comes from the notes. The other attacks named are well known but were not checked again here.")
add("The Press: Reporters, News Services and Radio Stations",
 v=[["Consortium News on Bernstein and the Church Committee", "https://consortiumnews.com/2023/07/25/the-us-press-spooks-the-church-committee/"], CHILE, ["Powerbase on Robert Moss and Forum World Features", "https://powerbase.info/index.php/Robert_Moss"]],
 vn="Bernstein's figure of more than 400 journalists, Alsop's cooperation, the money for El Mercurio and the foreign reporters used in Chile were confirmed. The CIA disputed Bernstein's number. Alsop's trip of 1953 and the Brazilian articles come from the notes.")
add("Propaganda: White, Grey and Black",
 v=[w("Radio Swan", "Radio_Swan"), w("Radio y Televisi\u00f3n Mart\u00ed", "Radio_y_Televisi%C3%B3n_Mart%C3%AD"), CHILE],
 vn="Radio Swan and its CIA ownership, the open broadcasts to Cuba, and the scare campaign of 1964 in Chile with its images of firing squads were confirmed. The forged leaflets in Vietnam and the jailed student come from the notes.")
add("Books: Written With the CIA's Help, and Books About It",
 v=[CH8, w("Penkovsky Papers", "Penkovsky_Papers"), ["Powerbase on Robert Moss", "https://powerbase.info/index.php/Robert_Moss"]],
 vn="The Senate's figure for books, the CIA's making of the Penkovsky book, and the Chilean embassy's order of 10,000 copies of Moss's book were confirmed. The help given to John Barron and the doubts about Shevchenko's book come from the notes.")
add("Iran-Contra: Missiles for Iran, Money for the Contras",
 v=[IC, w("Corporate Air Services HPF821, the plane shot down in 1986", "Corporate_Air_Services_HPF821")],
 vn="Congress's ban of 1984, the missile sales, the shipment of November 1985 and the dispute over its signed approval, the three released hostages, and Hasenfus's capture were confirmed. The offer of extra aid to Honduras comes from the notes.")
add("Political Action: Money, Training and Advice for Parties and Movements",
 v=[NED, w("National Endowment for Democracy", "National_Endowment_for_Democracy")],
 vn="The Endowment, the two party institutes and their open grants in Eastern Europe were confirmed. The claim that the CIA paid opponents of North Korea's government in the 1990s rests on one note and was not confirmed.")
add("Book Reviews: McGehee's Reading List", vo=1)
add("Intelligence Operations: How Secrets Were Collected",
 v=[w("Oleg Penkovsky", "Oleg_Penkovsky"), w("Munir Redfa", "Munir_Redfa")],
 vn="Penkovsky's spying and execution were confirmed, and so was the American study of a Soviet fighter flown to Israel in 1966. The samples from Khrushchev's visit, the centre near Miami and the Chinese name files come from single notes and were not confirmed here.")
add("Oversight: Congress and the CIA",
 v=[HILL, w("Hughes\u2013Ryan Amendment", "Hughes%E2%80%93Ryan_Amendment"), IC],
 vn="The senator's remark of 1956, Harrington's disclosure about Chile, the law of 1974 and the dispute over the Iran-Contra approval were confirmed. The Angola vote and the mining of the harbours have their own explanations on this map. The hearings of the 1990s come from the notes.")
add("Religion: Churches, Missionaries and the CIA", [
 ("Close to a million people went, some prompted by rumours", "Between 600,000 and a million people went, some prompted by rumours"),
 ("a Belgian Jesuit, Roger Vekemans, received millions of dollars from the CIA and other American sources in the 1960s for organising work", "a Belgian Jesuit, Roger Vekemans, is reported to have received millions of dollars from the CIA and other American sources in the 1960s for organising work")],
 v=[w("Operation Passage to Freedom", "Operation_Passage_to_Freedom"), ["Commonweal on Vekemans", "https://commonwealmagazine.org/node/36345"], ["Christianity Today on the Bible translators' denial", "https://www.christianitytoday.com/1995/09/wycliffe-denies-cia-connection/"]],
 vn="The leaflets saying the Virgin Mary had left the north, the CIA groups that paid for Vekemans's programmes, and the translators' denial were confirmed. Historians differ on how much the leaflets mattered. The number who moved south was corrected. Agee's account of Ecuador and the help to Contra supplies come from the notes.")

assert len(R) == 40 and len({r[0] for r in R}) == 40
i = h.index('{', h.index('window.NWD')); N, _ = json.JSONDecoder().raw_decode(h, i)
enc = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
by = {o['t']: o for o in N['nx']}
for t, sub, k in R:
    o = by[t]
    if any(x in o for x in ('v', 'vo', 'vs')): raise SystemExit('already labelled: ' + t)
    a = enc(o)
    if h.count(a) != 1: raise SystemExit('entry not found once: ' + t)
    o = json.loads(a)
    for x, y in sub:
        n = [q for q, s in enumerate(o['ps']) if x in s]
        if len(n) != 1 or o['ps'][n[0]].count(x) != 1: raise SystemExit('text %s: %s' % (t, x[:60]))
        o['ps'][n[0]] = o['ps'][n[0]].replace(x, y)
    o.update(k)
    if 'v' in k or 'vs' in k: o['vd'] = D
    h = h.replace(a, enc(o)); by[t] = o

def one(a, b):
    global h
    if h.count(a) != 1: raise SystemExit('anchor %d: %s' % (h.count(a), a[:70]))
    h = h.replace(a, b)
nx = list(by.values()); c = lambda f: sum(f in o for o in nx)
v, vs, vo = c('v'), c('vs'), c('vo'); un = len(nx) - v - vs - vo
one("By 29 December 2026, 219 of the 368 had been checked against outside sources, with links and a line on what was and was not confirmed. For 35 more,",
 "By 29 December 2026, %d of the 368 had been checked against outside sources, with links and a line on what was and was not confirmed. For %d more," % (v, vs))
one("The other 106 are not yet checked", "The other %d are not yet checked" % un)
one("Another 8 describe the notes themselves", "Another %d describe the notes themselves" % vo)
open(p, 'w', encoding='utf-8').write(h)
print('checked', v, 'sought, not found', vs, 'note-only', vo, 'unchecked', un)
