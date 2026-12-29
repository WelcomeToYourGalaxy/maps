#!/usr/bin/env python3
"""Verification round, 29 December 2026: round 4, 40 explanations: the rest of Death squads from Haiti, Paramilitary, and Elections up to India.
Each item: t = title, sub = [(old, new)] text corrections, then one of
  v  = links for "Checked against outside sources" (vn = note on what was and was not confirmed)
  vs = looked for outside sources, central claim found in none (vl = links for what was confirmed)
  vo = note-only, no outside event to check
vd is the date shown. Entries without vd were checked on 28 November 2026.
Usage: python3 patch_2026-12-29_verification_round_4.py us_interventions.html
"""
import sys, json, re
p = sys.argv[1]; h = open(p, encoding='utf-8').read()
D = "29 December 2026"
W = "https://en.wikipedia.org/wiki/"
def w(name, slug): return ["Wikipedia, " + name, W + slug]
R = []
def add(t, sub=(), **k): R.append((t, sub, k))

CH8 = ["Senate Church Committee, 1976, Book I, on covert action", "https://aarclibrary.org/publib/church/reports/book1/pdf/ChurchB1_8_CovertAction.pdf"]
add("Haiti: A CIA Officer and the Tonton Macoute",
 vs="No outside source was found for a CIA officer working with the Tonton Macoute from 1973 to 1975. Duvalier's rule, the militia's record and the return of American aid in 1971 were confirmed.",
 vl=[w("Jean-Claude Duvalier", "Jean-Claude_Duvalier"), w("Tonton Macoute", "Tonton_Macoute")])
add("Israel: Yitzhak Shamir's Years in the Mossad", [
 ("It has been linked to the letter bombs sent in 1962 and 1963 to German scientists who were building rockets for Egypt.", "He directed Operation Damocles, the letter bombs, threats and kidnappings aimed in 1962 and 1963 at German scientists who were building rockets for Egypt. Much of the work on the ground was done by another Israeli service, the Shin Bet.")],
 v=[w("Yitzhak Shamir", "Yitzhak_Shamir"), w("Operation Damocles", "Operation_Damocles")],
 vn="His years in the Mossad, his unit and his part in the campaign against the scientists were confirmed. The recruiting of former Stern Gang members and the hunt for Nazis come from the note.")
add("Israel: Weapons and Computers for Guatemala", [
 ("In 1977 the United States reduced military aid to Guatemala over its army's killings of civilians. Israel filled the gap. It sold Guatemala", "In 1977 the United States suspended military aid to Guatemala over its army's human rights record. Israel, which had begun selling arms there in 1974, became the main supplier. It sold Guatemala"),
 ("The note records that the lists of people to be killed by Guatemala's death squads were computerised with Israeli help.", "The centre, set up around 1980, was believed to hold the names of most of the population. The note says that the lists of people to be killed by death squads were computerised with Israeli help. Israel denied sending advisers.")],
 v=[["MERIP, 1986, Israel and Guatemala", "https://merip.org/1986/05/israel-and-guatemala/"], ["The Progressive, 2024, on Israel's role in Guatemala", "https://progressive.org/latest/genocide-trial-in-guatemala-brings-memories-of-israels-role-in-the-killings-mcconahay-20240507/"]],
 vn="The arms sales, the end of American aid, the reports of advisers and the computer centre were confirmed. Neither source says the computers held lists of people to be killed. That comes from the note.")
add("Israel: Undercover Units in the Occupied Territories", [
 ("One unit killed one of its own soldiers by mistake.", "One Israeli soldier died in July 1992 when one disguised unit fired on another."),
 ("The army dismissed a commander of Samson", "The notes say the army dismissed a commander of Samson"),
 ("in three years.", "in three years. In July 1992 a military court convicted one Samson commander of negligence over a killing in 1989 and gave him a suspended sentence of one month. In 1993 a human rights group counted more than 120 killings by such units since 1988.")],
 v=[["Human Rights Watch, 1993, A License to Kill", "https://www.hrw.org/zh-hans/node/257317"], ["MERIP, September 1992, on the undercover units", "https://merip.org/1992/09/yitzhak-rabin-and-israels-death-squads"], ["Time, on the unit called Cherry", "https://time.com/archive/6713695/israel-code-name-cherry"]],
 vn="The two units, their disguise, the number of killings, the soldier's death and the 1992 court case were confirmed. The dismissal over orders to shoot comes from the notes.")
add("South Africa: Operation Marion and the Inkatha Hit Squads", [
 ("and sent them home. One note", "and sent them home. In January 1987 thirteen people died in the KwaMakhutha massacre, which has been traced to these men. One note")],
 v=[["Paper on the Caprivi trainees given to the Truth Commission", "https://sabctrc.saha.org.za/originals/submit/caprivi.htm"], w("Operation Marion", "Operation_Marion")],
 vn="The 200 men, the secret camp, the approval sought at the top in February 1986, the massacre and the 20,000 dead were confirmed. Nothing was found on Israeli trainers.")
add("South Africa: What the Police Killers Told the Truth Commission", [
 ("Five policemen applied for amnesty for the death of the activist Steve Biko, who was beaten in custody in 1977.", "Five policemen applied for amnesty for the death of the activist Steve Biko, who was beaten in custody in 1977. The Commission refused them. Coetzee was given amnesty in 1997. De Kock was sentenced in 1996 to two life terms and 212 years, and was paroled in 2015.")],
 v=[["Truth Commission report on Khotso House and the chain of command", "https://sabctrc.saha.org.za/reports/volume6/section3/chapter1/subsection29.htm"], w("Eugene de Kock", "Eugene_de_Kock"), w("Dirk Coetzee", "Dirk_Coetzee"), w("Steve Biko", "Steve_Biko"), w("P. W. Botha", "P._W._Botha")],
 vn="The Khotso House bombing and Botha's alleged order, the amnesty cases, De Kock's sentence and Botha's refusal to cooperate were confirmed.")
add("South Korea: Kwangju, May 1980", [
 ("The official count of the dead is about 200. Other estimates are much higher.", "The government's count was 165 dead. Other estimates run from 600 to 2,300."),
 ("which show that Washington knew on 9 May that Chun intended to use Special Forces brigades against protesters and decided not to object.", "which show that by 8 May American officials knew Special Forces brigades were being moved and readied for student protests, one of them probably for Kwangju. The next day Washington agreed that it should not oppose plans to use troops to keep order."),
 ("The United States then approved the release", "On 22 May a White House meeting agreed to the release")],
 v=[["Tim Shorrock, the declassified cables on Kwangju", "https://timshorrock.com/documents/korea-the-cherokee-files-part-one/"], w("Gwangju Uprising", "Gwangju_Uprising")],
 vn="The troop movements, the cables, the fear of another Iran and the decision of 22 May were confirmed. The American government has denied knowing beforehand that Special Forces would be sent to Kwangju.")
add("The Philippines: Gangs and Killings Under Marcos", [
 ("most of them his opponents.", "most of them his opponents. Later counts are higher. Historians now give 3,257 known killings by his forces.")],
 v=[w("Human rights abuses of the Marcos dictatorship", "Human_rights_abuses_of_the_Marcos_dictatorship")],
 vn="The killings under Marcos were confirmed, with a higher total than the note gives. No outside source was opened on the Monkees, so that part comes from the note.")
add("The Philippines: Vigilante Groups Under Aquino, 1987", [
 ("In 1987 armed civilian groups appeared across the country, beginning with one called Alsa Masa in the city of Davao.", "In 1987 armed civilian groups spread across the country. The model was Alsa Masa in the city of Davao, first formed in 1984 and revived in April 1986 with police support.")],
 v=[w("Alsa Masa", "Alsa_Masa"), ["American military thesis on the vigilantes, 1988", "https://apps.dtic.mil/sti/pdfs/ADA199631.pdf"]],
 vn="Alsa Masa, its police backing and the government's encouragement of such groups were confirmed. An American defence official praised their results in 1987. The order on the CIA, the four million dollars and Clark's inquiry come from the notes.")
add("Puerto Rico: The Killings at Cerro Maravilla, 1978",
 v=[w("Cerro Maravilla murders", "Cerro_Maravilla_murders")],
 vn="The ambush, a detective's evidence that the two men were kneeling, the two federal inquiries that found nothing wrong, the ten perjury convictions and the later murder convictions were confirmed.")
add("Puerto Rico: The Files on Independence Supporters", [
 ("Their existence was confirmed in 1987, and Puerto Rico's Supreme Court ordered the files handed to the people named in them. They covered about 75,000 people and many organisations.", "Their existence was confirmed in 1987, and Puerto Rico's Supreme Court ruled them unlawful in 1988. In 1992 it ordered them handed over without hiding the names of informers. They covered at least 135,000 people and many organisations."),
 ("secret files on tens of thousands of people", "secret files on more than 100,000 people")],
 v=[["Center for Constitutional Rights on the files", "https://ccrjustice.org/home/what-we-do/our-cases/puerto-rican-subversives-list"], ["Aperture on Puerto Rico's police files", "https://aperture.org/editorial/what-christopher-gregory-rivera-discovered-in-puerto-ricos-state-secrets/"], w("the FBI's COINTELPRO campaign", "COINTELPRO")],
 vn="The files, their number and the court rulings were confirmed, and so was a separate FBI campaign against independence groups. The claim about FBI-trained death squads was not found elsewhere.")
add("Admiral Inman's Complaint",
 v=[["New York Review of Books, 1987, on Casey's CIA", "https://www.nybooks.com/articles/1987/11/19/caseys-case/"], w("Bobby Ray Inman", "Bobby_Ray_Inman")],
 vn="His posts, his resignation in June 1982 and his objection to the secret war in Nicaragua were confirmed. The complaint about hiring murderers was found only in the note.")
add("Protests Inside the CIA Over an Officer's Work With Death Squads",
 vs="One search was made. It found no outside source for the protests or for the claim about Sanchez, so this rests on the note alone.")
add("Turkey: The Susurluk Car Crash, 1996", [
 ("who was carrying police identity papers and a diplomatic passport;", "who was carrying a false passport and a gun licence signed by the interior minister;"),
 ("A minister resigned.", "The interior minister, Mehmet Ağar, resigned within days.")],
 v=[w("the Susurluk scandal", "Susurluk_scandal")],
 vn="The crash, the dead, the papers signed by the minister and his resignation on 8 November were confirmed.")
add("Gladio: The Secret Armies Left Behind in Western Europe", [
 ("Belgium and Italy held parliamentary inquiries, and the European Parliament called for a full investigation, which was never carried out.", "The bomber, Vincenzo Vinciguerra, confessed and is serving a life sentence. Italy, Belgium and Switzerland held parliamentary inquiries, and the European Parliament condemned the networks. The American government has denied that they had any part in terrorism, and historians still argue about it."),
 ("and some of their members were tied to bombings at home.", "and in Italy a judge linked their weapons to a bombing at home.")],
 v=[w("Operation Gladio", "Operation_Gladio"), w("Vincenzo Vinciguerra", "Vincenzo_Vinciguerra")],
 vn="The networks, Andreotti's statement of 24 October 1990, the inquiries and the case of the 1972 bombing were confirmed. The remarks of the Belgian officer and the former CIA man come from the notes.")
add("What a Paramilitary Operation Is and What It Needs",
 v=[w("Camp Peary", "Camp_Peary"), w("the Skyhook", "Fulton_surface-to-air_recovery_system"), w("Civil Air Transport", "Civil_Air_Transport")],
 vn="The training centre at Camp Peary, the Skyhook and the CIA's ownership of an airline were confirmed. The definition and the rest of the list come from the notes.")
add("How the CIA's Secret Wars Grew and Were Handed Over, 1948 to 1972", [
 ("saying that any secret operation large enough to need military skills should be run by the Defense Department.", "saying that the CIA could run a secret operation only if it was within the agency's normal means, and that larger ones belonged to the Defense Department.")],
 v=[CH8, ["National Security Action Memorandum 57, 28 June 1961", "https://history.state.gov/historicaldocuments/frus1961-63v08/d34"], w("Civil Air Transport", "Civil_Air_Transport")],
 vn="The 1948 directive, the growth through the 1960s to a peak around 1970, the 1961 order, the move of the Laos money to the Defense Department in 1971 and the fall in spending in 1972 were confirmed.")
add("Verdicts on the Secret Wars", [
 ("It considered recommending a total ban", "The one apparent success it noted was Laos, where the aim of keeping a central government in place was met. It considered recommending a total ban")],
 v=[CH8],
 vn="The five cases, the finding that the evidence pointed to failure, the lack of secrecy and the ban that was considered were confirmed. The words of Aaron and Gates come from the notes.")
add("The 1980s: Casey Rebuilds the Paramilitary Arm", [
 ("was on the way to becoming an arm of the CIA until an inquiry into missing money broke it up in 1983.", "was on the way to becoming an arm of the CIA, by the note's account. In 1983 two officers complained about missing money, and the inquiries that followed led to a court martial in 1986 and a seven-year sentence.")],
 v=[["Justice Department Inspector General, history of Contra funding", "https://oig.justice.gov/special/9712/appa.htm"], ["Time, 1987, on the Army's secret units", "https://content.time.com/time/subscriber/article/0,33009,965350-5,00.html"], w("William J. Casey", "William_J._Casey")],
 vn="The directive of 17 November 1981, the ban by Congress, North's part in keeping supplies going and the Army money scandal were confirmed. The 3,000 posts, the ten countries and the operations against Libya come from the notes.")
add("Xinjiang: Uighur Unrest and China's Suspicion of the CIA, 1990s", [
 ("turned into riots that were put down with many deaths.", "turned into riots that were put down with many deaths. Officials said nine or ten had died. Unofficial counts run from 70 to 200.")],
 v=[["Amnesty International, 1997, on Xinjiang", "https://www.amnesty.org/en/wp-content/uploads/2021/06/asa170181997en.pdf"], w("the Ghulja incident", "Ghulja_incident")],
 vn="The Yining riots, the bus bombs that killed nine people, the arrests and the executions were confirmed. The suspicion about the CIA, the Beijing bomb and Harry Wu's claim come from the notes.")
add("Tibet After the CIA Programme",
 v=[w("the CIA's Tibetan program", "CIA_Tibetan_program")],
 vn="The training in Colorado, the force on the Nepal border, the payments to the Dalai Lama until 1974 and the end of support as Nixon turned to China were confirmed. The two later articles come from the notes.")
add("Zaire: Kabila's March on Kinshasa, 1996 to 1997", [
 ("Rwanda's leader later confirmed that his army planned and led the campaign.", "In July 1997 Paul Kagame of Rwanda confirmed that his government had planned and directed the campaign. He said that he had warned the United States beforehand, and praised it for letting the campaign go ahead. He said he knew of no American military support for it.")],
 v=[["Seattle Times, 9 July 1997, on Rwanda's admission", "https://archive.seattletimes.com/archive/19970709/2548650/rwanda-admits-role-in-ousting-congo-leader"], w("the First Congo War", "First_Congo_War")],
 vn="Rwanda's and Uganda's part, Kagame's statement and American tolerance of the campaign were confirmed. Estimates of missing refugees run above 200,000.")
add("Costa Rica: Armed Right-Wing Groups and a Border Clash",
 v=[w("the Free Costa Rica Movement", "Free_Costa_Rica_Movement"), ["Tico Times on the CIA and the Contras in Costa Rica", "https://ticotimes.net/2006/05/19/the-struggle-for-peace-the-biggest-story"]],
 vn="Armed groups of the right with links to the Contras and money ties to the American embassy were confirmed, and so were Pastora's camps. That a CIA agent headed one group, and that the CIA provoked the clash at Peñas Blancas, was found only in the notes.")
add("Cuba: The Hotel Bombings of 1997", [
 ("The United States did not prosecute him for the bombings.", "The United States did not prosecute him for the bombings. It tried him in Texas for lying to immigration officials, partly about the bombings, and he was acquitted in 2011. He died in 2018.")],
 v=[w("1997 Cuba hotel bombings", "1997_Cuba_hotel_bombings"), w("Luis Posada Carriles", "Luis_Posada_Carriles")],
 vn="The bombs, the death of Fabio di Celmo, the Salvadoran's confession, Posada's interview and his acquittal were confirmed.")
add("Eritrea: A Sudanese Claim About an Israeli Base",
 vs="No outside source was found for this claim or for CIA money behind such a base. The linked page says that Arab states have alleged Israeli military and intelligence ties with Eritrea.",
 vl=[w("Eritrea and Israel", "Eritrea%E2%80%93Israel_relations")])
add("Iraq: A Claimed Attack on Air Force Headquarters",
 vs="One search was made and no outside source for this attack was found. The note gives no date to search by.")
add("Cambodia in the 1980s: Arming the Non-Communist Resistance", [
 ("In 1985 the Reagan administration added 3.5 million dollars of open aid.", "In 1985 Congress approved a further 5 million dollars of open aid. Open aid came to about 20 million dollars by 1990."),
 ("One note records leaders of Congress", "In 1990 government auditors found no sign that American aid had gone directly to the Khmer Rouge, but said the forces sometimes coordinated their attacks. One note records leaders of Congress"),
 ("the United States armed Cambodian groups that were allied", "the United States aided Cambodian groups that were allied")],
 v=[["General Accounting Office, 1990, on aid to the resistance", "https://www.gao.gov/assets/t-nsiad-90-63.pdf"], ["Christian Science Monitor, August 1985", "https://csmonitor.com/1985/0826/oaid.html"], w("the argument over American support for the Khmer Rouge", "Allegations_of_United_States_support_for_the_Khmer_Rouge")],
 vn="The secret CIA aid, the open aid, the coalition and its United Nations seat were confirmed. In 1985 the secret aid was put at about 7 million dollars a year and described as not including weapons. The base at Aranyaprathet comes from the notes.")
add("The Kurdish PKK in 1991",
 vs="No outside source was found for the reported agreement of March 1991. A Turkish government paper confirms that Syria sheltered PKK camps and puts some PKK bases in Iran in the early 1980s.",
 vl=[["Turkish Foreign Ministry paper on the PKK", "https://irp.fas.org/world/para/docs/studies3.htm"], w("Kurdistan Workers' Party", "Kurdistan_Workers%27_Party")])
add("Libya: Colonel Haftar's Exile Army", [
 ("the United States flew the men out, and about 350, with Haftar, were settled in the United States.", "the United States flew the men out, and 300 or more, with Haftar, were settled in the United States."),
 ("a report that Haftar's group planned to join an uprising there, and a Libyan military court sentencing six officers and two civilians to death for spying with equipment supplied by the CIA.", "a report that Haftar's group planned to join an uprising there, and a Libyan military court sentencing six officers and two civilians to death for spying with equipment supplied by the CIA. Haftar did take part in a failed rising in March 1996. The eight condemned men were executed on 2 January 1997."),
 ("became the commander of the forces controlling the east of the country.", "became the commander of the forces controlling the east of the country. In December 2026 he handed that command to his son Saddam.")],
 v=[w("Khalifa Haftar", "Khalifa_Haftar"), ["Irish Times, 3 January 1997, on the executions", "https://www.irishtimes.com/news/libya-executes-8-people-for-spying-1.18562"], ["TASS, December 2026, on Haftar's successor", "https://tass.com/world/2238921"]],
 vn="Haftar's move to America with his men, his part in the 1996 rising, the executions and the handover to his son were confirmed.")
add("Mexico: Aid Against a New Rebel Group, 1996", [
 ("dozens of helicopters under the heading of the anti-drug campaign. Human rights groups reported that such helicopters were used in Chiapas against the Zapatistas.", "73 helicopters under the heading of the anti-drug campaign. An American audit had already found that several helicopters supplied by the United States carried Mexican troops to the fighting in Chiapas in 1994.")],
 v=[["Press digest on American military aid to Mexico, 1996 and 1997", "https://mail.struggle.ws/mexico/usa/us_mil_aid.html"], w("Popular Revolutionary Army", "Popular_Revolutionary_Army")],
 vn="The new rebel group, the ambassador's offer of intelligence and training, the helicopters and the audit were confirmed. The ambassador's exact words come from the notes.")
add("Peru: The Embassy Hostage Rescue, 1997", [
 ("Witnesses said some rebels were shot after surrendering.", "Witnesses said some rebels were shot after surrendering. In 2015 the Inter-American Court of Human Rights ruled that one of them, Eduardo Cruz, had been unlawfully killed after capture."),
 ("Later press accounts said the CIA supplied the listening equipment.", "An American diplomat later said that the United States cooperated on intelligence but did not plan the raid or take part in it.")],
 v=[w("Japanese embassy hostage crisis", "Japanese_embassy_hostage_crisis"), ["Spokesman-Review, 28 April 1997, on the hidden microphones", "https://spokesman.com/stories/1997/apr/28/hidden-mikes-helped-peru-carry-out-raid"], ["American diplomat's account of the crisis", "https://adst.org/2013/12/the-dramatic-hostage-crisis-and-daring-rescue-at-the-japanese-embassy-in-peru/"]],
 vn="The dates, the deaths, the hidden microphones and the court ruling were confirmed. The CIA aircraft was reported by Peruvian television. No source opened says who supplied the microphones.")
add("Peru and Bolivia: Drug Agents as Soldiers", [
 ("Snowcap ended in 1994.", "In August 1994 five agents died when their aircraft crashed in Peru, and Snowcap ended in 1995.")],
 v=[w("Operation Snowcap", "Operation_Snowcap")],
 vn="The start in 1987, the military training, the crashes of 1989 and 1994 and the end of the programme were confirmed. The complaints of the agency's staff come from the note.")
add("Puerto Rico: Attacks on the Independence Movement", [
 ("It gives no date. In the 1970s", "It gives no date. A later study counts about 106 attacks by such groups between 1967 and 1986. In the 1970s")],
 vs="No outside source was found for CIA sponsorship of 125 attacks in four years. A long run of bombings and killings by right-wing groups, some of them Cuban exiles, was confirmed, and so was the FBI's campaign.",
 vl=[["Study of right-wing violence in Puerto Rico", "https://sdonline.org/node/739"], w("the FBI's COINTELPRO campaign", "COINTELPRO")])
add("Africa: American Troops Train Peacekeepers, 1997", [
 ("Under a programme begun in 1997,", "Under a programme announced in October 1996 and begun in 1997,")],
 v=[w("African Crisis Response Initiative", "African_Crisis_Response_Initiative")],
 vn="The programme, its date and the countries named were confirmed. The criticism of it was not checked elsewhere.")
add("Thailand: The Police Units the CIA Built",
 v=[w("James William Lair, who built the parachute unit", "James_William_Lair"), w("Border Patrol Police", "Border_Patrol_Police")],
 vn="The front company Sea Supply, the founding of the border police in 1951 with CIA help, the parachute unit at Hua Hin from 1954 and its use in Laos were confirmed. The figure of 4,500 men and the false memorandum come from the notes.")
add("Taiwan: Chiang Ching-kuo's Security Services", [
 ("the United States included.", "the United States included. In 1984 Henry Liu, who had written a critical life of Chiang, was murdered in California by gangsters reportedly trained by Taiwan's military intelligence.")],
 v=[w("Chiang Ching-kuo", "Chiang_Ching-kuo"), w("Henry Liu", "Henry_Liu"), ["GlobalSecurity on the CIA in Taiwan", "https://www.globalsecurity.org/intell/ops/formosa.htm"]],
 vn="Chiang's control of the secret police, the Liu murder and the CIA's training of commandos for raids on the mainland were confirmed. That CIA money and training built the secret police itself comes from the note.")
add("Croatia: The Offensive of August 1995", [
 ("and hundreds of civilians who stayed were killed.", "and civilians who stayed were killed. Croatia counts 214 dead, and Serbian sources count 1,192 killed or missing.")],
 v=[w("Operation Storm", "Operation_Storm"), ["Scholars' Initiative, summary on Croatia, Purdue University", "https://www.cla.purdue.edu/academic/history/research/si/Summary-7i.pdf"]],
 vn="The American company's contract and training, Washington's quiet acceptance of the attack and the flight of the Serbs were confirmed. The scholars' summary says the retired officers also gave advice on tactics and planning, which the company and both governments deny. The drones were not checked elsewhere.")
add("Zimbabwe: Three Armed Americans at the Airport, 1999", [
 ("A court convicted them of weapons offences and gave short sentences. The men said they were tortured in custody.", "In September 1999 a judge gave them 21 months for taking weapons to an airliner and six months, served at the same time, for possessing weapons of war. He said there was evidence that they had been tortured in custody.")],
 v=[["Christianity Today, November 1999, on the sentences", "https://christianitytoday.com/?p=144559"]],
 vn="The arrest on 7 March 1999, the weapons, the sentences and the judge's remarks on torture were confirmed. The government's accusation of a plot comes from the note.")
add("How the CIA Paid for Elections, 1948 to the 1970s",
 v=[CH8, w("1948 Italian general election", "1948_Italian_general_election")],
 vn="The money given in Italy in 1948 and the paying of parties and candidates of almost every political colour were confirmed. The details of the method, Baker's statement and the Venezuelan example come from the notes.")
add("India: Money for the Congress Party, and the Campaign Against Krishna Menon", [
 ("the first Communist government anywhere to be voted into office.", "one of the first Communist governments anywhere to be voted into office."),
 ("Menon won in 1962.", "Menon won easily in 1962. A historian who used American and British files found that American officials asked the British to plant press stories against him, and the British refused."),
 ("an American ambassador admitted the CIA twice paid", "a former American ambassador wrote that the CIA twice paid")],
 v=[["The Press, New Zealand, 16 April 1979, on Moynihan's book", "https://dynamic-rsnz.natlib.govt.nz/newspapers/CHP19790416.2.106"], ["Paul McGarr on Krishna Menon and the West", "https://nottingham-repository.worktribe.com/file/1010915/1/McGrarrIndia.pdf"], w("V. K. Krishna Menon", "V._K._Krishna_Menon")],
 vn="Moynihan's claim, Gandhi's denial and Menon's victory were confirmed. No outside source was found for ten CIA officers working against him or for the money spent in 1967.")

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
one("By 29 December 2026, 111 of the 368 had been checked against outside sources, with links and a line on what was and was not confirmed. For 23 more,",
 "By 29 December 2026, %d of the 368 had been checked against outside sources, with links and a line on what was and was not confirmed. For %d more," % (v, vs))
one("The other 226 are not yet checked", "The other %d are not yet checked" % un)
one("Another 8 describe the notes themselves", "Another %d describe the notes themselves" % vo)
open(p, 'w', encoding='utf-8').write(h)
print('checked', v, 'sought, not found', vs, 'note-only', vo, 'unchecked', un)
