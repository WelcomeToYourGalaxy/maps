# -*- coding: utf-8 -*-
"""The Protected Trade: parts 1 to 3 (the deal; the world's rule-writers; the trade inside the state)."""
from common import *

COCA = "https://who.int/news/item/23-04-2026-un-drug-policy-body-acts-on-who-recommendations-to-control-new-psychoactive-substances-and-considers-coca-leaf-review"
FLOWS = []

# =====================================================================================  PART 1
FLOWS.append(F("win", 0, "A War the Target Is Winning",
 "Governments have fought the drug trade for more than fifty years. More people use drugs, and more cocaine is made, than at any time on record.",
 """
In 1971 the President of the United States declared drug abuse public enemy number one, and most of the world's governments joined the fight that followed. They have spent more than fifty years on it. They have filled prisons, sprayed farms from the air, sent soldiers into cities and, since 2025, blown up boats at sea. A trade under that much pressure should have shrunk. It has grown every decade, and that needs explaining. A business that moves thousands of tons of product across guarded borders and banks hundreds of billions of dollars cannot do so against the will of every customs officer, police chief, minister and bank. It needs some of them on its side. This map follows the drug trade to the places where it meets the state and the legal economy. It starts with the bodies that write the world's drug rules, moves down through presidents, ministers, police and judges, then through banks and companies, and ends with the prisoner, the farmer and the person who dies of an overdose.

<b>How to move through the map:</b> press Play the story to begin. The buttons along the bottom pause, go back or forward one slide, and jump between chapters. Any box can be closed with its ×.
""",
 "",
 "After fifty years of prohibition, drug use and cocaine output are at record levels, and almost none of the money is caught.",
 [
  S("More Users and More Product Than Ever", """
The United Nations counts the world's drug use once a year. Its report of June 2026 found that 331 million people used an illegal drug in 2024. That is about one adult in sixteen, and a third more than ten years earlier. Cannabis accounts for 256 million of them.

Supply has grown faster than use. Factories hidden in the Andes turned out about 4,100 tons of pure cocaine in 2024, more than four times the amount of 2014. The report also counted 755 newly invented drugs in circulation, the most ever recorded.

A government that bans a product is trying to make it scarce and expensive. On the United Nations' own figures the banned products are more plentiful than they have ever been. Drug-related deaths reached almost half a million in 2023, 29 per cent more than a decade before.
""", y="2024", pins=[("Vienna", "UN drug office, Vienna: the yearly count"), ("Bogota", "The Andes: 4,100 tons of cocaine, 2024")], ex=["wdr331", "coca4100"], src=WDR26UN, pl=["unodc"]),
  S("Where the Money Goes: Almost None Is Caught", """
A trade this size produces a great deal of cash, and cash from crime is useless until it looks legal. Making it look legal is called money laundering.

In 2011 the United Nations drug office tried to measure it. It estimated that criminals laundered about 1.6 trillion dollars in 2009, which was 2.7 per cent of everything the world produced that year. Illegal drugs were the largest single source, about a fifth of all criminal income and half of the income of crime groups that work across borders.

The office then compared that with what governments seized. The answer was less than 1 per cent, and its best estimate was about 0.2 per cent. Put another way, of every 500 dollars that entered the banking system from crime, the authorities took back one. The other 499 dollars stayed in banks, property and businesses, and the banks earned fees on them.
""", y="2009", pins=[("Vienna", "UN estimate: 0.2 per cent of laundered money seized")], ex=["launder16"], src=IFF, pl=["unodc", "fatf"]),
  S("The Explanation: Officials on the Inside", """
A research institute in Geneva, the Global Initiative Against Transnational Organized Crime, scores every member state of the United Nations on organised crime. Its 2025 index asked hundreds of experts which kind of criminal does the most damage in each country: mafias, loose networks, foreign groups, private companies, or people inside the government itself.

Across the world, people inside the government came first. The index calls them state-embedded actors: officials, police officers, soldiers and politicians who use public office to run or protect crime.

The map shades each country by that score, from 1 to 10. Eighty of the 193 countries score 7.5 or higher. The score covers all organised crime, of which drugs are the largest part. Hover over a country to see its figure.
""", y="2025", data="sea", ex=["gitoc66"], src=GITOCPR, pl=["gitoc"]),
  S("What Is Banned Is Not What Kills Most", """
A reader might assume the banned drugs were chosen because they are the deadliest. The World Health Organization's figures say otherwise.

It attributes 2.6 million deaths a year to alcohol and about 0.6 million to all illegal and misused psychoactive drugs together. Tobacco kills more than 7 million. Alcohol and tobacco are legal almost everywhere, sold by listed companies, advertised and taxed.

In 2010 a panel of British drug experts scored twenty substances on sixteen kinds of harm, to the user and to other people. Alcohol came first with 72 points out of 100. Heroin scored 55 and crack cocaine 54. Cannabis scored 20.

So the line between legal and illegal drugs was not drawn by measuring harm. The next chapter looks at how it was drawn.
""", y="2019 and 2010", pins=[("Geneva", "World Health Organization: 2.6 million alcohol deaths a year"), ("London", "2010 expert ranking: alcohol most harmful overall")], ex=["who26"], src=WHOALC, pl=["who"]),
 ],
 src=[{"t": "UN News, Global drug use reaches record high (World Drug Report 2026)", "u": WDR26UN},
      {"t": "UNODC, Estimating illicit financial flows resulting from drug trafficking and other transnational organized crimes (2011)", "u": IFF},
      {"t": "Global Initiative Against Transnational Organized Crime, Global Organized Crime Index 2025", "u": GITOC},
      {"t": "Nutt, King and Phillips, Drug harms in the UK: a multicriteria decision analysis, The Lancet (2010)", "u": NUTT}]))

FLOWS.append(F("why", 0, "Why These Drugs and Not Those",
 "The list of banned drugs was shaped by trade, race and politics. The ban itself is what makes the trade so profitable.",
 """
The last chapter ended on a puzzle: the legal drugs kill more people than the banned ones. The history of the bans explains it. The first great drug conflict of modern times was fought by a government to keep a drug on sale, because the trade paid its bills. The first bans that followed were aimed less at a substance than at the people who used it. The four slides here take those steps in order, and the last one shows the effect that matters most for the rest of this map. Banning a product that millions of people still want does not remove the market. It hands the market to whoever is willing to break the law, and it raises the price so far that the sellers can afford to buy the officials sent to stop them.
""",
 "",
 "The bans followed trade and politics, not harm, and the ban is the source of the profit that buys protection.",
 [
  S("Britain Went to War to Keep Selling Opium", """
In the early 1800s Britain bought vast amounts of tea from China and had little that China wanted in return. The British East India Company found the answer in opium. It held a monopoly on the poppy crop of Bengal, in India, and sold the drug at auction in Calcutta to traders who smuggled it into China.

China had banned opium. In 1839 a Chinese official, Lin Zexu, seized and destroyed more than a thousand tons of it at Canton. Britain sent warships. The war ended in 1842 with China paying 21 million silver dollars and handing over Hong Kong. A second war, from 1856 to 1860, forced China to make the trade legal.

The largest drug-trafficking operation of the nineteenth century was run by a chartered company and defended by a navy. The pattern of the next two centuries is already visible here: a state treats a drug as a crime or as a business according to who is selling.
""", p="India and China", y="1839 to 1860", at=(100, 23), z=3.2, arcs=[("Calcutta", "Canton")], pins=[("Calcutta", "Calcutta: the company's opium auctions"), ("Canton", "Canton: opium destroyed, 1839"), ("Hong Kong", "Hong Kong: handed to Britain, 1842")], add={"United Kingdom": 0, "China": 1, "India": 2}),
  S("The First Bans Were Aimed at People", """
The earliest drug laws in the West named a drug and targeted a community.

San Francisco banned opium dens in 1875. The dens were Chinese, and the stated fear was that white residents were visiting them. Canada passed its Opium Act in 1908, months after an anti-Asian riot in Vancouver. In the Australian colony of Queensland, an 1897 law in the name of protecting Aboriginal people from opium gave officials power to move them onto reserves and control their wages.

None of these laws touched the opium medicines sold in ordinary pharmacies to white customers. Those stayed legal for decades. The German company Bayer sold heroin as a cough remedy from 1898.

What the laws had in common was the group they allowed the police to arrest.
""", p="United States, Canada and Australia", y="1875 to 1908", at=(-160, 30), z=1.6, pins=[("San Francisco", "San Francisco, 1875"), ("Vancouver", "Vancouver riot, 1907; Opium Act, 1908"), ("Brisbane", "Queensland, 1897"), ("Leverkusen", "Bayer sells heroin, 1898")], add={"United States": 0, "Canada": 0, "Australia": 0}, pl=["bayer"],
    m="The points mark the three early laws and the company the text names. No line is drawn across the Pacific, because the laws were passed separately."),
  S("Regional Example: 'Of Course We Did'", """
In June 1971 President Richard Nixon declared a war on drugs. Federal spending on enforcement rose, new agencies were created, and in 1973 they were merged into the Drug Enforcement Administration.

In 1994 a journalist, Dan Baum, interviewed John Ehrlichman, who had been Nixon's chief adviser on domestic policy. Baum published the interview in 2016. Ehrlichman told him the White House had two enemies, the movement against the Vietnam War and Black Americans. It could not outlaw either. It could tie one to marijuana and the other to heroin, punish both drugs heavily, and so raid homes, break up meetings and arrest leaders. Asked whether the White House knew it was lying about the drugs, he answered: "Of course we did."

Ehrlichman's family has disputed the account, and he had served prison time over Watergate and was bitter. The arrest figures in a later chapter are consistent with what he described.
""", p="Washington", y="1971", at="Washington", z=4.0, reg=True, pins=[("Washington", "The White House, June 1971")], add={"United States": 0}, ex=["ehrlichman"], src=HARPERS, pl=["dea"]),
  S("The Ban Sets the Price, and the Price Buys Protection", """
Coca leaf is a farm crop, about as hard to grow as tea. Turning it into cocaine needs petrol, cement and a few chemicals. If it were legal, a gram would cost little more than a gram of coffee.

The price comes from the risk. Every person who carries it across a border can be jailed, so every one of them charges for the danger. The United Nations estimated that cocaine sold for about 84 billion dollars in 2009. The farmers of the Andes who grew the leaf received about 1 billion dollars of that. The other 83 billion went to the people who moved it, sold it and banked the money.

A margin that large changes what a bribe looks like. A group that earns 30 million dollars from one shipment can offer a customs officer more than a lifetime of salary to look away once. The group cannot go to court if it is cheated, so it settles disputes with guns. Bribery and violence follow from the ban itself.
""", p="The Andes to the street", y="2009", at=(-60, 20), z=2.0, arcs=[("Bogota", "Miami"), ("Bogota", "Rotterdam")], pins=[("Bogota", "Farmers: about 1 billion dollars"), ("Miami", "North America"), ("Rotterdam", "Europe")], ex=["unodc84"], src=IFFOJP, pl=["unodc"]),
 ],
 src=[{"t": "Dan Baum, Legalize It All, Harper's Magazine (April 2016)", "u": HARPERS},
      {"t": "UNODC, Estimating illicit financial flows (2011), summary at the US National Criminal Justice Reference Service", "u": IFFOJP}]))

# =====================================================================================  PART 2
FLOWS.append(F("vienna", 1, "Three Treaties and a Building in Vienna",
 "Almost every country on earth is bound by three drug treaties. The bodies that run them can list a drug, but they have no power over the trade.",
 """
The ban that sets the price is not one country's law. It is written into three treaties that almost every government has signed, and it is managed from a single office complex in Vienna. This is the top of the system, and every level below works inside it. A health minister who wants to try a different policy, a farmer who grows coca as their grandparents did and a doctor who wants to prescribe a controlled drug all meet these treaties first. The slides set out what the treaties require, which bodies run them and who pays for those bodies. They then show how the agreement among governments has started to break, and how far apart two countries bound by the same words can stand.
""",
 "",
 "Three treaties bind almost every country to prohibition. The Vienna bodies that run them depend on donor governments and can no longer agree.",
 [
  S("What the Treaties Require", """
There are three. The Single Convention on Narcotic Drugs of 1961 covers plant drugs such as opium, coca and cannabis. A 1971 convention added manufactured drugs such as amphetamines and LSD. A 1988 convention required every country to make trafficking and money laundering crimes and to hand over suspects to one another. More than 180 countries have joined each one.

The treaties sort drugs into lists called schedules. A drug in the strictest schedule may be made, sold and held only for medicine and science. Everything else must be a crime.

The lists are old. Cannabis and coca leaf were put in the strictest category in 1961 on the evidence of the 1950s. In 2026 the World Health Organization finished a new scientific review of the coca leaf, which Andean peoples have chewed for thousands of years, and recommended leaving it where it was.
""", p="Vienna and the whole world", y="1961, 1971 and 1988", at="Vienna", z=3.2, pins=[("Vienna", "Vienna: the three drug treaties are run from here"), ("Geneva", "Geneva: the World Health Organization reviews each drug")], src=COCA, pl=["cnd", "who", "incb"]),
  S("Who Runs Them, and Who Pays", """
Three bodies in Vienna do the work.

The Commission on Narcotic Drugs is a meeting of 53 governments, elected by the others. It votes on which drugs go into which schedule. The International Narcotics Control Board is a panel of 13 people that checks whether each country is obeying and publishes criticism of those that are not. The United Nations Office on Drugs and Crime is the staff: it counts drug use, trains police and customs officers and runs projects.

None of them can arrest anyone or fine a government. Their power is to define what is legal.

The office has a second weakness. About 95 per cent of its money comes as voluntary gifts from governments and other donors, and almost all of each gift is tied to a project the donor chose. An agency funded this way studies and builds what its largest donors want studied and built.
""", p="Vienna", y="Today", at="Vienna", z=3.6, pins=[("Vienna", "Commission, Board and Office")], ex=["unodc95"], src=UNODCDON, pl=["cnd", "incb", "unodc"]),
  S("The Agreement Has Broken", """
For decades the Commission decided everything by consensus. No vote was taken unless every government agreed, which let the strictest governments block any change.

That ended in stages. In December 2020 the Commission voted 27 to 25 to take cannabis out of the most restrictive list. In 2024 it voted for the first time on a policy resolution, one that named harm reduction, which means keeping people who use drugs alive and healthy without requiring them to stop. In March 2025, over the objection of the United States, it voted to appoint 19 independent experts to review the whole treaty system before 2029. By March 2026 every resolution was going to a vote.

Meanwhile governments have acted alone. Uruguay, Canada and Germany have made cannabis legal for adults, which the 1961 treaty forbids. No penalty followed, because the treaties have none.
""", p="Vienna", y="2020 to 2026", at="Vienna", z=2.4, pins=[("Vienna", "Votes of 2020, 2024, 2025 and 2026"), ("Montevideo", "Uruguay, 2013"), ("Ottawa", "Canada, 2018"), ("Berlin", "Germany, 2024")], add={"Uruguay": 0, "Canada": 0, "Germany": 0}, ex=["cnd2020", "res686"], src=PANEL, pl=["cnd", "idpc"],
    m="The three countries shaded have made cannabis legal for adults nationwide. Other countries and many American states have done so in part; they are not shaded because the slide names only these three."),
  S("One Treaty, Two Ends: The Clinic and the Gallows", """
The treaties require each country to make drug dealing a crime. They leave the punishment to the country. The result is that the same signature covers opposite policies.

Portugal stopped treating personal drug use as a crime in 2001. A person caught with a small amount is sent to a panel of a doctor, a lawyer and a social worker.

At the other end, 36 countries keep the death penalty for drug offences, according to the monitoring group Harm Reduction International. In 2025 it confirmed 1,212 executions for drugs: at least 955 in Iran, 240 in Saudi Arabia, 15 in Singapore and 2 in Kuwait. China, Vietnam and North Korea execute people for drugs and publish no figures. Drug cases made up 46 per cent of all executions confirmed in the world that year, the highest number since the group began counting in 2007.

The map shades the countries the report lists, by how often they use the penalty.
""", y="2025", data="dp", ex=["hri1212"], src=HRI, pl=["hri"]),
 ],
 src=[{"t": "UNODC, Commission on Narcotic Drugs establishes Expert Panel for the 2029 review (12 March 2026)", "u": PANEL},
      {"t": "International Drug Policy Consortium, The CND independent expert panel on drugs", "u": IDPCPANEL},
      {"t": "Harm Reduction International, The Death Penalty for Drug Offences: Global Overview 2025", "u": HRIPDF},
      {"t": "Transform Drug Policy Foundation, Drug decriminalisation in Portugal: setting the record straight", "u": PORTUGAL}]))

FLOWS.append(F("sheriff", 1, "One Country Grades the Rest",
 "The treaties have no police. The United States fills the gap with its own grades, sanctions, agents, courts and, since 2025, its armed forces.",
 """
The Vienna bodies can define a crime and cannot punish one. Punishment is supplied from somewhere else. For forty years one government has acted as the enforcer of the world's drug rules, and it is also the country with the largest drug market on earth. The United States grades other governments every September, lists foreigners whose money must be frozen, stations drug agents in dozens of capitals and tries foreign presidents in New York. Since 2025 it has also used missiles. Nothing in the treaties gives one member these powers. They rest on the size of the American economy and the reach of the dollar. The slides take the tools one at a time and end with two decisions, made within five weeks of each other, that show how the tools are applied.
""",
 "",
 "The United States enforces the world's drug rules with grades, sanctions, agents and force, and applies them according to its own politics.",
 [
  S("The Yearly Report Card", """
Since 1986 American law has required the President to name, every September, the countries that are major producers of illegal drugs or major routes for them. The list for the year ahead, sent to Congress in September 2026, names 23 countries.

Within the list the President marks any country judged to have "failed demonstrably" to fight drugs. A marked country can lose most American aid, and American officials must vote against its loans at the World Bank and other lenders. Four were marked in 2026: Afghanistan, Bolivia, Myanmar and Colombia. Colombia had first been marked a year earlier, the first time in almost thirty years. Venezuela, marked every year since 2005, was taken off after American forces removed its president.

The United States is not on the list and by its design cannot be. The list covers countries that produce and carry drugs, not the country that buys them.
""", y="September 2026", data="maj", ex=["majors27"], src=MAJORS27, pl=["inl"]),
  S("Agents, Sanctions and the New York Courtroom", """
Three more tools reach inside other countries.

<b>Agents.</b> The Drug Enforcement Administration is an American police force with a world map. A review in 2023 counted 93 offices in 69 countries. Its agents run informants, tap phones with local partners and choose targets.

<b>Sanctions.</b> A 1999 law lets the Treasury name any foreigner as a drug kingpin. Every bank that deals in dollars must then freeze that person's money, and since most world trade is paid in dollars, a name on the list is cut off from banking almost everywhere. No trial is needed.

<b>Courts.</b> American law claims the right to try anyone, anywhere, who conspires to send drugs to the United States. Foreign ministers, generals and presidents have been tried in two federal courthouses in New York City.

Many of the convictions in the chapters ahead exist only because of these tools. The same tools decide whose crimes are never examined.
""", p="Washington and New York", y="Today", at=(-75.5, 39.8), z=5.0, pins=[("Washington", "Treasury, State Department"), ("Arlington", "Drug Enforcement Administration"), ("New York", "Federal courts, New York City")], add={"United States": 0}, pl=["dea", "ofac", "sdny", "edny"]),
  S("From Police Work to Missiles", """
In February 2025 the United States designated eight Latin American crime groups, among them the Sinaloa Cartel, as foreign terrorist organisations. The label had been used for groups such as al-Qaeda. Applied to drug sellers, it opened the way to military force.

In early September 2025 American forces destroyed a small boat in the Caribbean and said it carried drugs. More strikes followed there and in the Pacific. By 24 August 2026 the count was 67 strikes and 223 people killed. The military has not shown evidence that the boats carried drugs, and it has named few of the dead. Nobody on them was charged or tried. Legal scholars have called the strikes killings outside the law.

On 3 January 2026 American forces entered Caracas and seized the President of Venezuela, Nicolás Maduro, who had been indicted in New York in 2020 on charges of conspiring to ship cocaine. He has pleaded not guilty. His trial is set for 1 June 2027.
""", p="The Caribbean and eastern Pacific", y="2025 and 2026", at=(-78, 12), z=3.6, pins=[("Caracas", "Caracas: Maduro seized, 3 January 2026"), ("New York", "New York: trial set for June 2027")], arcs=[("Caracas", "New York")], add={"Venezuela": 0, "United States": 1}, ex=["boats223", "maduro", "fto2025"], src=BOATS, pl=["sdny"]),
  S("Regional Example: The President Who Was Let Go", """
Juan Orlando Hernández was President of Honduras from 2014 to 2022 and for most of that time a close ally of Washington. In March 2024 a New York jury found that he had taken bribes from traffickers and used the police and army to protect about 400 tons of cocaine on its way to the United States. The judge gave him 45 years.

On 1 December 2025 the President of the United States pardoned him. He walked out of a prison in West Virginia the same day. He had announced the pardon two days before an election in Honduras in which he backed the candidate of Hernández's party. The campaign of boat strikes was then three months old.

Within five weeks, one government freed a president its own courts had convicted of moving 400 tons of cocaine, and sent soldiers to seize another president who had not yet been tried. Both decisions were made in the name of fighting drugs.
""", p="Honduras", y="2024 and 2025", at="Tegucigalpa", z=4.4, reg=True, pins=[("Tegucigalpa", "Tegucigalpa")], add={"Honduras": 0}, ex=["joh", "~Juan Orlando Hern"], src=JOH, pl=["sdny"]),
 ],
 src=[{"t": "The White House, President Trump Designates the 2027 Majors List (September 2026)", "u": MAJORS27},
      {"t": "Congressional Research Service, Colombia's Antidrug Efforts and the Failed Demonstrably Designation (2025)", "u": CRSCOL},
      {"t": "PBS NewsHour, US forces strike vessel in Pacific (24 August 2026)", "u": BOATS},
      {"t": "NPR, Trump pardons Honduran ex-president who was convicted of drug crimes (2 December 2025)", "u": JOH}]))

# =====================================================================================  PART 3
FLOWS.append(F("score", 2, "193 Governments, Scored",
 "No census of corrupted offices exists. One index scores every country on how far its own officials are part of organised crime.",
 """
The United States grades other governments on how hard they fight drugs. A different question is how far each government is part of the trade, and no government publishes an answer about itself. The nearest thing to a measurement is the index introduced in the first chapter, which asks experts in every country to score the officials, police and politicians who work with criminals. This chapter puts three of its scores on the map before the story moves to named people. The first is the score for officials inside the state. The second multiplies that score by the size of the country's drug markets, to show where a penetrable government sits on top of a large trade. The third measures the defences: courts, police, press and civic groups able to resist.
""",
 "",
 "Eighty governments score high for officials inside organised crime, and the defences are weakest where the trade is largest.",
 [
  S("Where the State Is Open and the Trade Is Large", """
A corrupt official matters to the drug trade only if there are drugs to protect. The companion map to this story, the Drug Underworld Map, combines two things from the 2025 index: the score for officials inside the state, and the scores for the country's cocaine, heroin, synthetic drug and cannabis markets. A country ranks high only if both are high.

Syria comes first, followed by Iran, Myanmar, Lebanon and Afghanistan. Each is a place where armed men attached to the state have run or taxed drug production. Paraguay, Venezuela, Brazil and Guinea-Bissau are in the first fifteen.

Two cautions apply. The figure is a calculation made for these maps from the index's published scores, not a number the institute itself publishes. And the index was scored in 2024, before the government of Syria fell that December.
""", y="2025", data="exp", src=CAPTURE, pl=["gitoc"]),
  S("How Strong the Defences Are", """
The index also scores what it calls resilience: whether a country has honest courts, police that answer to the law, laws against money laundering that are used, a free press and groups of citizens who can speak. The scale again runs from 1 to 10, and here a high score is good.

The pattern on the map is close to the reverse of the last one. Myanmar and Afghanistan score 1.5 and North Korea 1.6. Finland, Liechtenstein, Denmark and Iceland are at the top.

The institute found in 2025 that 66 countries, a third of the world, combine high criminality with low resilience, up from 57 two years earlier. It also found that the countries where officials are most involved in crime are the ones whose defences have improved least.

A high resilience score does not mean a country is clean. The Netherlands and Belgium score well and hold Europe's two largest cocaine ports. A later chapter returns to them.
""", y="2025", data="res", ex=["gitoc66"], src=GITOCREP, pl=["gitoc"]),
  S("What the Courts Have Proved", """
Scores are opinions gathered carefully. Court records are harder evidence, and this map carries those too.

The diamonds on the map are documented records. Among them are 182 cases against public officials in 84 countries and 240 cases against companies in 68, taken from the Drug Underworld Map. Each is a conviction, an indictment, a sanctions listing, a settlement or an official inquiry. Of the officials, 25 were heads of state or their close family, 30 were ministers or chiefs of security services, 20 were judges or prosecutors, 34 held elected office and 73 were police, customs or military officers.

These cases are not a fair sample. A case exists only where a prosecutor was free to bring one, or where the United States chose to. The countries with the worst scores have the fewest cases, because nobody there is in a position to charge a minister. The next three chapters go through the cases by rank.
""", p="The whole world", y="1987 to 2026", pins=[], src=CAPTURE, pl=["gitoc"], rings=1,
    m="The diamonds are the documented records against public officials and companies. Click any diamond for the case and its source. No country is shaded on this slide."),
 ],
 src=[{"t": "Global Initiative Against Transnational Organized Crime, Global Organized Crime Index 2025: Crime at a Crossroads", "u": GITOCREP},
      {"t": "Drug Underworld Map (the companion map, with its method)", "u": CAPTURE}]))

FLOWS.append(F("palace", 2, "The Presidency",
 "Heads of state have been convicted of running or protecting drug shipments on four continents.",
 """
The cases begin at the top of the state. A president or a ruling family is the most valuable ally a drug business can have, because the head of state appoints everyone who might interfere: the police chief, the general, the head of customs and the chief prosecutor. Where the presidency is bought, nothing below it needs to be bought separately. The slides go through what a presidency can supply, and then through the record in Latin America, in West Africa and in Syria, where a government did not merely protect a drug trade but manufactured the product.
""",
 "",
 "Presidents and ruling families in at least a dozen countries have been convicted, indicted or sanctioned over drugs.",
 [
  S("What a Presidency Can Supply", """
The trial of Juan Orlando Hernández, the Honduran president of the last chapter, set out in evidence what a trafficker buys at this level.

Witnesses who had run cocaine through Honduras described paying for four things. The first was information: warning of raids and of American requests to arrest them. The second was the security forces: police and soldiers who escorted loads from airstrips to the Guatemalan border. The third was appointments: a say in who commanded the police in the regions they used. The fourth was the law itself, including a promise that they would not be sent to the United States for trial.

One witness testified that the Mexican trafficker known as El Chapo handed over one million dollars in cash for Hernández's 2013 campaign. The President's brother, a congressman, was convicted in the same court in 2019. A former national police chief was convicted in 2024.
""", p="Honduras", y="2013 to 2024", at="Tegucigalpa", z=4.6, pins=[("Tegucigalpa", "Tegucigalpa")], arcs=[("Tegucigalpa", "New York")], add={"Honduras": 0}, ex=["~Juan Orlando Hern", "~Juan Antonio 'Tony'", "~Juan Carlos 'El Tigre'"], src=JOHPBS, pl=["sdny", "sinaloa"]),
  S("The Record in the Americas", """
Honduras is one entry in a long list.

<b>Panama.</b> General Manuel Noriega, the country's ruler, was convicted in Miami in 1992 of taking payments from Colombian traffickers. A later chapter explains who had been paying him before that.

<b>Suriname.</b> A Dutch court convicted Desi Bouterse of cocaine trafficking in 1999, in his absence. He was elected President in 2010. His son, whom he had put in charge of a counter-terrorism unit, was jailed in New York.

<b>Venezuela.</b> Two nephews of the President's wife were convicted in New York in 2016 of plotting to ship 800 kilograms of cocaine. The former head of military intelligence pleaded guilty in 2025.

<b>Guatemala, Haiti and Colombia.</b> A former vice-president has been indicted, a former president sanctioned, and in October 2025 the United States placed sanctions on Colombia's sitting President, Gustavo Petro, who denies any link to the trade and calls the measure political.
""", p="Central America, the Caribbean and northern South America", y="1992 to 2025", at=(-72, 10), z=3.4, pins=[("Panama City", "Panama"), ("Paramaribo", "Suriname"), ("Caracas", "Venezuela"), ("Bogota", "Colombia"), ("Tegucigalpa", "Honduras")], add={"Panama": 0, "Suriname": 0, "Venezuela": 0, "Guatemala": 0, "Haiti": 0, "Colombia": 1, "Honduras": 0},
    ex=["~Manuel Noriega", "~Desi Bouterse", "~Dino Bouterse", "~Campo Flores", "~Hugo Carvajal", "~Gustavo Petro", "~Michel Martelly"], src=CAPTURE),
  S("Regional Example: A Country Rented as a Warehouse", """
Guinea-Bissau is a small West African state with about two million people, dozens of unpatrolled islands and an army that has overthrown several governments. From about 2005 South American traffickers used it as a stopover: cocaine arrived by sea and by small aircraft, was stored, and moved on to Europe.

The United Nations drug office estimated that the cocaine passing through in a year was worth more than everything the country earned. Soldiers unloaded the aircraft.

In April 2013 American drug agents posing as Colombian rebels lured the head of the navy, Rear Admiral José Américo Bubo Na Tchuto, onto a yacht in international waters and arrested him. He pleaded guilty in New York. The head of the armed forces and the head of the air force were indicted and never handed over. In 2009 the President and the army chief had been killed within hours of each other, and nobody was tried for either death.
""", p="Guinea-Bissau", y="2005 to 2013", at="Bissau", z=4.6, reg=True, pins=[("Bissau", "Bissau")], arcs=[("Caracas", "Bissau"), ("Bissau", "Lisbon")], add={"Guinea-Bissau": 0}, ex=["~Jose Americo Bubo", "~General Antonio Indjai", "~President Joao Bernardo"], src=CAPTURE),
  S("Regional Example: The Government That Made the Pills", """
Captagon is a cheap amphetamine pill, used across the Middle East by people who want to stay awake or get high. For about ten years most of the world's supply came from Syria.

Syria's civil war and foreign sanctions had emptied the government's accounts. Production of the pill moved into chemical plants on the coast and was guarded by the army's Fourth Division, commanded by Maher al-Assad, the President's brother. The United States, Britain and the European Union placed sanctions on members of the Assad family in 2023 for running the trade. The pills left through the port of Latakia and across the land border to Jordan and Saudi Arabia.

The government fell in December 2024. The United Nations reported in 2026 that the captagon trade collapsed afterwards and that the price of a tablet doubled in some places. Here a state did more than take bribes from a drug business. It ran one, and the business ended when the state did.
""", p="Syria", y="2014 to 2024", at="Damascus", z=4.4, reg=True, pins=[("Damascus", "Damascus")], arcs=[("Damascus", "Riyadh")], add={"Syria": 0, "Saudi Arabia": 1, "Jordan": 1}, ex=["~The Assad family", "~Maher al-Assad", "~Latakia captagon"], src=WDR26UN),
 ],
 src=[{"t": "PBS NewsHour / Associated Press, Former Honduras President Hernández freed from prison after Trump pardon", "u": JOHPBS},
      {"t": "Drug Underworld Map: heads of state and family (documented records)", "u": CAPTURE}]))

FLOWS.append(F("badge", 2, "Ministers, Police, Judges and Ports",
 "Below the presidency, the trade buys the officials whose daily work is to stop it: the anti-drug chief, the officer, the judge and the dock worker.",
 """
A president is expensive and falls with the next election or coup. Most of the protection the trade buys is lower down and lasts longer. The pattern in the court record is specific. The officials convicted are very often the ones appointed to fight drugs: the minister of public security, the head of the anti-drug police, the narcotics detective, the customs officer at the scanner. That is where the knowledge is. An anti-drug chief knows where the raids will be, who the informants are and which shipments have been noticed. The slides move down the ranks from a cabinet minister to a dock, and include one worked example of why the price of an official is so easy for the trade to pay.
""",
 "",
 "The officials most often convicted are those appointed to fight drugs, from security ministers down to port workers.",
 [
  S("The Men Who Ran the Drug War", """
Genaro García Luna was Mexico's Secretary of Public Security from 2006 to 2012. He commanded the federal police through the years when the government sent the army into the streets against the cartels. American officials praised him and gave him awards.

In February 2023 a jury in New York found that through those years he had been paid millions of dollars by the Sinaloa Cartel. In return the cartel received warnings of raids, safe passage for cocaine and the arrest of its rivals. He was sentenced to more than 38 years.

He has company. Two former heads of Bolivia's anti-drug police were convicted in American courts. So were the head of Guatemala's anti-narcotics police and the chief of presidential security in Colombia. Peru's head of intelligence was convicted at home. In 2020 the United States arrested Mexico's former Defence Minister, General Salvador Cienfuegos, on drug charges, then dropped the case under pressure from Mexico and sent him home, where he was cleared within weeks.
""", p="Mexico", y="2006 to 2024", at="Mexico City", z=4.0, pins=[("Mexico City", "Mexico City"), ("Culiacan", "Sinaloa")], arcs=[("Culiacan", "Mexico City")], add={"Mexico": 0, "Bolivia": 0, "Guatemala": 0, "Peru": 0, "Colombia": 0},
    ex=["~Genaro Garcia Luna", "~Salvador Cienfuegos", "~Rene Sanabria", "~Maximiliano Davila", "~Vladimiro Montesinos", "~Adan Castillo"], src=CAPTURE, pl=["edny", "sinaloa", "fgr"]),
  S("Why an Official Is Cheap", """
A worked example shows the arithmetic. The numbers are invented and round.

A container holds 1,000 kilograms of cocaine. The group that owns it paid 3,000 dollars a kilogram in South America, so the load cost 3 million dollars. In a European port city each kilogram sells wholesale for 30,000 dollars. If the container gets through, the group has turned 3 million dollars into 30 million.

One port worker can make that happen by moving the container to the right spot or lending a security pass for ten minutes. Suppose the worker earns 40,000 dollars a year. The group can offer 100,000 dollars, two and a half years of pay, for one evening. To the group that is a third of one per cent of the load.

The group can also afford to lose. If one container in four is seized, the other three still return 90 million dollars on 12 million. No ordinary salary competes with that, and a worker who refuses can be threatened instead.
""", w=1),
  S("The Police Station and the Courthouse", """
At street level the trade deals with whoever patrols the street.

In Mexico whole town police forces have been disbanded after investigators found them working for a cartel. In 2014 police in the town of Iguala seized 43 student teachers and handed them to a local gang. The mayor was later convicted. The students have never been found.

Rich countries appear in the record too. In Baltimore eight members of an elite police unit were convicted in 2018 of robbing drug dealers and reselling the drugs. An American drug agent, José Irizarry, was sentenced to 12 years in 2021 for laundering money with a Colombian cartel he was assigned to investigate. The head of Oslo's narcotics police was jailed for 21 years.

Judges cost more and are worth more, because one ruling can free a boss or return seized money. In Ecuador a 2024 trial known as Metastasis convicted judges, prosecutors and police officers who had worked for one trafficker. In Colombia a network sold decisions inside the Supreme Court.
""", p="The Americas and Europe", y="2014 to 2026", at=(-80, 22), z=2.4, pins=[("Baltimore", "Baltimore"), ("Mexico City", "Iguala, Mexico"), ("Quito", "Ecuador: Metastasis"), ("Bogota", "Colombia: Supreme Court")], add={"Mexico": 0, "United States": 0, "Ecuador": 0, "Colombia": 0, "Norway": 0},
    ex=["~Jose Luis Abarca", "~Baltimore Gun Trace", "~Jose Irizarry", "~Eirik Jensen", "~Metastasis", "~Cartel de la Toga", "~Municipal police forces"], src=CAPTURE),
  S("Regional Example: Antwerp and Rotterdam", """
Belgium and the Netherlands score among the best in the world for clean government. They also hold the two ports through which most of Europe's cocaine arrives.

Antwerp handles millions of containers a year, and customs can open only a small share. Belgian customs seized 116 tons of cocaine there in 2023, a record. The police agency Europol reported the same year that criminal groups get their loads out by corrupting the people who work in the port: crane operators, lorry drivers, shipping clerks who can see which container is where, and customs and police officers.

Belgian courts have since convicted dock workers, port police and customs staff. Dutch courts have convicted police officers who sold information from police computers. In both countries the violence followed. A Dutch crime reporter and a lawyer were shot dead in Amsterdam, and Belgium's justice minister was moved to a safe house in 2022 after a plot to kidnap him.

A country can score well on every index and still have a port that works for the trade.
""", p="Belgium and the Netherlands", y="2019 to 2025", at=(4.3, 51.6), z=6.0, reg=True, pins=[("Antwerp", "Antwerp"), ("Rotterdam", "Rotterdam")], add={"Belgium": 0, "Netherlands": 0},
    ex=["~Port of Antwerp: customs", "~Antwerp police arrests", "~Marengo", "~Port of Rotterdam"], src=EUROPORT, pl=["europol", "antwerp", "rotterdam"]),
 ],
 src=[{"t": "Europol, Criminal networks in EU ports: risks and challenges for law enforcement (2023)", "u": EUROPORT},
      {"t": "Drug Underworld Map: ministers, enforcement and the judiciary (documented records)", "u": CAPTURE}]))

FLOWS.append(F("spies", 2, "The Spies",
 "Intelligence services have worked with traffickers for seventy years, because traffickers control ground, men and money that spies want.",
 """
The officials so far took money. Another kind of official protected traffickers for a different reason, and on orders. An intelligence service that wants to fight a war in secret needs local allies with armed men, aircraft, hidden routes and cash that does not appear in any budget. In several of the places where the United States fought the Cold War, the people who had those things were drug traffickers. The record of what followed comes mostly from the American government's own inquiries. Some of the wider claims made about it are disputed, and the slides separate what was established from what was alleged. The chapter covers the heroin laboratories of Marseille, the hills of Laos, the war in Nicaragua and twenty years in Afghanistan.
""",
 "",
 "American inquiries established that the CIA worked with known traffickers in Laos, Central America and Afghanistan and shielded them from the law.",
 [
  S("Marseille and Laos", """
The pattern began in France. After the Second World War the port of Marseille was controlled by Communist-led dock unions. The historian Alfred McCoy documented that the Central Intelligence Agency, or CIA, paid Corsican gangs to break their strikes. The same gangs went on to run the laboratories that supplied most of the heroin sold in the United States until the early 1970s.

In Laos the stakes were larger. From 1961 the CIA built a secret army of about 30,000 fighters from the Hmong hill people to fight Communist forces. The Hmong grew opium as their one cash crop. The CIA owned an airline, Air America, that supplied the army's remote bases, and McCoy and others recorded its aircraft carrying the opium out. The general who commanded the Royal Lao Army, an American ally, ran a heroin laboratory.

The CIA has denied that it trafficked as an institution, and an internal review in 1972 found no evidence that it had. The same review accepted that some of its local allies were in the trade.
""", p="France and Laos", y="1947 to 1975", at=(60, 35), z=2.0, pins=[("Marseille", "Marseille: the heroin laboratories"), ("Long Tieng", "Laos: the secret army's base")], add={"France": 0, "Laos": 0}, pl=["cia"],
    m="The two points are the places the text names. They are not joined by a line, because the two episodes were separate."),
  S("The Contras", """
In the 1980s the United States armed a rebel force, the Contras, against the left-wing government of Nicaragua. In 1984 Congress cut off the money. The White House kept the war going in secret.

A Senate inquiry led by John Kerry reported in 1989. It found that people supplying the Contras were also moving cocaine, that the Contras had knowingly taken help from traffickers, and that the State Department had paid 806,000 dollars in aid money to four companies owned by drug dealers.

In 1996 a newspaper series by Gary Webb traced cocaine sold in Los Angeles to Contra fundraisers. Larger papers attacked it for claiming more than it proved, and parts of it did. The CIA's own inspector general then reported in 1998 that the agency had worked with dozens of Contra-linked people accused of trafficking, and that from 1982 an agreement with the Justice Department had released the CIA from any duty to report drug crimes by its paid informants.
""", p="Nicaragua, Honduras and the United States", y="1982 to 1998", at=(-95, 22), z=3.0, pins=[("Managua", "Nicaragua"), ("Los Angeles", "Los Angeles"), ("Washington", "Senate inquiry, 1989")], arcs=[("Managua", "Los Angeles")], add={"Nicaragua": 0, "Honduras": 1, "United States": 2}, ex=["kerry"], src=KERRY, pl=["cia"]),
  S("Regional Example: Noriega, Asset and Defendant", """
Manuel Noriega shows how long the protection could last and how suddenly it could end.

He was a Panamanian intelligence officer who rose to rule the country in 1983. For most of his career he was paid by the CIA and the American army. At his trial the American government admitted to paying him 322,000 dollars over the years. He passed on information about Cuba and let the United States use Panama to supply the Contras. American drug agents sent him letters of thanks.

Through the same years he let the Medellín cartel of Colombia ship cocaine and fly cash through Panama for a fee.

By 1988 he had become an embarrassment and had stopped cooperating. Prosecutors in Florida indicted him. In December 1989 the United States invaded Panama with more than 25,000 troops and brought him to Miami, where he was convicted in 1992. Hundreds of Panamanians died in the invasion. His crimes had been known in Washington for years before they were charged.
""", p="Panama", y="1983 to 1992", at="Panama City", z=4.4, reg=True, pins=[("Panama City", "Panama City")], arcs=[("Medellin", "Panama City"), ("Panama City", "Miami")], add={"Panama": 0}, ex=["~Manuel Noriega"], src=CAPTURE, pl=["cia"]),
  S("Regional Example: Afghanistan, Twenty Years", """
After 2001 the United States and its allies governed Afghanistan through local strongmen who had helped drive out the Taliban. Many of them were in the opium business, and Afghanistan was the source of most of the world's heroin.

The United States spent 8.6 billion dollars between 2002 and 2017 trying to end the opium trade there, according to the American inspector appointed to audit the war. In 2017 the area planted with poppy reached 328,000 hectares, the largest ever measured. The inspector concluded that the money had achieved nothing lasting.

One reason was that the people profiting were allies. In 2009 the New York Times reported that Ahmed Wali Karzai, brother of the Afghan president and the most powerful man in Kandahar, was on the CIA's payroll while American officials suspected him of a part in the opium trade. He denied both. The Taliban taxed the crop on their side of the lines.

The Taliban returned to power and banned poppy in 2022. Output fell by 95 per cent.
""", p="Afghanistan", y="2001 to 2023", at="Kabul", z=4.4, reg=True, pins=[("Kabul", "Kabul"), ("Kandahar", "Kandahar")], add={"Afghanistan": 0}, ex=["sigar", "~Ahmed Wali Karzai", "~Provincial power"], src=SIGAR, pl=["cia", "sigar"]),
 ],
 src=[{"t": "National Security Archive, The Contras, Cocaine, and Covert Operations (documents, including the Kerry report)", "u": KERRY},
      {"t": "Special Inspector General for Afghanistan Reconstruction, Counternarcotics: Lessons from the US Experience in Afghanistan (2018)", "u": SIGAR}]))
