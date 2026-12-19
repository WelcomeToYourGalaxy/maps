# -*- coding: utf-8 -*-
"""The Banned Market: the story. Six parts, eleven chapters, told from the top down: the market as a whole, the world level,
the national level, the business that crosses every level, the local level, and why the system lasts."""
from common import *

HOWTO = "<br><br><b>How to move through the map:</b> press Play the story to begin. The buttons along the bottom pause, go back or forward one slide, and jump between chapters. Any box can be closed with its \u00d7."

FLOWS = [
# ============================================================ PART 1: THE WHOLE PICTURE
F("market", 0, "The Market at a Glance",
  "About one adult in sixteen used an illegal drug in 2024. More drugs, of more kinds, are made than ever, and nearly half a million people a year die from their use.",
  """An illegal drug, in this map, is one of the substances that governments have agreed by treaty may be made and sold only for medicine or science, or not at all. Cannabis, cocaine, heroin, methamphetamine and ecstasy are the best known, and hundreds of newer laboratory chemicals have joined them. In spite of the ban they are grown, made, shipped and sold in every region of the world. This map explains the whole system from the top down. It starts with the market as a whole, then the rules written for every country at the United Nations, then what each national government does with them, then the business that runs through all of those levels, and finally the farms, ports and streets where the system meets people. Three questions follow the story down through every level: who sets the rules, who profits, and who pays. This first chapter gives the size of the market, where its money is made and what it costs in health.""" + HOWTO,
  "", "The market is larger than ever: 331 million users, record cocaine output, a value in the hundreds of billions of dollars and nearly half a million deaths a year.",
  [
   S("331 Million People", """
The United Nations drug office counts drug use around the world once a year. Its report of June 2026 estimated that 331 million people aged 15 to 64 used an illegal drug in 2024. That is 6.2 per cent of the world's adults, up from 5.2 per cent ten years earlier.

Cannabis is far ahead, with 256 million users. Then come opioids, a family that includes heroin, fentanyl and painkillers taken without a prescription, with 63 million; amphetamines with 32 million; cocaine with 25 million; and ecstasy with 21 million. Many people use more than one.

The map shades each country by the largest of four expert scores for how big and harmful its illegal markets in cocaine, heroin, laboratory drugs and cannabis are. A later chapter maps the four one by one.
""", y="2024", data="drug", ex=["wdr331"], src=WDR26UN),
   S("More Product Than Ever", """
Supply has grown faster than use. Laboratories in South America made about 4,100 tons of pure cocaine in 2024, more than four times as much as in 2014. Seizures of methamphetamine have grown by about 13 per cent a year. In 2024 the UN counted 755 new psychoactive substances on sale, most of them invented in laboratories, and 118 of them were reported for the first time.

Opium is the one product that fell. Afghanistan grew most of the world's supply until its government banned the poppy in 2022, and its output dropped by 95 per cent. The price of heroin rose from about 250 dollars to nearly 500 dollars per pure gram over 2023 and 2024. Myanmar became the largest grower, raising its output from 420 tons in 2021 to more than 1,000 tons in 2025.

A ban is meant to make a product scarce. On the UN's own figures the banned products are more plentiful, and come in more kinds, than at any time on record.
""", y="2014 to 2025", add={"Colombia": 0, "Peru": 0, "Bolivia": 0, "Afghanistan": 0, "Myanmar": 0}, ex=["coca4100"], src=WDR26HL),
   S("Where the Money Is Made", """
Nobody can audit an illegal business, so its size is estimated. In 2017 Global Financial Integrity, a research group in Washington, put the world drug trade at between 426 and 652 billion dollars a year. Of the criminal markets it measured, only counterfeit goods were larger.

Almost all of that value is added after the crop leaves the farm. The UN drug office calculated that cocaine sold for about 84 billion dollars in 2009, and that the farmers who grew the coca leaf received about 1 billion of it. The rest went to the people who refined it, carried it across borders, sold it and handled the cash.

The ban creates that gap. Every person who moves a banned product risks prison, or in some countries death, and each one charges for the risk, so the price climbs at every border. That margin is what pays for the bribes, the weapons and the laundering described in later chapters.
""", y="2009 and 2017", at=(-40, 20), z=1.4, arcs=[("Putumayo", "New York"), ("Putumayo", "Antwerp")], pins=[("Putumayo", "Coca farm: about 1 per cent of the value"), ("New York", "Street sale"), ("Antwerp", "Street sale")], ex=["gfi", "unodc84"], pl=["gfi"], src=GFI),
   S("The Cost in Health", """
The UN estimates that nearly half a million people died from drug use in 2023, 29 per cent more than ten years before. The count includes overdoses and slower deaths, above all liver disease from hepatitis C passed on through shared needles. About 7 million people who inject drugs, nearly half of all of them, were living with hepatitis C in 2024.

Treatment, with medicines, counselling or both, helps people whose drug use has become harmful and hard to stop. Worldwide, only one person in twelve who needs it receives it. For women the figure is one in twenty-three, against one in nine for men.

These are the costs carried by people who use drugs. The chapters that follow add two more: what the trade does to the countries and towns it passes through, and what the effort to stop it does to the people who are arrested, imprisoned or killed.
""", y="2023 and 2024", ex=["wdrtreat"], pl=["unodc", "who"], src=WDR26HL),
  ],
  src=[{"t": "UNODC, World Drug Report 2026, highlights", "u": WDR26HL}, {"t": "UN News on the World Drug Report 2026", "u": WDR26UN},
       {"t": "UNODC, World Drug Report 2026, key findings", "u": WDR26F}, {"t": "Global Financial Integrity, Transnational Crime and the Developing World (2017)", "u": GFI}]),

# ============================================================ PART 2: THE WORLD LEVEL
F("rules", 1, "The Rules Written for Every Country",
  "Three United Nations treaties decide which drugs are banned everywhere. The bodies that run them can define a crime but cannot punish anyone.",
  """The market of the last chapter exists in spite of a single set of rules. Almost every government has signed three United Nations treaties that list the banned drugs and require each country to make trading in them a crime. This is the top of the system: every national drug law, every police raid and every prescription for a strong painkiller sits beneath it. The chapter covers what the treaties require, the bodies that run them, the medicines the same treaties are supposed to make available, and the votes that show governments no longer agree.""",
  "", "Three treaties bind almost every country to the same banned list. The bodies that run them have no power to punish, have failed to get pain medicines to most of the world, and no longer agree.",
  [
   S("Three Treaties and Their Lists", """
There are three. The Single Convention on Narcotic Drugs of 1961 covers drugs from plants, such as opium, coca and cannabis, and the medicines made from them. A convention of 1971 added drugs made in laboratories, such as amphetamines and LSD. A convention of 1988 required every country to make drug trafficking and the laundering of its profits crimes, and to hand suspects over to one another. More than 180 countries have joined each one.

The treaties sort drugs into lists called schedules. A drug in the strictest list may be made, sold and held only for medicine and research. Any other trade in it must be a crime under national law.

The lists change slowly. Cannabis and the coca leaf were placed among the most strictly controlled drugs in 1961. In 2026 the World Health Organization finished a new scientific review of the coca leaf, which peoples of the Andes have chewed for thousands of years, and recommended leaving it where it was.
""", p="Vienna", y="1961 to 2026", at="Vienna", z=2.4, pins=[("Vienna", "Vienna: United Nations drug bodies")], src=WHOCOCA),
   S("Who Runs Them, and Who Pays for It", """
Four bodies share the work. The Commission on Narcotic Drugs, a meeting of 53 governments, votes on which drug goes into which list. The World Health Organization, in Geneva, gives the scientific advice for those votes. The International Narcotics Control Board, a panel of 13 members, checks whether each country keeps to the treaties and names those it thinks do not. The United Nations Office on Drugs and Crime is the staff: it counts drug use, trains police and customs officers and runs projects.

None of them can arrest anyone or fine a government. Their power is to define what is legal and to report on who keeps to it.

The drug office's money comes mostly as gifts. About 95 per cent of its funding is voluntary, given by governments and other donors, and nearly all of it is tied to projects the donor chose. What the office studies and builds therefore follows what its largest donors want.
""", p="Vienna and Geneva", y="Today", at="Vienna", z=2.6, pins=["Vienna", "Geneva"], pl=["cnd", "incb", "unodc", "who"], ex=["unodc95"], src=UNODCDON),
   S("The Medicines the Treaties Were Meant to Supply", """
The treaties have a second purpose that gets far less attention. They require countries to make controlled drugs available for medicine. Morphine and codeine come from the opium poppy, and methadone and fentanyl are on the lists too. Each country must estimate its medical needs every year for the International Narcotics Control Board and may not import more.

For most of the world this half of the system has failed. The Board estimates that 92 per cent of the world's morphine is used in rich countries holding 17 per cent of the world's people, and that 75 per cent of the world's population has limited or no access to proper pain relief. The World Health Organization reported in 2023 that typical morphine use is between 5 and 63 times higher in high-income countries than in lower-income ones, and that the amounts do not follow medical need.

Both bodies name strict national rules among the causes. Where licences, special forms and the fear of prosecution surround these medicines, doctors stop prescribing them and pharmacies stop stocking them, and patients with cancer and other painful illnesses go without.
""", y="Today", ex=["incb92"], src=INCBPAIN),
   S("The Agreement Has Broken", """
For decades the Commission decided everything by consensus, which let the strictest governments block any change. That has ended. In December 2020 it voted 27 to 25 to move cannabis out of the strictest list. In 2024 it adopted, by vote, its first resolution naming harm reduction, which means keeping people who use drugs alive and healthy without requiring them to stop. In March 2025, over the objection of the United States, it voted to appoint 19 independent experts to review the whole system before 2029.

Some governments have gone further and allowed cannabis to be sold for pleasure, which the 1961 convention does not permit. A later chapter maps them. No penalty followed, because the treaties have none.
""", p="Vienna", y="2020 to 2026", at="Vienna", z=2.4, pins=[("Vienna", "Vienna: the Commission on Narcotic Drugs")], pl=["cnd"], ex=["cnd2020", "res686"], src=PANEL),
  ],
  src=[{"t": "WHO on the coca leaf review (2026)", "u": WHOCOCA}, {"t": "UNODC, funding and partners", "u": UNODCDON}, {"t": "INCB on access to controlled medicines (2021)", "u": INCBPAIN},
       {"t": "WHO, Left behind in pain (2023)", "u": WHOPAIN}, {"t": "UN News on the 2020 cannabis vote", "u": CND2020}, {"t": "UNODC on the expert panel for the 2029 review", "u": PANEL}, {"t": "UNODC, World Drug Report 2026, cannabis legislation", "u": WDRCAN}]),

F("enforcer", 1, "One Country Enforces the Rest",
  "The treaties have no police. The United States fills the gap with its own grades, agents, sanctions, courts, aid and, since 2025, military force.",
  """The bodies in Vienna can define a crime but cannot punish one. Between countries, the punishment is supplied by a single government. For forty years the United States, which also has one of the largest drug markets in the world, has graded other governments, posted drug agents in their capitals, frozen the money of foreigners it names and tried foreign officials in its own courts. Since 2025 it has also used its armed forces. Nothing in the treaties gives one member these powers. They rest on the size of the American economy and the reach of the dollar, through which most world trade is paid. This chapter sets out the tools and how they are used, because that use decides a large part of whose drug crimes are prosecuted anywhere.""",
  "", "The United States enforces the world's drug rules with grades, agents, sanctions, courts, aid and force, and applies them according to its foreign policy.",
  [
   S("The Yearly Report Card", """
Since 1986 American law has required the President to name, every September, the countries that are major producers of illegal drugs or major routes for them. The list for the year ahead, sent to Congress in September 2026, names 23 countries, all of them in the Americas and Asia.

Within the list the President marks any country judged to have "failed demonstrably" to fight drugs. A marked country can lose most American aid, and American officials must vote against its loans at the World Bank and other lenders. Four were marked: Afghanistan, Bolivia, Myanmar and Colombia.

The United States is not on the list and by its design cannot be. The list covers the countries that grow and carry drugs, not the countries that buy them.
""", y="Fiscal year 2027", data="maj", ex=["majors27"], src=MAJORS27),
   S("Agents, Sanctions, Courts and Aid", """
<b>Agents.</b> The Drug Enforcement Administration is an American police force with offices abroad; a review in 2023 counted 93 of them in 69 countries. Its agents work with local police, run informants and choose targets.

<b>Sanctions.</b> A 1999 law lets the American Treasury name any foreigner as a drug kingpin. Every bank that deals in dollars must then freeze that person's money, which cuts them off from banking almost everywhere. No trial is needed.

<b>Courts.</b> American law claims the right to try anyone, anywhere, who conspires to send drugs to the United States. Ministers, generals and heads of state have been tried in New York and Florida.

<b>Aid.</b> Harm Reduction International found that 30 donor governments, led by the United States and the European Union, spent 974 million dollars of foreign aid on drug control from 2012 to 2021, at least 70 million of it in countries that execute people for drug offences.
""", p="Washington and New York", y="Today", at="Washington", z=3.0, pins=["Washington", "New York"], pl=["dea", "ofac", "sdny", "inl"], ex=["hriaid"], src=HRIAIDN),
   S("From Police Work to Force", """
In February 2025 the United States listed eight Latin American crime groups as foreign terrorist organisations, a label once kept for groups such as al-Qaeda. That opened the way to military force. From September 2025 American forces destroyed small boats in the Caribbean and the Pacific that they said were carrying drugs. By August 2026 the count was 67 strikes and 223 people killed. Nobody aboard was charged or tried, and few of the dead have been named.

On 3 January 2026 American forces seized the President of Venezuela, Nicolás Maduro, in Caracas. He had been indicted in New York in 2020 on cocaine charges, has pleaded not guilty and is due to stand trial on 1 June 2027. A month before the seizure, the American President had pardoned a former President of Honduras whom a New York jury had convicted of protecting about 400 tons of cocaine.

Because one government holds the tools, its foreign policy decides which officials anywhere face a drug charge and which do not.
""", p="The Caribbean and the Pacific", y="2025 and 2026", at=(-80, 12), z=2.4, pins=[("Caracas", "Caracas"), ("Tegucigalpa", "Tegucigalpa")], ex=["boats223", "maduro", "joh"], src=BOATSAJ),
  ],
  src=[{"t": "The White House, 2027 Majors List", "u": MAJORS27}, {"t": "Harm Reduction International, Aid for the War on Drugs (2023)", "u": HRIAID}, {"t": "Al Jazeera on the maritime strikes (2026)", "u": BOATSAJ},
       {"t": "JURIST on the Maduro trial date (2026)", "u": MADURO}, {"t": "NPR on the Hernández pardon (2025)", "u": JOH}]),

# ============================================================ PART 3: THE NATIONAL LEVEL
F("punish", 2, "From the Gallows to the Clinic",
  "The treaties require every country to punish drug trading but leave the punishment to each country. The answers run from execution to a referral for treatment.",
  """The world-level rules and their enforcer set the outer limits. Inside them each government writes its own drug law, and this is where the rules people actually live under are made. The treaties require trading to be a crime, but they do not say how heavy the penalty must be, and they leave room to treat personal use as a health matter. National answers differ more than in almost any other area of law. This chapter starts with how many people pass through police stations, courts and prisons, then maps each kind of national law in turn: the death penalty, detention without trial, possession as a crime or not, and legal sale.""",
  "", "Millions of people a year come before police and courts, most for using or holding a drug. National laws run from execution and detention without trial to decriminalisation and legal sale.",
  [
   S("Arrested, Convicted, Imprisoned", """
The UN's report of 2026 gives the size of the national systems. In 2024 about 5.9 million people around the world came into formal contact with police and courts for drug offences. About two-thirds of them were there for using a drug or holding it for their own use. About 3.7 million were prosecuted and 2.2 million convicted.

Many end up in prison. Penal Reform International estimated in 2022 that 2.2 million of the world's 11.5 million prisoners were held for drug offences, about one in five, and that 470,000 of them were there for possession alone. Between 440,000 and 500,000 more people were held in compulsory centres in East and Southeast Asia without trial.

The same pattern holds across very different countries. The people caught are those who carry the product in public: users, street sellers and couriers. Those who own the shipments or hold the profits are seldom within reach of an arrest.
""", y="2022 and 2024", ex=["wdrcj", "pri22"], pl=["unodc", "pri"], src=WDR26F),
   S("The Death Penalty", """
The harshest national answer is execution. 36 countries keep the death penalty for drug offences, according to the monitoring group Harm Reduction International.

In 2025 it confirmed 1,212 executions for drugs: at least 955 in Iran, 240 in Saudi Arabia, 15 in Singapore and 2 in Kuwait. China, Vietnam and North Korea are believed to execute people for drugs and publish no figures. Drug cases made up 46 per cent of all executions confirmed in the world that year, and the total was the highest since the group began counting in 2007.

The map shades every country the report lists, by how often it uses the penalty.
""", y="2025", at=(60, 22), data="dp", ex=["hri1212"], src=HRI),
   S("Detention Without Trial", """
In seven countries of East and Southeast Asia, Cambodia, China, Laos, Malaysia, the Philippines, Thailand and Vietnam, people who use drugs, or are suspected of it, can be locked in compulsory centres described as treatment. They are usually sent there by police or officials rather than by a court.

A report by the UN drug office and UNAIDS in 2022 counted at least 886 such centres in the seven countries at the end of 2018, holding between 440,000 and 500,000 people each year. The number of people held stayed the same or rose in most of the seven from 2012 to 2018.

A joint statement by UN agencies in June 2020 again called for the centres to be closed and replaced with voluntary treatment in the community. The map shades the seven countries.
""", y="2012 to 2022", at=(112, 14), data="cdet", src=CDET),
   S("Possession: A Crime in Most Countries", """
In most of the world, having a drug for personal use is a crime. A conviction can bring a criminal record, a fine or prison, and some countries fix the sentence by law according to the weight of the drug. From 1986 a person in the United States caught with 5 grams of crack cocaine to sell faced at least five years in federal prison, whatever the circumstances.

A smaller group of countries has stopped treating possession for personal use as a crime, which is called decriminalisation. A person caught may be fined, warned or sent to health services, but gets no criminal record. Selling remains a crime. The most complete survey, by the London charity Release in 2016, found it in 23 countries, from Portugal, Spain and the Czech Republic to Mexico, Colombia and Uruguay, and in some states or territories of the United States and Australia. Some cover all drugs and some cannabis only. In Germany and the Netherlands it rests on police and prosecutors choosing not to charge rather than on the law. By a count in 2020 the total had reached about 30 countries.

The map shades every country in that survey by what it covers, and every other country as one where the survey found possession still a crime.
""", y="2016", at=(-35, 12), data="decrim", src=RELEASE16),
   S("Legal Sale", """
At the far end of the range, a few governments have made cannabis legal for adults, which the 1961 convention does not permit.

Two countries allow it to be sold nationwide: Uruguay since 2013, through licensed pharmacies and clubs under state control, and Canada since 2018, through licensed private companies. In the United States federal law still bans it, but as of December 2025 the UN counted 28 American jurisdictions with legal sale. A third group lets adults grow it and hold it with no shops: Malta since 2021, Luxembourg since 2023, Germany since 2024, where non-profit clubs may also grow it for their members, and South Africa, where a court ruling of 2018 made private use and growing legal.

No country allows cocaine, heroin or methamphetamine to be sold for pleasure. The map shades each country by the kind of legal access it allows.
""", y="2013 to 2025", at=(-35, 22), data="canlegal", src=WDRCAN),
  ],
  src=[{"t": "Release, A Quiet Revolution: Drug Decriminalisation Across the Globe (2016)", "u": RELEASE16}, {"t": "IDPC and partners on decriminalisation across the world (2020)", "u": DECRIM}, {"t": "Harm Reduction International, The Death Penalty for Drug Offences: Global Overview 2025", "u": HRIPDF},
       {"t": "UNODC and UNAIDS, Compulsory drug treatment and rehabilitation in East and Southeast Asia (2022)", "u": CDET}, {"t": "EUDA, Cannabis laws in Europe", "u": EUDACAN}, {"t": "UNODC, World Drug Report 2026, cannabis legislation", "u": WDRCAN},
       {"t": "UNODC, World Drug Report 2026, key findings", "u": WDR26F}, {"t": "Penal Reform International, Global Prison Trends 2022", "u": PRI}]),

F("state", 2, "When the State Takes Part",
  "In 80 of the world's 193 countries, experts give officials inside the government a high score for taking part in organised crime. Courts have convicted officials at every rank.",
  """A national law is only as good as the officials who apply it, and the margin described in the first chapter gives the trade a great deal to offer them. The higher the price of the product, the more a trafficking group can pay a customs officer, a police chief, a judge or a minister. Here the second question, who profits, reaches inside government. This chapter measures how far that has gone in every country, sets out what courts have proved about officials and companies, and ends with the defences each country has against it.""",
  "", "Officials inside the state are the most widespread kind of criminal actor worldwide. Courts have convicted them at every rank, and the defences are weakest where the trade is largest.",
  [
   S("Officials Inside the Trade", """
A research institute in Geneva, the Global Initiative Against Transnational Organized Crime, scores every member state of the United Nations on organised crime. Its 2025 index asked experts which kind of criminal actor does the most damage in each country: mafia-style groups, loose networks, foreign groups, private companies, or people inside the government itself. Across the world, people inside the government came first.

The index calls them state-embedded actors: officials, police officers, soldiers and politicians who use public office to run or protect crime. The map shades each country by that score, from 1 to 10. Eighty of the 193 countries score 7.5 or more. The score covers all organised crime, of which the drug trade is the largest part.
""", y="2025", data="sea", ex=["gitoc66"], src=GITOCPR),
   S("Where Open Officials Meet a Large Market", """
Officials willing to sell protection matter most where there is a large drug trade to buy it. This map combines two scores from the same index: the score for officials inside organised crime, and the largest of the four drug-market scores from the first chapter. The two are multiplied and the square root taken, so a country scores high only if it is high on both.

Syria, Iran, Myanmar, Lebanon and Afghanistan score highest. A country with corrupt officials but little drug trade scores low, and so does a large drug market inside a state whose officials are hard to buy.

The combined score is a calculation made from the index, not a figure the index itself publishes. The scores were assessed for 2024, before the Syrian government fell in December of that year.
""", y="2025", data="exp", src=GITOCREP),
   S("What the Courts Have Proved", """
Scores are expert judgments. Court records are firmer evidence, and the diamonds on the map hold %(ncase)d of them: convictions, indictments, sanctions listings, settlements and official inquiries, with a few allegations that were not proved and are marked as such.

%(noff)d concern public officials in %(noffc)d countries. By rank, %(b_exec)d were heads of state or their close family, %(b_cabinet)d were ministers or heads of security services, %(b_court)d were judges or prosecutors, %(b_elected)d held elected office and %(b_enforce)d were police, customs or military officers. The officials most often convicted are those appointed to fight drugs, such as security ministers and the heads of anti-drug police, because their posts carry what the trade most needs to know: where the raids will be, who the informants are and which shipments have been noticed.

%(nfirm)d concern companies in %(nfirmc)d countries: banks and money transfer firms first, then traders in gold and other commodities, shipping and freight, cryptocurrency services, lawyers and company agents, chemical suppliers, drug makers and distributors, casinos, and makers of encrypted phones.

The record is uneven. A case exists only where a prosecutor was free to bring one, so the countries with the highest scores often have the fewest cases.
""", y="1989 to 2026", ex=["@cases", "@firms"], src=GITOCREP),
   S("The Defences", """
The index also scores resilience: honest courts, police that answer to the law, laws against money laundering that are used, a free press, and citizens' groups able to speak. Here a high score is good.

The map is close to the reverse of the last one. Myanmar and Afghanistan score 1.5 and North Korea 1.6; Finland, Liechtenstein, Denmark and Iceland are at the top. In 2025 the institute found that 66 countries, a third of the world, combine high criminality with low resilience, up from 57 two years before.

A high score is no guarantee. Several of the best-scoring countries in Europe hold the ports through which most of the continent's cocaine arrives, and their courts have convicted dock workers, customs staff and police officers for helping it through.
""", y="2025", data="res", src=GITOCREP),
  ],
  src=[{"t": "Global Initiative Against Transnational Organized Crime, Global Organized Crime Index 2025", "u": GITOCREP}, {"t": "GI-TOC, press release on the 2025 index", "u": GITOCPR}]),

# ============================================================ PART 4: THE BUSINESS ACROSS EVERY LEVEL
F("markets", 3, "Four Products, Four Maps",
  "Cocaine, plant opioids, laboratory drugs and cannabis each have their own growing areas, routes and buyers. Pressure on one route has always moved the trade to another.",
  """Up to here the story has followed the rules down from the world level to the national one. The trade itself runs across all of those levels at once: a crop grown under one country's law is refined under a second, shipped through a third and sold under a fourth. This part of the map follows the business across them. The first chapter maps the four main products one by one, using the same expert index as the last chapter, which scores how large and harmful each drug market is in every country. A high score means a country is deeply involved as grower, maker, route or buyer, without saying which.""",
  "", "Each product has its own geography. Enforcement has moved routes and sources from country to country without reducing supply, and laboratory drugs are taking over from plants.",
  [
   S("Cocaine", """
All of the world's coca grows in three countries: Colombia, Peru and Bolivia. The 4,100 tons of cocaine made in 2024 left by three main roads: north through Central America and Mexico to the United States; across the Atlantic in shipping containers to the ports of Europe; and to West Africa, from where part continues north to Europe.

Each road was shaped by enforcement. When patrols closed the Caribbean in the 1980s, the trade moved overland through Mexico. When Colombian ports were watched more closely, exports moved to Ecuador and Brazil. Researchers call this the balloon effect: squeeze one part and another swells.

South America now accounts for 64 per cent of the world's cocaine seizures, the highest share since 1984. More is being caught near the source, and more is reaching buyers anyway.
""", y="2024", data="coc", ex=["coca4100"], src=WDR26HL),
   S("Heroin and the Opioids Replacing It", """
Heroin is made from the opium poppy. For twenty years most of it came from Afghanistan and travelled west through Iran and Turkey to Europe, or south to the sea through Pakistan. Since the Afghan ban of 2022, Myanmar has been the largest grower, in border areas held by armed groups.

The buyers did not disappear with the Afghan supply. In Europe and North America sellers have been replacing heroin with synthetic opioids made in laboratories. Fentanyl, about fifty times stronger than heroin, already dominated the North American market. A newer family, the nitazenes, some of them stronger again, has been found in 37 countries since 2019, and in the United Kingdom nitazenes were linked to about 750 deaths between June 2023 and August 2025.

The score on this map is for heroin, the plant-based opioid. Much of the danger has moved to the laboratory drugs of the next slide.
""", y="2019 to 2025", data="her", src=WDR26HL),
   S("Laboratory Drugs", """
Methamphetamine, fentanyl, ecstasy and captagon need no farm, only chemicals, equipment and a building. They can be made wherever officials will not look, and they move the trade away from the one thing enforcement could see from the air: a field.

Most of Asia's methamphetamine is made in Shan State in Myanmar, in territory held by armed groups. Mexican laboratories make methamphetamine and fentanyl for North America from chemicals bought abroad, mostly from China and India. Much of Europe's amphetamine and ecstasy comes from laboratories in the Netherlands and Belgium. In West Africa a smoked mixture called kush, made with synthetic chemicals, spread so fast that the region accounted for 70 per cent of the world's seizures of synthetic cannabinoids from 2020 to 2024.

Captagon, an amphetamine pill sold across the Middle East, shows how much a laboratory trade can depend on a state. It was made mostly in Syria under the protection of the army. After the government fell in December 2024, 16 large laboratories were dismantled and the price of a pill in Lebanon more than doubled.
""", y="2020 to 2025", data="syn", src=WDR26HL),
   S("Cannabis", """
Coca and the opium poppy grow well only in certain places. Cannabis can be grown almost anywhere, indoors or out, so it is the most widely produced of the four and most regions grow much of their own.

It is also the product whose legal status is changing fastest, and the legal and illegal markets now overlap. Between 2015 and 2024, 57 countries and territories outside North America named that region as a source of the cannabis they seized, against 11 in the decade before.

With 256 million users, cannabis accounts for most of the people counted as drug users anywhere. The score on this map is for the illegal market only, including in countries that also have legal shops.
""", y="2015 to 2024", data="can", src=WDR26UN),
  ],
  src=[{"t": "UNODC, World Drug Report 2026, highlights", "u": WDR26HL}, {"t": "UN News on the World Drug Report 2026", "u": WDR26UN}, {"t": "UNODC, World Drug Report 2026, key findings", "u": WDR26F},
       {"t": "Global Initiative Against Transnational Organized Crime, Global Organized Crime Index 2025", "u": GITOCREP}]),

F("groups", 3, "Who Runs the Trade",
  "More than a thousand named criminal groups handle the product between the farm and the street. Removing their leaders and closing their routes has not shrunk the trade.",
  """The four markets are worked by organisations, and they are the part of the system that films and news reports show most. They are also the part most easily replaced. They answer to no treaty and no parliament, yet they depend on every level above them: on the ban for their margin and on officials for their protection. This chapter describes the kinds of group involved, how the trade pays for wars, and what has happened each time governments have removed a group's leaders or closed its route.""",
  "", "Many kinds of group run the trade, armed movements live on it, and each leader removed or route closed has been replaced, usually with more violence.",
  [
   S("Many Kinds of Group", """
The small dots on the map are %(ndots)s criminal groups, cells and factions named in official and research reports, each placed where it is most associated. The thin lines are trafficking routes.

They fall into a few kinds. <b>Cartels</b>, as in Mexico and Colombia, control a product from laboratory to border. <b>Mafias</b>, such as Italy's 'Ndrangheta, the Chinese triads and Japan's yakuza, are long-lasting societies with rules of membership that broker drugs among many other businesses. <b>Prison-born groups</b>, such as Brazil's First Capital Command, began among inmates and now run exports through ports. <b>Armed movements</b> tax the crop to pay for a war. <b>Street gangs</b> sell to the user and <b>port crews</b> pull loads out of containers. Some networks are made up of police officers and officials.

A group appears here because an official body or a research institute has named it. That is not evidence about any one person.
""", y="Today", rings=1, pl=["sinaloa", "cjng", "cdg", "ndrangheta", "camorra", "yamaguchi", "pcc", "wa"], src=GITOCREP),
   S("Drugs Pay for Wars", """
In 2018 the world police body Interpol and two research institutes added up the income of the armed groups in the world's conflicts. Drugs supplied 28 per cent of it. Only the illegal taking of natural resources, such as gold, timber and oil, supplied more, at 38 per cent.

The pattern holds wherever drug crops grow in contested land. Rebels, militias and units of government forces have taxed or run coca in Colombia, opium in Afghanistan and Myanmar, and methamphetamine in Myanmar's borderlands.

An illegal crop can be taxed by whoever holds the land with weapons. A legal crop sold at ordinary prices leaves far less to take.
""", y="2018", add={"Colombia": 0, "Afghanistan": 0, "Myanmar": 0}, ex=["atlas28"], pl=["interpol"], src=ATLAS),
   S("Removing Bosses, Closing Roads", """
For decades the main method of enforcement has been to capture or kill the leaders of trafficking groups and to block their routes. Both succeed on their own terms and fail on the larger one.

When a leader is removed, the next level down fights over the business and the group splits. Mexico had a handful of large cartels in 2006, when its government sent the army against them, and has dozens of armed groups now; more than 460,000 people have been killed there since. When a route is blocked, the product takes another, and the bribery and violence move with it to a country that had been spared.

Through all of this the volume of drugs has kept rising, because the demand and the margin that the ban creates were left in place.
""", y="2006 to 2026", add={"Mexico": 0}, ex=["mexico460"], src=CFR),
  ],
  src=[{"t": "Interpol, RHIPTO and GI-TOC, World Atlas of Illicit Flows (2018)", "u": ATLAS}, {"t": "Council on Foreign Relations, Mexico's Long War", "u": CFR}]),

F("money", 3, "The Legal Economy's Share",
  "Banks, money transmitters, gold dealers, lawyers, chemical makers, shipping lines and drug companies all appear in the record. Their penalties have been fines.",
  """A trafficking group can grow, cook and carry its product, but it cannot turn street cash into property, or buy industrial chemicals and ocean freight, without the legal economy. That economy takes a fee at each step, and it is the clearest answer to the question of who profits besides the traffickers. This chapter covers how drug money is made to look clean, how the banks that handled it were treated, and the legal suppliers whose products become drugs or carry them.""",
  "", "Underground bankers, casinos, gold dealers and company agents clean the money, banks have moved it and paid fines, and legal chemical, shipping and drug companies supply the trade.",
  [
   S("Making the Money Look Clean", """
Cash from street sales is of little use in large amounts until it seems to have an honest source. Making it so is called money laundering, and a whole service trade sells it.

The money is first moved: through banks and money transfer firms or, more and more, through underground bankers who never send money across a border at all. They pay the trafficker in one country and collect from a different customer in another. The American Treasury reported in 2025 that banks had flagged about 312 billion dollars of suspected dealings with Chinese underground networks of this kind from 2020 to 2024. The money is then given a story, such as winnings from a casino, payment for gold or profit from a business. Finally it comes to rest in property, companies and shares, often through firms set up by lawyers and company agents so that the true owner's name appears nowhere.

Cryptocurrency does each of these jobs faster. Binance, the largest exchange for it, pleaded guilty in the United States in 2023 to running without proper controls against money laundering and paid 4.3 billion dollars.
""", y="2020 to 2025", ex=["fincen312", "@firm:finance", "@firm:crypto", "@firm:gambling", "@firm:professional", "@firm:commodities"], pl=["fincen", "fatf"], src=FINCEN),
   S("Banks: Fines, Not Prison", """
The largest bank cases follow one pattern. Wachovia, then the fourth-largest bank in the United States, failed to check 378.4 billion dollars from Mexican currency exchanges and paid 160 million in 2010. HSBC admitted in 2012 that Mexican and Colombian cartels had moved at least 881 million dollars through its American arm and paid 1.92 billion. In 2024 TD Bank became the first American bank to plead guilty to conspiring to launder money, after criminal networks moved more than 670 million dollars through it, and paid 3.09 billion.

In each case the bank paid out of its profits and no senior executive went to prison. A committee of the United States Congress found that prosecutors who wanted to charge HSBC with a crime were overruled by superiors who feared that convicting so large a bank could shake the financial system.

A courier carrying a few kilograms faces years in prison. The institutions that move the profits of thousands of such loads have been treated as too important to punish in the same way.
""", p="New York, Charlotte and London", y="2010 to 2024", at=(-40, 42), z=2.0, pins=["New York", "Charlotte", "London"], pl=["hsbc", "wachovia", "td"], ex=["wachovia", "hsbc", "tdbank", "holder"], src=TBTJ),
   S("Chemicals, Containers and Pills", """
Laboratory drugs are made from industrial chemicals, called precursors, which legal factories produce in bulk for medicines, dyes and pesticides. Most of those used for North American fentanyl come from China and India. American prosecutors have charged chemical companies there since 2023, but when one chemical is banned, makers switch to another that is still legal. Most of the finished product crosses oceans inside ordinary shipping containers, of which customs can open only a small share.

In the United States the legal drug industry started an epidemic itself. Overdose deaths began rising in the late 1990s with prescription painkillers such as OxyContin, made by Purdue Pharma and supplied by the largest drug distributors. Purdue pleaded guilty to federal crimes in 2020, the consulting firm McKinsey paid 650 million dollars in 2024 over its advice to Purdue, and the distributors paid settlements. As the pills became harder to get, many users moved to heroin and then fentanyl. Yearly overdose deaths were about 110,000 in 2023 and fell to about 70,000 in 2025.
""", y="1999 to 2025", add={"China": 0, "India": 0, "United States": 0}, pl=["purdue", "mck", "mckesson", "cardinal", "cencora"], ex=["purdue", "mckinsey", "cdc", "@firm:chemicals", "@firm:pharma", "@firm:shipping", "@firm:comms"], src=PURDUE),
  ],
  src=[{"t": "FinCEN, advisory on Chinese money laundering networks (2025)", "u": FINCEN}, {"t": "US Department of Justice, Binance resolution (2023)", "u": BINANCE}, {"t": "US House Committee on Financial Services, Too Big to Jail (2016)", "u": TBTJ},
       {"t": "US Department of Justice, TD Bank guilty plea (2024)", "u": TD}, {"t": "US Department of Justice, Purdue resolution (2020)", "u": PURDUE}, {"t": "US Centers for Disease Control and Prevention, overdose deaths in 2025", "u": CDC25}]),

# ============================================================ PART 5: THE LOCAL LEVEL
F("regions", 4, "Growing Regions and Gateways",
  "Below the national level, the trade gathers in a few kinds of place: remote farming regions, ports and border crossings. The law can also change from one state or province to the next.",
  """The business crosses borders, but it touches the ground in particular places. Below national governments are the regions, provinces and states, and the drug trade concentrates in three kinds of them. Each product starts in a small number of farming or manufacturing areas, passes through a small number of gateways, and is sold under laws that in some countries differ from one state or province to the next. This chapter looks at each of the three, and at who pays in each.""",
  "", "Farmers in remote regions get about one per cent and bear the eradication, ports and border towns get the bribery and violence, and the law can differ across a state line.",
  [
   S("Where the Crops Grow", """
Coca and opium grow mainly in remote hill and forest regions far from roads, government services and courts: the Andean foothills and Amazon edge of Colombia, Peru and Bolivia, the Shan hills of Myanmar and the mountains of western Mexico. The growers are mostly smallholders on a few hectares, and for them coca or poppy is the one crop a buyer collects at the farm and pays for in cash.

Their share is small. Of the 84 billion dollars that cocaine fetched in 2009, the UN estimated that farmers received about 1 billion. They have also borne the heaviest enforcement: crops pulled up by soldiers and, in Colombia from 1994 to 2015, herbicide sprayed from aircraft over whole districts. Programmes to replace the crops with coffee or cocoa have mostly failed where there were no roads, credit or buyers.

The land pays too. A study of Honduras, Guatemala and Nicaragua estimated that drug trafficking caused 15 to 30 per cent of the forest lost there each year, much of it inside protected areas and Indigenous territories, as traffickers turned forest into cattle ranches to hold land and clean money.
""", p="Growing regions", y="1994 to 2024", at=(-82, 8), z=1.4, pins=[("Putumayo", "Coca: southern Colombia"), ("Shan State", "Opium and methamphetamine: Shan State"), ("Sinaloa", "Opium: western Mexico"), ("Olancho", "Forest loss: Honduras")], ex=["unodc84", "sesnie"], src=SESNIE),
   S("Ports and Border Crossings", """
Most of the product passes through a small number of gateways: the container ports of Ecuador, Colombia and Brazil, the ports of northern Europe and Spain, the land crossings between Mexico and the United States, and airports with direct flights from producing countries.

A gateway is where the trade most needs help from inside. The European police agency Europol reported in 2023 that criminal groups get cocaine out of European ports mainly by corrupting the people who work there: crane operators, lorry drivers, shipping clerks who can see where a container sits, and customs and police officers. Because a single container load can be worth tens of millions of dollars, a group can offer one worker many times a yearly wage to move it or to lend a pass for a few minutes.

The violence follows the trade into the cities around these gateways, as groups fight over access to the docks and crossings.
""", p="Main gateways", y="Today", pins=[("Guayaquil", "Guayaquil"), ("Santos", "Santos"), ("Antwerp", "Antwerp"), ("Rotterdam", "Rotterdam"), ("Algeciras", "Algeciras"), ("Nuevo Laredo", "Nuevo Laredo")], pl=["antwerp", "rotterdam", "guayaquil", "santos", "europol"], src=EUROPORT),
   S("One Country, Different Laws", """
Drug law is not always made at the national level. In federal countries, states or provinces can set some of the rules, and the result can be opposite laws on either side of a state line.

The United States is the largest case. Federal law still treats cannabis as an illegal drug, yet as of April 2026, 24 states and Washington, D.C. allowed adults to use it legally, and only two states, Idaho and Kansas, allowed it in no form at all. A person can buy it legally in one state and be arrested for the same amount after crossing into the next. In Australia, the capital territory lets adults grow and hold small amounts while the state around it does not.

Even where the law is the same everywhere, regions and cities differ in how hard they enforce it, and that decides in practice who is arrested.
""", p="The United States", y="2026", at=(-98, 39), z=2.6, add={"United States": 0}, src=USCANN),
  ],
  src=[{"t": "Sesnie and others, Environmental Research Letters (2017)", "u": SESNIE}, {"t": "UNODC estimate of cocaine value and farm income (2011)", "u": IFFOJP},
       {"t": "Europol, Criminal networks in EU ports (2023)", "u": EUROPORT}, {"t": "USAFacts, marijuana laws by state (2026)", "u": USCANN}]),

F("street", 4, "On the Street",
  "The trade ends with a sale to a person, and so does most enforcement. Arrests and deaths are concentrated at the bottom of the chain.",
  """At the bottom of the system is the place where a drug is sold to the person who uses it. Every level above, from the treaties in Vienna to the law of a single state, comes to bear here, and so do most of the costs. The chapter covers whom the police meet on the street, why the street supply has become more dangerous, and the local services that keep people who use drugs alive.""",
  "", "Most enforcement falls on users and street sellers, the street supply has grown stronger and less predictable, and the services that keep people alive are thin where laws are harshest.",
  [
   S("Who the Police Meet", """
Most drug enforcement happens on the street. Of the 5.9 million people who came before police and courts for drugs in 2024, about two-thirds were there for using a drug or holding it for their own use. In the United States, police made 1,558,862 drug arrests in 2019, more than for any other kind of offence, and 86.7 per cent were for possession.

The reason is practical. A user or a seller on a corner carries the evidence and is easy to find. The owner of a shipment never touches it.

A drug conviction can follow a person long after the sentence: in many countries it closes off jobs, housing and travel. Where police may keep the money they seize, the street is also a source of income for the force. American agencies took in at least 68.8 billion dollars through civil forfeiture, the seizure of property without a conviction, from 2000 to 2019.
""", y="2000 to 2024", add={"United States": 0}, ex=["fbi19", "ij688"], src=FBI19),
   S("A Supply Nobody Tests", """
A smuggler is paid by the trip, so each trip should carry as much effect in as little space as possible. Under prohibition that pressure has pushed every market towards stronger forms: coca leaf to cocaine and crack, opium to heroin, heroin to fentanyl and now to the nitazenes.

The person who buys on the street cannot know the dose. A legal medicine states its strength on the label. A pill or powder bought illegally may hold a fraction of a fatal dose or several times one, and one drug is often mixed with or replaced by another without the buyer knowing. Most overdose deaths in North America are poisonings of this kind.

Deaths fall when people are protected from the supply. In 2024 deaths involving fentanyl fell by an estimated 17 per cent in Canada and by at least a third in the United States, and the UN named wider access to naloxone, a medicine that reverses an opioid overdose, as part of the reason.
""", y="2024", add={"United States": 0, "Canada": 0, "United Kingdom": 0}, ex=["cdc"], src=WDR26HL),
   S("Keeping People Alive", """
Harm reduction services work at the most local level: a clinic, a van, a pharmacy counter. They aim to keep people who use drugs alive and free of disease, whether or not they stop.

Harm Reduction International's survey of 2024 found needle and syringe programmes in 93 countries, and opioid agonist therapy, which replaces street opioids with prescribed methadone or buprenorphine, in 94. Rooms where people can use drugs with trained staff on hand existed in 18 countries, and naloxone to take home was available in 34. In all, 108 countries supported harm reduction in their national policies.

Coverage inside those countries is often thin, and the services are scarcest where drug laws are harshest: no country in Asia has a supervised consumption room. The same survey found funding far short of need, while aid budgets continued to pay for police and prisons, as an earlier chapter showed.
""", y="2024", ex=["hri93"], pl=["hri", "idpc"], src=GSHR),
  ],
  src=[{"t": "Federal Bureau of Investigation, Crime in the United States 2019", "u": FBI19}, {"t": "Institute for Justice, Policing for Profit, 3rd edition", "u": IJ},
       {"t": "UNODC, World Drug Report 2026, highlights", "u": WDR26HL}, {"t": "Harm Reduction International, The Global State of Harm Reduction 2024", "u": GSHR}]),

# ============================================================ PART 6: WHY IT LASTS
F("stay", 5, "Why It Lasts, and the Whole in One View",
  "The system has failed by its own measures for decades. It continues because most levels above the street gain from it, and the people who pay have the least say.",
  """The story has now gone from the treaties to the street, and at each level it has asked who sets the rules, who profits and who pays. A policy whose own statistics show more drugs, more users and more deaths would normally be changed. This last chapter asks why this one has lasted, sets out what happened where governments tried something else, and puts every level in one view.""",
  "", "Most levels above the street gain from the present system. The alternatives tried range from success to reversal, and the trade is larger than when the effort to stop it began.",
  [
   S("What Each Level Gains", """
Ask what each level would lose if these drugs were sold legally under strict control, as medicines are.

<b>The trafficking group</b> would lose the price, which exists because of the ban.
<b>The corrupt official</b> would lose the bribe. Nobody pays a customs officer to ignore a legal cargo.
<b>The armed group</b> would lose a crop to tax.
<b>The bank and the launderer</b> would lose deposits and fees.
<b>The enforcement agency</b> would lose budget, seized property and purpose.
<b>The enforcing government</b> would lose a tool it uses on other countries.
<b>The politician</b> would lose a subject on which promising to be harsher has often won votes.

The users, the farmers, the prisoners, the patients without pain relief and the people of the transit countries would gain. They have the least say in Vienna or in national parliaments.
""", y="Today"),
   S("What Has Been Tried", """
Every kind of change has been tried somewhere, with results that run from success to reversal.

<b>Decriminalisation with treatment.</b> Portugal stopped prosecuting possession for personal use in 2001 and moved the money into treatment. Drug deaths, new HIV infections among people who inject and the number of people in prison for drugs all fell, and use did not rise above the European average. Selling stayed a crime, so the trade itself was untouched.
<b>Decriminalisation without treatment.</b> The American state of Oregon removed criminal penalties for possession in 2021 without first building services. Public drug use rose with the arrival of fentanyl, and the state made possession a crime again in 2024.
<b>Legal sale.</b> Uruguay sells cannabis through licensed pharmacies and clubs under state control. Canada licensed private companies, and within months tobacco and alcohol companies had put billions of dollars into growers.
<b>Total enforcement.</b> Afghanistan's government cut opium output by 95 per cent within a year by force, without compensating farmers. Growing moved to Myanmar and buyers moved to synthetic opioids.

No country has made cocaine, heroin or methamphetamine legal to buy outside medicine.
""", y="2001 to 2026", at=(-20, 25), z=1.4, add={"Portugal": 0, "Uruguay": 0, "Canada": 0, "Afghanistan": 0}, pl=["transform"], src=PORTUGAL),
   S("The Whole in One View", """
<b>The market.</b> 331 million users, record production, a value in the hundreds of billions of dollars and nearly half a million deaths a year.
<b>The world level.</b> Three treaties ban a fixed list of drugs everywhere. The bodies in Vienna that run them cannot punish. One country enforces the rules abroad by its own choices.
<b>The national level.</b> Each government sets the penalty, from death to a health referral, and millions a year pass through police stations and courts. In many countries officials inside the state take part in the trade.
<b>The business.</b> The ban turns cheap crops and chemicals into valuable goods. That margin pays armed groups, buys officials and passes through banks, which pay fines.
<b>The local level.</b> Farmers get about one per cent and bear the eradication. Ports and border towns get the bribery and violence. The street gets the arrests and a supply that can kill without warning.

After more than fifty years of effort to stop it, the trade is larger than when that effort began.
""", y="Today"),
  ],
  src=[{"t": "Transform Drug Policy Foundation on Portugal", "u": PORTUGAL}, {"t": "Global Commission on Drug Policy, War on Drugs (2011)", "u": GCDP}]),
]
