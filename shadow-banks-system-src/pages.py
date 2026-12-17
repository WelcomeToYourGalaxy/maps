# Title, About and Method text. Counts are filled in by build.py from the data, so the pages cannot drift from the map.
TITLE = "Banks in All but Name"
FILE = "shadow_bank_system.html"
LEDE = "Shadow banks do a bank's work without a bank's rules, and now hold more than half of the world's financial money. Who lets them, who rescues them, and who is left carrying the risk, from the top of the system down."
KEY_STORY = "It starts with what a shadow bank is, then climbs down a ladder of five rungs: the world bodies, national governments, the havens, the firms and the street. It ends with what the gap in the rules is used for. Click a chapter to start there."
KEY_CHART = "A bird's-eye chart of the five rungs and every kind of body on them. It follows the slides while the story plays."

def about(S):
    return """
<h2>About This Map</h2>

<p class="big">A bank takes in money that people expect to get back and lends it out for years. A shadow bank does the same without being a bank. At the end of 2025 firms outside the banks held 298.1 trillion dollars, 52.5 per cent of all the money and investments held by the world's financial firms. This map shows what those firms are, who decides the rules for them, who rescues them, and what all of that means for a person with a pension, a job or a loan.</p>

<p>It is written for a reader who has never been taught any of this. It uses everyday words, gives the trade name for a thing only after saying what the thing is, and works through small sums in round numbers. The first part is the most technical, because it explains the idea. The later parts are about governments, firms and people.</p>


<h3>One Story, From the Top of the Ladder Down</h3>

<p>The story has %(nparts)d parts, %(nch)d chapters and %(nsl)d slides. It treats shadow banking as one system with five rungs, and takes them in order from the top.</p>

<ul>
<li><b>The idea.</b> The bargain every bank accepts, the same work done without it, how loans are bundled and sold, the kinds of firm, and the ladder itself.</li>
<li><b>Rung 1, world bodies.</b> The committee in Basel that writes strict standards for banks only, and the board that counts shadow banks and can order no one.</li>
<li><b>Rung 2, national governments.</b> Where lawmakers, regulators and courts have let the rules stop, in the United States, China, India and Britain, and the five rescues mounted with public money.</li>
<li><b>Rung 3, the havens.</b> The Cayman Islands, Luxembourg, Ireland and Bermuda, where funds and promises are registered far from their managers.</li>
<li><b>Rung 4, the firms.</b> The few giants at each link, the banks that built and finance the system, funds that bet with borrowed money, and lenders that value their own loans.</li>
<li><b>Rung 5, the street.</b> The saver, the worker and the borrower.</li>
<li><b>The verdict.</b> What the gap in the rules is used for: money that moves where no one asks questions, and a system that pays most to those who already have most.</li>
<li><b>The whole ladder.</b> The five rungs read as one chain of cause.</li>
</ul>

<p>Each chapter on a rung ends its introduction with a short passage headed <i>What this rung hands down</i>, so that the reader can see how a decision at one level becomes a fact of life at the next. On the bottom rung the passage is headed <i>What arrives at this rung</i>.</p>

<p>To follow the story in order, press Play the story. You can also pick any chapter from the list on the left. Each chapter opens with a box holding a one-line recap of the chapter before, the new chapter's introduction and a passage on what its slides show and why each matters. The box fades as the slides begin, and each slide's text appears in the panel on the right.</p>

<p>The buttons along the bottom play or pause, move one slide forward or back, switch chapters, change the reading speed and show or hide the slide text. Pressing <i>On the map</i> at the top of a slide leaves only the note saying what the map is drawing, and <i>Show the slide text</i> brings the text back. Words with a dotted underline are defined when you hover over them. Any box can be closed with its ×.</p>


<h3>The Chart of the System</h3>

<p>While the story plays, a chart sits at the lower left of the screen. It has two views. <i>The Ladder</i> shows every kind of body on the five rungs, each with a line on what it does for the rest. <i>The Money's Path</i> follows one saver's money from the pay packet to a gain, a loss or a rescue. The chart follows the slides: the boxes a slide is about light up, and the chart moves to them. It can be dragged, zoomed with the mouse wheel, enlarged to the full height of the screen or folded away. Clicking a box in <i>The Ladder</i> rings the organisations of that kind on the map. Outside the story it opens from the key.</p>


<h3>Hearing the Story Read Aloud</h3>

<p>The <i>Read aloud</i> control at the top of the screen reads each chapter introduction and each slide in turn, and moves to the next when it finishes. With an essay from the reference library open, it reads the essay, and returns to the story when the essay is closed. <i>Female</i> and <i>Male</i> choose the voice. The voices are the ones built into the reader's own browser and device, so they differ from one computer or phone to another, and a device with only one English voice will use it for both. Pressing the control again stops the reading.</p>


<h3>What Is Drawn on Each Slide, and Why</h3>

<p>Every slide has a note headed <i>On the map</i>. It says which countries, organisations, lines and points are drawn and why. A slide draws only what its own text or source names. Where a source gives a figure for every country it covers, every one is shaded; %(nser)d slides do this. Where a slide explains a general rule with a worked example, nothing is shaded and the note says so. The organisations a slide names are ringed, and a line joins places only where the slide describes money or a decision passing between them. Slides marked <i>Regional Example</i> show one country's case of a wider pattern. There are %(nreg)d of them, and %(nregus)d are from the United States or Britain, because those are the countries where courts, regulators and auditors have published the most detailed accounts.</p>


<h3>The Points: Two Layers</h3>

<p><b>The directory</b> has %(norg)d organisations with descriptions: the largest asset managers, private lenders, hedge funds and the banks that finance them; the pension funds and insurers whose money it is; the firms in the record that collapsed, were rescued or were convicted; the central banks, regulators and courts that set the terms; the trade associations; and the auditors and researchers whose work is cited. Being in the directory means an organisation is a significant part of the system or of the record about it.</p>

<p><b>The dots</b> are %(ndots)s hedge funds, private equity firms, asset managers, investment companies, trust companies, pawnbrokers and microfinance organisations recorded in Wikidata, the open database behind Wikipedia. Zoom in to separate them and hover for the name, kind and country.</p>

<p>The key can switch each kind on and off. <i>Show only the largest of each kind</i> hides %(nsm)d smaller bodies. <i>Show only the bodies with the most weight</i> leaves the %(ntop)d bodies of the closing slide. Place names are switched on and off in the basemap box on the right, below the choice of basemap and of globe or flat map.</p>


<h3>The Index, the Records and the Reference Library</h3>

<p>The Index sits below the search box. It lists every organisation in the directory, every country named in the story and every documented record, in alphabetical order. There are %(nex)d documented records. Each opens with one line on what it shows, then the detail, then a link to the source so that a reader can check the original.</p>

<p>The Reference Library of %(ness)d long essays has its own box at the lower left of the screen. The essays are not a second telling of the story. Each takes one criticism of shadow banking, such as who is rescued, how the rules were kept away or what buyouts do to jobs, and sets out the whole case for it in one piece of continuous reading.</p>

<p class="mute">The Method section explains what counts as a chapter, how slides are sourced, where the data comes from, how much of the system is mapped and what is not covered.</p>
""" % S

def method(S):
    return """
<h2>What the Map Shows</h2>

<p>The map has three layers: the story, the directory of organisations and the dots from Wikidata. Documented records appear inside the story as evidence and can be opened on their own. The figures were checked between 15 and 17 December 2026.</p>


<h2>What Is Meant by Shadow Banking</h2>

<p>The term was coined in 2007 for firms that carry out the functions of banks outside the regulated banking system. Since October 2018 the Financial Stability Board has written 'non-bank financial intermediation' in its place. The Board's widest measure counts every financial firm that is not a bank, a central bank or a public financial institution, which includes insurers and pension funds. Its narrow measure counts only the part that involves bank-like risks. The story uses the wide figure for the size of what sits outside the banking rules and says when it means the narrow one. It also covers things the Board's figures do not: informal and unlicensed lending, illegal underground banking, hawala and crypto firms. These are included because they do a bank's work outside the banking rules, and the text says each time which of them is lawful and which is not.</p>


<h2>What Counts as a Chapter</h2>

<p>The chapters follow the rungs of the system from the top down: world bodies, national governments, the havens, the firms and the street, followed by two chapters on what the gap in the rules is used for and a closing summary. Each chapter covers one rung or one part of a rung. A single scandal, fine or failed firm does not make a chapter. A case appears only as a slide marked <i>Regional Example</i>, and only where it shows something the chapter has already explained. There are %(nreg)d such slides.</p>


<h2>How Slides Are Sourced</h2>

<p>Every slide that states a published fact names one source, linked beneath it, and each chapter lists further reading. Official publications are used wherever they exist: the Financial Stability Board's Global Monitoring Report on Nonbank Financial Intermediation 2026, its Report on Vulnerabilities in Private Credit and its press releases of October 2018 and February 2019; the World Bank; the Bank for International Settlements; the International Monetary Fund; the Federal Reserve Bank of Boston; the Federal Deposit Insurance Corporation; the Financial Crimes Enforcement Network; the Government Accountability Office; the Congressional Research Service; the Bank of England; the European Central Bank; and Executive Order 14330 of 7 August 2025.</p>

<p><b>Figures taken at one remove.</b> ALIRT's figures on privately owned insurers and the Financial Stability Oversight Council's on reinsurance are quoted from Insurance Business. The Cayman shares of American private fund assets are the Securities and Exchange Commission's, quoted from the law firm Walkers. The Fifth Circuit's ruling and the rule it struck down are described from a note by the law firm Morrison Foerster. The dates of the Financial Stability Oversight Council's designations are from the Congressional Research Service. The Ayash and Rastad study of buyouts is quoted from Institutional Investor. The 876 per cent figure for two Kenyan lending apps is from TechCrunch. The figure of about 12.5 trillion dollars in American workplace retirement accounts is from Bloomberg, and the date of the Labor Department's proposed rule is from the Economic Policy Institute. The Financial Stability Board's default figures for private lending are quoted from Wealth Professional.</p>

<p><b>Facts cited to Wikipedia articles</b>, which in turn cite the original documents: the Commodity Futures Modernization Act; AIG; Long-Term Capital Management; the Reserve Primary Fund and the 2008 guarantee of money market funds; structured investment vehicles; Northern Rock; the September 2019 repo episode; BlackRock; Archegos; carried interest; S.A.C. Capital; private credit, First Brands and Tricolor; shadow banking in China, Zhongzhi, Evergrande and peer-to-peer lending; IL&FS; Greensill Capital; Toys "R" Us; payday lending and Wonga; hawala; Terra, Celsius, Three Arrows Capital, FTX and Tether; and the origin of the term 'shadow banking'.</p>

<p><b>Worked examples and illustrations.</b> %(nw)d slides are built on round numbers or on lists drawn from earlier chapters: the 100 dollars placed in a bank and in a fund, the 1,000 home loans bundled and sold, the seven kinds of firm, the bet with borrowed money, two and twenty, the buyout, the four doors and the closing comparison. The sums are arithmetic made to show a rule. They describe no real person or firm, and each slide's note says so. The slides on private lending, the manager's tax bill and the payday loan work a sum in round numbers beside published facts. The slides on underground banking and hawala open with an invented customer to show how the method works; the figures that follow are published ones.</p>

<p><b>Statements from general knowledge.</b> Some statements carry no figure and no separate link because they are widely documented: that the Financial Stability Board, the Basel Committee on Banking Supervision and the Bank for International Settlements are based in Basel; that the Board was set up in 2009 by the Group of Twenty and has no power to bind its members; that the Basel standards apply to banks, were tightened after 2008 and have been written into the law of member countries; that American deposits are insured up to 250,000 dollars; that a fund approved in one European Union country may be sold in the others; that American insurers are regulated by the states; that three agencies grade most bonds and are paid by the issuer; that many institutional investors may hold only highly graded bonds; that Apollo founded Athene in 2009 and that Blackstone, KKR and Carlyle own or manage money for insurers; that most Indian non-bank finance companies may not take ordinary deposits; and that hedge funds, buyout funds and private lending funds are open by law only to institutions and wealthy individuals.</p>


<h2>The Country Data</h2>

<p>%(nser)d slides shade every country a dataset covers, and further figures appear only on the country cards. All were downloaded from the publishers' public services on 15 and 16 December 2026. For each country the latest year published is used, so the year can differ between countries and is shown on hover. Regional and income-group totals in the files are not countries and are not drawn. Nothing else was filtered out.</p>

<ul>
<li><b>Share of financial assets held outside banks</b>, <b>non-bank financial assets as a percentage of output</b>, <b>non-bank financial assets in dollars</b> and <b>banks' share</b> (Financial Stability Board, underlying data for the 2026 dashboard): 28 jurisdictions, end of 2025. The Board collects data from 29; it publishes none for Russia. Its totals for the euro area and for country groups are quoted in the text and not drawn. The <b>change in the non-bank share since 2008</b> is the 2025 figure minus the 2008 figure from the same file, in percentage points.</li>
<li><b>Share of credit to households and businesses that does not come from domestic banks</b> (Bank for International Settlements, credit to the non-financial sector): %(nbis)d economies, latest quarter. The remainder includes bonds, loans from non-bank lenders and loans from abroad, which is why Luxembourg, Ireland and the Netherlands rank high.</li>
<li><b>Investment fund assets as a percentage of output</b> (World Bank, Global Financial Development data): %(nmf)d countries, latest year from 2010 to 2024. Funds are counted where they are registered.</li>
<li><b>Pension fund assets as a percentage of output</b> (World Bank, Global Financial Development data): %(npf)d countries, latest year from 2010 to 2024.</li>
<li><b>Insurance company assets as a percentage of output</b> (World Bank, Global Financial Development data): %(nins)d countries, on the country cards only.</li>
<li><b>Adults who borrowed in the past year but not from a bank, similar institution or mobile money account</b> (World Bank, Global Findex Database): %(nfx)d countries, 2021 to 2024. The map shows the share who borrowed any money minus the share who borrowed from a formal institution or with a mobile money account. Most such borrowing is from family and friends.</li>
</ul>


<h2>The Dots From Wikidata</h2>

<p>The dots were downloaded from Wikidata's public query service on 15 and 16 December 2026. The queries asked for every item recorded as a hedge fund or hedge fund firm, a private equity firm or fund, an asset management company, an investment company, a money market fund, a family office, a business development company, a trust company or a pawnbroker, and every organisation whose recorded industry is hedge funds, private equity, asset management or microfinance, that has coordinates of its own or a headquarters with coordinates and is not recorded as dissolved. An item found more than once is drawn once. The kinds and the number of dots in each are: %(dotkinds)s.</p>

<p>Wikidata is edited by volunteers. Its coverage is very uneven: the United States and western Europe are recorded in far more detail than the rest of the world, and a country with few dots may simply be recorded less. Its classification is its own; 'investment company' in particular covers many kinds of firm. The query for money market funds returned no items with a location. No entries were corrected or removed.</p>


<h2>The Directory, and How Much of the System It Covers</h2>

<p>Each organisation is placed in its headquarters city and is accurate to the city, not the building. Where several share a city they are set a fixed short distance apart, the same at every zoom, so that each can be selected. The descriptions, website addresses and headquarters cities are from general knowledge of these bodies, except where a description gives a figure, in which case the source is named on the card.</p>

<table class="cov">
<tr><th>Kind</th><th>In the directory</th><th>Counted among the bodies with most weight</th></tr>
%(typerows)s
<tr><td><b>All</b></td><td><b>%(norg)d</b></td><td><b>%(ntop)d (%(toppct)d per cent)</b></td></tr>
</table>

<p><b>What can be stated as a percentage.</b> The Financial Stability Board's data name the ten jurisdictions with the largest non-bank sectors: %(top10)s. Together they hold %(top10pct)d per cent of the non-bank assets in the Board's 29-jurisdiction sample. A central bank or financial regulator of each of the ten is in the directory: 100 per cent. Of all 28 jurisdictions with published figures, %(nreg28)d have a central bank or regulator in the directory (%(reg28pct)d per cent); for Belgium, France, Italy and Spain that body is the European Central Bank. All four non-bank firms ever named as systemically important by the United States council are in the directory, as are all three of the main rating agencies. By headquarters, the directory divides as follows.</p>

<table class="cov">
<tr><th>Region</th><th>Organisations</th></tr>
%(regrows)s
</table>

<p><b>What cannot.</b> No percentage is given for the share of the largest asset managers, private lenders, hedge funds or non-bank lenders that is mapped, because published rankings differ by measure and by year and none was downloaded and checked for this map. The directory names firms that are commonly ranked first or among the first of their kind. It is weighted heavily toward the United States, as the table shows, and it under-represents the trust companies, finance companies and fund managers of China, Japan, India and continental Europe.</p>

<p>The %(ntop)d bodies of the closing slide are a judgement, not a ranking: the five central banks, the main standard-setters and regulators, the regulators of the four havens in the story, the largest managers of each kind, the five American banks most active in lending to funds, the three rating agencies and the three main American trade bodies.</p>


<h2>What Is Not Covered</h2>

<table class="cov">
<tr><th>Subject and what the story covers</th><th>Depth</th></tr>
<tr><td><b>How the system works</b><div class="mute">The bank bargain, the same work done without it, the bundling and sale of loans, borrowing and forced sales, fees, and the buyout. Missing: overnight lending between financial firms in detail, and the contracts used to hide borrowing beyond the Archegos case.</div></td><td>Basics</td></tr>
<tr><td><b>World bodies</b><div class="mute">The Basel Committee, the Financial Stability Board, the change of name and the gaps in the count. Missing: the markets regulators' international body in detail, the International Monetary Fund's own assessments, and the European Union's fund rules.</div></td><td>Moderate</td></tr>
<tr><td><b>National governments</b><div class="mute">The reasons governments give, the 2000 swaps law, the list of systemically important firms, the 2024 court ruling, China's wealth products and lending websites, IL&amp;FS in India, Greensill in Britain, and five rescues. Missing: lobbying spending and political donations, the careers of individual officials, money market fund reforms, and rules and rescues in the rest of Europe, Japan and Latin America.</div></td><td>Four countries</td></tr>
<tr><td><b>The havens</b><div class="mute">The Cayman Islands, Luxembourg, Ireland and Bermuda. Missing: Delaware beyond one mention, Jersey, Guernsey, the British Virgin Islands, Singapore and Hong Kong.</div></td><td>Moderate</td></tr>
<tr><td><b>The firms</b><div class="mute">BlackRock, concentration at each link, the banks' off-the-books companies and their lending to funds, rating agencies, Archegos, Long-Term Capital Management, private lending, two failures of 2025, buyout firms' ownership of life insurers, and the sale of private funds to individuals. Missing: sovereign wealth funds, index funds' voting power, and the settlement systems behind the markets.</div></td><td>Moderate</td></tr>
<tr><td><b>The street</b><div class="mute">Pension money, fees, the British pension fund crisis of 2022, one buyout and a study of buyouts, payday lending, Kenyan phone lenders and American mortgage companies. Missing: buyouts of hospitals, care homes and housing, instalment plans at online checkouts, car title loans, student lending, microfinance crises, and non-bank lenders in most of Africa, Latin America and Southeast Asia.</div></td><td>Narrow by country</td></tr>
<tr><td><b>What the gap is used for</b><div class="mute">The postponed check on criminal money, underground banking, hawala, one insider trading case, crypto firms, the tax on managers' profit shares, and who was paid after three failures. Missing: tax evasion by fund investors, sanctions evasion, and terrorist financing, for which no figures were found that could be checked.</div></td><td>Moderate</td></tr>
</table>

<p>Many of the measured examples are from the United States and Britain. That reflects where counts and court records are published, not where the practices occur. For most countries there is no public count of non-bank lending, of funds' borrowing or of who their investors are, which is itself one of the story's findings.</p>
""" % S
