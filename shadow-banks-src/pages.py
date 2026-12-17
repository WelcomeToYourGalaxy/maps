# Title, About and Method text. Counts are filled in by build.py from the data, so the pages cannot drift from the map.
TITLE = "Banking in the Dark"
FILE = "shadow_banks.html"
LEDE = "More than half of the world's financial money is held by firms that act like banks and are not banks: how they work, who owns them, how they avoid the rules, who rescues them and who pays."
KEY_STORY = "It starts with the whole system laid out in four levels, then works down them: the world bodies, the national rule-makers and rescuers, the firms, and the people the system reaches. Click a chapter to start there."

def about(S):
    return """
<h2>About This Map</h2>

<p class="big">A bank takes in money that people expect to get back and lends it out for years. A shadow bank does the same without being a bank. At the end of 2025 firms outside the banks held 298.1 trillion dollars, 52.5 per cent of all the money and investments held by the world's financial firms. This map shows what they are, how they work, who owns them, how they stay outside the rules, who rescues them and who pays.</p>

<p>It is written for a reader who has never been taught any of this. It uses everyday words, gives the trade name for a thing only after saying what the thing is, and works through small sums in round numbers.</p>

<p>The map is about shadow banking as a system. It does not rate individual firms or advise on where to keep savings. The term covers very different things, from a pension fund to an unlicensed moneylender, and the story says at each point which is meant.</p>


<h3>One Story in %(nparts)d Parts</h3>

<p>The story has %(nch)d chapters and %(nsl)d slides. It runs from the top of the system down, so that each level explains the one below it. Part 1 lays out the whole system in four levels. Part 2 is the world level: the bodies in Basel that count the system and cannot control it, and the islands where much of it is registered. Part 3 is the national level: the deal every bank accepts, how the same rules were kept away from everyone else, and the rescues that came anyway. Part 4 is the firm level: the giant managers, the chain of firms that does a bank's job in pieces, and the private lenders with the banks behind them. Part 5 is the ground level: the pension that pays for it, the company loaded with its debt, the borrower, the saver sold a product as safe, and the money that moves with no records. The last chapter reads the four levels as one chain of cause.</p>

<p>To follow the story in order, press Play the story. You can also pick any chapter from the list on the left. Each chapter opens with a box holding a one-line recap of the chapter before, the new chapter's introduction and a passage on what its slides show and why each matters. The box fades as the slides begin, and each slide's text appears in the panel on the right.</p>

<p>The buttons along the bottom play or pause, move one slide forward or back, switch chapters, change the reading speed and show or hide the slide text. Pressing <i>On the map</i> at the top of a slide leaves only the note saying what the map is drawing, and <i>Show the slide text</i> brings the text back. Words with a dotted underline are defined when you hover over them. Any box can be closed with its ×.</p>

<p>Slides marked <i>Regional Example</i> show one country's case of a wider pattern. There are %(nreg)d of them, and %(nregus)d are from the United States or Britain, because those are the countries where courts, regulators and auditors have published the most detailed accounts. Slides that compare countries shade every country the source reports on, in the bands shown in the key, and hovering over a country gives its figure and year.</p>


<h3>Hearing the Story Read Aloud</h3>

<p>The <i>Read aloud</i> control at the top of the screen reads each chapter introduction and each slide in turn, and moves to the next when it finishes. With an essay from the reference library open, it reads the essay instead, and returns to the story when the essay is closed. <i>Female</i> and <i>Male</i> choose the voice. The voices are the ones built into the reader's own browser and device, so they differ from one computer or phone to another, and a device with only one English voice will use it for both. Pressing the control again stops the reading.</p>


<h3>What Is Drawn on Each Slide, and Why</h3>

<p>Every slide has a note headed <i>On the map</i>. It says which countries, organisations, lines and points are drawn and why. A slide draws only what its own text or source names. Where a source gives a figure for every country it covers, every one is shaded. Where a slide explains a general rule with a worked example, nothing is shaded and the note says so. The organisations a slide names are ringed. Lines between places never cross the Pacific edge of the map.</p>


<h3>The Points: Two Layers</h3>

<p><b>The directory</b> has %(norg)d organisations with descriptions. It holds the largest asset managers, private lenders, hedge funds and the banks that finance them; the pension funds and insurers whose money it is; the firms in the story that collapsed, were rescued or were convicted; the central banks, regulators and courts that set the terms; the trade associations; and the auditors and researchers whose work is cited. Being in the directory means an organisation is a significant part of the system or of the record about it. The Method box says how much of the system the directory covers.</p>

<p><b>The dots</b> are %(ndots)s hedge funds, private equity firms, asset managers, investment companies, trust companies, pawnbrokers and microfinance organisations recorded in Wikidata, the open database behind Wikipedia. Zoom in to separate them and hover for the name, kind and country.</p>

<p>The key can switch each kind on and off. <i>Show only the largest of each kind</i> hides %(nsm)d smaller bodies. <i>Show only the bodies with the most weight</i> leaves the %(ntop)d bodies of the closing slide. Place names are switched on and off in the basemap box on the right, below the choice of basemap and of globe or flat map.</p>


<h3>The Index, the Story and the Reference Library</h3>

<p>The Index sits below the search box. It lists every organisation in the directory, every country named in the story and every documented record, in alphabetical order. Beneath it is the story, chapter by chapter. The Reference Library of %(ness)d long essays has its own box at the lower left of the screen. The essays are not a second telling of the story. Each takes one criticism of shadow banking, such as who is rescued, how the rules were kept away or what buyouts do to jobs, and gathers the whole case for it from across the chapters into one piece of continuous reading.</p>


<h3>How to Read It</h3>

<p>Countries are shaded only while a story slide is playing. On slides that use a full dataset, a country left clear has no published figure. On other slides, a country that is not named is simply not part of that slide's source. Clicking any country at any time opens a card with every figure the map's datasets publish for it.</p>

<p>The %(nex)d documented records inside the chapters are the evidence for the claims. Each opens with one line on what it shows, then the detail, then a link to the source so that a reader can check the original. Records that no slide points to can be opened from the Index.</p>

<p class="mute">The Method section explains what counts as a chapter, how slides are sourced, where the data comes from, how much of the system is mapped and what is not covered.</p>
""" % S

def method(S):
    return """
<h2>What the Map Shows</h2>

<p>The map has three layers: the story, the directory of organisations and the dots from Wikidata. Documented records appear inside the story as evidence and can be opened on their own. The map was built on 16 December 2026 and its story was rewritten in plainer language and rearranged from the top of the system down the same day; the figures and sources did not change.</p>


<h2>What Is Meant by Shadow Banking</h2>

<p>The term was coined in 2007 for firms that carry out the functions of banks outside the regulated banking system. Official bodies now prefer 'non-bank financial intermediation'. The Financial Stability Board's widest measure counts every financial firm that is not a bank, a central bank or a public financial institution, which includes insurers and pension funds. Its narrow measure counts only the part that involves bank-like risks. The story uses the wide figure for the size of what sits outside the banking rules and says when it means the narrow one. It also covers two things the Board's figures do not: informal and unlicensed lending, and illegal underground banking. These are described as such where they appear.</p>


<h2>What Counts as a Chapter</h2>

<p>The chapters follow the levels of the system from the top down: the world bodies, the national authorities, the firms and the people. Each chapter covers one level, or one part of a level, and opens by saying where it sits. A single scandal, fine or failed firm does not make a chapter. A case appears only as a slide marked <i>Regional Example</i>, and only where it shows something the chapter has already explained. There are %(nreg)d such slides.</p>


<h2>How Slides Are Sourced</h2>

<p>Every slide that states a fact names one source, linked beneath it, and each chapter lists further reading. Official publications are used wherever they exist: the Financial Stability Board's Global Monitoring Report on Nonbank Financial Intermediation 2026 and its 2026 report on private credit; the Bank for International Settlements; the World Bank; the International Monetary Fund; the Federal Reserve Board and the Federal Reserve Banks of Boston and Chicago; the Federal Deposit Insurance Corporation; the Securities and Exchange Commission; the Financial Crimes Enforcement Network; the Government Accountability Office; the Congressional Research Service; the Bank of England; the European Central Bank; the Bank of Canada; and the Central Bank of Kenya.</p>

<p><b>Figures taken at one remove.</b> The Financial Stability Board's default figures for private credit are quoted from a report by Wealth Professional. The Financial Stability Oversight Council's figures on reinsurance, and ALIRT's on privately owned insurers, are quoted from Insurance Business. The count of 139 insurers owned by buyout firms is the American Action Forum's. The International Monetary Fund staff's 10 per cent figure is quoted from Investing.com, and their comparison of illiquid holdings from ThinkAdvisor. The Cayman shares of American private fund assets are the Securities and Exchange Commission's, quoted from the law firm Walkers. The Fifth Circuit's ruling and the rule it struck down are described from notes by the law firms Morrison Foerster, DLA Piper, Davis Polk and Troutman and from the ABA Banking Journal. The dates of the Financial Stability Oversight Council's designations are from the law firm Dechert and the Congressional Research Service. The Ayash and Rastad study is quoted from Institutional Investor. The 876 per cent figure for two Kenyan lending apps is from TechCrunch. The price of First Brands' debt is from Bloomberg. The Bank of England's 65 billion pound ceiling is from Central Banking. The count of bankruptcies in the first half of 2025 is S&P Global's, quoted from ConsumerAffairs. The figure of about 542,000 retail jobs is from Americans for Financial Reform, a campaign group, and is described as such where it is used.</p>

<p><b>Facts cited to Wikipedia articles</b>, which in turn cite the original documents: the Reserve Primary Fund and the 2008 guarantee of money market funds; AIG; structured investment vehicles; Northern Rock; Long-Term Capital Management; the September 2019 repo episode; Archegos; BlackRock; private credit, First Brands and Tricolor; carried interest; the Commodity Futures Modernization Act; payday lending and Wonga; Toys "R" Us; shadow banking in China, Evergrande, Zhongzhi and peer-to-peer lending; IL&FS; Greensill; hawala; S.A.C. Capital; Terra, Celsius, Three Arrows Capital, FTX and Tether; the September 2022 mini-budget; and the general history and size estimates of the shadow banking system.</p>

<p><b>Worked examples.</b> %(nw)d slides are built on round numbers: the 100 dollars placed in a bank and in a fund, the bank of 100 savers, the three protections, the thousand car loans and their slices on one slide, the bet with borrowed money, the loan under two rulebooks, two and twenty, the manager's tax, the payday loan and the buyout. These are arithmetic made to show a rule. They describe no real person or firm, and each slide's note says so. The slide on the overnight loan also opens with a made-up loan before it gives published figures. The capital figures in them are illustrative; real requirements differ by bank, country and loan.</p>

<p><b>Statements from general knowledge.</b> Some statements carry no figure and no separate link because they are widely documented: that the Financial Stability Board, the Basel Committee on Banking Supervision and the Bank for International Settlements are based in Basel, that the first two issue recommendations and standards which bind nobody until a country adopts them, and that the Basel standards on capital apply to banks; that American deposits have been insured since 1933, now up to 250,000 dollars; that Moody's, S&P and Fitch grade nearly all bonds and are paid by issuers; that BlackRock, Vanguard and State Street are the largest managers of index funds; that the Federal Reserve bought government bonds on a record scale in March 2020 and that its company bond programme held funds managed by BlackRock; that UBS took over Credit Suisse in 2023 with the support of the Swiss National Bank; that Apollo founded Athene in 2009 and completed its purchase in 2022, and that KKR, Carlyle and Brookfield own or part-own insurers and reinsurers; the populations of Bermuda, the Cayman Islands and Luxembourg; that the Cayman Islands levy no tax on income or gains, and how funds there are paired with American funds; that interest is deductible from taxable profit; that candidates of both parties promised in 2016 to end the carried interest rule; that the Financial Stability Oversight Council's 2019 guidance favoured reviewing activities over naming firms; that anti-money-laundering rules for fund advisers were also proposed in 2015; that American banks, brokers and casinos must run such checks; that First Brands is based in Cleveland; that Kenya led the adoption of mobile money; that the owners of Toys "R" Us collected fees and that its staff were at first offered no severance; that Evergrande sold wealth products to its own staff; that China issued new asset management rules in 2018; that other Indian non-bank lenders failed after IL&FS; that Point72 reopened to outside investors; that the founder of FTX was convicted; that Voyager Digital filed for bankruptcy in July 2022; that one bank settles the main American tri-party repo market; and that Citadel moved its head office to Miami. Readers who rely on any of these should check them against a primary source.</p>


<h2>The Country Data</h2>

<p>%(nser)d slides shade every country a dataset covers, and further figures appear only on the country cards. All were downloaded from the publishers' public services on 15 and 16 December 2026. For each country the latest year published is used, so the year can differ between countries and is shown on hover. Regional and income-group totals in the files are not countries and are not drawn. Nothing else was filtered out.</p>

<ul>
<li><b>Share of financial assets held outside banks</b>, <b>non-bank financial assets as a percentage of output</b>, <b>non-bank financial assets in dollars</b>, <b>banks' share</b> and <b>other financial intermediaries as a percentage of output</b> (Financial Stability Board, underlying data for the 2026 dashboard): 28 jurisdictions, end of 2025. The Board collects data from 29; it publishes none for Russia. Its totals for the euro area and for country groups are quoted in the text and not drawn. The <b>change in the non-bank share since 2008</b> is the 2025 figure minus the 2008 figure from the same file, in percentage points.</li>
<li><b>Share of credit to households and businesses that does not come from domestic banks</b> (Bank for International Settlements, credit to the non-financial sector): %(nbis)d economies, latest quarter, mostly the second quarter of 2026. The Bank publishes total credit to the private non-financial sector and the part supplied by domestic banks, each as a percentage of output; the map shows one minus the ratio of the second to the first. The remainder includes bonds, loans from non-bank lenders and loans from abroad, including loans within international company groups, which is why Luxembourg, Ireland and the Netherlands rank high. China's figure is close to zero because nearly all recorded credit there is attributed to banks.</li>
<li><b>Investment fund assets as a percentage of output</b> (World Bank, Global Financial Development data, mutual fund assets to GDP): %(nmf)d countries, latest year from 2010 to 2024. Funds are counted where they are registered.</li>
<li><b>Pension fund assets as a percentage of output</b> (World Bank, Global Financial Development data): %(npf)d countries, latest year from 2010 to 2024.</li>
<li><b>Insurance company assets as a percentage of output</b> (World Bank, Global Financial Development data): %(nins)d countries, on the country cards only.</li>
<li><b>Adults who borrowed in the past year but not from a bank, similar institution or mobile money account</b> (World Bank, Global Findex Database): %(nfx)d countries, 2021 to 2024. The map shows the share who borrowed any money minus the share who borrowed from a formal institution or with a mobile money account. Most such borrowing is from family and friends.</li>
</ul>

<p>A World Bank series on domestic credit from all financial firms, as against banks alone, was downloaded and not used. For many countries, China among them, the two figures are identical, which reflects what is reported and not the absence of non-bank lenders.</p>


<h2>The Dots From Wikidata</h2>

<p>The dots were downloaded from Wikidata's public query service on 15 and 16 December 2026. The queries asked for every item recorded as a hedge fund or hedge fund firm, a private equity firm or fund, an asset management company, an investment company, a money market fund, a family office, a business development company, a trust company or a pawnbroker, and every organisation whose recorded industry is hedge funds, private equity, asset management or microfinance, that has coordinates of its own or a headquarters with coordinates and is not recorded as dissolved. An item found more than once is drawn once. The kinds and the number of dots in each are: %(dotkinds)s.</p>

<p>Wikidata is edited by volunteers. Its coverage is very uneven: the United States and western Europe are recorded in far more detail than the rest of the world, and a country with few dots may simply be recorded less. Its classification is its own; 'investment company' in particular covers many kinds of firm. The service was limiting requests on the days of the download, and the query for money market funds returned no items with a location. No entries were corrected or removed.</p>


<h2>The Directory, and How Much of the System It Covers</h2>

<p>Each organisation is placed in its headquarters city and is accurate to the city, not the building. Where several share a city they are set a fixed short distance apart, the same at every zoom, so that each can be selected. The descriptions, website addresses and headquarters cities are from general knowledge of these bodies, except where a description gives a figure, in which case the source is named on the card.</p>

<table class="cov">
<tr><th>Kind</th><th>In the directory</th><th>Counted among the bodies with most weight</th></tr>
%(typerows)s
<tr><td><b>All</b></td><td><b>%(norg)d</b></td><td><b>%(ntop)d (%(toppct)d per cent)</b></td></tr>
</table>

<p><b>What can be stated as a percentage.</b> The Financial Stability Board's data name the ten jurisdictions with the largest non-bank sectors: %(top10)s. Together they hold %(top10pct)d per cent of the non-bank assets in the Board's 29-jurisdiction sample. A central bank or financial regulator of each of the ten is in the directory: 100 per cent. Of all 28 jurisdictions with published figures, %(nreg28)d have a central bank or regulator in the directory (%(reg28pct)d per cent); for Belgium, France, Italy and Spain that body is the European Central Bank. All four non-bank firms ever named as systemically important by the United States council are in the directory, as are the five banks with the largest published losses on Archegos except Mitsubishi UFJ. By headquarters, the directory is distributed as follows.</p>

<table class="cov">
<tr><th>Region</th><th>Organisations</th></tr>
%(regrows)s
</table>

<p><b>What cannot.</b> No percentage is given for the share of the largest asset managers, private lenders, hedge funds or non-bank lenders that is mapped, because published rankings differ by measure and by year and none was downloaded and checked for this map. The directory names firms that are commonly ranked first or among the first of their kind. It is weighted heavily toward the United States, as the table shows, and it under-represents the trust companies, finance companies and fund managers of China, Japan, India and continental Europe.</p>

<p>The %(ntop)d bodies of the closing slide are a judgement, not a ranking: the five central banks, the main standard-setters and regulators, the regulators of the four largest offshore registers in the story, the largest managers of each kind, the five American banks most active in lending to funds, the three rating agencies and the three main American trade bodies.</p>


<h2>What Is Not Covered</h2>

<table class="cov">
<tr><th>Subject and what the story covers</th><th>Depth</th></tr>
<tr><td><b>How the system works</b><div class="mute">Maturity transformation, deposit insurance, the lender of last resort, capital, securitisation, slicing and ratings, repo, money market funds, leverage, margin calls, total return swaps and the capital saving from lending through funds. Missing: securities lending, commercial paper markets in detail, central clearing, the mechanics of the Treasury basis trade, collateral re-use, and exchange-traded funds.</div></td><td>Broad, one slide each</td></tr>
<tr><td><b>The 2008 crisis</b><div class="mute">The run on money market funds, AIG, the banks' off-balance-sheet vehicles and Northern Rock. Missing: the American mortgage boom itself, Bear Stearns and Lehman Brothers in detail, the government-backed mortgage agencies, and the crisis in the euro area. The map of the financial system covers banks more fully.</div></td><td>Narrow</td></tr>
<tr><td><b>Owners and managers</b><div class="mute">BlackRock, private credit, buyout firms' ownership of life insurers, pension funds as investors, fees. Missing: sovereign wealth funds, exchange-traded funds and index concentration, university endowments, venture capital, the secondary market in fund stakes, and the ownership of the managers themselves.</div></td><td>Moderate</td></tr>
<tr><td><b>Rules, tax and lobbying</b><div class="mute">The 2000 swaps law, systemic designations, the 2024 court ruling, the delayed laundering rule, carried interest in the United States and Britain. Missing: European fund rules, money market fund reforms in detail, the Volcker rule, lobbying spending and political donations, the careers of officials, and tax treatment outside the United States and Britain.</div></td><td>One country mainly</td></tr>
<tr><td><b>Offshore</b><div class="mute">The Cayman Islands, Luxembourg, Ireland, the Netherlands and Bermuda by the Financial Stability Board's figures, and what registration provides. Missing: Delaware, Jersey, Guernsey, Singapore, Hong Kong and Mauritius in detail, and tax havens as such, which are a separate subject.</div></td><td>Moderate</td></tr>
<tr><td><b>Who pays</b><div class="mute">Payday lending, Wonga, Kenyan phone lenders, American mortgage collectors, leveraged buyouts, Toys "R" Us. Missing: instalment plans at online checkouts, car title loans, rent-to-own, microfinance crises, student lending, medical debt, and buyouts of hospitals, care homes and housing.</div></td><td>Narrow by country</td></tr>
<tr><td><b>Around the world</b><div class="mute">China's wealth products, trusts and online platforms; India's IL&FS; Greensill. Missing: local government financing vehicles in China, Japan, Korea, Brazil, Mexico, Russia, Turkey, the Gulf, and the non-bank lenders of most of Africa and Southeast Asia.</div></td><td>Three cases</td></tr>
<tr><td><b>Illegal and new</b><div class="mute">Chinese money laundering networks, hawala, the missing rule for fund advisers, one insider trading case, four crypto failures and Tether. Missing: trade-based laundering in detail, sanctions evasion, casinos and junkets, decentralised lending, and the 2025 American stablecoin law.</div></td><td>Narrow</td></tr>
</table>

<p>Many of the measured examples are from the United States and Britain. That reflects where counts and court records are published, not where the practices occur. For most countries there is no public count of non-bank lending, of funds' borrowing or of who their investors are, which is itself one of the story's findings.</p>
""" % S
