# -*- coding: utf-8 -*-
TITLE = "Signed Off"
LEDE = "Critical nodes: the single points of failure a killing must pass through before it is counted, solved and punished, and the other signatures that everything else rests on. One story, told on the map: first how one signature comes to carry thousands of lives, then the chain from the body to the courtroom, then the same weak point everywhere else it sits."

ABOUT = """
<h2>About This Map</h2>

<p class="big">Between a dead body and a prison sentence stand a handful of single people: the one who names the cause of death, the laboratory analyst, the detective, the prosecutor and the judge. At most of these desks nobody repeats the work. This map shows what that design does to the record of who was killed and who was punished for it, and then shows the same design under birth records, safety certificates, company accounts and science.</p>

<p>I built it for a reader who has never been taught how a death is certified or how a criminal case is put together. The first two chapters make no accusation. They set out the idea of a critical node and the chain of seven desks, so that the later chapters can be read without stopping.</p>

<p>The words come from engineering. A <b>critical node</b> is a point everything has to pass through. A <b>single point of failure</b> is a part with no spare. A <b>common-cause failure</b> is one flaw that spoils many results at once. A <b>look-back review</b> is the work of going back through everything a failed node ever signed. The map asks four questions of each job: how many cases pass through one person, whether the evidence survives an error, whether anyone checks, and how far back the damage reaches. The answer is that job's exposure.</p>


<h3>One Story in %(parts)s Parts</h3>

<p>The story has %(chapters)s chapters and %(slides)s slides. Part 1 is the blueprint: what a critical node is and the chain a killing passes through. Part 2 is the body: deaths that are never recorded, the person who names the cause, and the evidence that is buried or burned. Part 3 is the evidence: the laboratory analyst, the evidence store and the expert witness. Part 4 is the case: the detective, the prosecutor, the judge and the court interpreter. Part 5 is the same weak point elsewhere: the registrar, the judge who appoints a guardian, the land register and the statistician, then the safety certifier, and the auditor, rating agency and journal. Part 6 is the look-back: what a review finds, what it costs the signer, and the nodes in order of exposure. The last chapter puts the whole chain in one view and ends on four slides of the bodies that set the rules for these desks, with the published figure for each one's share of its field where one exists.</p>

<p>To follow the story in order, press Play the story. You can also pick any chapter from the list on the left. Each chapter opens with a box holding a one-line recap of the chapter before, the new chapter's introduction and a passage headed <i>What the Slides Show</i>. The box fades as the slides begin, and each slide's text appears in the panel on the right.</p>

<p>The buttons along the bottom play or pause, move one slide forward or back, switch chapters, change the reading speed and show or hide the slide text. Words with a dotted underline are defined when you hover over them. Any box can be closed with its ×.</p>

<p>Slides marked <i>Regional Example</i> show one case of a wider pattern. Slides that compare countries shade every country the source reports on, in the bands shown in the key, and hovering over a country gives its figure and year.</p>


<h3>What Is Drawn on Each Slide, and Why</h3>

<p>Every slide has a note headed <i>On the map</i>. It says which countries, organisations, lines and points are drawn and why. A slide draws only what its own text or source names. Where a source gives a figure for every country, every country it covers is shaded. Where a slide explains a general rule, nothing is shaded and the note says so. Lines between places never cross the Pacific edge of the map.</p>


<h3>The Points: Three Layers</h3>

<p><b>The directory</b> has %(orgs)s organisations with descriptions, each a ringed circle. I chose them by one test: the body writes a standard for one of the desks in the story, inspects or accredits them, runs one of the largest of them, supplies a method the others use, or produced a count or review the story rests on. Being in the directory means a body is a significant part of this system or of the record about it, not that it has done anything wrong.</p>

<p><b>The documented records</b> are %(recs)s diamonds, one for each piece of evidence the story uses: a court order, an audit, a public inquiry, a study or a published count. Each opens with a description, what it shows and a link to the source.</p>

<p><b>The dots</b> are %(pts_total)s courts, courthouses, police stations, law enforcement agencies, morgues, prosecutors' offices, forensic institutes and coroners' courts, election commissions, judicial councils and anti-corruption agencies recorded in Wikidata, the open database behind Wikipedia. These are the buildings where the desks in the story sit. Zoom in to separate them and hover for the name, kind and country.</p>

<p>The legend can switch each kind on and off. <i>Show only the largest of each kind</i> hides %(small)s smaller bodies. <i>Show only the bodies that set the rules</i> leaves the %(n_top)s bodies named on the story's last four slides.</p>


<h3>The Index and the Two Chapter Lists</h3>

<p>The index under the search box lists every organisation in the directory, every country named in the story and every documented record, in alphabetical order. Beneath it are two lists of the same %(chapters)s chapters. The first follows the story in order. The second, <i>Find Your Region in the Story</i>, groups chapters by where their slides are set.</p>


<h3>How to Read It</h3>

<p>Countries are shaded only while a story slide is playing. On slides that use a full dataset, a country left clear has no published figure. On other slides, a country that is not named is simply not part of that slide's source.</p>

<p>The map does not say that any particular death was a killing or that any particular person at one of these desks acted wrongly, beyond what a court, inquiry or audit has found. Its subject is the design: one signature, no second check, and evidence that does not last.</p>

<p class="mute">The Method section explains what counts as a chapter, how slides are sourced, where the data comes from and what is not covered.</p>
"""

METHOD = """
<h2>What the Map Shows</h2>

<p>The map has four layers: the story, the directory of organisations, the documented records and the dots from Wikidata. I work on this map alone, and it was built on %(built)s.</p>


<h2>What Counts as a Chapter</h2>

<p>Chapters 1 and 2 explain the idea and the chain. Each later chapter takes one desk and asks the same four questions of it. A single scandal does not make a chapter. A case appears only inside a slide, and where a slide rests on one country it is marked <i>Regional Example</i>; there are %(n_reg_slides)s such slides. Where several cases of the same kind exist they are shown together on one slide, so that the pattern and not the incident is the subject.</p>

<p>The seven desks are a simplified outline. Legal systems differ: in some countries a prosecutor or a judge directs the police from the start, and in some the forensic doctor works for a court. The outline of who certifies deaths in different regions is general background and is not tied to a single source.</p>


<h2>How Slides Are Sourced</h2>

<p>Every slide names one source, linked beneath it, and each chapter lists all of its sources. Each figure was read from its source on the build date. Primary sources used directly are the United Nations Office on Drugs and Crime, the World Health Organization, UNICEF, the World Bank, the United States Bureau of Justice Statistics, the Maryland Attorney General, the Massachusetts Supreme Judicial Court, The Lancet, PLOS ONE, Fair Trials, Scientific American, the House of Commons Public Accounts Committee, the United Kingdom's Financial Reporting Council, INTERPOL, ILAC and news reports from Australia, Mexico, the United Kingdom and the United States. The guardianship figures come from news summaries of a United States Senate committee report and a National Council on Disability report, the House of Lords finding on Eurofins from a published summary of the committee's report, and the evidence-room counts from local news reports of each audit.</p>

<p>Many of the case figures were read from Wikipedia articles that summarise court rulings, public inquiries and official reports, and not from the original documents. That applies to the Shipman Inquiry, the Gilchrist, Zain, Smith, Motherisk and Randox cases, the hair-comparison review, the National Registry of Exonerations, the death-row count, the Burge and Luzerne County cases, Imbler v. Pachtman, the Post Office convictions, the Meadow testimony, the autopsy and cremation rates, the Global Corruption Barometer, the product-safety cases, Wirecard, the rating agencies, Greece, Kenya, retractions and the Minnesota Protocol. Each slide links the article used.</p>

<p>A few details come from general knowledge and were not read from a source on the build date: that the first 737 MAX crash killed 189 people, giving 346 with the second; that Sally Clark's trial was in 1999; that Biomedical Tissue Services was based in New Jersey and took tissue at funeral homes; that San Joaquin County's two forensic doctors resigned in 2017; that one judge signs a guardianship order; and that the international list of causes of death has a code, R96, for other sudden death, cause unknown. The estimate that at least 4.1 per cent of people sentenced to death in the United States are innocent was read from a Wikipedia summary of the 2014 study, not from the study.</p>

<p>The ranking of nodes by exposure on the slide <i>The Nodes in Order of Exposure</i> is my own judgement, reached by applying the four questions to the cases shown. It is not a published measure. The village with one healer is a worked example I wrote.</p>


<h2>The Country Data</h2>

<p>Five slides shade every country a source reports on:</p>
<table class="cov">
<tr><th>Series</th><th>Countries</th><th>Source</th></tr>
<tr><td>Intentional homicides per 100,000 people</td><td>%(hom_n)s</td><td>World Bank, from UNODC</td></tr>
<tr><td>Deaths registered with a cause, per cent</td><td>%(dreg_n)s</td><td>World Bank, from WHO</td></tr>
<tr><td>Registered deaths given an ill-defined cause, per cent</td><td>%(illdef_n)s</td><td>WHO Global Health Observatory</td></tr>
<tr><td>Births registered, children under five, per cent</td><td>%(breg_n)s</td><td>World Bank, from UNICEF</td></tr>
<tr><td>Statistical performance score, 0 to 100</td><td>%(spi_n)s</td><td>World Bank</td></tr>
</table>
<p>Each is the latest year available from 2005 onward, so years differ between countries and some are old; the year is shown when hovering. All were downloaded from the World Bank and World Health Organization data services on %(built)s. Nothing was filtered out. Territories that are not in the map's list of countries are not drawn.</p>

<p>Several figures in the story have no country file behind them and are given only as text: conviction rates by region, autopsy and cremation rates, the bribery survey, and the count of countries with trial waivers.</p>


<h2>The Dots From Wikidata</h2>

<p>The dots are every item in Wikidata that has map coordinates and is recorded as one of these kinds, including items recorded under a narrower kind: %(pts_kinds)s. An item recorded under two kinds is drawn once. Wikidata is filled in by volunteers and is far from complete. It has many more entries for Europe and North America than for the rest of the world, and it records only a handful of forensic laboratories and prosecutors' offices. The dots show where the record exists, not how many such offices there are. They were downloaded on %(built)s.</p>


<h2>The Directory</h2>

<p>The %(orgs)s organisations were chosen by the test given in About. Their descriptions, founding roles and headquarters cities are from my own knowledge of each body and its website, not from a source checked on the build date, and each is placed at the centre of its headquarters city. Three placements are approximate because the body has no single public headquarters: the Committee on Publication Ethics (shown in London), the International Committee of Medical Journal Editors (shown in Philadelphia) and Springer Nature (shown in Berlin). Private laboratories other than those named, police unions, prosecutors' offices of individual cities and most national forensic services are not listed.</p>


<h2>The Bodies on the Last Four Slides</h2>

<p>No published ranking of the bodies most responsible for these desks exists, so the %(n_top)s on the closing slides are my selection. For each I looked for a published figure showing how much of its field it covers. The slides quote the ones found:</p>
<table class="cov">
<tr><th>Body or group</th><th>Figure quoted</th><th>Source</th></tr>
<tr><td>World Health Organization</td><td>Its list of causes used by all member states; 117 report deaths in its codes</td><td>WHO</td></tr>
<tr><td>INTERPOL</td><td>195 members; DNA database of 280,000 profiles from 87 countries</td><td>INTERPOL</td></tr>
<tr><td>International Association of Prosecutors</td><td>183 member organisations in 177 countries</td><td>Its own website</td></tr>
<tr><td>ILAC and its accreditors</td><td>121 bodies in 122 economies; 93,000 laboratories accredited</td><td>ILAC</td></tr>
<tr><td>US crime laboratories</td><td>88 per cent accredited (2014); 3.3 million requests (2020)</td><td>US Bureau of Justice Statistics</td></tr>
<tr><td>Accreditors of US death offices</td><td>About 90 and 40 offices, of more than 2,000</td><td>National Academies meeting, 2024</td></tr>
<tr><td>China's police forensic institute</td><td>DNA database of 68 million profiles (2018)</td><td>Griffith University study</td></tr>
<tr><td>India's forensic laboratories</td><td>7 central, 32 state, 97 regional; backlog not counted nationally</td><td>Study of parliamentary answers</td></tr>
<tr><td>South Africa's police laboratory</td><td>More than 140,000 DNA cases waiting (2025)</td><td>Parliament of South Africa</td></tr>
<tr><td>Brazil's DNA network</td><td>22 states and the Federal District, on FBI software</td><td>Brazilian state governments</td></tr>
<tr><td>Eurofins</td><td>Over 80 per cent of outside forensic work in England and Wales</td><td>House of Lords committee, 2026</td></tr>
<tr><td>Suppliers of forensic DNA products</td><td>Top five hold over half the market</td><td>Commercial market study</td></tr>
<tr><td>Four audit networks</td><td>98 per cent of FTSE 350 audit fees (2024)</td><td>UK Financial Reporting Council</td></tr>
<tr><td>Auditing standards board</td><td>About 130 jurisdictions</td><td>IAASB</td></tr>
<tr><td>Three rating agencies</td><td>About 97 per cent of ratings</td><td>Wikipedia summary of US regulator</td></tr>
<tr><td>Five publishers</td><td>Over half of papers published in 2013</td><td>PLOS ONE study</td></tr>
<tr><td>Committee on Publication Ethics</td><td>12,500 members in 103 countries; advisory</td><td>Springer Nature</td></tr>
<tr><td>Aviation authorities of the US and EU</td><td>The two makers they certify deliver about 93 per cent of new airliners</td><td>AirInsight</td></tr>
<tr><td>International Union of Notaries</td><td>93 member notariats</td><td>Its own website</td></tr>
<tr><td>World Bank</td><td>About 800 million people without official identification</td><td>World Bank</td></tr>
<tr><td>International Association of Judges</td><td>93 national associations</td><td>Wikipedia</td></tr>
<tr><td>US Department of Justice</td><td>94 federal prosecutors' offices, heads appointed by the president</td><td>Wikipedia</td></tr>
<tr><td>Coroners of England and Wales</td><td>174,900 deaths reported in 2024; post-mortem in 46 per cent</td><td>UK Ministry of Justice</td></tr>
<tr><td>ISO</td><td>About 175 national member bodies</td><td>Wikipedia</td></tr>
<tr><td>European Network of Forensic Science Institutes</td><td>71 laboratories in 39 countries</td><td>Wikipedia</td></tr>
<tr><td>Investigative Committee of Russia</td><td>About 19,000 staff; answers to the president</td><td>Wikipedia</td></tr>
<tr><td>Medical journal editors' committee</td><td>5,570 journals say they follow it</td><td>Wikipedia</td></tr>
<tr><td>US Food and Drug Administration</td><td>46 per cent of budget from industry fees</td><td>Wikipedia</td></tr>
<tr><td>UN Office on Drugs and Crime</td><td>Homicide figures for 202 countries and territories</td><td>UNODC</td></tr>
<tr><td>UN Statistics Division</td><td>Tracks 230 countries; 68 per cent register nine deaths in ten</td><td>UN Statistics Division</td></tr>
<tr><td>US standards institute</td><td>217 forensic standards; about 280 adopters; voluntary</td><td>NIST</td></tr>
<tr><td>Netherlands Forensic Institute</td><td>Most forensic work in Dutch criminal cases</td><td>Its own website</td></tr>
<tr><td>Colombia's forensic medicine institute</td><td>Sole national body by law; about 35,000 autopsies a year</td><td>Colombian press and law</td></tr>
<tr><td>Japan's police</td><td>Autopsy for 11.7 per cent of unusual deaths (2014)</td><td>Press report of police figures</td></tr>
</table>

<p>Two of these figures are weak. The share of the DNA product suppliers comes from one commercial market report; a second report gives the largest supplier 17 per cent and a third gives no shares. For the inspection firms the market reports disagree so widely, from under 12 per cent for the top five to nearly half, that the slide quotes the range and no single figure. The South African, Brazilian and Chinese figures describe the size or backlog of a national service, not its share of the country's forensic work.</p>

<p>For some bodies I found a figure for their size but left it off the slides because it does not measure their hold on a field: the identification association (over 6,000 members), the forensic science academy (members in over 70 countries), Germany's federal criminal police (about 7,100 staff), the Commission on Missing Persons (20,473 people identified by DNA by 2018), the International Monetary Fund's data standard (65 subscribing countries), the European Medicines Agency (approvals valid in 30 countries) and Eurostat (27 member states and 4 others). The United Kingdom's and Australia's accreditors are each their government's one recognised national accreditation body. These come from Wikipedia.</p>

<p>The American prosecutors' association says it has over 5,500 members among about 2,700 prosecutors' offices; that is in its directory entry and not on a slide. The bodies still included on their stated role alone, with no figure found after several searches, are: the United Nations human rights office; the Red Cross; the British Home Office; the American laboratory accreditor, which does not publish a count of the forensic laboratories it accredits that I could find; Mexico's federal prosecution service; the United Kingdom's audit regulator; and the United States court body named on the guardianship slide. I found no published figure for who does most forensic work in the Middle East or most of Africa and Latin America.</p>


<h2>What Is Not Covered</h2>

<table class="cov">
<tr><th>Subject</th><th>Coverage</th></tr>
<tr><td><b>Death registration and cause of death</b><div class="mute">World data on registration and ill-defined causes; one study of garbage codes. Missing: country-by-country figures on who certifies deaths and with what training.</div></td><td>Good for registration, thin for certifiers</td></tr>
<tr><td><b>Coroners and medical examiners</b><div class="mute">The United States census of offices, the Maryland audit, the Shipman case. Missing: comparable counts for any other country; forensic medicine in Africa, the Middle East and most of Asia.</div></td><td>United States and England only</td></tr>
<tr><td><b>Forensic laboratories</b><div class="mute">Eight laboratory failures in four English-speaking countries, the hair-comparison review. Missing: laboratory failures elsewhere, which have rarely been counted in public; backlogs of untested evidence outside the United States.</div></td><td>Moderate, English-speaking</td></tr>
<tr><td><b>Police, prosecutors and judges</b><div class="mute">Exonerations and death-row cases in the United States, detention in Japan, trial waivers in 90 countries, one judicial bribery case. Also four police evidence rooms in the United States, the court interpreting contract in England and Wales and one overturned plea in the United States. Missing: evidence stores and interpreters elsewhere, immigration courts, and wrongful convictions outside the United States and United Kingdom.</div></td><td>Moderate</td></tr>
<tr><td><b>Killings by the state</b><div class="mute">Five countries with a published count. Missing: most countries, and enforced disappearance.</div></td><td>Thin</td></tr>
<tr><td><b>Other desks</b><div class="mute">Birth registration, guardianship in the United States, the world figure for registered land, statistical offices, one medicine, one aircraft, three structures, one audit, the rating agencies, journal retractions, one election. Missing: guardianship outside the United States, cases of land registry fraud, medical device approval, building control in general, and election administration beyond one case.</div></td><td>Examples only</td></tr>
</table>

<p>The examples are weighted toward the United States, the United Kingdom, Canada and Australia. That is where courts, public inquiries and auditors have published counts of the cases a failed node touched. It does not show that these failures are more common there. A country with no example on this map is a country where no such count was found.</p>
"""
