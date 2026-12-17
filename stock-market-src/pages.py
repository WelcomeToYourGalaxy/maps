# -*- coding: utf-8 -*-
# About and Method text. %(...)s values are filled in by build.py from the data.
TITLE = "The Going Price"
LEDE = "How the stock market works, part by part: what a share is, how a company gets listed, how one trade travels, how a price is formed and pushed, what happens in a crash, and who gains. One story, told on the map, with every exchange in the two source lists marked."

ABOUT = """
<h2>About This Map</h2>

<p class="big">The stock market is reported every day as a single number going up or down. This map opens the machine that produces the number. It explains each working part in plain words first, then asks how far the number can be trusted, who is protected when it falls, and who gains from the whole arrangement.</p>

<p>It is written for a reader who has never bought a share. Most of it is about structure and mechanics: what is traded, where, through whom and by what rules. High-speed trading, payment for order flow, dark pools and the crash of 2008 are covered briefly, because they are subjects of their own. The last part turns from how the market works to whom it works for.</p>


<h3>One Story in %(parts)s Parts</h3>

<p>The story has %(chapters)s chapters and %(slides)s slides.</p>

<p><b>Part 1</b> gives the whole picture: what a share is, how many companies are listed, where the exchanges are and how large each market is. <b>Part 2</b> covers how a company reaches the market: the flotation, the banks' fees, first-day returns in the United States and in 55 countries, the lock-up, the direct listing and the shell company, then the exchanges that compete for listings, and their regulators. <b>Part 3</b> covers what a share pays and what sets its price; the products that are still ownership of companies, such as classes of share, funds, indexes, depositary receipts and employee shares; and the contracts built around shares: bonds and convertibles, options, futures and packaged products. <b>Part 4</b> follows one trade through the order book, the smallest price step and trading fees, the broker and market maker, the rules on paying for orders, trading rules in China, the clearing house, and the holding and lending of shares. <b>Part 5</b> asks what a price means and shows how buybacks, managed earnings, analysts, insiders, short selling and its bans, and index funds act on it. <b>Part 6</b> covers crashes from 1929 to 2008, the brakes (circuit breakers, daily price limits and closures), and the rescues, including 2020 and the schemes that protect investors. <b>Part 7</b> covers the last step, the ways a company leaves the market, and then lays the whole chain end to end. <b>Part 8</b> asks who gains: who owns the shares, who controls the votes, how concentrated the market has become, how executives are paid, how fortunes held as shares are taxed, and how the rules favour those who already have the most. It closes with a one-page summary of those findings.</p>

<p>Parts 2 to 6 are the technical run-through. They follow the order in which things happen to a share, from the day a company first sells it to the day the company leaves the market. Part 8 is less technical: it is about people and money, and it can be read on its own once the first part is clear.</p>


<h3>How to Move Through It</h3>

<p>Press Play the story to run it in order, or pick any chapter from the list on the left. The buttons at the bottom of the screen go one slide forward or back, switch chapter, pause, and change the reading speed. Each chapter opens with a box holding a one-line recap of the chapter before, the new chapter's introduction, and a passage headed <i>What the Slides Show</i>. The box fades when the slides begin, and each slide's text appears in the panel on the right. Any box can be closed with its ×. When the story boxes are closed, the map and its lists can be explored freely.</p>

<p>The Read aloud button at the top of the screen reads the story out, chapter by chapter and slide by slide, in a female or male voice supplied by the browser. With an essay open, it reads the essay.</p>

<p>Words with a dotted underline are defined when you hover over them. Slides marked <i>Regional Example</i> show a general mechanism at work in one country. Slides that compare countries shade every country the source reports on, in the bands shown in the key.</p>


<p>Nearly every slide opens with an everyday comparison: a street of houses, a market stall, a car sold second-hand, a concert ticket. The comparison comes first, then the same thing in shares, then the measured facts. The comparisons are illustrations written for this map, and any numbers inside them are invented. Figures about real markets are always named with their source in the same slide.</p>

<h3>How the Parts Connect</h3>

<p>While the story plays, a box at the bottom left follows one share along a single line: from the company that sells it, through the investment banks, the exchange and its regulator, the broker, the trading firm, the clearing house and the depository, to the fund managers and index providers, the price they produce, the central banks that catch it when it falls, and the people who end up holding the shares. Each stop has a line saying what it does, and the words between two stops say how one is tied to the next.</p>

<p>The stops a chapter is about are lit while that chapter plays. Hover a stop to ring the bodies it stands for on the map, or click it to open its chapter. The box can be folded away with its own button.</p>


<h3>The Reference Library</h3>

<p>The list on the left ends with %(essays)s long essays. Each takes one of the main criticisms of the stock market further than the story does, among them who owns the shares, how fortunes held as shares are taxed, pay in shares, buybacks, short-term pressure, the three largest fund managers, the concentration of the market in a few companies, the advantages of the fastest firms, insiders and lawmakers, how wrongdoing is settled, public rescues, foreign money in smaller markets, and the position of the ordinary saver. Each essay lists its sources, the chapters where its subject appears and the documented records it rests on.</p>


<h3>The Exchanges Layer</h3>

<p>The small dots are %(ex_n)s stock exchanges, each in its home city. Hover or click on one to see the number of companies it lists, their combined value, the value of shares traded in September 2026, its main index, the bodies that regulate it and how it describes its own ownership. The layer can be switched on and off in the list on the left. It stays on during the story, so each slide can be read against it.</p>


<h3>What Is Drawn on Each Slide, and Why</h3>

<p>Each slide has a short note under its text saying exactly what the map is showing at that moment and what has been left out. Shaded countries are either every country a source publishes a figure for, or only the countries a slide's source names. Ringed circles are the bodies a slide names, each at its head office. Diamonds mark the documented record a slide rests on; each record opens to a one-line finding, then the write-up and its source. Lines join two places a slide connects, such as an index firm and the market it classified. The expanding ring that marks where the camera is looking is drawn only on a named place, never in open water between two places.</p>

<p>The ringed circles in the list on the left are %(orgs)s bodies that operate the market: the exchange groups, the index providers, the clearing and settlement bodies, the regulators and central banks, the investment banks and fund managers the story names, and a few others. They were chosen because the story's mechanics pass through them. Each is placed at its head office and stays there at every zoom; where several share a city, zooming in separates them. A switch shows only those at the centre: the exchange groups holding most of the world's listed value, the three index providers, the three largest fund managers, the American clearing house and the main regulators and central banks. The place names of the basemap can be switched off in the basemap box.</p>
"""

METHOD = """
<h2>Method and Sources</h2>

<p class="big">Every figure in the story and the essays is taken from a named source, and the link is on the slide or in the essay. Each figure was checked against the text of its source, except for the statements listed further down, which rest on a summary or a citation of it. Where a slide uses invented numbers to illustrate a rule, such as a street of houses, an order book or a loan to buy shares, its note says so. Most slides also open with an everyday comparison, such as a car sold second-hand, a fruit stall or a jar of sweets at a fair. These are illustrations written for this map and are not taken from any source; no figure inside one is a real figure, and none is cited.</p>

<p>Built on %(built)s.</p>


<h2>The Exchanges Layer</h2>

<p>The %(ex_n)s exchange dots join two published lists.</p>

<p><b>World Federation of Exchanges, Market Statistics, November 2026 issue.</b> This gives, for each member exchange, the number of listed companies (domestic and foreign), the value of listed domestic companies, the value of shares traded and the level of the main index, for September 2026. %(ex_wfe)s dots carry these figures. The federation reports two groups as single rows: Euronext, and Nasdaq Nordic and Baltics. For those each national exchange in the group is shown as its own dot, with the group's total given in its card.</p>

<p><b>UN Sustainable Stock Exchanges initiative, Stock Exchange Database</b>, downloaded on 27 November 2026. This gives, for 126 exchanges, the regulatory bodies and the exchange's own description of its ownership, and its own figures for listed companies and market value. All 126 entries are on the map. Where an exchange is in both lists, the listing and value figures shown are the federation's, because they are dated. Where it is only in the UN database, the UN figures are shown and labelled as such. Those figures carry no date in the database and some are several years old.</p>

<p>Neither source has been edited. A few of the UN database's figures look inconsistent, for example two exchanges in the United Arab Emirates carrying identical numbers, and they are shown as published. %(ex_noreg)s exchanges have no regulator shown, either because they appear only in the federation's statistics, which do not name regulators, or because the UN database leaves the field empty; among them are the Taiwan Stock Exchange and the Taipei Exchange. Each dot is placed in the exchange's home city and is accurate to the city, not to the building.</p>

<p>The count of exchanges that are listed or demutualised is a count of UN database entries whose ownership description contains either word: %(model_demut)s of the %(model_n)s entries that have a description.</p>

<p>The two lists do not cover every trading venue in the world. Off-exchange venues, most second-tier boards and some small national exchanges are not in either.</p>


<h2>Country Figures</h2>

<p>Four slides shade countries using World Bank World Development Indicators, downloaded from the World Bank's data service on 27 November 2026: listed domestic companies (CM.MKT.LDOM.NO), market capitalisation of listed domestic companies as a percentage of GDP (CM.MKT.LCAP.GD.ZS), value of shares traded as a percentage of GDP (CM.MKT.TRAD.GD.ZS) and the turnover ratio (CM.MKT.TRNR). The World Bank takes these from the World Federation of Exchanges. For each country the most recent year from 2018 onward is used, and hovering shows the year. Countries with no figure since 2018 are left clear. The figure for a country with more than one exchange can count a company twice if it is listed on both, which is a limit of the source.</p>

<p>Six further slides shade countries from other sources, each named in the slide's note. First-day returns of flotations come from the table of 55 countries kept by Loughran, Ritter and Rydqvist, updated on 30 March 2026; every country in it is shaded, and the sample sizes and periods, which differ greatly, are shown on hover. MSCI's market classes are taken from its index factsheet of 30 November 2026, which lists 23 developed, 24 emerging and 28 frontier markets. The bans on short selling in 2020, the daily price limits, the bans on payment for order flow and the investor compensation schemes shade only the countries the cited sources name, and the notes say so: a country left clear on those slides is not covered by the sources, which does not mean it has no such rule.</p>

<p>Hong Kong is not shaded on any slide because the map's country layer does not draw it apart from China. Where a source gives Hong Kong a figure, the slide's note or the hover text gives it.</p>


<h2>The Bodies</h2>

<p>The directory holds %(orgs)s bodies. Entries for exchanges are written from the exchange data described above. Entries for regulators list the exchanges for which the UN database names them. Other entries state what the cited source says and no more. Founding dates are not given. Each body is placed at its head office, from its published address; where two bodies share a building they are set a few metres apart so both can be clicked. Two investment banks, Goldman Sachs and Morgan Stanley, appear on the slides about flotations as examples of banks that lead them; the slides' sources do not name them, and their entries rest on the 2003 settlement in which both took part.</p>


<h2>How the Parts Connect</h2>

<p>The line of stops at the bottom left is drawn from the story itself. Every stop is a body or a thing that at least one chapter describes, and every chapter lights at least one stop. The line under each name, and the words joining one stop to the next, summarise what the story says and are not separate claims. The line is a simplification: it follows the commonest path of a share bought by a saver in the United States, and other paths exist.</p>


<h2>The Reference Library</h2>

<p>The %(essays)s essays use the same sources as the story, together with a few more that are named in each essay's source list. They bring evidence together around one criticism of the market at a time, and say plainly where a criticism is contested, as with the trading of American lawmakers, where studies disagree.</p>


<h2>The Story's Other Sources</h2>

<p>Definitions come from Investor.gov, the investor guide of the United States Securities and Exchange Commission, and from the Commodity Futures Trading Commission for futures. The size of the futures contract on the S&P 500 comes from the rulebook of the CME exchange, and the index level in that slide's example is the one the exchange uses in its own. The options figures for GameStop are from page 30 of the Commission's staff report. Flotation figures come from the tables kept by Professor Jay Ritter at the University of Florida. The account of GameStop and of clearing comes from the Commission's staff report of 14 October 2021, with one figure from a congressional staff report as described by TechCrunch. Crash history comes from Federal Reserve History, the Hong Kong Monetary Authority and the Bank of Japan. Ownership figures come from the Federal Reserve's Distributional Financial Accounts, downloaded for this map, and from a study for the OECD. Research findings are cited to the paper. Recent events, such as the Indonesian market in 2026 or foreign selling in India, are cited to the newspaper or company report named on the slide.</p>

<p>The following statements rest on a summary, an abstract or a citation rather than a reading of the full original. Four are from the first version of the map: the dates on which American circuit breakers tripped in March 2020 and the date China suspended its circuit breaker in 2016 (New York Times reports, as cited by Wikipedia); the 25.6 billion dollars raised by Saudi Aramco (a CNN report, as cited by Wikipedia); and the first-day rise of Figma (the headline of a Bloomberg report). The others are: the findings of Chen and Ritter, of Abrahamson, Jenkinson and Jones, of Field and Hanka, of Fichtner, Heemskerk and Garcia-Bernardo, of Bebchuk and Hirst, of Chague, De-Losso and Giovannetti, and of the OECD ownership study, taken from the papers' abstracts and official summaries; the comparison of investment by listed and private firms, from New York University's summary of the paper by Asker, Farre-Mensa and Ljungqvist; William Lazonick's figures, from his paper's summary; Commissioner Jackson's buyback study, from his published speech and CNN's report of it; the figures on lawmakers' trading, from Fortune's report of the Unusual Whales tally, and the 2022 Dartmouth finding, from press coverage; the count of lawmakers' private equity holdings, from The Lever's own review of the filings, which was not repeated for this map; the count of 23 of 43 exchanges with daily price limits and Thailand's limit, from later studies citing earlier ones; the closures of 1914 and 2001 and of Athens and Moscow, from the news reports named; and the securities lending totals, from the National Association of Insurance Commissioners' summary of S&P Global Market Intelligence data.</p>


<p>The rules on what American lawmakers must disclose are taken from the House Committee on Ethics instruction guide for reports covering 2025: the 1,000 dollar and 45-day rule for trades, the yearly reporting of stakes in private companies in value bands, and the exemption for funds with at least 100 investors that are independently managed, which the guide says hedge funds and private equity funds can meet. The guide covers the House; the Senate's rules were not read. No published estimate was found of what share of lawmakers' investments is private, and the slide says so.</p>


<h2>What Is Covered, and How Deeply</h2>

<table class="cov">
<tr><th>Subject and what the story covers</th><th>Depth</th></tr>
<tr><td><b>Shares and products</b><div class="mute">Common and preferred shares; classes of vote; funds; indexes; depositary receipts; employee share plans; bonds and convertible securities; options; futures; structured products, through the Lehman minibonds sold in Hong Kong.</div></td><td>Moderate</td></tr>
<tr><td><b>Listing and leaving</b><div class="mute">Why companies list; underwriters; underwriting fees; first-day returns in the United States and in 55 countries; a state flotation; lock-ups; direct listings; SPACs; exchange ownership; exchanges changing listing rules to compete; regulators by exchange; takeovers, buyouts and delisting.</div></td><td>Moderate to full</td></tr>
<tr><td><b>Trading</b><div class="mute">The order book; order types; tick sizes and access fees; auctions; brokers and market makers; off-exchange share in the United States; high-speed trading, dark pools and payment for order flow in outline, with the British and European bans; China's next-day selling rule; trading by country. Market structure outside the United States and China is covered only through the country figures.</div></td><td>Moderate</td></tr>
<tr><td><b>Clearing, settlement and holding</b><div class="mute">Settlement cycles in North America and Europe; the clearing house; margin; January 2021; holding through nominees, in outline, with the companion map Other People's Money; securities lending and its reporting. Clearing houses outside the United States are named but not described in detail.</div></td><td>Moderate</td></tr>
<tr><td><b>Price formation</b><div class="mute">Buybacks; managed earnings; analysts and their conflicts; insider trading; short selling and the bans of 2020; the GameStop squeeze; passive funds; index inclusion; MSCI's full classification of markets.</div></td><td>Moderate to full</td></tr>
<tr><td><b>Crashes, brakes and rescues</b><div class="mute">Margin; 1929; 1987; China 2015; 2008 as seen from the share market; circuit breakers; daily price limits where the sources state them; four closures; Hong Kong 1998; the Bank of Japan; 2020; investor compensation schemes in the United States, the United Kingdom, Canada, Hong Kong and the European Union; who a rescue reaches.</div></td><td>Moderate</td></tr>
<tr><td><b>Who gains</b><div class="mute">Household ownership of shares in the United States since 1989; owners of listed companies worldwide; the three largest fund managers; concentration in a few companies; executive pay; the taxation of fortunes held as shares; flotation allocations; insiders and buybacks; lawmakers' trading and what their reports leave out; manipulation and its penalties; day traders' losses in Brazil; foreign money in India; the shift of pensions into the market; a closing summary. Taken further in the reference library.</div></td><td>Moderate</td></tr>
</table>

<p>Most of the measured evidence is American, because that is where the most detailed public records are. The mechanisms described apply generally, but the sizes do not carry over to other markets.</p>
"""
