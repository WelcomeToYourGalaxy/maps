# -*- coding: utf-8 -*-
# Documented records: the evidence the story rests on. One source each. Coordinates are the city of the body that published the record.
R = {}
def r(k, n, c, lat, lng, y, status, d, inside, cite, url, org="", who=""):
    R[k] = dict(n=n, c=c, lat=lat, lng=lng, y=y, status=status, d=d, inside=inside, cite=cite, url=url, org=org, who=who)

r("tai2025", "Twenty managers run 47 per cent of the money held by the largest 500", "United States", 40.7614, -73.9776, 2025, "research",
  "A yearly study by the Thinking Ahead Institute and the trade paper Pensions & Investments ranks the 500 largest asset managers. At the end of 2024 they managed 139.9 trillion dollars, up 9.4 per cent in a year. The top 20 managed 65.8 trillion, or 47.0 per cent, up from 45.5 per cent. Fifteen of the top 20 were American. BlackRock managed 11.55 trillion dollars, Vanguard 10.1 trillion, Fidelity 5.5 trillion and State Street 4.7 trillion. Index-following strategies made up 39.0 per cent of the total.",
  "The money that leaves banks for funds gathers in a small number of American managers, and a growing share of it is invested by copying a list.",
  "Thinking Ahead Institute and Pensions & Investments, The world's largest 500 asset managers, November 2025", "https://www.thinkingaheadinstitute.org/news/article/worlds-largest-asset-managers-aum-surges-to-record-140-trillion-driven-by-north-america-and-passives/", "blackrock", "Thinking Ahead Institute")
r("custody2025", "Four banks hold 180 trillion dollars of other investors' securities", "United States", 40.7127, -74.0153, 2025, "press",
  "In late 2025 the trade paper Global Custodian reported that the four largest custodians, BNY, Citi, JPMorgan and State Street, safeguarded a combined 180 trillion dollars of assets. In mid-2026 BNY reported 62.6 trillion dollars under custody or administration and State Street 58 trillion, according to the trade site PostTrade 360.",
  "Nearly all the securities owned by the world's pension funds, insurers and investment funds are held by four American banks.",
  "Global Custodian, A new era of custody: how the biggest four players are shaping the future of global securities services, 2025", "https://www.globalcustodian.com/?p=88902", "bny", "Global Custodian")
r("sec_nrsro", "Three agencies issued 94.15 per cent of all credit ratings", "United States", 38.8977, -77.0105, 2025, "official",
  "The staff of the United States Securities and Exchange Commission report each year on the rating agencies registered with it. The report of January 2025 counted 2,113,208 ratings outstanding on 31 December 2023. S&P accounted for 49.96 per cent, Moody's for 31.73 per cent and Fitch for 12.46 per cent, which is 94.15 per cent together. The three earned 91.9 per cent of the revenue of all registered agencies. The report notes that registration is not a seal of approval from the Commission.",
  "The grading of the world's borrowers is done almost entirely by three firms.",
  "US Securities and Exchange Commission, Office of Credit Ratings, Staff Report on Nationally Recognized Statistical Rating Organizations, January 2025", "https://www.sec.gov/files/jan-2025-ocr-staff-report.pdf", "sec")
r("occ_funding", "A bank regulator funded by the banks it supervises", "United States", 38.8853, -77.0170, 2026, "official",
  "The Office of the Comptroller of the Currency licenses and supervises national banks in the United States. Its own description of itself states that its operating and capital budget is funded primarily by assessments, fees paid by banks, interest received on investments, and other income.",
  "The supervisor's income rises with the number and size of the banks that choose its licence.",
  "Office of the Comptroller of the Currency, About the OCC", "https://www.occ.treas.gov/about/index-about.html", "occreg")
r("fedwire2025", "Fedwire moved 4.59 trillion dollars on an average day in 2025", "United States", 38.8929, -77.0456, 2025, "official",
  "The Federal Reserve Banks publish yearly statistics for the Fedwire Funds Service, their system for final payments between banks. In 2025 it handled 217.3 million transfers worth 1,148 trillion dollars, an average of 4.59 trillion dollars a day. The privately owned CHIPS system reports more than 2 trillion dollars a day and a ratio of about 26 dollars settled for each dollar of funding.",
  "Two systems in the United States, one public and one owned by banks, settle the world's dollar payments.",
  "Federal Reserve Financial Services, Fedwire Funds Service annual statistics", "https://www.frbservices.org/resources/financial-services/wires/volume-value-stats/annual-stats.html", "fedwire")
r("cpmi_corr", "The correspondent banking network is reported to be shrinking and concentrating", "Switzerland", 47.5476, 7.5915, 2026, "official",
  "The Committee on Payments and Market Infrastructures, housed at the Bank for International Settlements, publishes data on correspondent banking drawn from Swift payment messages covering more than 200 jurisdictions. Its page explains that a correspondent bank provides local account and payment services for banks based abroad, that a single payment may need several correspondents in a chain, and that most cross-border payments flow through this network, which it describes as reportedly shrinking and becoming more concentrated.",
  "Payments across borders depend on private banks agreeing to hold accounts for other banks, and fewer are agreeing.",
  "Bank for International Settlements, CPMI quantitative review of correspondent banking data", "https://www.bis.org/cpmi/paysysinfo/corr_bank_data.htm", "cpmi")
r("cls_about", "One bank settles more than 8 trillion dollars of currency trades a day", "United States", 40.7580, -73.9855, 2026, "company",
  "CLS states that it settles more than 8.0 trillion dollars on average every day in 18 of the most actively traded currencies, for more than 75 settlement members, and that tens of thousands of other firms use it through those members. It describes itself as created by the market.",
  "The risk that one side of a currency trade pays and receives nothing was removed for 18 currencies by a body the largest banks own.",
  "CLS Group, About us", "https://www.cls-group.com/about/", "cls")
r("dtcc2024", "One company processed 3.79 quadrillion dollars of securities in a year", "United States", 40.7069, -74.0113, 2025, "company",
  "The 2024 annual report of the Depository Trust & Clearing Corporation gives the total value of securities it processed as 3.79 quadrillion dollars, up from 2.99 quadrillion in 2023. Its clearing arm for shares handled an average of 2.219 trillion dollars a day. On 18 June 2025 it announced that its depository, established in 1973 to replace paper certificates with book entries, held more than 100 trillion dollars of securities.",
  "Nearly every share and bond trade in the United States is cleared and settled by one user-owned company.",
  "DTCC, 2024 annual report, and press release of 18 June 2025", "https://www.dtcc.com/annuals/2024/value/", "dtcc")
r("cede", "Most American shares are registered in the name of one nominee", "United States", 40.7074, -74.0104, 1998, "reference",
  "Securities held at the Depository Trust Company are registered in the name of its nominee, Cede & Co., and recorded on the depository's books in the name of the broker through which they were bought; the broker's books assign them to the investor, who is called the beneficial owner. In the last official report to give the figure, Cede was the registered owner of 83 per cent of all shares issued in the United States in 1998.",
  "An investor's ownership of a share is a claim passed down a chain of record-keepers.",
  "Wikipedia, Cede and Company, citing Depository Trust Company reports", "https://en.wikipedia.org/wiki/Cede_and_Company", "dtcc")
r("boe_gilt", "The Bank of England bought bonds to stop a spiral among pension funds", "United Kingdom", 51.5142, -0.0885, 2022, "official",
  "On 28 September 2022 the Bank of England announced that, after a significant repricing of long-dated British government debt, continued dysfunction in that market would pose a material risk to the country's financial stability. It said it would carry out temporary purchases of long-dated government bonds from that day on whatever scale was necessary to restore orderly conditions, and that the operation would be fully indemnified by the Treasury.",
  "A fall in the price of collateral forced pension funds to sell, and the central bank stepped in with public backing.",
  "Bank of England, Bank of England announces gilt market operation, 28 September 2022", "https://www.bankofengland.co.uk/news/2022/september/bank-of-england-announces-gilt-market-operation", "pra", "Bank of England")
r("jst", "Mortgages rose from about 30 to about 60 per cent of bank lending", "United States", 37.7936, -122.3958, 2015, "research",
  "Òscar Jordà, Moritz Schularick and Alan Taylor assembled bank lending records for 17 advanced economies from 1870. They found that the share of mortgage loans in banks' total lending roughly doubled over a century, from about 30 per cent in 1900 to about 60 per cent in 2014, and that bank lending rose from about 30 per cent of GDP in 1945 to about 120 per cent before the 2008 crisis. They wrote that the core business model of banks in advanced economies today resembles that of real estate funds.",
  "Banks in rich countries mostly lend against property, not to businesses.",
  "Jordà, Schularick and Taylor, Mortgaging the Future?, Federal Reserve Bank of San Francisco Economic Letter 2015-09", "https://www.frbsf.org/research-and-insights/publications/economic-letter/great-mortgaging-business-cycle-recovery", "", "Jordà, Schularick and Taylor")
r("bcbs_charter", "The Basel Committee's decisions have no legal force", "Switzerland", 47.5480, 7.5920, 2018, "official",
  "The charter of the Basel Committee on Banking Supervision states that the committee does not possess any formal supranational authority and that its decisions do not have legal force. It relies on its members' commitments to carry them out. Its members are organisations with direct banking supervisory authority and central banks.",
  "The world's banking rulebook is an agreement among officials that national law then copies.",
  "Basel Committee on Banking Supervision, Charter", "https://www.bis.org/bcbs/charter.htm", "bcbs")
r("ifrs140", "Accounting rules for more than 140 jurisdictions are written by a private foundation", "United Kingdom", 51.5045, -0.0195, 2026, "company",
  "The IFRS Foundation states that companies in more than 140 jurisdictions are required to use IFRS Accounting Standards when reporting on their financial health, and that it keeps profiles of 170 jurisdictions. The standards are written by its International Accounting Standards Board.",
  "What counts as profit, loss and capital in most of the world is defined by a body no government elects.",
  "IFRS Foundation, Use of IFRS Standards by jurisdiction", "https://www.ifrs.org/use-around-the-world/use-of-ifrs-standards-by-jurisdiction/", "ifrs")
r("isda_about", "A trade association of more than 1,000 firms sets the terms of derivatives", "United States", 40.7527, -73.9772, 2026, "company",
  "The International Swaps and Derivatives Association states that it has over 1,000 member institutions from 79 countries, including corporations, investment managers, governments, insurers, energy and commodities firms and banks. The Bank for International Settlements put the notional value of over-the-counter derivatives at 846 trillion dollars at the end of June 2025, up 16 per cent in a year, with a gross market value of 21.8 trillion dollars.",
  "The standard contract for the largest market in the world by face value was written by the firms that trade in it.",
  "ISDA, About ISDA; Bank for International Settlements, OTC derivatives statistics at end-June 2025", "https://www.isda.org/about-isda/", "isda")
r("big4", "Four networks audit nearly all large listed companies", "United Kingdom", 51.5155, -0.0922, 2019, "reference",
  "In the United Kingdom in 2011 the four largest accounting networks were reported to audit 99 per cent of the companies in the FTSE 100 index and 96 per cent of those in the FTSE 250. In August 2019 they held 95 per cent of the FTSE 250 audit market by number of clients.",
  "A large company choosing an auditor has four firms to choose from.",
  "Wikipedia, Big Four accounting firms, citing the House of Lords and Bloomberg News", "https://en.wikipedia.org/wiki/Big_Four_accounting_firms", "deloitte")
r("swift_sanctions", "Swift has disconnected banks of two countries under sanctions", "Belgium", 50.7306, 4.4860, 2022, "reference",
  "Swift is a cooperative under Belgian law, overseen by the central banks of the Group of Ten countries with the National Bank of Belgium in the lead. Its shareholding is adjusted every three years in proportion to members' use of its services. In 2012, following European Union sanctions, it disconnected sanctioned Iranian banks. In March 2022, following a European Union regulation, it disconnected seven Russian banks. In 2025 it carried an average of 59.8 million payment messages a day.",
  "A bank removed from the message network cannot easily instruct any bank abroad.",
  "Wikipedia, SWIFT; Swift, Who we are", "https://en.wikipedia.org/wiki/SWIFT", "swift")
r("lch_share", "One clearing house handles about 90 per cent of cleared interest rate swaps", "United Kingdom", 51.5145, -0.0803, 2026, "company",
  "LCH states that its SwapClear service clears roughly 90 per cent of the overall cleared over-the-counter interest rate swap market, regularly clearing more than 9 trillion dollars in notional per day, with over 8 million cleared trades outstanding.",
  "A rule that swaps must be cleared sent most of the market to a single firm.",
  "LCH, SwapClear volumes", "https://www.lch.com/services/swapclear/volumes", "lch")
r("fsoc8", "Eight market utilities are designated as systemically important", "United States", 38.8977, -77.0340, 2012, "official",
  "The United States Financial Stability Oversight Council has designated eight financial market utilities as systemically important: The Clearing House Payments Company as operator of CHIPS, CLS Bank International, Chicago Mercantile Exchange, The Depository Trust Company, Fixed Income Clearing Corporation, ICE Clear Credit, National Securities Clearing Corporation and The Options Clearing Corporation.",
  "The authorities themselves list the systems whose failure could threaten the whole financial system, and there are eight.",
  "US Department of the Treasury, Financial Stability Oversight Council, Designations", "https://home.treasury.gov/policy-issues/financial-markets-financial-institutions-and-fiscal-service/fsoc/designations", "occ", "Financial Stability Oversight Council")
r("lme_nickel", "A metals exchange cancelled a morning's trades", "United Kingdom", 51.5170, -0.0850, 2022, "court",
  "On 8 March 2022 the London Metal Exchange, owned by Hong Kong Exchanges and Clearing, cancelled nickel trades made that day. The hedge fund Elliott Management sued for 456 million dollars and Jane Street Global Trading for 15.3 million, arguing the exchange had acted unreasonably. In November 2023 the High Court ruled for the exchange, and the claimants appealed. In March 2025 the Financial Conduct Authority fined the exchange 9.2 million pounds for failing to prevent the extreme conditions.",
  "A market's owner can undo trades made on it under its own rulebook, and a court upheld that.",
  "Wikipedia, London Metal Exchange, citing court and regulator records", "https://en.wikipedia.org/wiki/London_Metal_Exchange", "lme")
r("euroclear_ru", "Most of Russia's immobilised reserves sit at one depository", "Belgium", 50.8560, 4.3570, 2022, "reference",
  "Euroclear Bank in Brussels is where most of the reserves of the Bank of Russia are deposited that were immobilised under international sanctions from late February 2022. Euroclear is one of the world's two leading international central securities depositories, the other being Clearstream Banking in Luxembourg.",
  "Because ownership is a line in a depository's records, an order to the depository freezes the asset.",
  "Wikipedia, Euroclear", "https://en.wikipedia.org/wiki/Euroclear", "euroclear")
r("altpipes", "Four countries built their own payment systems", "China", 31.2304, 121.4737, 2025, "reference",
  "China's Cross-Border Interbank Payment System had 176 direct and 1,514 indirect participants in June 2025, 1,102 of the indirect participants being in Asia. The Bank of Russia said in January 2024 that its SPFS messaging system had 550 user organisations, 150 of them from 16 foreign countries. India's Unified Payments Interface carried 241.62 billion transactions in the financial year 2025 to 2026. Brazil's Pix, launched in November 2020, overtook card transactions by 2023 and has about 200 million monthly active users.",
  "Payment systems can be built by a state, and two of the four are free to the people who use them.",
  "Wikipedia: Cross-Border Interbank Payment System; SPFS; Unified Payments Interface; Pix (payment system)", "https://en.wikipedia.org/wiki/Cross-Border_Interbank_Payment_System", "cips")
r("philippon", "The cost of financial intermediation has stayed near 2 per cent for 130 years", "United States", 40.7291, -73.9965, 2015, "research",
  "Thomas Philippon of New York University measured the income of United States financial intermediaries, the sum of all spreads and fees paid to them, against the quantity of assets they intermediated from the 1880s. He found the annual cost of intermediation to be around 2 per cent of outstanding assets, between 1.3 and 2.3 per cent over 130 years, and that the unit cost had risen over the previous 30 years. Finance's share of GDP was about 2 per cent in 1870, under 4 per cent in 1950, 5 per cent in 1980 and almost 9 per cent in 2010.",
  "A century of technology did not make the financial system cheaper for those who use it.",
  "Thomas Philippon, Has the US Finance Industry Become Less Efficient?, NBER Working Paper 18077 (2012); American Economic Review (2015)", "https://www.nber.org/papers/w18077", "", "Thomas Philippon")
r("svb", "All depositors of a failed bank were protected above the insurance limit", "United States", 37.3541, -121.9552, 2023, "official",
  "On 12 March 2023 the United States Treasury, Federal Reserve and Federal Deposit Insurance Corporation announced that the resolution of Silicon Valley Bank would fully protect all depositors, under a systemic risk exception, and that no losses would be borne by the taxpayer. According to regulatory reports for the end of 2022, uninsured deposits were estimated at 89 per cent of the bank's total deposits.",
  "The deposit insurance limit was set aside when the bank's failure was judged a risk to the system.",
  "Federal Deposit Insurance Corporation, joint statement of 12 March 2023; Wikipedia, Collapse of Silicon Valley Bank", "https://www.fdic.gov/news/press-releases/2023/pr23017.html", "fdic")
r("creditsuisse", "A designated bank was sold to its rival with state support", "Switzerland", 47.3699, 8.5391, 2023, "reference",
  "On 19 March 2023 UBS agreed to buy Credit Suisse for 3 billion Swiss francs in an all-share deal brokered by the Swiss government and its financial supervisor. The Swiss National Bank provided more than 100 billion francs of liquidity, the government guaranteed UBS against losses of up to 9 billion francs, and 16 billion francs of Additional Tier 1 bonds were written down to zero. Credit Suisse was a global systemically important bank.",
  "The plans for winding down a too-large-to-fail bank were not used when the moment came.",
  "Wikipedia, Acquisition of Credit Suisse by UBS", "https://en.wikipedia.org/wiki/Acquisition_of_Credit_Suisse_by_UBS", "ubs")
r("findex2025", "1.3 billion adults have no account", "United States", 38.8990, -77.0425, 2025, "official",
  "The World Bank's Global Findex 2025 found that 79 per cent of adults worldwide had an account at a financial institution or with a mobile money provider, up from 51 per cent in 2011. About 1.3 billion adults had none, more than half of them in Bangladesh, China, Egypt, India, Indonesia, Mexico, Nigeria and Pakistan.",
  "One adult in five is outside the system altogether.",
  "World Bank, Global Findex 2025, press release of 16 July 2025", "https://www.worldbank.org/en/news/press-release/2025/07/16/mobile-phone-technology-powers-saving-surge-in-developing-economies", "", "World Bank")


# ---- added in the second edition
r("fsb_nbfi", "Non-bank financial firms held 256.8 trillion dollars", "Switzerland", 47.5476, 7.5915, 2025, "official",
  "The Financial Stability Board's Global Monitoring Report on Nonbank Financial Intermediation 2025 found that financial assets held outside banks, central banks and public lenders in the 29 jurisdictions it covers grew to 256.8 trillion dollars at the end of 2024, 51 per cent of total financial assets. It classified 76.3 trillion dollars of this as the narrow measure: activity that involves bank-like risks such as runs or high borrowing. Pension funds held 44.1 trillion dollars and insurers 38.9 trillion.",
  "Half of the world's financial assets now sit in firms that are not banks.",
  "Financial Stability Board, Global Monitoring Report on Nonbank Financial Intermediation 2025, December 2025", "https://www.fsb.org/2025/12/fsb-reports-continued-growth-in-nonbank-financial-intermediation-in-2024-to-256-8-trillion/", "fsb", "Financial Stability Board")
r("lobby_us", "The financial industry spent more than 636 million dollars lobbying Washington in 2024", "United States", 38.9030, -77.0360, 2025, "research",
  "OpenSecrets, which compiles the lobbying disclosures filed with the United States Congress, reported that total federal lobbying reached a record 4.4 billion dollars in 2024, and that the finance, insurance and real estate sector accounted for more than 636 million dollars of it.",
  "The industry that the rules apply to is one of the largest spenders on shaping them.",
  "OpenSecrets, Finance, insurance and real estate sector lobbying, 2024", "https://www.opensecrets.org/federal-lobbying/sectors/summary?cycle=2024&id=F", "aba", "OpenSecrets")
r("lobby_eu", "More than 1,700 financial lobbyists in Brussels", "Belgium", 50.8466, 4.3528, 2014, "research",
  "A survey published in April 2014 by Corporate Europe Observatory, the Brussels office of the Austrian Trade Union Federation and the Austrian Chamber of Labour found that the financial industry spent more than 120 million euros a year lobbying European Union institutions and employed more than 1,700 lobbyists. It lobbied on post-crisis regulation through more than 700 organisations and outnumbered civil-society groups and trade unions by a factor of more than seven. The authors said they used the most conservative figures available.",
  "In Europe, as in Washington, the firms being regulated employed far more lobbyists than anyone else.",
  "Corporate Europe Observatory, The fire power of the financial lobby, April 2014", "https://corporateeurope.org/financial-lobby/2014/04/fire-power-financial-lobby", "afme", "Corporate Europe Observatory")
r("revolving", "Goldman Sachs alumni ran the US Treasury and two central banks", "United States", 40.7145, -74.0143, 2020, "reference",
  "Robert Rubin, co-chairman of Goldman Sachs, was United States Treasury Secretary from 1995 to 1999; Henry Paulson, its chief executive, from 2006 to 2009; and Steven Mnuchin, a former Goldman partner, from 2017 to 2021. Mario Draghi was vice-chairman of Goldman Sachs International before he became governor of the Bank of Italy and then president of the European Central Bank. Mark Carney worked at Goldman Sachs for thirteen years before he became governor of the Bank of Canada and then of the Bank of England.",
  "The same people move between running the largest banks and running the public bodies that oversee them.",
  "Wikipedia, Government Sachs (with linked biographies)", "https://en.wikipedia.org/wiki/Government_Sachs", "gs")
r("countrywide", "A mortgage lender chose the regulator it preferred", "United States", 38.8960, -77.0390, 2007, "reference",
  "In March 2007 Countrywide Financial, then the largest mortgage lender in the United States, converted its bank to a savings institution charter, moving its supervision from the Comptroller of the Currency and the Federal Reserve to the Office of Thrift Supervision, which was funded by fees from the institutions it supervised. Countrywide was taken over by Bank of America in 2008 as its losses mounted. The Dodd-Frank Act abolished the Office of Thrift Supervision in 2011 and merged its functions into other regulators.",
  "Where a firm can choose its supervisor, supervisors compete for firms.",
  "Wikipedia, Office of Thrift Supervision", "https://en.wikipedia.org/wiki/Office_of_Thrift_Supervision", "occreg")
r("fines_bcg", "Banks paid about 321 billion dollars in fines from 2009 to 2016", "United States", 42.3510, -71.0480, 2017, "press",
  "A study by the Boston Consulting Group, reported in March 2017, found that banks worldwide had paid about 321 billion dollars in fines and penalties since the 2008 crisis for failings ranging from money laundering to market manipulation and terrorist financing. Banks paid 42 billion dollars in 2016 alone, and North American banks accounted for nearly 63 per cent of the total. The study's authors wrote that fines and penalties would remain a cost of doing business.",
  "The fines were large in total, and paid by shareholders, not by the people who made the decisions.",
  "CNBC, Banks have paid 321 billion dollars in fines since the crisis, 3 March 2017", "https://www.cnbc.com/2017/03/03/banks-have-paid-321-billion-in-fines-since-the-crisis.html", "", "Boston Consulting Group")
r("serageldin", "One banker jailed in the United States for the 2008 crisis", "United States", 40.7128, -74.0060, 2013, "reference",
  "Kareem Serageldin, a senior trader at Credit Suisse, pleaded guilty to conspiring to falsify the prices of mortgage bonds in his books as the market fell in 2007, and was sentenced in 2013 to 30 months in prison. He is widely reported to be the only Wall Street banker imprisoned in the United States for conduct connected to the financial crisis.",
  "Banks were fined; in the United States almost no individual banker was imprisoned.",
  "Wikipedia, Kareem Serageldin", "https://en.wikipedia.org/wiki/Kareem_Serageldin", "")
r("ftc_credit", "One in five consumers found an error on a credit report", "United States", 38.8932, -77.0257, 2013, "official",
  "A study for the United States Federal Trade Commission, released in February 2013, found that one in five consumers had an error on at least one of their three credit reports, and that 5 per cent of consumers had errors that could lead to less favourable terms on loans.",
  "The files that set the price of a household's credit are kept by firms the household did not choose, and many are wrong.",
  "US Federal Trade Commission, FTC study finds five percent of consumers had errors on their credit reports, 11 February 2013", "https://www.ftc.gov/news-events/news/press-releases/2013/02/ftc-study-finds-five-percent-consumers-had-errors-their-credit-reports-could-result-less-favorable-terms-loans", "experian", "Federal Trade Commission")
r("equifax_breach", "A credit bureau exposed the data of about 147 million people", "United States", 33.7966, -84.3867, 2019, "official",
  "In 2017 a data breach at Equifax exposed the personal information of about 147 million people. In 2019 Equifax agreed with the Federal Trade Commission, the Consumer Financial Protection Bureau and the states to resolve the case on terms that included up to 425 million dollars to help people affected.",
  "The person graded cannot leave the bureau, and carries the cost when it fails.",
  "US Federal Trade Commission, Equifax data breach settlement", "https://www.ftc.gov/enforcement/refunds/equifax-data-breach-settlement", "equifax", "Federal Trade Commission")
r("imf_tbtf", "Expected rescues were worth up to 300 billion dollars a year to large banks", "United States", 38.8990, -77.0440, 2014, "official",
  "In its Global Financial Stability Report of April 2014 the International Monetary Fund estimated that in 2012 the implicit subsidy to global systemically important banks, the lower cost at which they borrow because lenders expect governments to support them, was up to 70 billion dollars in the United States and up to 300 billion dollars in the euro area, depending on the estimate. It found the subsidy encouraged excessive borrowing and risk-taking.",
  "Being too big to fail is worth money every year, and the public guarantee is what pays it.",
  "IMF Survey, Big banks benefit from government subsidies, 31 March 2014", "https://www.imf.org/external/pubs/ft/survey/so/2014/pol033114a.htm", "jpm", "International Monetary Fund")
r("ofr_repo", "The US repo market lends about 12.6 trillion dollars a day", "United States", 38.8972, -77.0353, 2025, "official",
  "The Office of Financial Research of the United States Treasury estimated that the repo market averaged about 12.6 trillion dollars in daily exposures in the third quarter of 2025, about 700 billion more than earlier estimates. Of this, 4.4 trillion dollars was centrally cleared by the Fixed Income Clearing Corporation, 3.1 trillion settled on BNY's tri-party platform, and 5.0 trillion was non-centrally cleared bilateral repo, collected in full only from July 2025.",
  "One of the largest markets in the world was partly invisible to regulators until 2025.",
  "Office of Financial Research, Sizing the U.S. repo market, 4 December 2025", "https://www.financialresearch.gov/the-ofr-blog/2025/12/04/sizing-us-repo-market/", "bny", "Office of Financial Research")
r("isla2025", "About 3 trillion euros of securities were on loan", "United Kingdom", 51.5155, -0.0922, 2025, "research",
  "The International Securities Lending Association reported that at the end of June 2025 securities worth 37.4 trillion euros were available for lending worldwide and 3.0 trillion euros were on loan. Equities made up 28.4 trillion euros of the lendable total and 1.3 trillion of the loans. In its next report it said that lending revenues reached nearly 15 billion dollars in 2025, the highest on record.",
  "Investors' shares and bonds are lent out for a fee, most often without the owner knowing to whom.",
  "International Securities Lending Association, Securities Lending Market Report H1 2025, September 2025", "https://docs.islaemea.org/download/latest/isla-23rd-edition-securities-lending-market-review-h1-2025-10-september-2025", "statestreet", "ISLA")
r("woccu2024", "412.7 million people belong to a credit union", "United States", 43.0570, -89.4610, 2025, "research",
  "The World Council of Credit Unions counted 67,137 credit unions in 101 countries at the end of 2024, with 412.7 million members and 3.83 trillion dollars in assets.",
  "Banks owned by their own customers are a large part of the system, though rarely the part people think of.",
  "World Council of Credit Unions, Statistical Report 2024", "https://www.woccu.org/our_network/statistics", "woccu", "World Council of Credit Unions")
r("aig2008", "An insurer was rescued with up to 182.3 billion dollars", "United States", 40.7059, -74.0083, 2008, "reference",
  "In September 2008 the American International Group, then one of the largest insurers in the world, could not meet collateral calls on credit default swaps sold by its financial products unit. The Federal Reserve and the Treasury committed up to 182.3 billion dollars to rescue it. Much of the money passed through to the banks that had bought the swaps. The government sold its last AIG shares in December 2012 and reported an overall positive return of 22.7 billion dollars.",
  "An insurer that sold default protection without reserves became a channel through which bank losses passed to the public purse.",
  "Wikipedia, American International Group", "https://en.wikipedia.org/wiki/American_International_Group", "aig")
r("bigthree", "Three asset managers are the largest owner of 88 per cent of S&P 500 companies", "Netherlands", 52.3560, 4.9550, 2017, "research",
  "Jan Fichtner, Eelke Heemskerk and Javier Garcia-Bernardo of the University of Amsterdam found that BlackRock, Vanguard and State Street together constituted the largest shareholder in 88 per cent of the companies in the S&P 500 and in 40 per cent of all listed companies in the United States. They found that the three vote in a coordinated way at most meetings and nearly always with management.",
  "Index funds have turned three firms into the common owners of most of American industry.",
  "Fichtner, Heemskerk and Garcia-Bernardo, Hidden power of the Big Three? Business and Politics, 2017", "https://doi.org/10.1017/bap.2017.6", "blackrock", "University of Amsterdam")
r("mmf2008", "A money market fund broke the buck, and the Treasury guaranteed the industry", "United States", 40.7128, -74.0060, 2008, "reference",
  "On 16 September 2008, the day after Lehman Brothers filed for bankruptcy, the Reserve Primary Fund, which held Lehman debt, announced that its shares had fallen below one dollar. Investors withdrew heavily from money market funds generally, and on 19 September the United States Treasury announced a temporary guarantee programme for money market funds. The Investment Company Institute reported that American money market funds held about 7.65 trillion dollars in December 2025.",
  "A fund sold as being as good as cash turned out to need a government guarantee to stay that way.",
  "Wikipedia, Reserve Primary Fund; Investment Company Institute, money market fund assets", "https://en.wikipedia.org/wiki/Reserve_Primary_Fund", "federated")
r("hfr2025", "Hedge funds held a record 5.15 trillion dollars", "United States", 41.8781, -87.6298, 2026, "research",
  "HFR reported that total global hedge fund capital rose by a record 642.8 billion dollars in 2025 to end the year at 5.15 trillion dollars, the first time it had passed 5 trillion. The HFRI Fund Weighted Composite Index rose 12.5 per cent in 2025.",
  "Hedge funds are larger than ever, and most of their borrowing comes from the dealer banks.",
  "HFR, Global hedge fund industry capital surges past historic 5 trillion dollar milestone, 22 January 2026", "https://www.hfr.com/media/market-commentary/global-hedge-fund-industry-capital-surges-past-historic-5-trillion-milestone/", "bridgewater", "HFR")
r("ltcm", "Fourteen firms took over a failing hedge fund at the central bank's request", "United States", 40.7083, -74.0089, 1998, "reference",
  "In September 1998 Long-Term Capital Management, a hedge fund that had borrowed heavily from banks, lost most of its capital. The Federal Reserve Bank of New York organised a meeting of its lenders, and 14 banks and dealers put in about 3.6 billion dollars to take over the fund and wind down its positions. No public money was used.",
  "A private fund's failure was judged too dangerous to the banks that lent to it to be allowed to happen in the ordinary way.",
  "Wikipedia, Long-Term Capital Management", "https://en.wikipedia.org/wiki/Long-Term_Capital_Management", "")
r("phalippou", "Private equity funds paid about 230 billion dollars in carried interest", "United Kingdom", 51.7520, -1.2577, 2020, "research",
  "Ludovic Phalippou of the University of Oxford estimated that private equity funds raised between 2006 and 2015 had paid about 230 billion dollars in carried interest, the managers' share of gains, while returning to their investors about the same as public stock market index funds since 2006. He found that the number of private equity billionaires rose from 3 in 2005 to 22 in 2020.",
  "Private equity managers earned very large fees while their investors earned about what an index fund would have paid.",
  "Phalippou, An inconvenient fact: private equity returns and the billionaire factory, 2020", "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3623820", "blackstone")
r("gupta", "Private equity ownership raised deaths in American nursing homes by about 10 per cent", "United States", 40.7295, -73.9965, 2021, "research",
  "Atul Gupta, Sabrina Howell, Constantine Yannelis and Abhinav Gupta studied American nursing homes bought by private equity firms between 2000 and 2017. They found that private equity ownership increased the short-term mortality of Medicare patients by about 10 per cent, implying about 20,150 lives lost over the twelve-year sample, while staffing fell and costs billed per patient rose.",
  "When a buyout firm cuts costs in a care home, the residents bear the cost.",
  "Gupta, Howell, Yannelis and Gupta, Does private equity investment in healthcare benefit patients? NBER working paper 28474, 2021", "https://www.nber.org/papers/w28474", "")
r("imf_pc", "Private credit reached about 2.1 trillion dollars", "United States", 38.8990, -77.0440, 2024, "official",
  "The International Monetary Fund's Global Financial Stability Report of April 2024 estimated the global private credit market at about 2.1 trillion dollars in 2023, roughly three quarters of it in the United States. It warned that the loans are seldom traded, so their values are estimated infrequently by the funds themselves, and that the interconnections between private credit funds, banks, insurers and private equity were not well understood.",
  "A fast-growing kind of lending is valued by the lenders themselves and watched by nobody in full.",
  "International Monetary Fund, Global Financial Stability Report, April 2024, chapter 2", "https://www.imf.org/en/Publications/GFSR/Issues/2024/04/16/global-financial-stability-report-april-2024", "ares", "International Monetary Fund")
r("pdb2024", "557 public development banks hold about 23 trillion dollars", "China", 39.9925, 116.3060, 2026, "research",
  "The Public Development Banks and Development Financing Institutions database, kept by the Institute of New Structural Economics at Peking University with the French Development Agency, counted 557 institutions in 155 countries and economies in the first quarter of 2026, with combined assets of about 23 trillion dollars in 2024. The Finance in Common network describes them as financing about 10 per cent of world investment each year.",
  "Public banks are a large part of world finance, mostly unseen by the people they lend on behalf of.",
  "Peking University, Public Development Banks and Development Financing Institutions database, 2026 update", "https://www.nse.pku.edu.cn/en/Research/PublicDevelopmentFinance/LatestNews/60db65b0ff5e49e4bf4ee53fb1bf7d06.htm", "cdb", "Peking University")
r("microbar", "139.9 million microfinance borrowers, 80 per cent of them women", "France", 48.8566, 2.3522, 2019, "research",
  "The Microfinance Barometer 2019, published by Convergences from MIX Market data, reported that microfinance institutions served 139.9 million borrowers in 2018, up from 98 million in 2009. Eighty per cent were women and 65 per cent lived in rural areas. South Asia had 85.6 million borrowers. The gross loan portfolio was about 124 billion dollars.",
  "Small loans reached a very large number of poor women, at rates far above those banks charge the rich.",
  "Convergences, Microfinance Barometer 2019", "https://convergences.org/en/?p=119115", "grameen", "Convergences")
r("ftx", "A crypto exchange's founder was sentenced to 25 years", "United States", 40.7143, -74.0028, 2024, "court",
  "On 28 March 2024 Samuel Bankman-Fried, founder of the crypto exchange FTX, was sentenced in New York to 25 years in prison after his conviction on seven counts of fraud and conspiracy. Prosecutors said he had taken about 8 billion dollars of customer money held by FTX and used it for his trading firm, investments, property and political donations.",
  "An exchange that held its customers' money and traded with it in the same firm did what separate layers of the main system exist to prevent.",
  "US Attorney's Office, Southern District of New York, Samuel Bankman-Fried sentenced to 25 years, 28 March 2024", "https://www.justice.gov/usao-sdny/pr/samuel-bankman-fried-sentenced-25-years-his-orchestration-multiple-fraudulent-schemes", "")
r("tether", "The largest stablecoin issuer holds more than 100 billion dollars of US Treasury bills", "El Salvador", 13.6929, -89.2182, 2025, "company",
  "Tether, the issuer of USDT, publishes quarterly reports on its reserves. Its attestation for the second quarter of 2025 reported about 127 billion dollars of United States Treasury bills held directly. By late 2025 the total value of stablecoins in circulation exceeded 300 billion dollars, most of it USDT and Circle's USDC.",
  "A private token company has become one of the larger lenders to the United States government.",
  "Tether, Transparency and quarterly attestations", "https://tether.to/en/transparency/", "tether")
r("cbdc", "Three countries have launched a central bank digital currency", "United States", 38.8920, -77.0410, 2026, "research",
  "The Atlantic Council's Central Bank Digital Currency Tracker lists three countries that have fully launched a retail central bank digital currency, the Bahamas, Jamaica and Nigeria, with 49 in the pilot stage and more than 130 countries exploring one.",
  "Central banks are testing whether to offer the public digital money directly, and the public has so far shown little interest.",
  "Atlantic Council, Central Bank Digital Currency Tracker", "https://www.atlanticcouncil.org/cbdctracker/", "cbbahamas", "Atlantic Council")
r("overdraft", "American banks collected 15.47 billion dollars in overdraft fees", "United States", 38.8978, -77.0398, 2021, "official",
  "The Consumer Financial Protection Bureau estimated that overdraft and non-sufficient funds fee revenue at banks and credit unions reached 15.47 billion dollars in 2019, close to two thirds of reported fee revenue, and that JPMorgan Chase, Wells Fargo and Bank of America brought in 44 per cent of the amount reported by banks with assets over 1 billion dollars. Earlier research by the Bureau found that fewer than 9 per cent of consumer accounts, paying ten or more overdrafts a year, accounted for close to 80 per cent of overdraft revenue.",
  "Bank fees fall hardest on the customers with the least money.",
  "Consumer Financial Protection Bureau, CFPB research shows banks' deep dependence on overdraft fees, December 2021", "https://www.consumerfinance.gov/about-us/newsroom/cfpb-research-shows-banks-deep-dependence-on-overdraft-fees/", "cfpb", "Consumer Financial Protection Bureau")
# ---- used by the reference library essays
r("hsbc2012", "HSBC paid 1.9 billion dollars after laundering drug money", "United States", 38.8950, -77.0250, 2012, "official",
  "In December 2012 HSBC agreed to forfeit 1.256 billion dollars and pay 665 million dollars in civil penalties under a deferred prosecution agreement with the United States Department of Justice. It admitted that its anti-money-laundering failures had allowed at least 881 million dollars in drug trafficking proceeds, including from Mexican and Colombian cartels, to be laundered through it, and that it had moved money for sanctioned countries. No individual was prosecuted.",
  "One of the largest banks in the world admitted carrying cartel money, paid, and kept its licence.",
  "US Department of Justice, HSBC Holdings plc and HSBC Bank USA N.A. admit to anti-money laundering and sanctions violations, 11 December 2012", "https://www.justice.gov/opa/pr/hsbc-holdings-plc-and-hsbc-bank-usa-na-admit-anti-money-laundering-and-sanctions-violations", "hsbc", "US Department of Justice")
r("danske", "About 200 billion euros of suspect money flowed through one Estonian branch", "Denmark", 55.6761, 12.5683, 2022, "official",
  "Danske Bank's Estonian branch handled about 200 billion euros of payments from non-resident customers, many from Russia and other former Soviet states, between 2007 and 2015, according to the bank's own 2018 investigation. In December 2022 Danske Bank pleaded guilty in the United States to conspiring to defraud American banks about its anti-money-laundering controls, so as to keep its access to the dollar through their correspondent accounts, and agreed to forfeit about 2 billion dollars.",
  "A European bank's branch in a small country became a channel for Russian money into the dollar system, through correspondent accounts.",
  "US Department of Justice, Danske Bank pleads guilty to fraud on U.S. banks, 13 December 2022", "https://www.justice.gov/opa/pr/danske-bank-pleads-guilty-fraud-us-banks-multi-billion-dollar-scheme-access-us-financial", "", "US Department of Justice")
r("tdbank", "The first US bank to plead guilty to money-laundering conspiracy", "United States", 40.2171, -74.7429, 2024, "court",
  "On 10 October 2024 TD Bank, then the tenth-largest bank in the United States, pleaded guilty to conspiring to fail to maintain an anti-money-laundering programme and to launder money, and agreed to penalties of more than 3 billion dollars in total with the Justice Department, the Treasury's financial crimes unit and its regulators, and to a cap on its growth in the United States. The Attorney General said it was the first bank in the country's history to plead guilty to conspiracy to commit money laundering. Prosecutors said the bank had starved its compliance programme to keep costs down.",
  "Prosecutors said the bank held down spending on anti-laundering checks to keep its costs low.",
  "US Department of Justice, TD Bank pleads guilty to Bank Secrecy Act and money laundering conspiracy violations, 10 October 2024", "https://www.justice.gov/opa/pr/td-bank-pleads-guilty-bank-secrecy-act-and-money-laundering-conspiracy-violations-18b", "td", "US Department of Justice")
r("fincen", "Banks reported 2 trillion dollars of suspicious payments, and kept processing them", "United States", 38.9050, -77.0440, 2020, "press",
  "In September 2020 the International Consortium of Investigative Journalists and BuzzFeed News published the FinCEN Files, based on more than 2,100 suspicious activity reports filed by banks with the United States Treasury's Financial Crimes Enforcement Network. The reports covered more than 2 trillion dollars of transactions between 1999 and 2017 flagged by nearly 90 institutions. Deutsche Bank had flagged about 1.3 trillion dollars and JPMorgan about 514 billion. In many cases the banks kept moving money for the clients they reported.",
  "Banks reported suspicious payments as the law required, and often kept processing them.",
  "International Consortium of Investigative Journalists, FinCEN Files, September 2020", "https://www.icij.org/investigations/fincen-files/", "deutsche", "ICIJ")
r("libor", "Banks rigged the interest rate behind hundreds of trillions of dollars of contracts", "United Kingdom", 51.5074, -0.1278, 2012, "reference",
  "Libor, the London Interbank Offered Rate, was set each day from estimates submitted by a panel of banks of what they would pay to borrow, and was the reference for loans, mortgages and derivatives worth hundreds of trillions of dollars. From 2012 investigations in several countries found that traders at banks including Barclays, UBS, RBS and Deutsche Bank had manipulated their submissions to benefit their trading positions. Barclays was the first to settle, in June 2012, for about 290 million pounds. Fines on banks for rigging Libor and related rates exceeded 9 billion dollars. Libor was replaced, for dollars, by SOFR.",
  "The price at the centre of the system was set by the banks that profited from it, and they set it dishonestly.",
  "Wikipedia, Libor scandal", "https://en.wikipedia.org/wiki/Libor_scandal", "barclays")
r("fx2015", "Four banks pleaded guilty to rigging currency rates", "United States", 38.8950, -77.0250, 2015, "official",
  "On 20 May 2015 Citicorp, JPMorgan Chase, Barclays and the Royal Bank of Scotland agreed to plead guilty to conspiring to manipulate the price of dollars and euros in the currency market, and to pay criminal fines of more than 2.5 billion dollars. Traders had coordinated through an electronic chat room. UBS pleaded guilty to wire fraud for manipulating Libor, in breach of an earlier agreement. The Federal Reserve imposed further penalties of more than 1.8 billion dollars.",
  "The largest market in the world, the market for currencies, was rigged by the banks that dominate it.",
  "US Department of Justice, Five major banks agree to parent-level guilty pleas, 20 May 2015", "https://www.justice.gov/opa/pr/five-major-banks-agree-parent-level-guilty-pleas", "citi", "US Department of Justice")
r("wells2020", "A bank opened millions of accounts customers never asked for", "United States", 34.0522, -118.2437, 2020, "official",
  "In February 2020 Wells Fargo agreed to pay 3 billion dollars to resolve criminal and civil investigations into a practice, from 2002 to 2016, of pressuring employees to meet unrealistic sales goals, which led thousands of them to open millions of accounts or products without customers' consent, often by creating false records or misusing customers' identities. The criminal case was settled with a deferred prosecution agreement.",
  "Staff pressed to meet sales targets opened accounts that customers had never asked for.",
  "US Department of Justice, Wells Fargo agrees to pay 3 billion dollars, 21 February 2020", "https://www.justice.gov/archives/opa/pr/wells-fargo-agrees-pay-3-billion-resolve-criminal-and-civil-investigations-sales-practices", "wfc", "US Department of Justice")
r("wells_fair", "Black and Hispanic borrowers were charged more for mortgages", "United States", 38.8950, -77.0250, 2012, "official",
  "In July 2012 the United States Department of Justice announced that Wells Fargo would pay more than 175 million dollars to resolve allegations that its independent mortgage brokers charged Black and Hispanic borrowers higher fees and rates than white borrowers with similar credit, and steered thousands of them into subprime loans when white borrowers with similar credit received prime loans, between 2004 and 2009. Wells Fargo did not admit wrongdoing.",
  "The same credit record bought a worse loan for some borrowers than for others.",
  "US Department of Justice, Justice Department reaches settlement with Wells Fargo resulting in more than 175 million dollars in relief, 12 July 2012", "https://www.justice.gov/opa/pr/justice-department-reaches-settlement-wells-fargo-resulting-more-175-million-relief", "wfc", "US Department of Justice")
r("fed_dfa", "The richest 1 per cent own half of all American shares", "United States", 38.8929, -77.0456, 2025, "official",
  "The Federal Reserve's Distributional Financial Accounts show that in the third quarter of 2025 the top 1 per cent of American households by wealth held about 50 per cent of all corporate equities and mutual fund shares owned by households, while the bottom half held about 1 per cent.",
  "When finance raises the price of shares, half of the gain goes to one household in a hundred.",
  "Board of Governors of the Federal Reserve System, Distributional Financial Accounts", "https://www.federalreserve.gov/releases/z1/dataviz/dfa/", "")


# ---- round 3: the record of misconduct, and size and power
r("ec_cartels", "The European Commission fined banks for cartels in rates and currencies", "Belgium", 50.8503, 4.3517, 2019, "official",
  "On 4 December 2013 the European Commission fined eight banks a total of 1.71 billion euros for taking part in cartels in derivatives tied to the euro and Japanese yen interest-rate benchmarks. Barclays, Deutsche Bank, RBS and Société Générale took part in the euro cartel between 2005 and 2008; Barclays escaped a fine of about 690 million euros by reporting it. On 16 May 2019 the Commission fined Barclays, RBS, Citigroup, JPMorgan and MUFG a total of 1.07 billion euros for two cartels in the market for spot currency trading in 11 currencies; UBS, which revealed them, was not fined.",
  "Banks that were meant to compete with each other agreed among themselves instead.",
  "European Commission decisions of 4 December 2013 and 16 May 2019, as reported by Global Custodian and RTÉ", "https://www.globalcustodian.com/ec-fines-banks-e1-71-billion-in-interest-rate-derivatives-cases/", "barclays", "European Commission")
r("ppi", "British lenders repaid more than 38 billion pounds for mis-sold insurance", "United Kingdom", 51.5074, -0.1278, 2020, "official",
  "Payment protection insurance was sold alongside loans, mortgages and credit cards to cover repayments if the borrower fell ill or lost a job. The Financial Conduct Authority says it was often mis-sold and often poor value, with the seller taking unfair commission. From 2011, more than 32.4 million complaints were made to firms, and by April 2021 they had paid more than 38.3 billion pounds in refunds. The regulator calls it the largest consumer redress exercise in British history.",
  "An add-on product sold with ordinary loans became the largest refund in British history.",
  "Financial Conduct Authority, PPI complaints deadline: final report (April 2020) and PPI complaints page", "https://www.fca.org.uk/consumers/payment-protection-insurance/claim-mis-sold-PPI", "fca", "Financial Conduct Authority")
r("ubs2009", "UBS paid 780 million dollars and handed over clients' names", "United States", 38.8950, -77.0250, 2009, "official",
  "In February 2009 UBS, Switzerland's largest bank, entered a deferred prosecution agreement with the United States Department of Justice on a charge of conspiring to defraud the United States by helping American clients hide accounts from the tax authority. It agreed to pay 780 million dollars, to leave the business of serving Americans with undeclared accounts, and to hand over the identities of some account holders. In August 2009 a further agreement provided for information on about 4,450 accounts.",
  "Switzerland's largest bank admitted helping American clients hide money from the tax authority.",
  "US Department of Justice, UBS enters into deferred prosecution agreement, 18 February 2009", "https://www.justice.gov/opa/pr/2009/February/09-tax-136.html", "ubs", "US Department of Justice")
r("cs2014", "Credit Suisse pleaded guilty to helping Americans evade tax", "United States", 38.8950, -77.0250, 2014, "official",
  "On 19 May 2014 Credit Suisse pleaded guilty to conspiring to help American taxpayers file false tax returns, and agreed to pay a total of 2.6 billion dollars to the Justice Department, the Federal Reserve and the New York State Department of Financial Services, which the Department called the highest payment ever in a criminal tax case. According to the Department, the bank helped clients hide income in sham accounts, destroyed account records and hand-delivered cash from accounts. Eight of its employees had been indicted since 2011; the bank kept its licence to operate in the United States.",
  "A major bank pleaded guilty to a crime for the first time in about twenty years, and kept its licence.",
  "US Department of Justice, Credit Suisse pleads guilty to conspiracy to aid and assist US taxpayers in filing false returns, 19 May 2014", "https://www.justice.gov/opa/pr/2014/May/14-ag-531.html", "", "US Department of Justice")
r("abacus", "Goldman Sachs paid 550 million dollars over a mortgage bond built to fail", "United States", 38.8950, -77.0250, 2010, "official",
  "On 15 July 2010 the Securities and Exchange Commission announced that Goldman Sachs would pay 550 million dollars, then a record for a Wall Street firm, to settle charges that it misled investors in Abacus 2007-AC1, a product built from subprime mortgage bonds, just as the housing market was starting to collapse. The commission had alleged that a hedge fund betting against the product helped choose what went into it, and that investors were not told. Goldman acknowledged that its marketing materials contained incomplete information, without admitting or denying the allegations.",
  "The bank sold investors a product without telling them that the client who helped design it was betting it would fail.",
  "US Securities and Exchange Commission, Goldman Sachs to pay record 550 million dollars, 15 July 2010", "https://sec.gov/news/press/2010/2010-123.htm", "gs", "US Securities and Exchange Commission")
r("rmbs", "JPMorgan and Bank of America paid 13 and 16.65 billion dollars over mortgage bonds", "United States", 38.8950, -77.0250, 2014, "official",
  "In November 2013 the Justice Department and its federal and state partners announced a 13 billion dollar agreement with JPMorgan, then the largest with a single company in American history, over mortgage bonds packaged and sold by JPMorgan, Bear Stearns and Washington Mutual before 2009. JPMorgan acknowledged that it had regularly told investors the loans met its lending standards. In August 2014 Bank of America agreed to pay 16.65 billion dollars over the sale of mortgage bonds and related fraud before and during the crisis, including a 5 billion dollar civil penalty. Both agreements resolved civil claims.",
  "The bonds were sold as built from loans that met the bank's standards, and many were not.",
  "US Department of Justice, record 13 billion dollar settlement with JPMorgan (19 November 2013) and Bank of America to pay 16.65 billion dollars (21 August 2014)", "https://www.justice.gov/opa/pr/2014/August/14-ag-884.html", "bofa", "US Department of Justice")
r("holder2013", "The Attorney General said some banks had become difficult to prosecute", "United States", 38.8950, -77.0250, 2013, "press",
  "On 6 March 2013 the United States Attorney General, Eric Holder, told the Senate Judiciary Committee that the size of some financial institutions had made them difficult to prosecute, because prosecutors were warned that a criminal charge could harm the national and world economy. He was answering a question about the agreement with HSBC. In May 2013 he told lawmakers that no bank was too big to jail.",
  "The country's chief prosecutor said in public that a bank's size weighed on whether to charge it.",
  "PBS Frontline, Holder: big banks' clout has an inhibiting impact on prosecutions, 6 March 2013", "https://www.pbs.org/wgbh/frontline/article/holder-big-banks-clout-has-an-inhibiting-impact-on-prosecutions/", "", "PBS Frontline")
r("banks1984", "The United States had about 14,500 commercial banks in 1984 and about 4,000 in 2023", "United States", 40.1020, -88.2272, 2024, "research",
  "In 1984 there were 14,483 commercial banks insured by the Federal Deposit Insurance Corporation. By 2023 there were 4,027, a fall of 72 per cent, with mergers and acquisitions the main cause, according to a study at the University of Illinois using FDIC data. The number of branches rose over the same period.",
  "Most American banks of forty years ago have been absorbed by others.",
  "Mashange, An explanation of the changes in the number of commercial banks and branches across the US, farmdoc daily, University of Illinois, September 2024", "https://farmdocdaily.illinois.edu/2024/09/an-explanation-of-the-changes-in-the-number-of-commercial-banks-and-branches-across-the-us.html", "fdic", "University of Illinois")
r("jpm_rescues", "JPMorgan bought three failing rivals at the government's request", "United States", 40.7559, -73.9756, 2023, "press",
  "In March 2008 JPMorgan Chase bought the failing investment bank Bear Stearns. On 25 September 2008 the deposit insurer seized Washington Mutual, with 307 billion dollars of assets the largest bank failure in American history, and sold its banking operations to JPMorgan for 1.9 billion dollars. On 1 May 2023 it sold most of First Republic Bank, the second-largest failure, to JPMorgan for 10.6 billion dollars. A 1994 law bars any bank from buying another if it would then hold more than 10 per cent of the country's deposits, but exempts the purchase of a failing bank.",
  "Each rescue was arranged by the government, and each left the largest bank larger.",
  "CNN Money, JPMorgan buys WaMu (25 September 2008); Fortune, The 1994 regulatory loophole behind the First Republic deal (2 May 2023)", "https://fortune.com/2023/05/02/jamie-dimon-jp-morgan-first-republic-loophole/", "jpm", "Fortune")
r("bonus2008", "Wall Street paid 18.4 billion dollars in bonuses in the year of the rescue", "United States", 42.6526, -73.7562, 2009, "official",
  "The New York State Comptroller estimated that the securities industry paid its employees in New York City 18.4 billion dollars in cash bonuses for 2008, 44 per cent less than in 2007, in a year when the industry's broker-dealer operations lost a record amount. The Comptroller noted that the federal Troubled Asset Relief Program had restricted bonuses for top executives but not for other employees.",
  "The year the industry was rescued, it still paid out billions in bonuses.",
  "Office of the New York State Comptroller, DiNapoli: Wall Street bonuses fell 44% in 2008, 28 January 2009", "https://www.osc.ny.gov/press/releases/2009/01/dinapoli-wall-street-bonuses-fell-44-2008", "", "Office of the New York State Comptroller")
r("bebchuk", "Bear Stearns and Lehman executives took out about 2.4 billion dollars before the collapse", "United States", 42.3770, -71.1167, 2010, "research",
  "Lucian Bebchuk, Alma Cohen and Holger Spamann of Harvard Law School studied pay at Bear Stearns and Lehman Brothers from 2000 to 2008. They estimate that the top five executives of each firm took cash of about 1.4 billion dollars at Bear Stearns and about 1 billion at Lehman from cash bonuses and sales of shares, more than the value of their holdings at the start of the period, so that their gains over the period were large and positive although both firms collapsed. The bonuses were not reclaimed when the firms failed.",
  "The firms collapsed; the people who ran them had already been paid.",
  "Bebchuk, Cohen and Spamann, The wages of failure: executive compensation at Bear Stearns and Lehman 2000-2008, Yale Journal on Regulation 27 (2010)", "https://ecgi.global/working-paper/wages-failure-executive-compensation-bear-stearns-and-lehman-2000-2008", "", "Harvard Law School")
r("glba1999", "A merger that broke the law was followed by a change in the law", "United States", 38.8920, -77.0450, 1999, "reference",
  "In April 1998 Citicorp and Travelers Group announced a merger that combined a deposit bank with a securities firm and an insurer, which the Glass-Steagall Act of 1933 and the Bank Holding Company Act of 1956 did not allow. The Federal Reserve gave the new Citigroup a temporary waiver in September 1998. The Gramm-Leach-Bliley Act, signed on 12 November 1999, repealed the parts of Glass-Steagall that had kept those businesses apart. Citigroup's own history describes the expected repeal as crucial to the merger.",
  "The firm went ahead first and the law was changed to fit it afterwards.",
  "Wikipedia, Gramm-Leach-Bliley Act; Citigroup, Momentous encounter leads to merger (1998)", "https://en.wikipedia.org/wiki/Gramm%E2%80%93Leach%E2%80%93Bliley_Act", "citi", "Wikipedia")
r("citi2013", "Citigroup's draft supplied 70 of 85 lines of a bill", "United States", 40.7560, -73.9900, 2013, "press",
  "In May 2013 the New York Times reported that recommendations from Citigroup's lobbyists were reflected in more than 70 lines of an 85-line bill approved by the House Financial Services Committee to roll back a 2010 rule on banks' derivatives trading, and that two important paragraphs were copied nearly word for word from a draft prepared by Citigroup with other banks.",
  "The bank's lobbyists drafted most of the bill that would loosen the rules on the bank.",
  "NPR, When lobbyists literally write the bill, 11 November 2013, reporting the New York Times of 23 May 2013", "https://www.npr.org/sections/itsallpolitics/2013/11/11/243973620/when-lobbyists-literally-write-the-bill", "citi", "New York Times")

GLOSS = {
 "spread": "The gap between two prices or two interest rates, kept by the firm in the middle. A bank that pays savers 1 per cent and charges borrowers 5 has a spread of 4.",
 "GDP": "Gross domestic product: the value of all the goods and services a country produces in a year.",
 "bond": "A loan cut into pieces that investors can buy and sell. The borrower pays interest each year and repays the amount at the end.",
 "bonds": "Loans cut into pieces that investors can buy and sell. The borrower pays interest each year and repays the amount at the end.",
 "share": "A slice of ownership in a company. Its holder is entitled to a part of the profits and a vote.",
 "security": "Any financial claim that can be bought and sold, such as a bond or a share.",
 "securities": "Financial claims that can be bought and sold, such as bonds and shares.",
 "net interest margin": "What a bank earns in interest on its loans and investments, minus what it pays on deposits and borrowings, as a share of its assets.",
 "bank run": "What happens when many depositors ask for their money at the same time and the bank cannot pay them all.",
 "premium": "The regular payment a customer makes to an insurer.",
 "float": "The pool of premiums an insurer holds between collecting them and paying claims.",
 "reinsurer": "An insurer that insures other insurers, taking on part of their largest risks.",
 "index fund": "A fund that buys every security on a published list in the listed proportions, with nobody picking what to buy.",
 "underwrites": "Arranges and guarantees the sale of new bonds or shares for a company or government, for a fee.",
 "market maker": "A firm that always offers both to buy and to sell a security, and earns the small gap between its two prices.",
 "custodian": "A bank that holds securities on behalf of investors and keeps the records, for a fee.",
 "private equity": "Funds that buy whole companies, mostly with borrowed money, and aim to sell them later at a profit.",
 "private credit": "Loans made to companies by investment funds instead of banks.",
 "auditor": "A firm hired to check a company's accounts and state whether they give a true picture.",
 "capital": "The part of a bank's funding that belongs to its owners and absorbs losses first.",
 "clearing": "Working out who owes what to whom after payments or trades have been agreed.",
 "settlement": "The final handing over of money or securities, after which the deal cannot be undone.",
 "netting": "Adding up what several parties owe one another and paying only the differences.",
 "interchange fee": "The fee the shop's bank pays the cardholder's bank on each card payment. The card network sets it.",
 "correspondent": "A bank that holds an account for a foreign bank and makes payments on its behalf.",
 "correspondent bank": "A bank that holds an account for a foreign bank and makes payments on its behalf.",
 "clearing house": "A body that becomes the buyer to every seller and the seller to every buyer, so that a trade is completed even if one side fails.",
 "clearing houses": "Bodies that become the buyer to every seller and the seller to every buyer, so that a trade is completed even if one side fails.",
 "margin": "Cash or securities a trader must hand over in advance as a deposit against possible losses.",
 "margin call": "A demand to hand over more cash or securities because the price of what was pledged has fallen.",
 "margin calls": "Demands to hand over more cash or securities because the price of what was pledged has fallen.",
 "depository": "The body that keeps the master record of who holds each security in a country.",
 "depositories": "The bodies that keep the master record of who holds each security in a country.",
 "nominee": "A name in which property is registered on behalf of its real owners.",
 "repo": "Short for repurchase agreement: selling a security today and agreeing to buy it back later for slightly more. In effect a loan secured on the security.",
 "collateral": "Something of value handed to a lender as security, which the lender keeps if the loan is not repaid.",
 "haircut": "The amount by which a loan is smaller than the collateral behind it, as a cushion for the lender.",
 "leverage": "Using borrowed money to hold more than you could buy with your own. It multiplies gains and losses alike.",
 "mortgages": "Loans secured on property, which the lender can take if the loan is not repaid.",
 "derivative": "A contract whose value depends on the price of something else, such as an interest rate, a currency or a company's debt.",
 "derivatives": "Contracts whose value depends on the price of something else, such as an interest rate, a currency or a company's debt.",
 "interest rate swaps": "Contracts in which two parties exchange a fixed interest payment for one that moves with market rates.",
 "credit rating agency": "A firm that grades how likely a borrower is to repay.",
 "index": "A published list of securities with a weight for each, used to measure a market or to tell a fund what to hold.",
 "dividends": "Payments a company makes to its shareholders out of profit.",
 "money market fund": "A fund that lends its investors' cash for very short periods and aims to be as safe as a bank account.",
 "mobile money": "An account held with a phone company and used through a basic mobile phone, without a bank.",
 "liquidity": "Ready cash, or how easily something can be turned into cash without moving its price.",
 "quadrillion": "A thousand trillion: 1 followed by 15 zeros.",
 "default": "Failing to pay a debt when it is due.",
}
