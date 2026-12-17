# -*- coding: utf-8 -*-
"""The Shadow Half: the directory of bodies. Each sits in its head-office city."""

TYPES = [
 ["std", "World rule-writers & monitors", "The international bodies that count shadow banking, write the rules for banks and set standards against dirty money."],
 ["reg", "National watchdogs", "The central banks, market regulators and councils of the largest markets that hold the binding powers."],
 ["hub", "Regulators of the fund addresses", "The authorities of the small places where most of the world's funds are registered."],
 ["mgr", "Asset managers", "The firms that run ordinary investment funds for savers and pension schemes."],
 ["pe", "Private-markets firms", "Firms that buy companies, lend privately and own property and insurers."],
 ["hf", "Hedge funds & trading firms", "Funds that trade with borrowed money, and the private investment office in the story."],
 ["lend", "Lenders, landlords & firms in the story", "Mortgage companies, landlords, lenders and failed firms that the story examines."],
 ["bank", "Banks behind them", "Banks that lend to shadow banks or took losses when one failed."],
 ["rate", "Rating agencies", "The firms that grade loans and bonds."],
 ["watch", "Auditors, researchers & reporters", "Public auditors, researchers and journalists whose findings the story rests on."],
]

CITY = {
 "Basel": (7.5922, 47.5476), "Madrid": (-3.6922, 40.4530), "Paris": (2.2700, 48.8620), "Washington": (-77.0450, 38.8930), "New York": (-73.9760, 40.7590),
 "London": (-0.0880, 51.5142), "Frankfurt": (8.7020, 50.1096), "Luxembourg": (6.1150, 49.6030), "Dublin": (-6.2410, 53.3480), "George Town": (-81.3790, 19.2950),
 "Beijing": (116.3560, 39.9150), "Mumbai": (72.8370, 18.9330), "Malvern": (-75.5140, 40.0360), "Boston": (-71.0560, 42.3550), "Toronto": (-79.3790, 43.6470),
 "Los Angeles": (-118.4170, 34.0580), "Miami": (-80.1880, 25.7630), "Westport": (-73.3580, 41.1220), "Detroit": (-83.0460, 42.3320), "Pontiac": (-83.2910, 42.6390),
 "Dallas": (-96.8010, 32.7880), "Birmingham AL": (-86.8030, 33.5190), "Nassau": (-77.3554, 25.0443), "Zurich": (8.5390, 47.3700), "Tokyo": (139.7640, 35.6850),
 "Chicago": (-87.6010, 41.7890), "Amsterdam": (4.8870, 52.3640), "Vienna VA": (-77.2650, 38.9010),
}

W = "https://en.wikipedia.org/wiki/"
# (key, name, type, country, city, url, description, most weight, smaller)
O = [
 # ---- world rule-writers and monitors
 ("fsb", "Financial Stability Board", "std", "Switzerland", "Basel", "https://www.fsb.org/", "Set up by the twenty largest economies in 2009 to watch the financial system. It counts nonbank finance every year and issues recommendations, which do not bind its members.", 1, 0),
 ("bis", "Bank for International Settlements", "std", "Switzerland", "Basel", "https://www.bis.org/", "A bank owned by central banks. It houses the Financial Stability Board, the Basel Committee and the insurance supervisors' association.", 0, 0),
 ("bcbs", "Basel Committee on Banking Supervision", "std", "Switzerland", "Basel", "https://www.bis.org/bcbs/", "The committee of bank supervisors that writes the world's rules on how much of their owners' money banks must hold. Its rules cover banks only.", 1, 0),
 ("iais", "International Association of Insurance Supervisors", "std", "Switzerland", "Basel", "https://www.iais.org/", "The body where insurance supervisors agree standards for insurers.", 0, 1),
 ("iosco", "International Organization of Securities Commissions", "std", "Spain", "Madrid", "https://www.iosco.org/", "The body where market regulators agree standards for stock markets and investment funds.", 0, 0),
 ("imf", "International Monetary Fund", "std", "United States", "Washington", "https://www.imf.org/", "Lends to governments and reviews the financial systems of its member countries. Its reviews are one of the tests the Board's members agree to undergo.", 0, 0),
 ("fatf", "Financial Action Task Force", "std", "France", "Paris", "https://www.fatf-gafi.org/", "Sets the world standards for checks against money laundering that countries are expected to write into law.", 0, 1),
 # ---- national watchdogs
 ("fed", "Federal Reserve", "reg", "United States", "Washington", "https://www.federalreserve.gov/", "The central bank of the United States. It supervises large banks, lent more than a trillion dollars in the 2008 emergency and publishes a report on financial stability twice a year.", 1, 0),
 ("sec", "Securities and Exchange Commission", "reg", "United States", "Washington", "https://www.sec.gov/", "The American regulator of markets and investment funds. A court cancelled its 2023 rules for private funds in June 2024.", 1, 0),
 ("fsoc", "Financial Stability Oversight Council", "reg", "United States", "Washington", "https://home.treasury.gov/policy-issues/financial-markets-financial-institutions-and-fiscal-service/fsoc", "A council of American regulators chaired by the Treasury Secretary. It can place a nonbank firm under Federal Reserve supervision and has no firm on its list today.", 1, 0),
 ("fincen", "Financial Crimes Enforcement Network", "reg", "United States", "Vienna VA", "https://www.fincen.gov/", "The Treasury office that receives reports of suspicious payments. Its rule extending money laundering checks to fund managers has been postponed to 2028.", 0, 0),
 ("dol", "Department of Labor", "reg", "United States", "Washington", "https://www.dol.gov/", "Sets the duties of employers who run retirement plans. Its rule of December 2026 protects employers who include private funds.", 0, 1),
 ("ftc", "Federal Trade Commission", "reg", "United States", "Washington", "https://www.ftc.gov/", "The American consumer protection agency. It brought the 2024 case against Invitation Homes.", 0, 1),
 ("fdic", "Federal Deposit Insurance Corporation", "reg", "United States", "Washington", "https://www.fdic.gov/", "The public body that insures deposits at American banks up to 250,000 dollars for each saver.", 0, 1),
 ("boe", "Bank of England", "reg", "United Kingdom", "London", "https://www.bankofengland.co.uk/", "Britain's central bank. It bought 19.3 billion pounds of government bonds in 2022 to stop forced selling by funds used by pension schemes.", 1, 0),
 ("pboc", "People's Bank of China", "reg", "China", "Beijing", "http://www.pbc.gov.cn/en/", "China's central bank.", 0, 0),
 ("nfra", "National Financial Regulatory Administration", "reg", "China", "Beijing", "https://www.nfra.gov.cn/", "China's regulator of banks, insurers and trust companies since 2023. Its predecessor oversaw the closing of every peer-to-peer lending platform by November 2020.", 0, 0),
 ("rbi", "Reserve Bank of India", "reg", "India", "Mumbai", "https://www.rbi.org.in/", "India's central bank. It also licenses the country's nonbank finance companies, and its working group counted illegal lending apps in 2021.", 0, 0),
 # ---- fund addresses
 ("cssf", "Commission de Surveillance du Secteur Financier", "hub", "Luxembourg", "Luxembourg", "https://www.cssf.lu/en/", "Luxembourg's financial regulator. The country holds 23.4 trillion dollars of nonbank assets, the most after the United States.", 1, 0),
 ("cima", "Cayman Islands Monetary Authority", "hub", "Cayman Islands", "George Town", "https://www.cima.ky/", "The regulator of the Cayman Islands. It had 31,547 investment funds on its books in September 2026.", 1, 0),
 ("cbi", "Central Bank of Ireland", "hub", "Ireland", "Dublin", "https://www.centralbank.ie/", "Ireland's central bank and financial regulator. The country holds 11.1 trillion dollars of nonbank assets.", 1, 0),
 # ---- asset managers
 ("blackrock", "BlackRock", "mgr", "United States", "New York", "https://www.blackrock.com/", "The world's largest asset manager, with 15.5 trillion dollars under management at the end of September 2026.", 1, 0),
 ("vanguard", "Vanguard", "mgr", "United States", "Malvern", "https://www.vanguard.com/", "One of the largest managers of low-cost funds that track the stock and bond markets.", 0, 0),
 ("statestreet", "State Street", "mgr", "United States", "Boston", "https://www.statestreet.com/", "A bank and one of the largest managers of funds that track the markets.", 0, 1),
 ("fidelity", "Fidelity Investments", "mgr", "United States", "Boston", "https://www.fidelity.com/", "A large privately owned fund manager and provider of workplace retirement accounts.", 0, 1),
 # ---- private-markets firms
 ("blackstone", "Blackstone", "pe", "United States", "New York", "https://www.blackstone.com/", "The largest private-markets firm, with 1,368 billion dollars at the end of September 2026. Its lending and insurance division is now larger than its buyout division.", 1, 0),
 ("apollo", "Apollo Global Management", "pe", "United States", "New York", "https://www.apollo.com/", "A private-markets firm with about 1.07 trillion dollars at the end of September 2026, most of it in lending and insurance.", 1, 0),
 ("kkr", "KKR", "pe", "United States", "New York", "https://www.kkr.com/", "One of the oldest buyout firms, now also a lender and the owner of an insurer.", 1, 0),
 ("brookfield", "Brookfield", "pe", "Canada", "Toronto", "https://www.brookfield.com/", "A Canadian private-markets firm with more than one trillion dollars, strongest in property and infrastructure.", 1, 0),
 ("carlyle", "Carlyle", "pe", "United States", "Washington", "https://www.carlyle.com/", "A large buyout and private lending firm.", 0, 0),
 ("ares", "Ares Management", "pe", "United States", "Los Angeles", "https://www.aresmgmt.com/", "One of the largest private lenders.", 0, 0),
 ("blueowl", "Blue Owl Capital", "pe", "United States", "New York", "https://www.blueowl.com/", "A private lender that also sells lending funds to ordinary savers.", 0, 1),
 ("cerberus", "Cerberus Capital Management", "pe", "United States", "New York", "https://www.cerberus.com/", "The buyout firm that owned Steward Health Care from 2010 to 2020 and reported a profit of about 800 million dollars on it.", 0, 0),
 ("warburg", "Warburg Pincus", "pe", "United States", "New York", "https://warburgpincus.com/", "A buyout firm. Former Treasury Secretary Timothy Geithner became its president in 2014.", 0, 1),
 # ---- hedge funds
 ("citadel", "Citadel", "hf", "United States", "Miami", "https://www.citadel.com/", "One of the largest hedge fund firms. Former Federal Reserve chair Ben Bernanke became a senior adviser in 2015.", 0, 0),
 ("bridgewater", "Bridgewater Associates", "hf", "United States", "Westport", "https://www.bridgewater.com/", "One of the largest hedge fund firms.", 0, 1),
 ("millennium", "Millennium Management", "hf", "United States", "New York", "https://www.mlp.com/", "One of the largest hedge fund firms.", 0, 1),
 ("archegos", "Archegos Capital Management", "hf", "United States", "New York", "https://www.sec.gov/news/press-release/2022-70", "The private investment office of Bill Hwang. It collapsed in March 2021 and cost banks more than 10 billion dollars.", 0, 0),
 # ---- lenders, landlords and firms in the story
 ("rocket", "Rocket Mortgage", "lend", "United States", "Detroit", "https://www.rocketmortgage.com/", "A mortgage company that is not a bank. It made 4.8 per cent of new American home loans by value in 2025.", 0, 0),
 ("uwm", "United Wholesale Mortgage", "lend", "United States", "Pontiac", "https://www.uwm.com/", "A mortgage company that is not a bank and the largest American home lender by value in 2025, with 6.8 per cent of new loans.", 0, 0),
 ("invitation", "Invitation Homes", "lend", "United States", "Dallas", "https://www.invitationhomes.com/", "The largest landlord of single-family houses in the United States, set up by Blackstone in 2012. It agreed in 2024 to pay 48 million dollars over hidden fees.", 0, 0),
 ("steward", "Steward Health Care", "lend", "United States", "Dallas", "https://www.brookings.edu/articles/lessons-from-the-collapse-of-steward-health-care/", "A hospital chain created by a buyout in 2010. It sold its buildings in 2016 and went bankrupt in May 2024.", 0, 0),
 ("mpt", "Medical Properties Trust", "lend", "United States", "Birmingham AL", "https://www.medicalpropertiestrust.com/", "The property company that bought Steward's hospital buildings for 1.25 billion dollars in 2016 and rented them back.", 0, 1),
 ("tricolor", "Tricolor", "lend", "United States", "Dallas", "https://fortune.com/2025/10/15/jamie-dimon-issues-private-credit-warning-when-you-see-one-cockroach-there-are-probably-more/", "A seller of used cars and lender to buyers with little credit history. It went bankrupt in September 2025.", 0, 1),
 ("zhongzhi", "Zhongzhi Enterprise Group", "lend", "China", "Beijing", "https://www.caixinglobal.com/2026-02-09/china-court-widens-shadow-banking-giant-zhongzhis-bankruptcy-case-102413011.html", "A Chinese financial group that took savers' money and lent to property developers. It entered bankruptcy in January 2024 with debts of up to 460 billion yuan.", 0, 0),
 ("ftx", "FTX", "lend", "Bahamas", "Nassau", "https://www.justice.gov/archives/opa/pr/samuel-bankman-fried-sentenced-25-years-his-orchestration-multiple-fraudulent-schemes", "A company for trading digital coins that held customers' money like a bank. It failed in November 2022 with about 8 billion dollars of customer money missing.", 0, 0),
 ("reserve", "Reserve Primary Fund", "lend", "United States", "New York", "https://elischolar.library.yale.edu/journal-of-financial-crises/vol7/iss2/9/", "The oldest American money market fund. On 16 September 2008 its shares fell below one dollar and a run on such funds began.", 0, 0),
 ("aig", "American International Group", "lend", "United States", "New York", "https://www.gao.gov/products/gao-11-616", "An insurer. The United States authorised 182.3 billion dollars to keep it from failing in 2008.", 0, 0),
 # ---- banks
 ("jpm", "JPMorgan Chase", "bank", "United States", "New York", "https://www.jpmorganchase.com/", "The largest American bank. It wrote off 170 million dollars on the lender Tricolor in 2025.", 1, 0),
 ("jefferies", "Jefferies", "bank", "United States", "New York", "https://www.jefferies.com/", "An investment bank. A fund it runs reported 715 million dollars tied to First Brands in 2025.", 0, 1),
 ("ubs", "UBS", "bank", "Switzerland", "Zurich", "https://www.ubs.com/", "Switzerland's largest bank. It took over Credit Suisse in 2023 and reported more than 500 million dollars tied to First Brands in 2025.", 0, 0),
 ("cs", "Credit Suisse", "bank", "Switzerland", "Zurich", "https://www.justice.gov/usao-sdny/pr/founder-and-head-archegos-capital-management-bill-hwang-sentenced-18-years-prison", "A Swiss bank that lost 5.5 billion dollars when Archegos collapsed in 2021. It was taken over by UBS in 2023.", 0, 0),
 ("nomura", "Nomura", "bank", "Japan", "Tokyo", "https://www.nomuraholdings.com/", "A Japanese investment bank and one of the lenders that lost money on Archegos.", 0, 1),
 # ---- rating agencies
 ("moodys", "Moody's", "rate", "United States", "New York", "https://www.moodys.com/", "One of the three large rating agencies.", 0, 1),
 ("sp", "S&P Global Ratings", "rate", "United States", "New York", "https://www.spglobal.com/ratings/", "One of the three large rating agencies.", 0, 1),
 ("fitch", "Fitch Ratings", "rate", "United States", "New York", "https://www.fitchratings.com/", "One of the three large rating agencies.", 0, 1),
 # ---- auditors, researchers and reporters
 ("gao", "Government Accountability Office", "watch", "United States", "Washington", "https://www.gao.gov/", "The auditors who work for the United States Congress. Their reports give the cost of the 2008 rescues and the growth of nonbank mortgage companies.", 0, 0),
 ("booth", "University of Chicago Booth School of Business", "watch", "United States", "Chicago", "https://www.chicagobooth.edu/review/when-private-equity-takes-over-nursing-homes-mortality-rates-jump", "One of the three universities whose economists measured deaths in nursing homes bought by buyout funds.", 0, 1),
 ("occrp", "Organized Crime and Corruption Reporting Project", "watch", "Netherlands", "Amsterdam", "https://www.occrp.org/", "A network of investigative journalists. It reported the leaked FBI bulletin on private funds and the documents on Steward.", 0, 1),
 ("lords", "House of Lords Financial Services Regulation Committee", "watch", "United Kingdom", "London", "https://www.hsfkramer.com/en_US/notes/fsrandcorpcrime/2026-posts/private-credit-growing-regulatory-concerns", "The committee of Britain's upper house that reported on private markets in January 2026.", 0, 1),
]
