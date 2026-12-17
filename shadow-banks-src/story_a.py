# -*- coding: utf-8 -*-
"""The Shadow Half: parts 1 to 4 (what a shadow bank is; who writes the rules; who owns it; how it is funded)."""
from common import *

FLOWS = []

# =====================================================================================  PART 1
FLOWS.append(F("half", 0, "More Than Half the World's Money",
 "Most of the world's money is no longer held by banks. It is held by lenders and funds that do a bank's work without a bank's rules.",
 """
Think about where money touches an ordinary life. Wages arrive in a bank account. That part is a bank. Almost everything after it is not.

The pension fund that holds thirty years of your savings is not a bank. In the United States, the company that collects the mortgage payment is usually not a bank. The firm that owns the rented house, the care home or the local hospital is often not a bank. The app that offers to split a purchase into four payments is not a bank. The fund where your employer keeps its spare cash overnight is not a bank.

All of these take in money from one group of people and pass it to another, which is the work a bank does. They are called shadow banks. The name does not mean they are illegal, and most are not hidden. It means they do this work outside the rules that were written for banks.

At the end of 2025 they held 298 trillion dollars, more than half of all the financial assets in the world. Banks held 211 trillion.

This map starts at the top, with the bodies that write the rules, and works down through the firms that own this system and the places where it is registered until it reaches your front door. It then shows what happens when a shadow bank fails, how criminals use it, and why it has been left as it is.

<b>How to move through the map:</b> press Play the story to begin. The buttons along the bottom pause, go back or forward one slide, and jump between chapters. Any box can be closed with its ×.
""",
 "",
 "A shadow bank does a bank's work outside a bank's rules. Together they hold 298 trillion dollars, more than half of the world's financial assets.",
 [
  S("A Lender That Is Not a Bank", """
Start with what a bank does. A hundred people each leave 1,000 dollars at a bank. These are deposits: money the savers can ask for at any time. The bank now holds 100,000 dollars. It keeps a little ready and lends the rest to a family buying a house, who will pay it back over 25 years. The bank earns the difference between the interest it charges the family and the interest it pays the savers.

A shadow bank does the same thing with one change. It does not take deposits. It collects 100,000 dollars from investors, such as pension funds, insurers or people buying shares in a fund, and lends that instead.

The family gets the same loan either way. The difference is on the other side. The saver at the bank is protected by law if the bank fails. The investor in the shadow bank is not, and the shadow bank is free of most of the rules that protection brings with it.
""", w=1),
  S("Three Protections It Does Without", """
Governments surround banks with three protections, because a bank that fails takes its savers' money with it.

<b>Insurance on deposits.</b> If a bank fails in the United States, a public fund repays each saver up to 250,000 dollars. In the European Union the figure is 100,000 euros.

<b>An emergency lender.</b> A sound bank that runs short of cash can borrow from the central bank, the public bank that issues the country's money.

<b>A supervisor.</b> Inspectors check the bank's loans and make it hold a cushion of its owners' money, called capital, to absorb losses.

A shadow bank has none of the three by right. In exchange it may borrow more, lend to riskier borrowers and tell the public less. The later chapters on failure show the catch: when large shadow banks were about to fall, governments rescued them anyway.
""", p="United States and the European Union", at=(-35, 45), z=2.2, pins=[("Washington", "United States: 250,000 dollars insured"), ("Brussels", "European Union: 100,000 euros insured")], add={"United States": 0}, src=FDIC, pl=["fdic", "fed"]),
  S("How Big It Is", """
A body in Switzerland called the Financial Stability Board counts this money once a year. Its report of December 2026 found that financial firms that are not banks held 298.1 trillion dollars at the end of 2025. That is 52.5 per cent of all financial assets, the highest share it has recorded. In 2008 the share was 40 per cent.

To picture the sum: it is about three times everything the reporting economies produce in a year.

The map shades each place by the share of its financial assets held outside banks. In the United States it is 67 per cent. In China it is 26 per cent, because large state banks still dominate there. In Luxembourg it is 94 per cent and in the Cayman Islands 98 per cent, for a reason a later chapter explains: funds from all over the world are registered there.
""", y="2025", data="share", ex=["fsb298"], src=GMRPR, pl=["fsb"]),
  S("Where the Name Came From, and What It Covers", """
The term shadow bank was first used in 2007 by an American fund manager, Paul McCulley, at a yearly meeting of central bankers. He meant the lenders that worked like banks but stood outside the three protections. A year later several of them failed and the largest financial crisis since the 1930s followed.

Officials dropped the word in 2018. They now say nonbank financial intermediation, which means the same thing: moving money from savers to borrowers without being a bank.

One caution about the big number. The 298 trillion dollars includes pension funds and insurers, which mostly hold long-term savings and are hard to panic. The Board also publishes a narrow measure, covering only the firms that can suffer a sudden rush for the exit as a bank can. That part was 81.3 trillion dollars in 2025, about a quarter of the total, and it grew by 10.8 per cent in one year.
""", p="Basel and the whole world", y="2007 to 2025", at="Basel", z=3.4, pins=[("Basel", "Financial Stability Board, Basel")], ex=["narrow81"], src=MCCULLEY, pl=["fsb"]),
 ],
 src=[{"t": "Financial Stability Board, Global Monitoring Report on Nonbank Financial Intermediation 2026", "u": GMR},
      {"t": "International Monetary Fund, Finance and Development: What Is Shadow Banking? (2013)", "u": MCCULLEY}]))

FLOWS.append(F("kinds", 0, "The Family: Five Kinds of Shadow Bank",
 "Shadow bank is a family name. Its members range from a fund that looks like a savings account to a firm that buys whole hospitals with borrowed money.",
 """
There is no single thing called a shadow bank. The words cover many kinds of firm that have one feature in common: each stands between people with money and people who need it, and none is a bank.

The kinds matter because each one touches ordinary life at a different point. One holds the cash of companies and savers. One lends to businesses that banks turned away. One buys companies outright. One gives out mortgages and car loans. One turns thousands of loans into a product that can be sold on.

A reader who can tell these five apart can follow any news story on the subject.
""",
 "The slides take the five kinds in order of how close they sit to an ordinary bank account, from nearest to furthest. For each, the slide says what the firm does with the money, how large that kind is, and what the person on the other end gets and risks, because the rest of the map is about that exchange.",
 "The family has five main kinds: money market funds, private lenders, buyout and hedge funds, finance companies and the vehicles that turn loans into bonds.",
 [
  S("Funds That Work Like a Bank Account", """
A money market fund sells shares at one dollar each and promises to buy them back at one dollar on any day. With the money it buys very short loans to governments, banks and large companies. To the saver it feels like a bank account that pays a little more interest.

Companies use these funds to hold spare cash, and many ordinary savers hold them without knowing, through an investment account.

Money market funds around the world held 14 trillion dollars at the end of 2025. Those in the United States held about 7.9 trillion dollars in July 2026, a record.

The difference from a bank account is the one in the first chapter. No public fund insures the one-dollar promise. A later chapter shows the day in 2008 when one of the oldest of these funds could not keep it.
""", p="United States", y="2025 and 2026", at="New York", z=3.0, add={"United States": 0}, ex=["mmf79"], src=FSR, pl=["fed"]),
  S("Funds That Lend to Companies", """
A private credit fund collects money from pension funds, insurers and rich families and lends it directly to a business. No bank is involved and the loan is not traded on any public market, which is why it is called private.

The typical borrower is a medium-sized company, often one already owned by an investment firm, that wants money faster or on looser terms than a bank would give.

This kind has grown faster than any other. The United States central bank, the Federal Reserve, counts the assets of private credit funds at about 350 billion dollars in 2012 and more than 2.6 trillion dollars in 2025. Their loans now make up about 6 per cent of all the debt of American businesses, up from about 1 per cent.

For the borrower it is a new source of money. For everyone else the loan is invisible: its price, its terms and whether it is being repaid are known only to the fund.
""", p="United States, the euro area and Britain", y="2012 to 2025", at=(-35, 45), z=2.2, pins=[("New York", "United States"), ("London", "Britain"), ("Frankfurt", "Euro area")], add={"United States": 0, "United Kingdom": 0}, ex=["pc26"], src=FSR, pl=["fed", "fsb"]),
  S("Funds That Buy Companies, and Funds That Bet", """
A private equity fund buys whole companies. It puts in some of its investors' money and borrows the rest, and the borrowed part becomes a debt of the company that was bought. After a few years it aims to sell the company for more than it paid. The chapter on your workplace follows what this does to a firm.

A hedge fund does not buy companies. It trades shares, bonds and more complicated contracts, and it borrows heavily to make each trade larger.

Hedge funds held about 13 trillion dollars of assets in 2026, up from 4 trillion in 2012. The Federal Reserve reported in November 2026 that their borrowing, measured against their own money, was the highest since records began in 2013.

Both kinds are open only to large investors, which is the legal reason they are allowed to disclose so little. The money inside them still comes largely from pension funds, so ordinary savers carry the result.
""", p="United States", y="2012 to 2026", at="New York", z=3.0, add={"United States": 0}, ex=["hf13"], src=FSR, pl=["fed"]),
  S("Lenders With a Shopfront or an App", """
A finance company lends to households and small firms from its own funds. This is the kind of shadow bank most people deal with face to face: the mortgage company, the car-loan firm attached to a dealership, the shop card, the payday lender, the pay-later button at an online checkout.

Finance companies held about 7.5 trillion dollars worldwide in 2025. The newest branch lends through phone apps and websites. Thirteen countries reported such lending to the Board, and it came to 109 billion dollars, a rise of 35.5 per cent in one year.

These firms get the money they lend mostly by borrowing it from banks. That link matters twice in this map. It means a bank's money can reach a risky borrower without the bank's inspectors seeing the loan. And it means that when the finance company fails, the loss travels back to the bank.
""", y="2025", data="usd", ex=["fintech109"], src=GMRPDF, pl=["fsb"]),
  S("Loans Turned Into Paper", """
The last kind is a legal box with no staff. It buys loans from the firms that made them, bundles them, and sells investors a claim on the repayments.

Take 1,000 car loans of 20,000 dollars each. A lender that keeps them has 20 million dollars tied up for five years. If it sells them to such a box, it gets its 20 million dollars back at once and can lend it again. The box pays for the loans by selling bonds, and the car buyers' monthly payments flow to the bondholders.

These boxes held 7.4 trillion dollars worldwide in 2025.

The method lets lending grow far beyond what the first lender could fund alone. It also separates the firm that decides who gets a loan from the investor who loses if the loan is not repaid. Mortgages bundled this way, many of them to people who could not afford them, were at the centre of the 2008 crisis.
""", w=1, src=GMRPDF, m="This slide shades no country, because it explains a method used everywhere. The car-loan numbers are a worked example made to show the method and describe no real firm. The total of 7.4 trillion dollars is the Board's figure for 2025."),
 ],
 src=[{"t": "Financial Stability Board, Global Monitoring Report on Nonbank Financial Intermediation 2026 (report)", "u": GMRPDF},
      {"t": "Board of Governors of the Federal Reserve System, Financial Stability Report, November 2026", "u": FSR}]))

# =====================================================================================  PART 2
FLOWS.append(F("basel", 1, "The Top: One Small City Watches the World's Money",
 "No world authority governs shadow banks. The body that comes closest sits in Basel, counts the money once a year and can only recommend.",
 """
Money crosses borders in seconds, so it would be natural to expect a world regulator. There is none. What exists is a handful of committees where national officials meet.

Three of them sit in one Swiss city. Basel, a city of fewer than 200,000 people, is home to the Bank for International Settlements, which is a bank for central banks. In its offices are the Basel Committee, which writes the world's rules for banks, and the Financial Stability Board, which watches everything else. The committee of securities regulators meets in Madrid, the International Monetary Fund is in Washington, and the body that sets rules against dirty money is in Paris.

Everything lower down in this map happens inside the space these bodies leave open. What they can do, and what they cannot, sets the limits for every national regulator, every fund and in the end every borrower.
""",
 "The first slide shows what the Board is and how much force its decisions have, which is the starting fact for the whole map. The second shows which countries sit on it, and which of the largest fund centres do not. The third compares the binding rules written for banks with the advice written for shadow banks, which explains why lending moved from one to the other. The fourth shows how much of the system the Board itself says it cannot see.",
 "The Financial Stability Board in Basel watches shadow banking for the world. Its decisions do not bind its members, and it cannot see about three-quarters of private lending.",
 [
  S("The Board That Counts It", """
The governments of the twenty largest economies created the Financial Stability Board in April 2009, months after the crisis, and gave it the task of spotting the next danger. Its members are finance ministries, central banks and market regulators. Its chair in 2026 is Andrew Bailey, who also heads the Bank of England.

The Board has no inspectors and cannot fine anyone. Its own website says its decisions are not legally binding and that it works through, in its words, "moral suasion and peer pressure". Members promise to apply what is agreed and to let the others review them.

That is the most that exists at world level for more than half of the world's financial assets. Once a year the Board publishes its count, and several times a year it publishes warnings. Whether anything follows depends on each national government.
""", p="Basel", y="2009 to 2026", at="Basel", z=4.6, pins=[("Basel", "Financial Stability Board and the Basel Committee")], ex=["fsbnb"], src=FSBABOUT, pl=["fsb", "bis", "bcbs", "iais"]),
  S("Who Has a Seat", """
The map shades the 24 countries and territories with seats on the Board. The European Union has a seat as well.

Two things stand out. Most of the world is absent: almost all of Africa, most of Latin America and most of Asia have no seat, although their savers and borrowers are affected by what the large centres do. And three of the places where the most fund money is registered have no seat of their own. Luxembourg and Ireland are present only through the European Union's bodies. The Cayman Islands, where the Board itself counts 18.9 trillion dollars of nonbank assets, sends figures to the yearly count but has no seat.

Russia is listed with a note saying its authorities have agreed not to attend meetings for now.

So the forum that watches shadow banking is a club of the large economies, and its recommendations reach the main fund addresses only at second hand.
""", y="2026", data="fsbm", src=FSBMEM, pl=["fsb", "imf", "iosco"]),
  S("Rules for Banks, Advice for the Rest", """
After 2008 the Basel Committee wrote much tougher rules for banks. A bank must now hold more of its owners' money against each loan, and more against a risky loan than a safe one. Countries wrote these rules into law.

Nothing comparable was written for shadow banks. For them the Board publishes recommendations. In July 2025 it issued a set on borrowing by nonbanks. In December 2026 it was still consulting on how to measure such borrowing in government bond markets.

The effect can be seen in the lending figures. A risky business loan became costly for a bank to hold and stayed cheap for a fund. The Board's own report on private credit lists the changes to bank rules after the crisis first among the reasons that kind of lending grew.

The risk was moved, but nobody had reduced it. It went from firms with inspectors and insured savers to firms with neither.
""", p="Basel", y="2010 to 2026", at="Basel", z=4.6, pins=[("Basel", "Basel")], ex=["shift"], src=PCR, pl=["bcbs", "fsb"]),
  S("What the Counters Cannot See", """
The Board is the best-informed observer there is, and it says plainly that it works partly blind.

In its 2025 report it asked its members how much private credit they could identify in their official figures. The answer was about 0.5 trillion dollars. Commercial data firms put the true size at 1.5 to 2 trillion dollars. The officials responsible for stability could see roughly a quarter of the market.

The 2026 report has the same gap in another place. For finance companies, the lenders behind car loans and shop credit, 39 per cent of what they are owed could not be traced to any kind of borrower.

A regulator cannot limit what it cannot measure. This is the practical meaning of the word shadow: the lending is legal and much of it is ordinary, but the people charged with watching it do not have the numbers.
""", y="2024 and 2025", data="usd", ex=["fsbsee"], src=GMR25, pl=["fsb"]),
 ],
 src=[{"t": "Financial Stability Board, About the FSB", "u": FSBABOUT}, {"t": "Financial Stability Board, Report on Vulnerabilities in Private Credit (6 May 2026)", "u": PCR},
      {"t": "Financial Stability Board, Global Monitoring Report on Nonbank Financial Intermediation 2025", "u": GMR25}]))

FLOWS.append(F("national", 1, "The National Watchdogs: Many Agencies, Nobody in Charge",
 "Rules that bind are made by countries. In the largest markets the job is split between agencies, and the tools they were given have been set aside or struck down.",
 """
Because the bodies in Basel can only advise, the real power lies one level down, with national governments. A country can license a lender, inspect it, cap what it borrows or close it.

How that power is used differs sharply. The United States, which holds more than a third of the world's nonbank assets, divides the job among a dozen agencies, each responsible for one kind of firm and none for the whole. Britain's central bank found in 2022 that it had no authority over the funds that nearly broke its government bond market. China let one kind of shadow lender grow to thousands of firms and then closed every one.

These choices are the reason the firms in the next part of the map have been able to grow as they have.
""",
 "The first two slides are about the United States, because most of the money is there: one shows the power that was created after 2008 to put large shadow banks under supervision and what became of it, the other shows a rule on funds that a court removed. The third shows Britain learning the limits of its authority in a crisis. The fourth shows China doing what the others have not, and what that cost savers.",
 "National regulators hold the real power. In the United States no shadow bank is under the special supervision created after 2008, and a court struck down the main rule on private funds.",
 [
  S("United States: A Council That Stopped Naming Names", """
After the crisis, Congress created the Financial Stability Oversight Council, a committee of the heads of the American financial agencies chaired by the Treasury Secretary. It was given one strong power over shadow banks. It could name any nonbank firm as a danger to the system, and a named firm would then be inspected by the Federal Reserve as a large bank is.

The Council used the power four times. It named the insurer AIG and the lending arm of General Electric in July 2013, the insurer Prudential that September and the insurer MetLife in December 2014. MetLife sued and a court overturned its naming. The Council itself withdrew the other three, the last in October 2018.

Since then no firm has been named. The Council rewrote its guidance on the power in 2019, in 2023 and again on 10 December 2026. No asset manager, private lender or hedge fund has ever been put on the list.
""", p="Washington", y="2013 to 2026", at="Washington", z=4.4, pins=[("Washington", "Financial Stability Oversight Council")], add={"United States": 0}, ex=["fsoc0"], src=FSOCDES, pl=["fsoc", "fed", "aig"]),
  S("The Funds Rule a Court Threw Out", """
The agency that oversees investment funds is the Securities and Exchange Commission. Private funds, the kind open only to large investors, have always been allowed to tell it and their investors far less than ordinary funds must.

The Commission counted 32,717 private funds in 2012 and 100,947 in 2022. In August 2023 it adopted rules for the firms that run them. The rules required quarterly statements of fees and performance, a yearly audit, and limits on giving some investors better terms than others.

Fund managers' trade groups sued. On 5 June 2024 a federal appeals court in New Orleans ruled that Congress had never given the Commission the power to make such rules, and cancelled all of them.

The investors these rules were meant to inform are mostly pension funds. The ruling leaves them without a legal right to a regular, checked account of what they are being charged.
""", p="Washington and New Orleans", y="2023 and 2024", at=(-84, 34), z=3.6, pins=[("Washington", "Securities and Exchange Commission")], add={"United States": 0}, ex=["sec5th"], src=SEC5TH, pl=["sec"]),
  S("Britain: Finding the Edge of Its Powers", """
In September 2022 the British government announced large tax cuts and the price of its bonds fell fast. A kind of fund used by company pension schemes had borrowed heavily against those bonds, and the fall forced the funds to sell, which pushed prices down further. The chapter on failures tells what happened next.

The Bank of England had to stop the selling by buying bonds itself. It had no authority over the pension funds or the fund managers involved. They answered to other regulators, and nobody was responsible for the risk they created together.

Since then the Bank has chosen to test instead of limit. During 2026 it is running an exercise on how private markets, and the banks tied to them, would behave under stress, with results due in 2027. In January 2026 a committee of the House of Lords published a report on private markets with the title Unknown Unknowns.
""", p="London", y="2022 to 2026", at="London", z=4.4, pins=[("London", "Bank of England")], add={"United Kingdom": 0}, ex=["boeldi"], src=BOESWES, pl=["boe", "lords"]),
  S("China: The State Closes a Whole Branch", """
China shows the opposite choice and its cost.

From 2007 websites appeared in China that took money from ordinary savers and lent it to strangers, promising high interest. They were called peer-to-peer lenders. For years the authorities encouraged them. At the peak there were about 5,000 such platforms with around 50 million savers.

Many turned out to be frauds or simply could not repay. The largest single case, Ezubao, took in more than 50 billion yuan from about 900,000 people. From 2016 the government began closing them. In November 2020 the banking regulator announced that the number of platforms had reached zero.

A government that decides to end a kind of shadow bank can do it. But the savers were not rescued. The regulator said in August 2020 that they were still owed more than 800 billion yuan, about 115 billion dollars.
""", p="China", y="2011 to 2020", at="Beijing", z=3.4, pins=[("Beijing", "Banking regulator, Beijing")], add={"China": 0}, reg=True, ex=["p2p0"], src=P2PLOSS, pl=["nfra", "pboc"]),
 ],
 src=[{"t": "US Department of the Treasury, Financial Stability Oversight Council: Designations", "u": FSOCDES},
      {"t": "Bank of England, Financial stability buy/sell tools: a gilt market case study (2023)", "u": BOELDI},
      {"t": "State Council of China, China's P2P platform number falls to zero (28 November 2020)", "u": P2PZERO}]))

# =====================================================================================  PART 3
FLOWS.append(F("giants", 2, "The Owners: A Few Giant Firms",
 "Under the regulators sit the firms that run the money. A few of them are larger than any bank, and they run it on behalf of other people.",
 """
The space the rule-writers left open has been filled by a small number of very large firms.

They are of three types. Asset managers run ordinary investment funds for the public and for pension schemes. Private-markets firms began by buying companies and now also lend, own property and own insurers. Hedge funds trade with borrowed money.

All three share one feature that sets them apart from a bank. A bank lends its own money and loses it if the loan goes bad. These firms manage money that belongs to somebody else and are paid a fee for doing so. If an investment fails, the loss falls on the pension fund or the saver, and the manager has already been paid.

This level decides what happens at every level below it. When a hospital chain, a block of houses or a business loan appears later in this map, one of the firms in this chapter is usually at the other end.
""",
 "The first slide shows the size of the largest asset manager against the whole American banking system, which gives the scale. The second shows the private-markets firms and the point at which they became lenders more than buyers. The third shows how much hedge funds now borrow. The fourth shows whose money all of this is, which matters because it decides who takes the loss.",
 "A few firms run most of the money. BlackRock alone manages 15.5 trillion dollars, about half as much as every American bank holds together.",
 [
  S("One Firm, 15.5 Trillion Dollars", """
BlackRock, based in New York, is the largest asset manager in the world. At the end of September 2026 it managed 15.5 trillion dollars for its clients, a record.

For scale, every bank and credit union in the United States added together held about 30 trillion dollars in mid-2026. One fund manager looks after a sum half the size of the entire American banking system.

Much of that money sits in plain funds that track the stock market, which is not shadow banking in the risky sense. But the firm is moving. It reported 800 billion dollars in private investments, up from 717 billion a year earlier, and in 2025 it bought HPS, one of the largest private lenders.

A regulator facing a firm of this size is in a weak position. Its funds hold shares in almost every large company and bonds of almost every government, so any rule that hurt it would be felt by everyone who has a pension.
""", p="New York", y="September 2026", at="New York", z=4.4, pins=[("New York", "BlackRock, New York")], add={"United States": 0}, ex=["blk155"], src=BLKAUM, pl=["blackrock", "vanguard", "statestreet", "fidelity"]),
  S("The Buyout Firms That Became Lenders", """
The private-markets firms are smaller than BlackRock and much less visible, because the things they own are not traded in public.

The largest is Blackstone, also in New York, with 1,368 billion dollars at the end of September 2026. Apollo had about 1,070 billion dollars and Brookfield more than 1,000 billion. KKR, Carlyle and Ares follow.

These firms made their names buying companies. One line in Blackstone's 2026 figures shows how far they have moved since. Its division for lending and insurance held 480.0 billion dollars. Its division for buying companies held 465.4 billion. Lending is now the bigger business.

In practice a firm like this can own a company, lend to that company through a second fund, own the insurer whose customers' premiums are placed in that loan, and collect a fee at each step. No single regulator looks at all three of those steps together.
""", p="New York", y="September 2026", at="New York", z=4.4, pins=[("New York", "Blackstone, Apollo and KKR, New York")], add={"United States": 0, "Canada": 0}, ex=["bx1368"], src=ALTSAUM, pl=["blackstone", "apollo", "brookfield", "kkr", "carlyle", "ares", "blueowl"]),
  S("Hedge Funds: Borrowed Money at Scale", """
Hedge funds are the part of the system that borrows the most. The Federal Reserve's table for mid-2026 puts their total assets at 13.3 trillion dollars, a rise of 15 per cent in a year. In 2012 the figure was 4 trillion.

Much of the growth is borrowed. The Federal Reserve said in November 2026 that hedge fund borrowing, measured against the funds' own money, was at its highest since it began collecting the data in 2013, and that the borrowing was concentrated in the largest funds. The Board in Basel found the same from the other direction: in 2025 hedge funds' borrowing grew about twice as fast as their assets.

A fund that has borrowed nine dollars for every one of its own is wiped out by a fall of one-tenth in what it holds. When that happens to a large fund it must sell at once, and the selling moves the price of things ordinary savers also own. The chapter on failures gives two cases.
""", p="United States", y="2012 to 2026", at="New York", z=3.0, add={"United States": 0}, ex=["hf13"], src=FSR, pl=["citadel", "bridgewater", "millennium", "fed"]),
  S("Whose Money It Is", """
The firms in this chapter are often described as if the money were theirs. Nearly all of it belongs to somebody else.

The map shades each country by the size of its pension funds compared with its yearly output, using the World Bank's figures. Where the shading is dark, a large pool of retirement savings exists and has to be placed somewhere. Much of it is handed to the managers in this chapter.

The Board's report of May 2026 says pension funds and insurers are significant investors in private credit. Its count for 2025 shows pension funds' own lending up by 12.4 per cent in a year, mostly in the United States.

That is the reason for the fee structure described at the start of the chapter. The manager takes a yearly percentage of the money and a share of any gain. A loss comes out of the pension fund, which in the end means the people who are counting on it for their retirement.
""", y="2015 to 2020", data="wbp", src=PCR, pl=["fsb"]),
 ],
 src=[{"t": "Chief Investment Officer, BlackRock AUM Tops $15.5T (October 2026)", "u": BLKAUM}, {"t": "RankiaPro, The world's largest alternative asset managers (updated 25 November 2026)", "u": ALTSAUM},
      {"t": "Board of Governors of the Federal Reserve System, Financial Stability Report, November 2026", "u": FSR}]))

FLOWS.append(F("address", 2, "The Addresses: Where the Funds Live on Paper",
 "The managers sit in New York and London. The funds they run are registered somewhere else, and three small places hold 53 trillion dollars of them.",
 """
One level below the owners is a fact that explains much of the blindness described in Basel.

A fund is a legal box, like a company. The people who run it can work in one country while the box is registered in another. For funds, the favoured addresses are a short list of small places: Luxembourg and Ireland inside the European Union, the Cayman Islands in the Caribbean, and the American state of Delaware.

Those four each offer some mix of little or no tax on the fund itself, quick registration and light reporting. None of this is secret, and the regulators of these places publish their counts.

The consequence is that the firm, the fund and the people whose money is in it are usually in three different countries. Each regulator sees its own slice.
""",
 "The first slide shows how much of the world's nonbank money is registered in three small places, which no reader would guess from their size. The second counts the funds on one island. The third explains what a fund gains from the address and what a watchdog loses, which is the link back to the blind spots in the Basel chapter.",
 "Most funds are registered away from where they are run. Luxembourg, the Cayman Islands and Ireland hold 53 trillion dollars of nonbank assets between them.",
 [
  S("Three Small Places, 53 Trillion Dollars", """
The rings on the map show the Board's count of nonbank assets in each place it covers, sized by the amount. The United States is the largest, at 105.8 trillion dollars. The next three are the surprise.

Luxembourg, a country of fewer than 700,000 people, has 23.4 trillion dollars. That is more than 200 times what its economy produces in a year. The Cayman Islands has 18.9 trillion dollars. Ireland has 11.1 trillion. Together the three hold 53.4 trillion dollars, more than Britain, Japan, Germany and France combined.

Almost none of this money belongs to people who live there. In the Cayman Islands 98 per cent of all financial assets are held outside banks, which means the territory's financial system consists almost entirely of other people's funds.

The shading shows each place's nonbank assets against the size of its economy. A dark country is one whose shadow banking is far larger than anything its own savers and borrowers could explain.
""", y="2025", at=(-40, 34), z=1.7, data="gdp", rings=1, ex=["lux23"], src=GMR, pl=["cssf", "cima", "cbi"]),
  S("Thirty-One Thousand Funds on One Island", """
The Cayman Islands Monetary Authority, the territory's regulator, publishes how many funds it has on its books. In September 2026 there were 13,187 mutual funds and 18,360 private funds, 31,547 in all. The number of private funds has risen every year since counting began in 2020.

The islands are the standard address for hedge funds in particular. The Board's 2025 report found that hedge fund assets worldwide grew by 19.2 per cent in 2024, and that funds registered in the Cayman Islands accounted for nine-tenths of the increase.

Very few of these funds have an office or an employee on the islands. The managers are in New York, Connecticut, London and Hong Kong. What the islands provide is the registration.

So the part of shadow banking that borrows the most is registered in a territory of fewer than 100,000 people, under a regulator with no seat on the Board in Basel.
""", p="Cayman Islands", y="2020 to 2026", at="George Town", z=5.2, pins=[("George Town", "Cayman Islands Monetary Authority")], add={"Cayman Islands": 0}, ex=["cayman31k"], src=CIMA, pl=["cima"]),
  S("What the Address Buys", """
Take one typical arrangement. A manager works in New York. Its fund is a company in the Cayman Islands. The money in the fund comes from a teachers' pension scheme in Canada, an insurer in Japan and a family in Brazil.

The fund pays no tax in the Cayman Islands on what it earns, and each investor settles with the tax office at home. The fund is set up in days. It reports to the Cayman regulator in outline.

Now look at it as a watchdog would. The American regulator can question the manager, but the fund is a foreign company. The Cayman regulator has the fund on its list, but the trading happens in New York. The Canadian pension regulator sees an investment in a foreign fund and nothing inside it.

No one has been deceived and no rule has been broken. The picture is simply cut into three pieces held by three authorities, which is why the Board in Basel, adding up what its members can see, finds only part of the total.
""", p="New York, the Cayman Islands, Luxembourg and Dublin", at=(-45, 38), z=2.4,
    pins=[("New York", "Manager"), ("George Town", "Fund"), ("Toronto", "Pension scheme"), ("Luxembourg", "Luxembourg"), ("Dublin", "Dublin"), ("London", "Manager")],
    arcs=[("New York", "George Town"), ("Toronto", "George Town"), ("London", "Luxembourg"), ("London", "Dublin")], src=GMR25, pl=["cima", "cssf", "cbi", "sec"]),
 ],
 src=[{"t": "Financial Stability Board, Global Monitoring Dashboard on Nonbank Financial Intermediation 2026: underlying data", "u": GMR},
      {"t": "Cayman Islands Monetary Authority, Investment Statistics (third quarter of 2026)", "u": CIMA}]))

# =====================================================================================  PART 4
FLOWS.append(F("pipes", 3, "The Pipes: The Banks Never Left",
 "Shadow banks are described as a rival to banks. In fact banks supply much of their money, so the risk that was pushed out of banks can come back in.",
 """
The story so far could give the idea that there are two separate systems, a watched one of banks and an unwatched one of funds. They are joined.

A fund that lends to companies borrows part of what it lends from a bank. A hedge fund borrows from a bank to enlarge its trades. A mortgage company pays for each new loan with a bank credit line until it can sell the loan on. And every morning, trillions of dollars are lent for a single day between money market funds, dealers and hedge funds in a market most people have never heard of.

These connections are the pipes of the system. They explain two things that would otherwise be puzzling. Tougher rules on banks did not make banks safe from risky lending, because the banks now fund the firms that do it. And the failure of a fund nobody had heard of can cost a household-name bank billions of dollars within a week.
""",
 "The first slide gives the size of what banks have promised to lend to shadow banks, so the reader can see the two systems are one. The second explains the overnight market that keeps the whole thing running and has to be renewed daily. The third uses small numbers to show how borrowing turns a modest fall in prices into a wipe-out. The fourth shows who certifies these loans as safe and who pays them to do it.",
 "Banks have promised more than 2.8 trillion dollars of credit to other financial firms. The two systems are joined, so a loss in one reaches the other.",
 [
  S("Banks Lend to the Lenders", """
The Federal Reserve tracks how much credit American banks have promised to financial firms that are not banks. In the second quarter of 2026 the total passed 2.8 trillion dollars.

A quarter of it was promised to private equity firms, private credit funds and a related kind of lending company. The fastest-growing part, up nearly 30 per cent in one year, went to the legal boxes that bundle loans into bonds.

The Board in Basel tried to count the same thing worldwide for private credit funds alone. Its members could document about 220 billion dollars of bank credit lines to those funds. Commercial data suggested the real figure was more than twice as large.

Here is what that means for a bank's inspectors. They would have questioned a risky loan from the bank to a small company. A loan from the bank to a fund looks safe on paper. The fund then makes the risky loan. The bank's money has reached the same borrower by a route the inspectors do not follow.
""", p="United States", y="2026", at="New York", z=3.0, add={"United States": 0}, ex=["bank28"], src=FSR, pl=["fed", "jpm", "fsb"]),
  S("The Market That Must Be Renewed Every Morning", """
The largest pipe is a kind of loan called a repo. It works like a pawnshop for bonds. A firm that needs cash hands over a government bond and receives cash. The next day it returns the cash with a little interest and takes the bond back. Most of these loans last one night and are simply made again in the morning.

Money market funds are the main lenders, because they hold cash that must stay safe and available. Dealers and hedge funds are the main borrowers. In 2025 money market funds were lending a net 3.5 trillion dollars this way, the most on record, and dealers had borrowed 5.0 trillion.

The arrangement is cheap and fast and it finances a large share of all trading. Its weakness is the daily renewal. If lenders hesitate for a single morning, borrowers who were relying on the cash must sell what they hold at once. Lenders hesitated in September 2008 and again in March 2020.
""", y="2025", data="usd", ex=["repo35"], src=GMRPDF, pl=["fsb"]),
  S("How Borrowing Multiplies a Fall", """
The word for borrowing to enlarge a bet is leverage. Small numbers show why it matters so much.

A fund has 10 dollars of its investors' money. It borrows 90 dollars and buys 100 dollars of shares.

If the shares rise by 10 per cent they are worth 110 dollars. The fund repays the 90 and has 20 dollars left. Its investors have doubled their money on a rise of one-tenth.

If the shares fall by 10 per cent they are worth 90 dollars. All of it is owed to the lender. The investors have nothing.

Long before that point, the lender asks for more money to be put up as security. This demand is called a margin call. A fund that cannot pay must sell shares immediately, the selling lowers the price, and the lower price triggers more margin calls at other funds holding the same shares. A fall that unborrowed investors would have sat through becomes a rush, and it can reach the bank that lent the 90 dollars.
""", w=1),
  S("The Graders Paid by the Graded", """
Before an insurer or a pension fund buys a loan, it usually wants a rating: a grade from a rating agency saying how likely the borrower is to repay. Insurers need the grade for a legal reason. The amount of their own money they must hold against an investment depends on it.

The borrower or the fund pays the agency for the grade. Loans traded in public are graded by the three large agencies and anyone can compare the results. The Board's report of May 2026 found that private loans are sometimes graded by smaller, lesser-known agencies, and that these ratings may be used to attract insurers.

The same report found that the funds value their own loans, do so infrequently and use a good deal of judgment. It also found more borrowers paying their interest with additional debt instead of cash, which is an early sign of trouble.

An insurer's customers therefore rely on a grade that was bought by the party being graded, for a loan whose value is reported by the fund that made it.
""", p="New York", y="2026", at="New York", z=4.4, pins=[("New York", "Rating agencies, New York")], add={"United States": 0}, ex=["ratings"], src=PCR, pl=["moodys", "sp", "fitch", "fsb"]),
 ],
 src=[{"t": "Board of Governors of the Federal Reserve System, Financial Stability Report, November 2026", "u": FSR},
      {"t": "Financial Stability Board, Report on Vulnerabilities in Private Credit (6 May 2026)", "u": PCR}]))
