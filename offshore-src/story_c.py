# -*- coding: utf-8 -*-
"""Legally Elsewhere: parts 5 and 6 (everything else that went offshore; who pays and why it stays open) and the closing chapter."""
from common import *

FLOWS = []

# =====================================================================================  PART 5
FLOWS.append(F("flags", 4, "Flags for Sale",
 "Three small countries are the legal home of 44 per cent of the world's shipping. Their ship registers are businesses, and two of them are run from offices in Virginia.",
 """
Offshore is far older at sea than on land, and at sea it is nearly complete.

Every ship must be registered in a country, which gives it that country's flag. On the open ocean no state rules, so the law that applies on board a ship, and to its crew, its safety and its taxes, is the law of its flag. The flag country is responsible for inspecting the ship and for answering when something goes wrong.

For most of history a ship flew the flag of the country its owner came from. Then a few countries began to register any ship, from any owner, for a fee. The practice is called a <b>flag of convenience</b>, and the registers that do it are called open registers. The owner chooses the country whose tax is lowest, whose inspections are lightest and whose labour law asks least.

This matters to people who will never go to sea. About four-fifths of everything traded between countries travels by ship. And the rules that are avoided are the ones that keep ships from sinking, crews from being abandoned and oil from reaching beaches.
""",
 "The first slide maps where the world's ships are registered, which shows how complete the move offshore has been. The second explains who runs the largest registers, which shows that they are businesses based in rich countries. The third and fourth show what the arrangement costs the two groups least able to choose: the crews, and the people living on the coasts where the ships break up.",
 "Liberia, Panama and the Marshall Islands register 44 per cent of the world's shipping. A ship's flag decides which labour, safety and tax law applies to it.",
 [
  S("Where the World's Ships Are Registered", """
The map shows the share of the world's merchant fleet, measured by carrying capacity, registered under each flag at the start of 2026. The figures are from the United Nations body for trade and development.

Liberia has 17.7 per cent of the world fleet. Panama has 13.8 per cent and the Marshall Islands 12.6 per cent. Together these three countries, with about 10 million people between them, are the legal home of 44 per cent of the world's shipping.

The next largest flags are Singapore, Hong Kong, China, Malta and the Bahamas.

Now compare ownership. The largest shipowning countries in the world are Greece, China and Japan. Greek owners control more tonnage than anyone, yet the Greek flag flies on about 2 per cent of the world fleet. Most Greek-owned, German-owned and Japanese-owned ships are registered somewhere else.

The United States and Britain, the great shipping nations of the last two centuries, each have under 1 per cent.

Each ship is usually owned by its own company, which owns nothing else, so that a claim against one ship cannot reach the owner's other ships. That company is often registered in the same country as the flag.
""", y="2026", p="Every flag with a figure", data="flag", src=UNCTADFLEET, ex=["fleet"], pl=["unctad", "liscr", "iri", "panamamar"]),
  S("A Liberian Register in Virginia", """
The first open register was Panama's. In the 1920s American shipowners moved liners to the Panamanian flag so that they could serve alcohol, which American law then forbade, and found that it also freed them from American wages and inspections.

Liberia's register was created in 1948 by Edward Stettinius, who had been the United States Secretary of State three years earlier. He set it up as a private company that would share the fees with the Liberian government. The first ship was registered by a Greek owner in 1949. By 1968 Liberia had the largest fleet in the world.

The register has never been run from Liberia. It is operated by a private American company from offices in Dulles, Virginia, near Washington. During Liberia's civil war in the 1990s the register went on working, and its fees were one of the few legal sources of income for the government of Charles Taylor, who was later convicted of war crimes.

The Marshall Islands register, the third largest, was set up by the same American business in 1990. It is run from Reston, Virginia, a few miles from Dulles.

So the two flags that cover 30 per cent of world shipping are managed from offices a few miles apart in northern Virginia. The countries whose names are on the ships supply the sovereignty. Americans supply everything else.
""", reg=True, p="Monrovia, Majuro and Virginia", y="1920s to today", at=(-45, 22), z=1.9, arcs=[("Dulles", "Monrovia"), ("Reston", "Panama City")], pins=[("Monrovia", "Liberia"), ("Dulles", "Liberian register, Dulles"), ("Reston", "Marshall Islands register, Reston"), ("Panama City", "Panama"), ("Majuro", "Marshall Islands")],
    add={"Liberia": 0, "Panama": 0, "Marshall Islands": 0, "United States": 0}, src=W + "Flag_of_convenience", ex=["stettinius"], pl=["liscr", "iri", "panamamar"]),
  S("The Crew", """
A seafarer on a ship under an open register works under the labour law of a country he has probably never seen, for an owner whose name he may not know. If he is not paid, he must work out which company in which country to sue.

The International Transport Workers' Federation, the world body of transport unions, lists more than 40 flags as flags of convenience. In 2025 its inspectors boarded more than 9,000 such ships and recovered more than 45 million dollars in wages that crews were owed and had not been paid.

The worst outcome is abandonment. An owner in difficulty stops paying, stops sending food and fuel, and stops answering. The crew are left on board in a foreign port, sometimes for more than a year. They cannot leave, because leaving means giving up their claim to back pay and may break immigration law. In 2024 the federation recorded 3,133 seafarers abandoned on 312 ships, close to double the year before.

Most crews come from the Philippines, India, Indonesia, China and Russia. The flag country, which in law is responsible for them, is usually the last to act. Its register is a fee-collecting business with no ships of its own, no navy to send and, often, no office in its own capital.
""", y="2024 to 2025", p="Ports worldwide", pins=[("London", "International Transport Workers' Federation"), ("Manila", "Philippines: the largest source of crews")], add={"Philippines": 0, "India": 0, "Indonesia": 0},
    src="https://www.itfglobal.org/en/sector/seafarers/flags-of-convenience", ex=["itf", "abandon"], pl=["itf", "imo", "ilo"]),
  S("The Wreck, the Spill and the Blast", """
When a ship under an open register causes a disaster, the search for who is responsible leads through the structures in Chapter 2.

<b>The Prestige, 2002.</b> The tanker broke in two off north-west Spain and spilled about 63,000 tonnes of oil on the coasts of Spain, Portugal and France. It flew the flag of the Bahamas, was owned by a company in Liberia, was managed from Greece and was carrying oil for a Russian firm based in Switzerland. Spanish courts spent sixteen years deciding who should pay.

<b>The Deepwater Horizon, 2010.</b> The drilling rig that exploded in the Gulf of Mexico, killing eleven workers and causing the largest oil spill in American waters, was registered in the Marshall Islands. Its owner, Transocean, had moved its own legal home from the United States to the Cayman Islands and then to Switzerland. After the explosion Transocean asked an American court to limit its total liability to 26.7 million dollars, citing a law of 1851.

<b>The Rhosus, 2013 to 2020.</b> The cargo ship that carried 2,750 tonnes of ammonium nitrate to Beirut flew the flag of Moldova, a country with no coast. Its owner abandoned it, and the crew, in the port. The cargo was stored there for six years. In August 2020 it exploded and killed 218 people.
""", p="Spain, the Gulf of Mexico and Beirut", y="2002 to 2020", at=(-30, 35), z=1.9, pins=[("Galicia", "Prestige, 2002"), ("Macondo", "Deepwater Horizon, 2010"), ("Beirut", "Beirut, 2020"), ("Nassau", "Flag: Bahamas"), ("Majuro", "Flag: Marshall Islands"), ("Chisinau", "Flag: Moldova")],
    add={"Spain": 0, "Lebanon": 0, "United States": 0}, src=W + "Prestige_oil_spill", ex=["prestige", "deepwater", "rhosus"], pl=["transocean", "bp", "imo"]),
 ],
 src=[{"t": "UNCTAD, Merchant fleet by flag of registration and by type of ship, annual", "u": UNCTADFLEET}, {"t": "Wikipedia, Flag of convenience", "u": W + "Flag_of_convenience"},
      {"t": "International Transport Workers' Federation, Flags of convenience", "u": "https://www.itfglobal.org/en/sector/seafarers/flags-of-convenience"}],
 dg=["shipowner", "flag", "registry", "patron", "liability", "worker"]))

FLOWS.append(F("gamble", 4, "Bets, Coins and Clicks",
 "A website can be licensed anywhere. Online casinos, coin exchanges and the sales of the largest shops on earth are booked in places chosen for their rules.",
 """
The internet removed the last tie between a business and a place. A casino once needed a building, and the building was in a country that could license it, tax it or ban it. A website needs a server and a licence, and both can be anywhere.

Three trades moved offshore almost as soon as they went online.

Gambling moved first. A country may ban online betting, or tax it heavily and limit how it is advertised. A site licensed on a Caribbean island accepts the same country's gamblers anyway.

Digital coins came next. An exchange where people buy and sell them does what a bank and a stock exchange do, and would normally need the licences of both. Most of the large exchanges were set up where neither was required.

The third is ordinary shopping. When a buyer in France orders from a large website, the seller named on the invoice may be a company in Luxembourg or Ireland, and that is where the sale is taxed.

In each case the customer is at home, with a phone. Only the business is elsewhere, and so are the protections the customer would have had.
""",
 "The first slide shows how a handful of small places came to license gambling for the world, and what the gambler loses by it. The second shows what happened when coin exchanges holding billions of customers' money were supervised by no one. The third shows the same placing of sales, and of famous people's earnings, by firms and individuals every reader will know.",
 "Online gambling sites, coin exchanges and the sales of large internet firms are licensed or booked in places chosen for light rules and low tax.",
 [
  S("The Betting Islands", """
In 1994 Antigua and Barbuda, a Caribbean country of about 100,000 people, passed a law allowing companies to run betting businesses from the island for customers abroad. Within a few years it hosted more than a hundred gambling businesses, most of them aimed at Americans, for whom online betting was illegal.

Others followed. Curaçao, a Dutch island, gave four private firms the right to issue licences of their own, and they have issued them to thousands of sites, many of which take bets in digital coins from countries where gambling is banned. The Kahnawake territory in Canada, Gibraltar, the Isle of Man, Alderney and Malta built the same industry. Online gambling now accounts for about a tenth of Malta's economy.

Britain's largest bookmakers moved their internet arms to Gibraltar in the 2000s to escape British betting duty. It took Britain until 2014 to tax bets by where the gambler is.

In the Philippines, offshore gambling firms serving customers in China were licensed from 2016. Police raids on their compounds found workers held against their will and forced to run online frauds. The government banned the whole industry in 2024.

A gambler who is cheated by a site licensed offshore, or who cannot stop, has no regulator in his own country to turn to. The limits his country places on gambling do not apply.
""", p="Antigua, Curaçao, Gibraltar, Malta, the Isle of Man and the Philippines", y="1994 to 2024", at=(-20, 30), z=1.9, pins=[("St John's", "Antigua, 1994"), ("Willemstad", "Curaçao"), ("Gibraltar", "Gibraltar"), ("Valletta", "Malta"), ("Douglas", "Isle of Man"), ("Manila", "Philippines, banned 2024")],
    add={"Antigua and Barbuda": 0, "Malta": 0, "Philippines": 0}, src=W + "Online_gambling", ex=["antiguabet", "pogo"], pl=["mga", "curacaogcb", "pagcor"]),
  S("The Coin Exchanges", """
An exchange for digital coins holds its customers' money and coins for them, as a bank does. Most of the largest were founded outside the reach of any bank regulator.

<b>FTX</b> moved its head office to the Bahamas in 2021. The Bahamas had passed a law for coin businesses the year before and had few staff to enforce it. FTX collapsed in November 2022. About 8 billion dollars of customers' money was missing: it had been lent to a trading firm owned by the exchange's founder. He was sentenced to 25 years in prison by an American court.

<b>Binance</b>, the largest exchange in the world, said for years that it had no head office at all. Its holding company was in the Cayman Islands. In 2023 it pleaded guilty in the United States to breaking the laws against money laundering and sanctions, having processed payments for criminal groups and for users in Iran, and paid 4.3 billion dollars.

<b>Tether</b> issues the most used digital dollar. Each coin is meant to be backed by a real dollar held in reserve. The company was registered in the British Virgin Islands and moved to El Salvador in 2025. It holds more United States government debt than most countries do, and for most of its history it has published no full independent audit.

Several other large exchanges are registered in the Seychelles.
""", p="The Bahamas, the Cayman Islands, the British Virgin Islands and the Seychelles", y="2019 to 2025", at=(-30, 15), z=1.8, pins=[("Nassau", "FTX, Bahamas"), ("George Town", "Binance holding company, Cayman"), ("Road Town", "Tether, British Virgin Islands"), ("Victoria", "Exchanges registered in Seychelles")],
    add={"Bahamas": 0, "Seychelles": 0}, src=W + "Bankruptcy_of_FTX", ex=["ftx", "binance"], pl=["ftx", "binance", "tether", "usdoj"]),
  S("Selling to You From Somewhere Else", """
The same placing is done by businesses and people the reader will know.

<b>Shopping.</b> Amazon's sales to customers across Europe are made by a company in Luxembourg. In 2020 that company took in 44 billion euros and paid no tax on its profit, because it reported a loss. The European Commission ordered Luxembourg in 2017 to recover 250 million euros from Amazon over an earlier arrangement. European courts overturned the order.

<b>Payments and services.</b> Many internet firms bill customers in the whole European Union from Ireland or Luxembourg, so that advertising bought by a shop in Italy is, in law, a sale made in Dublin.

<b>Image rights.</b> A famous athlete is paid by sponsors for the use of his name and face. If he sells those rights to a company he owns in a low-tax place, the sponsors pay the company. Spanish courts convicted the footballers Lionel Messi in 2016 and Cristiano Ronaldo in 2019 of tax fraud for arrangements of this kind, using companies in Belize, Uruguay and the British Virgin Islands. Both paid fines and received suspended sentences.

<b>Royalties.</b> The rock band U2 moved the company that collects its songwriting income from Ireland to the Netherlands in 2006, when Ireland limited its tax exemption for artists.

In each case the product is used in one country and the income is received in another.
""", p="Luxembourg, Ireland, the Netherlands and Spain", y="2006 to 2023", at=(2, 47), z=3.4, pins=[("Luxembourg", "Amazon's European sales company"), ("Dublin", "Dublin"), ("Amsterdam", "Amsterdam")], add={"Luxembourg": 0, "Ireland": 0, "Netherlands": 0, "Spain": 0},
    src="https://ec.europa.eu/commission/presscorner/detail/en/ip_17_3701", ex=["amazon", "imagerights"], pl=["amazon", "eucomm", "google", "meta"]),
 ],
 src=[{"t": "Wikipedia, Online gambling", "u": W + "Online_gambling"}, {"t": "Wikipedia, Bankruptcy of FTX", "u": W + "Bankruptcy_of_FTX"},
      {"t": "US Department of Justice, Binance and CEO plead guilty (21 November 2023)", "u": "https://www.justice.gov/archives/opa/pr/binance-and-ceo-plead-guilty-federal-charges-4b-resolution"},
      {"t": "European Commission, State aid: Commission finds Luxembourg gave illegal tax benefits to Amazon (4 October 2017)", "u": "https://ec.europa.eu/commission/presscorner/detail/en/ip_17_3701"}],
 dg=["licence", "haven", "multinational", "fund", "profit", "liability"]))

FLOWS.append(F("funds", 4, "Funds, Insurers and Debt Collectors",
 "Much of what Wall Street and the City of London do is recorded in the Cayman Islands, Jersey and Bermuda, where the rules on what a fund or an insurer may do are lightest.",
 """
The large financial firms of New York and London use offshore centres every day, in ways that are legal and rarely reported. This chapter covers three of them.

The reason is not mainly secrecy. A fund, an insurer or a special-purpose company set up in the Cayman Islands or Jersey escapes three things at once: tax on the vehicle itself, the rules that limit what it may invest in and how much it may borrow, and the duty to publish detailed accounts.

That has a cost that falls on people far from the islands. A regulator in the United States or Britain is responsible for the stability of its financial system, but it cannot see inside a company that is legally in the Caribbean, even when that company was created by a bank down the street. In 2008 much of what brought down the world's banks was found in exactly such companies.

The third business in this chapter is of a different kind. Some funds buy the unpaid debts of the world's poorest countries at a fraction of their value and sue for the whole amount. They are nearly always registered offshore, which keeps both their owners and their profits out of view.
""",
 "The first slide shows why most of the world's hedge funds are Caymanian, and what was hidden in such vehicles before the crash of 2008. The second shows a company insuring itself through its own offshore insurer, and who is left exposed when the risk is real. The third follows two funds that sued poor countries, which shows offshore used to collect and not only to avoid.",
 "Hedge funds, special-purpose companies, companies' own insurers and funds that sue poor countries are set up offshore to avoid tax, limits and disclosure.",
 [
  S("Regional Example: The Cayman Funds", """
The Cayman Islands has about 85,000 people and about 30,000 registered investment funds. Most of the world's hedge funds are legally based there. The managers who run them work in New York, Connecticut, London and Hong Kong.

A hedge fund is a pool of money from rich people and from institutions such as pension funds, which a manager invests using borrowed money and techniques that ordinary funds are not allowed to use. A Cayman fund pays no tax in Cayman. Foreign investors and American bodies that are exempt from tax, such as university endowments, can invest through it without filing American tax returns. And Cayman places almost no limit on what the fund may do.

The same islands are used for a second kind of vehicle. A bank that wants to lend more than its regulator allows can sell its loans to a company it has created offshore, which pays for them by borrowing from investors. The loans leave the bank's accounts. The risk often does not.

In 2007 the British bank Northern Rock had moved tens of billions of pounds of its mortgages into a structure called Granite, based in Jersey and owned on paper by a charitable trust. The charity named in the papers had never heard of it. When investors stopped lending to such vehicles, Northern Rock ran out of money within weeks and had to be taken over by the British government.
""", reg=True, p="George Town and St Helier", y="1990s to 2008", at=(-40, 38), z=2.5, arcs=[("New York", "George Town"), ("London", "St Helier")], pins=[("George Town", "About 30,000 funds"), ("St Helier", "Granite, Jersey"), ("New York", "The managers: New York"), ("London", "The managers: London")],
    add={"United Kingdom": 0}, src=W + "Cayman_Islands", ex=["caymanfunds", "granite"], pl=["cima", "maples", "walkers", "blackrock"]),
  S("Insuring Yourself, Offshore", """
A <b>captive insurer</b> is an insurance company owned by the business it insures. There are about 7,000 in the world. Bermuda, the Cayman Islands, Guernsey and the American state of Vermont each license hundreds.

The method is this. A large company sets up its own insurer in Bermuda. Each year it pays the insurer a premium. In the company's home country the premium is a business cost and reduces its taxable profit. In Bermuda the premium is the insurer's income, lightly taxed, and can be invested. The money has moved from one pocket to another and a tax saving has appeared on the way.

Some captives have a real purpose, since a company may be unable to buy cover for unusual risks. But a captive is only as strong as the money its owner has put in it. A risk passed to one's own subsidiary has not been passed to anyone.

When the Deepwater Horizon rig exploded in 2010, the oil company BP had no outside insurance for the well. It was covered by its own captive insurer in Guernsey, up to 700 million dollars. The disaster cost BP more than 60 billion dollars.

Bermuda is also home to many of the firms that insure other insurers, and to which American life insurers have transferred hundreds of billions of dollars of pension promises. The map of the insurance industry covers that in detail.
""", p="Bermuda, Guernsey, the Cayman Islands and Vermont", y="Today", at=(-45, 38), z=2.5, pins=[("Hamilton", "Bermuda"), ("St Peter Port", "Guernsey"), ("George Town", "Cayman Islands")], src=W + "Captive_insurance", ex=["captive", "deepwater"], pl=["bma", "bp", "gfsc"]),
  S("Regional Example: Funds That Sue Poor Countries", """
When a country cannot pay its debts, most lenders agree to accept less. A few funds do the opposite. They buy the unpaid debt cheaply from lenders who have given up, refuse any reduction, and sue for the full amount plus interest and costs. Critics call them vulture funds.

<b>Zambia.</b> In 1979 Zambia borrowed from Romania to buy tractors. It could not repay. In 1999 a company called Donegal International, registered in the British Virgin Islands, bought the debt from Romania for about 3.3 million dollars. It then sued Zambia in London for 55 million dollars. In 2007 the court awarded it 15.5 million dollars. Other lenders had just cancelled Zambia's debts so that it could spend more on health and schools.

<b>Argentina.</b> After Argentina stopped paying its debts in 2001, a fund called NML Capital, registered in the Cayman Islands and owned by the American firm Elliott Management, bought defaulted bonds and refused the settlement that 93 per cent of lenders accepted. In 2012 it had an Argentine navy ship seized in a port in Ghana. In 2016 Argentina paid Elliott about 2.4 billion dollars, many times what the fund had paid for the bonds.

The registration offshore means that the profit is taxed lightly, and that the people behind a claim against a poor country's treasury need not be named.
""", reg=True, p="Zambia, Argentina and Ghana", y="1999 to 2016", at=(-20, -5), z=1.8, arcs=[("Road Town", "Lusaka"), ("George Town", "Buenos Aires")], pins=[("Lusaka", "Zambia"), ("Buenos Aires", "Argentina"), ("Tema", "Navy ship seized, Ghana"), ("Road Town", "Donegal International"), ("George Town", "NML Capital")],
    add={"Zambia": 0, "Argentina": 0, "Ghana": 0}, src=W + "Vulture_fund", ex=["donegal", "nml"], pl=["elliott"]),
 ],
 src=[{"t": "Wikipedia, Cayman Islands", "u": W + "Cayman_Islands"}, {"t": "Wikipedia, Captive insurance", "u": W + "Captive_insurance"}, {"t": "Wikipedia, Vulture fund", "u": W + "Vulture_fund"}],
 dg=["fund", "bank", "licence", "haven", "liability", "poorcountry"]))

FLOWS.append(F("zones", 4, "The Same Method, Applied to Land and People",
 "A fenced zone where a country's own laws are switched off is offshore brought onshore. The method has also been used on prisoners and on people asking for asylum.",
 """
Everything so far has moved paper: a company's address, a ship's register, a fund's legal home. The last chapter of this part is about the same method applied to physical places and to human beings.

The first form is the <b>special economic zone</b>. A government draws a line around a piece of its own territory and declares that inside it some of the country's laws do not apply. Usually these are customs duties and taxes. Often they include labour law. The zone is inside the country on the map and outside it in law. It is a small offshore centre that a country builds within itself.

The second form goes further. A government that wants to do something its own law forbids can do it on territory where it says that law does not reach. The method has been used to hold prisoners without trial and to hold people asking for asylum.

This may seem a long way from tax. It is included because it shows what offshore is at root. It is not a financial technique. It is the practice of choosing which country's law applies, by those who have the power to choose.
""",
 "The first slide counts the zones and says what is switched off inside them. The second takes the furthest any zone has gone, a privately governed city, and what happened when the country tried to take it back. The third shows governments placing people beyond their own courts, which is the method of this whole map with nothing financial in it.",
 "Special economic zones switch off a country's laws inside its own borders. Governments have used the same method to hold prisoners and asylum seekers outside their courts' reach.",
 [
  S("Zones Where the Law Is Different", """
In 2019 the United Nations body for trade and development counted nearly 5,400 special economic zones in 147 countries. Five years earlier there had been about 4,000. Nearly half are in China. The Philippines, India and the United States have hundreds each.

The usual offer to a company is this. Materials come into the zone without customs duty. Goods made there are exported without tax. Profit is taxed at a low rate or not at all for ten years or more. Planning and environmental permits are issued by the zone's own office. In many zones, in law or in practice, unions are restricted and the ordinary labour inspectors do not enter.

Zones were promoted to poorer countries as a way to attract factories. Some did. But a factory that pays no tax and little duty, and can leave when the tax holiday ends, contributes wages and little else. And each country's zones compete with its neighbours', which is the race of Chapter 7 again.

The same idea serves the wealthy in another form. A freeport of the kind in Chapter 12 is a zone for goods that are going nowhere. Dubai's free zones, each with its own company register, are zones for companies that make nothing.
""", y="2019", p="147 countries", w=0, m="This slide shades no country. The source gives a world total and the countries with the most zones, not a figure for every country.", src="https://unctad.org/publication/world-investment-report-2019", ex=["sez"], pl=["unctad", "jafza"]),
  S("Regional Example: A Private City in Honduras", """
In 2013 Honduras passed a law allowing zones that would have their own taxes, their own regulations, their own police and their own courts. Each would be run by a private operator. Supporters called them charter cities.

The best known, Próspera, was founded by American investors on the island of Roatán in the Caribbean. It set its own tax rates, far below those of Honduras. A business there could choose which country's regulations it wished to follow from a list. Disputes went not to Honduran judges but to a private arbitration centre. Neighbouring villagers said they had not been consulted and feared losing their land.

In 2022 a newly elected Honduran government repealed the law, and the country's Congress voted unanimously to do so. Próspera's owners then brought a claim against Honduras before a tribunal of the World Bank, under a trade treaty that protects foreign investors. They asked for up to 10.8 billion dollars. That is about a third of everything Honduras produces in a year.

In 2024 the Supreme Court of Honduras ruled that the zones had been unconstitutional from the start. The claim continues.

The zone had been presented as an experiment a country was free to try. Ending it turned out to carry a price that the country could not pay.
""", reg=True, p="Roatán, Honduras", y="2013 to 2024", at="Roatan", z=5.0, pins=[("Roatan", "Próspera, Roatán"), ("Tegucigalpa", "Honduran Congress"), ("Washington", "World Bank tribunal")], add={"Honduras": 0}, src=W + "Próspera", ex=["prospera"], pl=["prospera", "icsid"]),
  S("People Placed Beyond the Courts", """
<b>Guantánamo Bay.</b> In January 2002 the United States began holding men captured after the attacks of September 2001 at its naval base in Cuba. The base is on land leased from Cuba, and government lawyers had advised that American courts would therefore have no power to hear the prisoners' complaints. About 780 men were held there over the years, most without charge. The Supreme Court ruled in 2004 and again in 2008 that the courts did have that power. By then many had been held for years. Fifteen remained in January 2025.

<b>Nauru and Manus.</b> From 2001 Australia sent people who arrived by boat to ask for asylum to camps on the Pacific island state of Nauru and on Manus Island in Papua New Guinea, which it paid to hold them. It also passed laws declaring its own outlying islands, and later its whole mainland, to be outside its migration zone for people arriving by sea, so that reaching Australia gave no right to apply there. The Supreme Court of Papua New Guinea ruled the Manus camp illegal in 2016.

Britain agreed in 2022 to send asylum seekers to Rwanda. Its Supreme Court ruled the plan unlawful and it was dropped in 2024. Italy opened centres in Albania in 2024.

In each case a government chose a place because its own judges could not, it believed, follow.
""", p="Guantánamo Bay, Nauru and Manus Island", y="2001 to 2025", at=(-140, 5), z=1.3, pins=[("Guantanamo Bay", "Guantánamo Bay"), ("Nauru", "Nauru"), ("Manus", "Manus Island"), ("Kigali", "Rwanda"), ("Tirana", "Albania")],
    add={"United States": 0, "Australia": 0, "Nauru": 0, "Papua New Guinea": 0}, src=W + "Guantanamo_Bay_detention_camp", ex=["gitmo", "nauru"], pl=["unhcr"]),
 ],
 src=[{"t": "UNCTAD, World Investment Report 2019: Special Economic Zones", "u": "https://unctad.org/publication/world-investment-report-2019"}, {"t": "Wikipedia, Próspera", "u": W + "Próspera"},
      {"t": "Wikipedia, Guantanamo Bay detention camp", "u": W + "Guantanamo_Bay_detention_camp"}, {"t": "Wikipedia, Pacific Solution", "u": W + "Pacific_Solution"}],
 dg=["zone", "haven", "patron", "multinational", "worker", "liability"]))

# =====================================================================================  PART 6
FLOWS.append(F("pays", 5, "The Bill",
 "The tax that is not paid offshore is paid by someone else. It falls on wages and shopping, and hardest on the countries with the least.",
 """
The map has now covered what goes offshore and who sends it there. This part is about everyone else.

The simplest way to see the cost is as a transfer. A government needs a certain amount of money to run its schools, hospitals, courts and roads. If large companies and the richest households pay less of it, the rest must come from those who cannot move their income abroad. A wage is paid in the country where the work is done, and tax is taken from it before the worker sees it. A sales tax is paid at the till. Neither can be booked in Bermuda.

So the question of who uses offshore is also the question of who does not. The users are, by the measurements in this map, the largest few thousand companies and the richest one household in ten thousand. Everyone else is on the other side.

The cost is also unequal between countries. A rich country that loses a twentieth of its tax can borrow cheaply to fill the gap. A poor country cannot. What it does not collect, it does not spend.
""",
 "The first slide maps each country's loss against its health budget, which is the plainest way to say what the money would have bought. The second shows where the tax burden has moved as companies and fortunes have paid less. The third connects the loss to the growth of the largest fortunes, since the tax that is saved is not lost: it stays with the owners.",
 "Countries lose 583 billion dollars a year to offshore. Poorer countries lose the most against their budgets, and the tax falls instead on wages and spending.",
 [
  S("The Loss Beside the Health Budget", """
The map shows the tax each country loses to offshore each year as a share of what its government spends on health. The source is the Tax Justice Network's 2026 count.

In rich countries the share is usually a few per cent. In the United States it is under 3 per cent. Across all countries it is 8 per cent.

In poorer countries it is of a different order. Bangladesh loses the equivalent of 161 per cent of its public health budget and Nigeria 120 per cent. The Philippines and Laos lose more than 90 per cent. Honduras and Vietnam lose about three-quarters. India loses 68 per cent.

The reason is not that more is taken from these countries in dollars. It is that their governments collect so little in total, and depend more on tax from the few large companies that operate there, which are the taxpayers best able to move profit out.

The world total of 583 billion dollars a year is nearly twice the 300 billion a year that rich countries agreed in 2024 to provide to poorer ones for dealing with climate change, a sum described at the time as the most that could be afforded.
""", y="2023", p="Every country with a figure", data="loss_h", src=SOTJ, ex=["sotj"], pl=["tjn", "who"]),
  S("Who Pays Instead", """
Over the forty years in which the tax rate on company profit fell by two-fifths, governments did not shrink. They found the money elsewhere.

The main sources were taxes on wages, including the contributions taken from pay for pensions and health care, and taxes on spending. Value added tax, a sales tax charged on almost everything a household buys, did not exist in most countries in 1960. It is now charged in more than 170. A tax on spending takes a larger share from a poor household, which spends all it earns, than from a rich one, which saves much of its income.

The result at the very top has been measured. The EU Tax Observatory found that billionaires around the world pay tax equal to between 0 and 0.5 per cent of their wealth each year. Counted against their income, that is a lower rate than the rate paid by most people who work for a wage.

The mechanism is the one in this map. A billionaire's wealth is mostly shares in companies. The companies pay little tax because of Part 2. The shares are held through a personal holding company or trust, so that the income they produce is never paid out to the owner and never becomes taxable income, because of Part 3.

A nurse or a bus driver has no means of doing either.
""", y="1980 to 2024", w=0, m="This slide shades no country, because it describes a change that took place across the world.", src=GTER, ex=["billionaires", "rates"], pl=["eutax", "oecd"]),
  S("Where the Saved Tax Goes", """
Tax that a company does not pay is not destroyed. It stays in the company as extra profit, and profit belongs to the shareholders.

Shares are owned very unequally. In the United States the less wealthy half of all households own under 1 per cent of company shares. The richest 1 per cent own more than half. So the gain from company tax avoidance goes almost entirely to people who are already at the top.

The same is true of hidden private wealth, which Chapter 9 showed belongs mostly to the richest hundredth of one per cent.

Offshore wealth has nearly quadrupled since 2001. Over the same period the share of the world's wealth held by its richest people has risen in most countries. The two are connected. A fortune that grows without being taxed doubles sooner than one that is taxed, and after two or three generations the difference is very large.

There is a further effect on what is known. Official measures of inequality are built from tax records. Wealth that does not appear in tax records does not appear in the measures. When researchers in Scandinavia added the hidden accounts back, the share of wealth held by the richest 0.01 per cent rose by about a quarter.

Countries are more unequal than their own statistics say, and offshore is the reason the statistics are wrong.
""", y="2001 to 2023", p="The United States", at=(-97, 40), z=2.8, add={"United States": 0}, src=SOTJ, ex=["ajz", "offwealth"], pl=["tjn", "eutax", "wid"]),
 ],
 src=[{"t": "Tax Justice Network, The State of Tax Justice 2026, annex tables", "u": SOTJ}, {"t": "EU Tax Observatory, Global Tax Evasion Report 2024", "u": GTER},
      {"t": "Alstadsæter, Johannesen and Zucman, Tax Evasion and Inequality (2019)", "u": "https://www.aeaweb.org/articles?id=10.1257/aer.20172043"}],
 dg=["taxpayer", "poorcountry", "profit", "wealth", "rich", "multinational"]))

FLOWS.append(F("curse", 5, "What the Havens Get",
 "The places that sell offshore services collect a small fraction of what others lose. Several have been captured by the trade, and some ruined by it.",
 """
It would be natural to assume that the offshore centres themselves do well out of all this. Some of their residents do. But the gain is smaller and less widely shared than the image of a rich island suggests.

Start with the arithmetic from Chapter 3. In 2023 the low-tax centres collected about 67 billion dollars in tax on the profit shifted into them. The countries it left lost 448 billion. The centres keep about 15 cents of each dollar that disappears elsewhere.

Within a centre the money goes mostly to a small professional class of lawyers, bankers and accountants, many of them from abroad. The registration fees fund the government. But an economy built around one industry bends to it. Wages in finance pull people out of farming, fishing and tourism. Property prices rise beyond what local wages can meet. And the government, which depends on the fees, finds it hard to refuse anything the industry asks. Researchers call this the finance curse.

There is also a risk. A centre whose banking system is many times larger than its economy cannot rescue it. And a centre that sells secrecy cannot choose its customers.
""",
 "The first slide compares what the centres earn with what their industry costs their own people. The second takes three places where the trade overwhelmed the government or the banks, which shows that the centres are less in control of the business than they appear.",
 "Offshore centres collect about 15 cents for each dollar lost elsewhere. The trade dominates their governments and has ruined some of them.",
 [
  S("A Small Share, Narrowly Held", """
Jersey is among the richest places in the world by income per person. Financial services make up about two-fifths of its economy. Its government depends on the industry for much of its revenue and has shaped its tax system around it: most companies on the island pay no tax on profit at all, and the revenue lost was replaced partly by a sales tax paid by residents.

The Cayman Islands, Bermuda and the British Virgin Islands have no income tax. Their governments are funded by registration fees, work permit fees and duties on imports. Since almost everything is imported, the cost of food and goods is among the highest in the world. So is the cost of housing. People who do not work in finance pay those prices on ordinary wages.

The profit recorded in these places does not stay there. The 34 billion dollars shifted into Bermuda in 2023 is about four times the size of Bermuda's whole economy. It belongs to companies based elsewhere, and it leaves as it came.

What stays is fee income and a few thousand well-paid jobs. In exchange the centre has an economy that would collapse if larger countries ever closed the gaps it lives on, and a government whose main task is to make sure they do not.
""", p="Jersey, Bermuda, the Cayman Islands and the British Virgin Islands", y="2023", at=(-40, 38), z=2.5, pins=[("St Helier", "Jersey"), ("Hamilton", "Bermuda"), ("George Town", "Cayman Islands"), ("Road Town", "British Virgin Islands")],
    src=SOTJ, ex=["sixseventyone"], pl=["jerseyfin", "caymanfin", "bvifin", "tjn"]),
  S("Regional Example: Three Places It Overwhelmed", """
<b>Nauru.</b> This Pacific island of about 10,000 people grew rich from mining phosphate. When the phosphate ran out in the 1990s, it sold bank licences. About 400 banks were registered there, each no more than a name on a list. Russia's central bank said that about 70 billion dollars of Russian money passed through them in 1998. Nauru was blacklisted by other governments, the banks were closed, and the country became dependent on payments from Australia for hosting the camps in Chapter 20.

<b>Cyprus.</b> Its banks grew to about seven times the size of the country's economy, largely on deposits from Russia. In 2013 they failed. Under the terms of a European rescue, depositors with more than 100,000 euros at the largest bank lost close to half of it, and the economy shrank for years.

<b>The British Virgin Islands.</b> In April 2022 the head of the territory's elected government, Andrew Fahie, was arrested in Miami by American agents posing as drug traffickers. He had agreed to let cocaine pass through the islands' ports for a payment. He was later sentenced to more than eleven years in prison. The day after his arrest a British inquiry reported that government in the territory was so poor that Britain should suspend its constitution and rule it directly for two years.
""", reg=True, p="Nauru, Cyprus and the British Virgin Islands", y="1998 to 2024", at=(60, 15), z=1.3, pins=[("Nauru", "Nauru"), ("Nicosia", "Cyprus"), ("Road Town", "British Virgin Islands")], add={"Nauru": 0, "Cyprus": 0},
    src=W + "Andrew_Fahie", ex=["nauru", "cyprus2013", "fahie"], pl=["bvifin", "fatf"]),
 ],
 src=[{"t": "Tax Justice Network, The State of Tax Justice 2026, section 2.2", "u": SOTJ}, {"t": "Shaxson and Christensen, The Finance Curse (Tax Justice Network, 2013)", "u": "https://taxjustice.net/topics/the-finance-curse/"},
      {"t": "Wikipedia, 2012–2013 Cypriot financial crisis", "u": W + "2012–2013_Cypriot_financial_crisis"}],
 dg=["haven", "registry", "resident", "patron", "profit"]))

FLOWS.append(F("guard", 5, "Why It Is Still Open",
 "The countries that write the world's tax rules are the countries that sell the most secrecy. Their blacklists name small poor states, and their promised reforms have exemptions for themselves.",
 """
Every government says it is against tax havens. There have been summits, blacklists, treaties and several declared ends of bank secrecy. The amounts in this map have gone on rising. This chapter is about why.

The usual explanation is that small sovereign islands cannot be told what to do. The earlier chapters have shown what is wrong with it. The largest sellers of secrecy are rich countries. The most used islands are British territories. The ship registers are run from Virginia. The enablers are licensed in London, New York and Zurich.

A better explanation is that the rules are written by the countries that gain. For sixty years the world's tax rules have been set by the Organisation for Economic Co-operation and Development, a club of 38 mostly rich countries based in Paris. Its members and their dependent territories are responsible for most of the losses this map has measured. They have reformed where the reform cost someone else, and exempted themselves where it would have cost them.

Each of the reforms in this chapter was real. Each has a gap, and in each case the gap is the same shape as the interest of the country that negotiated it.
""",
 "The first slide compares the official blacklists with the measured rankings, which shows who is named and who never is. The second shows the struggle over who writes the rules, and which countries voted to keep it where it is. The third follows the promise to publish company owners, in three places that made it. The fourth shows how the industry defends itself in the capital that could close the largest network.",
 "World tax rules are written by rich countries that are themselves the largest sellers of secrecy. Their blacklists and reforms exempt themselves and their territories.",
 [
  S("The Blacklists", """
In April 2009, after the financial crisis, the leaders of the twenty largest economies announced that the era of bank secrecy was over, and the Organisation for Economic Co-operation and Development published a blacklist of tax havens. It had four names: Costa Rica, Malaysia, the Philippines and Uruguay. All four were removed within a week, after promising to co-operate.

The European Union has kept its own list since 2017. At its review in October 2025 the list had eleven names: American Samoa, Anguilla, Fiji, Guam, Palau, Panama, Russia, Samoa, Trinidad and Tobago, the United States Virgin Islands and Vanuatu.

Compare the secrecy ranking in Chapter 3. Of its first ten, which are the United States, Switzerland, Singapore, Hong Kong, the United Arab Emirates, Germany, Luxembourg, the Netherlands, Japan and Guernsey, none is on the European Union's list. Of the eight places that receive 84 per cent of shifted profit, none is on it. Three of those eight are European Union members, which by the list's own rules cannot be included.

The international body that sets rules against money laundering keeps a blacklist too. In 2026 it had three names: North Korea, Iran and Myanmar.

The map shades the countries on the European Union's list. Together they hold a share of the world's offshore business too small to measure.
""", y="2009 to 2025", p="The eleven places on the European Union list", data="eubl", src="https://www.consilium.europa.eu/en/policies/eu-list-of-non-cooperative-jurisdictions/", ex=["eulist", "oecd2009", "fsi"], pl=["eucouncil", "oecd", "fatf", "g20"]),
  S("Who Writes the Rules", """
Poorer countries have little say in the Paris organisation, since most are not members. For years they asked for tax rules to be negotiated at the United Nations, where every country has one vote.

In 2023 the African countries, acting together, put a resolution to the United Nations General Assembly to begin negotiating a world tax convention. It passed. In August 2024 the terms for the negotiation were put to a vote. One hundred and ten countries voted in favour. Forty-four abstained, among them most members of the European Union. Eight voted against: Australia, Canada, Israel, Japan, New Zealand, South Korea, the United Kingdom and the United States.

By the Tax Justice Network's count, those eight countries and their territories were at the time responsible for 43 per cent of the tax lost worldwide to offshore.

Negotiations began in 2025. The United States delegation walked out of the first session and has not taken part. A final text is due in July 2027. The same researchers reported in late 2026 that negotiators for the European Union's members and for Britain were resisting the two measures that would do most: taxing multinationals according to where their staff and sales are, and automatic sharing of account information with every country.

The map shades the eight.
""", y="2023 to 2027", p="The eight countries that voted against", data="unvote", src="https://taxjustice.net/press/world-losing-half-a-trillion-to-tax-abuse-largely-due-to-8-countries-blocking-un-tax-reform-annual-report-finds/", ex=["unvote"], pl=["un", "oecd", "tjn", "uneca"]),
  S("The Promise to Name the Owners", """
The single reform that would do most against the kit in Chapter 2 is a public register showing the real human owner of every company and trust. Three of the main sellers have promised one.

<b>Britain's territories.</b> In 2018 Parliament passed a law requiring the Overseas Territories to open public registers by the end of 2020. The government moved the date to 2023. That passed. A further date of June 2025 was set for a weaker version, open only to people who can show a legitimate interest. The British Virgin Islands, Bermuda and Anguilla missed it. The Cayman Islands register, opened in 2025, can be read only by people who show a legitimate interest and pay a fee. The British Virgin Islands proposed to tell each company who had asked about it.

<b>The European Union.</b> A law of 2018 made every member open its register of owners to the public. In November 2022 the European Union's highest court struck that down as an interference with the owners' privacy, in a case brought by a Luxembourg company. Several countries closed their registers to the public within days.

<b>The United States.</b> As Chapter 3 described, the law requiring owners to be reported took effect in 2024, and in March 2025 the Treasury exempted every American company from it.

In all three cases the measure was passed, announced as a turning point and then withdrawn or left unenforced, without any vote to repeal it.
""", p="London, Luxembourg and Washington", y="2018 to 2025", at=(-35, 45), z=2.6, pins=[("London", "UK Parliament, 2018"), ("Luxembourg", "EU court, 2022"), ("Washington", "US Treasury, 2025"), ("Road Town", "British Virgin Islands")],
    add={"United Kingdom": 0, "United States": 0, "Luxembourg": 0}, src="https://www.transparency.org.uk/publications/opening-offshore-secrecy", ex=["ukregisters", "cjeu2022", "cta"], pl=["tiuk", "cjeu", "fincen", "openownership"]),
  S("How It Is Defended", """
The offshore industry makes three arguments in public. The first is that competition between countries on tax is healthy and keeps governments efficient. The second is that secrecy is privacy, and protects law-abiding people from kidnappers and corrupt officials. The third is that everything it does is legal.

The third is true of much of this map, and it is the point. The laws were written to make it so, in several cases by the industry's own lawyers.

The arguments are made by organisations with direct access to government. Jersey, Guernsey, the Cayman Islands, Bermuda and the British Virgin Islands each fund a promotional body that lobbies in London, Brussels and Washington. The City of London has an official, the Remembrancer, whose job since the sixteenth century has been to protect the City's interests in Parliament and who has a seat in the House of Commons chamber. The four large accounting firms lend staff to finance ministries.

The most effective argument is made in private, and Chapter 7 described it: if the rule is passed, the business will leave.

It works on small centres as well. When the European Union pressed Britain's territories on company registers, their governments warned London that openness would send their customers to Dubai and Delaware, which had made no such promise. They were right about that. Each seller's secrecy is defended by pointing to the next.
""", p="London, Brussels and Washington", y="Today", at=(-35, 45), z=2.6, pins=[("London", "City of London Remembrancer"), ("Brussels", "Brussels"), ("Washington", "Washington")], src=W + "City_Remembrancer", ex=["remembrancer"], pl=["cityoflondon", "jerseyfin", "caymanfin", "bvifin", "ifcforum", "pwc", "deloitte", "ey", "kpmg"]),
 ],
 src=[{"t": "Council of the European Union, EU list of non-cooperative jurisdictions for tax purposes", "u": "https://www.consilium.europa.eu/en/policies/eu-list-of-non-cooperative-jurisdictions/"},
      {"t": "Tax Justice Network, press release on the State of Tax Justice 2024 and the UN vote", "u": "https://taxjustice.net/press/world-losing-half-a-trillion-to-tax-abuse-largely-due-to-8-countries-blocking-un-tax-reform-annual-report-finds/"},
      {"t": "Transparency International UK, Opening Up Offshore Secrecy (December 2025)", "u": "https://www.transparency.org.uk/publications/opening-offshore-secrecy"}],
 dg=["oecd", "un", "patron", "fatf", "haven", "bigfour", "lawfirm"]))

FLOWS.append(F("silence", 5, "What Happens to Those Who Tell",
 "Almost everything in this map is known because someone broke a secrecy law. Most of them were prosecuted. Two journalists were killed.",
 """
The reader may have noticed where the evidence in this map comes from. Very little of it was published by a government or found by a regulator. The Panama Papers, the Luxembourg agreements, the HSBC files and the Danske Bank reports all reached the public because an employee copied documents and gave them to someone outside.

In most offshore centres that act is a crime. Secrecy there is not a custom or a contract. It is written into the criminal law, and the person it punishes is the one who reveals, not the one who hides.

This is the last piece of the system and it explains how the rest has lasted. A structure that depends on no one looking is protected by penalties for looking. The penalties have been used, including by rich democracies, against people whose disclosures their own governments went on to use to collect tax.

The chapter also records how the firms and banks exposed by the leaks were treated, because the comparison is the point.
""",
 "The first slide sets out what happened to the people behind four of the leaks. The second covers the law that makes journalism about Swiss banks a crime in Switzerland, and two reporters who were murdered. The third records what happened to the firms that were exposed.",
 "Secrecy laws make it a crime to reveal offshore records. The people who leaked them were prosecuted, and two journalists who reported on them were killed.",
 [
  S("The Sources", """
<b>Bradley Birkenfeld</b> told American authorities in 2007 how UBS hid its American customers' accounts. His information led to the bank's 780 million dollar penalty and to the recovery of billions in tax. He was prosecuted for his own part and sentenced to 40 months in prison. No senior executive of the bank was imprisoned. In 2012 the American tax office paid him a reward of 104 million dollars.

<b>Hervé Falciani</b>, a computer specialist at HSBC's private bank in Geneva, gave the French authorities files on more than 100,000 customers in 2008. Governments across Europe used them to recover tax. A Swiss court sentenced him in his absence to five years in prison.

<b>Antoine Deltour</b> and <b>Raphaël Halet</b> worked for PwC in Luxembourg and passed the tax agreements in Chapter 6 to a journalist. Both were convicted in Luxembourg in 2016. Deltour's conviction was overturned on appeal. Halet's stood until 2023, when the European Court of Human Rights ruled that Luxembourg had violated his freedom of expression.

<b>Rudolf Elmer</b>, who had run a Swiss bank's office in the Cayman Islands and gave its files to WikiLeaks, was pursued through the Swiss courts for more than ten years and spent months in custody.

The source of the Panama Papers has never been identified, and has said that being identified would mean being killed.
""", p="Geneva, Luxembourg, Zurich and Washington", y="2005 to 2023", at=(-30, 46), z=2.6, pins=[("Geneva", "Falciani, HSBC Geneva"), ("Luxembourg", "Deltour and Halet, PwC Luxembourg"), ("Zurich", "Elmer"), ("Washington", "Birkenfeld")],
    add={"Switzerland": 0, "Luxembourg": 0, "United States": 0}, src=W + "LuxLeaks", ex=["birkenfeld", "falciani", "deltour"], pl=["ubs", "hsbc", "pwc", "juliusbaer", "echr"]),
  S("The Journalists", """
<b>Daphne Caruana Galizia</b> was Malta's best-known investigative journalist. She used the Panama Papers to show that two of the most senior figures in the Maltese government had set up companies in Panama days after taking office, and she reported on the sale of Maltese passports. On 16 October 2017 she was killed by a bomb placed under her car. A businessman who owned a secret company in Dubai, which she had been investigating, was charged with ordering the murder. A public inquiry concluded in 2021 that the Maltese state bore responsibility, having created an atmosphere in which those who wanted her dead could expect to go unpunished.

<b>Ján Kuciak</b>, a reporter in Slovakia, was investigating tax fraud by businessmen connected to the governing party. He and his fiancée were shot dead at home in February 2018.

Other restraints are legal. Switzerland's banking law makes it a crime, punishable by up to three years in prison, to reveal information about a bank's customers. In 2015 the law was widened to cover anyone who passes such information on, which includes journalists. When records from Credit Suisse leaked in 2022, news organisations from 39 countries worked on them. No Swiss newspaper took part.

The Cayman Islands had a law from 1976 that made it a crime even to ask for confidential information. It was replaced in 2016.
""", p="Malta, Slovakia and Switzerland", y="1976 to 2022", at=(12, 43), z=3.6, pins=[("Valletta", "Daphne Caruana Galizia, 2017"), ("Bern", "Swiss banking law"), ("Dubai", "The secret company, Dubai")], add={"Malta": 0, "Slovakia": 0, "Switzerland": 0},
    src=W + "Daphne_Caruana_Galizia", ex=["daphne", "suissesecrets", "caymanlaw"], pl=["occrp", "icij", "creditsuisse"]),
  S("And the Firms", """
The people who leaked were tried. It is worth setting down what happened on the other side.

<b>Mossack Fonseca:</b> the firm closed in 2018. Its two founders and 26 others were tried in Panama for money laundering and acquitted in 2024. One founder had died a few weeks earlier.

<b>PwC:</b> no action was taken against the firm over the Luxembourg agreements. It was the complainant in the case against its two former employees.

<b>UBS, Credit Suisse, HSBC:</b> each paid a penalty and signed an agreement under which criminal charges were suspended or dropped. Each kept its licences.

<b>The customers:</b> five years after the Panama Papers, governments had reported recovering 1.36 billion dollars in tax and penalties. The companies in that leak numbered more than 214,000.

<b>The laws:</b> the legal forms described in Chapter 2 are all still available. So are the hired directors. The registers of owners promised afterwards are described in Chapter 23.

A system is partly defined by what it punishes. In the offshore world the risk has been carried by the bank clerk who copies a file, and very little of it by the bank.
""", p="Panama City, Luxembourg and Zurich", y="2014 to 2024", at=(-40, 35), z=2.2, pins=[("Panama City", "Mossack Fonseca: acquitted, 2024"), ("Luxembourg", "PwC Luxembourg"), ("Zurich", "UBS and Credit Suisse")], add={"Panama": 0},
    src="https://www.icij.org/investigations/panama-papers/", ex=["mfacquit", "panama", "icijdb"], pl=["mossfon", "pwc", "ubs", "creditsuisse", "hsbc", "icij"]),
 ],
 src=[{"t": "Wikipedia, LuxLeaks", "u": W + "LuxLeaks"}, {"t": "Wikipedia, Daphne Caruana Galizia", "u": W + "Daphne_Caruana_Galizia"}, {"t": "OCCRP, Suisse Secrets (2022)", "u": "https://www.occrp.org/en/project/suisse-secrets"},
      {"t": "European Court of Human Rights, Halet v. Luxembourg, Grand Chamber (14 February 2023)", "u": "https://hudoc.echr.coe.int/eng?i=001-223259"}],
 dg=["bank", "lawfirm", "bigfour", "haven", "patron"]))

# =====================================================================================  CLOSING
FLOWS.append(F("chain", 6, "The Whole Machine in One View",
 "Every chapter in a few lines, one dollar followed from start to finish, and the bodies that carry the most weight.",
 """
<b>What offshore is.</b> Offshore means being treated by the law as somewhere other than where you are. It is sold by places that offer low tax, secrecy, light rules and courts that ignore other courts. It is built from a shell company, a hired name, a trust and a foreign account, stacked across several countries. The largest sellers are the United States, Switzerland, Singapore, Hong Kong and a network of territories under the British flag. The laws were often drafted by the firms that use them.

<b>The corporate route.</b> A multinational chooses where its profit appears by setting the prices its own subsidiaries charge each other. About 1 trillion dollars a year is moved this way, mostly to Ireland, the Netherlands, Singapore, Switzerland and Luxembourg. Governments have cut tax rates by two-fifths to compete, and the world minimum rate agreed in 2021 exempted American companies in 2026. Treaties with offshore centres switch off the taxes poorer countries charge on money leaving.

<b>The private route.</b> About 13 trillion dollars of private wealth is held offshore, half of it by the richest 0.01 per cent of households. Banks now report foreign accounts, but property, art, trusts and accounts in the United States are outside the system, and a second passport can be bought.

<b>The criminal route.</b> Rulers who rob their treasuries, companies that pay bribes and networks that launder money use the same parts, supplied by law firms, banks and accounting firms in rich countries.

<b>Everything else.</b> Ships, gambling sites, coin exchanges, hedge funds, companies' own insurers, factory zones and prison camps have all been placed where the law is lightest.

<b>Who pays.</b> Governments lose 583 billion dollars a year. The tax falls instead on wages and spending. The centres keep about 15 cents of each dollar lost. The rules are written by the countries that gain, and the people who revealed all this were prosecuted.
""",
 "The first slide follows one dollar of profit and one dollar of stolen money through the whole system. The second leaves on the map only the bodies that carry the most weight.",
 "Offshore is one system: built from a few legal parts, sold by rich countries and their territories, used by the largest companies and fortunes, and paid for by everyone else.",
 [
  S("One Dollar, Followed", """
<b>A dollar of profit.</b> A shopper in France pays 100 dollars for a phone. The company that made it earns 30 dollars of profit on the sale. The French sales subsidiary pays 28 of those dollars to a sister company in Ireland as a fee for using the brand. France taxes the 2 dollars that remain. Ireland taxes the 28 at a low rate reduced further by allowances. The profit, now taxed at a few per cent, sits in the group. It raises the share price. The largest shareholders hold their shares through a trust and sell none, so no income tax falls due. The French government collects sales tax from the shopper and income tax from the shop assistant.

<b>A dollar of public money.</b> A minister in a poor country awards a contract at twice its fair price. The contractor pays half the excess to a company in the British Virgin Islands, formed by a law firm in Dubai, with a hired director. The company's account is at a bank in Switzerland. The money buys a flat in London through a second company. The country borrows to pay for the contract. When the loan cannot be repaid, a fund in the Cayman Islands buys the debt cheaply and sues for all of it.

In both cases every step is carried out by a licensed professional in a rich country. In both, the cost is carried by people who appear nowhere in the chain.
""", w=1),
  S("The Bodies With the Most Weight", """
The directory holds the bodies named in this story and the largest of each kind. This last slide leaves only those that carry the most weight in the system, whether or not a chapter examined them.

They fall into five groups.

<b>The sellers:</b> the governments, registers and promotional bodies of the largest centres, and the two companies in Virginia that run the Liberian and Marshall Islands flags.

<b>The patrons:</b> the United States Treasury, the British government and the City of London, and the European Union, which could close the largest networks and have not.

<b>The builders:</b> the four accounting firms, the largest offshore law firms and the firms that form companies by the thousand.

<b>The banks:</b> the private banks that hold the wealth.

<b>The rule-writers:</b> the Organisation for Economic Co-operation and Development, the body that sets rules against money laundering, and the United Nations, where the rules are now contested.

Most are in a dozen cities: Washington, New York, London, Paris, Brussels, Zurich, Geneva, Luxembourg, Amsterdam, Dublin, Singapore and Hong Kong. The islands whose names are on the paperwork are where the system keeps its files. These cities are where it is run.
""", top=1, m="The map shows only the bodies that carry the most weight in the offshore system: the governments and registers of the largest centres, the states that stand behind them, the largest accounting firms, law firms, formation agents and private banks, and the bodies that write the rules. The Method box says how each was chosen. Click any ring for its description."),
 ],
 src=[{"t": "Tax Justice Network, The State of Tax Justice 2026", "u": SOTJ}, {"t": "EU Tax Observatory, Atlas of the Offshore World", "u": ATLAS}, {"t": "ICIJ, Offshore Leaks Database", "u": ICIJDB}],
 dg=["haven", "patron", "bigfour", "lawfirm", "bank", "multinational", "rich", "klepto", "taxpayer", "poorcountry"]))
