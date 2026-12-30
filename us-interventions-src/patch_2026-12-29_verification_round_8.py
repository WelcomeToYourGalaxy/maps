#!/usr/bin/env python3
"""Verification round, 29 December 2026: round 8, 40 explanations: from cover to planted weapons (companies, listening, airlines, budgets, police, armies, investigations).
Each item: t = title, sub = [(old, new)] text corrections, then one of
  v  = links for "Checked against outside sources" (vn = note on what was and was not confirmed)
  vs = looked for outside sources, central claim found in none (vl = links for what was confirmed)
  vo = note-only, no outside event to check
vd is the date shown. Entries without vd were checked on 28 November 2026.
Usage: python3 patch_2026-12-29_verification_round_8.py us_interventions.html
"""
import sys, json, re
p = sys.argv[1]; h = open(p, encoding='utf-8').read()
D = "29 December 2026"
W = "https://en.wikipedia.org/wiki/"
def w(name, slug): return ["Wikipedia, " + name, W + slug]
R = []
def add(t, sub=(), **k): R.append((t, sub, k))

CIA67 = ["CIA history of its analysis of the 1967 war", "https://www.cia.gov/resources/csi/static/CIA-Analysis-1967-War.pdf"]
CHILE = ["Senate Church Committee, 1975, Covert Action in Chile", "https://www.intelligence.senate.gov/sites/default/files/94chile.pdf"]
ISA = w("the army's Intelligence Support Activity", "United_States_Army_Intelligence_Support_Activity")
WH = w("Operation Winter Harvest", "Operation_Winter_Harvest")
NYRB = ["New York Review of Books on Agee's book", "https://www.nybooks.com/?p=26936"]
POPE = w("Allen Pope", "Allen_Lawrence_Pope")
AMES = w("Aldrich Ames", "Aldrich_Ames")
KER = w("the Kerry Committee report", "Kerry_Committee_report")
SULL = w("William H. Sullivan", "William_H._Sullivan")
def frus(name, path): return ["State Department, Foreign Relations series, " + name, "https://history.state.gov/historicaldocuments/" + path]
add("Cover: What CIA Officers Pretended to Be", [
 ("After 1976 the CIA said it would not use American journalists, clergy or Peace Corps volunteers as cover.", "The Peace Corps, founded in 1961, has been kept clear of the CIA from the start. In 1976 and 1977 the CIA limited its use of American journalists, but its rules let the director approve exceptions, and in 1996 the director said he would still consider one.")],
 v=[w("Non-official cover", "Non-official_cover"), ["Editor & Publisher, 1996, on journalists and the CIA", "https://www.editorandpublisher.com/stories/posing-as-journalists-p8,100172"], w("the Peace Corps", "Peace_Corps")],
 vn="The two kinds of cover and the rules on journalists and the Peace Corps were confirmed. The sentence on those rules was corrected, because the ban on journalists had exceptions and the Peace Corps rule is older than 1976. The cover used in particular places comes from the notes.")
add("History: Background Notes", vo=1)
add("Weapons: Where the Guns Came From", [
 ("In Central America it passed Soviet-made arms to the Contras through Israeli advisers in Honduras, and fitted speedboats", "In 1983 and 1984 Israel handed over hundreds of tons of weapons captured from the Palestine Liberation Organization in Lebanon, at the request of the CIA's director, and they went to the Contras. The CIA also fitted speedboats")],
 v=[w("Operation Tipped Kettle", "Operation_Tipped_Kettle")],
 vn="The passing of captured weapons from Israel to the Contras was confirmed, and the text on it was corrected with the details. The purchases in Egypt and China, the deals for Soviet tanks and missiles, and the arms trade around American allies come from the notes.")
add("Intelligence Reports: What the CIA Told the Government",
 v=[w("Cuban Missile Crisis", "Cuban_Missile_Crisis"), w("John McCone", "John_A._McCone")],
 vn="The estimate of September 1962, which judged missiles in Cuba unlikely, was confirmed. The review of 1947, the figures for the Soviet economy, the oil forecast and the other reports come from the notes.")
add("Corporate Interests: Companies and the CIA",
 v=[CHILE, w("ITT", "ITT_Inc."), w("Smedley Butler", "Smedley_Butler"), ["Multinational Monitor, 1989, on Bechtel", "https://multinationalmonitor.org/hyper/issues/1989/10/riccio.html"]],
 vn="ITT's offer of a million dollars, the 350,000 dollars that reached Allende's opponent, McCone's links to ITT and Butler's words were confirmed. Bechtel's close ties to American intelligence are described in the linked article, but its offer in Saudi Arabia comes from the notes, as do the cases in other countries.")
add("Counterinsurgency: Fighting Guerrillas in Thailand, the Philippines and Latin America", [
 ("That command later organised village vigilante groups that took part in the killing of students in Bangkok in 1976.", "That command later took over a mass village movement, the Village Scouts, which the Border Patrol Police had helped to found. The Village Scouts, other right-wing groups and the police took part in the killing of students in Bangkok in 1976.")],
 v=[w("the Border Patrol Police", "Border_Patrol_Police"), w("the Thammasat University massacre", "Thammasat_University_massacre"), w("the Hukbalahap rebellion", "Hukbalahap_Rebellion"), ["The Press, New Zealand, January 1974, on the false letter in Thailand", "https://paperspast.natlib.govt.nz/newspapers/CHP19740117.2.120"]],
 vn="The CIA's part in building the Border Patrol Police, Lansdale's part in the Philippines and the scandal over a CIA officer's false letter in 1974 were confirmed. The sentence on the killings of 1976 was corrected to name the groups. Sources date the Thai command to 1964 or 1965. The ten-year plan and the cases in Latin America come from the notes.")
add("The KGB: McGehee's File on the Other Side", [
 ("Alexander Orlov, a senior officer who helped recruit a group of Cambridge University students in the 1930s, among them Kim Philby, Donald Maclean and Guy Burgess. They rose", "Alexander Orlov, a senior officer who worked in London in the 1930s, when the Soviet service recruited a group of Cambridge University students, among them Kim Philby, Donald Maclean and Guy Burgess. Orlov claimed a leading part in this, but other accounts say the first three were recruited without him. The students rose"),
 ("such as the couple arrested in England in 1961 for running a spy ring at a naval research base,", "such as the five people arrested in England in 1961 for spying on a naval research base at Portland,")],
 v=[w("the KGB", "KGB"), w("Alexander Orlov", "Alexander_Mikhailovich_Orlov"), w("the Portland spy ring", "Portland_spy_ring"), w("Georgi Markov", "Georgi_Markov")],
 vn="The KGB's start in 1954, Orlov's flight in 1938, the Portland arrests and the poisoning of Georgi Markov in 1978 were confirmed. Two points were corrected, on Orlov's part in the Cambridge recruitment and on the number of people arrested in 1961. The tracking powder comes from the notes.")
add("The National Security Council: Where Operations Were Approved",
 v=[w("NSC 68", "NSC_68"), w("the 40 Committee and its earlier names", "40_Committee"), frus("the order of 6 April 1965", "frus1964-68v02/d242"), CHILE],
 vn="NSC 68, the committee's changing names, the order of April 1965 and the hiding of the 1970 coup plan in Chile from the committee were confirmed. The papers of 1954 and 1961 and the Afghanistan order of 1985 were not looked up again here.")
add("Bugs and Wiretaps", [
 ("went unnoticed until 1952,", "went unnoticed for about seven years, until 1951 or 1952,")],
 v=[w("Operation Gold", "Operation_Gold"), w("The Thing", "The_Thing_(listening_device)"), w("the American embassy in Moscow", "Embassy_of_the_United_States,_Moscow"), NYRB, w("ECHELON", "ECHELON")],
 vn="The Berlin tunnel and Blake's betrayal, the bug in the wooden seal, the new Moscow embassy, Agee's account of microphones and telephone taps, and Echelon were confirmed. Accounts differ on whether the seal was found out in 1951 or 1952, so the text now says so. The taps in Mexico City, the bug on President Thieu and Mike Frost's account come from the notes.")
add("The National Security Agency: Listening to the World",
 v=[w("the National Security Agency", "National_Security_Agency"), w("the Martin and Mitchell defection", "Martin_and_Mitchell_defection"), w("ECHELON", "ECHELON")],
 vn="The agency's founding in 1952, the five-country partnership, Hager's book of 1996 and the defection of Martin and Mitchell in 1960 were confirmed. The British satellite, the Chinese embassy in Canberra, Panama and the Saudi arms sale come from the notes.")
add("Technical Intelligence: Listening Posts, a Sunken Submarine and Spy Planes", [
 ("The Los Angeles Times exposed it in 1975.", "The columnist Jack Anderson, the Los Angeles Times and the New York Times exposed it in March 1975.")],
 v=[w("Project Azorian", "Project_Azorian"), w("Pine Gap", "Pine_Gap"), w("the Black Cat Squadron", "Black_Cat_Squadron")],
 vn="The raising of part of the submarine, its cover story, the work of Pine Gap and Taiwan's U-2 flights over China were confirmed. The exposure of the submarine project was corrected to name all three who broke it. The stations in Iran and their replacements come from the notes.")
add("Reconnaissance: The U-2, Satellites and Photographs of Cuba",
 v=[w("the 1960 U-2 incident", "1960_U-2_incident"), w("the CORONA satellites", "CORONA_(satellite)"), w("Cuban Missile Crisis", "Cuban_Missile_Crisis"), w("the Black Cat Squadron", "Black_Cat_Squadron")],
 vn="The shooting down of Powers and the false weather-plane story, the first satellite film returned in August 1960, the photographs of Cuba and the Taiwanese U-2 lost on 9 September 1962 were confirmed. The Israeli missile test, the flights from Thailand and the European satellite plans come from the notes.")
add("Stations: The CIA's Offices Abroad", vo=1)
add("Economic Intelligence: Spying for Trade, and the Quarrel With France",
 v=[["Christian Science Monitor, February 1995, on the French case", "https://csmonitor.com/1995/0224/24091.html"], ["South China Morning Post on the Japan car talks", "https://www.scmp.com/article/135399/us-spied-japan-car-pact"]],
 vn="The French request that five Americans leave, the claim that they sought France's position in trade talks, and the reports of eavesdropping during the Japanese car talks were confirmed. France's foreign minister called it only a recommendation. The place of the CIA's Paris chief among the five, the inquiry and the claims about other countries come from the notes.")
add("Special Forces: Green Berets and Secret Military Units",
 v=[w("the Studies and Observations Group", "Military_Assistance_Command,_Vietnam_%E2%80%93_Studies_and_Observations_Group"), ISA, WH],
 vn="The Studies and Observations Group and its start in 1964, the takeover of CIA operations, the army's secret intelligence unit formed after the Iran rescue attempt, and its work in Central America and Italy were confirmed. The torture allegation in El Salvador, the training teams and the quoted remark come from the notes.")
add("The Soviet Union: McGehee's Country File", [
 ("and vanished in Vienna in 1975.", "and vanished in Vienna in 1975. A former KGB general, Oleg Kalugin, later said he had died by accident while the KGB was kidnapping him.")],
 v=[w("Korean Air Lines Flight 007", "Korean_Air_Lines_Flight_007"), w("Nicholas Shadrin", "Nicholas_Shadrin")],
 vn="The 269 deaths, the American reconnaissance plane, the handover of the recorders in 1992 and the finding of a navigation error were confirmed. So was Shadrin's story, and what became of him was added. The other notes in this group were not checked one by one.")
add("Airlines: Air America and the CIA's Other Air Companies",
 v=[w("Air America", "Air_America_(airline)"), w("Civil Air Transport", "Civil_Air_Transport"), KER],
 vn="The purchase in 1950, the flights to Dien Bien Phu and in Indonesia, the work in Laos and the closing of Air America in 1976 were confirmed. So was the Senate report's finding that State Department money for the Contras was paid to drug traffickers. The bombers for Portugal were the subject of a trial at which the two defendants were acquitted, but its details were not read here. The companies in Arizona and Miami come from the notes.")
add("The Defense Department's Own Intelligence Services",
 v=[w("the Defense Intelligence Agency", "Defense_Intelligence_Agency"), ISA],
 vn="The Defense Intelligence Agency's start in 1961 and the army's secret unit, with its operations in Italy and Central America, were confirmed. The figure of one hundred thousand civilians investigated, the expelled attach\u00e9s and the disputes over Soviet strength come from the notes.")
add("The FBI Abroad and at Home", [
 ("The CIA's counterintelligence staff came to believe he was controlled by Moscow all along.", "The CIA's counterintelligence staff came to believe he was controlled by Moscow all along. The question was never settled, though a former KGB general, Oleg Kalugin, later said that the man, Aleksey Kulak, had been a real informant.")],
 v=[w("Aleksey Kulak", "Aleksey_Kulak"), w("the Fair Play for Cuba Committee", "Fair_Play_for_Cuba_Committee"), w("the Cerro Maravilla murders", "Cerro_Maravilla_murders"), w("Fawaz Younis", "Fawaz_Younis")],
 vn="Fedora's real name and the doubts about him, the FBI's anonymous mailings against the Cuba committee, the killings in Puerto Rico in 1978 and the arrest at sea in 1987 were confirmed. Kalugin's view was added. The police academy programme began in 1995. The investigation of groups concerned with El Salvador comes from the notes.")
add("The Communist Threat as a Reason for Action",
 v=[w("NSC 68", "NSC_68"), w("Operation WASHTUB", "Operation_WASHTUB")],
 vn="The 1950 paper, Nitze's part in it and the criticism that it overstated the Soviet threat were confirmed. So was one case of invented evidence, the Soviet arms planted in Nicaragua in 1954. The country cases have their own explanations on this map. The officials quoted come from the notes.")
add("Coordination: The CIA, the Ambassador and the Military",
 v=[CHILE, SULL, frus("the ambassador's powers in Laos", "frus1961-63v24/d301")],
 vn="It was confirmed that the ambassador in Chile was not told of the 1970 coup plan, and that President Kennedy ordered ambassadors to be put in charge, which gave the ambassador in Laos control of the war there. The station chief's refusal in Laos, the Vietnam studies and the loans of officers for the Contra war come from the notes.")
add("Deaths: CIA Officers Killed Abroad", [
 ("He was captured in Pakistan in 1997.", "He was captured in Pakistan in 1997 and executed in Virginia in 2002."),
 ("was shot in a car outside Tbilisi in Georgia.", "was shot in a car outside Tbilisi in Georgia. A young man was convicted and later released, and who was behind the killing is still disputed.")],
 v=[w("Richard Welch", "Richard_Welch"), w("the 1983 Beirut embassy bombing", "1983_United_States_embassy_bombing_in_Beirut"), w("William Buckley", "William_Francis_Buckley"), w("Freddie Woodruff", "Freddie_Woodruff"), w("Mir Aimal Kansi", "Mir_Aimal_Kansi")],
 vn="All five cases and the law of 1982 were confirmed. What later happened to Kansi and in the Woodruff case was added. The CIA's internal review of the Welch killing and the air crashes come from the notes.")
add("Intelligence Successes", [
 ("In 1967 the CIA told President Johnson that Israel would defeat its Arab neighbours within days if war came, which it did in six.", "In May 1967 the CIA told President Johnson that Israel could defeat any combination of its Arab neighbours, and that its tanks could break through Egypt's front line within several days. Israel won the war that June in six.")],
 v=[w("John McCone", "John_A._McCone"), CIA67, ["Brookings on the CIA and the 1967 war", "https://www.brookings.edu/articles/the-cias-overlooked-intelligence-victory-in-the-1967-war"], ["American intelligence services, declassified papers on the Tet offensive", "https://intel.gov/tet-declassified"], w("Missile gap", "Missile_gap")],
 vn="McCone's warning, the false missile gap and the intercepts before the Tet offensive were confirmed. The 1967 forecast was corrected to match what the CIA paper said. The survey of 1950 and the two officials' claims about North Korea and Tiananmen come from the notes.")
add("Low-Intensity Conflict: El Salvador and the Philippines in the 1980s",
 v=[w("the Salvadoran Civil War", "Salvadoran_Civil_War"), ["Congress's audit office, 1991, on military aid to El Salvador", "https://gao.gov/assets/nsiad-91-166.pdf"], ISA],
 vn="The 75,000 deaths, the finding that government forces and their allies did most of the killing, more than a billion dollars of military aid from 1980 to 1990, and secret American spying on the guerrillas from the air were confirmed. The cost per day, the limit of 55 advisers, the Israeli computer system and the Philippine campaign come from the notes.")
add("Police: Training Other Countries' Police Forces", [
 ("About 3,400 foreign police officers also studied at its academy in Washington.", "Thousands of foreign police officers also studied at its academy in Washington. One count is 7,500 officers from 77 countries."),
 ("and it was then alleged that he had taught torture methods.", "and it was then alleged that he had taught torture methods, which the American government denied.")],
 v=[w("the Office of Public Safety", "Office_of_Public_Safety"), w("Dan Mitrione", "Dan_Mitrione")],
 vn="The office's dates, its director from the CIA, its closing by Congress and the killing of Mitrione were confirmed. The number of officers trained was corrected, and the American denial about Mitrione was added. The country cases and the later programmes in Panama, El Salvador and Haiti come from the notes.")
add("Armies: Training and Arming Other Countries' Officers",
 v=[CHILE],
 vn="It was confirmed that American military aid and training went on in Chile while other aid was cut. The general claim about the region's armies and the notes on other countries were not checked one by one here. The coups named have their own explanations on this map.")
add("Consequences: What Happened Afterwards",
 v=[["National Security Archive on Nixon, Pakistan and 1971", "https://nsarchive2.gwu.edu/NSAEBB/NSAEBB79/"]],
 vn="Pakistan's part as the channel to China, and Washington's silence about the killings in what became Bangladesh, were confirmed from released documents. The other outcomes listed have their own explanations on this map. The State Department official's view comes from the notes.")
add("Funding: How the Money Was Moved",
 v=[w("the Bank of Credit and Commerce International", "Bank_of_Credit_and_Commerce_International"), CHILE],
 vn="The bank's founding by a Pakistani financier, its closing in July 1991, the CIA's accounts there and its knowledge of the bank's crimes were confirmed. Secret payments through intermediaries in Chile were confirmed too. The cash in Italy, the payments in Costa Rica and the Afghan relief groups come from the notes.")
add("Budgets: What the Operations Cost", [
 ("which by 1990 was put at about 30 billion dollars a year.", "which by 1990 was put at about 30 billion dollars a year. The first official total, published in October 1997, was 26.6 billion.")],
 v=[frus("the Angola programme", "frus1969-76v28/d183"), ["Congressional Research Service on the intelligence budget", "https://www.everycrsreport.com/reports/RS21945.html"], w("CIA activities in Cambodia", "CIA_activities_in_Cambodia")],
 vn="The Angola programme was approved at 31.7 million dollars, which fits the text. Millions of dollars a year for the Cambodian groups were confirmed, and the first official total was added. The corruption among Thai officers and the figures for Laos, El Salvador and Guatemala come from the notes.")
add("Procedures: How the CIA Works Inside", [
 ("who lost his security clearance after telling a congressman in 1995", "who lost his security clearance in 1996 after telling a congressman in 1995")],
 v=[AMES, ["Government Executive, December 1996, on Nuccio", "https://www.govexec.com/federal-news/1996/12/deutch-denies-clearance-appeal/1154/"]],
 vn="Ames's two passed lie-detector tests and the removal of Nuccio's clearance were confirmed, and the year was added. The computer index of travellers, the stalled careers and the promises to release files come from the notes.")
add("Foundations: Charities as Channels for Money",
 v=[w("the Asia Foundation", "Asia_Foundation"), w("Ramparts", "Ramparts_(magazine)")],
 vn="The CIA's creation and funding of the Asia Foundation, and the exposure of 1967, were confirmed. The New York foundation's peasant groups, the Ford and Rockefeller contacts, and the Soros and Ford grants come from the notes.")
add("How the CIA Is Organised for Operations", vo=1)
add("Air Operations: Bombing and Supply Flights",
 v=[POPE, w("Bay of Pigs Invasion", "Bay_of_Pigs_Invasion"), w("Air America", "Air_America_(airline)"), frus("the Guatemalan revolt of November 1960", "frus1958-60v05mSupp/gt_d33")],
 vn="The capture of Allen Pope in Indonesia, the disguised bombers at the Bay of Pigs and the air supply of the war in Laos were confirmed. The Guatemalan army revolt of 1960 was confirmed, but the linked State Department note does not mention CIA bombers, which come from the notes. So do the parachute drops into Russia and China.")
add("Ambassadors and the CIA",
 v=[SULL, w("John Allison", "John_Moore_Allison")],
 vn="It was confirmed that the ambassador in Laos from 1964, William Sullivan, directed the American war there, and that the ambassador in Indonesia, John Allison, was moved in 1958 after about a year. The linked account of Allison does not mention the CIA, so the reason for his removal comes from the notes, as do the cases in Ghana, Guatemala, Iran and Italy.")
add("White Papers: Official Reports Built on Doubtful Evidence", [
 ("and its main author admitted to mistakes and guesswork.", "and its main author admitted to mistakes and guesswork. The State Department stood by its conclusions, and later assessments called the paper fairly solid in spite of its errors.")],
 v=[w("the White Paper on El Salvador", "White_Paper_on_El_Salvador"), ["Christian Science Monitor, June 1981, on the dispute", "https://www.csmonitor.com/1981/0625/062554.html"]],
 vn="The paper of February 1981, the two newspapers' findings and the author's admission were confirmed. The State Department's defence and the later view were added. The papers on Vietnam and Chile come from the notes.")
add("Technical Tricks: Gadgets, Travel Lists and Secret Radios", [
 ("In Italy in 1982, American army specialists helped find a kidnapped general by spotting a flat that was using far more electricity than before.", "In Italy in 1982, American army specialists helped search for a kidnapped American general, and one lead was a flat whose electricity use had jumped on the day he was taken.")],
 v=[WH, ISA, NYRB],
 vn="The search in Italy and Agee's account of daily passenger lists supplied by local services were confirmed. The electricity story was corrected, because it was one lead among several and radio intercepts mattered too. The Panama branch office and the burst radios come from the notes.")
add("Forgery: Fake Letters, Papers and Money", [
 ("and in some cases printed fake money.", "and the notes say it sometimes printed fake money.")],
 v=[NYRB, w("forgery as covert operation", "Forgery_as_covert_operation"), ["CIA report to Congress on its activities in Chile, 2000", "https://irp.fas.org/cia/product/chile/index.html"]],
 vn="Agee's account of forged documents passed to journalists on the CIA's payroll was confirmed, and so were forgeries blamed on the KGB. The CIA itself later judged that the Chilean plot papers were probably made up by the military government. No outside source was found for the counterfeit money, so the last line now says it comes from the notes. The Mexican file comes from the notes too.")
add("Named Operations", vo=1)
add("Investigations of the CIA", [
 ("spent fourteen months examining", "spent about fifteen months examining")],
 v=[w("the Doolittle Report", "Doolittle_Report,_1954"), w("the Church Committee", "Church_Committee"), AMES],
 vn="The Doolittle report and the Church Committee were confirmed. The committee was set up on 27 January 1975 and reported in April 1976, so its length was corrected. The Guatemala reviews and the inquiry into the Beirut bombing come from the notes.")
add("Planted Weapons: Arms Caches Arranged to Be Found",
 v=[w("Operation WASHTUB", "Operation_WASHTUB"), frus("the Venezuelan arms cache, 1963", "frus1961-63v12/d169")],
 vn="The planting of Soviet arms in Nicaragua in 1954 was confirmed. So was the Venezuelan discovery of November 1963, which American officials treated in private as really Cuban. No evidence was found that the CIA planted it. The cases in Vietnam, El Salvador, Honduras and Panama come from the notes.")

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
one("By 29 December 2026, 257 of the 368 had been checked against outside sources, with links and a line on what was and was not confirmed. For 35 more,",
 "By 29 December 2026, %d of the 368 had been checked against outside sources, with links and a line on what was and was not confirmed. For %d more," % (v, vs))
one("The other 66 are not yet checked", "The other %d are not yet checked" % un)
one("Another 10 describe the notes themselves", "Another %d describe the notes themselves" % vo)
open(p, 'w', encoding='utf-8').write(h)
print('checked', v, 'sought, not found', vs, 'note-only', vo, 'unchecked', un)
