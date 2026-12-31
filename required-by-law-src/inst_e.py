# -*- coding: utf-8 -*-
"""Round 3: entries added by the size of their consequences worldwide, not by country.
Colonial and settler land law, forced and bound labour, the terms of loans and trade between rich and poor states,
privatisation, resource contracts, secrecy and tax, and the rulings that push the other way."""
from menu import I

# ============================================================ COMPANIES
I("co", 0, "S", 1602, "Charter of the Dutch East India Company", "Amsterdam", "Netherlands", "Oost-Indisch Huis",
  "Created the first company with permanent share capital that the public could buy into, and gave it the powers of a state east of the Cape of Good Hope: to make treaties, wage war and govern territory.",
  "The States General said that merging the rival Dutch trading ventures would end their price war and give the republic strength against Spain and Portugal.",
  wp="Dutch East India Company", g="N")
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
I("pr", 1, "S", 1850, "Land Law of 1850 (Brazil)", "Rio de Janeiro", "Brazil", "Paço Imperial",
  "Ended the acquiring of public land by occupying and farming it. From then on, land could be had from the state only by purchase.",
  "The imperial government said it would put order into land titles and that the proceeds would pay for bringing free immigrant workers.",
  "It was passed two weeks after the law that ended the Atlantic slave trade to Brazil. Freed people and poor immigrants had no money to buy land, so they stayed as labourers on the estates. Large holders regularised what they already occupied. Brazil remains among the countries with the most unequal land ownership, and its 1988 constitution orders the redistribution of land that the 1850 law closed off.",
  "D", url="https://pt.wikipedia.org/wiki/Lei_de_Terras", ppl=[("Pedro II of Brazil", "Emperor of Brazil; sanctioned the law on 18 September 1850")])
I("pr", 1, "S", 1865, "Native Lands Act 1865 (New Zealand)", "Wellington", "New Zealand", "Parliament House, Wellington",
  "Set up the Native Land Court to convert Māori land held by a tribe in common into titles held by named individuals, which could then be sold.",
  "Parliament said individual title would give Māori the same rights as settlers and bring their land into productive use.",
  "At first the court put no more than ten names on a title, and those ten could sell land that belonged to hundreds. Māori paid survey and court costs, often in land. By 1900 Māori held roughly a tenth of the country. Since the 1990s the Crown has signed settlements with tribes that say the court's system broke the Treaty of Waitangi, and has apologised for it in Acts of Parliament.",
  "A", wp="Native Lands Act 1865", ppl=[("Francis Dart Fenton", "First Chief Judge of the Native Land Court and a drafter of the Act")])
I("pr", 1, "S", 1887, "General Allotment Act (the Dawes Act)", "Washington", "United States", "United States Capitol",
  "Broke up tribal reservations into plots for individual tribal members and declared the rest surplus, to be sold to settlers.",
  "Its sponsors said private ownership would turn Native Americans into self-supporting farmers and citizens.",
  "Tribal land fell from about 138 million acres in 1887 to about 48 million by 1934, much of the remainder desert. Congress ended allotment in the Indian Reorganization Act of 1934, after a report it had commissioned found the policy had produced poverty and not farmers.",
  "AB", wp="Dawes Act", ppl=[("Henry L. Dawes", "Senator for Massachusetts, chairman of the Committee on Indian Affairs; sponsor of the Act"), ("Grover Cleveland", "President; signed the Act on 8 February 1887")])
I("pr", 1, "S", 1913, "Natives Land Act 1913 (South Africa)", "Cape Town", "South Africa", "Houses of Parliament, Cape Town",
  "Barred black South Africans, about two thirds of the population, from buying or renting land outside reserves that made up about 7 per cent of the country, later raised to 13 per cent.",
  "The government said that separating land ownership by race would reduce conflict between the races.",
  "Families who had farmed as tenants or sharecroppers were turned off the land and became a labour supply for the mines and white-owned farms. Parliament repealed the Act in 1991, and the 1994 Restitution of Land Rights Act takes 19 June 1913, the day it came into force, as the date from which dispossession can be claimed back.",
  "A", wp="Natives Land Act, 1913", big=1, ppl=[("Jacobus Wilhelmus Sauer", "Minister of Native Affairs; introduced the bill"), ("Louis Botha", "Prime Minister of the Union of South Africa when the Act was passed")])
I("pr", 1, "S", 1915, "Crown Lands Ordinance 1915 (Kenya)", "Nairobi", "Kenya", "Nairobi",
  "Declared all land occupied by Africans in the colony to be Crown land and let the governor lease it to European settlers for 999 years.",
  "The colonial government said settlers needed secure title to invest in farming and make the Uganda Railway pay.",
  "A court held in 1921 that Africans had become tenants at will of the Crown on their own land. The best farmland in the highlands was reserved for Europeans. The loss of land was a main cause of the Mau Mau uprising of the 1950s, and in 2013 the British government paid compensation to 5,228 Kenyans tortured during its suppression. Disputes that began with these leases are still before Kenya's National Land Commission.",
  "D", wp="White Highlands", ppl=[("Henry Conway Belfield", "Governor of the East Africa Protectorate; enacted the ordinance")])
I("pr", 1, "S", 1926, "The Firestone concession (Liberia)", "Harbel", "Liberia", "Harbel",
  "Leased up to one million acres of Liberia to the Firestone rubber company for 99 years at six cents an acre a year, with a loan from a Firestone subsidiary that put American advisers in charge of the government's revenue.",
  "The Liberian government said the plantation and the loan would bring investment and clear its foreign debts.",
  "The lease covered about a tenth of the country's farmable land. A League of Nations commission reported in 1930 that officials had forced men to work, including on labour recruited for the plantation, and the president and vice-president resigned. The loan repayments took a large share of government revenue through the 1930s. The lease, revised several times, is still in force.",
  "D", wp="Firestone Natural Rubber Company", ppl=[("Harvey S. Firestone", "Founder of the Firestone Tire and Rubber Company; negotiated the concession and the loan"), ("Charles D. B. King", "President of Liberia; signed the agreements and resigned in 1930 after the League of Nations report")])
I("pr", 1, "S", 1967, "Basic Forestry Law and the state forest (Indonesia)", "Jakarta", "Indonesia", "Constitutional Court of Indonesia",
  "Classed about 70 per cent of Indonesia's land as state forest under the forestry ministry, which then licensed it to logging, pulp and plantation companies. The forests of customary communities were counted as state forest.",
  "The government said the forests belonged to the nation and that central management would turn them into development.",
  "In 2013 the Constitutional Court ruled that customary forests are not state forests and struck the word 'state' from the definition in the 1999 Forestry Law. Indigenous groups have mapped tens of millions of hectares of customary land. The government had formally recognised only a small fraction of it a decade later.",
  "A", wp="Deforestation in Indonesia", ppl=[("Suharto", "President of Indonesia; signed the Basic Forestry Law of 1967")])
I("pr", 1, "S", 1996, "Special Agricultural and Business Leases (Papua New Guinea)", "Port Moresby", "Papua New Guinea", "Port Moresby",
  "Let the state lease customary land from its owners and lease it on to a company for up to 99 years, suspending customary rights for that time.",
  "The government said the leases would let landowners turn their land into farming businesses with outside partners.",
  "More than five million hectares, about 12 per cent of the country, were leased in under a decade, mostly to logging companies. A Commission of Inquiry reported in 2013 that of the 42 leases it had examined, only four had the owners' real consent. The prime minister promised to cancel the unlawful leases. Many were still in place years later.",
  "B", wp="Deforestation in Papua New Guinea", ppl=[("Peter O'Neill", "Prime Minister; tabled the Commission of Inquiry's report in 2013 and promised to cancel the leases")])
I("pr", 1, "S", 1998, "Land Administration Law, the compensation cap (China)", "Beijing", "China", "Great Hall of the People",
  "Allowed farmland owned by a village collective to be built on only after the state had taken it, and capped compensation at 30 times the land's average yearly farm output. Local governments then sold the building rights at market price.",
  "The National People's Congress said state control of conversion would protect farmland and keep urban growth orderly.",
  "The gap between the capped price paid to villagers and the market price paid by developers became a main source of income for local governments. Surveys by Chinese and foreign researchers estimated that tens of millions of farmers lost land this way. The 2019 revision of the law removed the cap and let collectives lease some land for building directly.",
  "A", wp="Land use in China", big=1)
I("pr", 1, "S", 2012, "Vacant, Fallow and Virgin Lands Management Law (Myanmar)", "Naypyidaw", "Myanmar", "Naypyidaw",
  "Lets the government class land with no registered title as vacant and grant it to investors. A 2018 amendment gave people already on such land six months to apply for a permit or face up to two years in prison for trespass.",
  "The government said idle land should be put to productive use to attract investment in agriculture.",
  "About a third of the country's land falls into the vacant category, most of it in the ethnic minority states, where villages farm by custom without papers and where many people had fled fighting when the deadline ran. The law counts the gain to the investor and not the villagers who were already there.",
  "D", wp="Land grabbing")
I("pr", 1, "S", 1996, "Free entry mineral claims (British Columbia)", "Banks Island", "Canada", "Banks Island (British Columbia)",
  "Lets anyone with a free miner certificate register a mineral claim over Crown land through an online map, for a small fee, without telling the First Nation whose territory it is.",
  "The province says free entry, a rule from the gold rush of the 1850s, gives prospectors the certainty they need to explore.",
  "In 2023 the Supreme Court of British Columbia ruled, in a case brought by the Gitxaała Nation, that granting claims this way breaches the Crown's constitutional duty to consult, and gave the province 18 months to change the system.",
  "A", wp="Gitxaala Nation")
I("pr", 1, "R", 1904, "The rule of capture for groundwater (Houston & Texas Central Railway v. East)", "Denison", "United States", "Denison, Texas",
  "Lets a landowner in Texas pump as much groundwater as the pump can lift, even if the neighbours' wells run dry, with no liability to them.",
  "The court said the movement of water underground was so secret and hidden that no court could make rules about it.",
  "Hydrologists have been able to map aquifers and measure the effect of one well on another for most of a century. The Texas Supreme Court kept the rule in 1999 in a case over a bottled-water plant, while saying it was open to the legislature to change it. The Ogallala aquifer under the Texas Panhandle has lost a large share of its water to pumping.",
  "B", wp="Rule of capture")
I("pr", 1, "S", 1998, "Digital Millennium Copyright Act, section 1201", "Moline", "United States", "Moline, Illinois",
  "Makes it unlawful to get around a digital lock on a copyrighted work, including the software inside a tractor, a car, a phone or a medical device.",
  "Congress said the ban was needed to stop the copying of films and music as they moved to digital formats.",
  "Manufacturers applied it to machines. John Deere, based here, told the Copyright Office in 2015 that farmers hold only a licence to run the software in tractors they have bought. The Copyright Office has since granted exemptions for repairing vehicles, phones and medical equipment, which have to be applied for again every three years.",
  "C", wp="Anti-circumvention laws", ppl=[("Howard Coble", "Representative for North Carolina; sponsor of the Act"), ("Bill Clinton", "President; signed the Act on 28 October 1998")])
I("pr", 1, "S", 1993, "Coal block allocation by committee (India)", "New Delhi", "India", "Supreme Court of India",
  "From 1993 to 2010 a committee of officials gave coal mining rights to private and state companies without an auction, for no payment beyond the ordinary royalty.",
  "The government said steel, cement and power companies needed their own coal quickly, and that an auction would raise the price of electricity.",
  "In 2014 the Supreme Court held that the allocations were arbitrary and unlawful and cancelled 214 of the 218 blocks. The national auditor had estimated the gain handed to the companies at 1.86 trillion rupees. A former coal secretary and several company heads were later convicted.",
  "A", wp="Indian coal allocation scam", ppl=[("R. M. Lodha", "Chief Justice of India; wrote the judgment that cancelled the allocations")])
I("pr", 0, "S", 1801, "The Inclosure Acts (England)", "London", "United Kingdom", "Palace of Westminster",
  "By about 4,000 Acts of Parliament, turned open fields and common land that villagers had shared into fenced private farms. The 1801 Act standardised the procedure.",
  "Landowners and agricultural writers said enclosed farms grew more food than open fields.",
  wp="Inclosure (Consolidation) Act 1801", g="Q")
I("pr", 0, "C", 1992, "Reform of Article 27 of the Constitution (Mexico)", "Mexico City", "Mexico", "Legislative Palace of San Lázaro",
  "Ended the redistribution of land that the 1917 constitution had promised and allowed communal ejido land to be rented and sold.",
  "The government said that small communal plots without title kept farmers poor and that secure ownership would bring investment.",
  wp="Ejido", g="Q")
I("pr", 0, "R", 2007, "Saramaka People v. Suriname", "Brokopondo", "Suriname", "Brokopondo Reservoir",
  "The Inter-American Court of Human Rights held that a state must obtain the free, prior and informed consent of a tribal people before granting large logging or mining concessions on their land, and must share the benefits.",
  "The court said a people's survival depends on its land, so the right to property in the American Convention covers land held by custom.",
  wp="Saramaka", g="P")
I("pr", 0, "R", 2018, "Baleni v Minister of Mineral Resources (South Africa)", "Xolobeni", "South Africa", "Xolobeni",
  "The High Court held that the government may not grant a right to mine titanium on the Xolobeni community's land without the community's full and informed consent.",
  "The court said a statute passed to protect people who hold land by custom requires their consent, not just consultation, before they are deprived of it.",
  wp="Xolobeni mine", g="P")

# ============================================================ CONTRACTS, CREDIT AND MARKETS
I("ma", 1, "S", 1980, "Decree Law 3,500, the private pension system (Chile)", "Santiago", "Chile", "La Moneda Palace",
  "Replaced Chile's public pensions with compulsory individual accounts run by private fund managers, paid for by workers alone. The armed forces kept their own state pensions.",
  "The labour minister said that workers who contributed steadily would retire on about 70 per cent of their final pay.",
  "A presidential commission found in 2015 that half of the pensions paid from 2007 to 2014 replaced a third or less of the worker's final pay, and less for women. The fund managers earned high returns on their own capital throughout. More than thirty countries copied the system on the advice of the World Bank, and most of those in Eastern Europe later reversed it. Chile's Congress added an employer contribution and a public insurance fund in 2025.",
  "AB", wp="Pensions in Chile", big=1, ppl=[("José Piñera", "Minister of Labour and Social Security; designed the system and promised the 70 per cent pension"), ("Augusto Pinochet", "Head of the military government that decreed it")])
I("ma", 1, "S", 2003, "Medicare Part D, the ban on negotiating drug prices", "Washington", "United States", "United States Capitol",
  "Created the drug benefit of the United States public health insurer for older people, and forbade the government to negotiate the prices it pays.",
  "Congress said that private insurance plans competing with each other would bargain prices down better than the government could.",
  "Medicare went on paying far more than the veterans' health service, which does negotiate, and more than other rich countries. The chairman of the committee that wrote the bill left Congress within months to run the drug industry's lobby. In 2022 Congress repealed the ban for a list of high-cost drugs, and the first negotiated prices took effect in 2026.",
  "A", wp="Medicare Part D", ppl=[("Billy Tauzin", "Representative for Louisiana, chairman of the Energy and Commerce Committee; steered the bill and became head of the drug industry's lobby, PhRMA, in 2005"), ("George W. Bush", "President; signed the Act on 8 December 2003")])
I("ma", 1, "S", 2008, "The Irish bank guarantee", "Dublin", "Ireland", "Government Buildings",
  "Overnight on 29 September 2008 the Irish government guaranteed about 440 billion euros of the debts of six Irish banks, more than twice the country's yearly output.",
  "The government said the banks were sound and were short only of cash because of the panic abroad, so the guarantee would never be called on.",
  "The banks were insolvent. Rescuing them cost the state about 64 billion euros, and in 2010 Ireland had to take a loan from the European Union and the International Monetary Fund with spending cuts attached. A commission of inquiry reported in 2011 that the government had decided without the information it needed. The banks' senior bondholders were repaid in full.",
  "B", wp="Credit Institutions (Financial Support) Act 2008", ppl=[("Brian Cowen", "Taoiseach; decided on the guarantee"), ("Brian Lenihan Jnr", "Minister for Finance; announced it and brought the Act through the Dáil")])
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
I("wk", 1, "S", 1685, "Code Noir (France)", "Versailles", "France", "Palace of Versailles",
  "The French royal decree that governed slavery in the colonies. It declared enslaved people to be movable property that could be bought, sold, mortgaged and inherited.",
  "The crown said the code would keep order in the colonies and see that the enslaved were baptised and fed.",
  "It stayed in force, with a break during the Revolution, until 1848. When France abolished slavery it compensated the owners and not the enslaved. In 2001 the French Parliament declared the slave trade and slavery a crime against humanity.",
  "A", wp="Code noir", ppl=[("Louis XIV", "King of France; issued the decree in March 1685"), ("Jean-Baptiste Colbert", "Minister of the navy and colonies; began the drafting, completed after his death by his son")])
I("wk", 1, "S", 1958, "The hukou household registration system (China)", "Beijing", "China", "Zhongnanhai",
  "Registers every citizen as belonging to one place. A worker from a village who moves to a city stays registered in the village, and is shut out of much of the city's schooling, health insurance, housing and pensions.",
  "The 1958 regulations said registration was needed to keep order and to stop the uncontrolled movement of peasants into cities that could not feed them.",
  "China's factories and building sites have been staffed for four decades by people in this position: about 300 million rural migrant workers by the national statistics office's count. Their employers and the cities are spared the cost of their families' schooling and care. The State Council has announced reform of the system several times since 2014, and the largest cities still restrict registration.",
  "AC", wp="Hukou", big=1)
I("wk", 1, "S", 2017, "Labour transfer programmes in Xinjiang (China)", "Ürümqi", "China", "Ürümqi",
  "Government programmes that move Uyghurs and other Muslim minorities from villages into factory and farm work, inside Xinjiang and in other provinces, with quotas set for local officials.",
  "The Chinese government says the programmes are voluntary and relieve poverty by giving rural people skills and jobs.",
  "The committee of experts of the International Labour Organization, reviewing China's obligations under a convention it has ratified, said in 2022 that the programmes carried many signs of coercive measures. Official documents describe quotas, political training and guarded transport. The region grows about a fifth of the world's cotton. China denies any coercion.",
  "A", wp="Xinjiang cotton industry")
I("wk", 0, "R", 2007, "Viking and Laval (Court of Justice of the European Union)", "Vaxholm", "Sweden", "Vaxholm",
  "Two rulings that a trade union's strike or blockade against a company moving abroad or bringing in cheaper foreign workers restricts the company's freedom under European Union law, and is lawful only if it is justified and proportionate.",
  "The court said the freedom to set up and provide services across borders is a founding rule of the single market and binds unions as well as states.",
  wp="Laval un Partneri Ltd v Svenska Byggnadsarbetareförbundet", g="Q")
I("wk", 0, "T", 2013, "Accord on Fire and Building Safety in Bangladesh", "Savar", "Bangladesh", "Rana Plaza collapse",
  "A contract between clothing brands and trade unions, signed after the Rana Plaza factory building collapsed and killed 1,134 people. It bound the brands to pay for independent inspections of their suppliers' factories and could be enforced against them by arbitration.",
  "The unions said that fifteen years of the brands' own voluntary audits had not prevented the collapse, and that only a binding agreement would.",
  wp="Accord on Fire and Building Safety in Bangladesh", g="P")

# ============================================================ HARM AND THE COURTS
I("ha", 1, "D", 1959, "The Minamata sympathy money contract (Japan)", "Minamata", "Japan", "Minamata",
  "A contract of December 1959 under which the Chisso chemical company paid small yearly sums to people poisoned by mercury from its factory. It required them to give up any further claim even if Chisso were later proved to be the cause.",
  "Chisso and the prefectural mediators said the cause of the disease was unknown, so the payment was sympathy and not compensation.",
  "Chisso's own factory doctor had produced the disease in a cat fed the factory's waste water two months earlier, and the company kept the result secret. It went on discharging mercury until 1968. In 1973 the Kumamoto District Court held the contract void as contrary to public order and morals.",
  "AB", wp="Minamata disease")
I("ha", 1, "S", 2003, "Caps on medical malpractice damages (Texas House Bill 4)", "Austin", "United States", "Texas State Capitol",
  "Limits what a patient injured by a doctor's negligence can recover for pain, disfigurement and loss of the enjoyment of life to 250,000 dollars, whatever a jury finds.",
  "The governor and the bill's sponsors said lawsuits were driving doctors out of Texas, and that a cap would bring them back and lower the cost of care.",
  "Studies of the state's own licensing data by law and medical school researchers found no rise in the number of doctors per person beyond the earlier trend, and no fall in health spending. Claims by the elderly, children and people who did not work fell most, because they have little lost income to claim for.",
  "B", wp="Medical malpractice in the United States", ppl=[("Rick Perry", "Governor of Texas; signed the bill and campaigned for the constitutional amendment that secured it"), ("Joe Nixon", "State representative; sponsor of the bill")])
I("ha", 0, "R", 1993, "Oposa v. Factoran (Philippines)", "Manila", "Philippines", "Supreme Court of the Philippines",
  "The Supreme Court allowed a group of children to sue to cancel the country's timber licences, on behalf of their own generation and those not yet born.",
  "The court said the constitutional right to a balanced and healthful ecology belongs to future generations as well as the present one.",
  wp="Oposa v. Factoran", g="P")
I("ha", 0, "R", 2001, "SERAC v. Nigeria (the Ogoni case)", "Ogoniland", "Nigeria", "Bori City",
  "The African Commission on Human and Peoples' Rights held that Nigeria's military government had violated the Ogoni people's rights to health, a clean environment, housing and food through its part in oil production with Shell.",
  "The commission said a government must protect its people from damage done by private companies as well as by itself.",
  wp="Ogoni people", g="P")

# ============================================================ LAND, WATER AND AIR
I("en", 1, "T", 1946, "International Convention for the Regulation of Whaling, Article VIII", "Shimonoseki", "Japan", "Shimonoseki",
  "Lets a government give its own nationals a permit to kill whales for scientific research, outside any limit set by the International Whaling Commission, and to sell the meat.",
  "The drafters said scientists needed specimens to learn how many whales there were.",
  "After commercial whaling was halted in 1986, Japan issued itself such permits and its fleet killed more than 10,000 whales under them. In 2014 the International Court of Justice ruled that the Antarctic programme was not for purposes of scientific research. Japan left the commission in 2019 and resumed commercial whaling in its own waters.",
  "C", wp="Whaling in Japan")
I("en", 1, "S", 1976, "Toxic Substances Control Act, the exemption of existing chemicals", "New Orleans", "United States", "John Minor Wisdom United States Court of Appeals Building",
  "Treated the roughly 62,000 chemicals already on sale in 1976 as safe until the Environmental Protection Agency proved otherwise, and required the agency to choose the least burdensome way of controlling any it restricted.",
  "Congress said testing every existing chemical was impractical and that regulation should not burden industry more than necessary.",
  "In forty years the agency required testing of about 200 of those chemicals and restricted five. Its 1989 ban on asbestos was struck down by the appeals court here in 1991 for failing the least-burdensome test. Congress rewrote the Act in 2016, with the support of the chemical industry, saying it had not worked.",
  "A", wp="Toxic Substances Control Act of 1976", ppl=[("Gerald Ford", "President; signed the Act on 11 October 1976")])
I("en", 1, "S", 1979, "Associated Gas Re-injection Act and the minister's permits (Nigeria)", "Warri", "Nigeria", "Warri",
  "Made it unlawful from 1984 to burn off the gas that comes up with oil, unless the oil minister issues a certificate allowing it for a fee.",
  "The government said some fields had no practical use for the gas, and that the fee would push companies to end flaring.",
  "The exception became the practice. The fee stayed at a token level for decades and deadlines to end flaring were set and missed in 1984, 2008 and later years. In 2005 the Federal High Court ruled, in a case brought from a community near here, that flaring violated the constitutional rights to life and dignity. The order was not carried out. Nigeria remains among the ten countries that flare the most gas.",
  "C", wp="Environmental issues in the Niger Delta")
I("en", 1, "S", 1995, "Deep Water Royalty Relief Act", "Port Fourchon", "United States", "Port Fourchon, Louisiana",
  "Let companies that leased deep-water tracts in the Gulf of Mexico from 1996 to 2000 produce set volumes of oil and gas without paying the government its royalty.",
  "Congress said that with oil at about 18 dollars a barrel, companies would not drill in deep water without the incentive.",
  "The relief was meant to stop if prices rose. The leases signed in 1998 and 1999 left out the price limit, and a court later held that the limit could not be applied to any of the leases. Oil passed 100 dollars a barrel. The Government Accountability Office estimated in 2008 that the public would forgo between 21 and 53 billion dollars.",
  "B", wp="Offshore oil and gas in the Gulf of Mexico (United States)", ppl=[("J. Bennett Johnston", "Senator for Louisiana; sponsor of the Act"), ("Bill Clinton", "President; signed the Act on 28 November 1995")])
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
  "Export notifications obtained by the Swiss group Public Eye and by Unearthed showed more than 81,000 tonnes of such pesticides planned for export in 2018, most to poorer countries with weaker controls. The European Commission promised in its Chemicals Strategy of 2020 to end the practice. It had not proposed the law by the build date of this map. France and Belgium have passed national bans.",
  "A", wp="Regulation of pesticides in the European Union")
I("en", 1, "T", 1998, "Rotterdam Convention, the consensus rule", "Rotterdam", "Netherlands", "Rotterdam",
  "A treaty under which a hazardous chemical is put on a list that requires the importing country's consent before trade. Adding a chemical needs the agreement of every member state.",
  "The drafters said a treaty about consent to trade should itself rest on the consent of all its parties.",
  "The convention's own scientific committee recommended listing chrysotile asbestos in 2006. A handful of exporting and using states, at different times including Canada, Russia, Kazakhstan and India, have blocked it at meeting after meeting. The World Health Organization attributes more than 200,000 deaths a year to asbestos. Listing would not ban the trade. It would only require that buyers be told.",
  "D", wp="Rotterdam Convention")
I("en", 1, "S", 2015, "Petroleum Act 1998, the duty to maximise economic recovery (United Kingdom)", "Aberdeen", "United Kingdom", "Aberdeen",
  "Makes it the principal objective of the oil and gas regulator, and a legal duty of every licence holder, to maximise the economic recovery of the United Kingdom's petroleum.",
  "A government review in 2014 said that without a duty of this kind, companies would abandon fields early and the country would lose tax revenue and energy security.",
  "Parliament wrote the duty into law in 2015. In 2019 the same Parliament made it a legal duty to cut the country's greenhouse gas emissions to net zero by 2050. The regulator's strategy was revised in 2021 to tell companies to assist with that as well. The duty to maximise recovery remains in the Act.",
  "A", wp="North Sea Transition Authority", ppl=[("Ian Wood", "Oil services businessman; wrote the 2014 government review that proposed the duty")])
I("en", 1, "S", 2008, "Legislative Decrees 1090 and 1064 (Peru)", "Bagua", "Peru", "Bagua, Peru",
  "Two of about a hundred decrees issued by the president to carry out a trade agreement with the United States. They removed forest protection from large areas of the Amazon and made it easier to sell communal land.",
  "The president said the Amazon's resources lay idle and that the decrees were needed to bring in investment and meet the terms of the trade agreement.",
  "Indigenous organisations had not been consulted, as a convention Peru had ratified requires. After two months of road blockades, police moved on protesters near Bagua on 5 June 2009 and 33 people died, 23 of them police. Congress repealed both decrees two weeks later.",
  "A", wp="2009 Peruvian political crisis", ppl=[("Alan García", "President of Peru; issued the decrees under powers delegated by Congress")])
I("en", 0, "R", 2017, "Te Awa Tupua Act (the Whanganui River, New Zealand)", "Whanganui", "New Zealand", "Whanganui River",
  "Declares the Whanganui River a legal person with its own rights, represented by two guardians, one named by the Crown and one by the river's tribes.",
  "Parliament said the Act settled the tribes' claim, pursued since the 1870s, and recognised their view of the river as an indivisible living whole.",
  wp="Whanganui River", g="P")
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
I("cr", 1, "D", 2008, "Presidential pardons for convicted business leaders (South Korea)", "Seoul", "Korea, Rep.", "Cheong Wa Dae",
  "The president's constitutional power of special pardon, used to clear the records of the heads of the largest family-controlled business groups after convictions for bribery, embezzlement or tax evasion.",
  "Presidents have said each time that the pardon was in the national interest because the economy needed the business leader back at work.",
  "The chairman of Hyundai Motor was pardoned in 2008. The chairman of Samsung, Lee Kun-hee, was pardoned alone in December 2009, four months after his sentence was confirmed, to help the country's bid for the Winter Olympics. The chairman of SK was pardoned in 2008 and again in 2015. Lee Jae-yong of Samsung, convicted of bribing a president, was pardoned in 2022. Courts had often already suspended the prison sentences.",
  "D", wp="Chaebol", ppl=[("Lee Myung-bak", "President of South Korea; granted the pardons of 2008 and 2009"), ("Yoon Suk-yeol", "President of South Korea; granted the pardon of 2022"), ("Park Geun-hye", "President of South Korea; granted the pardon of 2015")])
I("cr", 1, "S", 2016, "Ensuring Patient Access and Effective Drug Enforcement Act", "Washington", "United States", "United States Capitol",
  "Raised the standard the Drug Enforcement Administration must meet before it can freeze suspicious shipments of prescription narcotics from a drug distributor.",
  "Its sponsors said the agency's freeze orders were cutting off medicine to patients in pain and that distributors needed clearer rules.",
  "The agency's chief administrative law judge wrote in 2017 that the new standard made it all but impossible to use the power. Freeze orders against distributors had already dropped sharply. The Act passed both houses without a recorded vote, at the height of an epidemic in which opioid overdoses were killing more than 40,000 Americans a year. Its first sponsor withdrew from nomination as the nation's drug policy chief after the Washington Post and CBS reported on the law.",
  "D", wp="Ensuring Patient Access and Effective Drug Enforcement Act", ppl=[("Tom Marino", "Representative for Pennsylvania; first sponsor of the bill"), ("Orrin Hatch", "Senator for Utah; negotiated the final text in the Senate"), ("Barack Obama", "President; signed the Act on 19 April 2016")])
I("cr", 0, "S", 1968, "Administrative fines for companies (Germany, Regulatory Offences Act, section 30)", "Bonn", "Germany", "Bundeshaus (Bonn)",
  "Under German law a company cannot commit a crime. It can be fined under administrative law when one of its managers commits an offence, and the profit can be taken away.",
  "German legal doctrine holds that guilt is personal and that only a human being can be blamed and punished.",
  wp="Corporate liability", g="Q")
I("cr", 0, "R", 2014, "SEC v. Citigroup Global Markets (settlements without admission)", "New York", "United States", "Thurgood Marshall United States Courthouse",
  "The appeals court held that a judge may not refuse to approve a settlement between the securities regulator and a company on the ground that the company neither admits nor denies what it is accused of.",
  "The court said the regulator, not the judge, decides whether a settlement serves the public, and that requiring admissions would end most settlements.",
  wp="Jed S. Rakoff", g="Q")

# ============================================================ THE STATE'S OWN POWERS
I("st", 1, "S", 1995, "The loans-for-shares decree (Russia)", "Moscow", "Russia", "Kremlin",
  "Had the Russian state borrow from a few private banks against its shares in the largest oil and metals companies. When it did not repay, as expected, the banks kept the shares.",
  "The government said the budget needed money urgently and that the banks had bid for the right to lend.",
  "The auctions were run by the banks that won them, and rival bids were disqualified. A controlling stake in Norilsk Nickel went for about 170 million dollars and 78 per cent of Yukos for about 310 million. Within a few years those stakes were worth billions. The official who ran privatisation said later that the aim had been to keep the Communists from returning to power.",
  "B", wp="Loans for shares scheme", big=1, ppl=[("Boris Yeltsin", "President of Russia; signed Decree 889 on 31 August 1995"), ("Vladimir Potanin", "Head of Onexim Bank; proposed the scheme to the cabinet, and his bank won Norilsk Nickel"), ("Anatoly Chubais", "Deputy prime minister in charge of privatisation; carried the scheme out")])
I("st", 1, "S", 1989, "Water Act 1989 (privatisation of water in England and Wales)", "London", "United Kingdom", "Palace of Westminster",
  "Sold the ten public water and sewerage authorities of England and Wales, each a monopoly in its region, to shareholders. The government wrote off their debts first.",
  "Ministers said private owners would raise the money for investment that the Treasury would not provide, and run the service more efficiently.",
  "The companies were sold with no debt and by 2023 owed more than 60 billion pounds, while paying out tens of billions in dividends. Raw sewage was discharged into rivers and the sea for millions of hours a year. An independent commission appointed by the government reported in 2025 that the regulatory system had failed and should be replaced, and the government accepted that. Scotland and Northern Ireland kept water public.",
  "B", wp="Water privatisation in England and Wales", ppl=[("Margaret Thatcher", "Prime Minister; her government carried out the sale"), ("Nicholas Ridley", "Secretary of State for the Environment; introduced the bill")])
I("st", 1, "S", 2013, "Zones for Employment and Economic Development (Honduras)", "Roatán", "Honduras", "Roatán",
  "Let private investors set up zones inside Honduras with their own laws, courts, police and tax rates, under a constitutional amendment that could be undone only by a two-thirds vote and with fifty years' guarantee by treaty.",
  "The government said the zones would create jobs by offering investors better institutions than the country's own.",
  "The Supreme Court had struck down an earlier version in 2012, and Congress then replaced four of the court's judges. In 2022 Congress repealed the law by a unanimous vote, and in 2024 the Supreme Court declared the zones unconstitutional. The company that runs the zone on this island has claimed more than 10 billion dollars from Honduras before an investment tribunal, about a third of the country's yearly output.",
  "A", wp="Zone for Employment and Economic Development", ppl=[("Juan Orlando Hernández", "President of Congress when the law was passed and later President of Honduras; its chief promoter"), ("Porfirio Lobo Sosa", "President of Honduras; signed the law")])
I("st", 1, "S", 1965, "British Indian Ocean Territory Order 1965 (the Chagos Islands)", "Diego Garcia", "Mauritius", "Diego Garcia",
  "Detached the Chagos Islands from the colony of Mauritius, three years before its independence, so that the largest island could be leased to the United States as a military base. The 1,500 or more islanders were removed between 1968 and 1973.",
  "The British government said the base was needed for the defence of the West, and told the United Nations that the islands had no permanent population.",
  "The islanders' families had lived there for generations. Britain received a discount of 14 million dollars on Polaris nuclear missiles from the United States. In 2019 the International Court of Justice advised that the detachment had been unlawful and that Britain should end its administration. Britain signed a treaty in 2025 recognising Mauritius's sovereignty while leasing back the base.",
  "AB", wp="Expulsion of the Chagossians", ppl=[("Harold Wilson", "Prime Minister; his government detached the islands and agreed the lease")])
I("st", 1, "T", 1986, "Compact of Free Association, section 177 (Marshall Islands)", "Bikini Atoll", "Marshall Islands", "Bikini Atoll",
  "Settled all claims, past, present and future, arising from the 67 nuclear weapons the United States tested in the Marshall Islands from 1946 to 1958, for a fund of 150 million dollars, and closed American courts to those claims.",
  "The United States said the fund was a full and final settlement, based on what was then known about the damage.",
  "The tribunal the agreement set up went on to award more than 2 billion dollars for injury and for land that cannot be lived on. The fund ran out after paying a small part. The Marshall Islands petitioned Congress in 2000 on the ground that the damage was greater than had been disclosed in 1986. The petition was not granted.",
  "B", wp="Nuclear testing at Bikini Atoll", ppl=[("Ronald Reagan", "President; signed the Compact of Free Association Act on 14 January 1986")])
I("st", 1, "S", 2020, "Citizenship by investment (Malta)", "Valletta", "Malta", "Auberge de Castille",
  "Granted Maltese nationality, and with it citizenship of the European Union, in return for set payments and investments of about a million euros.",
  "The Maltese government said that granting nationality is a matter for each member state, and that the scheme brought in investment.",
  "Malta had sold passports since 2014 and raised more than a billion euros. In April 2025 the Court of Justice of the European Union ruled that a state may not grant its nationality, and so Union citizenship, as a commercial transaction, and that the scheme broke Union law.",
  "A", wp="Maltese nationality law", ppl=[("Joseph Muscat", "Prime Minister of Malta; introduced the first scheme in 2014")])

# ============================================================ TAX AND PUBLIC MONEY
I("tx", 1, "T", 1928, "The permanent establishment rule", "Geneva", "Switzerland", "Palais Wilson",
  "The rule in tax treaties that a country may tax a foreign company's business profits only if the company has a fixed place of business there, such as an office or factory.",
  "The League of Nations' experts said it would stop two countries taxing the same profit and was easy to apply, since trading in a country meant being physically in it.",
  "A company can now sell to millions of customers in a country through a website and have no fixed place there. More than 130 countries agreed in an OECD statement in 2021 that the rule no longer fits, and negotiated a treaty to give market countries a share of the largest companies' profits. That treaty was not in force by the build date of this map.",
  "AC", wp="Permanent establishment")
I("tx", 1, "S", 1929, "Holding company law of 1929 (Luxembourg)", "Luxembourg", "Luxembourg", "Hôtel de la Chambre",
  "Exempted companies that only held shares in other companies, or licensed patents and lent within a group, from Luxembourg's tax on profits and from tax on the dividends and interest they paid out.",
  "The government said it would attract capital to a small country with a shrinking steel industry.",
  "By the 2000s about 14,000 such companies were registered. In 2006 the European Commission ruled that the regime was unlawful state aid that drew profits away from other member states, and Luxembourg closed it at the end of 2010. Other arrangements replaced it: leaked documents published in 2014 showed tax rulings for more than 340 multinational groups.",
  "A", wp="LuxLeaks")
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
I("tx", 1, "S", 2006, "Company registration without identity checks (United Kingdom)", "Cardiff", "United Kingdom", "Cardiff",
  "For most of its history the British company register recorded whatever it was sent. It had no power to check that a director or owner was a real person or that an address was real.",
  "Governments said a register that was fast and cheap made Britain an easy place to start a business.",
  "British limited liability partnerships and Scottish limited partnerships with owners in secrecy jurisdictions carried much of the roughly 200 billion euros of suspect money that passed through Danske Bank's Estonian branch from 2007 to 2015. Parliament gave the registrar power to query and reject filings in 2023, and identity checks for directors began in 2025.",
  "A", wp="Companies House")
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
I("tx", 1, "D", 1997, "Mining development agreements (Zambia)", "Kitwe", "Zambia", "Kitwe",
  "Contracts signed when Zambia sold its state copper mines from 1997 to 2000. They set the royalty at 0.6 per cent of sales in place of the 3 per cent in the law, let losses be carried forward for up to twenty years, and froze these terms for fifteen to twenty years.",
  "The government and its advisers at the World Bank said the mines were losing money and that no one would buy them on ordinary terms.",
  "The copper price rose fourfold from 2003. In the 2006 financial year the mines paid royalties of about 25 million dollars on sales of about 3 billion. Parliament cancelled the agreements by statute in 2008.",
  "A", wp="Mining in Zambia", ppl=[("Frederick Chiluba", "President of Zambia; his government sold the mines and signed the agreements"), ("Levy Mwanawasa", "President of Zambia; his government cancelled them in 2008")])

# ============================================================ ACROSS BORDERS
I("xb", 1, "T", 1842, "Treaty of Nanking", "Nanjing", "China", "Nanjing",
  "Ended the First Opium War. China ceded Hong Kong to Britain, opened five ports to British merchants, paid 21 million silver dollars and, in a supplement the next year, gave up the right to try British subjects or set its own tariffs.",
  "The British government said it was securing free trade and redress for its merchants, whose opium the Chinese authorities had seized and destroyed.",
  "The opium had been imported in breach of Chinese law. The treaty was the first of a series that other powers copied. Britain and the United States gave up their treaty rights in China in 1943, and Hong Kong was returned in 1997.",
  "AD", wp="Treaty of Nanking", ppl=[("Henry Pottinger", "British plenipotentiary; negotiated and signed the treaty"), ("Lord Palmerston", "Foreign Secretary; sent the expedition and set its demands")])
I("xb", 1, "T", 1979, "Loan conditions of the International Monetary Fund and World Bank (structural adjustment)", "Washington", "United States", "International Monetary Fund",
  "The terms attached to rescue loans from 1980 onward: cut public spending, sell state companies, remove subsidies and price controls, and open the economy to foreign goods and capital. More than a hundred countries have borrowed on such terms.",
  "The two institutions said the conditions restored a government's ability to pay its debts and would bring growth.",
  "Per-person income in sub-Saharan Africa and Latin America stagnated or fell through the 1980s and 1990s under these programmes. The Fund's own evaluation office found that programmes had routinely forecast more growth than came. In 2016 three of the Fund's economists wrote in its own magazine that opening to capital flows and cutting budgets had raised inequality and that the benefits had been oversold.",
  "AB", wp="Structural adjustment", big=1)
I("xb", 1, "T", 2010, "The Greek adjustment programme", "Athens", "Greece", "Syntagma Square",
  "The terms of the 110 billion euro loan to Greece from the euro area and the International Monetary Fund in May 2010: cuts to wages, pensions and public spending and rises in tax, with no reduction of the debt owed to private banks.",
  "The lenders said Greece could repay in full, and forecast that the economy would shrink by about 5 per cent and return to growth in 2012.",
  "Output fell by about a quarter and unemployment reached 27 per cent. The Fund's review of its own programme in 2013 listed notable failures, said it had underestimated the damage the cuts would do, and said the delay in restructuring the debt had let private lenders leave at the public's expense. French and German banks held most of that debt in 2010.",
  "AB", wp="First Economic Adjustment Programme for Greece", ppl=[("Dominique Strauss-Kahn", "Managing Director of the International Monetary Fund; proposed the programme to its board"), ("George Papandreou", "Prime Minister of Greece; signed the memorandum")])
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
I("xb", 1, "T", 2003, "Doing Business rankings (World Bank)", "Washington", "United States", "World Bank Group headquarters",
  "A yearly ranking of about 190 countries by how easy their laws made it to run a company. Governments rewrote laws to climb it: the bank counted more than 3,500 reforms it had inspired.",
  "The bank said lighter regulation brings investment and jobs, and that a ranking would spur reform.",
  "For its first years the ranking marked countries down for laws on minimum pay, working hours and dismissal. The bank's own evaluators found in 2008 that the evidence did not support that scoring. In 2021 an outside law firm found that the rankings of China, Saudi Arabia and others had been altered under pressure from the bank's leadership, and the bank stopped publishing the report.",
  "AB", wp="Ease of doing business index", ppl=[("Simeon Djankov", "World Bank economist; co-founder of the report")])
I("xb", 1, "T", 2019, "European Union trade and fisheries agreements with Morocco covering Western Sahara", "Luxembourg", "Luxembourg", "Court of Justice of the European Union",
  "Extended the European Union's lower tariffs and its fishing rights under agreements with Morocco to Western Sahara, a territory Morocco has controlled since 1975 and which the United Nations lists as not yet decolonised.",
  "The European Commission and Council said the agreements benefited the population of the territory and that they had consulted local groups.",
  "The court here ruled in October 2024 that the people of Western Sahara had not consented to the agreements, that consulting the present population was not the same thing, and that the agreements were invalid. It had already ruled in 2016 and 2018 that the earlier agreements could not apply to the territory.",
  "A", wp="EU–Morocco Fisheries Partnership Agreement")
I("xb", 0, "T", 1945, "The CFA franc monetary agreements", "Dakar", "Senegal", "Dakar",
  "Fourteen African countries share two currencies pegged first to the French franc and now to the euro, guaranteed by the French Treasury. Until a reform agreed in 2019 for West Africa, half their foreign reserves had to be kept in Paris.",
  "France and the member governments say the peg gives low inflation and a stable currency that investors trust.",
  wp="CFA franc", g="Q")
I("xb", 0, "T", 1953, "London Agreement on German External Debts", "London", "United Kingdom", "Lancaster House",
  "Creditor countries cancelled about half of West Germany's pre-war and post-war debts and tied repayment of the rest to its trade surplus, so that it paid only when it earned.",
  "The creditors said a Germany crushed by debt, as after 1919, would not recover or remain stable.",
  wp="London Agreement on German External Debts", g="P")
I("xb", 0, "T", 1981, "International Code of Marketing of Breast-milk Substitutes", "Geneva", "Switzerland", "World Health Organization",
  "A code adopted by the World Health Assembly that bars advertising infant formula to the public, giving free samples to mothers and paying health workers to promote it.",
  "The assembly said that the marketing of formula in poor countries without clean water was causing infant deaths.",
  wp="International Code of Marketing of Breast-milk Substitutes", g="P")
