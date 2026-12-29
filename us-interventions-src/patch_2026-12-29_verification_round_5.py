#!/usr/bin/env python3
"""Verification round, 29 December 2026: round 5, 40 explanations: the rest of Elections from Indonesia, the Endowment, and Israel up to satellite pictures.
Each item: t = title, sub = [(old, new)] text corrections, then one of
  v  = links for "Checked against outside sources" (vn = note on what was and was not confirmed)
  vs = looked for outside sources, central claim found in none (vl = links for what was confirmed)
  vo = note-only, no outside event to check
vd is the date shown. Entries without vd were checked on 28 November 2026.
Usage: python3 patch_2026-12-29_verification_round_5.py us_interventions.html
"""
import sys, json, re
p = sys.argv[1]; h = open(p, encoding='utf-8').read()
D = "29 December 2026"
W = "https://en.wikipedia.org/wiki/"
def w(name, slug): return ["Wikipedia, " + name, W + slug]
R = []
def add(t, sub=(), **k): R.append((t, sub, k))

NED = ["The Endowment's own timeline of its grants", "https://webdoc.sub.gwdg.de/ebook/p/2005/NED/www.ned.org/about/nedTimeline.html"]
WEIGEL = ["George Weigel, 1993, a defence of the Endowment", "https://eppc.org/publications/challenging-the-disinformationmisinformation-campaign/"]
def frus(name, path): return ["State Department, Foreign Relations series, " + name, "https://history.state.gov/historicaldocuments/" + path]
add("Indonesia: A Million Dollars for One Party, 1955",
 v=[["William Blum, Killing Hope, chapter on Indonesia", "https://williamblum.org/chapters/killing-hope/indonesia"], w("1955 Indonesian legislative election", "1955_Indonesian_legislative_election")],
 vn="The million dollars, Smith's memoir as its source and the election results were confirmed. The exchange of the money in Hong Kong comes from the notes.")
add("The Philippines: Choosing Candidates, 1953 to 1961",
 v=[["Philippine Center for Investigative Journalism, With a Little Help From U.S. Friends", "https://old.pcij.org/stories/with-a-little-help-from-u-s-friends/"], w("CIA activities in the Philippines", "CIA_activities_in_the_Philippines")],
 vn="Lansdale's part in the 1953 campaign, the CIA's hand in setting up NAMFREL, Smith's list of Senate candidates and the money for Macapagal were confirmed. The outside account puts Smith's fund at 200,000 dollars, not 250,000. The black market exchange comes from the notes.")
add("The Philippines: The Elections of 1984 and 1986",
 v=[["Rappler, How the United States derailed Philippine history in 1986", "https://www.rappler.com/voices/thought-leaders/analysis-how-united-states-derailed-philippine-history-1986"], ["National Democratic Institute on the 1986 observers", "https://www.ndi.org/node/26953"], w("1986 Philippine presidential election", "1986_Philippine_presidential_election")],
 vn="The senator's visit, the American money for NAMFREL and Radio Veritas, NAMFREL's count, the observers and the helicopters were confirmed. Casey's three days with Marcos and the National Security Council paper come from the notes.")
add("El Salvador: Paying for Duarte's Election, 1982 and 1984",
 v=[w("Salvadoran Civil War", "Salvadoran_Civil_War"), w("1984 Salvadoran presidential election", "1984_Salvadoran_presidential_election")],
 vn="The two million dollars for Duarte's campaign, the exclusion of the left and Duarte's win were confirmed. The outside account adds that the CIA put another ten million dollars into running the election as a whole. How the two million was divided, and what the senators said, come from the notes.")
add("Nicaragua: The Election of 1984 and Arturo Cruz",
 v=[w("Arturo Cruz", "Arturo_Cruz"), ["FAIR on press coverage of the 1984 election", "https://fair.org/index.php?p=2479"], w("1984 Nicaraguan general election", "1984_Nicaraguan_general_election")],
 vn="Cruz's admission that he was paid by the CIA, his withdrawal, the officials' remarks that he was never meant to stay in the race, the 67 per cent and the favourable view of foreign observers were confirmed. The offer of money to another party comes from the notes.")
add("Nicaragua: The Election of 1990", [
 ("One note says the CIA separately spent five million dollars on \"housekeeping\" for the opposition.", "Newsweek reported that the CIA separately spent five million dollars on the opposition, which one note calls \"housekeeping\" money. Another account says the CIA secretly paid close to 500,000 dollars to help about a hundred Nicaraguans living abroad go home.")],
 v=[w("1990 Nicaraguan general election", "1990_Nicaraguan_general_election"), w("Violeta Chamorro", "Violeta_Chamorro"), ["Christian Science Monitor, February 1990, on American interference", "https://csmonitor.com/1990/0214/emark.html"], NED],
 vn="The nine million dollars, the Endowment's help to the fourteen parties, the promise to lift the embargo and the press report of CIA money were confirmed. The full list of grants was not checked line by line.")
add("Chile: The Plebiscite of 1988", [
 ("the United States paid for the campaign that voted him out.", "the United States helped pay for the campaign that voted him out.")],
 v=[["National Security Archive on the 1988 plebiscite", "https://nsarchive2.gwu.edu/NSAEBB/NSAEBB413/"], ["National Democratic Institute on its work in Chile", "https://ndi.org/our-stories/ndi-standing-democracy-over-military-dictatorship-chile-s-1988-presidential-plebiscite"], w("1988 Chilean presidential referendum", "1988_Chilean_presidential_referendum")],
 vn="The million dollars from Congress, the help with voters, polls, media and an independent count, the warnings to the generals and the result were confirmed. The National Security Archive gives a higher total, about 1.6 million dollars.")
add("Panama: The Election of May 1989",
 v=[w("1989 Panamanian general election", "1989_Panamanian_general_election"), w("Operation Acid Gambit, on Kurt Muse", "Operation_Acid_Gambit"), w("1984 Panamanian general election", "1984_Panamanian_general_election"), NED],
 vn="The annulled vote, the beatings, Muse's secret broadcasts and rescue, the swearing-in on an American base, the Endowment's grant to the Civic Crusade and its money for the army's candidate in 1984, about 20,000 dollars, were confirmed. The ten-million-dollar CIA programme comes from the notes.")
add("Haiti: Elections and \"Democracy Programmes,\" 1987 to 1995",
 v=[["Los Angeles Times report read into the Senate record, November 1993", "https://irp.fas.org/congress/1993_cr/s931105-haiti.htm"], ["William Blum, Killing Hope, chapter on Haiti", "https://williamblum.org/chapters/killing-hope/haiti"], w("1987 Haitian general election", "1987_Haitian_general_election"), w("1990–91 Haitian general election", "1990%E2%80%9391_Haitian_general_election")],
 vn="The massacre on election day in 1987, the secret CIA programme, the committee's order to stop it and Aristide's 67 per cent were confirmed. The spending figures for 1990 and the account of the 1995 elections come from the notes.")
add("Eastern Europe: Paying for the First Free Elections, 1989 to 1991",
 v=[NED, ["Congress's auditors, 1991, on aid to Eastern Europe", "https://gao.gov/assets/nsiad-91-110.pdf"], WEIGEL, w("1990 Czechoslovak parliamentary election", "1990_Czechoslovak_parliamentary_election")],
 vn="Grants for Solidarity, Civic Forum, Polish and Hungarian voter training and a survey team in Romania were confirmed. A defender of the Endowment denies that it favoured one party in Czechoslovakia, since Civic Forum was a broad movement that later split. Money for the winning Hungarian party comes from the notes.")
add("Russia: Help for Yeltsin, 1991 to 1996", [
 ("as Time magazine reported that July.", "as Time magazine reported that July. How much they mattered is disputed. One of Yeltsin's own strategists called the report a lie."),
 ("sent campaign experts to make sure Boris Yeltsin stayed in power.", "helped his side prepare for elections, because they wanted Boris Yeltsin to stay in power.")],
 v=[["Congress's auditors, 1996, on democracy aid to Russia", "https://www.gao.gov/assets/nsiad-96-40.pdf"], ["Moscow Times, July 1996, on the American consultants", "https://www.themoscowtimes.com/1996/07/09/report-us-team-aided-yeltsin-win-a321843"], w("Boris Yeltsin's 1996 campaign", "Boris_Yeltsin_1996_presidential_campaign"), w("1993 Russian constitutional referendum", "1993_Russian_constitutional_referendum")],
 vn="The Endowment's money for the Democratic Russia movement, the party training, the 1996 loan and its use for back pay, the consultants and the doubts about the December 1993 count were confirmed. The consultants were hired by Yeltsin's side, not sent by the American government. The television advertisements and the complaint by Russian counterintelligence come from the notes.")
add("Mexico: The Election of 1994 and a Bank's Advice",
 v=[["Multinational Monitor, March 1995, on the Chase memo", "https://multinationalmonitor.org/hyper/issues/1995/03/mm0395_05.html"], ["Carter Center on the 1994 election", "https://www.cartercenter.org/documents/1154.pdf"], NED, w("1994 Mexican general election", "1994_Mexican_general_election")],
 vn="The memo's words, its author Riordan Roett, the bank's rejection of it, the Civic Alliance of about 400 groups and Zedillo's win were confirmed. The Carter Center gives 13,000 volunteers. The 2,500 trained by the Republican institute come from the notes.")
add("Costa Rica: Endowment Money for an Opposition Party, 1986 to 1990", [
 ("and Costa Rica had it.", "and Costa Rica had it. A defender of the Endowment answered that the money went to a research group, one of whose directors later ran for president, and that the project ended in 1989.")],
 v=[WEIGEL, w("Rafael Ángel Calderón Fournier", "Rafael_%C3%81ngel_Calder%C3%B3n_Fournier")],
 vn="The Republican institute's support for the Costa Rican group, its link to a presidential candidate and Calderón's win in 1990 were confirmed. The amount and the criticism in Congress come from the notes.")
add("Paraguay: The Elections After Stroessner, 1989 to 1993",
 v=[w("1989 Paraguayan general election", "1989_Paraguayan_general_election"), w("1993 Paraguayan general election", "1993_Paraguayan_general_election"), ["National Democratic Institute, report before the 1993 election", "https://ndi.org/node/23302"]],
 vn="The two elections, their winners and the American party institute's work there in 1993 were confirmed. The separate grants, including the ink, come from the notes.")
add("Dominica: Money for Eugenia Charles, 1980",
 vs="No outside source was found for CIA money in the 1980 election. Her win over Seraphin and her part in the Grenada invasion were confirmed. So was Bob Woodward's report of American payments to her government, though the linked page speaks of millions of dollars in American money, part of it seen by the CIA as a payoff, and not of 100,000 dollars.",
 vl=[w("Eugenia Charles", "Eugenia_Charles"), w("1980 Dominican general election", "1980_Dominican_general_election")])
add("Guyana: The Election of 1968 and the Voter Lists", [
 ("found that most of the names it sampled did not exist or were not Guyanese;", "found that only 117 of the 551 names it sampled in London were real;"),
 ("Burnham's party won a majority.", "Burnham's party won 30 of the 53 seats. American records published since show that a White House committee approved secret support for the parties opposed to Jagan, including help with the overseas vote. The same records say Burnham padded the lists in Britain \"excessively\", after the Americans had urged him not to overdo it.")],
 v=[frus("memorandum on the 1968 Guyana election", "frus1964-68v32/d439"), ["Odeen Ishmael's history of Guyana on the 1968 fraud", "https://www.guyananews.org/features/postindependence/chapter2.html"], w("1968 Guyanese general election", "1968_Guyanese_general_election")],
 vn="The false names, the overseas vote, the result and the secret American support were confirmed. That Shoup was a CIA front was widely suspected and never proved. The army's handling of the 1973 ballot boxes comes from the notes.")
add("Iran: Money for a Presidential Candidate, 1980", [
 ("He said only a small part of the money reached him.", "He said only a small part of the money reached him. The brothers later gave 290,000 dollars back to the CIA.")],
 v=[w("Cyrus Hashemi", "Cyrus_Hashemi"), w("Ahmad Madani", "Ahmad_Madani"), w("1980 Iranian presidential election", "1980_Iranian_presidential_election")],
 vn="The 500,000 dollars, paid in January 1980, the money returned, and Madani's second place with 15.7 per cent were confirmed. The Senate report itself was not opened.")
add("Mauritius: Support for the Prime Minister, 1982", [
 ("His party lost every directly elected seat.", "His party lost every directly elected seat, and was left with two seats given under a rule that balances the communities in parliament.")],
 vs="No outside source was found for CIA money to Ramgoolam. The election result was confirmed.",
 vl=[w("1982 Mauritian general election", "1982_Mauritian_general_election")])
add("Namibia: South Africa and the Independence Election, 1989",
 v=[["Time, 1991, South Africa: Crisis of Confidence", "https://content.time.com/time/subscriber/article/0,33009,973542-1,00.html"], w("1989 Namibian parliamentary election", "1989_Namibian_parliamentary_election")],
 vn="The foreign minister's admission, a sum of more than 36 million American dollars (about 100 million rand), the support for at least seven parties and the 57 per cent were confirmed. The minutes on intimidation and armed groups come from the note.")
add("South Africa: Secret State Money for Inkatha, 1991",
 v=[["Time, 1991, South Africa: Crisis of Confidence", "https://content.time.com/time/subscriber/article/0,33009,973542-1,00.html"], ["Mail & Guardian, 2010, How Buthelezi's cover was blown", "https://mg.co.za/article/2010-04-21-inkathagate-how-buthelezis-cover-was-blown/"]],
 vn="The story of 19 July 1991, the police payments, the money for the union, and the damage to two ministers' careers were confirmed. The government admitted to at least 600,000 American dollars. The foreign minister's approval of one payment comes from the note.")
add("New Zealand: The Election of 1975",
 v=[w("1975 New Zealand general election", "1975_New_Zealand_general_election")],
 vn="The result and the advertisement, made by the American studio Hanna-Barbera for the National Party's agency, were confirmed. No outside source was found for a CIA role.")
add("Canada: A Claim About British Columbia, 1975", [
 ("The source is unnamed and the claim has not been supported.", "The source is unnamed and the claim has not been supported. In 1982 a Canadian member of parliament, Svend Robinson, made a different accusation, that the CIA had passed money to politicians it liked in several provinces, British Columbia among them, between 1970 and 1976.")],
 vs="No outside source was found for CIA agents in the provincial civil service. The election and Robinson's separate accusation were confirmed, but the accusation was not proved.",
 vl=[w("1975 British Columbia general election", "1975_British_Columbia_general_election"), w("CIA activities in Canada", "CIA_activities_in_Canada")])
add("East Germany: An Offer of Free Elections, 1951", [
 ("proposed free elections across all of Germany as a step towards reunification,", "proposed a joint conference of East and West Germans to arrange free elections across the whole country,")],
 v=[frus("telegram on Grotewohl's offer, September 1951", "frus1951v03p2/d229"), w("Stalin Note", "Stalin_Note")],
 vn="The offer of 15 September 1951, the West German refusal to talk, the demand for a United Nations commission and the East's refusal to admit it were confirmed.")
add("Britain and West Germany: Brian Crozier's Campaigns", [
 ("who ran a news service and a research institute in London that were secretly financed by the CIA in the 1960s and 1970s.", "who ran a news service in London, Forum World Features, and later a research institute. The news service came out of a body financed by the CIA. The notes say the CIA paid for both. Crozier said in 1975 that the news service's ties to the CIA had ended when he took over.")],
 v=[w("Brian Crozier", "Brian_Crozier"), ["Lobster magazine on the Pinay Circle", "https://www.lobster-magazine.co.uk/article/issue/18/the-pinay-circle-and-destabilisation-in-europe"], ["The Baron, obituary of Brian Crozier", "https://thebaron.info/news/article/2012/08/07/obituary-brian-crozier"]],
 vn="The group called the 61, founded in 1977, its later work with Thatcher and the attempt to help Strauss in 1980 were confirmed. The help from three countries' intelligence services comes from the notes.")
add("Cambodia: The Election of 1993",
 v=[["National Democratic Institute and Republican institute, statement on Cambodia", "https://www.ndi.org/sites/default/files/1056_kh_preelect2_5.pdf"], w("1993 Cambodian general election", "1993_Cambodian_general_election")],
 vn="The two institutes' work with Cambodian parties since 1992, paid for by the Endowment, and the election result were confirmed. The criticism that they favoured one side comes from the notes.")
add("Sri Lanka: A CIA Officer at the 1960 Elections",
 vs="No outside source was found for Wilber's work on the election. His CIA career, his memoir, a book he wrote about Ceylon and the July 1960 election were confirmed.",
 vl=[w("Donald Wilber", "Donald_Wilber"), w("July 1960 Ceylonese parliamentary election", "July_1960_Ceylonese_parliamentary_election")])
add("Singapore: An American Diplomat Expelled, 1988", [
 ("withdraw a senior embassy officer.", "withdraw an embassy officer, the first secretary, E. Mason Hendrickson."),
 ("and it detained one of them.", "and it detained two of them, Francis Seow and Patrick Seong.")],
 v=[["Mothership, 2017, on the Hendrickson affair", "https://mothership.sg/2017/10/an-american-diplomat-once-tried-to-influence-the-1988-singapore-general-election"], w("Francis Seow", "Francis_Seow")],
 vn="The accusation, the withdrawal, the two detentions, the American reply that he was doing a diplomat's normal work, and the expulsion of a Singaporean diplomat were confirmed.")
add("Palau: Voting Until the Answer Changed", [
 ("and each time it fell short of 75 per cent.", "and each time most voters said yes, but fewer than the 75 per cent needed. The nearest was about 72 per cent in February 1986. Before the vote of late 1986 the United States paid 275,000 dollars for the campaign, most of it spent on the yes side."),
 ("the islands' first president was assassinated and its second died of a gunshot wound.", "the islands' first president was assassinated and its second killed himself. In 2000 a former candidate for president said he had been behind the assassination."),
 ("a tiny Pacific nation voted seven times to keep out nuclear weapons, and the voting continued until the rule was changed and America got its way.", "seven votes in a tiny Pacific nation failed to reach the number needed to set aside its ban on nuclear weapons, and then the rule was changed and America got its agreement.")],
 v=[["Cultural Survival on the Palau votes", "https://www.culturalsurvival.org/publications/cultural-survival-quarterly/banning-nuclear-weapons-how-many-times-must-people-say-no"], w("1992 Palauan constitutional referendum", "1992_Palauan_constitutional_referendum"), w("Haruo Remeliik", "Haruo_Remeliik"), w("Lazarus Salii", "Lazarus_Salii")],
 vn="The nuclear clause, the seven votes, the campaign money, the two deaths and the change of rule in 1992 were confirmed.")
add("Puerto Rico: CIA Money in Island Elections",
 vs="Two searches found no outside source for CIA money to the Popular Democratic Party or for the bank in the Bahamas. The claim rests on the Socialist Party's own writings.")
add("South Vietnam: The Elections of 1966 and 1967", [
 ("He was arrested weeks later and sentenced to five years' hard labour.", "He was arrested after the election on a charge about foreign currency. In July 1968 a military court sentenced him to five years' hard labour. After protests at home and abroad he was released after five months.")],
 v=[w("1967 South Vietnamese presidential election", "1967_South_Vietnamese_presidential_election"), w("Truong Dinh Dzu", "Tr%C6%B0%C6%A1ng_%C4%90%C3%ACnh_Dzu"), frus("memorandum for the 40 Committee on political money for Thieu", "frus1969-76v07/d119")],
 vn="Thieu's 35 per cent, the barring of Communists, Dzu's second place and sentence, and secret American money for Thieu's coalition of parties were confirmed. The amounts are still blacked out. The CIA school's part in village elections comes from the notes.")
add("South Vietnam: The One-Man Election of 1971", [
 ("Minh refused.", "Minh refused. American records published since show that a White House committee had agreed in February 1971 to give Thieu secret support. In the cables checked, Minh tells Bunker he has run out of money, and no offer is mentioned."),
 ("the American ambassador offered him millions of dollars to stay in", "the American ambassador is said to have offered him millions of dollars to stay in")],
 v=[frus("note on the 1971 election", "frus1969-76v07/d225"), frus("telegram on Bunker's talk with Minh", "frus1969-76v07/d243"), w("1971 South Vietnamese presidential election", "1971_South_Vietnamese_presidential_election")],
 vn="The withdrawals of Minh and Ky, Bunker's efforts to keep Minh in the race and the one-man vote were confirmed. The offer of three million dollars was not confirmed.")
add("The National Endowment for Democracy and Its Grants",
 v=[w("National Endowment for Democracy", "National_Endowment_for_Democracy"), ["Congressional Research Service on the Endowment", "https://www.everycrsreport.com/reports/96-222.html"], NED],
 vn="The founding in 1983, the government money, the four main bodies it funds and Weinstein's words to the Washington Post were confirmed. The hundreds of separate grants in the notes were not checked one by one.")
add("Israel: The CIA as Referee Between Israelis and Palestinians, 1996 to 1998",
 v=[["Christian Science Monitor, October 1998, CIA's New Mideast Role: Referee", "https://csmonitor.com/1998/1027/102798.us.us.1.html"], ["Stimson Center on American intelligence and the peace process", "https://www.stimson.org/2005/role-us-intelligence-israeli-palestinian-relations/"], ["Jewish Telegraphic Agency, March 1998, on the training", "https://www.jta.org/archive/the-cia-has-been-training-security-forces-of"]],
 vn="The training of Palestinian officers from mid-1996, the three-sided committee, the CIA's job of judging whether promises were kept and the warnings about the risk were confirmed. The station chief's meetings and the wording of Tenet's article come from the notes.")
add("Israel: Spying on the United States",
 v=[["National Security Archive, the CIA's 1979 study of Israeli intelligence", "https://nsarchive.gwu.edu/document/20603-national-security-archive-doc-01-central"], ["Christian Science Monitor, February 1982, on the study", "https://csmonitor.com/1982/0202/020222.html"], w("Jonathan Pollard", "Jonathan_Pollard"), w("Lekem, the technology agency", "LAKAM"), ["Harvard Crimson, April 1987, on American spying in Israel", "https://thecrimson.com/article/1987/4/27/spy-v-spy-america-and-israel"]],
 vn="The study and what it said, Pollard's spying, sentence and release, the agency that ran him and the senator's disclosure in 1987 were confirmed. The fear that his papers reached other countries, and Israel's passing on of weapons technology, come from the notes.")
add("Israel: The Missing Uranium", [
 ("could not account for about 100 kilograms of it.", "could not account for a large amount of it. Government inspectors put the loss at 178 kilograms by early 1966, and more later. Some of it was probably lost in the factory's own processing."),
 ("The FBI investigated for years and nobody was charged.", "The FBI investigated for years and nobody was charged. The founder denied any wrongdoing, and the journalist Seymour Hersh later quoted Duckett as saying he knew of nothing to show the man was guilty."),
 ("the CIA believed it went to Israel's secret weapons programme,", "senior CIA officials believed some of it went to Israel's secret weapons programme,")],
 v=[["National Security Archive, The NUMEC Affair", "https://nsarchive.gwu.edu/briefing-book/nuclear-vault/2016-11-02/numec-affair-did-highly-enriched-uranium-us-aid-israels-nuclear-weapons-program"], w("Apollo affair", "Apollo_affair")],
 vn="The loss, Duckett's briefing in 1976, the FBI inquiries and the lack of any charge were confirmed. Whether any uranium went to Israel has never been settled. Nothing was found to support the claim about Angleton.")
add("Israel: The Dotan Affair",
 v=[["MERIP, 1993, Israel Stonewalls US Aid Investigation", "https://www.merip.org/1993/01/israel-stonewalls-us-aid-investigation/"], ["Jewish Telegraphic Agency on the American team sent to question Dotan", "https://www.jta.org/archive/u-s-team-goes-to-israel-to-discuss-bribe-scandal-with-jailed-ex-officer"]],
 vn="The 40 million dollars, the thirteen-year sentence, General Electric's guilty plea and 69 million dollars, Israel's refusal and the threat to aid were confirmed. Some investigators suspected that money had gone to pay the spy Jonathan Pollard. That was not proved.")
add("Israel: The Attack on the USS Liberty, 1967", [
 ("Israeli aircraft and torpedo boats attacked it for more than an hour.", "Israeli aircraft attacked it, and then torpedo boats. By the official timings the attack lasted about 25 minutes."),
 ("The CIA said the reports were raw and unverified.", "The CIA said the reports were raw and unverified. One of its officers later called them \"garbage\", and found gross negligence but no intent.")],
 v=[w("USS Liberty incident", "USS_Liberty_incident"), frus("note on the attack and the CIA reports", "frus1964-68v19/d516"), ["MuckRock, request for the CIA report on Dayan", "https://www.muckrock.com/foi/united-states-of-america-10/uss-liberty-cia-report-dayan-personally-ordered-the-attack-39469/"]],
 vn="The dead and wounded, Israel's payments, the findings of both governments and the CIA report naming Dayan were confirmed. A note written on a copy of that report says the story is not true.")
add("Israel as a Partner in Other Countries", [
 ("A former Mossad officer, Mike Harari, was the closest adviser to Panama's Manuel Noriega.", "A former Mossad officer, Mike Harari, was widely reported to be a close adviser to Panama's Manuel Noriega, which he denied."),
 ("Israel also supplied the Contras with Soviet-made weapons it had captured in Lebanon.", "Israel also gave the United States several hundred tons of weapons it had captured in Lebanon, in 1983 and again in 1984, for the Contras to use.")],
 v=[["MERIP, 1989, Israel, the Contras and the North Trial", "https://merip.org/1989/09/israel-the-contras-and-the-north-trial/"], w("Operation Tipped Kettle", "Operation_Tipped_Kettle"), ["MERIP, 1986, Israel and Guatemala", "https://merip.org/1986/05/israel-and-guatemala/"], ["Jewish Telegraphic Agency, 1991, on the training in Colombia", "https://www.jta.org/archive/senate-report-charges-israeli-firm-gave-deadly-advice-to-drug-cartel"], w("Guns for Antigua", "Guns_for_Antigua"), ["Jewish Telegraphic Agency, 1990, on Harari's denial", "https://www.jta.org/archive/elusive-harari-turns-up-in-israel-and-denies-he-was-noriegas-adviser"]],
 vn="The arms for Guatemala, the captured weapons for the Contras, the training of drug traffickers' men in Colombia and the rifles sent through Antigua were confirmed. The training in Honduras and of Inkatha's intelligence arm comes from the notes.")
add("Israel: CIA Money for Operations in Africa", [
 ("American columnists reported in 1977 that the payments had totalled about 80 million dollars.", "In February 1977 the Wall Street Journal reported payments in the millions from 1964 to at least 1968. One note gives a total of about 80 million dollars. The White House would not comment, and an Israeli embassy spokesman said he had never heard of such a thing.")],
 v=[["Jewish Telegraphic Agency, February 1977, on the reported payments", "https://www.jta.org/archive/white-house-mum-on-allegation-that-cia-gave-israel-government-money-for-projects-in-africa"], ["Powerbase on KK Mountain, from Seymour Hersh's The Samson Option", "https://powerbase.info/index.php/KK_Mountain"]],
 vn="The report of 1977, the programme's name and the work done for the CIA in Africa were confirmed from the press and from Hersh's book. The total of 80 million dollars and Amit's part come from the notes.")
add("Israel: Satellite Pictures, the Raid on Iraq's Reactor, and Iraq Afterwards", [
 ("From 1994 to 1998 Israel was the best single source of leads for the United Nations inspectors searching Iraq for banned weapons.", "By July 1995 Israel had become the most important single source of information for the United Nations inspectors searching Iraq for banned weapons."),
 ("Israel used them to bomb Iraq,", "Israel used them to plan the bombing of Iraq's reactor,")],
 v=[["Excerpt from Bob Woodward's book Veil, October 1987", "https://digital.bentley.umich.edu/djnews/djn.1987.10.16.001/34/download_text"], w("Operation Opera", "Operation_Opera"), ["Washington Post, September 1998, on Israel's help to the inspectors", "https://www.oocities.org/iraqinfo/sanctions/sarticles1/israelhelp.html"]],
 vn="Casey's grant of wide access, the use of American pictures before the raid, the limits set afterwards and Israel's help to the inspectors were confirmed. The request for a receiving station and the work on Iraqi signals in 1991 come from the notes.")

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
one("By 29 December 2026, 145 of the 368 had been checked against outside sources, with links and a line on what was and was not confirmed. For 29 more,",
 "By 29 December 2026, %d of the 368 had been checked against outside sources, with links and a line on what was and was not confirmed. For %d more," % (v, vs))
one("The other 186 are not yet checked", "The other %d are not yet checked" % un)
one("Another 8 describe the notes themselves", "Another %d describe the notes themselves" % vo)
open(p, 'w', encoding='utf-8').write(h)
print('checked', v, 'sought, not found', vs, 'note-only', vo, 'unchecked', un)
