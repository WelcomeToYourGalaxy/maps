#!/usr/bin/env python3
"""Verification round, 29 December 2026: 40 explanations under Assassinations.
Each item: t = title, sub = [(old, new)] text corrections, then one of
  v  = links for "Checked against outside sources" (vn = note on what was and was not confirmed)
  vs = looked for outside sources, central claim found in none (vl = links for what was confirmed)
  vo = note-only, no outside event to check
vd is the date shown. Entries without vd were checked on 28 November 2026.
Usage: python3 patch_2026-12-29_verification_round.py us_interventions.html
"""
import sys, json, re
p = sys.argv[1]; h = open(p, encoding='utf-8').read()
D = "29 December 2026"
W = "https://en.wikipedia.org/wiki/"
def w(name, slug): return ["Wikipedia, " + name, W + slug]
R = []
def add(t, sub=(), **k): R.append((t, sub, k))

add("Operation 40", [
 ("The invasion failed in April 1961 and the plan was never carried out in Cuba.", "A White House memo of June 1961 by Arthur Schlesinger, an adviser to President Kennedy, records a similar charge from liberal exiles: that the group meant first to kill Communists and then to eliminate the followers of two other exile leaders, Manuel Ray and Antonio Varona. The invasion failed in April 1961 and the plan was never carried out in Cuba."),
 ("and one account says it was also meant to get rid of rivals on its own side.", "and some exiles said it was also meant to get rid of rivals on its own side.")],
 v=[w("Operation 40", "Operation_40"), ["Spartacus Educational, quoting the Schlesinger memo of June 1961", "https://spartacus-educational.com/JFKoperation40.htm"]],
 vn="The group, its task and the exiles' charge were confirmed. The memo gives the leader's first name as Luis, not Joaquin. The date of his death in the note was not confirmed.")
add("A Proposed Order to Kill Drug Traffickers", vs="No outside source for the draft order or the quoted estimate was found, and the year remains a guess from the note's wording.")
add("A Law Against Killing Foreigners Abroad, and the Exception the CIA Asked For", vs="The Justice Department lawyer's testimony could not be found in any source that could be opened, so the quotations rest on the note alone.")
add("Project Cherry: A Captain Tried for Killing a Cambodian Agent, 1967", [
 ("McCarthy was tried by an Army court in 1968. He said he had been acting under CIA control. The court rejected that defence and convicted him.", "McCarthy was tried by an Army court in January 1968. He said he had been acting under CIA control. The court rejected that defence, convicted him and sentenced him to life in prison. The conviction did not last. By his own account an appeal court set it aside after a witness took back his evidence, and the charge was dropped in January 1971."),
 ("and the court did not accept that the CIA had been in charge.", "and he was convicted, but the conviction was later thrown out.")],
 v=[["John McCarthy's own account of the case", "https://spiritone.com/~pazuu/pow-mia/JohnMcCarthy.htm"], ["Noam Chomsky, 1970, citing the New York Times of 28 January 1970 on the appeal", "https://chomsky.info/19700604/"]],
 vn="The trial, the first conviction and the appeal were confirmed. The reversal and the dropping of the charge rest on McCarthy's own account. The date of the killing comes from the note.")
add("Vietnam: Quotas for Captures and Kills", [
 ("William Colby, the CIA officer who ran the programme, told Congress in 1971 that 20,587 people had been killed under Phoenix, and could not say how many had been wrongly identified. A former Army intelligence man, Barton Osborn, testified that suspects were sometimes killed in the field to avoid the paperwork of holding them.", "Historians describe false arrests and invented figures as a result. William Colby, the CIA officer in charge of the wider pacification effort, acknowledged to Congress that 20,587 people had been killed. The official total for 1968 to 1972 was 26,369 killed out of 81,740 neutralized, and most of the dead, 87 per cent, were put down to ordinary military operations. A former Army intelligence man, Barton Osborn, told Congress in 1971 that he never knew a suspect to survive interrogation. Some writers have since called his account exaggerated, while others accept its outline."),
 ("and the way to meet the number was to kill more people.", "and that pressure led to false arrests, invented figures and deaths.")],
 v=[w("Phoenix Program", "Phoenix_Program"), ["Ralph McGehee's collection of sources on Phoenix", "https://msuweb.montclair.edu/~furrg/phoenixmcg.html"]],
 vn="The quotas and the totals were confirmed. Sources differ on the year Colby gave the figure of 20,587. The details from single notes, such as the foxholes and the SEAL teams, were not checked.")
add("A Prisoner Dropped Into the Sea, April 1975", [
 ("captured in South Vietnam in 1970. He was held for more than four years in a windowless white room in Saigon, kept cold and questioned by South Vietnamese and CIA interrogators.", "captured in South Vietnam in December 1970. He was held for more than four years. For the last three, from early 1972, he was kept in a sealed, all-white cell in Saigon, lit day and night, and questioned by CIA officers."),
 ("Snepp later learned that this was wrong. Tai survived, was freed when Saigon fell, and went on to publish his own account in Vietnam.", "This was wrong. A South Vietnamese officer did order his execution as the city fell on 30 April 1975, but the guards told to carry it out decided to keep him alive. He was freed, returned to Hanoi and published his own account.")],
 v=[["CIA, Studies in Intelligence, \"The Man in the Snow White Cell\"", "https://www.cia.gov/resources/csi/static/Man-in-Snow-White.pdf"]],
 vn="The capture, the cell and his survival were confirmed. What Snepp wrote about the aircraft is taken from the note.")
add("North Vietnam: Two Ideas for Killing Officials", vo=1)
add("Laos: A Dollar for Each Pair of Ears", [
 ("Poe confirmed this to reporters in later years. He said he did it because headquarters doubted his reports of how many enemy soldiers had been killed, and that he once sent a bag of ears to the American embassy as proof.", "Poe confirmed in later years that he had paid for ears, though he gave the price as 5,000 kip, the Lao currency. He said he once sent a bag of ears to the American embassy to prove that his men were killing Communists, and that he twice dropped severed heads from an aircraft onto enemy positions.")],
 v=[w("Anthony Poshepny", "Anthony_Poshepny"), ["Scoop, 2003, with an interview with Poe", "https://www.scoop.co.nz/stories/HL0307/S00053.htm"]],
 vn="The payments, the bag and the heads were confirmed. The price of one dollar comes from the notes.")
add("Laos: The Shooting of the Foreign Minister, 1963", [
 ("by a soldier of his own guard. His widow said that Phoumi and the CIA had arranged it, and that on an earlier visit to the United States her husband had been offered money and then threatened. No inquiry established who gave the order.", "by a soldier of his own guard, who also badly wounded his wife. She said that Phoumi and the CIA had arranged it, and that on an earlier visit to the United States her husband had been offered money and then threatened. The guard confessed and said Quinim had been bribing neutral officers to change sides. An American document of the time records another version, that Quinim's own neutral allies planned it. Who gave the order has not been settled.")],
 v=[w("Quinim Pholsena", "Quinim_Pholsena"), ["Foreign Relations of the United States, 1961 to 1963, volume 24, document 448", "https://history.state.gov/historicaldocuments/frus1961-63v24/d448"], ["Wilfred Burchett, The Furtive War, 1963, reporting the widow's words", "https://www.marxists.org/archive/burchett/1963/the-furtive-war/postscript.htm"]],
 vn="The killing, the guard's confession and the widow blaming Americans were confirmed. The offer of money and the threats come from the note.")
add("Laos: A Minister Killed After Accusing the United States of Bribery, 1954", [
 ("On 18 September 1954, a few days later, Kou was shot dead while at dinner in Phoui Sananikone's house. The killing was never solved.", "On 18 September 1954, soon afterwards, attackers threw grenades through the dining-room window of Phoui Sananikone's house and fired pistols. Kou, a guest there, was shot in the back and died. In January 1955 a man arrested in Thailand was said to have confessed that Phoui had paid him, but Thailand would not hand him over. A Lao court dismissed the case against Phoui for lack of evidence."),
 ("and days later he was shot dead in that colleague's home.", "and soon afterwards he was shot dead in that colleague's home.")],
 v=[w("Kou Voravong", "Kou_Voravong"), ["Wilfred Burchett, The Furtive War, chapter 9", "https://www.marxists.org/archive/burchett/1963/the-furtive-war/ch09.htm"]],
 vn="The accusation, the killing and the dismissed case were confirmed. Whether any bribe was paid has not been shown.")
add("Laos: A Reported Attempt on the Journalist Wilfred Burchett", [
 ("It gives no date or detail. The claim comes from Burchett's own side and has not been confirmed by any released document.", "It gives no date, detail or source, and nothing found for this map confirms it."),
 ("Put simply, a reporter who covered the wars from the enemy's side said the CIA tried to kill him, and there is no proof either way.", "Put simply, the note says the CIA tried to kill a reporter who covered the wars from the enemy's side, and there is no proof either way.")],
 vs="The attempt was found in no outside source. Burchett's career and the refusal of his passport were confirmed.", vl=[w("Wilfred Burchett", "Wilfred_Burchett")])
add("Laos: The Claim of 250 Political Killings",
 vs="The magazine article and the figure were not found. Shackley's posting in Laos from 1966 to 1968 was confirmed.", vl=[w("Theodore Shackley", "Theodore_Shackley")])
add("Laos: Teams Sent In to Spy, Kidnap and Kill, 1964", [
 ("Most of the men sent in were killed or captured within days.", "Five teams of eight men were dropped, and only five of the forty came back.")],
 v=[w("Project DELTA", "Project_DELTA")],
 vn="The programme, its date and the losses were confirmed. The orders to kidnap, assassinate and sabotage come from the note.")
add("Scott Barnes and the Order He Says He Was Given in Laos, 1981", [
 ("Journalists and a Senate committee that later examined Barnes's claims found him unreliable.", "The Army said it had found no evidence that Barnes was ever on such a mission, and that the others involved said they never entered Laos. In 1988 the Defense Intelligence Agency called his book \"rife with total fabrications\".")],
 v=[["Deseret News, 17 July 1988", "https://www.deseret.com/1988/7/17/18772168/agencies-deny-man-s-charges-of-pows-chemical-arms-murder-in-southeast-asia/"], ["Time, on Barnes as a source", "https://time.com/archive/6721622/consider-the-source"], w("Vietnam War POW/MIA issue", "Vietnam_War_POW/MIA_issue")],
 vn="His claim and the official denials were confirmed. An earlier version said a Senate committee had found him unreliable. No source for that was found and it has been removed.")
add("Scott Barnes and Ronald Rewald, 1983", [
 ("He was convicted of fraud in 1985.", "He was convicted of fraud in 1985 and sentenced to 80 years in prison."),
 ("He said he refused. No evidence beyond his word has been produced.", "He said he refused. The television network ABC broadcast his story in 1984 and later admitted it could not substantiate it.")],
 v=[["Time, on Barnes as a source", "https://time.com/archive/6721622/consider-the-source"], w("Ronald Rewald", "Ronald_Rewald")],
 vn="Rewald's conviction, Barnes's claim and ABC's retreat were confirmed. What the CIA admitted about the firm was not rechecked.")
add("Chile: How President Allende Died, 1973", [
 ("In 2011 a Chilean court had his body examined by an international team of forensic scientists, who concluded that he died by his own hand, with a rifle, as troops entered the building.", "In May 2011 a Chilean judge had his body examined by a team of Chilean and foreign forensic scientists. In July 2011 they concluded that he had shot himself."),],
 v=[w("Death of Salvador Allende", "Death_of_Salvador_Allende")],
 vn="The 2011 examination, its finding and the family's acceptance were confirmed.")
add("Mexico: A Former CIA Informant at the Colosio Shooting, 1994", [
 ("was arrested on the spot and sentenced to more than 40 years.", "was arrested on the spot and is serving 45 years. He later withdrew his confession and said he had been tortured."),
 ("Mexican investigators concluded that Aburto was the only gunman.", "Earlier Mexican investigations concluded that Aburto was the only gunman. In November 2025 prosecutors arrested a former Mexican intelligence agent, Jorge Antonio Sánchez Ortega, as an alleged second gunman. In July 2026 an appeal court ordered his release for lack of evidence.")],
 v=[["PBS NewsHour, November 2025", "https://www.pbs.org/newshour/world/mexico-arrests-a-new-suspect-in-1994-assassination-of-a-presidential-candidate"], ["SinEmbargo, 7 July 2026, on the release", "https://www.sinembargo.mx/4834046/el-exagente-del-cisen-acusado-de-asesinar-a-colosio-queda-libre-otra-de-gertz-manero/"], ["Green Left, citing the New York Times on de la Sota", "https://greenleft.org.au/content/mexican-murder-mysteries-part-2"]],
 vn="The sentence, the 2025 arrest, the 2026 release and de la Sota's paid work for the CIA were confirmed. The lawyer's statement comes from the note.")
add("The Congo: An Attempt on Antoine Gizenga", [
 ("It gives no date or method. Gizenga was imprisoned", "It gives no date or method. A Senate inquiry in 1975 did find a CIA cable of 20 September 1960 in which the agency's officer in the capital reported urging the \"arrest or other more permanent disposal\" of Lumumba, Gizenga and a third man. No record of an actual attempt on Gizenga was found. He was imprisoned"),
 ("Put simply, the note says Americans almost killed the man who took over from a murdered prime minister, and gives no details.", "Put simply, a CIA officer urged getting rid of this man, and the note says Americans almost killed him, but no record of an attempt has been found.")],
 v=[["Church Committee interim report, section on the Congo", "https://www.aarclibrary.org/publib/church/reports/ir/pdf/ChurchIR_3A_Congo.pdf"], w("Antoine Gizenga", "Antoine_Gizenga")],
 vn="The cable, his imprisonment and his death in 2019 were confirmed. The near-successful attempt was not.")
add("Guinea: The Killing of Amílcar Cabral, 1973", [
 ("Most historians believe Portugal's secret police had recruited them.", "Who was behind them is disputed. Some accounts point to Portugal's secret police, others to a feud inside the movement. The State Department wrote at the time that it had no direct evidence against Portugal but could not rule it out."),
 ("probably on Portugal's behalf, and the note says", "possibly on Portugal's behalf, and the note says")],
 v=[w("Amílcar Cabral", "Am%C3%ADlcar_Cabral"), ["State Department intelligence note, 1973, Foreign Relations of the United States", "https://history.state.gov/historicaldocuments/frus1969-76ve06/d66"]],
 vn="The date, the killers' membership of his movement and the dispute over Portugal's part were confirmed. Nothing was found on CIA knowledge or support.")
add("Mozambique: The Matola Raid and the Expelled Americans, 1981", [
 ("and attacked three ANC houses, killing about a dozen people.", "and attacked three ANC houses. South Africa's Truth and Reconciliation Commission later counted 16 ANC members and one passer-by among the dead."),
 ("In March 1981 Mozambique expelled six Americans, four of whom it named as CIA officers, and accused them of passing information to South Africa. The United States denied it.", "In March 1981 Mozambique expelled six Americans, four diplomats and two of their wives, and accused them of belonging to a CIA spy network that helped South Africa. The other note records Washington's answer: that this was revenge for a failed Cuban attempt to recruit an American diplomat.")],
 v=[w("Matola Raid", "Matola_Raid"), ["Christian Science Monitor, 6 March 1981", "https://csmonitor.com/1981/0306/030617.html"]],
 vn="The raid, the death toll and the expulsions were confirmed. The officer's admission about the addresses comes from the note.")
add("South Africa and the Murder of Olof Palme", [
 ("Swedish police followed the South African lead for years without result. In 2020 the Swedish prosecutor closed the case, naming as the likely killer a Swedish man who had died in 2000.", "Nobody was ever charged over the South African claim. In 2020 the Swedish prosecutor closed the case, naming as the likely killer a Swedish man, Stig Engström, who had died in 2000. In December 2025 a review withdrew that. It found the evidence against Engström insufficient and said it could not be proved who the killer was. The case stays closed."),
 ("and Sweden later said the killer was probably a local man.", "and Sweden now says it cannot prove who did it.")],
 v=[["Swedish Prosecution Authority, decision of 18 December 2025", "https://www.aklagare.se/globalassets/dokument/ovriga-dokument/amr-8123-25-18dec-2025-translation-of-a-decision-in-a-review-case.pdf"], w("Assassination of Olof Palme", "Assassination_of_Olof_Palme")],
 vn="The 1996 accusation, the 2020 closure and the 2025 decision were confirmed. Williamson's denial comes from the note.")
add("The Death of the United Nations Secretary-General, 1961", [
 ("crashed near Ndola, in what is now Zambia, killing all sixteen on board.", "crashed near Ndola, in what is now Zambia. Fifteen of the sixteen on board died in the crash. The last, a security man named Harold Julien, spoke of explosions before he died in hospital days later."),
 ("The United Nations reopened the case in 2015, and its investigator has reported that an attack or threat from another aircraft is plausible, and that the United States and Britain hold intercepted radio traffic they have not fully released.", "The United Nations later reopened the case. Its latest report, in November 2026, gave no final answer. It said an attack or threat from outside remains plausible, as do sabotage and human error, and that the United States, Britain and South Africa had not disclosed all they hold.")],
 v=[["AARC, on the United Nations report of November 2026", "https://aarclibrary.org/2026/11/06/un-dag-hammarskjold-death-investigation-4-november-2026/"], w("1961 Ndola crash", "1961_Ndola_Transair_Sweden_DC-6_crash")],
 vn="The crash, the survivor and the latest findings were confirmed. The 1992 letter comes from the note.")
add("Marseille: Gangsters Paid to Break a Strike, 1947", [
 ("who attacked the picket lines. Strikers were killed, and the strike was broken within a month.", "who attacked the picket lines. A young Communist worker, Vincent Voulant, was killed by the Guerini gang in November 1947. McCoy says other strikers died too, and that the CIA backed the gangs again in a second dock strike in 1950.")],
 v=[w("1947 strikes in France", "1947_strikes_in_France"), w("French Connection", "French_Connection"), ["Alfred McCoy, The Politics of Heroin in Southeast Asia, extract", "https://www.akha.org/content/drugwar/mccoy/05.htm"]],
 vn="The strikes, the killing of Voulant and the CIA's backing of the Corsican gangs were confirmed, the last mainly through McCoy. The weapons and the propaganda team come from the note.")
add("A Proposal to Kill Stalin, 1952", vs="The proposal and its rejection were not found in any outside source that could be opened. They rest on the note.")
add("Moscow: A CIA Officer Caught With Poison, 1977", [
 ("In 1977 the Soviet security service, the KGB, arrested him, and he died after biting the pen.", "In June 1977 the Soviet security service, the KGB, arrested him, and he died after biting the pen."),
 ("Soviet newspapers said the poison", "In June 1978 the Soviet newspaper Izvestia said the poison"),
 ("The United States denied it. No evidence", "The American embassy refused to comment. No evidence")],
 v=[["CIA, on Trigon", "https://www.cia.gov/stories/story/trigon-spies-passing-in-the-night"], ["Washington Post, 13 June 1978", "https://widowspy.com/wp-content/uploads/2020/07/Soviets-Allege-In-Spy-Killing-Americans-Role.pdf"], w("Martha Peterson", "Martha_Peterson")],
 vn="The pen, the death, the arrest on the bridge, the expulsion and the Soviet charge were confirmed. The contents of the package come from the note.")
add("Raoul Wallenberg", [("he saved tens of thousands of Hungarian Jews from deportation", "he saved thousands of Hungarian Jews from deportation")],
 v=[w("Raoul Wallenberg", "Raoul_Wallenberg")], vn="The arrest, the American funding and the Soviet statement of 1957 were confirmed. How he died is still disputed.")
add("The CIA Report Blaming Moscow for the Shooting of the Pope, 1985", [
 ("analysts told the Senate that the report had been written to order and sent to the President without the contrary evidence.", "a former analyst, Melvin Goodman, told the Senate that colleagues had falsified their analysis on orders and that the CIA had no proof of a Bulgarian link.")],
 v=[w("Attempted assassination of Pope John Paul II", "Attempted_assassination_of_Pope_John_Paul_II")],
 vn="The shooting, the acquittal of the main Bulgarian accused in 1986 and Goodman's testimony were confirmed. The other two acquittals and the contents of the report were not rechecked.")
add("Iran: Two Hundred Names Handed to Khomeini, 1983", [
 ("The CIA passed the list to Khomeini's government. In 1983 Iran arrested the party's leaders, banned the party, and executed about 200 people.", "Britain shared the list with the CIA, and it was passed to Khomeini's government. In 1983 Iran arrested more than a thousand party members, banned the party, and executed as many as 200 people."),
 ("Put simply, the CIA gave a hostile government a list of people, and that government killed about 200 of them.", "Put simply, Britain and the CIA gave a hostile government a list of names, and that government went on to kill as many as 200 people.")],
 v=[["Daily Maverick, 2020, from British files", "https://www.dailymaverick.co.za/article/2020-01-21-how-britain-helped-irans-islamic-regime-destroy-the-left-wing-opposition/"], w("Vladimir Kuzichkin", "Vladimir_Kuzichkin"), w("Tudeh Party of Iran", "Tudeh_Party_of_Iran")],
 vn="The defection, the passing of the list, the arrests and the toll were confirmed. The Tower Commission's text was not rechecked, and no source shows that everyone executed was on the list.")
add("Egypt and Canada: Hassan al-Turabi Accuses the CIA, 1992", [
 ("On 25 May 1992, at Ottawa airport", "In late May 1992, at Ottawa airport"),
 ("by a Sudanese exile trained in karate. He spent weeks in hospital.", "by Hashim Bedreddin Mohammed, a Sudanese exile and karate champion. He spent four weeks in hospital."),
 ("Canadian police treated it as the act of one man who opposed the Sudanese government.", "Published accounts describe an attack in anger by a man who opposed the Sudanese government and came across Turabi at the airport.")],
 v=[w("Hassan al-Turabi", "Hassan_al-Turabi")], vn="The attack, the attacker and the injuries were confirmed. Turabi's charge against the CIA comes from the note.")
add("The Killing of Gerald Bull, 1990", [
 ("Israeli intelligence officials told reporters that Israel was responsible. And Bull's colleague", "Senior Israeli intelligence officials are said to have claimed responsibility. And Bull's colleague"),
 ("probably by Israel, and Britain and America had known about the gun all along.", "probably by Israel, and his colleague said Britain and America had known about the gun for two years.")],
 v=[w("Gerald Bull", "Gerald_Bull"), w("Project Babylon", "Project_Babylon"), ["South China Morning Post on the supergun", "https://scmp.com/article/83136/supergun-never-was"]],
 vn="The killing, the gun and the general suspicion of Israel were confirmed. Cowley's evidence to Parliament and the Israeli claim come from the notes.")
add("The Killing of Fathi Shqaqi, 1995", [
 ("Put simply, Israel killed the head of a Palestinian armed group, and the group said", "Put simply, the head of a Palestinian armed group was shot, almost certainly by Israel, and the group said")],
 v=[["Malta Today on the unsolved case", "https://www.maltatoday.com.mt/news/court_and_police/41401/the_unsolved_murder_of_fathi_shqaqi"], w("Fathi Shaqaqi", "Fathi_Shaqaqi")],
 vn="The date, the place and the gunman's motorcycle were confirmed. The claim about the CIA was found only in the notes.")
add("The Death of Amiram Nir, 1988", [
 ("On 30 November 1988 Nir died when a small hired aircraft crashed in Mexico.", "Nir left his post in March 1987. On 30 November 1988 he died when a small aircraft crashed in Mexico during an emergency landing after its engine failed. One other passenger was killed and two people survived."),
 ("Mexican authorities treated the crash as an accident.", "In 2014 Nir's son said he believed it was murder. The Israeli newspaper Haaretz said there was no proof.")],
 v=[w("Amiram Nir", "Amiram_Nir")], vn="The crash, his role and the later claims were confirmed. The Israeli newspaper report of CIA sabotage comes from the note.")
add("Jack Anderson Lists the CIA's Operations, August 1981", vs="The column itself was not found. The list is as the note gives it.")
add("The Assassination of Rajiv Gandhi, 1991", [
 ("Indian courts convicted members of that group.", "An Indian court sentenced 26 people to death in 1998. The Supreme Court upheld the convictions of seven, and all seven had been released by the end of 2022.")],
 v=[w("Assassination of Rajiv Gandhi", "Assassination_of_Rajiv_Gandhi")],
 vn="The killing, the convictions, the releases and the Jain Commission's 1998 report were confirmed. What the report said about foreign services comes from the notes.")
add("Pakistan: The Crash of President Zia's Plane, 1988", [
 ("Zia, the American ambassador, an American general and several of Pakistan's senior generals were killed.", "All thirty people on board were killed, among them Zia, the American ambassador, an American general and several of Pakistan's senior officers."),
 ("American investigators leaned towards a mechanical fault.", "American officials favoured a mechanical fault, although Air Force investigators at the site are reported to have ruled one out.")],
 v=[w("Death and state funeral of Zia-ul-Haq", "Death_and_state_funeral_of_Zia-ul-Haq"), ["Dawn, 2018, on the inquiry report", "https://dawn.com/news/1427540"]],
 vn="The crash, the dead and the two rival findings were confirmed. The story of the arrested American was found only in the note.")
add("Loosening the Ban After a Failed Coup in Panama, 1989", [
 ("and the leader of the coup was shot.", "and the leader of the coup, Major Moisés Giroldi, was executed with nine others.")],
 v=[w("1989 Panamanian coup attempt", "1989_Panamanian_coup_attempt"), ["Christian Science Monitor, 6 December 1989", "https://csmonitor.com/1989/1206/eholt06.html"], ["Senate record, 23 January 1990", "https://irp.fas.org/congress/1990_cr/s900123-hit.htm"]],
 vn="The coup, Webster's request and the new reading were confirmed. The Monitor credits the new reading to the Justice Department. The Senate committee's agreement and the lawyer's quotation come from the notes.")
add("The Murder of Martin Luther King, 1968", [
 ("that there was probably a conspiracy involving a reward offered by private racists, and that no federal, state or local agency took part.", "that there was probably a conspiracy, and that no federal, state or local agency took part. It also found that the FBI's campaign against King had grossly exceeded the law.")],
 v=[["House Select Committee on Assassinations, summary of findings", "https://www.archives.gov/research/jfk/select-committee-report/summary.html"], w("Assassination of Martin Luther King Jr.", "Assassination_of_Martin_Luther_King_Jr.")],
 vn="The findings and Ray's plea were confirmed. The magazine article comes from the note.")
add("The Assassination of Robert Kennedy, 1968", [
 ("Sirhan has said he cannot remember the shooting.", "At his trial in 1969 Sirhan said he had killed Kennedy \"with 20 years of malice aforethought\". He has since said he cannot remember the shooting."),
 ("a hypnotist who claimed to have worked for the CIA might", "a hypnotist, William Bryan, who is reported to have done research for the CIA, might")],
 v=[w("Assassination of Robert F. Kennedy", "Assassination_of_Robert_F._Kennedy"), w("William Joseph Bryan", "William_Joseph_Bryan")],
 vn="The shooting, the conviction, the trial statement and Bryan's death in 1977 were confirmed. The radio programme comes from the note.")
add("Harry Rositzke: Hardly a Day Without a Dirty Trick", vs="The quotation was not found. His career in secret operations against the Soviet Union was confirmed.", vl=[["Encyclopedia.com, Harry Rositzke", "https://www.encyclopedia.com/arts/educational-magazines/rositzke-harry-august-1911-2002"]])
add("An Online Claim About the Middle East, 1998", [
 ("In the 1990s, after Israel and the Palestinians signed a peace agreement, the CIA openly trained Palestinian security forces.", "The New York Times reported in March 1998 that the CIA had been training Palestinian security forces since mid-1996, after Israel and the Palestinians signed a peace agreement, and that Israel knew.")],
 v=[["Jewish Telegraphic Agency, 6 March 1998, citing the New York Times", "https://www.jta.org/archive/the-cia-has-been-training-security-forces-of"]],
 vn="The training was confirmed. The claim about political killings was not.")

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
one("""(gx.v ? 'Checked against outside sources on 28 November 2026: ' +""", """(gx.v ? 'Checked against outside sources on ' + (gx.vd || '28 November 2026') + ': ' +""")
one("""gx.vo ? 'This text describes the notes themselves.""", """gx.vs ? 'Outside sources were looked for on ' + gx.vd + '. ' + esc(gx.vs) + (gx.vl ? ' ' + gx.vl.map((v) => '<a href="' + v[1] + '" target="_blank" rel="noopener">' + esc(v[0]) + '</a>').join("; ") + '.' : '') : gx.vo ? 'This text describes the notes themselves.""")
nx = list(by.values()); c = lambda f: sum(f in o for o in nx)
v, vs, vo = c('v'), c('vs'), c('vo'); un = len(nx) - v - vs - vo
one("The explanations were written from the notes and general knowledge and have not been checked source by source.",
 "The explanations were written from the notes and general knowledge and are being checked in rounds, event by event. By 29 December 2026, %d of the 368 had been checked against outside sources, with links and a line on what was and was not confirmed. For %d more, outside sources were looked for and the central claim was found in none. Another %d describe the notes themselves and have no outside event to check. The other %d are not yet checked, and each box says which kind it is." % (v, vs, vo, un))
open(p, 'w', encoding='utf-8').write(h)
print('checked', v, 'sought, not found', vs, 'note-only', vo, 'unchecked', un)
