# -*- coding: utf-8 -*-
"""Round 3: entries added by the size of their consequences worldwide, not by country.
Colonial and settler land law, forced and bound labour, the terms of loans and trade between rich and poor states,
privatisation, resource contracts, secrecy and tax, and the rulings that push the other way."""
from menu import I

# ============================================================ COMPANIES
I("co", 0, "S", 1889, "New Jersey holding company act", "Trenton", "United States", "New Jersey State House",
  "Let one corporation own shares in another, which had been forbidden. Standard Oil and most of the large trusts reorganised under it within a decade.",
  "The legislature wanted the fees that came with being the home of large companies, and its supporters said firms needed to be able to combine across state lines.",
  wp="Holding company", g="N")
I("co", 0, "S", 1892, "Limited Liability Companies Act (Germany, the GmbH)", "Berlin", "Germany", "Reichstag building",
  "Created the private limited company: limited liability for a small firm with no shares on a stock exchange. Most countries later copied it.",
  "The Reichstag said that small and medium firms needed limited liability without the cost and publicity of a public share company.",
  wp="GmbH", g="N")
I("co", 0, "S", 1982, "Share buyback safe harbour (SEC Rule 10b-18)", "Washington", "United States", "U.S. Securities and Exchange Commission",
  "Protects a company from a charge of manipulating its own share price when it buys back its shares within set limits of volume and timing.",
  "The commission said companies needed a clear rule on when buying their own shares was lawful.",
  wp="Share repurchase", g="Q")
I("co", 0, "R", 1984, "Cowan v Scargill (pension trustees and financial return)", "London", "United Kingdom", "Royal Courts of Justice",
  "Held that the trustees of a pension fund must put the financial interest of the members first and may not follow their own social or political views in choosing investments.",
  "The judge said a trustee manages other people's money and must not sacrifice their retirement income to the trustee's own causes.",
  wp="Cowan v Scargill", g="Q")

# ============================================================ LIABILITY
I("li", 0, "R", 1987, "M.C. Mehta v. Union of India (absolute liability)", "New Delhi", "India", "Supreme Court of India",
  "After a gas leak from a fertiliser plant in Delhi, the Supreme Court of India held that an enterprise carrying on a hazardous activity is liable for all harm it causes, with no defences, and that damages should rise with the size of the enterprise.",
  "The court said an enterprise that profits from a dangerous activity is the one able to guard against the danger and must bear its cost.",
  wp="M. C. Mehta v. Union of India", g="P")
I("li", 0, "R", 2021, "Okpabi v Royal Dutch Shell", "Port Harcourt", "Nigeria", "Port Harcourt",
  "The United Kingdom Supreme Court allowed more than 40,000 people from two communities in the Niger Delta to sue Shell's British parent company in England over oil pollution by its Nigerian subsidiary.",
  "The court said a parent company that sets group-wide policies and takes part in running a subsidiary may owe a duty of care to the people the subsidiary harms.",
  wp="Shell Nigeria", g="P")

# ============================================================ PROPERTY: LAND, MINERALS AND IDEAS
I("pr", 1, "S", 1915, "Crown Lands Ordinance 1915 (Kenya)", "Nairobi", "Kenya", "Nairobi",
  "Declared all land occupied by Africans in the colony to be Crown land and let the governor lease it to European settlers for 999 years.",
  "The colonial government said settlers needed secure title to invest in farming and make the Uganda Railway pay.",
  "A court held in 1921 that Africans had become tenants at will of the Crown on their own land. The best farmland in the highlands was reserved for Europeans. The loss of land was a main cause of the Mau Mau uprising of the 1950s, and in 2013 the British government paid compensation to 5,228 Kenyans tortured during its suppression. Disputes that began with these leases are still before Kenya's National Land Commission.",
  "D", wp="White Highlands", ppl=[("Henry Conway Belfield", "Governor of the East Africa Protectorate; enacted the ordinance")])
I("pr", 1, "S", 1967, "Basic Forestry Law and the state forest (Indonesia)", "Jakarta", "Indonesia", "Constitutional Court of Indonesia",
  "Classed about 70 per cent of Indonesia's land as state forest under the forestry ministry, which then licensed it to logging, pulp and plantation companies. The forests of customary communities were counted as state forest.",
  "The government said the forests belonged to the nation and that central management would turn them into development.",
  "In 2013 the Constitutional Court ruled that customary forests are not state forests and struck the word 'state' from the definition in the 1999 Forestry Law. Indigenous groups have mapped tens of millions of hectares of customary land. The government had formally recognised only a small fraction of it a decade later.",
  "A", wp="Deforestation in Indonesia", ppl=[("Suharto", "President of Indonesia; signed the Basic Forestry Law of 1967")])
I("pr", 1, "S", 1998, "Digital Millennium Copyright Act, section 1201", "Moline", "United States", "Moline, Illinois",
  "Makes it unlawful to get around a digital lock on a copyrighted work, including the software inside a tractor, a car, a phone or a medical device.",
  "Congress said the ban was needed to stop the copying of films and music as they moved to digital formats.",
  "Manufacturers applied it to machines. John Deere, based here, told the Copyright Office in 2015 that farmers hold only a licence to run the software in tractors they have bought. The Copyright Office has since granted exemptions for repairing vehicles, phones and medical equipment, which have to be applied for again every three years.",
  "C", wp="Anti-circumvention laws", ppl=[("Howard Coble", "Representative for North Carolina; sponsor of the Act"), ("Bill Clinton", "President; signed the Act on 28 October 1998")])
I("pr", 0, "C", 1992, "Reform of Article 27 of the Constitution (Mexico)", "Mexico City", "Mexico", "Legislative Palace of San Lázaro",
  "Ended the redistribution of land that the 1917 constitution had promised and allowed communal ejido land to be rented and sold.",
  "The government said that small communal plots without title kept farmers poor and that secure ownership would bring investment.",
  wp="Ejido", g="Q")
I("pr", 0, "R", 2007, "Saramaka People v. Suriname", "Brokopondo", "Suriname", "Brokopondo Reservoir",
  "The Inter-American Court of Human Rights held that a state must obtain the free, prior and informed consent of a tribal people before granting large logging or mining concessions on their land, and must share the benefits.",
  "The court said a people's survival depends on its land, so the right to property in the American Convention covers land held by custom.",
  wp="Saramaka", g="P")

# ============================================================ CONTRACTS, CREDIT AND MARKETS
I("ma", 1, "S", 1980, "Decree Law 3,500, the private pension system (Chile)", "Santiago", "Chile", "La Moneda Palace",
  "Replaced Chile's public pensions with compulsory individual accounts run by private fund managers, paid for by workers alone. The armed forces kept their own state pensions.",
  "The labour minister said that workers who contributed steadily would retire on about 70 per cent of their final pay.",
  "A presidential commission found in 2015 that half of the pensions paid from 2007 to 2014 replaced a third or less of the worker's final pay, and less for women. The fund managers earned high returns on their own capital throughout. More than thirty countries copied the system on the advice of the World Bank, and most of those in Eastern Europe later reversed it. Chile's Congress added an employer contribution and a public insurance fund in 2025.",
  "AB", wp="Pensions in Chile", big=1, ppl=[("José Piñera", "Minister of Labour and Social Security; designed the system and promised the 70 per cent pension"), ("Augusto Pinochet", "Head of the military government that decreed it")])
I("ma", 0, "S", 1999, "Gramm-Leach-Bliley Act (repeal of Glass-Steagall)", "Washington", "United States", "United States Capitol",
  "Removed the 1933 rule that kept ordinary banks, which hold deposits, separate from firms that trade securities and sell insurance.",
  "Congress said the separation was out of date and that American banks needed to offer every service to compete with foreign ones.",
  wp="Gramm–Leach–Bliley Act", g="Q")
I("ma", 0, "S", 2010, "Dodd-Frank Wall Street Reform and Consumer Protection Act", "Washington", "United States", "United States Capitol",
  "After the 2008 crash, brought derivatives onto regulated exchanges, required large banks to hold more capital and plan for their own failure, and created a consumer finance regulator.",
  "Congress said the crash had shown that lightly regulated finance could bring down the whole economy.",
  wp="Dodd–Frank Act", g="P")
I("ma", 0, "S", 2016, "General Data Protection Regulation (European Union)", "Brussels", "Belgium", "Berlaymont building",
  "Requires a lawful ground, such as consent, before a company processes personal data, and allows fines of up to 4 per cent of worldwide turnover.",
  "The European Union said people have a right to control information about themselves.",
  wp="General Data Protection Regulation", g="P")

# ============================================================ WORK
I("wk", 1, "S", 1958, "The hukou household registration system (China)", "Beijing", "China", "Zhongnanhai",
  "Registers every citizen as belonging to one place. A worker from a village who moves to a city stays registered in the village, and is shut out of much of the city's schooling, health insurance, housing and pensions.",
  "The 1958 regulations said registration was needed to keep order and to stop the uncontrolled movement of peasants into cities that could not feed them.",
  "China's factories and building sites have been staffed for four decades by people in this position: about 300 million rural migrant workers by the national statistics office's count. Their employers and the cities are spared the cost of their families' schooling and care. The State Council has announced reform of the system several times since 2014, and the largest cities still restrict registration.",
  "AC", wp="Hukou", big=1)
I("wk", 0, "R", 2007, "Viking and Laval (Court of Justice of the European Union)", "Vaxholm", "Sweden", "Vaxholm",
  "Two rulings that a trade union's strike or blockade against a company moving abroad or bringing in cheaper foreign workers restricts the company's freedom under European Union law, and is lawful only if it is justified and proportionate.",
  "The court said the freedom to set up and provide services across borders is a founding rule of the single market and binds unions as well as states.",
  wp="Laval un Partneri Ltd v Svenska Byggnadsarbetareförbundet", g="Q")
I("wk", 0, "T", 2013, "Accord on Fire and Building Safety in Bangladesh", "Savar", "Bangladesh", "Rana Plaza collapse",
  "A contract between clothing brands and trade unions, signed after the Rana Plaza factory building collapsed and killed 1,134 people. It bound the brands to pay for independent inspections of their suppliers' factories and could be enforced against them by arbitration.",
  "The unions said that fifteen years of the brands' own voluntary audits had not prevented the collapse, and that only a binding agreement would.",
  wp="Accord on Fire and Building Safety in Bangladesh", g="P")

# ============================================================ HARM AND THE COURTS
I("ha", 1, "D", 1959, "Settlements that end all future claims (the Minamata contract, Japan)", "Minamata", "Japan", "Minamata",
  "A contract of December 1959 under which the Chisso chemical company paid small yearly sums to people poisoned by mercury from its factory. It required them to give up any further claim even if Chisso were later proved to be the cause.",
  "Chisso and the prefectural mediators said the cause of the disease was unknown, so the payment was sympathy and not compensation.",
  "Chisso's own factory doctor had produced the disease in a cat fed the factory's waste water two months earlier, and the company kept the result secret. It went on discharging mercury until 1968. In 1973 the Kumamoto District Court held the contract void as contrary to public order and morals.",
  "AB", wp="Minamata disease")
I("ha", 0, "R", 1993, "Oposa v. Factoran (Philippines)", "Manila", "Philippines", "Supreme Court of the Philippines",
  "The Supreme Court allowed a group of children to sue to cancel the country's timber licences, on behalf of their own generation and those not yet born.",
  "The court said the constitutional right to a balanced and healthful ecology belongs to future generations as well as the present one.",
  wp="Oposa v. Factoran", g="P")
I("ha", 0, "R", 2001, "SERAC v. Nigeria (the Ogoni case)", "Ogoniland", "Nigeria", "Bori City",
  "The African Commission on Human and Peoples' Rights held that Nigeria's military government had violated the Ogoni people's rights to health, a clean environment, housing and food through its part in oil production with Shell.",
  "The commission said a government must protect its people from damage done by private companies as well as by itself.",
  wp="Ogoni people", g="P")

# ============================================================ LAND, WATER AND AIR
I("en", 1, "S", 1976, "Toxic Substances Control Act, the exemption of existing chemicals", "New Orleans", "United States", "John Minor Wisdom United States Court of Appeals Building",
  "Treated the roughly 62,000 chemicals already on sale in 1976 as safe until the Environmental Protection Agency proved otherwise, and required the agency to choose the least burdensome way of controlling any it restricted.",
  "Congress said testing every existing chemical was impractical and that regulation should not burden industry more than necessary.",
  "In forty years the agency required testing of about 200 of those chemicals and restricted five. Its 1989 ban on asbestos was struck down by the appeals court here in 1991 for failing the least-burdensome test. Congress rewrote the Act in 2016, with the support of the chemical industry, saying it had not worked.",
  "A", wp="Toxic Substances Control Act of 1976", ppl=[("Gerald Ford", "President; signed the Act on 11 October 1976")])
I("en", 1, "S", 2009, "Renewable Energy Directive, the biofuel target (European Union)", "Brussels", "Belgium", "Espace Léopold",
  "Required every member state to supply 10 per cent of its transport energy from renewable sources by 2020, which in practice meant fuel made from food crops.",
  "The European Union said biofuels would cut greenhouse gases from transport.",
  "The target raised demand for palm, soy and rapeseed oil. Studies commissioned by the European Commission found that when the forest and peatland cleared to grow the extra crops were counted, biodiesel from palm and soy oil caused more emissions than the diesel it replaced. The Union capped crop-based fuels in 2015 and in 2018 legislated to phase out palm oil fuel by 2030.",
  "AB", wp="Biofuel in the European Union")
I("en", 1, "S", 1962, "Common Agricultural Policy, payments by the hectare (European Union)", "Brussels", "Belgium", "Berlaymont building",
  "Spends about a third of the European Union's budget on farming, most of it paid according to the area farmed, so that the largest landholders receive the most.",
  "The Union says the payments support farm incomes, keep food supplies secure and, since 2014, protect the climate and nature.",
  "About 80 per cent of the direct payments go to about 20 per cent of the recipients. The European Court of Auditors reported in 2021 that the 100 billion euros attributed to climate action in 2014 to 2020 had little effect on farm emissions, which had not fallen since 2010. Its 2020 report found the policy had not halted the decline of wildlife on farmland.",
  "B", wp="Common Agricultural Policy", big=1)
I("en", 1, "S", 2012, "Export of pesticides banned at home (European Union Regulation 649/2012)", "Brussels", "Belgium", "Berlaymont building",
  "Allows companies to manufacture in the European Union, and export, pesticides that the Union has banned on its own fields for the harm they do to health or the environment, provided the importing country is notified.",
  "The Union says the importing country is told and decides for itself, which respects its sovereignty.",
  "Export notifications obtained by the Swiss group Public Eye and by Unearthed showed more than 81,000 tonnes of such pesticides planned for export in 2018, most to poorer countries with weaker controls. The European Commission promised in its Chemicals Strategy of 2020 to end the practice. It dropped the promise in June 2026. France and Belgium have passed national bans.",
  "A", wp="Regulation of pesticides in the European Union")
I("en", 1, "T", 1998, "Rotterdam Convention, the consensus rule", "Rotterdam", "Netherlands", "Rotterdam",
  "A treaty under which a hazardous chemical is put on a list that requires the importing country's consent before trade. Adding a chemical needs the agreement of every member state.",
  "The drafters said a treaty about consent to trade should itself rest on the consent of all its parties.",
  "The convention's own scientific committee recommended listing chrysotile asbestos in 2006. A handful of exporting and using states, at different times including Canada, Russia, Kazakhstan and India, have blocked it at meeting after meeting. The World Health Organization attributes more than 200,000 deaths a year to asbestos. Listing would not ban the trade. It would only require that buyers be told.",
  "D", wp="Rotterdam Convention")
I("en", 0, "T", 2001, "Stockholm Convention on Persistent Organic Pollutants", "Stockholm", "Sweden", "Stockholm",
  "Bans or restricts the production and use of listed chemicals that do not break down, build up in living tissue and travel across the globe, starting with twelve including DDT and PCBs.",
  "Governments said no country acting alone could protect its people from chemicals carried by wind and water from elsewhere.",
  wp="Stockholm Convention on Persistent Organic Pollutants", g="P")
I("en", 0, "R", 2024, "Verein KlimaSeniorinnen v. Switzerland", "Strasbourg", "France", "European Court of Human Rights",
  "The European Court of Human Rights held that Switzerland had violated the right to private and family life of a group of older women by failing to do enough to cut greenhouse gas emissions.",
  "The court said the human rights convention obliges a state to protect people from the serious effects of climate change on their lives and health.",
  wp="Verein KlimaSeniorinnen Schweiz v. Switzerland", g="P")
I("en", 0, "R", 2025, "Advisory opinion on the obligations of states in respect of climate change (International Court of Justice)", "The Hague", "Netherlands", "Peace Palace",
  "The court advised, unanimously, that states are bound by international law to protect the climate system, that this includes regulating private companies, and that a breach can oblige a state to make reparation.",
  "The court said the duty arises from the climate treaties and also from customary law and human rights law, which bind every state.",
  url="https://www.icj-cij.org/case/187", g="P")

# ============================================================ CRIME AND PUNISHMENT
I("cr", 1, "R", 1971, "The identification doctrine (Tesco Supermarkets v Nattrass)", "London", "United Kingdom", "Palace of Westminster",
  "Held that a company in England commits a crime requiring intent only if a person who is its directing mind and will, in practice a director or top executive, had that intent.",
  "The House of Lords said a company can think only through the people who control it, and should not be guilty for the state of mind of a junior employee.",
  "The larger the company, the further its board is from any decision, and the harder it is to convict. Prosecutions of large companies failed on this point, including the case against Barclays over its 2008 fundraising. The Law Commission reported in 2022 that the rule was not fit for large organisations, and Parliament widened it to senior managers in 2023.",
  "A", wp="Corporate liability", ppl=[("Lord Reid", "Law lord; gave the leading speech")])
I("cr", 1, "R", 2008, "R (Corner House Research) v Director of the Serious Fraud Office", "London", "United Kingdom", "Palace of Westminster",
  "Upheld the decision of December 2006 to stop the inquiry into alleged bribes paid by BAE Systems to Saudi officials for the Al-Yamamah arms contracts, after Saudi Arabia threatened to end cooperation on counter-terrorism.",
  "The Director said, and the House of Lords accepted, that the threat put British lives at risk and that it was lawful to weigh that.",
  "The United Kingdom is a party to the OECD Anti-Bribery Convention, which says a decision to prosecute foreign bribery shall not be influenced by national economic interest or by relations with another state. The OECD's working group said the decision raised serious concerns about compliance. A new contract for 72 Typhoon aircraft was signed with Saudi Arabia the following year.",
  "A", wp="R (Corner House Research) v Director of the Serious Fraud Office", ppl=[("Tony Blair", "Prime Minister; advised that the inquiry be stopped and took responsibility for the decision"), ("Robert Wardle", "Director of the Serious Fraud Office; made the decision"), ("Lord Bingham of Cornhill", "Senior law lord; gave the leading opinion upholding it")])
I("cr", 0, "S", 1968, "Administrative fines for companies (Germany, Regulatory Offences Act, section 30)", "Bonn", "Germany", "Bundeshaus (Bonn)",
  "Under German law a company cannot commit a crime. It can be fined under administrative law when one of its managers commits an offence, and the profit can be taken away.",
  "German legal doctrine holds that guilt is personal and that only a human being can be blamed and punished.",
  wp="Corporate liability", g="Q")
I("cr", 0, "R", 2014, "SEC v. Citigroup Global Markets (settlements without admission)", "New York", "United States", "Thurgood Marshall United States Courthouse",
  "The appeals court held that a judge may not refuse to approve a settlement between the securities regulator and a company on the ground that the company neither admits nor denies what it is accused of.",
  "The court said the regulator, not the judge, decides whether a settlement serves the public, and that requiring admissions would end most settlements.",
  wp="Jed S. Rakoff", g="Q")

# ============================================================ THE STATE'S OWN POWERS
I("st", 1, "S", 1989, "Water Act 1989 (privatisation of water in England and Wales)", "London", "United Kingdom", "Palace of Westminster",
  "Sold the ten public water and sewerage authorities of England and Wales, each a monopoly in its region, to shareholders. The government wrote off their debts first.",
  "Ministers said private owners would raise the money for investment that the Treasury would not provide, and run the service more efficiently.",
  "The companies were sold with no debt and by 2023 owed more than 60 billion pounds, while paying out tens of billions in dividends. Raw sewage was discharged into rivers and the sea for millions of hours a year. An independent commission appointed by the government reported in 2025 that the regulatory system had failed and should be replaced, and the government accepted that. Scotland and Northern Ireland kept water public.",
  "B", wp="Water privatisation in England and Wales", ppl=[("Margaret Thatcher", "Prime Minister; her government carried out the sale"), ("Nicholas Ridley", "Secretary of State for the Environment; introduced the bill")])

# ============================================================ TAX AND PUBLIC MONEY
I("tx", 1, "T", 1928, "The permanent establishment rule", "Geneva", "Switzerland", "Palais Wilson",
  "The rule in tax treaties that a country may tax a foreign company's business profits only if the company has a fixed place of business there, such as an office or factory.",
  "The League of Nations' experts said it would stop two countries taxing the same profit and was easy to apply, since trading in a country meant being physically in it.",
  "A company can now sell to millions of customers in a country through a website and have no fixed place there. More than 130 countries agreed in an OECD statement in 2021 that the rule no longer fits, and negotiated a treaty to give market countries a share of the largest companies' profits. That treaty was not in force by the build date of this map.",
  "AC", wp="Permanent establishment")
I("tx", 1, "S", 1927, "Law 32 of 1927 on corporations (Panama)", "Panama City", "Panama", "Panama City",
  "Lets anyone form a Panamanian company through a local agent, with no tax on income earned abroad and no public record of who owns it. Until 2015 the shares could be made out to whoever physically held the paper.",
  "Panama modelled the law on Delaware's to bring registration fees and legal work to a small economy.",
  "Leaked files of one Panama City law firm, published in 2016, covered more than 214,000 offshore companies, and showed heads of government, sanctioned businesses and tax evaders among the owners. Panama had already ended free use of bearer shares in 2015 under pressure from other governments, and joined the international exchange of bank account information afterwards.",
  "AD", wp="Panama Papers")
I("tx", 1, "S", 1977, "Companies formed without naming their owners (United States)", "Wilmington", "United States", "Corporation Trust Center",
  "The states' company laws, which let a corporation or a limited liability company be formed in a day without telling the state who owns it. Wyoming invented the limited liability company in 1977 and every state followed.",
  "States said that keeping formation quick, cheap and private attracts business and fee income.",
  "The World Bank's 2011 study of large corruption cases found that American companies were the most used vehicle for hiding the proceeds. Congress accepted this in 2021 and required companies to report their owners to the Treasury. In March 2025 the Treasury exempted all American-owned companies from the requirement.",
  "D", wp="Corporate Transparency Act")
I("tx", 1, "S", 1983, "Dynasty trusts (South Dakota)", "Sioux Falls", "United States", "Sioux Falls, South Dakota",
  "South Dakota repealed the rule against perpetuities, which for three centuries had stopped a trust from lasting more than about a hundred years. A family fortune placed in trust there can now pass down untaxed for ever, with its existence kept secret by court seal.",
  "The governor said the state, which has no income tax, could win a new industry of trust companies.",
  "Assets held in South Dakota trusts passed 500 billion dollars by 2022. The rule that was repealed existed so that the dead could not control property for ever and so that wealth would return to taxation each generation. Leaked files published in 2021 showed foreign politicians and business people accused of wrongdoing at home among the trusts' owners.",
  "D", wp="Dynasty trust", ppl=[("Bill Janklow", "Governor of South Dakota; proposed the repeal")])
I("tx", 1, "T", 1944, "Chicago Convention, Article 24 (untaxed aviation fuel)", "Chicago", "United States", "Hilton Chicago",
  "Exempts the fuel on board an aircraft arriving from another country from tax. The air service agreements between countries extend this to fuel taken on for international flights, so that jet fuel for those flights is almost nowhere taxed.",
  "The 52 governments at the conference wanted to help a young industry grow and to stop countries taxing the same fuel twice.",
  "The industry now carries more than four billion passengers a year. Fuel for cars, lorries and trains is taxed in nearly every country. The European Commission proposed taxing jet fuel within the Union in 2021, which admits the exemption has no present reason, and the member states had not agreed by the build date of this map.",
  "C", wp="Convention on International Civil Aviation")

# ============================================================ ACROSS BORDERS
I("xb", 1, "T", 1979, "Loan conditions of the International Monetary Fund and World Bank (structural adjustment)", "Washington", "United States", "International Monetary Fund",
  "The terms attached to rescue loans from 1980 onward: cut public spending, sell state companies, remove subsidies and price controls, and open the economy to foreign goods and capital. More than a hundred countries have borrowed on such terms.",
  "The two institutions said the conditions restored a government's ability to pay its debts and would bring growth.",
  "Per-person income in sub-Saharan Africa and Latin America stagnated or fell through the 1980s and 1990s under these programmes. The Fund's own evaluation office found that programmes had routinely forecast more growth than came. In 2016 three of the Fund's economists wrote in its own magazine that opening to capital flows and cutting budgets had raised inequality and that the benefits had been oversold.",
  "AB", wp="Structural adjustment", big=1)
I("xb", 1, "T", 1994, "WTO Agreement on Agriculture, the subsidy boxes", "Geneva", "Switzerland", "Centre William Rappard",
  "Limits farm subsidies that distort trade, but sorts subsidies into categories and exempts those paid in forms that rich countries mostly use, while limiting poorer members to the low levels they could afford in 1986 to 1988.",
  "Its negotiators said the exempt payments do not affect production or trade and so harm no one.",
  "In a case brought by Brazil, the World Trade Organization's own judges ruled in 2005 that American cotton payments placed in the exempt category did affect production and depressed the world price. The United States kept the programmes and paid Brazil's cotton growers to suspend the case. The cotton farmers of Benin, Burkina Faso, Chad and Mali, who raised the same complaint in 2003, received nothing.",
  "B", wp="Agreement on Agriculture")
I("xb", 1, "S", 1988, "Special 301 (United States Trade Act)", "Pretoria", "South Africa", "Union Buildings",
  "Requires the United States Trade Representative to name each year the countries whose patent and copyright laws fall short of American expectations, and allows trade penalties against them.",
  "Congress said American inventions and films were being copied abroad and that trade pressure would stop it.",
  "The list has been used against measures that trade rules allow. South Africa was placed on it in 1998 over a law, signed here, that allowed cheaper imports of patented medicines at the height of its AIDS epidemic, while 39 drug companies sued to block the law. An executive order of 2000 said the United States would stop such pressure on African countries, and the companies dropped the suit in 2001. India is still listed each year for the patent standard its Supreme Court upheld in 2013.",
  "A", wp="Special 301 Report")
I("xb", 0, "T", 1945, "The CFA franc monetary agreements", "Dakar", "Senegal", "Dakar",
  "Fourteen African countries share two currencies pegged first to the French franc and now to the euro, guaranteed by the French Treasury. Until a reform agreed in 2019 for West Africa, half their foreign reserves had to be kept in Paris.",
  "France and the member governments say the peg gives low inflation and a stable currency that investors trust.",
  wp="CFA franc", g="Q")
I("xb", 0, "T", 1981, "International Code of Marketing of Breast-milk Substitutes", "Geneva", "Switzerland", "World Health Organization",
  "A code adopted by the World Health Assembly that bars advertising infant formula to the public, giving free samples to mothers and paying health workers to promote it.",
  "The assembly said that the marketing of formula in poor countries without clean water was causing infant deaths.",
  wp="International Code of Marketing of Breast-milk Substitutes", g="P")
