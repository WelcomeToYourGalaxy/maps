#!/usr/bin/env python3
"""Verification round, 29 December 2026: round 3, 40 explanations: the rest of Overthrow, Torture, and Death squads up to West Germany.
Each item: t = title, sub = [(old, new)] text corrections, then one of
  v  = links for "Checked against outside sources" (vn = note on what was and was not confirmed)
  vs = looked for outside sources, central claim found in none (vl = links for what was confirmed)
  vo = note-only, no outside event to check
vd is the date shown. Entries without vd were checked on 28 November 2026.
Usage: python3 patch_2026-12-29_verification_round_3.py us_interventions.html
"""
import sys, json, re
p = sys.argv[1]; h = open(p, encoding='utf-8').read()
D = "29 December 2026"
W = "https://en.wikipedia.org/wiki/"
def w(name, slug): return ["Wikipedia, " + name, W + slug]
R = []
def add(t, sub=(), **k): R.append((t, sub, k))

add("Portugal: The Plot Against Salazar, 1961", [
 ("He had discussed his intentions with the American embassy beforehand.", "He is said to have discussed his plans with American officials beforehand."),
 ("under Kennedy, American officials encouraged Portuguese officers who tried to remove their dictator, and the attempt failed.", "Portuguese officers tried to remove their dictator in 1961 and failed, and Kennedy's officials are said to have quietly encouraged them.")],
 v=[w("Júlio Botelho Moniz", "J%C3%BAlio_Botelho_Moniz")],
 vn="The failed attempt of April 1961 was confirmed. The page says some people believe the Americans were in contact with the plotters and willing to help quietly. It does not mention the CIA, so that part comes from the note.")
add("Romania: An Exile Government Built From Former Fascists, 1948 to 1951",
 v=[w("the Iron Guard", "Iron_Guard")],
 vn="The flight of Iron Guard members to the West was confirmed, and so was the parachuting of some of them into Romania in 1949. The page says NATO paid for that, and that the CIA paid related resistance groups. The CIA's plan for a government-in-exile was found only in the notes.")
add("Russia: Zhirinovsky's Claim of a CIA Plot, 1995", [
 ("he said a group backed by the CIA was planning a coup to disrupt the vote. The note records the claim.", "he said that a group of Russian politicians backed by the CIA was planning a coup to disrupt the vote. Russian television reported the claim on 25 August. President Yeltsin's press secretary said he was only looking for attention.")],
 v=[["Jamestown Foundation, 1995, on Zhirinovsky's coup warning", "https://jamestown.org/program/zhirinovsky-warns-of-coup-detat"]],
 vn="The claim, its date and the reply from Yeltsin's office were confirmed. Nothing was found to support the claim itself.")
add("Sudan: Aid to Forces Against the Government, 1981 to 1984",
 vs="No outside source was found for CIA aid to rebels against Sudan's government in these years. Nimeiri's rule and his removal in April 1985 were confirmed.",
 vl=[w("Gaafar Nimeiry", "Gaafar_Nimeiry")])
add("Tanzania: Information for Separatists in Zanzibar",
 vs="No outside source was found for CIA help to separatists in Zanzibar in the 1980s. The link gives the history of the islands and the union.",
 vl=[w("Zanzibar", "Zanzibar")])
add("The American Institute for Free Labor Development", [
 ("was founded in 1962 by the main American union federation", "was set up in late 1961 by the main American union federation"),
 ("In Brazil, an AIFLD official said on American radio in 1964 that its graduates had been closely involved in the coup.", "In July 1964 an AIFLD official, William Doherty, said that the coup in Brazil \"did not just happen\" but had been planned months ahead, and that some of the institute's trainees had taken part.")],
 v=[w("American Institute for Free Labor Development", "American_Institute_for_Free_Labor_Development"), ["SourceWatch on William Doherty, with his 1964 words", "https://www.sourcewatch.org/index.php/William_Doherty_Jr."]],
 vn="The founding date, the government money and Doherty's words on Brazil were confirmed. The make-up of the early board and the part played in British Guiana and the Dominican Republic were not checked.")
add("Latin America: One Paragraph of Summary", vo=1)
add("Thailand: The Massacre and Coup of 6 October 1976", [
 ("At least 46 were killed by the official count,", "The official count was 46 dead on both sides, and unofficial counts run to more than 100. The victims included")
 , (" some hanged from trees and beaten in front of a crowd.", " some who were hanged from trees and beaten in front of a crowd.")],
 v=[w("6 October 1976 massacre", "6_October_1976_massacre"), ["New York Review of Books, December 1976, on the coup", "https://www.nybooks.com/articles/1976/12/09/how-tyranny-returned-to-thailand/"]],
 vn="The deaths, the presence of the Border Patrol Police, American help in building that force, and the anti-Communist command's links to the militias were confirmed. That the Border Patrol Police led the attack, and the officer's words, come from the notes.")
add("Turkey: Three Coups and the Counter-Guerrilla", [
 ("In 1960 the CIA had contacts among the rebel officers and reported that a coup was coming, and was blamed by all sides.", "For 1960 they say that the CIA had contacts among the rebel officers and reported that a coup was coming. A later study says the opposite: a Turkish minister gave a warning, and CIA analysts discounted it and were caught off guard."),
 ("A former prime minister, Bülent Ecevit, confirmed that the secret unit existed and was paid for by the United States.", "Bülent Ecevit made the unit's existence public in 1973. He had learned of it as prime minister, when its commander asked him for money to replace American support.")],
 v=[w("Counter-Guerrilla", "Counter-Guerrilla"), ["War on the Rocks on the CIA and the 1960 coup", "https://warontherocks.com/the-cia-and-a-turkish-coup/"]],
 vn="The unit, its American training and money, and the torture of prisoners after the 1971 coup were confirmed. A CIA cable of 10 March 1971 shows it knew two days ahead that commanders meant to act. That the CIA helped to draft arrest plans comes from the notes.")
add("Uruguay: Howard Hunt in Montevideo",
 vs="No outside source was found for a plot by Hunt against Uruguay's government. His post as CIA station chief there was confirmed. The exact years and the account from his memoir were not.",
 vl=[w("E. Howard Hunt", "E._Howard_Hunt"), ["Spartacus Educational, with Hunt's own interviews", "https://spartacus-educational.com/JFKhuntH.htm"]])
add("A 1959 Paper on Training Foreign Officers",
 vs="The document itself was not found. A committee set up by President Eisenhower was studying military aid to other countries in the same months. Whether the paper came from it is not known.",
 vl=[w("the Draper Committee", "Draper_Committee")])
add("Vietnam: The Exile Force Destroyed in Laos, 1987", [
 ("In July 1987 Minh led", "In the summer of 1987 Minh led"),
 ("More than a hundred were killed, Minh among them, and 77 captured.", "By the note's count more than a hundred were killed and 77 captured. Minh, badly wounded, killed himself on 28 August."),
 ("No evidence of official American support has been shown. The group operated openly in the United States and was not stopped.", "A long American press investigation found no evidence that any American agency paid for the group. It did find that the State Department, the Pentagon, the CIA and the FBI all knew what it was doing, and that nobody enforced the law against raising a private army.")],
 v=[["PBS Frontline and ProPublica, Terror in Little Saigon", "https://www.pbs.org/wgbh/frontline/article/terror-in-little-saigon-2"], w("Hoàng Cơ Minh", "Ho%C3%A0ng_C%C6%A1_Minh")],
 vn="The march, its size, Minh's death and what American agencies knew were confirmed. The numbers killed and captured and the December trial come from the notes.")
add("Vietnam: Arrests Over a Plan to Seize the Radio Station",
 vs="No outside source was found for this case. A 1993 Human Rights Watch report on political trials in Vietnam does not describe it.",
 vl=[["Human Rights Watch, 1993, on Vietnam", "https://hrw.org/reports/VIETNAM938.PDF"]])
add("Cambodia: Six Americans Expelled Over a Plot Against Vietnam", [
 ("The note records that Cambodia ordered six American citizens, five of them of Vietnamese origin, to leave the country. They were accused of belonging to Free Vietnam,", "In December 1995 Cambodia expelled six American citizens. The note says five were of Vietnamese origin, while a newspaper there called all six American-Vietnamese. They were arrested with 26 other people, who were let go with a warning. They were accused of links to Free Vietnam,")],
 v=[["Phnom Penh Post, 15 December 1995", "https://phnompenhpost.com/national/anti-vietnamese-plotters-arrested-and-warned"], w("Government of Free Vietnam", "Government_of_Free_Vietnam")],
 vn="The arrests of 2 December 1995, the six expulsions and the link to Free Vietnam were confirmed. The newspaper names the local group as the Country Restoration Forces.")
add("Radio Free Asia", [
 ("China jammed the broadcasts.", "China jammed the broadcasts. In March 2025 the American government cut off the station's money. Its news work stopped that October, and part of it started again in early 2026.")],
 v=[w("Radio Free Asia", "Radio_Free_Asia")],
 vn="The 1994 law, the first broadcast in Mandarin in September 1996, the jamming and the closure and partial return were confirmed. Vietnam's protest comes from the note.")
add("Zambia: A Plot Against President Kaunda", [
 ("The note records that Zambian security stopped a plot", "Zambian security stopped a coup on 16 October 1980. Seven men were sentenced to death in 1983 and pardoned in 1990. The note describes it as a plot"),
 ("Zambia expelled American diplomats as spies in 1981.", "In June 1981 Zambia expelled two American diplomats and barred three others, whom it accused of CIA work."),
 ("South Africa and local plotters tried to kill Zambia's president, and African newspapers said", "Zambia stopped a coup against its president and blamed South Africa, and African newspapers said")],
 v=[["Lusaka Times on the 1980 coup attempt", "https://www.lusakatimes.com/2023/10/28/today-in-zambian-history-the-1980-coup-attempt/"], ["Christian Science Monitor, June 1981, on the expulsions", "https://csmonitor.com/1981/0624/062422.html"]],
 vn="The coup attempt, the trials and the expulsions were confirmed. Kaunda blamed South Africa. American, British and French intelligence said no foreign state was involved. The reports about the CIA and Casey were found only in the note.")
add("Torture Equipment Supplied Through Argentina",
 v=[["William Blum, Killing Hope, chapter on Uruguay", "https://williamblum.org/chapters/killing-hope/uruguay"]],
 vn="Blum, a critic of the CIA, also writes that this office made equipment used in torture and sent it to Uruguay in the diplomatic bag. He does not mention an office in Argentina, so that part comes from the note.")
add("Cuba: The Police Unit the CIA Set Up for Batista", [
 ("visited Cuba and found that BRAC was torturing prisoners.", "visited Cuba in 1956, 1957 and 1958. He doubted reports of torture until a doctor's photographs of two beaten prisoners convinced him."),
 ("In his memoir Kirkpatrick wrote that he protested to Batista's officers.", "In his memoir Kirkpatrick wrote that he gave a blunt written protest to Batista's interior minister.")],
 v=[["Lyman Kirkpatrick's own account of Cuba", "https://latinamericanstudies.org/cuban-rebels/kirkpatrick.htm"], w("the police unit", "Bureau_for_the_Repression_of_Communist_Activities")],
 vn="The unit, founded in May 1955, was confirmed, with the CIA's training and equipment for it, its violence and Kirkpatrick's protest. That he was furious when the public found out comes from the note.")
add("William Buckley's List of Forces That Tortured",
 vs="No outside source was found for the 1982 list. Buckley's career, his kidnapping in March 1984 and his death in captivity, probably in June 1985, were confirmed.",
 vl=[w("William Francis Buckley", "William_Francis_Buckley")])
add("Iran: The CIA and the Shah's Secret Police", [
 ("The CIA denied training anyone in torture.", "The CIA confirmed that Leaf had worked for it and refused to discuss him further."),
 ("the CIA's own Iran expert said the agency", "a man who had been the CIA's own Iran expert said the agency")],
 v=[["New York Times, 7 January 1979, copy of the article", "https://msuweb.montclair.edu/~furrg/hershciairan.html"], w("SAVAK", "SAVAK")],
 vn="Leaf's job, his claims and the CIA's reply were confirmed. His claims rest on his word, and he did not name the instructor.")
add("Mexico: The Secret Police Chief the CIA Protected", [
 ("The chief prosecutor said so publicly and was dismissed.", "The chief prosecutor, William Kennedy, said so publicly and was dismissed by President Reagan. Nazar was arrested in the United States in 1982, paid his bail and left. In Mexico he was arrested in 2004 over the disappearances, and the charges were dropped in 2006."),
 ("Mexico's secret police chief tortured and killed prisoners, and", "Mexico's secret police chief was accused of having prisoners tortured and killed, and"),
 ("when Americans tried to prosecute him for another crime the CIA stopped them because he was its informant.", "when Americans tried to prosecute him for another crime the CIA objected because he was its informant.")],
 v=[["MuckRock on the FBI's car-theft files", "https://www.muckrock.com/news/archives/2017/oct/17/nazer-car-theft-ring/"], ["Christian Science Monitor, April 1982", "https://csmonitor.com/1982/0426/042623.html"], w("Miguel Nazar Haro", "Miguel_Nazar_Haro"), w("the Federal Security Directorate", "Direcci%C3%B3n_Federal_de_Seguridad")],
 vn="The car-theft case, the dismissal, the arrest and bail, the later Mexican charges and the end of the agency in 1985 were confirmed. No court found Nazar guilty in the cases read.")
add("Drug Tests on Prisoners: Project Castigate, 1952", [
 ("who were given a sedative and a stimulant in combination.", "who were given a sedative, a stimulant and the active drug in cannabis. They were one known double agent, one suspected one and three defectors, and they were not told."),
 ("The tests found no reliable truth drug.", "The head of the CIA team called the trip a waste of time and money."),
 ("American doctors tested powerful drugs on captured foreign agents to make them talk, without caring what it did to them.", "Americans secretly tested drugs on suspected spies and defectors in Germany to make them talk, and it did not work.")],
 v=[["John Marks, The Search for the \"Manchurian Candidate\", chapter 3", "https://druglibrary.net/schaffer/lsd/marks3.htm"], w("Project Chatter", "Project_CHATTER")],
 vn="The place, the year, the five subjects, the drugs and the failure were confirmed. Marks does use the word \"terminal\" for experiments of this kind. The massive doses and convulsions come from the note.")
add("Uganda: Training Idi Amin's Police",
 vs="Jack Anderson's report that the CIA recruited Ugandan officers was not found. A 1978 magazine article confirms a related case he exposed, in which an American helicopter company trained Ugandan police in Texas. The closing of the police-training programme in 1974 was confirmed.",
 vl=[["D Magazine, January 1978, The Ugandan Connection", "https://www.dmagazine.com/publications/d-magazine/1978/january/the-ugandan-connection/"], w("Office of Public Safety", "Office_of_Public_Safety"), w("Idi Amin", "Idi_Amin")])
add("Vietnam: Interrogation Centres and Tiger Cages", [
 ("the \"tiger cages\".", "the \"tiger cages\". Life magazine printed photographs of them that month, and about 480 people were moved out of the cells.")],
 v=[["Don Luce, who guided the congressmen, on the tiger cages", "https://www.historiansagainstwar.org/resources/torture/luce.html"], w("Côn Đảo Prison", "C%C3%B4n_%C4%90%E1%BA%A3o_Prison")],
 vn="The tiger cages, the visit of July 1970 and the photographs were confirmed. The details of the interrogation centres, Colby's evidence and the training of the prison's officers come from the notes and were not checked elsewhere.")
add("El Salvador: General Medrano, \"Father of the Death Squads\"",
 v=[["Allan Nairn, Behind the Death Squads, 1984", "https://libcom.org/article/behind-death-squads-exclusive-report-us-role-el-salvadors-official-terror"], w("José Alberto Medrano", "Jos%C3%A9_Alberto_Medrano")],
 vn="Medrano's words, Duarte's phrase and the killing of 23 March 1985 were confirmed. Nairn put the network's peak at about 100,000 members. The CIA payments rest on Medrano's word and that of his colleagues.")
add("El Salvador: A Death Squad Member Talks, 1989", [
 ("American authorities did not investigate his account. They prosecuted him. He was jailed for six months for having re-entered the country illegally after an earlier deportation, and then ordered deported again.", "American authorities prosecuted him. In 1990 a federal court in Virginia convicted him of entering the country illegally, and the notes say he was jailed for six months. El Salvador asked for him over two murders of July 1989. In October 1992 the United States sent him back to stand trial, although a human rights group warned that he was likely to be killed."),
 ("the United States put him in jail.", "the United States put him in jail and then sent him back.")],
 v=[["Human Rights Watch, 1991, on the extradition request", "https://www.hrw.org/report/1991/08/14/el-salvador/extradition-sought-alleged-death-squad-participant"], ["Human Rights Watch, World Report 1993", "https://www.refworld.org/node/29421"], ["Texas Observer, November 1990, on the conviction", "https://www.texasobserver.org/explore/ustxtxb_obs_1990_11_09_50_00014-00000_000pdf18360/"]],
 vn="His unit, his account, the conviction and the extradition were confirmed. Human Rights Watch checked important parts of his story and found them true. The two advisers, the CIA money and the six-month sentence come from the notes.")
add("El Salvador: Vice-President Bush's Ultimatum, 1983",
 v=[["Christian Science Monitor, 13 December 1983", "https://www.csmonitor.com/1983/1213/121338.html"], ["Human Rights Watch, 1989, on El Salvador", "https://www.hrw.org/legacy/reports/1989/WR89/Elsalva.htm"]],
 vn="The visit and Bush's public warning about right-wing death squads were confirmed. The list of names, the transfers and the fall in killings were not checked elsewhere.")
add("El Salvador: The CIA Officer and the Murdered Priests, 1989", [
 ("A State Department review of the embassy's conduct did not look at the CIA or the Defense Department.", "Papers released later show the embassy at first blaming extremists of the right or left, and Washington asking the CIA for help within four days. An American major said in January 1990 that he had heard of the plan beforehand, and his statement was kept secret for ten months. A State Department review of the embassy's conduct did not look at the CIA or the Defense Department. In 2020 a Spanish court sentenced a former Salvadoran colonel, Inocente Montano, to 133 years for the murders.")],
 v=[["National Security Archive, papers on the Jesuit murders", "https://nsarchive2.gwu.edu/NSAEBB/NSAEBB492/"], ["Human Rights Watch, 1991, on the Jesuit case", "https://www.hrw.org/reports/pdfs/e/elsalvdr/elsalv.913/salrptus.pdf"], w("the 1989 murders", "1989_murders_of_Jesuits_in_El_Salvador")],
 vn="The murders, what American officials knew and withheld, and the Spanish sentence were confirmed. The CIA officer's visit to the scene was found only in the note.")
add("El Salvador: The Black Shadow, 1995", [
 ("announced a campaign of \"social cleansing\" and killed about twenty people it called criminals.", "announced a campaign of \"social cleansing\" in the city of San Miguel. By April it said it had killed seventeen people it called criminals, and it later claimed more."),
 ("Fourteen people were arrested, four of them policemen.", "Sixteen people were arrested in July 1995, four of them officers of the new police. The prosecution made little progress.")],
 v=[["Human Rights Watch, World Report 1996", "https://www.refworld.org/node/22728"], w("Sombra Negra", "Sombra_Negra")],
 vn="The group, its claims and the arrests were confirmed. That the trail led to a senior police officer comes from the note.")
add("Los Angeles: Death Squad Threats Against Salvadoran Exiles, 1987", [
 ("was abducted in Los Angeles, interrogated about her colleagues, cut and burned, and released.", "was forced into a van in Los Angeles by three men, held for six hours, questioned about her colleagues, attacked and released.")],
 v=[["Facing South, 1988, on death squads in the United States", "https://www.facingsouth.org/1988/12/death-squads-houston"]],
 vn="The abduction, the earlier threatening letter and criticism of the FBI and Los Angeles police for not looking hard at the Salvadoran right were confirmed. That no arrests were made comes from the note.")
add("San Francisco: A Policeman Who Said He Had Worked for the CIA", [
 ("In 1993 San Francisco prosecutors found that", "In 1993 San Francisco investigators said that"),
 ("on thousands of people and political groups", "on about 12,000 people and 950 political groups"),
 ("He pleaded no contest to a minor charge and was not jailed.", "He pleaded no contest to one minor charge of using government information illegally. The note says he was not jailed.")],
 v=[["MERIP, 1993, on the case", "https://merip.org/1993/07/adls-spy-ring/"], ["Report on the settlement of the lawsuit", "https://www.monabaker.org/?p=4314"], ["Green Left, 1993, on Gerard's CIA claims", "https://greenleft.org.au/node/13190"]],
 vn="The files, the flight and return, Gerard's claims about the CIA and his plea were confirmed. The private organisation was the Anti-Defamation League, which paid Bullock and later settled a lawsuit.")
add("Colombia: The Intelligence Networks of 1991", [
 ("sent a team from the Defense Department and the CIA", "sent a fourteen-member team from the Defense Department and the CIA"),
 ("hired gunmen who killed dozens of people.", "hired gunmen and was tied to 57 murders.")],
 v=[["Human Rights Watch, 1996, Colombia's Killer Networks", "https://www.hrw.org/legacy/reports/1996/killer3.htm"]],
 vn="The team, the secret order of May 1991, its silence on drugs, the Barrancabermeja killings and the colonel's words were confirmed. The view about CIA officers comes from McGehee's source.")
add("Colombia: General Ramírez, the CIA Informant", [
 ("Earlier that year the army had disbanded his former brigade after it was linked to the murders of civilians.", "Earlier that year the army had disbanded his former brigade after it was linked to the murders of civilians. In June 2024 he was sentenced to 31 years for the torture and killing of Irma Franco, a guerrilla who was taken alive after the siege of the Palace of Justice in 1985.")],
 v=[["National Security Archive, 2024, on Ramírez's conviction", "https://nsarchive.gwu.edu/briefing-book/colombia/2024-06-21/godfather-colombian-army-intelligence-convicted-palace-justice"]],
 vn="The Washington Post report, his ties to the paramilitaries, the lost visa, the end of the brigade and the 2024 sentence were confirmed. His time in Washington and his rank as third in command come from the notes.")
add("Colombia: The Barrancabermeja Massacre, 1998", [
 ("The paramilitary command later said it had executed all of them.", "A paramilitary commander later said they had all been killed within about two weeks and their bodies burned or thrown in the river."),
 ("Three army officers were dismissed and five policemen suspended.", "A 24-hour checkpoint on the route was sent back to barracks shortly before the gunmen came through. The notes say three army officers were dismissed and five policemen suspended. By the end of 1998 four soldiers, three policemen and two intelligence agents faced disciplinary charges.")],
 v=[["Amnesty International, 1999, on the Barrancabermeja attack", "https://www.amnesty.org/ar/wp-content/uploads/2021/06/amr230361999en.pdf"]],
 vn="The seven killed, the twenty-five taken, the two warnings, the withdrawn checkpoint and the charges were confirmed. The dismissals come from the notes.")
add("Colombia: The Army and the Paramilitaries, 1981 to 1999", [
 ("thousands of local officials of a left-wing party.", "thousands of members of a left-wing party, the Patriotic Union. Colombia's courts have counted 5,733 of them.")],
 v=[["Amnesty International, 1994, on political violence in Colombia", "https://amnesty.org/ar/wp-content/uploads/2021/06/amr230011994en.pdf"], w("Death to Kidnappers", "Muerte_a_Secuestradores"), w("the Patriotic Union", "Patriotic_Union_(Colombia)")],
 vn="The origin of the first group, the 20,000 deaths, the small share due to drugs (under two per cent in 1992) and the killing of party members were confirmed. The parts of the Amnesty report read do not call the United States an accomplice. That and the 1999 change on intelligence come from the notes.")
add("Brazil and Uruguay: Police Death Squads", [
 ("groups of off-duty policemen began killing suspected criminals and then political opponents.", "groups of policemen began killing suspected criminals, and some political opponents, in the late 1960s."),
 ("described Brazilian help to the Uruguayan squads.", "described Brazilian help to the Uruguayan squads. He later took his statement back and said it had been forced out of him.")],
 v=[w("Death squads in Uruguay", "Death_squads_in_Uruguay"), w("death squads", "Death_squad"), ["William Blum, Killing Hope, chapter on Uruguay", "https://williamblum.org/chapters/killing-hope/uruguay"]],
 vn="The squads in both countries, the photographer's statement and his later denial were confirmed. The two meetings arranged by the CIA were found only in the note.")
add("Argentina: General Suárez Mason", [
 ("was arrested in California in 1987 and sent back to Argentina to stand trial.", "was arrested in California in 1987 and sent back to Argentina in May 1988. President Menem pardoned him in 1990. He was later arrested again, and he died in custody in 2005 while awaiting trial over kidnappings, murders and the sale of prisoners' babies."),
 ("escaped to the United States and was sent back to face trial.", "escaped to the United States, was sent back, was pardoned, and died awaiting another trial.")],
 v=[w("Guillermo Suárez Mason", "Guillermo_Su%C3%A1rez_Mason")],
 vn="His command, his P2 membership, the arrest, the extradition, the pardon and his death were confirmed. The drug-financed operations run through the Anti-Communist Confederation come from the note.")
add("The White Hand and the Latin American Anti-Communist Confederation", [
 ("That Sandoval Alarcón was paid by the CIA in 1954 is documented. That the CIA organised the later squads is the claim of McGehee's sources. What is documented is that", "That the CIA organised the squads is the claim of McGehee's sources. What is better established is that")],
 v=[w("Mano Blanca", "Mano_Blanca"), w("Mario Sandoval Alarcón", "Mario_Sandoval_Alarc%C3%B3n")],
 vn="The White Hand's start in 1966 as a front for Sandoval Alarcón's party, its support from the army, and his place in the World Anti-Communist League were confirmed. His work with the CIA in 1954 and the squads in other countries were not checked here.")
add("Bolivia: The Black Hand, 1991",
 vs="No outside source was found for these shootings. The State Department's report on terrorism in 1991 says attacks inside Bolivia rose sharply that year and does not mention the group.",
 vl=[["State Department, Patterns of Global Terrorism 1991", "https://irp.fas.org/threat/terror_91/latin.html"]])
add("West Germany: French Agents and the \"Red Hand\"",
 v=[w("La Main Rouge", "La_Main_Rouge"), ["History News Network on France and the Red Hand", "https://www.historynewsnetwork.org/article/ghosts-in-the-mirror-frances-crusade-against-forme"]],
 vn="The killings and bombings in West Germany and the use of the Red Hand as a cover for the French secret service were confirmed. Melnik's figure of six killings and the reopened German cases come from the note.")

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
one("By 29 December 2026, 80 of the 368 had been checked against outside sources, with links and a line on what was and was not confirmed. For 15 more,",
 "By 29 December 2026, %d of the 368 had been checked against outside sources, with links and a line on what was and was not confirmed. For %d more," % (v, vs))
one("The other 266 are not yet checked", "The other %d are not yet checked" % un)
one("Another 7 describe the notes themselves", "Another %d describe the notes themselves" % vo)
open(p, 'w', encoding='utf-8').write(h)
print('checked', v, 'sought, not found', vs, 'note-only', vo, 'unchecked', un)
