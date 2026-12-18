# -*- coding: utf-8 -*-
TITLE = "Other People's Money"
LEDE = "How the financial system is built, from the committees that write its rules down to the households whose money it runs on: what each kind of body does, how money and securities move between them, and what the whole arrangement costs."

ABOUT = """
<h2>About This Map</h2>

<p class="big">Banks, insurers, pension funds, fund managers, payment systems and the bodies that regulate and grade them handle nearly all the money most people will ever have. This map sets out every layer of that system, from the international committees at the top to the saver, borrower and taxpayer at the bottom, and explains what each kind of body does for the rest.</p>

<p>The map is written for a reader with no training in finance. Each slide explains one kind of body: what it does, how it is paid, and what can go wrong, with real figures and small worked examples. Terms with a dotted underline are defined when you hover over them.</p>

<p>The map leaves out how money is created, central banking, the International Monetary Fund and the World Bank, tax havens and world trade, and gives the workings of stock markets only one slide. Central banks and the International Monetary Fund appear as a shaded box in the diagram. The index makers appear as a shaded box that opens the stock market map, which covers them and the exchanges in full.</p>


<h3>One Story in %(parts)s Parts</h3>

<p>The story has %(chapters)s chapters and %(slides)s slides, and it walks down the hierarchy one kind of body at a time. Part 1 covers what the system does and who writes and enforces the rules: the international committees, national lawmakers and regulators, and the private graders. Part 2 covers the largest banks and the systems they run for payments and for securities. Part 3 covers where the savings go: the firms that take money in, the firms that manage it, and the forms of finance beside the main system. Part 4 sets out the case against the banks: the misconduct found by courts and regulators, and the growth in their size and their hold on the law. Part 5 covers the public at the bottom, as savers, borrowers, people left outside and taxpayers, and ends with the whole structure at once.</p>

<p>To follow the story in order, press Play the story. You can also pick any chapter from the list on the left, or click a box in the diagram to go to its slide. Each chapter opens with a box holding its introduction. The box fades as the slides begin, and each slide's text appears in the panel on the right. The Read aloud control under the map reads the chapter introductions, the slides and the reference essays in turn, with the voices built into the reader's own browser; Female and Male choose the voice.</p>

<p>The buttons along the bottom play or pause, move one slide forward or back, switch chapters, change the reading speed and show or hide the slide text. Any box can be closed with its ×.</p>

<p>Slides marked <i>Regional Example</i> show one case of a wider pattern. Slides that compare countries shade every country the source reports on, in the bands shown in the key, and hovering over a country gives its figure and year.</p>


<h3>The Hierarchy Diagram</h3>

<p>The diagram in the lower left corner shows every kind of body the story covers, in %(n_tiers)s layers from top to bottom, %(n_nodes)s boxes in all. Each box gives the body's name and one line on what it does for the rest of the system. As the story plays, the box each slide is about lights up and the diagram scrolls to it, and the organisations on the map that belong to it are highlighted while all others are dimmed. Clicking a box goes to its slide. The two shaded boxes are subjects the map leaves aside; the one marked with an arrow opens the stock market map in a new tab. When the main box above is folded away, the diagram takes the whole column.</p>


<h3>What Is Drawn on Each Slide, and Why</h3>

<p>Every slide has a note headed <i>On the map</i>. It says which countries, organisations, lines and points are drawn and why. A slide draws only what its own text or source names: the organisations it names are ringed and labelled at their own headquarters, and the camera frames them. Where a source gives a figure for every country, every country it covers is shaded. Where a slide explains a general rule, nothing is shaded and the note says so. Lines between places never cross the Pacific edge of the map.</p>


<h3>The Points: Three Layers</h3>

<p><b>The directory</b> has %(orgs)s organisations with descriptions, each a circle coloured by its kind: %(n_dir)s institutions and bodies chosen by one test, and %(n_haven)s jurisdictions from a published ranking. The test is whether an organisation is among the largest or most central of its kind, or is a body the story relies on. It includes all 29 banks on the Financial Stability Board's 2025 list, the largest insurers, pension funds, state funds, asset managers, hedge funds, private equity firms, clearing houses, depositories, custodians, payment systems, rating agencies, audit networks, credit bureaus, development banks, Islamic and microfinance lenders, stablecoin issuers, lobby groups, rule-writers, regulators and deposit insurers. Exchanges, brokers and index makers are listed for completeness and covered on the stock market map. Each organisation is placed at its headquarters address and stays there at every zoom.</p>

<p><b>Secrecy jurisdictions.</b> The directory also holds every one of the %(n_haven)s jurisdictions ranked by the Tax Justice Network's Financial Secrecy Index 2025, each with its rank and secrecy score. %(n_terr)s of them are territories that are not sovereign states, such as the Cayman Islands, Jersey and the British Virgin Islands. Every jurisdiction the index ranks is included.</p>

<p><b>The dots</b> are %(pts_total)s financial institutions recorded in Wikidata, the open database behind Wikipedia: banks, insurers, exchanges, brokers, funds, depositories, clearing houses, payment systems, regulators and more. Zoom in to separate them and hover for the name, kind and country.</p>

<p>The legend can switch each kind on and off. Two filters under it narrow the organisations further: one to the core of the system by official designation, the other to the largest of each kind, which hides %(small)s smaller bodies.</p>


<h3>The Index and the Reference Library</h3>

<p>The Index sits below the search box. It lists every organisation in the directory, every country named in the story and every documented record, in alphabetical order. Beneath it is the list of chapters, and beneath that a reference library of %(n_essays)s long essays. The essays are not part of the story. Each takes one of the main criticisms of the financial system, such as rigging, laundering, bailouts or fees, and sets out the evidence on file with the documented records behind it, followed by what the evidence does not show and the strongest arguments on the other side.</p>


<h3>How to Read It</h3>

<p>Countries are shaded only while a story slide is playing. On slides that use a full dataset, a country left clear has no published figure. On other slides, a country that is not named is simply not part of that slide's source.</p>

<p>The documented records are the evidence for the claims. Each opens with a one-line summary of what it shows, then the details, and carries a source link so that a reader can check the original.</p>

<p class="mute">The Method section explains what counts as a chapter, how slides are sourced, where the data comes from and what is not covered.</p>
"""

METHOD = """
<h2>What the Map Shows</h2>

<p>The map has four parts: the story, the hierarchy diagram, the directory of organisations, and the dots from Wikidata. %(n_records)s documented records appear inside the story and the essays as evidence and can be opened on their own. The map was built on %(built)s.</p>


<h2>What Counts as a Chapter and a Slide</h2>

<p>Each chapter after the first covers one layer of the hierarchy diagram, and each slide covers one kind of body in that layer, in the order the diagram shows them, top to bottom. The first chapter explains what the system does and how to read the map, and gives two slides on the size of the banks and the two routes from saver to borrower before the story turns to the international bodies at the top. That chapter, the two chapters on the case against the banks, and the final chapter, look across the layers instead of walking down them.</p>


<h2>How Slides Are Sourced</h2>

<p>Every slide names one source, linked beneath it, and each chapter lists all of its sources. Official publications and the firms' own reports were used wherever they exist: the Financial Stability Board, the Bank for International Settlements and its committees, the World Bank, the International Monetary Fund, the Federal Reserve, the Office of Financial Research, the United States Department of Justice, Federal Trade Commission, Consumer Financial Protection Bureau and Securities and Exchange Commission, the Bank of England, and the published figures of Swift, CLS, DTCC, LCH, The Clearing House, the IFRS Foundation, ISDA, the World Council of Credit Unions, the Islamic Financial Services Board, the International Securities Lending Association, HFR, the Investment Company Institute and Tether. Lobbying figures come from OpenSecrets and Corporate Europe Observatory. The chapters on the case against the banks rest on the announcements of the United States Department of Justice and Securities and Exchange Commission, the Financial Conduct Authority, the European Commission and the New York State Comptroller, on press reports of Senate testimony and of the New York Times's reporting on a House bill, on a study of bank numbers at the University of Illinois, on the study of executive pay at Bear Stearns and Lehman Brothers by Bebchuk, Cohen and Spamann, on the Commodity Futures Trading Commission and the Consumer Financial Protection Bureau, on the Lehman examiner's testimony to the Senate, on the studies of related lending by La Porta, López-de-Silanes and Zamarripa and of political lending by Khwaja and Mian, on Associated Press and Al Jazeera reports of bank payouts and of the Sudan verdict, and on OpenSecrets for campaign money. Academic findings come from Philippon; Bazot; Jordà, Schularick and Taylor; Fichtner, Heemskerk and Garcia-Bernardo; Phalippou; Gupta, Howell, Yannelis and Gupta; Laeven and Valencia; and Banerjee, Karlan and Zinman. The count of public development banks comes from the database kept by Peking University with the French Development Agency.</p>

<p>Some facts are cited to Wikipedia articles, which in turn cite the original reports. These are: the share of American shares registered to Cede & Co. in 1998; the audit shares of the four accounting networks in Britain; the London Metal Exchange lawsuits and fine; the Bank of Russia's reserves at Euroclear; the participant counts of China's and Russia's payment systems and the volumes of India's and Brazil's; interchange fee levels; the careers of former Goldman Sachs staff in public office; Countrywide's change of regulator; the imprisonment of Kareem Serageldin; the AIG rescue; the Reserve Primary Fund; Long-Term Capital Management; the Libor scandal; the GENIUS Act; the sale of Credit Suisse; the Troubled Asset Relief Program; and the merger of Citicorp and Travelers and the repeal of the Glass-Steagall Act; and the card-fee price-fixing case. The custody totals come from the trade press, and the count of bank fines from a Boston Consulting Group study as reported by CNBC. Each is marked in its record or source line.</p>

<p>Several slides contain worked examples in round numbers: a bank's capital, netting between two banks, a card payment, an overnight loan, and a saver paying a yearly fee. These show how a rule works. They describe no real person or firm. The fee example compounds 200 a month for 40 years at 5 per cent a year, with and without a yearly charge of 1.5 per cent.</p>

<p>A few statements of general history carry no figure and no separate link: for example that the borrower has paid for credit ratings since the 1970s, that eight large audit firms became four, that a German bank failed mid-way through currency trades in 1974, that banks that failed in 2008 had been given clean audit opinions shortly before, that Iceland's and Ireland's banks were larger than their economies when they failed in 2008, and that Grameen Bank's founder shared the 2006 Nobel Peace Prize. They are widely documented and kept brief.</p>


<h2>The Hierarchy Diagram</h2>

<p>The diagram is drawn in the browser with the Mermaid library from the same data as the story, so the boxes and the slides cannot fall out of step. Each box lists the organisations in the directory that belong to it; those are the ones highlighted on the map when its slide plays. If the library cannot be loaded, the same hierarchy is shown as a plain list. The box for index makers is shaded and links to the stock market map; the box for central banks and the International Monetary Fund is shaded and has no link, because the map leaves that subject aside. Clicking a place where several markers overlap opens a list of all of them.</p>


<h2>The Country Data</h2>

<p>%(n_data_slides)s slides shade every country a dataset covers. The World Bank data was downloaded on 27 November 2026; for each country the latest year published from 2010 onward is used, so the year differs between countries and is shown on hover.</p>

<ul>
<li><b>World Bank, Global Financial Development Database:</b> deposit money banks' assets to GDP (%(bankassets_n)s countries, mostly 2021); bank net interest margin (%(nim_n)s, mostly 2021); insurance company assets to GDP (%(insassets_n)s, mostly 2020); pension fund assets to GDP (%(pension_n)s, mostly 2020); and the share of bank assets held by the five largest banks (%(conc5_n)s, mostly 2021). This database has not been updated past those years.</li>
<li><b>World Bank, World Development Indicators:</b> the share of lending to the private sector that comes from banks, calculated as domestic credit to the private sector by banks divided by domestic credit to the private sector, both as a share of GDP, for the %(bankshare_n)s countries with both figures for the same year and capped at 100; domestic credit to the private sector (%(credit_n)s); the gap between lending and deposit rates (%(spread_n)s); the average cost of sending remittances to a country (%(remcost_n)s); and account ownership (%(acct_n)s, from the Global Findex survey).</li>
<li><b>Systemic banking crises:</b> the Laeven and Valencia database published by the International Monetary Fund, covering 1970 to 2025. The map shows the number of episodes for each country, leaving aside those the authors mark as borderline: %(crises_total)s episodes in %(crises_n)s countries.</li>
</ul>

<p>Regional and income-group totals in the World Bank files are not countries and are not drawn. Nothing else was filtered out of any source.</p>


<h2>The Dots From Wikidata</h2>

<p>The dots were downloaded from Wikidata's public query service on 27 November 2026: every item recorded as an instance of one of %(n_kinds)s classes, or of any subclass, that has coordinates of its own or a headquarters with coordinates and is not recorded as dissolved. An item recorded under two classes is drawn once. The classes and the number of dots in each are: %(pts_kinds)s.</p>

<p>Wikidata is edited by volunteers. Its coverage is uneven between countries, some classes are thin (it records few clearing houses and depositories, which is why the directory lists those by hand), and its classification is its own. No entries were corrected or removed.</p>


<h2>The Directory and Its Locations</h2>

<p>Each organisation is placed at its headquarters. The 29 designated banks keep the head-office coordinates used before. For the others, the street address of the headquarters was looked up with OpenStreetMap's geocoder, and the result was kept only if it fell within 45 kilometres of the stated city; %(n_wd)s were matched from Wikidata's own headquarters coordinates and %(n_hand)s were set by hand from their published addresses. %(n_cityonly)s organisations whose address could not be matched are placed at the centre of their city, and say so on their card. Bodies in the same building are set a few dozen metres apart so that each can be clicked when zoomed in. No position changes with the zoom level.</p>

<p>Descriptions say what each body does in the system. Where a description gives a figure, the source is named on the card. The clearing houses include those on the European Union's list of authorised central counterparties that could be placed with confidence, and the main ones elsewhere. The regulators and deposit insurers are those of the largest financial centres. Neither list is complete for the world.</p>

<p>The secrecy jurisdictions are taken whole from the Tax Justice Network's Financial Secrecy Index 2025: %(n_haven)s jurisdictions, each placed at its capital or main city. The secrecy score runs from 0 to 100. The rank combines the score with the jurisdiction's share of world trade in financial services, so a large country with a middling score can rank above a small island with a high one.</p>


<h2>The Reference Library</h2>

<p>The %(n_essays)s essays cover the main criticisms of the financial system: that it is rigged for the rich, widens inequality, privatises gains and socialises losses, is concentrated in a few firms, treats crime as a cost of business, rigs its own benchmarks, launders money, writes its own rules through lobbying and the revolving door, is judged by bodies the firms pay, profits from debt, hands everyday services to buyout firms, takes a large share of pensions in fees, and shuts the poor out. Every figure in an essay comes from a documented record or a source named in the story. Each essay ends with what its evidence does not show and the main counter-arguments.</p>


<h2>What Is Not Covered</h2>

<table class="cov">
<tr><th>Subject and what the map covers</th><th>Depth</th></tr>
<tr><td><b>Rule-writers and regulators</b><div class="mute">The Financial Stability Board, the Basel Committee, the committees for markets, insurers and payments, the anti-laundering task force, accounting standards, the derivatives contract, lobbying in Washington and Brussels, the revolving door, prudential and conduct regulators, fines, and deposit insurance. Missing: the detail of national banking laws country by country.</div></td><td>Broad, one slide each</td></tr>
<tr><td><b>Graders</b><div class="mute">Rating agencies, audit firms, credit bureaus and scores. Index makers are on the stock market map.</div></td><td>One slide each</td></tr>
<tr><td><b>Banks and payments</b><div class="mute">The 29 designated banks, investment banking, dealers and derivatives, Swift, settlement systems, correspondent banks, CLS, card networks, instant and rival systems, money transfer firms. Missing: cash.</div></td><td>Broad</td></tr>
<tr><td><b>Securities systems</b><div class="mute">One slide on exchanges, brokers, market makers and high-speed traders; clearing houses, depositories, custodians and securities lending, and the repo market. Prices, trading rules and short selling in detail are on the stock market map.</div></td><td>Moderate</td></tr>
<tr><td><b>The case against the banks</b><div class="mute">Benchmark rigging and cartels; spoofing, front-running and leaked client orders; mortgage bonds sold before 2008; hidden losses and the pursuit of a whistleblower; mis-selling, payday lending and foreclosure paperwork; money laundering; banking for sanctioned governments and the Sudan verdict; help with tax evasion; bribery and the 1MDB fund; how cases end; consolidation; the 2008 rescue and bonuses; executive pay before the collapse; buybacks; lending to owners and the politically connected; the card-fee case; campaign money and the drafting of laws. Missing: cases outside the United States and Europe, which are less fully published.</div></td><td>Two chapters</td></tr>
<tr><td><b>Savings and investment</b><div class="mute">Commercial and co-operative banks, insurers, reinsurers and one insurance failure, pension funds, state funds, asset managers and common ownership, money market funds, hedge funds, private equity and private credit. Missing: concentration in insurance by country, and cross-shareholdings among the firms beyond the common owners.</div></td><td>Broad</td></tr>
<tr><td><b>Beside the main system</b><div class="mute">Public development banks, Islamic finance, microfinance, crypto-assets, stablecoins and central bank digital currencies.</div></td><td>One slide each</td></tr>
<tr><td><b>Cost and failure</b><div class="mute">The cost of intermediation in the United States and Western Europe, lending spreads and fees, fees on savings, remittance costs, private debt, accounts, banking crises by country and two failures in 2023. Missing: the crash of 2008 in detail.</div></td><td>Moderate</td></tr>
</table>

<p>The directory and the examples are weighted toward the United States and Western Europe, because the largest firms and the most detailed public records are there.</p>
"""
