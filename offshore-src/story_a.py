# -*- coding: utf-8 -*-
"""Legally Elsewhere: parts 1 and 2 (what offshore is; the corporate route)."""
from common import *

FLOWS = []

# =====================================================================================  PART 1
FLOWS.append(F("elsewhere", 0, "The Building With 18,857 Companies",
 "One five-storey office in the Caribbean was the legal home of 18,857 companies. Offshore is the trade in being somewhere else on paper.",
 """
In George Town, the capital of the Cayman Islands, there is a five-storey office building called Ugland House. In 2008 the investigators who work for the United States Congress counted the companies that gave it as their address. They found 18,857. Almost none of them had a desk, a telephone or an employee there. The building was occupied by one law firm.

That is what the word offshore means. It is not a kind of place. It is a legal position: being treated by the law as located in one country while the people, the work and the money are in another. A company with a factory in Ohio, customers in Germany and an owner in Moscow can be, on paper, a resident of an island none of them has visited. Each country's tax office, court and police force stops at its own border. The paper puts the company on the far side of it.

This is sold as a service, and tax is only one of the reasons people buy it. The same arrangement hides who owns a mansion, moves a bribe, keeps a fortune away from a court, lets a ship sail under a country it has never docked in, and takes a casino, a coin exchange or a prison outside the law of the country it serves.

The map first shows how the arrangement is built and where it is sold. It then follows the three groups that use it most, which are large companies, rich families and criminals, and the other trades that have moved offshore. It ends with who pays for all of it and why it has not been closed.

<b>How to move through the map:</b> press Play the story to begin. The buttons along the bottom pause, go back or forward one slide, and jump between chapters. Any box can be closed with its ×.
""",
 "",
 "Offshore means being somewhere else on paper. About 13 trillion dollars of private wealth is held that way, and governments lose about 583 billion dollars of tax to it each year.",
 [
  S("One Address, Thousands of Companies", """
Ugland House is not unusual. At 1209 North Orange Street in Wilmington, in the American state of Delaware, a low brick building was the registered address of at least 285,000 businesses in 2012. Among them were Apple, Google, Coca-Cola and American Airlines. Delaware has about one million residents and more than two million registered companies.

The British Virgin Islands, a territory of about 30,000 people, has several hundred thousand active companies on its register, more than ten for each resident.

None of this is hidden. The addresses are public. What is not public, in most of these places, is the name of the human being who owns each company. A register that shows a company's name and its agent's address, and nothing else, is the product on sale.

Ugland House today is the registered office of about 40,000 entities, according to the law firm that occupies it.
""", p="Cayman Islands, Delaware and the British Virgin Islands", y="2008 to today", at=(-75, 30), z=3.0,
    pins=[("George Town", "Ugland House, George Town"), ("Wilmington", "1209 North Orange Street, Wilmington"), ("Road Town", "Road Town, British Virgin Islands")],
    add={"United States": 0}, ex=["ugland", "orange"], src=GAO, pl=["maples", "ctcorp", "gao"]),
  S("What Is on Sale", """
A country can pass any law it likes for people who do not live there. An offshore centre is a place that has turned this into its main business. It sells four things, alone or together.

<b>Low tax or none:</b> profit recorded there is taxed at a few per cent, or not at all.

<b>Secrecy:</b> the register does not show who really owns a company, and the bank does not tell the owner's home country.

<b>Light rules:</b> a fund, an insurer, a ship or a casino can be licensed with fewer checks than at home.

<b>Protection:</b> the local courts refuse to enforce the judgments of other countries' courts.

The price is small. Suppose an island of 30,000 people charges 1,000 dollars a year for each company on its register and has 350,000 of them. That is 350 million dollars a year, nearly 12,000 dollars for each resident, for keeping a list.

Now take one customer: a business that makes 10 million dollars of profit in a country where the tax rate is 25 per cent. If the profit is recorded on the island, the business saves 2.5 million dollars. The island gains 1,000 dollars. The other country loses 2.5 million. Small places sell because the fee is large for them. Large places lose far more than the small places gain.
""", w=1),
  S("How Much Is Held This Way", """
The wealth that people hold in bank and investment accounts outside their own country reached 13.3 trillion dollars in 2023, more than in any earlier year. It has nearly quadrupled since 2001. The figure comes from economists at the EU Tax Observatory, who measure it from gaps in the world's investment statistics: more assets are recorded as owned than anyone is recorded as owning.

The map shades each country by how much its own residents hold offshore, compared with the size of its economy. In Kuwait and Jordan the amount is larger than a whole year of national output. In Greece it is about four-fifths. In Britain it is about two-fifths, in France about a fifth, and in the United States under a tenth.

Holding money abroad is legal. Not declaring it is not. In 2016 about 78 per cent of this wealth was hidden from the owners' tax offices. By 2023 the hidden share had fallen to 39 per cent, because banks in most countries now report foreign customers automatically. But the total grew so fast that the amount still hidden or untaxed barely changed: 5.64 trillion dollars in 2016 and 5.53 trillion in 2023.
""", y="2023", p="Every country with a figure", data="offw", src="https://atlas-offshore.world/dataset/offshore-financial", ex=["offwealth"], pl=["eutax", "tjn"]),
  S("What It Costs Everyone Else", """
The Tax Justice Network, a research group based in Britain, adds up the tax that governments do not collect because profits and fortunes are held offshore. Its 2026 count is 583 billion dollars a year. Of that, 475 billion is tax avoided by multinational companies moving profit, and 109 billion is tax unpaid on hidden private wealth.

The map shades each country by the amount it loses. The largest losses in dollars are in rich countries: the United States about 65 billion, Britain 55 billion, China 48 billion, Germany 36 billion, India 34 billion and France 33 billion.

A government that does not collect this money has three choices. It can tax something else, and what cannot move offshore is wages and shopping. It can borrow. Or it can spend less on schools, hospitals and roads. In every case the bill is passed to people who have no company in the Caribbean.

Chapter 21 returns to this map and sets each country's loss beside what it spends on health.
""", y="2023", p="Every country with a figure", data="loss_usd", src=SOTJ, ex=["sotj"], pl=["tjn"]),
 ],
 src=[{"t": "US Government Accountability Office, Cayman Islands: Business and Tax Advantages Attract U.S. Persons and Enforcement Challenges Exist (2008)", "u": GAO},
      {"t": "Tax Justice Network, The State of Tax Justice 2026", "u": SOTJ},
      {"t": "EU Tax Observatory, Atlas of the Offshore World", "u": ATLAS}],
 dg=["haven", "shell", "wealth", "profit", "taxpayer"]))

FLOWS.append(F("kit", 0, "The Kit: Five Papers That Make an Owner Disappear",
 "A company with no staff, a director for hire, a trust, a foundation and a bank account. Stacked across borders, they separate a person from what the person owns.",
 """
Every use of offshore in this story is built from the same few parts. Each one is a legal document. None needs an office, a product or a worker. A lawyer or a specialist firm can supply all of them in a few days for a few thousand dollars.

The parts do one job. They put a name that is not yours between you and the thing you own, so that anyone who looks, whether a tax inspector, a journalist, a court or a former wife, finds the paper name and stops.

There is a term worth learning now. The <b>beneficial owner</b> is the human being who in the end controls a company and enjoys its money, whatever name is on the register. Most of the fight over offshore is a fight over whether the beneficial owner must be written down, and who is allowed to read it.

The parts also have honest uses. Two firms from different countries may set up a joint company in a third. A family may put a house in trust for a disabled child. That is why the parts are legal everywhere. The same parts, with the owner's name left off, do everything else in this map.
""",
 "The first three slides take the parts one at a time, the shell company, the hired name and the trust, and say what each lets an owner do that the owner could not do openly. The fourth stacks them across four countries, which is how they are used in practice and why investigators so rarely reach the end. The fifth maps 814,344 real examples from five leaks, which is the only reason the public knows any of this.",
 "A shell company, a hired director, a trust and a foreign bank account, stacked across several countries, separate an owner from what is owned.",
 [
  S("The Shell Company: A Person Made of Paper", """
A company is a person in the eyes of the law. It can own a house, hold a bank account, sign a contract and go to court, in its own name.

A <b>shell company</b> is a company that does nothing else. It has no staff, no office and no product. It has a name, a number, and a registered address, which is usually the office of the firm that created it.

Setting one up takes a form and a fee. In many offshore centres it costs from a few hundred to 2,000 dollars and is done in a day or two, online, without meeting anyone.

Here is what it does. Maria owns a flat worth 2 million dollars. If she buys it in her own name, the land register says Maria. If she first buys a shell company called Blue Harbour Ltd for 1,500 dollars and the company buys the flat, the land register says Blue Harbour Ltd. Whoever wants to know more must ask the island where Blue Harbour is registered, and the island's register gives only the address of the firm that formed it.

Maria can also sell the flat without the land register changing at all. She sells Blue Harbour. The flat's owner is still Blue Harbour. No sale is recorded, and in many countries no property transfer tax is paid.
""", w=1),
  S("The Nominee: A Name for Hire", """
A company must have directors, who sign for it, and shareholders, who own it. In many offshore centres these names are filed with the government even where the public cannot see them. So the next part of the kit is a person who lends a name.

A <b>nominee director</b> is someone paid a yearly fee to appear as the director of a company they do not run. On the day they are appointed they sign two more papers. One is a letter of resignation with the date left blank. The other is a power of attorney handing every decision to the real owner. The owner keeps both in a drawer.

A <b>nominee shareholder</b> does the same for the shares, and signs a paper saying the shares are held for someone else.

The leaks described on the last slide of this chapter found single individuals listed as directors of thousands of companies each. They knew nothing about the businesses and were not expected to.

An older tool did the same job with no name at all. A <b>bearer share</b> is a share certificate that belongs to whoever is holding the piece of paper, as cash does. Most countries have abolished or restricted bearer shares since the early 2000s, under pressure from other governments. The nominee has replaced them.
""", w=1),
  S("The Trust: Giving It Away and Keeping It", """
A trust is an agreement with three roles. The <b>settlor</b> hands over property. The <b>trustee</b> becomes its legal owner and must manage it for someone else. The <b>beneficiaries</b> are the people it is managed for.

The useful point is the middle step. Once the property is in the trust, the settlor no longer owns it. A creditor, a tax office or a court that comes for the settlor's assets finds that the assets belong to someone else. Yet the settlor can write a private note, called a letter of wishes, telling the trustee what to do, and can name themselves or their children as beneficiaries. In practice the property has been given away and its use kept.

Trusts are not usually registered anywhere. There is often no public record that one exists.

Some places have written trust laws for foreigners with one aim, which is to defeat other countries' courts. The Cook Islands, in the Pacific, has since 1989 refused to recognise foreign court judgments against its trusts. A creditor must start again in a Cook Islands court, within a short time limit, and prove bad intent to the standard used in criminal trials. The island of Nevis in the Caribbean and several American states have copied the idea.

A <b>foundation</b>, used in Liechtenstein and Panama, works much like a trust but is itself a legal person with no owner at all.
""", p="Cook Islands, Nevis and Liechtenstein", y="1989 to today", at=(-100, 5), z=1.6,
    pins=[("Avarua", "Cook Islands"), ("Charlestown", "Nevis"), ("Vaduz", "Liechtenstein"), ("Sioux Falls", "South Dakota")], src=W + "Asset-protection_trust", ex=["cooktrust"]),
  S("Stacking: One Owner, Four Countries", """
The parts are rarely used singly. They are stacked, with each layer in a different country. The lines on the map show one common arrangement. It is an example made up to show the method, not a real case.

A house in London is owned by a company registered in the British Virgin Islands. The company's shares are held by a trust in Jersey. The trustee is a firm in Jersey whose staff act as the company's directors. The rent from the house is paid into the company's account at a bank in Zurich.

Suppose a prosecutor in a fifth country believes the house was bought with stolen money. The London land register gives the company's name. To learn who owns the company, the prosecutor must send a formal request to the British Virgin Islands, which may take months and will produce the name of the Jersey trustee. A second request, to Jersey, must show enough evidence to override its confidentiality rules. A third goes to Switzerland for the bank records. Each country applies its own law and its own delays. Each layer can be changed in an afternoon.

No single country has broken any rule. The secrecy comes from the gaps between them. That is why the system is called offshore even when half of it sits in London.
""", p="A made-up example in four places", at=(-25, 42), z=2.6, w=0,
    arcs=[("London", "Road Town"), ("Road Town", "St Helier"), ("St Helier", "Zurich")],
    pins=[("London", "The house: London"), ("Road Town", "The company: British Virgin Islands"), ("St Helier", "The trust: Jersey"), ("Zurich", "The bank account: Zurich")],
    m="The four labelled points and the lines between them are a made-up example of how the parts are stacked; they describe no real person or firm. No country is shaded."),
  S("What Five Leaks Showed", """
Nearly everything the public knows about who uses these parts comes from leaks. Between 2013 and 2021 the International Consortium of Investigative Journalists published five of them: the Offshore Leaks, the Panama Papers, the Bahamas Leaks, the Paradise Papers and the Pandora Papers. Its public database now holds 814,344 offshore companies, trusts and foundations.

The rings show where those entities were registered. The largest numbers are the Bahamas with 209,713, the British Virgin Islands with 172,390, Malta with 83,939, Saint Kitts and Nevis with 70,617, Aruba with 49,050 and Panama with 48,692. Niue, a Pacific island of fewer than 2,000 people, appears 9,611 times.

The shading shows something different: the home countries of the 771,314 owners, directors and shareholders named in the files. Leaving aside Malta, whose whole register is in the data, the largest numbers are China with 41,598, Hong Kong 34,690, the United States 31,672, Britain 28,594, Taiwan 21,046 and Russia 12,830.

So the companies are on small islands and the people are in large countries. The islands are the filing cabinet.

The counts describe the leaks, not the world. They cover the handful of firms and registers whose files got out. Most offshore firms have never leaked.
""", y="2013 to 2021", p="Every country and territory in the database", at=(-42, 24), z=1.7, data="icij_o", rings=1, src=ICIJDB, ex=["icijdb", "panama", "pandora"], pl=["icij", "mossfon"]),
 ],
 src=[{"t": "ICIJ, Offshore Leaks Database", "u": ICIJDB}, {"t": "World Bank and UNODC, The Puppet Masters (2011)", "u": "https://star.worldbank.org/publications/puppet-masters"},
      {"t": "Wikipedia, Asset-protection trust", "u": W + "Asset-protection_trust"}],
 dg=["shell", "nominee", "trust", "account", "agent", "lawfirm"]))

FLOWS.append(F("places", 0, "The Places: Who Sells What",
 "The largest sellers of secrecy are not palm islands. They are the United States, Switzerland, Singapore, Hong Kong and a network that runs from the City of London.",
 """
The usual picture of a tax haven is a small island with a beach. The islands are real, and several appear in this chapter. But they are the counter, not the shop. Most of them are territories of a large country, use its courts and its currency, and exist as financial centres because that country allows it.

The offshore world is also divided by trade. One place registers companies, another funds, another ships, another trusts. Each wrote its laws for one kind of customer and competes with a few rivals for that customer. A large structure uses several of them at once, as the last chapter showed.

Researchers rank the places in two ways. One asks how secret a place is: how far its laws let a person own things without being named. The other asks how much of the world's business passes through it. A very secret island with little business does less harm than a fairly secret country with a great deal. Putting the two together moves the rich countries to the top of the list.
""",
 "The first slide maps how secret each of 141 places is and shows why the United States ranks first. The second gives the trade each well-known centre specialises in, so that later chapters can name a place without explaining it again. The third and fourth take the two largest networks, the British one and the American one, and show that each is run from a capital city, which matters when the question becomes who could close it. The fifth maps where the tax losses are caused.",
 "Offshore centres each specialise in one trade. The largest sellers of secrecy are rich countries and territories under their flags.",
 [
  S("How Secret Is Each Place", """
The Financial Secrecy Index, published by the Tax Justice Network, scores 141 countries and territories from 0 to 100 on how far their laws let money be held without the owner being known. It checks 20 things, among them whether company owners are registered, whether trusts are, and whether banks report to foreign tax offices. The map shows the scores from the edition of June 2026.

The highest scores belong to the United Arab Emirates and Antigua and Barbuda, both 79, followed by Guatemala at 78. No place scores below 25.

The index then weighs each score by the share of the world's cross-border financial services the place handles. On that ranking the first ten are the United States, Switzerland, Singapore, Hong Kong, the United Arab Emirates, Germany, Luxembourg, the Netherlands, Japan and Guernsey.

The United States scores 69, which is more secret than Jersey or Mauritius, and handles a quarter of the world's offshore financial business. Britain scores a moderate 44 but handles 15 per cent, and three territories under its flag, Guernsey, the British Virgin Islands and the Cayman Islands, are in the first twenty.

The countries that press others hardest to open their books are high on the list themselves.
""", y="2026", p="141 countries and territories", data="fsi", src=FSI, ex=["fsi"], pl=["tjn"]),
  S("A Menu by Place", """
Each centre has a speciality. These are the ones the story returns to.

<b>British Virgin Islands:</b> shell companies. <b>Cayman Islands:</b> investment funds, about 30,000 of them. <b>Bermuda:</b> insurance. <b>Jersey and Guernsey:</b> trusts for rich families. <b>Isle of Man, Malta, Gibraltar and Curaçao:</b> licences for online gambling.

<b>Luxembourg:</b> investment funds and holding companies. <b>Ireland:</b> the profits of American technology and drug companies, and leased aircraft. <b>The Netherlands:</b> companies that pass money from one country to another. <b>Switzerland:</b> private banks and commodity traders.

<b>Delaware, Nevada and Wyoming:</b> American companies whose owners are not recorded. <b>South Dakota:</b> American trusts that never end.

<b>Singapore and Hong Kong:</b> the wealth and profits of Asia. <b>Dubai:</b> property, gold and trading zones. <b>Mauritius:</b> investment going into India and Africa.

<b>Panama, Liberia and the Marshall Islands:</b> the registration of ships. <b>The Cook Islands and Nevis:</b> trusts built to resist foreign courts. <b>The Seychelles:</b> cheap companies and coin exchanges.

A customer does not choose one. A fund may be Caymanian, its manager in London, its bank in Switzerland and its investors' companies in the British Virgin Islands.
""", pins=[("Road Town", "British Virgin Islands: shell companies"), ("George Town", "Cayman: funds"), ("Hamilton", "Bermuda: insurance"), ("St Helier", "Jersey: trusts"),
          ("Luxembourg", "Luxembourg: funds"), ("Dublin", "Ireland: profits, aircraft"), ("Amsterdam", "Netherlands: pass-through companies"), ("Zurich", "Switzerland: private banks"),
          ("Wilmington", "Delaware: anonymous companies"), ("Sioux Falls", "South Dakota: trusts"), ("Singapore", "Singapore"), ("Hong Kong", "Hong Kong"), ("Dubai", "Dubai: property, gold"),
          ("Port Louis", "Mauritius: India and Africa"), ("Panama City", "Panama: ships"), ("Monrovia", "Liberia: ships"), ("Majuro", "Marshall Islands: ships"),
          ("Valletta", "Malta: gambling"), ("Avarua", "Cook Islands: trusts"), ("Victoria", "Seychelles: companies, coins")],
    m="Each labelled point is a centre the text names, with the trade it is best known for. No country is shaded, because the slide describes specialities and measures nothing."),
  S("Regional Example: The British Network", """
More of the offshore world answers to London than to any other capital. At the centre is the City of London, the financial district. Around it are three Crown Dependencies, which are Jersey, Guernsey and the Isle of Man, and the Overseas Territories, among them the Cayman Islands, the British Virgin Islands, Bermuda, Gibraltar, Anguilla and the Turks and Caicos Islands.

These places are not independent. Britain appoints their governors, handles their defence and foreign affairs, and can make laws for them. Their highest court of appeal sits in London. They are not part of the United Kingdom either, so British tax law and British regulators stop at their shores.

That combination is the selling point. A customer gets British courts and British stability without British rules.

In the Tax Justice Network's 2026 count, Britain and the territories under its flag together caused about 12 per cent of all the tax lost worldwide to offshore. In the leaked files of the last chapter, the British Virgin Islands was the most used place of all after the Bahamas.

In 2018 the British Parliament passed a law requiring the Overseas Territories to open public registers of company owners. The deadlines of 2020, 2023 and June 2025 passed. By early 2026 only Gibraltar, Montserrat and Saint Helena had done it.
""", reg=True, p="London and the territories under its flag", y="2018 to 2026", at=(-40, 38), z=2.5,
    arcs=[("London", "St Helier"), ("London", "Douglas"), ("London", "Gibraltar"), ("London", "Hamilton"), ("London", "George Town"), ("London", "Road Town")],
    pins=[("London", "City of London"), ("St Helier", "Jersey"), ("St Peter Port", "Guernsey"), ("Douglas", "Isle of Man"), ("Gibraltar", "Gibraltar"), ("Hamilton", "Bermuda"), ("George Town", "Cayman Islands"), ("Road Town", "British Virgin Islands")],
    add={"United Kingdom": 0}, src="https://www.transparency.org.uk/publications/opening-offshore-secrecy", ex=["ukregisters"], pl=["cityoflondon", "tiuk", "jerseyfin", "caymanfin", "bvifin"]),
  S("Regional Example: The United States", """
The United States is first on the secrecy ranking for three reasons.

<b>Its states sell companies with no owner on file.</b> Company law in America is made by the states, and several compete for registrations. Delaware, Nevada and Wyoming will form a company without asking who owns it. Wyoming invented the limited liability company in 1977. A federal law of 2021 at last required owners to be reported to the Treasury from 2024. In March 2025 the Treasury exempted every company formed in the United States, leaving the rule to apply only to foreign ones.

<b>Its states sell trusts that never end.</b> South Dakota abolished the old rule that a trust must finish within about a century. It has no state income tax and seals trust records in court. The Pandora Papers found 81 trusts there, some holding the money of foreigners accused of wrongdoing at home.

<b>It takes information and does not give it.</b> Since 2010 an American law has forced banks everywhere to report accounts held by Americans. When more than 100 other countries built a shared system in 2014 to report each other's residents automatically, the United States did not join. A German with an account in Zurich is reported to Berlin. A German with an account in Miami is not.
""", reg=True, p="Delaware, Nevada, Wyoming and South Dakota", y="1977 to 2025", at=(-97, 40), z=3.4,
    pins=[("Wilmington", "Delaware"), ("Reno", "Nevada"), ("Cheyenne", "Wyoming"), ("Sioux Falls", "South Dakota"), ("Washington", "US Treasury")],
    add={"United States": 0}, src="https://www.fincen.gov/news/news-releases/fincen-removes-beneficial-ownership-reporting-requirements-us-companies-and-us", ex=["cta", "sdtrust", "fatca"], pl=["ustreasury", "fincen", "ctcorp", "csc"]),
  S("Where the Losses Are Caused", """
The Tax Justice Network also estimates which places cause the losses that Chapter 1 mapped. A place causes a loss when profit made elsewhere is recorded there, or when a foreigner's untaxed fortune is held there.

The map shows the result for 2023. The largest amounts are Singapore at 68 billion dollars, Switzerland 63 billion, Hong Kong 61 billion and Ireland 47 billion. The Cayman Islands and the United Arab Emirates cause about 18 billion each, Luxembourg 14 billion and the Netherlands 11 billion.

Eight places received 84 per cent of all the profit moved into low-tax centres: Singapore, Ireland, Switzerland, Hong Kong, the United Arab Emirates, the Cayman Islands, the Netherlands and Luxembourg. Half of them are in Europe.

Japan and Canada also show large figures. The report marks both with a warning: most of the amount is profit that their own companies record at home in excess of their activity there, not profit drawn in from abroad.

The places that receive the profit collect little tax on it, which is the point of sending it there. In 2023 they collected 67 billion dollars. The countries the profit left lost 448 billion. For every dollar a low-tax centre gained, the rest of the world lost 6.71 dollars.
""", y="2023", p="Every country and territory with a figure", data="caused", src=SOTJ, ex=["sotj", "sixseventyone"], pl=["tjn"]),
 ],
 src=[{"t": "Tax Justice Network, Financial Secrecy Index (update of 23 June 2026)", "u": FSI}, {"t": "Transparency International UK, Opening Up Offshore Secrecy (December 2025)", "u": "https://www.transparency.org.uk/publications/opening-offshore-secrecy"},
      {"t": "FinCEN, removal of reporting requirements for US companies (21 March 2025)", "u": "https://www.fincen.gov/news/news-releases/fincen-removes-beneficial-ownership-reporting-requirements-us-companies-and-us"}],
 dg=["haven", "patron", "registry", "shell", "trust"]))

FLOWS.append(F("born", 0, "How It Was Built",
 "No one planned the offshore world. States began renting out their law for fees more than a century ago, an empire left a network behind, and the customers were invited to write the rules.",
 """
The offshore system looks like a set of loopholes. It is better understood as a business that governments entered one at a time, each copying the last, over about 130 years. This chapter is short and covers only the history needed to explain why the system has the shape it has today.

Three facts from that history matter for the rest of the story. First, the earliest sellers were rich places: American states, Switzerland and Britain. The islands came later and were taught by them. Second, the modern network grew out of the British Empire as it ended, which is why so many centres still fly a British flag. Third, in a small place that lives on registration fees, the customers' lawyers have often drafted the laws themselves.

The third fact answers a question the reader may already have: why would any parliament pass a law whose only purpose is to help foreigners avoid the laws of their own countries. In several cases the parliament did not write it.
""",
 "The first slide gathers the early cases, each a state changing its law to earn fees from outsiders, which is the business model of every centre since. The second shows how London's decision not to regulate foreign money, and the end of empire, joined those separate sellers into one network. The third names laws that were drafted by the firms that profit from them, which explains why later chapters find the rules so well fitted to the users.",
 "States began selling their law to outsiders in the 1880s. The British Empire left a network of such places, and their customers' lawyers often drafted the laws.",
 [
  S("States That Rented Out Their Law", """
The business began in the United States. In the 1880s and 1890s the state of New Jersey rewrote its company law to suit the large corporations of New York, which could then register in New Jersey without moving. The fees paid much of the state's budget. In 1899 Delaware passed a looser law and took the trade.

European states followed between the two world wars. Liechtenstein created its foundation and its secretive company forms in 1926. Luxembourg exempted holding companies from tax in 1929. Switzerland had kept bank customers' names private by custom, and in 1934 it made revealing them a crime punishable by prison.

In 1929 the British courts decided a case about a company that was registered in London but run entirely from Cairo. They held that it was not resident in Britain for tax. A company could now be British in law and taxable nowhere in Britain. The same idea, residence separated from registration, is what lets a firm exist on an island today while operating everywhere else.

In each case a state discovered the same thing. It could earn money from people who would never live there, by passing a law that cost its own residents nothing.
""", p="New Jersey, Delaware, Liechtenstein, Luxembourg, Switzerland and London", y="1880s to 1934", at=(-35, 46), z=2.6,
    pins=[("Wilmington", "Delaware, 1899"), ("Vaduz", "Liechtenstein, 1926"), ("Luxembourg", "Luxembourg, 1929"), ("Bern", "Switzerland, 1934"), ("London", "London, 1929")],
    add={"United States": 0, "Switzerland": 0, "Luxembourg": 0, "Liechtenstein": 0, "United Kingdom": 0}, src="https://www.historyandpolicy.org/policy-papers/papers/history-of-tax-havens", ex=["swiss1934"]),
  S("An Empire Left a Network", """
In 1957 the Bank of England, which supervised banks in London, took a decision that created modern offshore finance. It ruled that when a bank in London arranged a loan in a foreign currency between two customers who both lived abroad, the deal was not its concern. The business was physically in London and legally nowhere. Banks from every country opened London offices to lend dollars free of any country's rules. This became known as the Eurodollar market, and within a generation it was larger than most national banking systems.

At the same time the British Empire was ending. The large colonies became independent. A scattering of small islands did not. In the 1960s and 1970s, with advice from British officials and lawyers from London, the Cayman Islands, the British Virgin Islands, Bermuda and the Channel Islands wrote laws for banks, trusts and companies that had no local business.

The islands offered what the Eurodollar market needed: a place to book a transaction that had British law and no tax. The banks were in London, the paperwork was in the Caribbean, and the two were a few hours apart by time zone.

That is the origin of the network in the last chapter. It is not a group of rogue islands. It is one system with its centre in a rich capital.
""", p="London and its remaining territories", y="1957 to the 1970s", at=(-40, 38), z=2.5,
    arcs=[("London", "George Town"), ("London", "Road Town"), ("London", "Hamilton"), ("London", "St Helier")],
    pins=[("London", "City of London"), ("George Town", "Cayman Islands"), ("Road Town", "British Virgin Islands"), ("Hamilton", "Bermuda"), ("St Helier", "Jersey")],
    add={"United Kingdom": 0}, src="https://www.historyandpolicy.org/policy-papers/papers/history-of-tax-havens", pl=["boe", "cityoflondon"]),
  S("Laws Written by the Customers", """
A small place that lives on registration fees has few lawyers of its own and a strong reason to give its customers what they ask for. Several of the best-known offshore laws were drafted by the firms that then sold them.

<b>Wyoming, 1977.</b> The first limited liability company law was written at the request of an oil company that wanted a new kind of company for its own use.

<b>Jersey, 1996.</b> Two of the world's largest accounting firms wanted a form of partnership that would protect their partners from being sued. They had a law drafted and presented it to the island's government, which passed it.

<b>Niue, 1994.</b> The Panamanian law firm Mossack Fonseca helped write the company law of this Pacific island and received the sole right to register companies under it for 20 years. Registration fees came to supply a large part of the government's income.

<b>Delaware.</b> Changes to the state's company law are drafted each year by a committee of the state's corporate lawyers and are normally passed by the legislature as written.

The Cook Islands trust law of 1989, described in Chapter 2, was drafted with an American lawyer who specialised in protecting clients' assets from lawsuits.

Later chapters show rules that fit their users closely. This is one reason why.
""", p="Wyoming, Jersey, Niue, Delaware and the Cook Islands", y="1977 to 1996", at=(-110, 20), z=1.5,
    pins=[("Cheyenne", "Wyoming, 1977"), ("St Helier", "Jersey, 1996"), ("Alofi", "Niue, 1994"), ("Wilmington", "Delaware"), ("Avarua", "Cook Islands, 1989")],
    src="https://www.icij.org/investigations/panama-papers/20160403-mossack-fonseca-offshore-secrets/", ex=["niue", "jerseyllp"], pl=["mossfon", "pwc", "ey"]),
 ],
 src=[{"t": "Ronen Palan, History of Tax Havens (History and Policy, 2009)", "u": "https://www.historyandpolicy.org/policy-papers/papers/history-of-tax-havens"},
      {"t": "Wikipedia, Eurodollar", "u": W + "Eurodollar"}, {"t": "Wikipedia, Limited liability company", "u": W + "Limited_liability_company"}],
 dg=["haven", "patron", "lawfirm", "bigfour", "bank"]))

# =====================================================================================  PART 2
FLOWS.append(F("shift", 1, "Moving the Profit, Not the Factory",
 "A multinational is hundreds of companies with one owner. By choosing the prices they charge each other, it chooses the country where its profit appears.",
 """
About four-fifths of the tax lost to offshore is lost through large companies, not rich individuals. They do not hide anything. They use a feature of how companies are taxed.

A multinational such as a car maker or a software firm is not one company. It is a group of hundreds of companies, one or more in each country, all owned by the same parent. Tax law treats each of them as a separate business and taxes it on the profit it reports in its own country. It then asks them to trade with each other as if they were strangers, at the price strangers would agree. This is called the <b>arm's length principle</b>.

But they are not strangers. They have one owner, who sets every price. If the group's company in a high-tax country pays a high price to the group's company in a low-tax country, profit leaves the first and appears in the second. Nothing has moved except a figure in the accounts.

Three payments do most of the work. The first is the price of goods sold from one group company to another. The second is a royalty, which is a fee for using a brand, a patent or a piece of software that the group has placed in the ownership of a low-tax subsidiary. The third is interest on a loan from one group company to another.
""",
 "The first slide works through the method with dollars, because every later example is a version of it. The second and third show it at full size in two cases that governments themselves investigated, one where a company paid 50 dollars of tax on each million of profit. The fourth maps how much of each country's company tax disappears this way, which is the measure of what the method costs.",
 "Multinationals move profit between their own subsidiaries by setting the prices, royalties and loan interest those subsidiaries pay each other.",
 [
  S("The Method, With Numbers", """
A coffee company grows beans through its own subsidiary in Country A, where the tax rate is 30 per cent, and roasts and sells them through its subsidiary in Country C, where the rate is 25 per cent. Growing a kilo costs 1.80 dollars. Roasting and selling it costs another 1.80. Shoppers pay 8 dollars. The group's true profit on each kilo is 4.40 dollars.

Sold directly at a fair price of, say, 4 dollars, the farm earns 2.20 and the roaster earns 2.20. The two countries collect 66 cents and 55 cents of tax.

Now the group adds a third subsidiary in a place that taxes trading profit at 5 per cent. It has three employees and a rented office. On paper the farm sells to it for 2 dollars a kilo, and it sells to the roaster for 6. The beans still travel straight from A to C.

The farm now earns 20 cents and pays 6 cents of tax. The roaster earns 20 cents and pays 5 cents. The trading subsidiary earns 4 dollars and pays 20 cents.

The group's tax on each kilo has fallen from 1.21 dollars to 31 cents. Country A, where the coffee grew, collects 6 cents on an 8 dollar product.

A royalty does the same without a trading office. The roaster simply pays 4 dollars a kilo to a low-tax subsidiary for the right to use the group's own name.
""", w=1),
  S("Regional Example: Apple in Ireland", """
In 2016 the European Commission, which enforces the European Union's rules, published its findings on Apple.

Apple sold its products across Europe, Africa, the Middle East and India through two companies registered in Ireland. A buyer in Paris or Cairo was, in law, buying from Ireland, so the profit on the sale was recorded there. Ireland's tax rate was 12.5 per cent. But under two agreements with the Irish tax office, in 1991 and 2007, nearly all of that profit was assigned to a head office that existed only on paper. The head office had no staff and no premises, and was resident for tax in no country at all.

The Commission calculated that Apple's main Irish company paid tax of 1 per cent of its European profit in 2003 and 0.005 per cent in 2014. That is 50 dollars of tax on each million dollars of profit.

It ordered Ireland to collect 13 billion euros in unpaid tax. Ireland appealed against being given the money, on the ground that the ruling threatened its ability to attract companies. In September 2024 the European Union's highest court upheld the order.

Apple's latest public report shows 97 per cent of its European Union profit still recorded in Ireland, where a third of its European Union staff work.
""", reg=True, p="Cork, Ireland", y="1991 to 2024", at="Cork", z=4.4, arcs=[("Cupertino", "Cork")], pins=[("Cork", "Apple's Irish companies, Cork"), ("Cupertino", "Apple, Cupertino"), ("Brussels", "European Commission")],
    add={"Ireland": 0}, src="https://ec.europa.eu/commission/presscorner/detail/en/ip_16_2923", ex=["apple", "applecbcr"], pl=["apple", "eucomm", "irishrev"]),
  S("Regional Example: A Sandwich by Way of Amsterdam", """
For about twenty years the most used arrangement among American technology and drug companies had a nickname, the Double Irish with a Dutch Sandwich. Google's version is the best recorded, because the Dutch company involved had to file accounts.

Google's sales outside the United States were made by an Irish company in Dublin. That company paid almost all of its income as a royalty to a Dutch company with no employees. The Dutch company passed the money on to a second Irish company. This second company was registered in Ireland but managed from Bermuda, and Irish law at the time treated such a company as resident in Bermuda, where the tax on company profit was zero.

The Dutch step was there because Ireland charged no tax on royalties paid to another European Union country, and the Netherlands charged none on royalties paid onward.

In 2017 the Dutch company moved 19.9 billion euros, about 23 billion dollars, to Bermuda in this way.

Ireland closed the arrangement to new users in 2015 and to existing ones at the end of 2020, after pressure from the United States and the European Union. By then the companies using it had been given years of notice, and newer arrangements, also in Ireland, had replaced it.
""", reg=True, p="Dublin, Amsterdam and Bermuda", y="2003 to 2020", at=(-30, 44), z=2.9, arcs=[("Dublin", "Amsterdam"), ("Amsterdam", "Hamilton")],
    pins=[("Dublin", "Irish sales company, Dublin"), ("Amsterdam", "Dutch company, no employees"), ("Hamilton", "Managed from Bermuda")], add={"Ireland": 0, "Netherlands": 0},
    src=W + "Double_Irish_arrangement", ex=["google"], pl=["google"]),
  S("How Much Company Tax Each Country Loses", """
Economists at the EU Tax Observatory estimate the scale of all this by comparing what multinationals report in each country with what their staff and equipment there would be expected to earn. Where a few hundred employees report billions in profit, the excess has been moved in from elsewhere.

They find that about a third of all the profit multinationals earn outside their home countries, close to 1 trillion dollars in 2023, was recorded in low-tax centres and not where it was earned.

The map shows what that costs each country, as a share of the tax on company profit that it collects. Germany loses the equivalent of 34 per cent of its company tax. Greece loses 36 per cent, France 25 per cent and Britain 23 per cent. The United States loses 7 per cent, less than most, partly because so much of the shifting is done by its own companies against other countries.

American multinationals account for about two-fifths of the profit shifted worldwide.

The figures have changed little in a decade. An international programme against profit shifting began in 2015. The share of foreign profit recorded in low-tax centres was about the same in 2023 as when it started.
""", y="2023", p="Every country with a figure", data="ctl", src="https://atlas-offshore.world/dataset/global-profit", ex=["missing"], pl=["eutax", "oecd"]),
 ],
 src=[{"t": "European Commission, State aid: Ireland gave illegal tax benefits to Apple worth up to €13 billion (30 August 2016)", "u": "https://ec.europa.eu/commission/presscorner/detail/en/ip_16_2923"},
      {"t": "EU Tax Observatory, Atlas of the Offshore World: global profit shifting", "u": "https://atlas-offshore.world/dataset/global-profit"}, {"t": "Wikipedia, Double Irish arrangement", "u": W + "Double_Irish_arrangement"}],
 dg=["multinational", "profit", "bigfour", "treaty", "haven", "taxpayer"]))

FLOWS.append(F("conduit", 1, "The Respectable Havens",
 "Most shifted profit does not go to the Caribbean. It goes to Ireland, the Netherlands, Singapore, Switzerland and Luxembourg.",
 """
The last chapter ended in Bermuda, but Bermuda was only where the money came to rest. The work was done in Dublin and Amsterdam. This is the general pattern. The places that receive the most shifted profit are wealthy, well governed and, in several cases, members of the European Union.

They offer something a small island cannot: a network of tax treaties. A treaty is an agreement between two countries about which of them may tax a payment that crosses their border. A company on an island with no treaties pays tax when it takes money out of Germany or India. A company in the Netherlands or Luxembourg, which have treaties with almost everyone, often pays none. So the money leaves the country where it was earned through a treaty country and only then moves on to an island. Economists call the first kind of place a conduit and the second a sink.

These countries do not describe themselves as tax havens and object when others do. Their tax rates on paper are normal. The low rate is delivered through special rules and private agreements with individual companies.
""",
 "The first slide maps where the shifted profit lands, which shows that Europe's own members are the main destinations. The second shows how one of them delivered rates far below its official one, through agreements kept from its neighbours. The third shows the effect on the receiving country's own statistics, which stop describing anything real. The fourth shows that the receiving countries gain little compared with what the others lose.",
 "Most shifted profit lands in Ireland, the Netherlands, Singapore, Switzerland, Luxembourg and Hong Kong, which offer low rates through treaties and private agreements.",
 [
  S("Where a Trillion Dollars Lands", """
The map shows the profit that multinationals recorded in each low-tax centre in 2023 beyond what their activity there would explain, as estimated by the EU Tax Observatory.

Ireland received the most: 184 billion dollars. The Netherlands received 164 billion, Singapore 132 billion, Switzerland 103 billion, Luxembourg 98 billion and Hong Kong 95 billion.

The well-known islands are far smaller. Bermuda received 34 billion, the British Virgin Islands 32 billion and the Cayman Islands 25 billion. Belgium and Puerto Rico each received about as much as Bermuda.

Three of the first five are members of the European Union. The profit they receive comes mostly from other members. Germany alone had 94 billion dollars of profit shifted to European Union centres in 2023, and France 52 billion.

The European Union has a list of tax havens, described in Chapter 23. Its own members cannot be placed on it.
""", y="2023", p="Every centre in the estimate", data="sp", src="https://atlas-offshore.world/dataset/global-profit", ex=["missing"], pl=["eutax"]),
  S("Regional Example: Luxembourg's Private Agreements", """
In November 2014 journalists published 548 confidential tax agreements between the Luxembourg tax office and more than 340 multinational companies. The documents dated from 2002 to 2010 and had been prepared by the accounting firm PwC on its clients' behalf. The leak became known as LuxLeaks.

Each agreement, called a tax ruling, set out in advance how Luxembourg would treat a structure the company proposed. Typically a Luxembourg subsidiary lent money to the group's companies in other countries. The interest reduced their taxable profit at home. In Luxembourg the same payment was treated in a way that left almost nothing to tax. Some companies paid less than 1 per cent on the profit they routed through the country, against an official rate of 29 per cent.

The agreements were approved quickly and in bulk, many by one official. They were not shared with the countries whose tax they reduced.

The companies included household names from the United States, Britain, Germany and elsewhere. Luxembourg has about 670,000 people.

Jean-Claude Juncker had been Luxembourg's prime minister for the whole period. He became president of the European Commission days before the documents were published. The two PwC employees who leaked them were prosecuted, as Chapter 24 describes.
""", reg=True, p="Luxembourg", y="2002 to 2014", at="Luxembourg", z=5.0, add={"Luxembourg": 0}, src=W + "LuxLeaks", ex=["luxleaks"], pl=["pwc", "icij", "eucomm"]),
  S("Regional Example: The Year Ireland Grew by a Quarter", """
In July 2016 Ireland's statistics office announced that the Irish economy had grown by 26.3 per cent in 2015. No modern economy grows at that speed. Nothing like it had happened in Irish shops, farms or factories.

What had happened was that several American multinationals, Apple the largest, had moved the legal ownership of their patents and software to their Irish subsidiaries. The profits earned on that property around the world now counted as Irish output. An American economist named the result leprechaun economics.

The figures had become useless for running the country. Debt measured against the size of the economy looked safer overnight, though no one's income had risen. Ireland's central bank had to design a new measure of national income that leaves the multinationals' paper profits out.

The same distortion exists in every country that receives shifted profit. The profit recorded in Ireland in 2023 beyond what activity explains, 184 billion dollars, is about a third of the country's reported output.

There is a risk in this for Ireland too. A large part of its company tax now comes from a handful of foreign firms. A change in American law, or one firm's decision to move its patents again, could remove it.
""", reg=True, p="Ireland", y="2015", at="Dublin", z=4.6, add={"Ireland": 0}, src=W + "Leprechaun_economics", ex=["leprechaun"], pl=["apple", "irishrev"]),
  S("What the Receiving Country Gains", """
A country that receives shifted profit taxes it lightly, which is why it is sent there. So its gain is small beside the loss elsewhere.

The Tax Justice Network works through the case of the Netherlands for 2023. About 39 billion dollars of profit was shifted into the country and 17 billion was shifted out of it to even lower-tax places. On the profit that left, the Netherlands lost 4.4 billion dollars of tax at its normal rate of 25.8 per cent. On the profit that arrived, taxed at about 9.4 per cent, it collected 3.7 billion. The Netherlands ended 734 million dollars worse off.

Company reports show how thin the activity behind the profit can be. In its latest public report the American electronics maker TE Connectivity recorded 480 million dollars of profit in Luxembourg, where 10 of its more than 21,000 European Union employees work. The company that owns most IKEA stores recorded 1.5 billion dollars, 62 per cent of its European Union profit, in Ireland, where fewer than 1 per cent of its European Union staff are. Microsoft recorded 96 per cent of its European Union profit in Ireland.

These reports exist because a European Union law now makes large companies publish them. Chapter 23 explains why most of the world still cannot see such figures.
""", reg=False, p="The Netherlands, Luxembourg and Ireland", y="2023 to 2025", at=(2, 51), z=4.0, pins=[("Amsterdam", "Netherlands"), ("Luxembourg", "Luxembourg"), ("Dublin", "Ireland")],
    add={"Netherlands": 0, "Luxembourg": 0, "Ireland": 0}, src=SOTJ, ex=["sixseventyone", "applecbcr"], pl=["tjn", "microsoft", "ikea"]),
 ],
 src=[{"t": "EU Tax Observatory, Atlas of the Offshore World: global profit shifting", "u": "https://atlas-offshore.world/dataset/global-profit"}, {"t": "ICIJ, Luxembourg Leaks", "u": "https://www.icij.org/investigations/luxembourg-leaks/"},
      {"t": "Tax Justice Network, The State of Tax Justice 2026, chapters 2 and 3", "u": SOTJ}],
 dg=["multinational", "profit", "treaty", "haven", "bigfour", "taxpayer"]))

FLOWS.append(F("race", 1, "The Race to the Bottom, and the Threat to Leave",
 "A government that cannot stop profit leaving has one other move: cut its own tax rate. Companies have learned to ask for it by threatening to go.",
 """
Profit shifting does a second kind of damage, which does not appear in the estimates so far. It changes what governments dare to charge.

A finance minister who sees profit leaving for a country with a lower rate can try to stop it with rules, which is slow and uncertain. Or the minister can lower the rate. Other ministers then face the same choice. Each cut is defended as necessary to stay competitive. Once everyone has cut, no one has gained an advantage and all collect less.

Companies speed this up by making the threat openly. A firm announces that it is considering moving its legal home abroad. It does not have to move. The announcement is enough to start a debate about what the government must offer to keep it.

This chapter is where the map's subject meets ordinary politics. A reader who has heard that company taxes must come down or business will leave has heard the argument this chapter is about. The question to keep in mind is where the business would go. Usually the factories and shops would stay exactly where they are. Only the address would move.
""",
 "The first slide measures the result, a fall of two-fifths in company tax rates in forty years. The second shows the threat being used in the largest economy on earth, and getting what it asked for. The third takes the world's attempt to set a floor under the race and shows who was let out of it within five years.",
 "To stop profit leaving, governments have cut their company tax rates by about two-fifths since 1980. A world minimum rate agreed in 2021 exempted American companies in 2026.",
 [
  S("Rates Cut by Two-Fifths", """
In 1980 the average rate of tax on company profit around the world was about 40 per cent. By 2024 it was under 24 per cent. The fall happened in every region and under governments of every kind.

The cuts were not a response to companies earning less. The share of the world's income that goes to company profit rose over the same period.

Much of the cutting was done in the name of bringing shifted profit home. It did not work. The Tax Justice Network compared the tax rates of 2016 with those of 2023. Rates fell, and the amount of profit shifted did not. The only effect was to shrink the measured loss: at 2016 rates the profit shifted in 2023 would have cost governments 581 billion dollars, not 475 billion. More than 100 billion dollars a year was given up for nothing in return.

Companies also pay less than the official rate. In 2023, 48 per cent of the profit of American multinationals was taxed at under 15 per cent. The largest pool of that lightly taxed profit, 737 billion dollars, was inside the United States, taxed at an average of 5.4 per cent.

What companies no longer pay has to come from somewhere. Chapter 21 shows where.
""", y="1980 to 2024", w=0, m="This slide shades no country, because it describes a change that took place in every region.", src="https://taxfoundation.org/data/all/global/corporate-tax-rates-by-country-2024/", ex=["rates"], pl=["oecd", "tjn"]),
  S("Regional Example: The Threat to Leave America", """
An inversion is a deal in which a large American company buys or merges with a smaller foreign one and then declares the foreign country to be the home of the combined group. The offices, staff and managers stay where they were.

The first well-known cases went to Bermuda and the Cayman Islands around 2000. After Congress restricted those, companies turned to Ireland, Britain, the Netherlands and Canada. The medical device maker Medtronic became Irish in 2015 by buying a company based in Dublin. Burger King became Canadian in 2014. In 2015 the drug maker Pfizer announced a 160 billion dollar merger that would have made it Irish, and dropped the plan only when the Treasury changed its rules.

Through these years American companies also left their foreign profits abroad, because American tax was due only when the money came home. By 2017 they held about 2.6 trillion dollars this way. Apple alone held 252 billion.

Each inversion was reported as proof that the American rate of 35 per cent was driving business away. In December 2017 Congress cut the rate to 21 per cent and let the profits held abroad come home at 15.5 per cent or less.

The companies had not moved a factory. They had moved an address, or said they might, and the tax rate of the largest economy on earth fell by two-fifths.
""", reg=True, p="The United States, Ireland, Bermuda and Canada", y="2000 to 2017", at=(-55, 42), z=2.7, arcs=[("New York", "Dublin"), ("New York", "Hamilton")],
    pins=[("Washington", "US Congress"), ("Dublin", "Ireland"), ("Hamilton", "Bermuda")], add={"United States": 0}, src=W + "Tax_inversion", ex=["inversion", "repat"], pl=["pfizer", "medtronic", "apple", "ustreasury"]),
  S("A Floor, and Who Was Let Out", """
In October 2021 more than 130 countries agreed, at the Organisation for Economic Co-operation and Development in Paris, that large multinationals should pay at least 15 per cent on their profit in every country where they operate. If a company paid less somewhere, another country could collect the difference. This was the first attempt at a world floor under the race.

It had weaknesses from the start. Fifteen per cent is lower than the rate almost any ordinary business pays. A company can subtract a share of its payroll and equipment before the floor applies. And a low-tax centre can charge the 15 per cent itself and then hand money back to the company as a grant or credit, which the rules allow.

The rules began to apply in the European Union and elsewhere in 2024. The United States never adopted them. In 2025 its government demanded that American companies be exempt and proposed extra taxes on companies from countries that refused. In June 2025 the seven largest rich economies agreed. On 5 January 2026 the agreement was made formal: groups with an American parent are exempt from the two main rules.

American multinationals do about two-fifths of the world's profit shifting. The floor now applies to their competitors and not to them.
""", p="Paris and Washington", y="2021 to 2026", at=(-35, 45), z=2.6, pins=[("Paris", "OECD, Paris"), ("Washington", "US Treasury")], add={"United States": 0},
    src="https://taxnews.ey.com/news/2026-0115-breaking-tax-news-oecd-releases-side-by-side-arrangement-exempting-us-multinationals-from-most-pillar-two-global-minimum-tax-rules", ex=["sbs"], pl=["oecd", "ustreasury", "g7"]),
 ],
 src=[{"t": "Tax Foundation, Corporate Tax Rates Around the World, 2024", "u": "https://taxfoundation.org/data/all/global/corporate-tax-rates-by-country-2024/"}, {"t": "Tax Justice Network, The State of Tax Justice 2026, sections 2.4 and 2.5", "u": SOTJ},
      {"t": "Bruegel, Has the global minimum tax survived Trump? (13 January 2026)", "u": "https://www.bruegel.org/analysis/has-global-minimum-tax-survived-trump"}],
 dg=["multinational", "oecd", "patron", "profit", "taxpayer"]))

FLOWS.append(F("treaty", 1, "The Way Out of Poorer Countries",
 "Poorer countries tax money as it leaves. Treaties signed with offshore centres switch that tax off, and minerals are sold cheaply to the seller's own subsidiary abroad.",
 """
A poorer country has a simple defence against profit leaving. It can tax payments as they cross the border. When a mine pays a dividend to its foreign owner, or interest on a foreign loan, or a fee for foreign management, the country takes a share before the money goes. This is called a <b>withholding tax</b>. It is easy to collect, because the payer is inside the country.

The defence has a switch, and the switch is a tax treaty. When two countries sign one, each usually agrees to lower or cancel its withholding taxes on payments to the other. Between two countries that invest in each other equally, that is a fair exchange. Between a country that only receives investment and an offshore centre that only passes it on, it is a one-way gift.

So investors do not put money into a poorer country directly. They put it in through a company in whichever centre has the best treaty with that country. The practice is called treaty shopping.

The second route out needs no treaty. A country that exports copper, gold or oil is paid whatever price the exporter declares. If the buyer is the exporter's own subsidiary in Switzerland or Dubai, the declared price can be low.
""",
 "The first slide shows the switch working, with dollars. The second takes the centre that has specialised in treaties with Africa and India, and what the countries on the other side did when they understood them. The third measures the mineral route for one continent. The fourth maps what African countries lose against what they spend on health.",
 "Treaties with offshore centres cancel the taxes poorer countries charge on money leaving, and commodities are exported at low prices to the exporter's own subsidiaries.",
 [
  S("The Switch, With Numbers", """
A mining company from Country X owns a copper mine in Country Z. The mine earns well and pays its owner a dividend of 100 million dollars.

Country Z's law takes 15 per cent of any dividend paid abroad. Paid directly to Country X, the dividend would leave 15 million dollars behind.

Country Z has a tax treaty with an island centre, signed years ago in the hope of attracting investors. The treaty says dividends paid to a company on the island are taxed in Country Z at 5 per cent, or in some treaties at nothing. The island itself does not tax dividends that arrive from abroad.

The mining company sets up a holding company on the island. It has no staff. It is the legal owner of the mine. The dividend is paid to it, Country Z collects 5 million dollars instead of 15 million, and the holding company passes the money on to Country X.

The same structure helps again when the mine is sold. Many treaties say that a gain made by an island company on selling its shares may be taxed only on the island, where the rate on such gains is zero. So a mine in Country Z can change hands for a billion dollars, by the sale of an island company, and Country Z collects nothing on the gain.
""", w=1),
  S("Regional Example: Mauritius", """
Mauritius, an island of 1.3 million people in the Indian Ocean, built its financial industry on treaties. From the 1990s it signed them with India and with more than a dozen African countries, and created a kind of company for foreigners that paid an effective tax rate of about 3 per cent.

For years about a third of all foreign investment entering India was recorded as coming from Mauritius. Much of it was money from elsewhere, and some was Indian money sent out and brought back as foreign to gain the treaty's benefits. India rewrote the treaty in 2016.

In 2019 the International Consortium of Investigative Journalists published 200,000 files from the Mauritius office of an offshore law firm. They showed multinational companies routing investments in Africa, the Middle East and Asia through Mauritius to reduce the tax they paid in the countries where they operated.

Several African governments then acted. Senegal cancelled its treaty with Mauritius. Zambia cancelled its treaty in 2020. In Kenya a court struck the treaty down in 2019.

Mauritius is a middle-income African country, not a colonial power. It found that it could earn fees from the tax bases of its neighbours.
""", reg=True, p="Mauritius", y="1990s to 2020", at=(45, -5), z=2.9, arcs=[("Port Louis", "Mumbai"), ("Port Louis", "Nairobi"), ("Port Louis", "Lusaka"), ("Port Louis", "Dakar")],
    pins=[("Port Louis", "Mauritius"), ("Mumbai", "India"), ("Nairobi", "Kenya"), ("Lusaka", "Zambia"), ("Dakar", "Senegal")], add={"Mauritius": 0, "India": 0, "Kenya": 0, "Zambia": 0, "Senegal": 0},
    src="https://www.icij.org/investigations/mauritius-leaks/", ex=["mauritius"], pl=["icij", "conyers"]),
  S("Regional Example: Africa's Minerals, Sold Cheap", """
In 2020 the United Nations body for trade and development estimated how much money leaves Africa each year through illegal or hidden routes. Its figure was 88.6 billion dollars a year, equal to 3.7 per cent of the continent's output.

That was close to everything Africa received in the same period from foreign aid, about 48 billion dollars a year, and foreign investment, about 54 billion, put together. More went out by the back door than came in by the front.

About 40 billion dollars of the total was traced to exports of minerals and oil declared at less than their value. The method is simple to describe. A mining company sells its output to its own trading subsidiary abroad at a low price. The subsidiary resells it at the world price. The difference is profit that never appears in the African country's accounts. Gold made up more than three-quarters of the amount found this way.

An earlier inquiry for the African Union, led by the former South African president Thabo Mbeki, reached a figure of at least 50 billion dollars a year and found that large companies, not corrupt officials or criminals, were responsible for most of it.
""", reg=True, p="Africa", y="2013 to 2015", at=(20, 2), z=2.5, src="https://unctad.org/publication/economic-development-africa-report-2020", ex=["unctadafrica", "mbeki"], pl=["unctad", "glencore"],
    m="No country is shaded, because the estimate is for the continent as a whole. The ringed bodies are those the text names."),
  S("What African Countries Lose", """
The map shows, for African countries only, the tax each loses to offshore as a share of what its government spends on health. The source is the Tax Justice Network's 2026 count.

The Democratic Republic of the Congo loses twice its public health budget. Nigeria loses more than its whole health budget. Cameroon and Sudan lose almost as much as theirs. For the continent as a whole the loss is about 21 billion dollars a year, a third of all government health spending in Africa.

In dollars these are small amounts beside the losses of the United States or Germany. Set against what each government has to spend, they are far larger.

The same report estimates what would change if multinationals were taxed according to where their staff and sales are, and not where they choose to record profit. African countries together would collect 16 billion dollars more a year in company tax, close to double what they collect from multinationals now, and would lose almost nothing.

African governments have led the effort to move the writing of world tax rules to the United Nations, where each country has one vote. Chapter 23 describes what became of it.
""", y="2023", p="Every African country with a figure", data={"k": "loss_h", "only": "af"}, at=(20, 2), z=2.5, src=SOTJ, ex=["sotj"], pl=["tjn", "uneca"]),
 ],
 src=[{"t": "ICIJ, Mauritius Leaks (2019)", "u": "https://www.icij.org/investigations/mauritius-leaks/"}, {"t": "UNCTAD, Economic Development in Africa Report 2020", "u": "https://unctad.org/publication/economic-development-africa-report-2020"},
      {"t": "African Union and UN Economic Commission for Africa, Report of the High Level Panel on Illicit Financial Flows from Africa (2015)", "u": "https://au.int/en/documents/20210708/report-high-level-panel-illicit-financial-flows-africa"}],
 dg=["multinational", "treaty", "haven", "profit", "poorcountry"]))
