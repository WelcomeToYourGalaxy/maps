#!/usr/bin/env python3
"""Verification round, 29 December 2026: round 9, the last 26 explanations: from false papers to executive orders. None is left unchecked.
Each item: t = title, sub = [(old, new)] text corrections, then one of
  v  = links for "Checked against outside sources" (vn = note on what was and was not confirmed)
  vs = looked for outside sources, central claim found in none (vl = links for what was confirmed)
  vo = note-only, no outside event to check
vd is the date shown. Entries without vd were checked on 28 November 2026.
Usage: python3 patch_2026-12-29_verification_round_9.py us_interventions.html
"""
import sys, json, re
p = sys.argv[1]; h = open(p, encoding='utf-8').read()
D = "29 December 2026"
W = "https://en.wikipedia.org/wiki/"
def w(name, slug): return ["Wikipedia, " + name, W + slug]
R = []
def add(t, sub=(), **k): R.append((t, sub, k))

CHILE = ["Senate Church Committee, 1975, Covert Action in Chile", "https://www.intelligence.senate.gov/sites/default/files/94chile.pdf"]
NYRB = ["New York Review of Books on Agee's book", "https://www.nybooks.com/?p=26936"]
def frus(name, path): return ["State Department, Foreign Relations series, " + name, "https://history.state.gov/historicaldocuments/" + path]
add("Documents: False Papers, and Papers Lost",
 v=[["Irish parliament, March 1987, on the false passports", "https://www.oireachtas.ie/en/debates/debate/dail/1987-03-24/13"]],
 vn="A Senate committee reported that Oliver North carried ten false Irish passports on the trip to Tehran in May 1986, and the Irish government protested to Washington. The papers made for the 1980 rescue attempt come from the notes. The captured embassy files have their own explanation on this map.")
add("Watch Lists: Names Handed to the Police",
 v=[w("the League of German Youth", "Bund_Deutscher_Jugend"), NYRB],
 vn="The West German group of 1952, its American funding and its list of 40 politicians to be killed were confirmed. Agee's account that Latin American police and intelligence services worked closely with CIA stations and shared files was confirmed too. The lists in Iran, Bolivia and Chile, and the files of the networks in Norway and Turkey, come from the notes.")
add("Quotations",
 v=[frus("minutes of the meeting of 27 June 1970", "frus1969-76v21/d41")],
 vn="Kissinger's remark appears word for word in the official minutes of the meeting. The other quotations were not checked one by one.")
add("Youth and Student Groups",
 v=[w("the National Student Association", "National_Student_Association"), w("Ramparts", "Ramparts_(magazine)")],
 vn="The CIA's money for the students' association from the early 1950s, the small circle of officers who knew, and the exposure of February 1967 were confirmed. The student groups paid in Latin America come from the notes.")
add("Files: What the CIA Kept, Lost and Released", [
 ("including files it destroyed after promising to release them.", "including files it promised to release long after most of them had been destroyed.")],
 v=[["News article, May 1997, on the lost Iran files, reprinted by The Iranian", "https://iranian.com/History/June97/CIA/index.shtml"], w("the Rosenholz files", "Rosenholz_files")],
 vn="The loss of the Iran files in the early 1960s, and the promises to release them in 1992 and 1993, were confirmed. The last line was corrected, because it had the order the wrong way round. The East German files were confirmed, and were returned to Germany by 2003. The Mexico City records, the review of 1951 and the computer records come from the notes.")
add("Economic Warfare", [
 ("and the CIA financed strikes by lorry owners.", "and the CIA paid private groups that supported strikes by lorry owners. A Senate inquiry found that the government had not approved money for the strikers themselves, but that a small amount of CIA money reached them against the agency's own rules.")],
 v=[CHILE, w("the embargo against Cuba", "United_States_embargo_against_Cuba"), w("Nicaragua v. United States", "Nicaragua_v._United_States"), frus("on the Onassis contract, 1954", "frus1952-54v09p1/d367")],
 vn="The embargo on Cuba, the pressure on Chile's economy, the mining and raids against Nicaragua, and the American effort to undo the Onassis contract were confirmed. The text on the Chilean strikes was corrected. The sabotage in Cuba, the Guatemalan list and Jamaica's loan terms come from the notes.")
add("Assets: Bases, Buildings and People the CIA Could Call On",
 v=[w("Radio Swan", "Radio_Swan")],
 vn="The CIA radio station on Swan Island, which began broadcasting to Cuba in 1960, was confirmed. The other items are brief single notes and were not confirmed here.")
add("Mercenaries and Private Military Companies", [
 ("The British recruits were signed up without the knowledge of the British government, and several were captured and tried in Angola.", "The British government said it had no part in signing up the British recruits. In June 1976 fourteen captured mercenaries were tried in Angola, nine of them British, and four men were executed, three British and one American."),
 ("in exchange for payment and mining rights.", "in exchange for payment and, the notes say, mining rights.")],
 v=[w("the Luanda Trial", "Luanda_Trial"), w("CIA activities in Angola", "CIA_activities_in_Angola"), ["British Parliament, July 1976, on the mercenaries", "https://api.parliament.uk/historic-hansard/commons/1976/jul/12/angola-mercenaries"], w("Executive Outcomes", "Executive_Outcomes")],
 vn="The trial and executions were confirmed and the details added. The South African company's wars in Angola and Sierra Leone were confirmed, but its mining rights were not found in the linked page. The linked account of CIA recruiting gives no source for it, so that rests mainly on the notes. The Contra flights and the Saudi training come from the notes.")
add("Chemical Weapons: Yellow Rain and Other Claims",
 v=[w("Yellow rain", "Yellow_rain")],
 vn="The accusation of September 1981, Meselson's finding that the spots were bee droppings, and the American refusal to withdraw the charge were confirmed. Most scientists reject the charge, though a review in 2007 found some evidence of chemical attacks without proof. The analyst's complaint, the Russian journalist and the Libyan plant come from the notes.")
add("Proprietaries: Companies the CIA Owned", [
 ("A Senate inquiry in 1976 found the CIA had owned or controlled several hundred such firms and recommended tighter control,", "The notes say a Senate inquiry in 1976 found the CIA had owned or controlled several hundred such firms and recommended tighter control,")],
 v=[w("Civil Air Transport", "Civil_Air_Transport"), ["Powerbase on Forum World Features", "https://powerbase.info/index.php/Forum_World_Features"]],
 vn="The CIA's Sea Supply company in Thailand and its London news service, Forum World Features, were confirmed. The Senate report has a chapter on these companies, but it could not be read here, so the number of firms is now given as coming from the notes. The printing firms and the companies in Taiwan, Miami and the Bahamas come from the notes too.")
add("Bribery: Politicians and Officials Bought", [
 ("In Bolivia in 1967 a cabinet minister was on its payroll at the time of Che Guevara's death.", "In Bolivia the man who was interior minister when Che Guevara was killed in 1967 later said the CIA had recruited him in 1965.")],
 v=[CHILE, ["CIA history of its covert work in the Congo", "https://www.cia.gov/resources/csi/static/CIAs-Covert-Ops-Congo.pdf"], frus("on Bolivia's former minister, 1968", "frus1964-68v31/d179")],
 vn="The 250,000 dollars set aside in Chile and never spent was confirmed in the Senate report, and payments to Congolese politicians in the CIA's own history. The quoted words about the Congo were not found there. The Bolivian case was corrected, because it rests on the minister's own claim. The payments in Iran, Italy, Japan and Jordan come from the notes.")
add("Leaks",
 v=[["Christian Science Monitor, November 1993, on the CIA and Haiti", "https://proof.csmonitor.com/1993/1102/02181.html"]],
 vn="The CIA analyst's unfavourable account of Aristide to members of Congress in 1993, and the dispute over its sources, were confirmed. Newspaper headlines of August 1986 confirm that Senator Helms and an aide faced an inquiry over Chile, but the articles were not read here. The Panama dispute of 1988 comes from the notes.")
add("Operations at Sea",
 v=[w("Nicaragua v. United States", "Nicaragua_v._United_States"), w("Operation 34A", "Operation_34A"), w("Bay of Pigs Invasion", "Bay_of_Pigs_Invasion")],
 vn="The mining of Nicaragua's waters in early 1984 by speedboats from a mother ship, the court's ruling of 1986 and the raids on North Vietnam's coast were confirmed. The kidnapped fishermen and the size of the Miami station's fleet come from the notes.")
add("Mind Control Experiments", [
 ("From 1953 to the mid-1960s the CIA ran", "From 1953 until it was halted in 1972 the CIA ran")],
 v=[w("MKUltra", "MKUltra"), w("human radiation experiments", "Human_radiation_experiments")],
 vn="The programme, the destruction of its records in 1973 and its exposure in 1975 and 1977 were confirmed. The end date was corrected. The injections of hospital patients with plutonium were confirmed, but they were run by the atomic energy authorities and not by the CIA. The early Canadian research comes from the notes.")
add("Sex as a Tool",
 v=[["Kirkus review of Joseph Burkholder Smith, Portrait of a Cold Warrior", "https://www.kirkusreviews.com/book-reviews/joseph-burkholder-smith/portrait-of-a-cold-warrior/"]],
 vn="The faked films of Sukarno were confirmed from a review of a CIA officer's memoir. The cases in Tokyo and Berlin, the Indonesian recruits and the Soviet attempts come from the notes.")
add("Biological Warfare: Allegations and Evidence", [
 ("The United States said the pilot had used a smoke signal, and a meeting of governments reached no conclusion.", "The United States said the plane was on its way to spray drug crops in Colombia and that the pilot had used a smoke signal. A meeting of governments in 1997 could not establish a link between the flight and the pest.")],
 v=[["Voice of America, August 1997, on the meeting over Cuba's complaint", "https://irp.fas.org/news/1997/voa_970827.htm"]],
 vn="Cuba's complaint, the American answer about the flight to Colombia and the inconclusive meeting were confirmed, and the outcome was added. The smoke signal, the cattle in East Germany and the notes on Soviet and Iraqi weapons were not confirmed here.")
add("The People of the CIA: Directors, Careers and Staff",
 v=[["Congressional Record, May 1995, the vote on Deutch", "https://irp.fas.org/congress/1995_cr/h950509-deutch2.htm"], ["NPR on Stansfield Turner", "https://www.npr.org/sections/thetwo-way/2018/01/19/579062737/stansfield-turner-who-headed-cia-under-carter-dies-at-94"], ["Spokesman-Review, March 1995, on the women's case", "https://www.spokesman.com/stories/1995/mar/30/cia-settles-discrimination-suit-with-women-secret"], w("In-Q-Tel", "In-Q-Tel")],
 vn="Deutch's confirmation by 98 votes to none, Turner's cut of 820 positions, the women officers' settlement of 1995 and the founding of In-Q-Tel in 1999 were confirmed. Most of Turner's cuts came from not replacing people, and 17 were outright firings. The personality test, the bulletin board and the hearings on minorities come from the notes.")
add("Operations Inside the United States: Chaos, the Family Jewels and Watergate", [
 ("One note claims the CIA released bacteria in American cities in the 1950s as a test.", "One note claims the CIA released bacteria in American cities in the 1950s as a test. The best-documented case, off San Francisco in 1950, was the work of the navy and the army.")],
 v=[w("the Family Jewels", "Family_Jewels_(Central_Intelligence_Agency)"), w("Operation CHAOS", "Operation_CHAOS"), w("the Huston Plan", "Huston_Plan"), w("Project SHAMROCK", "Project_SHAMROCK"), w("Rex 84", "Rex_84"), w("Operation Sea-Spray", "Operation_Sea-Spray")],
 vn="The 693 pages of the Family Jewels, the 7,200 files of Operation Chaos, the approval and withdrawal of the Huston plan within five days, the reading of telegrams until 1975 and the newspaper report of 1987 on emergency plans were confirmed. Who released the bacteria was added. The allegations about cults, banks and airfields were never proved, as the text says.")
add("Covert Action: What It Means and How It Was Authorised", [
 ("After 1974 each operation needed the president's written approval and had to be reported to Congress,", "After 1974 each operation needed the president's approval and had to be reported to Congress. From 1987 the approval had to be in writing,")],
 v=[frus("the directive of June 1948", "frus1945-50Intel/d292"), ["Congressional Research Service on covert action", "https://www.everycrsreport.com/files/20110406_RL33715_95a0a4b4c887c26e03ee30170cd7772ebf043335.html"]],
 vn="The directive of 18 June 1948 and its list of activities, the law of 1974 and the legal definition of 1991 were confirmed. The text on written approval was corrected, because that rule came later. Rositzke's words and the growth of secret payments come from the notes.")
add("Counterterrorism: How the Government Organised Itself",
 v=[w("the CIA's counterterrorism centre", "Counterterrorism_Mission_Center"), ["Congress's audit office, 1997, on combating terrorism", "https://www.govinfo.gov/content/pkg/GAOREPORTS-NSIAD-97-254/html/GAOREPORTS-NSIAD-97-254.htm"]],
 vn="The CIA centre of 1986 and the count of more than forty federal agencies were confirmed. The audit report describes different lead agencies for different tasks, coordinated by the National Security Council. The military agency of 1984, the commission and the charge about watching Americans come from the notes.")
add("Counterintelligence at Home: Spy Cases and the Hunt for Moles", [
 ("A former CIA officer was charged in 1998 with telling two foreign governments that the United States had broken their codes.", "A former CIA officer, Douglas Groat, was charged in 1998 with telling two foreign governments that the United States had broken their codes. The spying charges were dropped when he pleaded guilty to trying to extort a million dollars from the CIA.")],
 v=[w("Christopher Boyce", "Christopher_John_Boyce"), w("Karl Koecher", "Karl_Koecher"), w("John Walker", "John_Anthony_Walker"), ["CBS News, July 1998, on Groat", "https://www.cbsnews.com/news/ex-cia-agent-pleads-guilty/"]],
 vn="All four cases were confirmed, and how the last one ended was added. Koecher was sent east in a prisoner exchange in 1986. The remarks on how officers advanced and the reports by Congress come from the notes.")
add("Intelligence Failures: Criticism of the Analysis",
 vs="A search found no outside source for the vice-president giving up the briefings or for the analyst's resignation letter, so these rest on the notes. The reviews of the 1950s and the remarks of the 1990s are described only in general terms and were not traced.")
add("Drugs: The Home Front and the Los Angeles Allegations",
 v=[["American Presidency Project, March 1983, on the border system", "https://www.presidency.ucsb.edu/documents/announcement-the-establishment-the-national-narcotics-border-interdiction-system"], w("Gary Webb", "Gary_Webb"), ["Christian Science Monitor, November 1996, on Deutch in Los Angeles", "https://csmonitor.com/1996/1119/111996.edit.edit.3.html"]],
 vn="The border system headed by Vice-President Bush in 1983, the newspaper series of August 1996 and Deutch's meeting in Los Angeles were confirmed. Deutch said there was no evidence of a conspiracy and that an inquiry was not finished. The prosecutor's words, the work of the 1940s and the legal opinion come from the notes.")
add("Flaps at Home: Lawsuits, Scandals and Embarrassments", [
 ("and that he never recovered.", "and that he never recovered. In 1999 a jury found against the family."),
 ("after finding he had kept secret files on an unprotected home computer.", "after finding he had kept secret files on an unprotected home computer. President Clinton pardoned him in January 2001.")],
 v=[["Salon, May 1999, on the Glickman trial", "https://salon.com/1999/05/06/cia"], ["News report, August 1999, on Deutch's clearance", "https://irp.fas.org/news/1999/08/990821-deutch.htm"], w("John Deutch", "John_M._Deutch"), ["Spokesman-Review, March 1995, on the women's case", "https://www.spokesman.com/stories/1995/mar/30/cia-settles-discrimination-suit-with-women-secret"]],
 vn="The Glickman case, the women officers' suits and Deutch's lost clearance were confirmed. The jury's verdict and the pardon were added. The settlement with the long-serving officer, the joke at headquarters and the arrest in Britain come from the notes.")
add("The Intelligence Community and Plans to Reorganise It",
 v=[["White House statement, 1992, on changes to the intelligence agencies", "https://presidency.ucsb.edu/documents/statement-press-secretary-fitzwater-organizational-changes-the-intelligence-community"], w("the army's Intelligence Support Activity", "United_States_Army_Intelligence_Support_Activity"), ["Congressional Research Service on the intelligence budget", "https://www.everycrsreport.com/reports/RS21945.html"]],
 vn="Gates's own limited changes of 1992, the commission of 1996 and the army's secret unit of 1981 were confirmed. President Bush's review of November 1991 is listed in outside archives, but its text could not be read here. That the army told neither the defence secretary nor the CIA comes from the notes.")
add("Executive Orders and Requirements: The Rules and the Task List",
 v=[w("Executive Order 11905", "Executive_Order_11905"), w("Executive Order 12333", "Executive_Order_12333"), w("the Rockefeller Commission", "United_States_President%27s_Commission_on_CIA_Activities_within_the_United_States"), ["Federation of American Scientists on the directive of 1995", "https://irp.fas.org/offdocs/pdd35.htm"]],
 vn="President Ford's order of 18 February 1976 and its ban on political assassination, the later orders of Presidents Carter and Reagan, the Rockefeller Commission of January 1975 and President Clinton's priorities of 1995 were confirmed. The older task lists and the remark about collectors come from the notes.")

assert len(R) == 26 and len({r[0] for r in R}) == 26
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
one("By 29 December 2026, 293 of the 368 had been checked against outside sources, with links and a line on what was and was not confirmed. For 35 more,",
 "By 29 December 2026, %d of the 368 had been checked against outside sources, with links and a line on what was and was not confirmed. For %d more," % (v, vs))
assert un == 0
one("are being checked in rounds, event by event. By 29", "were checked in rounds, event by event. By 29")
one("Another 14 describe the notes themselves and have no outside event to check. The other 26 are not yet checked, and each box says which kind it is.",
 "Another %d describe the notes themselves and have no outside event to check. That covers all 368, and each box says which kind it is." % vo)
open(p, 'w', encoding='utf-8').write(h)
print('checked', v, 'sought, not found', vs, 'note-only', vo, 'unchecked', un)
