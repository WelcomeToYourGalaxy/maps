# -*- coding: utf-8 -*-
# About and Method text. %(...)s values are filled in by build.py from the data.
TITLE = "Standard Procedure"
LEDE = "Police corruption behind the scenes: the bribe at the roadside, the property taken without a charge, the evidence that was put there, the report that was rewritten, the killing nobody answers for, and the colleagues who say nothing. One story, told on the map."

ABOUT = """
<h2>About This Map</h2>

<p class="big">This map sets out what police forces do out of public view, and how common each practice is. It uses figures published by governments, courts, universities and news organisations, and it quotes a handbook written for police officers that describes several of the same practices as normal working methods.</p>

<p>It is written for a reader who has never looked into the subject. It does not say that every officer is corrupt. It shows which practices are widespread enough to be measured in the thousands of cases or the billions of dollars, so that a reader can tell a rare scandal from an everyday one.</p>


<h3>One Story in %(parts)s Parts</h3>

<p>The story has %(chapters)s chapters and %(slides)s slides. Part 1 asks whom the police serve: what courts say they owe a person in danger, how much crime they solve, and how often they take bribes. Part 2 follows the money: bribes country by country, property seized without a charge, towns that live on fines, and officers who sell what they seize. Part 3 is about evidence: lying under oath, planted drugs and weapons, forced confessions, and crime figures and reports that were rewritten. Part 4 is about violence: killings by police, officers who use the job to commit sex crimes or to spy, and police units that work as organised crime. Part 5 is about the wall around all of it: the code of silence, and who pays when wrongdoing is proved. Part 6 puts the main figures side by side on three of the maps.</p>

<p>The story spends little time on how police forces are organised. Most slides carry one finding, or one group of findings of the same kind from several countries, and say what it means.</p>


<h3>The Handbook Quoted in the Story</h3>

<p>Several slides refer to Dirty Tricks Cops Use (And Why They Use Them), by Bart Rommel, published by Loompanics Unlimited in 1993. The book says it is written for the new police officer, and it defends the methods it describes. The story uses it as evidence of what was being presented to officers as ordinary technique, and sets the published figures beside it. It is one author's account, and the book itself is the only source for what it says.</p>


<h3>How to Move Through It</h3>

<p>Press Play the story to run it in order, or pick any chapter from the list on the left. The buttons at the bottom of the screen go one slide forward or back, switch chapter, pause, and change the reading speed. Each chapter opens with a box holding a one-line recap of the chapter before and the new chapter's introduction. The box can be closed with its ×. When the story boxes are closed, the map and its lists can be explored freely.</p>

<p>Words with a dotted underline are defined when you hover over them. Slides marked <i>Regional Example</i> show a general practice at work in one country or region. Slides that compare countries shade every country the source reports on, in the bands shown in the key. On those slides a country left clear has no published figure.</p>


<h3>The Layers in the List on the Left</h3>

<p><b>Police stations</b> are the worldwide building files used across this series. They come on for the slide that introduces the subject. <b>Deaths in police encounters</b> is %(fe_n)s dots, one for each death that Fatal Encounters recorded in the United States from 2000 to 2021. <b>Documented cases against police and enforcement officials in the drug trade</b> is %(enf_n)s dots, each with its court record or official source. <b>Misconduct settlements</b> is %(settle_n)s circles, one for each American city with published payment totals for 2010 to 2019, sized by the amount. Each layer comes on for the slides that use it and can be switched on and off in the list.</p>


<h3>What Is Drawn on Each Slide, and Why</h3>

<p>Each slide has a short note under its text saying what the map is showing at that moment and what has been left out. Shaded countries are either every country a source publishes a figure for, or only the countries a slide names. Labels on the map mark the places a slide describes. Ringed circles are the bodies a slide names. Diamonds mark the documented records a slide rests on.</p>

<p>The ringed circles in the list on the left are %(orgs)s bodies: international organisations, police forces and ministries, courts and inspectorates, and the researchers and news organisations whose counts the story uses. A switch shows only the largest of them.</p>

<p>Being on this map says only that a body is part of the subject, or of the record about it. Many of the bodies shown are the ones that found and published what is described.</p>

<p>The map has no chapter on reforms or remedies. Its purpose is to show the system as it is.</p>
"""

METHOD = """
<h2>Method and Sources</h2>

<p class="big">Every figure in the story is taken from a named source, and the link is on the slide. Nothing is estimated here except three pieces of arithmetic, which are listed below. Where a claim is an allegation and not a finding, the slide says so.</p>

<p>Built on %(built)s.</p>


<h2>How the Sources Were Checked</h2>

<p>The country figures and the dot and circle layers were taken from their publishers' files and every number quoted from them is counted from those files by the build.</p>

<p>The following were opened and read in full or searched for the figures quoted: Afrobarometer's Policy Paper 112; Transparency International's Global Corruption Barometer reports for Asia (2020), Latin America and the Caribbean (2019), the European Union (2021), the Middle East and North Africa (2019) and Europe and Central Asia (2016); the United States Department of Justice report on Ferguson; the National Institute of Justice survey of officers; the Bureau of Justice Statistics report on complaints; the Bowling Green State University research briefs; the Yale Law Journal abstract of The Wandering Officer; the Human Rights Watch report Illusion of Justice; Amnesty International's statement on the Special Anti-Robbery Squad; the RAND report page; ProPublica's article on drug tests; The Guardian's articles on Jon Burge and Homan Square; the BBC's report of the inspectorate's findings on crime recording; the Los Angeles Times article on crime figures; the PBS Frontline timeline of the Rampart cases; the Pew Research Center summary of crime figures; and the republished or summarised texts of the Associated Press and Washington Post investigations.</p>

<p>For the following, the publisher's page could not be opened from the build, and the figures were read from search extracts of the publisher's own text: the Institute for Justice's Policing for Profit, the National Registry of Exonerations report, Joanna Schwartz's Police Indemnification, and Transparency International's 2013 press release.</p>

<p>For individual cases, court rulings and public inquiries, the story mostly relies on the Wikipedia article for the case and the sources it cites. Those links are marked on the slides as a summary with citations. This applies to Warren v. District of Columbia, Castle Rock v. Gonzales, the Tulia arrests, the killings of Kathryn Johnston, Breonna Taylor, Walter Scott and Kian delos Santos, Marikana, the West Midlands Serious Crime Squad, Hillsborough, the Undercover Policing Inquiry, Operation Tiberius, the Daniel Morgan panel, the Mollen, Fitzgerald and Wood inquiries, Nicola Gobbo, John Connolly, Daniel Holtzclaw, Wayne Couzens, David Carrick, Louis Scarcella, the Iguala disappearances, the Rapid Action Battalion, encounter killings, parallel construction, civil forfeiture's 2014 comparison with burglary, ticket quotas, Brookside, Waldo, and the officials Meng Hongwei, Sun Lijun, Jackie Selebi, Genaro García Luna, Terry Lewis, Bernard Kerik, Lee Baca and Thitisan Utthanaphon. The original court records and reports were not opened.</p>

<p>The figures on deaths missing from American death records, deaths in police custody in India, and the Fatal Encounters list were checked for an earlier map in this series and their links were not reopened.</p>

<p>A few connecting statements are general knowledge with no link: that India and Indonesia together hold about 1.7 billion people, that the women in the Warren case had telephoned the police, that Walter Scott was running away when he was shot, that the Birmingham Six were convicted of pub bombings, and that the official account of Hillsborough first blamed supporters.</p>


<h2>Three Pieces of Arithmetic</h2>

<p>The statement that about 15 of every 100 violent crimes and about 4 of every 100 property crimes in the United States are closed multiplies two published figures for 2022: the share of crimes reported to police, from the government's victim survey, and the share of reported crimes cleared, from the FBI. The two come from different systems that define crimes slightly differently, so the result is approximate.</p>

<p>The statement that an American officer is arrested more than three times a day divides the 18,032 recorded arrest cases by the fifteen years they cover.</p>

<p>The statement that Brazil's rate of police killings is more than 600 times the United Kingdom's divides the two rates in the list used for the map.</p>


<h2>The Handbook</h2>

<p>Dirty Tricks Cops Use (And Why They Use Them), by Bart Rommel, Loompanics Unlimited, Port Townsend, Washington, 1993, ISBN 1-55950-101-4, was read in full. Everything the story attributes to it is in the book. The story paraphrases it and quotes four words. The book is a commercial paperback by one author and is not an official police manual. Its own sources are press reports and other books, which were not checked. No link to its text is given; the link on the slides is a library catalogue search.</p>


<h2>Country Figures</h2>

<p>Four slides shade countries.</p>

<p><b>Bribes paid to police.</b> The share of people who had contact with the police in the previous twelve months and paid a bribe. %(bribe_n)s countries have a figure, from six survey reports: Afrobarometer 2024/2025 for 38 African countries (to avoid a problem with the police or to obtain police assistance, including gifts and favours); Transparency International's Global Corruption Barometer country cards for 17 countries in Asia (2020), 18 in Latin America and the Caribbean (2019) and 26 in the European Union (2021); Jordan, Lebanon and Sudan from the Middle East and North Africa edition (2019); and Kazakhstan, Kyrgyzstan and Tajikistan from the Europe and Central Asia edition (2016), which asked about road police only. The questions are worded slightly differently and the years differ, so the map is not a ranking for one year. Morocco appears in two reports and the newer one is used. The Middle East and North Africa edition's figures for Palestine and Tunisia could not be matched to their country cards and are not used; Tunisia's figure is Afrobarometer's. Taiwan's 67 per cent is the figure printed in the Asia report, which highlights it. The Czech Republic's card could not be read from the European Union report and it is left clear. The United States, Canada, Russia, Australia and most of the Middle East are not in these reports.</p>

<p><b>Police and military officials and private gain.</b> World Justice Project Rule of Law Index 2025, sub-factor 2.3. Scores run from 0 to 1 and are shown multiplied by 100; a lower score is worse. %(wjp_n)s countries are drawn. The scores come from household surveys and questionnaires to local lawyers and experts. They measure what people report and are not counts of proved cases, and the sub-factor covers the military as well as the police.</p>

<p><b>People killed by police.</b> No international body publishes this. The figures are from Wikipedia's list of countries with annual rates and counts for killings by law enforcement officers: %(pk_rows)s countries and territories, each with its own year between 2014 and 2025 and its own source, which the list cites. Those sources were not opened. A rate is for every 10 million people.</p>

<p><b>Criminal actors inside the state.</b> Global Organized Crime Index 2025, published by the Global Initiative Against Transnational Organized Crime: the score for state-embedded actors, from 1 to 10, for %(sea_n)s countries. The score is an expert assessment. It covers officials of every kind and is not a measure of the police alone.</p>


<h2>The Dot and Circle Layers</h2>

<p><b>Police stations.</b> The building tile files already used by this series' other maps, read from their own address. They show buildings, not staff numbers.</p>

<p><b>Deaths in police encounters.</b> The Fatal Encounters spreadsheet: %(fe_n)s records from 2000 to 2021 with coordinates. The project stopped updating at the end of 2021. It counts every death during a police encounter, including pursuits, accidents and suicides, and it has not checked every record.</p>

<p><b>Documented cases against police and enforcement officials in the drug trade.</b> %(enf_n)s cases compiled for an earlier map in this series on the illegal drug trade: every case in that compilation in which the people charged, convicted or named by an official inquiry were police, customs, border, prison or other enforcement officials. Each carries the court record or official source it rests on and its status: convicted, indicted, under investigation or alleged. The compilation covers the drug trade only, so police corruption of other kinds is not in this layer, and it is not a complete list for any country.</p>

<p><b>Misconduct settlements.</b> The police-settlements data published by FiveThirtyEight and The Marshall Project: payment records obtained from American cities by public records request. For each city the amounts awarded in calendar years 2010 to 2019 are added up. %(settle_n)s cities have usable amounts, totalling %(settle_total)s dollars. Several cities, among them Baltimore, Atlanta, Memphis and St. Louis, supplied fewer than ten years. The compilers warn that cities define and record these payments differently, so totals should not be compared closely.</p>


<h2>The Bodies and the Records</h2>

<p>The directory holds %(orgs)s bodies and %(recs)s documented records. Each entry states what its source says and no more. The positions and web addresses of bodies are their headquarters as generally known and were not checked against a geocoder. A record is placed at the body that published it or the place it concerns. Nineteen records are taken from the drug-trade compilation described above and carry its citation without a link, except where a summary article was also opened.</p>

<p>The switch that shows only the largest bodies keeps the international organisations, the national forces and ministries, the largest city forces and the highest courts, and hides smaller forces, single universities and single news organisations.</p>


<h2>What Is Not Covered</h2>

<table class="cov">
<tr><th>Subject and what the story currently covers</th><th>Depth</th></tr>
<tr><td><b>Bribery</b><div class="mute">Survey figures for %(bribe_n)s countries; expert scores for %(wjp_n)s. Missing: any survey figure for the United States, Canada, Russia, Australia, most of the Middle East and most of central Asia; the size of bribes; bribery of senior officers by businesses.</div></td><td>Moderate</td></tr>
<tr><td><b>Lawful taking of money</b><div class="mute">Forfeiture totals for the United States; three American towns. Missing: forfeiture and fines outside the United States; overtime and pension fraud; police procurement and contracts; private pay for off-duty work.</div></td><td>United States only</td></tr>
<tr><td><b>Crimes by officers</b><div class="mute">One American count of arrests; %(enf_n)s drug-trade cases worldwide. Missing: any count of arrests of officers outside the United States; theft from evidence stores; domestic violence by officers.</div></td><td>Moderate for the United States; examples elsewhere</td></tr>
<tr><td><b>False evidence and confessions</b><div class="mute">One American study of wrongful convictions; cases in the United States, Britain, Russia, South Africa, the Philippines, Thailand, Nigeria and India. Missing: any measure of how often evidence is planted or testimony is false, which does not exist; wrongful convictions outside the United States; China, the Gulf states and most of Africa and Latin America, where no court or inquiry has published findings.</div></td><td>Examples only</td></tr>
<tr><td><b>Police records and statistics</b><div class="mute">England and Wales, Los Angeles, New York, Hillsborough, American death records. Missing: audits of crime recording in other countries; the handling of rape reports; untested evidence.</div></td><td>Thin</td></tr>
<tr><td><b>Killings by police</b><div class="mute">A volunteer-kept list for %(pk_rows)s countries; American prosecutions; staged shootouts in four Asian countries. Missing: most of Africa, China, Russia and central Asia; deaths in custody for most countries; prosecutions of officers outside the United States.</div></td><td>Moderate</td></tr>
<tr><td><b>Sexual offences, stalking and spying</b><div class="mute">Two American press counts; cases in the United States and Britain. Missing: any count outside those two countries; political surveillance by police in other countries.</div></td><td>Thin</td></tr>
<tr><td><b>Police as organised crime</b><div class="mute">Expert scores for %(sea_n)s countries; cases in Mexico, Brazil, the United States, Türkiye and Papua New Guinea; convicted chiefs and ministers in nine countries. Missing: any measure specific to police; Russia, central Asia, West Africa and South-East Asia beyond the cases named.</div></td><td>Moderate</td></tr>
<tr><td><b>Silence and impunity</b><div class="mute">One American survey of officers; inquiries in New York, Queensland, New South Wales and London; American figures on complaints, dismissals and damages. Missing: surveys of officers elsewhere; complaint and discipline figures outside the United States; the role of police unions, prosecutors and politicians, which the story mentions only in passing.</div></td><td>Moderate for the United States; examples elsewhere</td></tr>
</table>

<p>Most of the measured evidence is American, British or Australian. That is where audits, public inquiries and press investigations have been held and published. It does not show that these countries are worse than others. A country with no audit has no figures to put on a map.</p>
"""
