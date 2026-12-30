#!/usr/bin/env python3
"""Verification round, 29 December 2026: round 6, 40 explanations: the rest of Israel, other allied services, trade unions, front groups, and spy cases.
Each item: t = title, sub = [(old, new)] text corrections, then one of
  v  = links for "Checked against outside sources" (vn = note on what was and was not confirmed)
  vs = looked for outside sources, central claim found in none (vl = links for what was confirmed)
  vo = note-only, no outside event to check
vd is the date shown. Entries without vd were checked on 28 November 2026.
Usage: python3 patch_2026-12-29_verification_round_6.py us_interventions.html
"""
import sys, json, re
p = sys.argv[1]; h = open(p, encoding='utf-8').read()
D = "29 December 2026"
W = "https://en.wikipedia.org/wiki/"
def w(name, slug): return ["Wikipedia, " + name, W + slug]
R = []
def add(t, sub=(), **k): R.append((t, sub, k))

NED = ["The Endowment's own timeline of its grants", "https://webdoc.sub.gwdg.de/ebook/p/2005/NED/www.ned.org/about/nedTimeline.html"]
ITT = ["In These Times on the American unions' work abroad", "https://inthesetimes.com/article/left-wing-union-afl-cio-imperialism"]
AIFLD = w("American Institute for Free Labor Development", "American_Institute_for_Free_Labor_Development")
SAVAK = w("SAVAK", "SAVAK")
BRADEN = ["Thomas Braden's 1967 article, reproduced", "https://spartacus-educational.com/JFKbraden.htm"]
KOR = ["Senate report on friendly intelligence services in the United States, 1978", "https://www.intelligence.senate.gov/sites/default/files/publications/95friendly.pdf"]
def frus(name, path): return ["State Department, Foreign Relations series, " + name, "https://history.state.gov/historicaldocuments/" + path]
add("Israel: Books and Claims by Former Insiders",
 v=[w("By Way of Deception", "By_Way_of_Deception"), w("Ari Ben-Menashe", "Ari_Ben-Menashe"), w("Robert Maxwell", "Robert_Maxwell")],
 vn="The court fight over Ostrovsky's book, his claim about Beirut, Ben-Menashe's part in Hersh's book, and the dispute with Maxwell were confirmed as things that were said and done. Whether the claims themselves are true was not confirmed, and the text says so.")
add("Israel: The CIA and the Mossad",
 v=[w("James Jesus Angleton", "James_Jesus_Angleton"), w("Munir Redfa", "Munir_Redfa"), w("Reuven Shiloah", "Reuven_Shiloah"), w("On the Cult of Personality and Its Consequences", "On_the_Cult_of_Personality_and_Its_Consequences")],
 vn="Angleton's long hold on the Israeli account, the secret speech reaching the CIA through Israel, and the Iraqi pilot's flight in August 1966 were confirmed. The ban on the Tel Aviv station chief talking to other stations, and the former director's list of failures, come from the notes.")
add("Britain: The Soviet Spies Inside British Intelligence", [
 ("The fifth, John Cairncross, admitted his part in 1991.", "The fifth, John Cairncross, confessed to British investigators in secret in 1964 and admitted part of it to journalists in 1979."),
 ("and betrayed hundreds of agents. He was jailed in 1961, escaped in 1966 and lived in Moscow.", "and betrayed many Western agents, from dozens to hundreds depending on the account. He was jailed in 1961, escaped in 1966 and lived in Moscow until he died in 2020."),
 ("No defector ever supported that.", "Some defectors had warned of a Soviet agent in the service, but nothing was ever proved against him."),
 ("was betrayed in 1985 by a Soviet agent inside the CIA.", "fell under suspicion in 1985 and was smuggled out by the British. Most of those involved believe a Soviet agent inside the CIA, Aldrich Ames, had given him away, though an FBI report disagreed.")],
 v=[w("Kim Philby", "Kim_Philby"), w("John Cairncross", "John_Cairncross"), w("George Blake", "George_Blake"), w("Peter Wright", "Peter_Wright_(MI5_officer)"), w("Oleg Gordievsky", "Oleg_Gordievsky")],
 vn="Philby's post in Washington, his flight and death, and Blake's sentence and escape were confirmed. Four points were corrected: when Cairncross confessed, how many agents Blake betrayed, what defectors had said about the head of the British service, and how sure it is that Ames betrayed Gordievsky.")
add("Britain: Sharing Intercepted Communications",
 v=[w("UKUSA Agreement", "UKUSA_Agreement"), ["CIA, Foundations of Anglo-American Intelligence Sharing", "https://www.cia.gov/resources/csi/static/Foundations-of-Anglo-American.pdf"], w("Geoffrey Prime", "Geoffrey_Prime")],
 vn="The 1946 agreement, the later entry of Canada, Australia and New Zealand, and Prime's conviction were confirmed. The satellite deal of 1976, the messages passed during the Falklands war, and the claim about the miners' union money come from the notes. No outside proof was found for the miners' claim.")
add("Britain: Arms for Iraq and the Matrix Churchill Trial",
 v=[w("Arms-to-Iraq affair", "Arms-to-Iraq"), w("Scott Report", "Scott_Report"), w("Project Babylon", "Project_Babylon")],
 vn="Henderson's work for British intelligence, the collapse of the trial in 1992, the former minister's admission, the judge's report of 1996 and the supergun were confirmed. That Britain and the United States shared the intelligence comes from the notes.")
add("Britain: Intelligence in Northern Ireland", [
 ("killed 25 of Britain's most senior intelligence officers working on Northern Ireland.", "killed 25 British intelligence experts working on Northern Ireland and the four crew."),
 ("fearing it would reach the IRA.", "fearing it would reach the IRA. The White House rejected the charge.")],
 v=[w("Brian Nelson", "Brian_Nelson_(Northern_Irish_loyalist)"), w("1994 Mull of Kintyre Chinook crash", "1994_Mull_of_Kintyre_Chinook_crash"), ["Irish Times on the ambassador's claims", "https://www.irishtimes.com/news/us-uk-friction-over-adams-visa-revealed-1.125734"]],
 vn="Nelson's double role and conviction, the helicopter crash and the ambassador's claim were confirmed. The four crew who died and the White House's denial were added. The arrest of the journalist and the joint monitoring come from the notes.")
add("Britain: Secrecy Laws and Officers Who Talked", [
 ("Until the 1990s the British government did not admit that its two main intelligence services existed.", "Until 1989 neither of Britain's two main intelligence services had any basis in law, and the government said almost nothing about them."),
 ("MI5 published a booklet about itself in 1993 and named its director, Stella Rimington.", "MI5 was put on a legal footing in 1989. Its new director, Stella Rimington, was named publicly when she was appointed in December 1991, and the service published a booklet about itself in 1993."),
 ("and France refused to send him back.", "and France refused to send him back. He later went home and was sentenced to six months in prison in 2002."),
 ("Put simply, Britain kept its spy services officially secret until the 1990s and jailed", "Put simply, Britain kept its spy services in the shadows until around 1990 and jailed")],
 v=[w("Security Service Act 1989", "Security_Service_Act_1989"), w("Stella Rimington", "Stella_Rimington"), w("Richard Tomlinson", "Richard_Tomlinson"), w("David Shayler", "David_Shayler")],
 vn="Tomlinson's and Shayler's cases were confirmed, and Shayler's later conviction was added. Two dates were corrected: MI5 had a law from 1989, and Rimington was named in 1991, not 1993. The threat to the two film-makers comes from the notes.")
add("Britain: The Rules of the Closest Partnership",
 v=[["Richard Aldrich, British Intelligence and the Special Relationship", "https://warwick.ac.uk/fac/soc/pais/people/aldrich/publications/aldrich_british_intelligence_and_the_special_relationship.pdf"], ["CIA, Foundations of Anglo-American Intelligence Sharing", "https://www.cia.gov/resources/csi/static/Foundations-of-Anglo-American.pdf"], w("Miles Copeland Jr.", "Miles_Copeland_Jr.")],
 vn="The wartime origins, the large exchange of finished reports and the CIA analysts working beside British colleagues in London were confirmed. The exact rules on recruiting and on operations in the Empire, the figure of eighteen analysts and Copeland's joke come from the notes.")
add("Russia: From Enemy Service to Occasional Partner, 1989 to 1996",
 v=[["Harvard Belfer Center on American and Russian intelligence cooperation under Yeltsin", "https://www.belfercenter.org/publication/us-and-russian-intelligence-cooperation-during-yeltsin-years"], ["Moscow Times on the back channel between the CIA and the KGB", "https://www.themoscowtimes.com/archive/for-20-years-cia-kgb-talked-via-back-channels"], w("Freddie Woodruff", "Freddie_Woodruff")],
 vn="Gates's visit and his talks with Primakov, the shared subjects, and Woodruff's death in 1993 while training the Georgian leader's guards were confirmed. One outside account puts the Gates visit in September, not October. The promise of KGB files and the stations in western China come from the notes.")
add("South Africa: The CIA and the Apartheid Government's Services", [
 ("A CIA officer is reported to have given the South African police the tip that led to Nelson Mandela's arrest in 1962.", "Donald Rickard, an American vice-consul who worked for the CIA, said shortly before he died in 2016 that he had given the tip that led to Nelson Mandela's arrest in 1962.")],
 v=[w("Donald Rickard", "Donald_Rickard"), frus("South Africa's expulsion of three attach\u00e9s, 1979", "frus1977-80v16/d356"), w("South Africa and the United States", "South_Africa%E2%80%93United_States_relations")],
 vn="Rickard's own admission was added. The expulsion of the attach\u00e9s over a camera in the embassy aircraft was confirmed. The listening station and the details of the New York Times report on intelligence about the African National Congress come from the notes.")
add("France: A Partner That Also Spied",
 v=[w("Farewell Dossier", "Farewell_Dossier"), ["Time on de Vosjoli and the Sapphire affair", "https://time.com/archive/6632142/france-the-sapphire-affair"], ["Christian Science Monitor on the expulsions of 1995", "https://csmonitor.com/1995/0310/10181.html"], w("Sinking of the Rainbow Warrior", "Sinking_of_the_Rainbow_Warrior")],
 vn="The French agent in the KGB, de Vosjoli's resignation and claims, the request in 1995 that five Americans leave, and the sinking of the ship were confirmed. Marion's admission about IBM and Texas Instruments, and the joint operations of 1958, come from the notes.")
add("The Philippines: Filipinos in CIA Operations, and Marcos's Agents in America", [
 ("Two union officers were murdered in Seattle in 1981,", "Two union officers were murdered in Seattle in 1981, and in 1989 an American federal court found Ferdinand and Imelda Marcos responsible. In other cases,"),
 ("A lawsuit charged", "The lawsuit over the Seattle murders charged")],
 v=[w("Eastern Construction Company", "Eastern_Construction_Company"), w("Gene Viernes", "Gene_Viernes"), ["United Press International on the damages in the Seattle murders", "https://www.upi.com/Archives/1990/01/12/Another-838-million-awarded-for-Marcos-related-slayings/7242632120400/"], w("Primitivo Mijares", "Primitivo_Mijares")],
 vn="The Eastern Construction Company's role, the Seattle murders and the killing of the exile's son were confirmed, and the court's finding against the Marcoses was added. The son was killed in the Philippines, not in the United States. Aquino's statement and the size of the liaison come from the notes.")
add("Canada: A Quiet Helper",
 v=[["Canadian Encyclopedia, Vietnam War", "https://thecanadianencyclopedia.ca/en/article/vietnam-war"], ["University of Toronto on Seaborn's first mission", "https://declassified.library.utoronto.ca/exhibits/show/zm-canadian-policy-vietnam/seaborn-first-mission"], w("Leslie James Bennett", "Leslie_James_Bennett"), w("Communications Security Establishment", "Communications_Security_Establishment"), w("Grant Bristow", "Grant_Bristow")],
 vn="Canadian delegates' work for American intelligence in Vietnam, Seaborn's missions, Bennett's removal without evidence against him, the 1974 television programme and the informant in the neo-Nazi group were confirmed. The promise made before the commission began comes from the notes.")
add("Germany: Two States, Many Spies", [
 ("and the German chancellor later had to ask Washington for copies.", "and the German chancellor had to ask Washington for copies. They were returned to Germany in 2003."),
 ("on the ground that he had served a different state.", "on the ground that he had served a different state. He was later given a suspended sentence for unlawful detention and coercion.")],
 v=[["CIA, The Defections of Dr. John", "https://cia.gov/resources/csi/static/Defections-of-Dr-John.pdf"], w("Guillaume affair", "Guillaume_affair"), w("Operation Gold", "Operation_Gold"), w("Rosenholz files", "Rosenholz_files"), w("Markus Wolf", "Markus_Wolf")],
 vn="Otto John's visit to Washington weeks before he appeared in East Berlin, Brandt's resignation, the tunnel, the CIA's hold on the Stasi index and Wolf's overturned conviction were confirmed. The return of the files and Wolf's later sentence were added. The count of five American agencies in Berlin comes from the notes.")
add("Iran: Relying on the Shah's Intelligence", [
 ("One note puts its permanent staff at 30,000 to 60,000, with far more informers.", "One note puts its permanent staff at 30,000 to 60,000, with far more informers. Other estimates are much lower, down to about 5,000.")],
 v=[SAVAK, w("Safari Club", "Safari_Club")],
 vn="SAVAK's founding with CIA help, its watch on students in America and the Safari Club were confirmed. The staff figure is disputed, and that was added. The understanding not to talk to the Shah's opponents, the telephone equipment and the fifteen million dollars come from the notes.")
add("Taiwan: Joint Operations, and Agents Sent to the United States",
 v=[w("Henry Liu", "Henry_Liu"), KOR],
 vn="Liu's murder, the gang that carried it out and the part of the head of military intelligence were confirmed. Taiwan's network of agents on American campuses, what the Taipei station knew, and Liu's link to the FBI come from the notes.")
add("South Korea: The KCIA and \"Koreagate\"", [
 ("between 1970 and 1973.", "between 1970 and 1973. A Senate committee reported in 1978 that it had found no deliberate cover-up."),
 ("which then bribed American congressmen, and the CIA kept quiet about it.", "which then used cash and gifts to win over American congressmen, and American intelligence knew of it for years before the public did.")],
 v=[KOR, w("Kidnapping of Kim Dae-jung", "Kidnapping_of_Kim_Dae-jung"), w("Koreagate", "Koreagate"), w("Tongsun Park", "Tongsun_Park")],
 vn="The founding of the KCIA in 1961, the Tokyo kidnapping, Tongsun Park's payments and the early American knowledge were confirmed. The Senate committee's finding was added. Outside accounts of the kidnapping credit the Japanese coast guard as well. The CIA's help in setting up the KCIA, the yearly sum and the newspaper report on the CIA come from the notes.")
add("Liaison: Working Through Other Countries' Services",
 v=[SAVAK, w("Safari Club", "Safari_Club"), w("Henry Liu", "Henry_Liu"), KOR],
 vn="The pattern itself was confirmed through cases with their own explanations on this map: the CIA helped found and train Iran's service, stood close to a club of allied services, and worked with services that spied on people in America. The unnamed examples, such as the car number plates and the police unit on the CIA's pay, come from single notes.")
add("Chile: The CIA and the Unions", [
 ("The Senate's inquiry found that CIA money given to private business groups reached the strikers.", "The Senate's inquiry found that the officials in Washington who approved CIA operations had not agreed to support the strikers, but that a private business group on the CIA's payroll passed them a small amount of its money, against the CIA's own rules."),
 ("and when that failed it helped pay for strikes by truck owners and businessmen against the elected government.", "and when that failed it paid business groups that backed the strikes against the elected government.")],
 v=[["Senate Church Committee, 1975, Covert Action in Chile", "https://www.intelligence.senate.gov/sites/default/files/94chile.pdf"], ITT, AIFLD],
 vn="The attempt to build rival unions and its failure, the institute's funding, and the chairman from W. R. Grace were confirmed. The text on the strikes was corrected, because the Senate found only a small amount of CIA money reached the strikers and that this broke the rules. The 10,000 trained unionists come from the notes.")
add("El Salvador: Land Reform, a Union Institute and Two Murdered Americans", [
 ("The gunmen were soldiers acting for right-wing officers. Two soldiers were convicted, and the officers who gave the order went free.", "The gunmen were two national guardsmen acting for right-wing officers. They confessed and were convicted, then freed under an amnesty in 1987. That amnesty was struck down in 2016, and one of the two was arrested again in 2019. The officers accused of giving the order went free."),
 ("were murdered by the army America was paying for.", "were murdered by members of the armed forces America was paying for.")],
 v=[["United Nations Truth Commission for El Salvador, 1993", "https://www.derechos.org/nizkor/salvador/informes/truth.html"], ["Associated Press on the arrest of 2019", "https://www.foxnews.com/world/el-salvador-arrests-ex-soldier-in-slaying-of-us-advisers"], ["Jewish Currents on the murders", "https://jewishcurrents.org/january-3-the-school-of-the-americas"]],
 vn="The murders, the date, the three victims and the officers behind them were confirmed. What happened to the gunmen was corrected and brought up to date. The institute's payments to turn out voters and the cash carried into the country come from the notes.")
add("Nicaragua: The Union the United States Paid For",
 v=[["Multinational Monitor on Nicaragua's unions, 1990", "https://www.multinationalmonitor.org/hyper/issues/1990/10/patterson.html"], NED],
 vn="The institute's part in organising the federation in the early 1960s, the later support from the American union federation, and the Endowment's money for the opposition before the 1990 election were confirmed. The yearly sums, the withdrawal of 1982 and the two expelled diplomats come from the notes.")
add("France: Splitting the Unions, 1947 to 1950",
 v=[BRADEN, w("Irving Brown", "Irving_Brown"), w("Jay Lovestone", "Jay_Lovestone")],
 vn="Braden's own article confirms the 15,000 dollars for the squads in the ports, the money for Lovestone of nearly two million dollars a year, and the support for Force Ouvri\u00e8re. The Endowment's grants in the 1980s come from the notes.")
add("Russia: American Union Money After Communism",
 v=[["Renfrey Clarke, 1994, a critical article on the Moscow office", "https://www.marxists.org/history/etol/newspape/atc/3072.html"], ["United States General Accounting Office on aid for democracy in Russia, 1996", "https://www.gao.gov/assets/nsiad-96-40.pdf"]],
 vn="The institute's Moscow office, its government funding and its refusal to work with the old federation were confirmed. The view that it served Yeltsin's economic programme is the argument of the critical article. The opening month and the million-dollar grant come from the notes.")
add("Asia: The Asian-American Free Labor Institute",
 v=[["Kim Scipes on the American unions and the Philippines", "https://core.ac.uk/download/46954585.pdf"], ITT],
 vn="The founding in 1968, the government funding, and the millions of dollars for the federation approved under Marcos were confirmed. The exact sum of 5.7 million dollars and the vigilante conference at its headquarters come from the notes.")
add("Africa: Unions, Independence and the African-American Labor Center",
 v=[ITT, w("United Workers' Union of South Africa", "United_Workers%27_Union_of_South_Africa"), ["Green Left on American links with Inkatha", "https://greenleft.org.au/content/us-links-inkatha-violence"], ["Gerard McCann on Kenya's unions and the Cold War", "https://eprints.whiterose.ac.uk/144509/"]],
 vn="The Center's founding, the ties between Kenya's union leader and the American unions, the support for Buthelezi's union and the secret South African police money behind it were confirmed. The CIA's own part in Tunisia, Morocco and Kenya, and the 25 countries, come from the notes.")
add("Labor: How Trade Unions Were Used",
 v=[BRADEN, ITT, w("Solidarity Center", "Solidarity_Center"), w("Jay Lovestone", "Jay_Lovestone")],
 vn="The CIA's money for Lovestone's committee, the regional institutes paid for by the American government, and the Endowment's later role were confirmed. The unions' part in bringing down governments is covered under each country. The files on local labour leaders come from the notes.")
add("The World Anti-Communist League",
 v=[w("World League for Freedom and Democracy", "World_League_for_Freedom_and_Democracy"), w("John K. Singlaub", "John_K._Singlaub")],
 vn="The founding in 1966, the war criminals, neo-fascists and death squad figures among its members, and Singlaub's use of the League for the Contras were confirmed. He had founded its American branch in 1981. The lists of who attended each year come from the book named in the text.")
add("Cuba: Exile Organisations Built and Funded From Washington", [
 ("Cuban fighters shot two of them down in 1996.", "Cuban fighters shot two of them down in 1996, killing four men.")],
 v=[frus("CIA Inspector General's survey of the Cuban operation", "frus1961-63v10-12mSupp/d273a"), ["EBSCO on the Cuban American National Foundation", "https://www.ebsco.com/research-starters/social-sciences-and-humanities/cuban-american-national-foundation-canf"], w("Brothers to the Rescue", "Brothers_to_the_Rescue")],
 vn="The CIA's funding of the exile front of 1960, the Foundation's start in 1981 under Mas Canosa with the Reagan administration's encouragement, its government grants and the shooting down of 1996 were confirmed. The gifts to politicians who backed the Endowment come from the notes.")
add("Front Organisations: Committees, Foundations and Charities",
 v=[w("Congress for Cultural Freedom", "Congress_for_Cultural_Freedom"), w("Ramparts", "Ramparts_(magazine)"), w("The Asia Foundation", "The_Asia_Foundation"), w("American Friends of the Middle East", "American_Friends_of_the_Middle_East")],
 vn="The CIA's money for the Congress for Cultural Freedom, the Asia Foundation, American Friends of the Middle East and the students' association, and the exposure of 1967, were confirmed. The smaller groups named in the text, such as the women lawyers and the charities in Laos, come from the notes.")
add("Aldrich Ames: The Soviet Agent Inside the CIA, 1985 to 1994", [
 ("Over nine years the KGB paid him about 2.5 million dollars.", "Over nine years Moscow paid him at least 2.5 million dollars, and later accounts put the total at 4.6 million."),
 ("He was sentenced to life in prison and she to five years.", "He was sentenced to life in prison, where he died on 5 January 2026, and she to five years.")],
 v=[w("Aldrich Ames", "Aldrich_Ames"), ["CIA, account of the Aspin-Brown inquiry", "https://www.cia.gov/resources/csi/static/aspin-brown-intel-inquiry-1.pdf"]],
 vn="The start of his spying, the agents who were executed, the lie-detector tests, the house, the arrest and the sentences were confirmed. The larger figure for his pay and his death in prison were added. The number of officers reprimanded comes from the notes.")
add("Angleton's Mole Hunt: Golitsyn, Nosenko and the Search for \"Sasha\"",
 v=[w("Yuri Nosenko", "Yuri_Nosenko"), w("Anatoliy Golitsyn", "Anatoliy_Golitsyn"), w("James Jesus Angleton", "James_Jesus_Angleton")],
 vn="Golitsyn's claims, Nosenko's imprisonment of more than three years, his release with compensation in 1969 and Angleton's departure in 1974 were confirmed. A few former officers still hold that Nosenko was a plant. The code name of the search, the effect on the Moscow station chief and the law on compensation come from the notes.")
add("Americans Who Sold Secrets to Moscow, and Defectors Who Changed Their Minds", [
 ("The CIA concluded he had been a real defector who changed his mind.", "The CIA concluded he had been a real defector who changed his mind, though some former officers still believe he was sent on purpose.")],
 v=[w("Edward Lee Howard", "Edward_Lee_Howard"), w("Clayton J. Lonetree", "Clayton_J._Lonetree"), w("Harold James Nicholson", "Harold_James_Nicholson"), w("Earl Edwin Pitts", "Earl_Edwin_Pitts"), w("Vitaly Yurchenko", "Vitaly_Yurchenko")],
 vn="The dates and outcomes of the Howard, Lonetree, Nicholson, Pitts and Yurchenko cases were confirmed. The continuing disagreement about Yurchenko was added. The three Moscow operations shut down after Howard's escape come from the notes.")
add("Russians Who Spied for the CIA", [
 ("from 1953 until his arrest in 1958.", "from 1953 until his arrest in 1959.")],
 v=[w("Pyotr Popov", "Pyotr_Semyonovich_Popov"), w("Oleg Penkovsky", "Oleg_Penkovsky"), w("Adolf Tolkachev", "Adolf_Tolkachev"), w("Aleksandr Ogorodnik", "Aleksandr_Dmitrievich_Ogorodnik")],
 vn="What each man passed on and how each ended were confirmed. Popov's arrest was moved to 1959, the year the linked account gives. Three were executed, and Ogorodnik took poison when he was caught in 1977. How Penkovsky was found out is still argued over.")
add("East Germany: A Spy Service That Outplayed the West",
 v=[w("Markus Wolf", "Markus_Wolf"), w("Guillaume affair", "Guillaume_affair"), w("Rainer Rupp", "Rainer_Rupp"), ["Benjamin Fischer, a former CIA historian, on double agents", "https://freebeacon.com/?p=536125"]],
 vn="Wolf's service, the spy beside Chancellor Brandt, Topaz's years at NATO and his conviction in 1994 were confirmed. So was the finding that the CIA's East German agents had been controlled by the other side. The list of Western officers and the blame placed on Casey come from the notes.")
add("China: Larry Wu-tai Chin and the Los Alamos Case", [
 ("apologised to him for the way he had been treated.", "apologised to him for the way he had been treated. In 2006 the government and five news organisations paid him 1.6 million dollars over the leaking of his name.")],
 v=[w("Larry Wu-tai Chin", "Larry_Wu-tai_Chin"), w("Wen Ho Lee", "Wen_Ho_Lee")],
 vn="Chin's long spying, arrest, conviction and death, the warning about Nixon's plans, and Lee's detention, plea and apology from the judge were confirmed. The payment to Lee in 2006 was added.")
add("Cuba: The Agents Who Were Working for Havana",
 v=[["Time, 1988, on the Cuban defector", "https://time.com/archive/6710133/spilled-beans-a-defector-bares-cuban-secrets/"], ["Benjamin Fischer, a former CIA historian, on double agents", "https://freebeacon.com/?p=536125"]],
 vn="Aspillaga's defection in June 1987, his account of the false agents, and the Cuban television programme showing 27 of them were confirmed. One outside count of the false agents is about four dozen. The Alpha 66 commander's statement and the turning away of later defectors come from the notes.")
add("Vietnam: Thirty Thousand Enemy Agents in the Government America Was Defending", [
 ("After 1975 it emerged that some of the highest-placed South Vietnamese, including an adviser to the president and a correspondent trusted by American reporters, had been working for Hanoi.", "In 1969 an adviser to the president, Vu Ngoc Nha, was arrested as the centre of a Communist spy ring. After 1975 it emerged that Pham Xuan An, a correspondent trusted by American reporters, had also been working for the Communists.")],
 vs="No outside source open to us repeats the figure of 30,000 agents or the attempt to suppress it, so both rest on the notes. The two spies described were confirmed, and the date the president's adviser was exposed was corrected to 1969.",
 vl=[w("V\u0169 Ng\u1ecdc Nh\u1ea1", "V%C5%A9_Ng%E1%BB%8Dc_Nh%E1%BA%A1"), w("Ph\u1ea1m Xu\u00e2n \u1ea8n", "Ph%E1%BA%A1m_Xu%C3%A2n_%E1%BA%A8n")])
add("Counterintelligence: Other Spy Cases",
 v=[w("Sharon Scranage", "Sharon_Scranage"), w("Steven John Lalas", "Steven_John_Lalas")],
 vn="The clerk in Ghana whose boyfriend passed on the names of the agency's local agents, and the embassy employee who spied for Greece, were confirmed. The other cases, including the navy analyst and the soldiers in Panama, were not checked one by one and come from the notes.")
add("The Soviet Union: What the CIA Got Wrong", [
 ("It did not foresee the collapse", "Its defenders point out that it did report the Soviet economy slowing down. It did not foresee the collapse")],
 v=[w("Missile gap", "Missile_gap"), w("Team B", "Team_B"), ["CIA, Watching the Bear, chapter on the Soviet economy", "https://www.cia.gov/resources/csi/static/Watching-the-Bear-2-Chap2-TheEconomy.pdf"], w("the 1995 CIA disinformation controversy", "1995_CIA_disinformation_controversy")],
 vn="The missile gap, Team B, the doubling of the spending figure in 1976, the oil forecast of 1977, the size given for the Soviet economy, the senator's proposal and the tainted reports of 1986 to 1994 were confirmed. The doubling mostly reflected new prices, not a bigger army. The comparison of East and West Germany comes from the notes.")
add("Vietnam: Counting the Enemy, and the Tet Offensive",
 v=[w("Samuel A. Adams", "Samuel_A._Adams"), ["Edwin Mo\u00efse's guide to sources on the dispute over enemy numbers", "https://edmoise.sites.clemson.edu/ob.html"]],
 vn="Adams's findings, the command's insistence on a total under 300,000, the CIA giving way in 1967 and his leaving in 1973 were confirmed. Historians still argue over how much the dispute mattered to the surprise at Tet. The remarks on high-ranking agents, the Buddhist protests and drug trafficking come from the notes.")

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
one("By 29 December 2026, 180 of the 368 had been checked against outside sources, with links and a line on what was and was not confirmed. For 34 more,",
 "By 29 December 2026, %d of the 368 had been checked against outside sources, with links and a line on what was and was not confirmed. For %d more," % (v, vs))
one("The other 146 are not yet checked", "The other %d are not yet checked" % un)
one("Another 8 describe the notes themselves", "Another %d describe the notes themselves" % vo)
open(p, 'w', encoding='utf-8').write(h)
print('checked', v, 'sought, not found', vs, 'note-only', vo, 'unchecked', un)
