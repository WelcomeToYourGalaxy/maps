#!/usr/bin/env python3
"""Verification round, 29 December 2026: round 2, 8 explanations on President Kennedy and 32 under Overthrow.
Each item: t = title, sub = [(old, new)] text corrections, then one of
  v  = links for "Checked against outside sources" (vn = note on what was and was not confirmed)
  vs = looked for outside sources, central claim found in none (vl = links for what was confirmed)
  vo = note-only, no outside event to check
vd is the date shown. Entries without vd were checked on 28 November 2026.
Usage: python3 patch_2026-12-29_verification_round_2.py us_interventions.html
"""
import sys, json, re
p = sys.argv[1]; h = open(p, encoding='utf-8').read()
D = "29 December 2026"
W = "https://en.wikipedia.org/wiki/"
def w(name, slug): return ["Wikipedia, " + name, W + slug]
R = []
def add(t, sub=(), **k): R.append((t, sub, k))

HSCA = ["House Select Committee on Assassinations, summary of findings", "https://www.archives.gov/research/jfk/select-committee-report/summary.html"]
CH5 = "https://aarclibrary.org/publib/church/reports/book5/pdf/"
K = "President Kennedy: "
add(K + "Oswald's Trip to Mexico City and What the CIA Knew", [
 ("From 27 September to early October 1963, seven weeks before the assassination,", "From 27 September to 2 October 1963, eight weeks before the assassination,"),
 ("The station reported this to headquarters in early October, with his middle name wrong and a description of a different man.", "The station reported this to headquarters on 8 October, with a description of a different man who had been photographed at the embassy. Headquarters replied with his middle name wrong, as Henry instead of Harvey.")],
 v=[["House committee staff report on Oswald in Mexico City", "https://www.aarclibrary.org/publib/jfk/hsca/lopezrpt_2003/pdf/LopezRpt_2003_4_Reconstruction.pdf"], ["Senate Church Committee, Book V, on the government's response", "https://www.aarclibrary.org/publib/church/reports/book5/pdf/ChurchB5_3_Response.pdf"], HSCA, w("Lee Harvey Oswald", "Lee_Harvey_Oswald")],
 vn="The dates, the cables, the wrong description and the attempt to stop the arrest were confirmed. The House committee found that the CIA was poor at sharing what it had.")
add(K + "The Official Inquiries", [
 ("The FBI's director, the report found, had pressed his agents to close the case quickly on the conclusion that Oswald was the only gunman.", "The FBI, the report found, was ordered by its director and pressed by higher officials to finish quickly, and looked too narrowly at Oswald alone. The report said it had found no evidence that would justify calling the killing a conspiracy.")],
 v=[["Senate Church Committee, Book V, summary and findings", CH5 + "ChurchB5_1_Summary.pdf"], HSCA, w("House Select Committee on Assassinations", "United_States_House_Select_Committee_on_Assassinations"), ["Text of the CIA paper of 1 April 1967", "https://22november1963.org.uk/jfk-assassination-documents/cia-warren-report-critics"]],
 vn="The Senate and House findings, the rejection of the sound recording and the CIA paper were confirmed. The Rockefeller findings, the Johnson recordings and the dismissed employee come from the notes.")
add(K + "Opening the Files, 1992 to 1998", [
 ("The released pages contained no proof of a plot. They did show", "The board drew no conclusion about who killed Kennedy. The released pages did show")],
 v=[["Final report of the review board, recommendations", "https://sgp.fas.org/advisory/arrb98/part12.htm"], ["Final report of the review board, full text", "https://www.archives.gov/files/research/jfk/review-board/report/arrb-final-report.txt"], w("the 1992 records law", "President_John_F._Kennedy_Assassination_Records_Collection_Act_of_1992")],
 vn="The law, the five-member board, the quoted words and the releases from 2017 to 2025 were confirmed. The page counts and the CIA's wish to withhold 10,000 documents come from the notes.")
add(K + "Oliver Stone's Film and the Argument Over Who Did It", [
 ("One poll found 73 per cent of Americans believed there had been a conspiracy.", "One poll found 73 per cent of Americans believed there had been a conspiracy. A Gallup poll of February 1992 put it at 77 per cent.")],
 v=[["Gallup, polls on the Kennedy assassination", "https://news.gallup.com/poll/9751/americans-kennedy-assassination-conspiracy.aspx"], w("JFK (film)", "JFK_(film)")],
 vn="The film, its argument, the criticism and the Gallup figure were confirmed. The 73 per cent poll, the telephone poll and the Johnson remark come from the notes.")
add(K + "Would He Have Left Vietnam?", [
 ("In October 1963 Kennedy approved an order to bring home 1,000", "In October 1963 Kennedy approved plans to bring home 1,000"),
 ("President Johnson signed a new order that continued the commitment,", "President Johnson approved a new order that continued the commitment while keeping the stated aim of withdrawal,")],
 v=[w("National Security Action Memorandum 263", "National_Security_Action_Memorandum_263"), ["Noam Chomsky, September 1992, answering Newman", "https://chomsky.info/199209__/"]],
 vn="The October plan, the November order and the exchange between Newman and Chomsky were confirmed. Prouty's claim comes from the notes.")
add(K + "The Organised-Crime Theory", [
 ("The notes also record doubts about Ragano's story, including where Trafficante was on the day of the supposed confession.", "Ragano gave the date as 13 March 1987, four days before Trafficante died. The notes record doubts about his story, including where Trafficante was that day. Trafficante's daughter rejected it, and Ragano had been convicted of tax evasion.")],
 v=[w("Frank Ragano", "Frank_Ragano"), w("Santo Trafficante Jr.", "Santo_Trafficante_Jr."), ["Review board file of press reports on Ragano", "https://documents3.theblackvault.com/documents/jfkfiles/NARA-Oct2017/ARRB/S-ADM-G/INVESTIG/RAGANO1.WPD.pdf"], HSCA],
 vn="Ragano's claims, the dates and the doubts about him were confirmed. The House committee cleared organised crime as a group but not every member. Its exact words on Marcello and Trafficante were not found in the parts opened.")
add(K + "Jim Garrison and the Trial of Clay Shaw", [
 ("At the trial in 1969 the jury acquitted Shaw in under an hour.", "At the trial in 1969 the jury acquitted Shaw after 54 minutes."),
 ("one of many businessmen who reported on what they saw abroad.", "one of about 150,000 Americans who had told it what they saw abroad."),
 ("One note records that a man was jailed in 1996 for handing Garrison's old files to the federal review board.", "One note says a man was jailed in 1996 for handing Garrison's old files to the federal review board. A press-freedom group's report from the time differs. It says that Gary Raymond, who had worked for the New Orleans prosecutor, was held in contempt of court for giving secret grand jury papers from the case to a reporter.")],
 v=[w("Trial of Clay Shaw", "Trial_of_Clay_Shaw"), w("Clay Shaw", "Clay_Shaw"), w("Jim Garrison", "Jim_Garrison"), ["Reporters Committee for Freedom of the Press, 1996", "https://reporterscommittee.org/1996/reporter-convicted-contempt-article-jfk-assassination-investigation"]],
 vn="The charge, the verdict, Shaw's contact with the CIA and Garrison's death were confirmed. Shaw's diary entry comes from the note.")
add(K + "Individual Claims of CIA Involvement", [
 ("The diary was never produced.", "He said the diary had gone missing. A second one that his mother produced in 1990 was called a crude fabrication by a former CIA officer who examined it."),
 ("The House committee found no support for her story, and Sturgis sued her.", "The House committee looked into her story and called it unreliable. Sturgis was charged in New York with threatening her, and the charges were dropped for lack of evidence."),
 ("sued a magazine that said he was in Dallas that day.", "sued the publisher of a newspaper, The Spotlight, which had linked him to the killing."),
 ("A jury in 1985 nonetheless found for the magazine,", "A jury in 1985 nonetheless found for the newspaper,"),
 ("The record is that a neighbour of Oswald's wife suggested the job.", "The record is that a neighbour of Ruth Paine, with whom Oswald's wife was staying, suggested the job."),
 ("settled a lawsuit with a medical journal that had attacked him.", "won a settlement in 1994 from a medical journal that had attacked him.")],
 v=[["Seattle Times, 6 August 1990, on Ricky White", "https://archive.seattletimes.com/archive/19900806/1086377/man-says-father-was-cia-operative-who-helped-kill-jfk"], ["Texas Monthly on the White story", "https://www.texasmonthly.com/news-politics/i-was-mandarin/"], w("Marita Lorenz", "Marita_Lorenz"), w("E. Howard Hunt", "E._Howard_Hunt"), ["Warren Commission report, chapter 6", "https://www.archives.gov/research/jfk/warren-commission-report/chapter-6"], ["Spartacus Educational on Charles Crenshaw", "https://spartacus-educational.com/JFKcrenshawC.htm"]],
 vn="White's story, Lorenz's story, Hunt's lawsuit, Oswald's job and Crenshaw's settlement were confirmed. Morrow's book was not checked.")

add("Afghanistan Before the Soviet Invasion", [
 ("In 1975 Islamist exiles trained in Pakistan staged", "In July 1975 Islamist exiles helped by Pakistan staged"),
 ("almost six months before the Soviet invasion, knowing it made a Soviet move more likely.", "almost six months before the Soviet invasion, knowing it made a Soviet move more likely. The order allowed 695,000 dollars for propaganda and for supplies such as cash, medicine and radios, not weapons. Some historians doubt that the aid was meant to draw the Soviets in.")],
 v=[["The 1998 Brzezinski interview, translated, with commentary", "https://dgibbs.arizona.edu/content/brzezinski-interview"], w("Operation Cyclone", "Operation_Cyclone"), w("1975 Panjshir Valley uprising", "1975_Panjshir_Valley_uprising")],
 vn="The 1975 rising, the interview and the July 1979 aid were confirmed. No source was found for CIA work in Afghanistan under Nixon.")
add("Argentina: Unions Turned Against Perón, 1955", [
 ("Put simply, the CIA worked to isolate", "Put simply, the note says the CIA worked to isolate")],
 vs="No outside source for a CIA campaign was found. The rivalry between the two federations was confirmed. ATLAS was launched in 1952 and closed after Perón fell.",
 vl=[w("ATLAS", "Agrupaci%C3%B3n_de_Trabajadores_Latinoamericanos_Sindicalistas"), w("Serafino Romualdi", "Serafino_Romualdi")])
add("Bolivia: The Cocaine Coup, 1980", [
 ("The coup was paid for by Bolivia's biggest cocaine trafficker, Roberto Suárez, and organised with help from Argentine military intelligence officers and from Klaus Barbie, a former Gestapo chief living in Bolivia. The new government protected the drug trade so openly that the United States withdrew its ambassador.", "The coup was reportedly paid for by Bolivia's biggest cocaine trafficker, Roberto Suárez, and helped by Argentine military intelligence. Klaus Barbie, a former Gestapo chief living in Bolivia, is said to have recruited foreign gunmen for it. The new government protected the drug trade so openly that other countries shunned it, and the American ambassador had to leave."),
 ("and two men involved said American agencies had let it happen.", "and two men who knew the case said American agencies had let it happen.")],
 v=[w("History of Bolivia, 1964 to 1982", "History_of_Bolivia_(1964%E2%80%931982)"), w("Luis García Meza", "Luis_Garc%C3%ADa_Meza"), w("Roberto Suárez", "Roberto_Su%C3%A1rez_Gom%C3%A9z"), ["American embassy cable on the Argentine role, July 1980", "https://archive.margaretthatcher.org/doc17/800722%20USE%20BA%20tel%20BOLIVIAN%20COUP%20frus1977-80v24%20f514.pdf"], ["A Contracorriente, quoting the embassy's deputy chief", "https://acontracorriente.chass.ncsu.edu/index.php/acontracorriente/article/download/2088/3413/8515"], ["Consortium News on Sánchez Reisse's testimony", "https://consortiumnews.com/1990s/consor24.html"]],
 vn="The coup, the drug money, the Argentine help and the 30-year sentence were confirmed, and so was the fact that Sánchez Reisse made the claim. Levine's account, the Unification Church's part and the CIA's denial come from the notes.")
add("Bolivia: The Change of Generals, 1982", [
 ("In July 1982 the armed forces replaced him with another general,", "On 19 July 1982 the armed forces replaced him with another general, Guido Vildoso,")],
 vs="The Harper's list exists but could not be opened. The usual account is that the generals replaced Torrelio because of the economic crisis and Bolivia's isolation, with no mention of the CIA.",
 vl=[w("Celso Torrelio", "Celso_Torrelio"), ["Harper's, April 1984, title page only", "https://harpers.org/archive/1984/04/black-ops-1963-to-1983"]])
add("Chile: Claims of American Military Help on the Day of the Coup", [
 ("though the CIA knew the coup was coming.", "though the CIA knew the coup was coming. The CIA's own report of 2000 says it did not start the coup, but knew of the plotting, had contacts with some of the plotters and \"probably appeared to condone it\".")],
 v=[["CIA Activities in Chile, September 2000", "https://irp.fas.org/cia/product/chile/"]],
 vn="The CIA's knowledge of the plot and its denial of a part in the coup were confirmed. The Church Committee report could not be opened this time. The pilots, the relay aircraft and the warships come from the notes.")
add("Hungary, 1956: Teams Prepared for an Uprising", [
 ("Some of the broadcasts suggested that Western help would come.", "Some of the broadcasts suggested that Western help would come. Whether any of the CIA's exile teams took part has never been officially confirmed, and the CIA's own histories suggest they did not.")],
 v=[["National Security Archive, CIA histories of Hungary 1956", "https://nsarchive2.gwu.edu/NSAEBB/NSAEBB206/"], ["Pentagon history study on the American response, 2012", "https://nsarchive.gwu.edu/media/22906/ocr"], w("Hungarian Revolution of 1956", "Hungarian_Revolution_of_1956"), w("Radio Free Europe", "Radio_Free_Europe/Radio_Liberty")],
 vn="The broadcasts and the figure of about 2,500 dead were confirmed. Truscott's part in stopping further risings comes from the notes.")
add("Egypt: The Publisher Convicted of Spying for the CIA", [
 ("In 1965 Egyptian security arrested him at a meeting with a CIA officer from the American embassy.", "In July 1965 Egyptian security arrested him in Alexandria while he was having lunch with Bruce Odell, a CIA officer at the American embassy. Odell was held briefly and released."),
 ("Anwar Sadat, freed him in 1974.", "Anwar Sadat, freed him in 1974 after nine years in prison.")],
 v=[["American embassy telegram, 22 July 1965", "https://history.state.gov/historicaldocuments/frus1964-68v18/d228"], ["Cairo Review on Mustafa Amin", "https://www.thecairoreview.com/midan/mustafa-amin-legacy-revived/"], w("Mustafa Amin", "Mustafa_Amin")],
 vn="The arrest, the CIA officer, the life sentence and the release were confirmed. Amin's defence was not found in the sources opened, and the plan to bring Nasser down comes from the note.")
add("Spain: Money for Basque Exiles Against Franco",
 vs="No outside source for the payments was found. A Spanish study of the Basque exile Jesús de Galíndez says he worked for American intelligence services, but finds no document linking him to the CIA. The 1953 bases agreement was confirmed.",
 vl=[["Trocadero, study of Galíndez, in Spanish", "https://revistas.uca.es/index.php/trocadero/article/download/4101/3834/15107"], w("Pact of Madrid", "Pact_of_Madrid")])
add("Ethiopia: Aid to the Government's Opponents, 1980s", [
 ("The payments to the exile group, and the arrest and later release of a CIA officer in Addis Ababa, were reported by the Washington Post journalist Bob Woodward.", "The payments to the exile group are described in outside accounts, which say President Reagan approved a \"non-lethal\" campaign in 1981. The arrest is confirmed too. Timothy Wells, a CIA officer posing as a commercial officer, was seized in Addis Ababa in December 1983, beaten and held for about five weeks. He was freed in February 1984 after an American envoy came for him."),
 ("the CIA paid and armed groups working against its government.", "the CIA paid a group working against its government, and the notes say it armed others.")],
 v=[["Middle East Report, 1987", "https://merip.org/1987/03/ethiopias-contras/"], ["Tim Weiner, Legacy of Ashes, chapter on the case", "https://erenow.org/common/legacy-of-ashes-the-history-of-the-cia/42.php"]],
 vn="The yearly payments and the arrest were confirmed. No source was found for arms to the Eritreans or help to the Oromo.")
add("Britain: The Plot Against Harold Wilson", [
 ("believed on the word of a Soviet defector that Wilson was a Soviet agent, and passed the suspicion to Britain's security service, MI5.", "is reported to have told Britain's security service, MI5, that Wilson was a Soviet agent. The source was probably a Soviet defector. MI5 looked into the claim and found it false."),
 ("The government of the day said an inquiry had found no plot. A former head of the civil service later said that a few MI5 officers had spread damaging stories about Wilson.", "The government of the day said an inquiry had found no plot. In 1988 Wright himself cut the number of plotters to eight or nine at most, and often three, and called his book unreliable. Lord Hunt, a former head of the Cabinet Office, later said that \"a few, a very few, malcontents in MI5\" had spread damaging stories about the Labour government."),
 ("Put simply, a CIA chief decided Britain's prime minister was a Soviet spy, and some British security officers then tried to push him out.", "Put simply, a CIA chief wrongly decided Britain's prime minister was a Soviet spy, and a few British security officers spread stories against him, but a wider plot has not been proved.")],
 v=[["MI5, \"The Wilson Plot\"", "https://www.mi5.gov.uk/the-wilson-plot"], w("Harold Wilson plot allegations", "Harold_Wilson_plot_allegations"), ["Powerbase, quoting Lord Hunt", "https://powerbase.info/index.php/John_Hunt,_Baron_Hunt_of_Tanworth"]],
 vn="Wright's claim, his later retreat, the official denial and Lord Hunt's words were confirmed. Angleton's warning rests on Wright's book.")
add("Ghana: The Tugboat Full of Weapons, 1986", [
 ("In March 1986 the Brazilian navy stopped a tugboat off its coast and found six tons of weapons", "In March 1986 Brazilian federal police searched a tugboat, the Nobistor, near Rio de Janeiro and found six tons of weapons"),
 ("Brazil jailed them, and several escaped.", "Brazil sentenced them to four or five years in prison, and four of them escaped in December 1986."),
 ("The United States denied any part in it.", "The CIA denied any part in it and called the men's story ridiculous. The State Department said it had no information on them."),
 ("Put simply, eight Americans were caught at sea with a boatload of guns on their way to overthrow Ghana's ruler, and Washington said it had nothing to do with it.", "Put simply, eight Americans were caught in Brazil with a boatload of guns on their way to overthrow Ghana's ruler, and the CIA said it had nothing to do with it.")],
 v=[["San Jose Mercury News, June 1986, reprinted", "https://thevelvetrocket.com/2009/07/03/godfrey-osei-and-the-ghana-coup/"], ["Newspaper report on the escape, reprinted", "https://thevelvetrocket.com/2009/07/08/godfrey-osei-and-the-ghana-coup-chapter-3/"], ["Soldier of Fortune on the Nobistor", "https://sofmag.com/?p=137300"]],
 vn="The boat, the arms, the plan, the sentences and the escape were confirmed. The CIA payments reported in 1983, the training in Alabama and the 1988 Senate report come from the notes.")
add("The Gambia: An Officer Who Fled With the Money, 1995", [
 ("fled to Senegal in 1995.", "fled to Senegal in 1995. Jallow says he resigned that October because he had no choice but to leave.")],
 v=[["The Standard, Gambia, on Jallow's account", "https://standard.gm/capt-jallow-says-jammeh-threatened-him-with-death-over-us35m-loan"], ["The Fatu Network, a former minister's testimony on the money", "https://fatunetwork.net/former-captain-ebou-jallow-absconded-3-million-dollars-lamin-kaba-bajo-tells-commission"], w("1994 Gambian coup", "1994_Gambian_coup_d%27%C3%A9tat")],
 vn="His departure and the charge about three million dollars were confirmed. The closeness to the American embassy and the flight to Senegal were found only in the note. One witness said he went to the United States.")
add("Honduras: The Removal of General López Reyes, 1986", [
 ("In early 1986 his fellow officers forced him to resign.", "At the start of February 1986 he resigned. He gave tiredness and personal problems as the reason, but a Honduran newspaper said his fellow commanders had thrown him out.")],
 v=[["Envío, 1986, in Spanish", "https://www.revistaenvio.org/articulo/3502"], w("Walter López Reyes", "Walter_L%C3%B3pez_Reyes")],
 vn="The resignation and the pressure from fellow officers were confirmed. The CIA's part was found only in the note. A press clipping headed \"CIA role seen in general's fall\" is listed in the CIA's online library, but it could not be opened.")
add("India: The Charge That the CIA Backed Sikh Separatists", [
 ("India was then close to the Soviet Union, and Pakistan was the CIA's partner in the Afghan war.", "India was then close to the Soviet Union, and Pakistan was the CIA's partner in the Afghan war. Files brought out later by a former KGB archivist, Vasili Mitrokhin, say the KGB worked to plant this very idea. From 1981 it passed the Indian government forged papers about Pakistani help for the separatists. In 1984 Vice-President Bush told India's intelligence chief that the charge against the CIA was \"completely contrary to the fact\"."),
 ("and the note says they showed little proof.", "but they showed little proof, and Soviet files later showed that the KGB had helped spread the story.")],
 v=[["Paper quoting Andrew and Mitrokhin on the KGB forgeries", "https://sikhheritageeducation.com/wp-content/uploads/2025/01/KGB-Sikhs-and-India.pdf"], ["University of Nottingham, study of the CIA and India", "https://nottingham-repository.worktribe.com/OutputFile/722237"], w("Assassination of Indira Gandhi", "Assassination_of_Indira_Gandhi")],
 vn="The Indian charge, the American denial and the KGB's forgeries were confirmed. The account of the forgeries was read in a paper that quotes the book, not in the book itself.")
add("Iran: Did Khomeini Accept American Help in 1978?", [
 ("Put simply, one scholar said", "Put simply, the note says one scholar believed")],
 vs="Cottam's statement was not found in any outside source. His CIA service from 1953 to 1958 and Khomeini's message of 27 January 1979 about oil and the army were confirmed.",
 vl=[w("Jimmy Carter's engagement with Ruhollah Khomeini", "Jimmy_Carter%27s_engagement_with_Ruhollah_Khomeini"), w("Richard Cottam", "Richard_Cottam")])
add("Iran After 1979: Paying the Exiles", [
 ("among them one in Paris that received 100,000 dollars a month,", "among them one in Paris, led by the former prime minister Ali Amini, that received 100,000 dollars a month,"),
 ("In September 1986 it supplied a miniature transmitter with which the late Shah's son briefly broke into Iranian television.", "On 5 September 1986 it broke into Iranian television for eleven minutes with a speech by the late Shah's son.")],
 v=[w("Front for the Liberation of Iran", "Front_for_the_Liberation_of_Iran"), w("CIA activities in Iraq", "CIA_activities_in_Iraq")],
 vn="The monthly payment, the radio station in Egypt, the television broadcast and the intelligence for Iraq were confirmed. The armed bands in Turkey and the New York Times report come from the notes.")
add("Iraq: Officers Executed After a Failed Plot, 1995", [
 ("President Bush signed an order that year directing the CIA to create the conditions for a coup,", "President Bush signed an order directing the CIA to create the conditions for his removal,"),
 ("and more than a hundred officers were arrested and many killed.", "hundreds of people were arrested and dozens or more were executed."),
 ("Put simply, Iraqi officers who plotted against Saddam Hussein were caught and shot,", "Put simply, a news agency reported that Iraqi officers who plotted against Saddam Hussein were caught and shot,")],
 vs="The January 1995 report was not found. Amnesty International recorded executions of officers accused of coup attempts in October and November 1994, which may be the same affair. The American order and the 1996 attempt were confirmed.",
 vl=[["Amnesty International Report 1995, Iraq", "https://www.refworld.org/node/34628"], ["Associated Press, 12 August 1996", "https://reliefweb.int/report/iraq/iraq-has-executed-dozens-army-officers-after-failed-coup-attempt-dissidents-say"], w("1996 Iraqi coup attempt", "1996_Iraqi_coup_attempt"), ["Military Strategy Magazine on the CIA plots", "https://www.militarystrategymagazine.com/article/strategy-and-the-use-of-covert-operations-the-failed-attempts-to-overthrow-saddam-hussein/"]])
add("Iran-Contra: A Promise About Hussein", [
 ("The record of the Iran-Contra hearings shows the demand concerned", "The official reports on Iran-Contra show the demand concerned"),
 ("North's negotiators told the Iranians the United States agreed that Saddam Hussein should go.", "In October 1986 North told the Iranians that President Reagan agreed Saddam Hussein \"must go\". Reagan had not approved this, and he later called North's account an \"absolute fiction\"."),
 ("told Iran they agreed Iraq's ruler should be removed.", "told Iran, without the President's approval, that Iraq's ruler should be removed.")],
 v=[["Excerpts from the Tower Commission report", "https://www.presidency.ucsb.edu/documents/excerpts-from-the-tower-commission-report"], ["New York Review of Books, 22 October 1987", "https://www.nybooks.com/articles/1987/10/22/the-fall-of-an-american-junta/"]],
 vn="The promise, its maker and Reagan's denial were confirmed.")
add("Syria, 1949: The First Coup", [
 ("Within weeks Za'im approved the pipeline and opened talks with Israel.", "Za'im soon approved the pipeline, and on 20 July 1949 Syria signed the armistice with Israel."),
 ("Copeland's account is boastful, and historians disagree about how much the Americans steered Za'im and how much they simply encouraged him. Declassified State Department cables confirm the meetings.", "Copeland's account is boastful and changed between his books, and he later said it was Za'im's \"show all the way\". Za'im had been thinking of a coup since 1947. Historians disagree about how much the Americans steered him and how much they simply encouraged him. Declassified records confirm Meade's meetings with him.")],
 v=[w("March 1949 Syrian coup", "March_1949_Syrian_coup_d%27%C3%A9tat"), w("CIA activities in Syria", "CIA_activities_in_Syria"), ["Time, 2017, on the 1949 coup", "https://time.com/4735438/america-syria-war-coup-history/"]],
 vn="The coup, Meade's meetings, the pipeline, the armistice and Za'im's death were confirmed. The detail about buildings and lists of politicians comes from the notes.")
add("Italy: Prince Borghese's Coup Attempt, 1970", [
 ("Italian investigators later found that the American embassy knew of the plan in advance. No proof of CIA direction has been produced.", "American records show that the embassy heard of the plan that summer. The ambassador, Graham Martin, passed the news to Italian intelligence and meant to let Borghese know that the United States would not back him. Several plotters were convicted in 1978, but an appeal court acquitted all 46 defendants in 1984. No proof of CIA direction has been produced.")],
 v=[["American embassy telegram on the plan, 1970", "https://history.state.gov/historicaldocuments/frus1969-76v41/d196"], ["American embassy telegram after the attempt, 1971", "https://history.state.gov/historicaldocuments/frus1969-76v41/d209"], w("Golpe Borghese", "Golpe_Borghese")],
 vn="The attempt, its end, Borghese's flight and the embassy's knowledge were confirmed. The participant's claim about the CIA comes from the note.")
add("Italy: Edgardo Sogno and the \"White Coup\", 1974", [
 ("He was arrested in 1976 and later cleared. In a memoir published around the time of his death in 2000 he admitted the plan was real and said he had told the CIA's Rome station about it.", "He was arrested in May 1976, held for some six weeks and cleared in 1978. In memoirs published in 1998 he said he had told the CIA's station chief in Rome about the plan in July 1974, and that the answer was that the United States would support any move to keep the Communists out. In a book that came out in 2000, just after his death, he admitted the plan was real.")],
 v=[w("White Coup", "White_Coup")],
 vn="The plan, the arrest, the acquittal and Sogno's own statements were confirmed. What he said about the CIA rests on his word alone. The magazine article comes from the note.")
add("South Korea: A Former Station Chief on the CIA and the Park Dictatorship", [
 ("Gregg has said elsewhere that he protested to Park's government over the kidnapping of the opposition leader Kim Dae-jung in 1973 and over a death under torture.", "In a long interview about his career, Gregg said that South Korea's secret police had kidnapped the opposition leader Kim Dae-jung in 1973. He also said that he protested to the head of Park's guard after a professor died under torture, although his CIA superior had told him to leave the matter alone."),
 ("Put simply, a former CIA chief in South Korea said the agency could have removed the country's dictator, and the note does not say why it did not.", "Put simply, the note says a former CIA chief in South Korea claimed the agency could have removed the country's dictator, and that claim has not been found anywhere else.")],
 vs="The article was not found, and Gregg's recorded interview says nothing about overthrowing Park in the parts read. His posting and his protest were confirmed.",
 vl=[["Gregg's interview for the diplomatic oral history project", "https://www.adst.org/OH%20TOCs/Gregg,%20Donald%20P.toc.pdf"], w("Donald P. Gregg", "Donald_P._Gregg")])
add("Liberia: The Failed Coup Against Samuel Doe, 1985", [
 ("Doe's troops killed him and then killed hundreds of people from his ethnic group.", "Doe's troops killed him and then killed large numbers of civilians and soldiers, mostly from the Gio and Mano peoples. Estimates run from 400 to more than 2,000."),
 ("The United States denied backing it and continued its aid to Doe.", "The United States denied backing it. The Reagan administration wanted to keep up its aid to Doe, but Congress pressed against it and the sums fell sharply.")],
 v=[["Human Rights Watch, 1990", "https://www.hrw.org/reports/1990/liberia2/"], ["The Nation on the 1985 election", "https://www.thenation.com/article/archive/how-liberia-held-free-elections/tnamp/"], ["Africa Policy Information Center, 1995", "https://www.africa.upenn.edu/Urgent_Action/APIC_libra.html"], ["GlobalSecurity on the coup attempt", "https://www.globalsecurity.org/military//world/war/liberia-1985.htm"]],
 vn="The aid, the election, the invasion and the killings were confirmed. American backing for the attempt, the American denial, the radio station and Israel's help were found only in the note or not at all.")
add("Liberia: An Offer to Fly Doe Out, 1990", [
 ("American warships with 2,000 Marines waited offshore but did not intervene.", "American warships with about 2,300 Marines waited offshore, ready to rescue civilians, but did not step into the war."),
 ("In September 1990 a rebel faction captured him", "On 9 September 1990 a rebel faction captured him")],
 v=[["US Marine Corps history, On Mamba Station", "https://www.usmcu.edu/Portals/218/On%20Mamba%20Station%20--%20U.S.%20Marines%20in%20West%20Africa,%201990-2003%20PCN%2019000413300.pdf"], w("Samuel Doe", "Samuel_Doe")],
 vn="The offer, Doe's refusal, the Marines and his death were confirmed.")
add("Liberia: Two Americans Charged With Plotting to Kill Doe", vs="No outside source for the charges was found, and the note gives no names or date to search with.")
add("Morocco: The Sultan, the Unions and the CIA", [
 ("That fits the record: the United States wanted the French empire in North Africa replaced by friendly independent governments.", "Part of that fits the record. Irving Brown, the American unions' man in Europe, who worked with the CIA, trained the Moroccans who founded the country's union federation in 1955. A historian of the unions says the CIA probably helped pay for this but did not decide how they acted."),
 ("Put simply, the CIA used labour unions to help Morocco's king against the French, and two", "Put simply, the CIA probably helped Morocco's new labour unions in the fight against French rule, and two")],
 v=[["Middle East Report, 1984, on Moroccan unions", "https://merip.org/1984/09/trade-unions-and-moroccan-politics/"], w("Irving Brown", "Irving_Brown"), w("Mohammed V of Morocco", "Mohammed_V_of_Morocco")],
 vn="The dates of his exile and return, and the American help to the unions, were confirmed. The claim that the CIA later turned the unions against the king was found only in the note.")
add("Mali: The Coup Against Modibo Keïta, 1968", [
 ("and was convicted in 1992 of lying to Congress in the Iran-Contra affair.", "and was convicted in 1992 of lying to Congress in the Iran-Contra affair, then pardoned by President Bush two weeks later."),
 ("The claim about Mali comes from a biographical sketch of him and has not been documented.", "The claim about Mali comes from a biographical sketch of him and has not been documented. A published account of the coup says no foreign power supported it, and that even France's chief adviser on Africa was surprised.")],
 v=[w("1968 Malian coup", "1968_Malian_coup_d%27%C3%A9tat"), w("Clair George", "Clair_George")],
 vn="The coup, Keïta's death, George's posting to Mali, his conviction and his pardon were confirmed. No source was found for a CIA part in the coup.")
add("New Zealand: The Nuclear Ban and the Loans Affair, 1984 to 1987", [
 ("negotiating a loan of hundreds of millions of dollars through middlemen in Hawaii, without authority.", "negotiating a loan of about 600 million New Zealand dollars through middlemen they met in Hawaii, without authority."),
 ("An official inquiry blamed poor judgement by the officials.", "An official inquiry found \"considerable chaos\" in the department, and said some ministers had known of the talks and not stopped them. The loan was never raised.")],
 v=[w("Māori loan affair", "M%C4%81ori_loan_affair"), ["Otago Daily Times on the affair", "https://www.odt.co.nz/lifestyle/magazine/nukes-spies-and-loan"], w("New Zealand nuclear-free zone", "New_Zealand_nuclear-free_zone")],
 vn="The ban, the American response, the loan talks and the inquiry were confirmed. The CIA link was a claim by a television programme in 1987 and by later writers, and no document for it was found.")
add("Oman: The Palace Coup of 1970", [
 ("overthrew him with the help of British officers. The old sultan was flown to London.", "overthrew him in a coup planned with British officials and approved by the British prime minister, Edward Heath. Britain denied its part for about forty years. The old sultan was wounded, signed away his throne and was flown to London."),
 ("was at the centre of the plan and became", "was close to the plan and became"),
 ("and the officer who arranged it became a contact for American intelligence.", "and the note says an officer involved later became a contact for American intelligence.")],
 v=[w("1970 Omani coup", "1970_Omani_coup_d%27%C3%A9tat"), w("Timothy Landon", "Timothy_Landon")],
 vn="The coup, Britain's part, and Landon's friendship with Qaboos and his wealth were confirmed. The American link was found only in the note.")
add("The Philippines: Marcos Blames the United States, 1986", [
 (" Reporters at the time also wrote that rebel helicopters landed at Clark and were refuelled there.", ""),
 ("On 25 February American helicopters flew Marcos out of the palace,", "On the evening of 25 February American helicopters flew Marcos out of the palace to Clark,"),
 ("the Americans who had long backed him helped the rebels and then flew him away.", "the Americans who had long backed him flew him away, and he then accused them of helping the rebels.")],
 vs="No outside source for the refuelling and arming of rebel helicopters at Clark was found, and Marcos's complaint was not found outside the note. A sentence repeating the claim was taken out. The election, the revolt and the flight from the palace were confirmed.",
 vl=[["Philippine Daily Inquirer on Clark's part in the revolt", "https://newsinfo.inquirer.net/768248/little-known-book-bares-us-clark-role-in-revolt/amp"], ["Philippine Daily Inquirer, 24 February 1986 hour by hour", "https://newsinfo.inquirer.net/580163/timeline-feb-24-1986-day-three"], w("People Power Revolution", "People_Power_Revolution")])
add("Poland: The Colonel Who Gave the CIA the Plans for Martial Law", [
 ("The United States had known the plan in detail and did not warn them.", "The United States had known the plan in detail and did not warn them. An article in the CIA's own journal argues that Washington could not tell whether or when the plan would be used.")],
 v=[["CIA, Studies in Intelligence, on Kukliński", "https://www.cia.gov/resources/csi/static/vilification-vindication-colonel-kuklinski.pdf"], w("Ryszard Kukliński", "Ryszard_Kukli%C5%84ski")],
 vn="His work for the CIA from 1972, his escape on 8 November 1981 and the lack of a warning were confirmed.")
add("Poland: Reagan, the CIA and the Pope", v=[["Time, 1992, \"The Holy Alliance\", page 10", "https://content.time.com/time/subscriber/article/0,33009,974931-10,00.html"], ["Time, 1992, \"The Holy Alliance\", page 6", "https://content.time.com/time/subscriber/article/0,33009,974931-6,00.html"], ["Law and Liberty, review of A Covert Action by Seth Jones", "https://lawliberty.org/?p=8507"]],
 vn="The article, the smuggling through church and labour channels, and the sum of about 20 million dollars were confirmed.")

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
one("By 29 December 2026, 48 of the 368 had been checked against outside sources, with links and a line on what was and was not confirmed. For 7 more,",
 "By 29 December 2026, %d of the 368 had been checked against outside sources, with links and a line on what was and was not confirmed. For %d more," % (v, vs))
one("The other 306 are not yet checked", "The other %d are not yet checked" % un)
assert vo == 7
open(p, 'w', encoding='utf-8').write(h)
print('checked', v, 'sought, not found', vs, 'note-only', vo, 'unchecked', un)
