# -*- coding: utf-8 -*-
"""The Protected Trade: parts 4 and 5 (the companies; the trade itself)."""
from common import *

NIH = "https://www.nih.gov/news-events/news-releases/nih-end-funding-moderate-alcohol-cardiovascular-health-trial"
FLOWS = []

# =====================================================================================  PART 4
FLOWS.append(F("banks", 3, "The Banks",
 "The largest banks in the world have admitted moving drug money by the hundreds of billions. They paid fines, and no senior banker went to prison.",
 """
Officials protect the product. The money needs a different kind of help, and it comes from the legal economy. A drug business earns in small notes on street corners in rich countries and must turn that cash into bank balances that can buy property, pay suppliers and cross borders. Only a bank can do that at scale. This chapter covers three cases in which a major bank admitted it had done so, the reason prosecutors gave for sparing them, and a claim by the head of the United Nations drug office about what drug money did for the banking system in 2008. In each case the bank's punishment was a fraction of a year's profit, and the people who ran the bank were not charged.
""",
 "",
 "Wachovia, HSBC and TD Bank admitted handling drug money and paid fines that were a small part of their profits; no senior banker was charged.",
 [
  S("Wachovia: 378 Billion Dollars", """
Wachovia was the fourth-largest bank in the United States. Between 2004 and 2007 it took in 378.4 billion dollars from Mexican currency exchange houses, the small shops where dollars and pesos are swapped, without applying the checks the law requires. That sum is equal to a third of everything Mexico produced in a year.

Not all of it was drug money, and nobody knows what share was. Investigators traced some of it to the purchase of aircraft that were later caught carrying 22 tons of cocaine.

A manager in the bank's London office, Martin Woods, reported the suspicious transfers to his superiors for years. He was disciplined and left the bank.

In March 2010 Wachovia settled with American prosecutors. It paid 160 million dollars, less than 2 per cent of its profit the year before. The charge was set aside on condition of good behaviour for a year, and then dropped. No employee was prosecuted. By then Wachovia had been bought by Wells Fargo.
""", p="United States and Mexico", y="2004 to 2010", at=(-92, 28), z=3.4, pins=[("Charlotte", "Wachovia, Charlotte"), ("Mexico City", "Mexican exchange houses")], arcs=[("Mexico City", "Charlotte")], add={"United States": 0, "Mexico": 1}, ex=["wachovia", "~Wachovia"], src=WACH, pl=["wachovia"]),
  S("HSBC: Too Big to Charge", """
HSBC, based in London, was then Europe's largest bank. In December 2012 it admitted to the United States that it had let at least 881 million dollars of drug money from the Sinaloa Cartel of Mexico and the Norte del Valle cartel of Colombia pass through its American arm. Its Mexican branches had accepted so much cash that traffickers made boxes sized to fit the opening of the teller windows.

HSBC paid 1.92 billion dollars, about five weeks of its profit. No charge was pressed and no banker was prosecuted.

A committee of the United States Congress later obtained the internal papers. They showed that prosecutors had wanted to charge the bank with a crime and were overruled by their superiors, who feared that convicting a bank of that size would shake the world's financial system. British officials had lobbied Washington to the same effect. In March 2013 the Attorney General told the Senate that some banks had become so large that prosecuting them was difficult.
""", p="London, Mexico and New York", y="2006 to 2013", at=(-45, 38), z=2.2, pins=[("London", "HSBC, London"), ("New York", "Federal prosecutors, Brooklyn"), ("Culiacan", "Sinaloa")], arcs=[("Culiacan", "New York")], add={"United Kingdom": 0, "Mexico": 1, "United States": 2}, ex=["hsbc", "holder", "~HSBC"], src=HSBC, pl=["hsbc", "edny", "sinaloa"]),
  S("TD Bank: Gift Cards at the Counter", """
The pattern did not end in 2012. TD Bank is the American arm of a Canadian bank and the tenth-largest bank in the United States.

In October 2024 it pleaded guilty to conspiring to launder money, the first American bank ever to do so. Over six years three criminal networks had moved more than 670 million dollars through its branches. One man carried bags of cash into branches in New York and New Jersey day after day and bought bank cheques with it. He kept staff friendly with retail gift cards.

The bank had frozen spending on its money-laundering controls for years to protect profits. Its systems left 18.3 trillion dollars of transactions unchecked.

TD paid 3.09 billion dollars to prosecutors and regulators and was barred from growing its American business. Two dozen people were charged, among them two junior employees. No senior executive was.
""", p="New Jersey and Toronto", y="2014 to 2024", at=(-76.5, 41.5), z=5.0, pins=[("Cherry Hill", "TD Bank, New Jersey"), ("Toronto", "Parent bank, Toronto"), ("Newark", "Federal court, Newark")], add={"United States": 0, "Canada": 1}, ex=["tdbank", "~TD Bank"], src=TD, pl=["td"]),
  S("What the Banks Got From It", """
Fees are the plain answer. A bank earns on every deposit it holds and every transfer it makes, and it does not earn less because the money is dirty.

In 2009 Antonio Maria Costa, then head of the United Nations drug office, made a larger claim. He said he had seen evidence that during the banking crisis of 2008, when banks stopped lending to each other and several were close to collapse, money from the drug trade was the only ready cash some of them could find. He put the amount absorbed into the financial system at 352 billion dollars. He named no banks, and the banking industry rejected the claim.

What is on record is the arithmetic of punishment. A bank that pays 2 per cent of a year's profit after moving hundreds of billions has paid a fee, and its shareholders have paid it, not its managers. A later chapter compares these outcomes with what happens to a person caught carrying the product.
""", p="Vienna, London and New York", y="2008 and 2009", at=(-35, 45), z=2.2, pins=[("Vienna", "UN drug office"), ("London", "London"), ("New York", "New York")], ex=["costa", "~Credit Suisse"], src=COSTA, pl=["unodc", "cs"]),
 ],
 src=[{"t": "US Department of Justice, HSBC Holdings Plc. and HSBC Bank USA N.A. admit to anti-money laundering and sanctions violations (2012)", "u": HSBC},
      {"t": "US House Committee on Financial Services, Too Big to Jail: Inside the Obama Justice Department's Decision Not to Hold Wall Street Accountable (2016)", "u": TBTJ},
      {"t": "The Guardian, How a big US bank laundered billions from Mexico's murderous drug gangs (2011)", "u": WACH},
      {"t": "US Department of Justice, TD Bank pleads guilty (2024)", "u": TD}]))

FLOWS.append(F("wash", 3, "The Laundry",
 "Behind the banks is a service trade that turns drug cash into clean money: underground bankers, casinos, gold dealers, lawyers and shell companies.",
 """
A large bank is the last stop for drug money, not the first. Before a deposit can pass for honest income it has usually been through other hands, and a whole service trade exists to provide them. None of these services belongs to the drug business. Each sells to it, as a lawyer or an estate agent sells to any client, and each takes a cut. The three slides here cover the underground bankers who now move most of the cash for Mexican groups, the casinos and gold dealers that give money a false origin, and the paperwork of companies and property in which it comes to rest. The firms named were all convicted, fined or examined by an official inquiry.
""",
 "",
 "Underground bankers, casinos, gold dealers and company agents turn drug cash into property and bank balances for a fee.",
 [
  S("The Mirror: Money That Never Crosses the Border", """
The hardest job in the drug business is moving cash. A million dollars in twenty-dollar notes weighs about 50 kilograms, and carrying it across a border is how people get caught.

Chinese underground bankers have solved the problem, and the United States Treasury reported in August 2025 that they are now among the main launderers for Mexican cartels. Banks had filed reports on about 312 billion dollars of suspected dealings with these networks from 2020 to 2024.

The method is a mirror. A cartel hands a broker one million dollars in cash in Chicago. The broker's partner in Mexico pays the cartel the same value in pesos the same day. Nothing has crossed the border. The broker then sells the dollars in Chicago to wealthy people from China, who are barred by Chinese law from moving more than 50,000 dollars a year abroad and who pay in Chinese money at home. Each side has what it wanted, and no bank transfer links them.
""", p="United States, Mexico and China", y="2020 to 2025", at=(-100, 32), z=2.6, pins=[("Chicago", "Chicago: cash handed over"), ("Mexico City", "Mexico: pesos paid out")], arcs=[("Chicago", "Mexico City")], add={"United States": 0, "Mexico": 1, "China": 2}, ex=["fincen312", "~Chinese money laundering organisations"], src=FINCEN, pl=["fincen"],
    m="The line joins the two cities of the example. China is shaded but no line is drawn across the Pacific, because in a mirror transfer nothing travels."),
  S("Casinos and Gold", """
Money needs a story about where it came from. Two trades sell one.

<b>Casinos.</b> A gambler buys chips with cash, plays a little and cashes out. The casino's cheque says the money is winnings. A public inquiry in the Canadian province of British Columbia found in 2022 that its casinos had for years accepted hockey bags full of twenty-dollar notes, with the knowledge of managers and regulators. In Macau the head of Suncity, the world's largest organiser of gambling trips for the rich, was jailed for 18 years in 2023 for running illegal gambling and a criminal organisation. An Australian inquiry had already found that his company's private rooms were used to wash money. Casinos in Australia and Las Vegas have paid large penalties.

<b>Gold.</b> Gold can be bought with drug cash in South America, flown out as an ordinary export and sold to a refinery, which pays by bank transfer. NTR Metals of Miami bought about 3.6 billion dollars of such gold. Three of its traders went to prison in 2018.

Both trades are licensed and inspected. The inspectors missed the money for years in each of these cases.
""", p="Vancouver, Macau and Miami", y="2015 to 2023", at=(-150, 30), z=1.7, pins=[("Vancouver", "British Columbia casinos"), ("Macau", "Macau: Suncity"), ("Miami", "Miami: NTR Metals")], add={"Canada": 0, "China": 0, "United States": 0, "Australia": 0},
    ex=["~British Columbia casinos", "~Suncity Group", "~NTR Metals", "~Crown Resorts"], src=CAPTURE,
    m="The three points are the cases the text names. No line is drawn between them, because they are separate cases."),
  S("Where the Money Comes to Rest", """
Laundered money ends up as things that hold value: flats, farms, hotels, restaurants, shares.

To own them without being seen, the owner uses a company. In many places a company can be registered in a day by an agent who never meets the true owner and is not required to ask. The company buys the flat, and the land register shows only the company's name. The Drug Underworld Map records law firms, company agents and accountants in Panama, Britain, the United States and Dubai that were sanctioned, convicted or named by inquiries for doing this work for traffickers.

Cryptocurrency does the same job faster. Binance, the largest exchange for digital money, pleaded guilty in 2023 to running without money-laundering controls and paid 4.3 billion dollars.

The United Nations estimate from the first chapter belongs here. About 0.2 per cent of laundered money is ever seized. The buildings and businesses bought with the rest are part of the ordinary economy.
""", p="Panama, London, Dubai and the United States", y="Today", at=(-20, 30), z=1.8, pins=[("Panama City", "Panama"), ("London", "London"), ("Dubai", "Dubai"), ("Miami", "Miami")], ex=["launder16", "~Binance", "~UK company formation", "~US anonymous company"], src=IFF, pl=["fatf"]),
 ],
 src=[{"t": "US Treasury, Financial Crimes Enforcement Network, advisory and trend analysis on Chinese money laundering networks (August 2025)", "u": FINCEN},
      {"t": "Drug Underworld Map: banks, casinos, commodities and professional firms (documented records)", "u": CAPTURE}]))

FLOWS.append(F("chem", 3, "Chemists and Shippers",
 "Chemical factories sell the ingredients, shipping lines carry the product and some of the world's best-known companies have paid armed groups.",
 """
Money is one thing the legal economy supplies. The other two are ingredients and transport. Cocaine, heroin, methamphetamine and fentanyl cannot be made without industrial chemicals that are produced, legally and in bulk, by ordinary chemical companies. And almost all of the product travels the way other goods do, inside the containers and aircraft of the world's freight companies. The firms involved are seldom willing partners. What the record shows is how thin the checks are, how seldom a company is held to account and, in one case, a food company that paid a drug-funded army for years as a cost of doing business.
""",
 "",
 "Legal chemical makers and freight companies supply the trade's ingredients and transport, with few checks and little penalty.",
 [
  S("The Ingredients Come From Legal Factories", """
Fentanyl is a painkiller made entirely from chemicals. It is about fifty times stronger than heroin, so a year's supply for the whole United States would fit in a few lorries. The chemicals used to make it are called precursors, and most of the world's supply comes from factories in China and India that also make ingredients for medicines, dyes and pesticides.

For years these companies advertised openly on the internet and shipped by ordinary post and air freight to brokers in Mexico. In June 2023 the United States brought its first criminal charges against Chinese chemical companies and their staff, starting with a firm called Amarvel Biotech in Wuhan. More cases followed against companies in China and, in 2025, in India.

The charges reach salespeople who can be lured abroad. The factories stay open. When one chemical is banned, chemists change the recipe to use another that is still legal. In March 2026 China was the only country on the Commission in Vienna to vote against an American resolution on synthetic drugs.
""", p="China, India and Mexico", y="2019 to 2026", at=(95, 28), z=3.0, pins=[("Wuhan", "Wuhan"), ("Shanghai", "Shanghai")], add={"China": 0, "India": 0, "Mexico": 1}, ex=["~Amarvel Biotech", "~The eight Wuhan", "~Vasudha Pharma", "~The Zheng fentanyl"], src=CAPTURE, pl=["nncc"],
    m="China and India are shaded as the countries where the charged companies are based, and Mexico as the country where the chemicals are made into drugs. No line crosses the Pacific on this slide."),
  S("The Box: Twenty Tons on One Ship", """
About nine-tenths of the world's traded goods travel by sea in steel containers. Customs officers open and inspect roughly one container in fifty. A drug group that hides its product in a container of bananas is betting on the other forty-nine.

In June 2019 American agents boarded the MSC Gayane in Philadelphia and found almost 20 tons of cocaine, worth more than a billion dollars. Crew members had hauled it aboard at sea from speedboats off South America. Eight of them were convicted.

The ship was operated by MSC, the largest container line in the world, and owned by a fund run by the American bank JPMorgan. Neither was accused of knowing. The ship was seized for a few weeks and released on payment of a bond.

A sailor who helped load the drugs went to prison. The companies whose ship carried it carried on. Shipping lines argue, with some reason, that they cannot search every box. That is also why the route works.
""", p="Philadelphia", y="2019", at="Philadelphia", z=4.4, pins=[("Philadelphia", "Philadelphia: MSC Gayane seized")], add={"United States": 0}, ex=["~MSC Gayane", "~Guayaquil banana", "~Gioia Tauro"], src=CAPTURE, pl=["msc"]),
  S("Regional Example: The Banana Company and the Death Squads", """
Chiquita Brands is one of the largest banana companies in the world and has grown fruit in Colombia for more than a century.

From 1997 to 2004 its Colombian arm made more than a hundred payments, 1.7 million dollars in all, to the United Self-Defence Forces of Colombia. This was a federation of right-wing militias that killed thousands of villagers, trade unionists and farm workers in the banana region. It was financed largely by cocaine, and the United States had listed it as a terrorist organisation in 2001. Senior executives in Cincinnati knew of the payments and approved them after the listing.

In 2007 Chiquita pleaded guilty in Washington and paid a fine of 25 million dollars. No executive was charged. In June 2024 a jury in Florida ordered the company to pay 38.3 million dollars to the families of eight people the militias had killed.

Chiquita said it paid to protect its staff. Whatever the motive, a household-name company funded an armed group that lived on the drug trade.
""", p="Colombia", y="1997 to 2024", at="Uraba", z=4.6, reg=True, pins=[("Uraba", "Banana region of Urabá")], add={"Colombia": 0}, ex=["chiquita", "~Chiquita Brands"], src=CHIQ, pl=["chiquita"]),
 ],
 src=[{"t": "US Department of Justice, Chiquita Brands International pleads guilty (19 March 2007)", "u": CHIQ},
      {"t": "Drug Underworld Map: chemicals and shipping (documented records)", "u": CAPTURE}]))

FLOWS.append(F("legal", 3, "The Legal Dealers",
 "The deadliest drug epidemic in American history began with a licensed medicine, sold by listed companies and advised by a consulting firm.",
 """
The companies so far served a trade they did not own. In one case the legal economy was the trade. The wave of overdose deaths that has killed more than a million people in the United States since 1999 did not start with a cartel. It started with a prescription painkiller, approved by the government's medicines agency, promoted by salespeople and delivered by three of the largest companies in the country. The cartels arrived later, to serve customers the companies had created. This chapter follows that sequence and its settlement, and then returns to the question from the first chapter: why the two drugs that kill the most people are sold freely, and what their makers have done to keep it so.
""",
 "",
 "The American opioid epidemic began with a licensed painkiller; its makers and distributors paid settlements and no owner was charged.",
 [
  S("Purdue and the Pill", """
In 1996 a company in Stamford, Connecticut, called Purdue Pharma began selling OxyContin, a strong opioid tablet. Opioids are the family of painkillers that includes morphine and heroin. Purdue was owned by one family, the Sacklers.

Purdue's salespeople told doctors that fewer than one patient in a hundred would become addicted. There was no sound evidence for that. Prescriptions rose into the millions.

In 2007 the company and three executives pleaded guilty to misleading the public about the risk and paid 634 million dollars. Sales continued. In 2020 the company pleaded guilty again, to three federal crimes, with penalties of 8.3 billion dollars on paper. By then it was bankrupt and little of that was paid.

Over the years of the epidemic the Sackler family had taken more than 10 billion dollars out of the company. In 2025 a court approved a settlement under which the family is to pay up to 7 billion dollars over fifteen years. No member of the family has been charged with a crime.
""", p="Stamford, Connecticut", y="1996 to 2025", at="Stamford", z=4.6, pins=[("Stamford", "Purdue Pharma, Stamford")], add={"United States": 0}, ex=["purdue", "~Purdue Pharma"], src=PURDUE, pl=["purdue"]),
  S("The Distributors and the Consultants", """
A pill gets from factory to pharmacy through a distributor. Three companies handle most of the medicine sold in the United States: McKesson, Cardinal Health and AmerisourceBergen, now called Cencora. All three rank among the largest companies in the country.

The law required them to report and stop suspicious orders. Court records showed them shipping millions of opioid pills to pharmacies in towns of a few thousand people. In 2022 the three agreed to pay 21 billion dollars to American states and towns, and the drug maker Johnson and Johnson a further 5 billion. None admitted wrongdoing.

Purdue also had advice. The consulting firm McKinsey worked for it for fifteen years and in 2013 proposed ways to "turbocharge" sales of OxyContin, including targeting the doctors who prescribed the most. In December 2024 McKinsey paid 650 million dollars to settle federal charges. One former senior partner pleaded guilty to destroying records.
""", p="United States", y="2006 to 2024", at=(-90, 38), z=3.2, pins=[("New York", "McKinsey, New York"), ("Stamford", "Purdue Pharma")], add={"United States": 0}, ex=["mckinsey", "~McKesson, Cardinal", "~Walmart, CVS", "~Insys"], src=MCK, pl=["mck", "mckesson", "cardinal", "cencora", "jnj"]),
  S("Then the Cartels Arrived", """
The epidemic came in three waves, and the order matters.

The first wave was prescription pills. Around 2010 the authorities tightened prescribing and Purdue changed the tablet so that it could not be crushed. Millions of people were by then dependent on opioids and could no longer get them from a pharmacy.

The second wave was heroin. Mexican groups expanded poppy fields and sold to those customers at a lower price than the pills.

The third wave, from about 2014, was fentanyl. It is cheaper to make than heroin and far easier to smuggle, and its strength varies from one counterfeit pill to the next. Overdose deaths in the United States rose to about 110,000 in 2023. They have since fallen, to an estimated 81,000 in 2024 and 70,000 in 2025.

The cartels did not create this market. They inherited it from licensed companies, at the moment the companies' customers were cut off.
""", p="United States and Mexico", y="1999 to 2025", at=(-98, 32), z=3.0, pins=[("Culiacan", "Sinaloa: heroin, then fentanyl")], arcs=[("Culiacan", "Chicago")], add={"United States": 0, "Mexico": 1}, ex=["cdc"], src=CDC25, pl=["sinaloa", "cjng"]),
  S("The Two Drugs That Stayed Legal", """
Alcohol and tobacco kill about ten million people a year between them. They were never placed in the treaties. By 1961 both were large legal industries in the countries that wrote the rules, and governments collected heavy taxes on them.

Both industries have worked to keep the science favourable. The tobacco companies' decades of paid research denying the link to cancer are a matter of court record. The alcohol industry has done the same more quietly. In 2018 the United States National Institutes of Health cancelled a 100 million dollar study of whether a daily drink is good for the heart. An internal review found that its own staff had sought most of the funding from five alcohol companies and had shaped the study so that it was likely to show a benefit and unlikely to detect harm.

This does not show that alcohol should be banned. The experience of every chapter here argues against that. It shows that a drug's legal status follows the power of the people who sell it.
""", p="The whole world", y="1961 to 2018", pins=[("Washington", "National Institutes of Health study, cancelled 2018")], ex=["who26", "nih"], src=NIH, pl=["who"]),
 ],
 src=[{"t": "US Department of Justice, global resolution of criminal and civil investigations with Purdue Pharma (2020)", "u": PURDUE},
      {"t": "US Department of Justice, resolution of criminal and civil investigations into McKinsey and Company (2024)", "u": MCK},
      {"t": "US Centers for Disease Control and Prevention, US overdose deaths decrease for third consecutive year in 2025", "u": CDC25},
      {"t": "US National Institutes of Health, NIH to end funding for Moderate Alcohol and Cardiovascular Health trial (2018)", "u": NIH}]))

# =====================================================================================  PART 5
FLOWS.append(F("groups", 4, "Who Runs the Trade",
 "The map carries 1,179 named criminal groups. They are businesses of very different kinds, and removing their bosses has not reduced the trade.",
 """
The story has reached the middle of the chain. Above are the rule-writers, the officials and the companies. Below are the people who pay. In between are the organisations that actually grow, make, move and sell the product, and they are the part of the system that films and news reports show most often. They are also the part most easily replaced. This chapter describes what kinds of group there are, where their income sits beside that of other armed groups, and what has happened in Mexico each time a government has removed the man at the top.
""",
 "",
 "The trade is run by many kinds of group, and each boss removed has been replaced, usually with more violence.",
 [
  S("Twelve Kinds of Group", """
The small dots on the map are 1,179 criminal groups, cells and factions named in official and research reports. They come from the Drug Underworld Map, which sorts them into twelve kinds.

The best known are the <b>cartels</b> of Mexico and Colombia, which control a product from laboratory to border, and the <b>mafias</b>: long-lived societies with rules of membership, such as the 'Ndrangheta of southern Italy, which brokers much of Europe's cocaine, the Chinese triads and the Japanese yakuza. There are <b>prison-born groups</b> such as Brazil's First Capital Command, which began among inmates in São Paulo in 1993 and now runs ports. There are <b>armed groups</b> that tax the crop to pay for a war, <b>street gangs</b> that sell to the user, <b>port crews</b> that pull loads out of containers, and <b>networks inside the state</b> made up of officers and officials.

Being on the map means a group has been named by an official body or a research institute. It is not evidence about any one person.
""", p="The whole world", y="Today", rings=1, pins=[("Culiacan", "Sinaloa Cartel"), ("Reggio Calabria", "'Ndrangheta"), ("Sao Paulo", "First Capital Command"), ("Shan State", "Shan State militias")], src=CAPTURE, pl=["sinaloa", "cjng", "ndrangheta", "camorra", "yamaguchi", "pcc", "cdg", "wa"],
    m="Every small dot is a named group, cell or faction from the Drug Underworld Map, and the thin lines are trafficking routes. Hover over a dot for its name and place. Four of the largest are labelled."),
  S("Drugs Pay for Wars", """
In 2018 the world police body Interpol and two research institutes added up the income of armed groups fighting in the world's conflicts. Drugs supplied 28 per cent of it. Only the plunder of nature, meaning gold, timber, oil and wildlife taken illegally, brought in more, at 38 per cent.

The examples are on the map. In Myanmar, armies that have fought the central government for decades pay their soldiers from methamphetamine and opium. Myanmar became the world's largest source of opium after Afghanistan's ban, and produced more than 1,000 tons in 2025. In Colombia the guerrillas and the militias that fought them both taxed coca. In Afghanistan both sides of the war did.

A crop that is illegal can be taxed by whoever holds the land with a gun. If the crop were bought by a pharmaceutical company under licence, as some of the world's opium is for morphine, the armed group would have nothing to tax.
""", p="Myanmar, Colombia and Afghanistan", y="2018 to 2025", at=(40, 20), z=1.7, rings=1, pins=[("Shan State", "Myanmar: more than 1,000 tons of opium, 2025"), ("Bogota", "Colombia"), ("Kabul", "Afghanistan")], add={"Myanmar": 0, "Colombia": 0, "Afghanistan": 0}, ex=["atlas28", "~Border militias"], src=ATLAS, pl=["interpol", "gitoc", "wa"],
    m="The three countries the text names are shaded and labelled. They are not joined by lines, because each conflict is separate. The small dots are named groups."),
  S("Regional Example: Mexico and the Missing Bosses", """
For twenty years the main method of the Mexican and American governments has been to capture or kill cartel leaders. It is called the kingpin strategy.

It has succeeded on its own terms. Almost every leader named as a priority in 2009 is dead or in prison. Joaquín Guzmán, known as El Chapo, is serving life in Colorado. His partner Ismael Zambada was seized in July 2024 and pleaded guilty in New York in 2025.

The effect on the trade was nil and the effect on violence was the opposite of the one intended. When a boss is removed, the lieutenants fight over the business and the group splits. Mexico had a handful of large cartels in 2006 and has dozens of armed groups now. After Zambada's capture, two halves of the Sinaloa Cartel went to war in the city of Culiacán, with hundreds killed in the first months.

The product kept flowing through all of it, because the demand and the profit were untouched.
""", p="Mexico", y="2006 to 2025", at="Culiacan", z=4.2, reg=True, rings=1, pins=[("Culiacan", "Culiacán")], add={"Mexico": 0}, ex=["mexico460", "~Ruben Rocha Moya"], src=CFR, pl=["sinaloa", "cjng", "dea", "insight"]),
 ],
 src=[{"t": "RHIPTO, INTERPOL and the Global Initiative, World Atlas of Illicit Flows (2018)", "u": ATLAS},
      {"t": "Council on Foreign Relations, Mexico's Long War: Drugs, Crime, and the Cartels", "u": CFR},
      {"t": "Drug Underworld Map: the trade layer (1,179 groups and the corridors)", "u": CAPTURE}]))

FLOWS.append(F("roads", 4, "The Roads",
 "Four products travel four sets of routes. Pressure on one route has always moved the trade to another.",
 """
The groups of the last chapter are tied to places because the product has to travel. A coca bush grows only in certain climates and a customer lives where the money is, and the road between them runs through whichever countries have the weakest ports and the cheapest officials. That is the link back to the earlier chapters: the map of routes is a map of where protection can be bought. The four slides take the main products in turn. In each, a route that was closed by enforcement was replaced within a few years by another, and the new route brought the business, and its violence and bribes, to a country that had been spared.
""",
 "",
 "Cocaine, heroin and synthetic drugs follow routes through the places where protection is cheapest, and move when a route is closed.",
 [
  S("Cocaine: From Three Countries to Every Continent", """
All of the world's coca grows in Colombia, Peru and Bolivia. From there the 4,100 tons made in 2024 went out by three main roads.

The first runs north through Central America and Mexico to the United States. The second runs to Europe in shipping containers, from ports in Ecuador, Brazil and Colombia to Antwerp, Rotterdam and the ports of Spain. The third crosses the Atlantic to West Africa and continues north across the Sahara.

Each was shaped by enforcement. In the 1980s cocaine reached Florida across the Caribbean. American patrols closed that road, and the trade moved to Mexico, which made the Mexican cartels. Pressure on Colombian ports moved exports to Ecuador. Ecuador had been one of the calmer countries in South America. In January 2024 its President declared the country to be at war with 22 gangs.

Experts call this the balloon effect: squeeze one part and another swells.
""", p="South America to North America, Europe and West Africa", y="1980 to 2024", at=(-45, 18), z=2.0, rings=1, arcs=[("Bogota", "Culiacan"), ("Guayaquil", "Antwerp"), ("Santos", "Rotterdam"), ("Caracas", "Bissau"), ("Bissau", "Algeciras")], pins=[("Bogota", "Coca: Colombia, Peru, Bolivia"), ("Guayaquil", "Guayaquil"), ("Antwerp", "Antwerp and Rotterdam"), ("Bissau", "West Africa")], add={"Colombia": 0, "Peru": 0, "Bolivia": 0, "Ecuador": 1}, ex=["coca4100", "~Guayaquil banana", "~Caso Purga"], src=WDR26HL, pl=["cdg", "ndrangheta", "pcc", "antwerp", "rotterdam", "guayaquil", "santos"]),
  S("Heroin: A Ban That Worked, and What Followed", """
Heroin is made from the opium poppy. For twenty years about four-fifths of the world's supply came from Afghanistan and travelled west through Iran and Turkey into Europe, on what police call the Balkan route, or south through Pakistan to the sea.

In April 2022 the Taliban government banned the poppy. Afghan output fell by 95 per cent. It is the largest drop in drug production ever recorded, and it was achieved by a government that could send armed men to every field and did not have to answer to farmers.

Two things followed. Myanmar became the largest producer. And in Europe and North America, sellers began to replace heroin with synthetic opioids made in laboratories, some of them stronger than fentanyl. The United Nations counted an 80 per cent rise in new synthetic opioids identified in Europe in 2024.

Removing the plant did not remove the customers. It moved them to a product that kills more easily.
""", p="Afghanistan to Europe", y="2022 to 2025", at=(45, 38), z=2.6, rings=1, arcs=[("Kabul", "Tehran"), ("Tehran", "Istanbul"), ("Istanbul", "Rotterdam")], pins=[("Kabul", "Afghanistan: output down 95 per cent"), ("Istanbul", "The Balkan route"), ("Shan State", "Myanmar: now the largest producer")], add={"Afghanistan": 0, "Iran": 1, "Turkiye": 1, "Myanmar": 0}, ex=["~Taliban shadow ministry", "~The Susurluk crash"], src=WDR26HL, pl=["unodc"]),
  S("The Laboratory Drugs", """
Methamphetamine and fentanyl need no farm. They need chemicals, a building and a chemist, so they can be made anywhere that officials will not look.

Most of Asia's methamphetamine is made in Shan State, in the east of Myanmar, in territory held by militias, some of them formally allied to the army. Seizures of the drug worldwide have grown by about 13 per cent a year. The price of a tablet in Southeast Asia has fallen as the volume has risen, the opposite of what seizures are meant to achieve.

Fentanyl for North America is made in Mexico from Chinese and Indian chemicals, as an earlier chapter described. Europe's ecstasy and amphetamine come largely from laboratories in the Netherlands and Belgium, whose waste is dumped in fields and streams.

A crop can be seen from a satellite and sprayed. A laboratory can be rebuilt in a week. The shift to synthetic drugs moves the trade away from the one thing enforcement could find.
""", p="Myanmar, Mexico and the Netherlands", y="2015 to 2025", at=(100, 20), z=3.2, rings=1, pins=[("Shan State", "Shan State: methamphetamine"), ("Bangkok", "Bangkok")], arcs=[("Shan State", "Bangkok")], add={"Myanmar": 0, "Mexico": 0, "Netherlands": 0, "Belgium": 0}, ex=["~The Hong Pang Group", "~Upakit"], src=WDR26HL, pl=["wa", "unodc"],
    m="Myanmar, Mexico, the Netherlands and Belgium are shaded as the laboratory countries the text names. The line shows one route out of Shan State. No line crosses the Pacific."),
  S("What the Routes Show Together", """
Switch on the routes and groups in the key and look at the whole map. The lines run from poor countries to rich ones and the money runs back.

They pass through a particular kind of place. Honduras, Guinea-Bissau, Paraguay, Tajikistan and Mozambique are not producers or large consumers. They are countries where a general, a governor or a port director could be bought for a small part of one shipment, and they appear in the court record of the earlier chapters for that reason.

The United Nations report of 2026 found that South America now makes 64 per cent of the world's cocaine seizures, the highest share since 1984. More is being caught closer to the farm, and more is arriving anyway.

Seizure figures are announced as victories. A group that loses a tenth of its product has lost far less than a tenth of its profit, because the product was cheap when it was seized.
""", p="The whole world", y="2024", rings=1, pins=[], src=WDR26HL,
    m="The lines are the trafficking routes recorded on the Drug Underworld Map and the dots are named groups. No country is shaded on this slide."),
 ],
 src=[{"t": "UNODC, World Drug Report 2026, highlights", "u": WDR26HL},
      {"t": "Drug Underworld Map: trafficking corridors", "u": CAPTURE}]))
