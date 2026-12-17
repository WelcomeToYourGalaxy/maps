# -*- coding: utf-8 -*-
"""Legally Elsewhere: parts 3 and 4 (the private route; the criminal route)."""
from common import *

FLOWS = []

# =====================================================================================  PART 3
FLOWS.append(F("rich", 2, "The Hidden Fortune",
 "Half of all the wealth held offshore belongs to the richest hundredth of one per cent of households. Banks crossed borders to help them hide it.",
 """
The companies of Part 2 avoid tax in the open, using rules. This part is about people, and for most of the last century they used something simpler. They put money in a bank in another country and did not tell their own.

That worked because of two facts. A country taxes its residents on what they earn anywhere in the world, but it can only see what happens inside its own borders. And for decades the banks of Switzerland, Luxembourg, the Channel Islands and the Caribbean would not tell any foreign government who their customers were. In Switzerland a banker who did so committed a crime.

An account abroad earns interest and dividends like any other. Kept secret, the income is never taxed. When the owner dies, the heirs inherit an account no tax office knows about, so inheritance tax is not paid either.

Since 2017 most countries' banks have reported foreign customers automatically, and this part ends by showing what that changed. But the first question is who the customers are, because the answer explains why the system was defended for so long.
""",
 "The first slide shows who owns offshore wealth, and that the owners are a far smaller group than is usually assumed. The second maps where the money is kept. The third shows banks doing more than keeping a secret: they went into customers' home countries to sell it. The fourth sets out what automatic reporting has closed and the four ways out it has left open.",
 "Half of offshore wealth belongs to the richest 0.01 per cent of households. Banks now report foreign accounts, but property, trusts and the United States remain outside the system.",
 [
  S("Who Owns It", """
For a long time no one could say who held money offshore, because the point of it was that no one could look. The leaks changed that. Three economists took the customer lists leaked from the Swiss arm of the bank HSBC and from the Panamanian law firm Mossack Fonseca, and matched the names against the complete tax records of Norway, Sweden and Denmark. For the first time it was possible to see exactly where in the wealth ranking the hidden accounts belonged.

Almost none belonged to ordinary savers or even to the ordinary rich. About half of all the wealth hidden offshore belonged to the richest 0.01 per cent of households. That is one household in ten thousand, each with more than 40 million dollars.

The effect on what those households paid was large. Across the whole population of the three countries, about 3 per cent of the tax owed was evaded. Among the richest 0.01 per cent it was about 25 per cent.

Scandinavia has some of the most trusted tax systems in the world. The researchers' conclusion was that the very top is different everywhere, because it is the only group for whom the kit in Chapter 2 is worth its cost.

It also means that official figures understate how unequal countries are. The fortunes missing from the statistics are the largest ones.
""", p="Norway, Sweden and Denmark", y="2006 to 2019", at=(14, 61), z=3.4, add={"Norway": 0, "Sweden": 0, "Denmark": 0}, src="https://www.aeaweb.org/articles?id=10.1257/aer.20172043", ex=["ajz"], pl=["eutax", "hsbc", "mossfon"]),
  S("Where It Is Kept", """
The map shows where offshore wealth is managed: the financial wealth of foreign households held in each centre in 2023, as estimated by the EU Tax Observatory.

Switzerland still holds the most, about 2.98 trillion dollars. But it no longer dominates. Britain holds about 2.61 trillion and Hong Kong about 2.60 trillion. Singapore holds 1.39 trillion and the United States 1.31 trillion. Luxembourg holds about 590 billion, and the United Arab Emirates, Bahrain and Jersey about 250 billion each.

Twenty years ago close to half of all offshore wealth was in Switzerland. Its share has fallen as the Asian centres have grown and as Swiss banks came under pressure from the United States and the European Union, described on the next slide.

The owners have changed too. The countries whose residents hold the most offshore in dollars are now the United States, China, Britain, Taiwan, France and Saudi Arabia.

The money itself is not in a vault. An offshore account holds shares and bonds, mostly those of American and European companies. A fortune kept in Singapore is invested in New York. Only the record of who owns it is offshore.
""", y="2023", p="Every centre in the estimate", data="att", src="https://atlas-offshore.world/dataset/offshore-financial", ex=["offwealth"], pl=["eutax", "ubs", "hsbc"]),
  S("Regional Example: The Bankers Who Came to the Customer", """
Swiss banks did not wait for foreign money to arrive. In 2009 UBS, the largest of them, admitted to the United States government that it had helped American customers hide accounts. Its bankers had travelled to the United States, where they were not licensed to work, to find clients at art fairs, yacht races and tennis tournaments. They carried encrypted laptops and were trained in what to say if questioned at the border. UBS paid 780 million dollars and handed over the names of about 4,450 customers.

The man who exposed it, a UBS banker named Bradley Birkenfeld, described carrying a client's diamonds across the Atlantic in a tube of toothpaste.

In 2014 Credit Suisse, the second largest, pleaded guilty to the same offence and paid 2.6 billion dollars.

In 2015 journalists published files taken from HSBC's private bank in Geneva by one of its computer staff. They covered more than 100,000 clients from over 200 countries. The files showed the bank advising customers on how to avoid a new European tax on savings, and handing over bricks of cash in foreign currencies.

No senior executive of any of the three banks went to prison for it. Chapter 24 describes what happened to the two men who took the files.
""", reg=True, p="Zurich and Geneva", y="2000 to 2015", at=(7.5, 46.8), z=5.0, pins=[("Zurich", "UBS and Credit Suisse, Zurich"), ("Geneva", "HSBC Private Bank, Geneva")], add={"Switzerland": 0},
    src=W + "Swiss_Leaks", ex=["ubs2009", "swissleaks"], pl=["ubs", "creditsuisse", "hsbc", "usdoj"]),
  S("What Reporting Closed, and What It Left Open", """
After these scandals more than 100 countries agreed that their banks would report every account held by a foreign resident to that person's home tax office, each year, without being asked. The system began in 2017. It is the largest step ever taken against offshore secrecy, and it worked: the share of offshore wealth hidden from tax offices fell from about 78 per cent in 2016 to 39 per cent in 2023.

Four ways out remain.

<b>The United States did not join.</b> It receives reports from other countries' banks under its own law and sends far less back.

<b>Only financial accounts are covered.</b> A house, a painting, gold in a vault and most holdings of digital coins are not reported. Researchers found at least 143 billion dollars of London property and 68 billion dollars of Dubai property owned from abroad or through offshore companies.

<b>The account is reported to the country the customer names.</b> A customer who has bought a passport or a residence permit from another country can name that one. Chapter 11 describes the trade.

<b>Poor countries are mostly left out.</b> To receive reports a country must be able to send them, to a standard many cannot meet. African countries lose the equivalent of 4.8 per cent of their income tax to hidden offshore wealth. Rich countries lose 1.2 per cent.
""", y="2017 to 2023", p="London and Dubai", at=(28, 40), z=2.7, pins=[("London", "London property"), ("Dubai", "Dubai property"), ("Paris", "OECD, Paris")], src=SOTJ, ex=["crs", "realestate"], pl=["oecd", "tjn", "eutax"]),
 ],
 src=[{"t": "Alstadsæter, Johannesen and Zucman, Tax Evasion and Inequality (American Economic Review, 2019)", "u": "https://www.aeaweb.org/articles?id=10.1257/aer.20172043"},
      {"t": "EU Tax Observatory, Atlas of the Offshore World: offshore financial wealth and offshore real estate", "u": ATLAS}, {"t": "Tax Justice Network, The State of Tax Justice 2026, chapter 4", "u": SOTJ}],
 dg=["rich", "bank", "account", "wealth", "taxpayer"]))

FLOWS.append(F("trusts", 2, "Fortunes No Court Can Reach",
 "A trust takes a fortune out of its owner's name. That defeats inheritance tax, and it also defeats people who are owed money: creditors, victims and former wives and husbands.",
 """
Chapter 2 explained how a trust works: property is handed to a trustee, the person who gave it no longer owns it, and can still direct its use. This chapter is about what that is used for once the amounts are large.

The first use is to pass wealth down a family without tax. Most rich countries tax large inheritances. A fortune in a trust is not inherited, because it belongs to the trustee before the death and after it. If the law lets the trust continue for ever, the fortune can pass through any number of generations untaxed.

The second use is less often discussed. It is to put assets beyond the reach of anyone with a claim on them. A doctor who expects to be sued, a business owner about to go bankrupt, a spouse about to be divorced, or a company's owners who expect it to be held liable for harm, can move what they own into a trust in a place whose courts will not help the other side. The debt is still owed. There is nothing left to collect it from.

In this second use the people who lose are not governments. They are private individuals who won in court.
""",
 "The first slide shows the perpetual trust being sold by an American state to the world's rich. The second shows the trust built against courts, and how little an island needs to offer it. The third shows the same tool used by the owners of a company that caused great harm, which is what turns a private arrangement into a public matter.",
 "Trusts that never end pass fortunes down untaxed, and trusts in places that ignore foreign courts keep assets from creditors and victims.",
 [
  S("Regional Example: South Dakota", """
South Dakota has fewer than a million people and no large city. In 1983 it abolished an old rule of English law that a trust must come to an end, usually within about a hundred years. A trust formed there can last for ever. The state charges no income tax. Its courts seal trust disputes from public view, and it lets the person who sets up a trust be one of its beneficiaries and still be protected from creditors.

Other states have copied parts of this, among them Nevada, Delaware and Alaska. But South Dakota led. Assets held by its trust companies grew from about 57 billion dollars in 2010 to more than 360 billion dollars in 2020.

The customers are not all American. The Pandora Papers, published in 2021, identified 206 trusts in the United States tied to people from 41 countries. South Dakota had 81 of them, more than any other state. Some held the money of people who had been accused in their own countries of bribery, fraud or abuses of workers.

A rich foreigner once hid money in Switzerland from the American and European tax offices. Now the same person can hide it in the United States, which, as Chapter 3 showed, does not report it home.
""", reg=True, p="Sioux Falls, South Dakota", y="1983 to 2021", at="Sioux Falls", z=4.2, add={"United States": 0}, src="https://www.icij.org/investigations/pandora-papers/us-trusts-offshore-south-dakota-tax-havens/", ex=["sdtrust", "pandora"], pl=["icij", "sdtc"]),
  S("Regional Example: The Cook Islands", """
The Cook Islands are fifteen small islands in the South Pacific with about 15,000 people. Their trust law of 1989 was designed for one kind of foreign customer: a person who expects to lose a lawsuit.

Under it, a Cook Islands court will not enforce a judgment from any other country against a Cook Islands trust. Whoever is owed the money must hire local lawyers and bring the whole case again in the islands. The case must be started within one or two years. And the person suing must prove that the trust was set up to cheat them in particular, to the standard of proof used in murder trials.

In practice almost no one succeeds. American courts have jailed people for contempt for refusing to bring money back from Cook Islands trusts, and the money has stayed where it was.

The trusts have been used by doctors sued for malpractice, by developers facing bankruptcy, and by people ordered to repay the victims of frauds.

The islands earn licence fees from a few trust companies. The business needs no building larger than an office. It is a clear case of what Chapter 1 called protection: a place selling the refusal of its courts to co-operate with anyone else's.
""", reg=True, p="Rarotonga, Cook Islands", y="1989 to today", at="Avarua", z=4.0, pins=[("Avarua", "Cook Islands")], src=W + "Asset-protection_trust", ex=["cooktrust"], pl=["cooktrustco"]),
  S("Regional Example: The Owners of a Drug Company", """
Purdue Pharma made OxyContin, the painkiller at the centre of the wave of opioid addiction in the United States. The company was owned by members of the Sackler family.

As lawsuits over the drug's marketing multiplied, the owners took money out. An audit ordered in the company's bankruptcy found that Purdue paid out about 10.7 billion dollars to the family and its trusts between 2008 and 2017, several times what it had paid in the years before. A large part went to trusts and companies outside the United States, including in the island of Jersey.

In 2019 Purdue itself filed for bankruptcy. The company had little left. The thousands of towns, hospitals and families suing it could reach the company's remaining assets, but not the money that had already left.

The family offered several billion dollars from that money in exchange for a court order ending all present and future lawsuits against them personally. In 2024 the United States Supreme Court rejected that arrangement. A revised settlement of about 7.4 billion dollars was reached in 2025.

The amount recovered will be less than the amount withdrawn. The difference was protected by the tools described in this chapter, which were used legally.
""", reg=True, p="The United States and Jersey", y="2008 to 2025", at=(-40, 44), z=2.6, arcs=[("New York", "St Helier")], pins=[("New York", "Purdue Pharma"), ("St Helier", "Trusts in Jersey")], add={"United States": 0},
    src=W + "Sackler_family", ex=["purdue"], pl=["purdue"]),
 ],
 src=[{"t": "ICIJ, Suspect foreign money flows into booming American tax havens on promise of eternal secrecy (4 October 2021)", "u": "https://www.icij.org/investigations/pandora-papers/us-trusts-offshore-south-dakota-tax-havens/"},
      {"t": "Wikipedia, Asset-protection trust", "u": W + "Asset-protection_trust"}, {"t": "Wikipedia, Sackler family", "u": W + "Sackler_family"}],
 dg=["rich", "trust", "lawfirm", "haven", "wealth", "liability"]))

FLOWS.append(F("passports", 2, "Citizenship for Sale",
 "About a dozen countries sell passports. A second nationality gives a new answer to the question every bank must ask: where do you live.",
 """
The reporting system in Chapter 9 depends on one question. When a customer opens an account, the bank asks which country the customer is resident in for tax, and reports the account to that country. A customer who can truthfully name a different country sends the report somewhere it will not be read.

That is one reason for a trade that has grown quickly since the 1980s. A number of small states will grant citizenship to anyone who pays a fee or makes an investment, with no need to live there or even visit. It is called citizenship by investment, or more plainly a golden passport. A larger number of countries sell the right to live there, known as a golden visa.

The buyers have other reasons too. A passport from a Caribbean island allows travel without a visa to most of Europe. A second nationality is useful to someone who fears arrest, sanctions or extradition at home.

For the seller it is close to free money. In some of the smallest states, passport sales have at times supplied more than half of all government income.
""",
 "The first slide maps the countries that sell citizenship and what it costs, which shows that an identity is as easy to buy as the company in Chapter 2. The second takes the two European Union members that sold passports and what was found when the buyers' files leaked, which is the best evidence of who the customers are.",
 "About a dozen countries sell citizenship. A second passport lets its holder name a different home country to banks, borders and courts.",
 [
  S("The Countries That Sell", """
Saint Kitts and Nevis began the trade in 1984, a year after its independence. Four of its Caribbean neighbours followed: Antigua and Barbuda, Dominica, Grenada and Saint Lucia. In 2024 the five agreed a minimum price of 200,000 dollars.

The map shows every country that sells citizenship outright, and those that have recently stopped. Outside the Caribbean the sellers include Vanuatu in the Pacific, Turkey, Egypt, Jordan, Cambodia and North Macedonia. Nauru began in 2024. Turkey's price is the purchase of 400,000 dollars of property.

Five countries have closed their schemes since 2020: Cyprus, Moldova, Bulgaria, Montenegro and Malta.

The applicant is checked before the passport is issued, in most cases by a private firm paid by the seller. In several countries the applicant may also change name.

In 2018 the Organisation for Economic Co-operation and Development, which runs the bank reporting system, published a list of passport and residence schemes that it judged a high risk for evading that system. The schemes of several Caribbean states and of Cyprus and Malta were on it.

The European Union withdrew visa-free travel from holders of Vanuatu passports in 2022 after finding that people on international wanted lists had been given them.
""", y="1984 to 2025", p="Every country that sells citizenship", data="cbi", src=W + "Immigrant_investor_programs", ex=["cbi"], pl=["henley", "oecd"]),
  S("Regional Example: Cyprus and Malta", """
Two members of the European Union sold their citizenship, and with it the right to live and work in every other member state.

Cyprus sold passports from 2013 for an investment of about 2 million euros, mostly in property. By 2020 it had issued about 6,800 and taken in more than 7 billion euros. In August 2020 the news channel Al Jazeera published the leaked applications. Among the buyers were people who were under criminal investigation, under international sanctions or serving prison sentences. In October it filmed the speaker of the Cypriot parliament offering to help a fictional Chinese buyer with a criminal record. The scheme was closed within weeks. A government inquiry later found that more than half of the passports had been issued unlawfully.

Malta began selling in 2014 at a price of about 1 million euros in fees and investments. The European Commission took Malta to court. In April 2025 the European Union's highest court ruled that selling citizenship is against European law, because nationality cannot be reduced to a commercial deal. Malta ended the scheme in July 2025.

The Maltese journalist who had done most to investigate the scheme and the people around it, Daphne Caruana Galizia, was murdered in 2017. Chapter 24 returns to her.
""", reg=True, p="Cyprus and Malta", y="2013 to 2025", at=(24, 35.5), z=4.2, pins=[("Nicosia", "Cyprus"), ("Valletta", "Malta")], add={"Cyprus": 0, "Malta": 0}, src=W + "Cyprus_Investment_Program", ex=["cypruspapers", "maltacjeu"], pl=["henley", "eucomm", "cjeu"]),
 ],
 src=[{"t": "Wikipedia, Immigrant investor programs", "u": W + "Immigrant_investor_programs"}, {"t": "OECD, Residence/Citizenship by investment schemes (2018)", "u": "https://www.oecd.org/tax/automatic-exchange/crs-implementation-and-assistance/residence-citizenship-by-investment/"},
      {"t": "Court of Justice of the European Union, Commission v Malta, case C-181/23 (29 April 2025)", "u": "https://curia.europa.eu/juris/liste.jsf?num=C-181/23"}],
 dg=["rich", "passport", "agent", "haven", "account"]))

FLOWS.append(F("freeports", 2, "Warehouses, Jets and Yachts",
 "What banks must report, a warehouse need not. Art, gold, aircraft and yachts are the forms a fortune takes when it wants to stay unrecorded.",
 """
Once banks began reporting accounts, wealth that wanted to stay unseen moved into things. A painting, a bar of gold, a private jet and a yacht have something in common. Each can hold millions of dollars of value, and none appears in any report that crosses a border.

Things have a difficulty that money does not. They have to be somewhere, and wherever they are, a customs officer or tax inspector could in principle look at them. The offshore answer is a kind of place where goods are physically inside a country but legally have not yet arrived.

A <b>freeport</b> is a warehouse, or a fenced district around a port or airport, in which goods are treated as still in transit. No customs duty or sales tax is due while they stay. The idea is old and was meant for grain and cloth waiting a few weeks for a ship. Today the same rule is used to keep paintings for decades.

Aircraft and yachts use a version of the method from Chapter 2. They are registered in a place the owner has never been, and owned by a company.
""",
 "The first slide describes the largest art warehouse in the world and what has been found inside it. The second shows how a jet or a yacht is given an offshore identity and what that saves its owner. The third measures property, the largest unreported asset of all, in the cities where foreigners buy it.",
 "Art and gold in freeports, jets and yachts on offshore registers and property owned through companies hold wealth that no bank reports.",
 [
  S("Regional Example: The Geneva Freeport", """
The Geneva Freeport is a group of warehouses beside the railway in the Swiss city of Geneva. It is thought to hold more than a million works of art, more than any museum in the world, along with gold, wine and antiquities. Estimates of the value of the art alone are around 100 billion dollars. Most of it is in crates.

A work stored there has not legally entered Switzerland, so no import tax has been paid on it. It can be sold while inside. The buyer pays no sales tax, and the work does not move. It can be sold many times this way without ever being seen. For most of the freeport's history, no record had to be kept of who owned what.

Looted objects have repeatedly been found inside. In 2016 Swiss prosecutors returned to Italy two Roman stone coffins and thousands of other antiquities stored there by a British dealer. In the same year the Panama Papers showed that a painting by Modigliani, taken from a Jewish dealer in Paris during the Nazi occupation, was held in the freeport by a Panamanian company whose owners had denied in court that they owned it.

Copies of the freeport have opened in Singapore, Luxembourg, Beijing and Delaware. The largest shareholder in the Geneva Freeport is the government of the canton of Geneva.
""", reg=True, p="Geneva, Switzerland", y="1888 to today", at="Geneva", z=5.2, add={"Switzerland": 0}, pins=[("Geneva", "Geneva Freeport")], src=W + "Geneva_Freeport", ex=["freeport"], pl=["genevafp"]),
  S("Jets and Yachts", """
A private jet or a large yacht is registered, like a ship, in a country of the owner's choosing, and that country's letters or flag are painted on it.

The Isle of Man opened an aircraft register in 2007. Its letter is M. More than a thousand private jets have been placed on it, although the island has one small airport. Aruba, Bermuda, the Cayman Islands and San Marino run similar registers.

The Paradise Papers, leaked in 2017, showed one use. European Union countries charge a sales tax of about 20 per cent on an imported aircraft. A scheme run by an offshore law firm and a large accounting firm brought jets into the European Union through the Isle of Man. The owner's own offshore company leased the jet to a second company owned by the same person, which made it a business and so entitled to a full refund of the tax. The island refunded more than 790 million pounds on 231 jets in this way. One refund, of 3.3 million pounds, went to the racing driver Lewis Hamilton.

Most of the world's largest yachts fly the flag of the Cayman Islands or the Marshall Islands and are owned by a company in another offshore centre.

After Russia's invasion of Ukraine in 2022, governments tried to seize the yachts of sanctioned Russian business figures. In case after case they could not prove who the owner was.
""", p="The Isle of Man and the Cayman Islands", y="2007 to 2022", at=(-35, 42), z=2.7, pins=[("Douglas", "Isle of Man aircraft register"), ("George Town", "Cayman Islands yacht register"), ("Majuro", "Marshall Islands")],
    src="https://www.icij.org/investigations/paradise-papers/", ex=["jets", "paradise"], pl=["appleby", "ey", "iomreg"]),
  S("Property: The Largest Thing Nobody Reports", """
Property is the main store of wealth that the bank reporting system does not cover, and it can be owned through a shell company so that the land register shows no person's name.

The EU Tax Observatory has measured property owned from abroad, or by locals through offshore companies, in seven places where leaked or public records allow it. It found about 143 billion dollars in London, 76 billion in Singapore, 68 billion in Dubai, 54 billion in Paris and 39 billion on the French Riviera.

In Dubai the records come from a leak. In 2024 a group of news organisations published property data showing homes owned by people under sanctions, convicted criminals and politicians from dozens of countries. The largest groups of foreign owners were from India, Britain and Pakistan.

In England and Wales the land register shows tens of thousands of properties owned by companies in the British Virgin Islands, Jersey, Guernsey and the Isle of Man. Since 2022 those companies must name their owners on a public register. An analysis in 2023 found that for about 70 per cent of them the real owner still could not be identified, in most cases because the owner was shown as a trust or another company.

A reader who wonders why homes in such cities cost what they do has one part of the answer here.
""", y="2018 to 2024", p="London, Singapore, Dubai, Paris and the French Riviera", at=(40, 35), z=2.3, pins=[("London", "London: 143 billion dollars"), ("Singapore", "Singapore: 76 billion"), ("Dubai", "Dubai: 68 billion"), ("Paris", "Paris: 54 billion")],
    src="https://atlas-offshore.world/dataset/offshore-real-estate", ex=["realestate", "dubai"], pl=["eutax", "occrp", "tiuk"]),
 ],
 src=[{"t": "Wikipedia, Geneva Freeport", "u": W + "Geneva_Freeport"}, {"t": "ICIJ, Paradise Papers", "u": "https://www.icij.org/investigations/paradise-papers/"},
      {"t": "EU Tax Observatory, Atlas of the Offshore World: offshore real estate", "u": "https://atlas-offshore.world/dataset/offshore-real-estate"}],
 dg=["rich", "zone", "flag", "shell", "wealth"]))

# =====================================================================================  PART 4
FLOWS.append(F("klepto", 3, "Stolen Countries",
 "A ruler who robs the national treasury cannot keep the money at home. Offshore is where it goes, and the banks that take it are in the rich world.",
 """
The first two routes were about not paying. This part is about money that should not exist in private hands at all: money taken from public treasuries, paid as bribes, or earned from crime.

Such money has a problem that honest money does not. It cannot be explained. A president on a salary of 100,000 dollars a year cannot own a 30 million dollar house in their own name. A minister cannot deposit a bribe in the bank next to the ministry. The money has to be given a new owner and a new story, in a place where no one will ask.

So large-scale theft of public money is not really a local crime. It needs a company formed in one country, a bank in another and usually property in a third. The thief supplies the money. Everything else is supplied by firms in London, Zurich, New York, Dubai and Singapore.

This matters for how the reader thinks about corruption in poorer countries. It is often described as a failing of those countries. Each case in this chapter has two ends, and the second end is always somewhere rich.
""",
 "The first slide sets out the largest known thefts by heads of state and where the money was found, which is always abroad. The second and third follow two recent cases through every country they touched, so the reader can see the kit from Chapter 2 at work. The fourth shows the same pattern in a World Bank study of its own aid.",
 "Rulers who steal public money hold it through shell companies and foreign banks. The banks, lawyers and property are in rich countries.",
 [
  S("The Largest Thefts", """
In 2004 the anti-corruption group Transparency International listed the heads of state believed to have taken the most from their countries.

Suharto of Indonesia: 15 to 35 billion dollars. Ferdinand Marcos of the Philippines: 5 to 10 billion. Mobutu Sese Seko of Zaire, now the Democratic Republic of the Congo: about 5 billion. Sani Abacha of Nigeria: 2 to 5 billion.

None of them kept the money at home. The Marcos fortune was found in Swiss bank accounts held in the names of foundations in Liechtenstein, and in property in New York. Switzerland returned 684 million dollars to the Philippines in 2004, eighteen years after Marcos fell. Abacha's money went through banks in London, New York, Switzerland, Luxembourg, Liechtenstein and Jersey. More than 3 billion dollars has been traced. Jersey was still returning some of it in 2020, twenty-two years after his death.

Teodorin Obiang, the son of the president of Equatorial Guinea and himself its vice-president, was convicted in France of buying a mansion in Paris, sports cars and art with public money. His official salary was under 100,000 dollars a year.

Recovery is slow and partial because each country where the money sits applies its own law to the question of giving it back.
""", p="Indonesia, the Philippines, the Democratic Republic of the Congo, Nigeria and Equatorial Guinea", y="1965 to 2021", at=(60, 15), z=1.7,
    arcs=[("Manila", "Zurich"), ("Abuja", "London"), ("Abuja", "St Helier"), ("Kinshasa", "Geneva")], pins=[("Manila", "Marcos"), ("Abuja", "Abacha"), ("Kinshasa", "Mobutu"), ("Zurich", "Swiss banks"), ("London", "London banks"), ("Paris", "Obiang's mansion")],
    add={"Indonesia": 0, "Philippines": 0, "Congo, Dem. Rep.": 0, "Nigeria": 0, "Equatorial Guinea": 0}, src=W + "Kleptocracy", ex=["tiklepto", "abacha"], pl=["ti", "star"]),
  S("Regional Example: 1MDB", """
1Malaysia Development Berhad, known as 1MDB, was a fund owned by the government of Malaysia. Between 2009 and 2015 it borrowed about 6.5 billion dollars by selling bonds, most of them arranged by the American bank Goldman Sachs, to invest in energy and property.

The United States Department of Justice later found that more than 4.5 billion dollars had been stolen from it.

The money left through shell companies. One was registered in the Seychelles. Another, in the British Virgin Islands, was given a name almost identical to that of a real state investment company in Abu Dhabi that the fund was supposed to be paying. Others were in Curaçao. Their accounts were at private banks in Singapore, Switzerland and Luxembourg.

About 681 million dollars reached the personal bank account of Malaysia's prime minister, Najib Razak. Other money bought a 250 million dollar yacht, paintings by Monet and Van Gogh, a share of a New York hotel, jewellery, and the financing of a Hollywood film about financial fraud.

Najib lost an election in 2018 and was later imprisoned. Goldman Sachs paid more than 2.9 billion dollars in penalties in 2020. Singapore closed the local branches of two Swiss banks. The financier at the centre of the scheme held a passport bought from Saint Kitts and Nevis and has not been found.
""", reg=True, p="Kuala Lumpur, the Seychelles, Singapore, Switzerland and the United States", y="2009 to 2020", at=(40, 20), z=1.6,
    arcs=[("Kuala Lumpur", "Victoria"), ("Victoria", "Singapore"), ("Singapore", "Zurich"), ("Zurich", "New York"), ("New York", "Los Angeles")],
    pins=[("Kuala Lumpur", "1MDB, Kuala Lumpur"), ("Victoria", "Shell company, Seychelles"), ("Singapore", "Private banks, Singapore"), ("Zurich", "Private banks, Switzerland"), ("New York", "Property, New York"), ("Los Angeles", "Film, Los Angeles")],
    add={"Malaysia": 0}, src=W + "1Malaysia_Development_Berhad_scandal", ex=["onemdb"], pl=["goldman", "usdoj"]),
  S("Regional Example: The President's Daughter", """
Isabel dos Santos is the daughter of José Eduardo dos Santos, who ruled Angola from 1979 to 2017. She was for years described as the richest woman in Africa, with a fortune put at more than 2 billion dollars. Most Angolans live on a few dollars a day.

In January 2020 the International Consortium of Investigative Journalists published more than 700,000 documents from her businesses, known as the Luanda Leaks. They showed that her fortune came largely from deals with the Angolan state under her father: a stake in the state diamond trade, a share of the mobile phone licence, land in the capital, and finally the chair of the state oil company.

She and her husband held their interests through more than 400 companies in 41 countries. Ninety-four were in secrecy centres such as Malta, Mauritius and Hong Kong.

The documents also showed who built and maintained the structure. Large accounting and consulting firms, among them PwC and the Boston Consulting Group, advised her companies, audited their accounts and helped move the money, during years when banks were turning her away as too great a risk.

Angola has charged her with embezzlement. She denies wrongdoing and lives abroad. The head of PwC said he was shocked, and the firm ended its work for her.
""", reg=True, p="Luanda, Lisbon, Malta and Dubai", y="1999 to 2020", at=(15, 20), z=2.3, arcs=[("Luanda", "Lisbon"), ("Luanda", "Valletta"), ("Luanda", "Dubai")], pins=[("Luanda", "Luanda"), ("Lisbon", "Lisbon"), ("Valletta", "Malta"), ("Dubai", "Dubai")],
    add={"Angola": 0}, src="https://www.icij.org/investigations/luanda-leaks/", ex=["luanda"], pl=["icij", "pwc", "bcg"]),
  S("Aid Arrives, and Deposits Abroad Rise", """
In 2020 three economists, one of them on the staff of the World Bank, published a study of the Bank's own aid.

They looked at the 22 countries that depend most on World Bank aid, and at official figures on how much money people from each of those countries hold in banks abroad. The figures separate deposits in secrecy centres such as Switzerland, Luxembourg, the Cayman Islands and Singapore from deposits in ordinary countries such as Germany or France.

In the three months when a country received a large payment of aid, deposits held by its people in secrecy centres rose. Deposits in ordinary countries did not. The rise could not be explained by wars, disasters or financial crises.

The size of the rise suggested that about 7.5 per cent of the aid, on average, ended in accounts in secrecy centres. For the countries most dependent on aid, the share was about 15 per cent.

The data cannot name the account holders. But the only people with access to aid money as it arrives, and the means to open an account in Zurich, are those who govern.

The study was reported to have been held back inside the Bank before it was released. Its chief economist left shortly before publication.
""", y="1990 to 2010", p="22 countries that depend most on World Bank aid", at=(20, 5), z=1.8, w=0, m="No country is shaded, because the study reports its result for 22 countries together and not for each one. The ringed bodies are those the text names.",
    src="https://documents.worldbank.org/en/publication/documents-reports/documentdetail/493201582052636710/elite-capture-of-foreign-aid-evidence-from-offshore-bank-accounts", ex=["elitecapture"], pl=["worldbank", "bis"]),
 ],
 src=[{"t": "Transparency International, Global Corruption Report 2004", "u": "https://www.transparency.org/en/publications/global-corruption-report-2004-political-corruption"}, {"t": "ICIJ, Luanda Leaks (2020)", "u": "https://www.icij.org/investigations/luanda-leaks/"},
      {"t": "Andersen, Johannesen and Rijkers, Elite Capture of Foreign Aid: Evidence from Offshore Bank Accounts (World Bank, 2020)", "u": "https://documents.worldbank.org/en/publication/documents-reports/documentdetail/493201582052636710/elite-capture-of-foreign-aid-evidence-from-offshore-bank-accounts"}],
 dg=["klepto", "shell", "bank", "bigfour", "dirty", "poorcountry"]))

FLOWS.append(F("laundro", 3, "The Laundromats",
 "Turning the proceeds of crime into money that can be spent is called laundering. It runs through ordinary banks, and the banks have been warned each time.",
 """
Money from crime is no use to a criminal until it can be spent without raising questions. The process of giving it an innocent history is called money laundering. It has three steps.

<b>Placement</b> is getting the money into a bank at all. <b>Layering</b> is moving it through so many accounts, companies and countries that no one can follow it back. <b>Integration</b> is bringing it out at the end as something normal: the sale price of a company, a loan repaid, a house.

The kit from Chapter 2 exists for the second step. A shell company can send money to another shell company for consulting services that were never provided. That company can lend it to a third. Each transfer looks like business. Each crosses a border, so that any investigator must ask a different country for help at each step.

Banks are required by law to know their customers and to report anything suspicious. The cases in this chapter are not stories of criminals deceiving banks. In each one the bank had been told, by its own staff or by a regulator, and went on.

Journalists use the word laundromat for a ready-made network of shell companies and bank accounts that many different criminals can pay to use.
""",
 "The first slide shows layering with dollars, so the cases that follow are easy to read. The second follows the largest case yet found, through one small branch of a respected bank. The third shows two networks rented out to many users, and the kind of company they were built from. The fourth sets the reports banks filed beside the business they kept doing.",
 "Laundering moves criminal money through chains of shell companies and ordinary banks. In the largest cases the banks had been warned.",
 [
  S("Layering, With Numbers", """
An official in Country R has taken 10 million dollars in bribes. It is in an account at a small local bank, in the name of a company owned on paper by the official's driver.

<b>Step one.</b> The driver's company signs a contract to buy 10 million dollars of building materials from Alpha Ltd, a shell company registered in Britain whose listed owners are two more companies in the Seychelles. No materials exist. The money moves to Alpha's account at a bank in a Baltic country.

<b>Step two.</b> Alpha lends 10 million dollars to Beta Ltd, a shell company in the British Virgin Islands, with an account in Cyprus. A loan agreement is drawn up.

<b>Step three.</b> Beta buys a flat in London for 4 million dollars and shares for 6 million. It rents out the flat.

The official now controls property and shares in a rich country. If a bank asks where Beta's money came from, there is a loan agreement. If it asks about Alpha, there is a sales contract.

The fees are small. The three companies cost a few thousand dollars. A network that launders for others typically charges a few per cent of the amount.

To undo it, a prosecutor in Country R would need help from Britain, the Seychelles, the Baltic country, the British Virgin Islands and Cyprus, and would need their own government to want the case brought.
""", w=1),
  S("Regional Example: One Branch in Estonia", """
Danske Bank is the largest bank in Denmark, a country that regularly appears at the top of rankings of the least corrupt. In 2007 it bought a bank that had a branch in Tallinn, the capital of Estonia.

Between 2007 and 2015 about 200 billion euros passed through the accounts of some 15,000 foreign customers of that one branch. Most were from Russia and other former Soviet states. The sum was several times the size of Estonia's whole yearly output. The bank later concluded that a large part of it was suspicious.

Many of the customers were British companies of a kind called limited liability partnerships, owned by further companies in offshore centres, so that no person's name appeared.

Russia's central bank warned the Danish authorities in 2007. In 2013 a manager at the branch, Howard Wilkinson, sent four reports to senior executives in Copenhagen describing what he had found. The foreign customer business was closed in 2015.

The affair became public in 2017. The chief executive resigned. In 2022 the bank pleaded guilty to fraud in the United States and agreed to pay about 2 billion dollars. Its Estonian branch had been its most profitable for its size.

The money was not kept in Estonia. It was sent on through large banks in Germany and the United States, which processed the payments in dollars.
""", reg=True, p="Tallinn, Estonia", y="2007 to 2015", at="Tallinn", z=3.6, arcs=[("Moscow", "Tallinn"), ("Baku", "Tallinn"), ("Tallinn", "Frankfurt"), ("Frankfurt", "New York")],
    pins=[("Tallinn", "Danske Bank branch, Tallinn"), ("Copenhagen", "Danske Bank head office"), ("Moscow", "Moscow"), ("Frankfurt", "Frankfurt"), ("New York", "New York")],
    add={"Estonia": 0, "Denmark": 0}, src=W + "Danske_Bank_money_laundering_scandal", ex=["danske"], pl=["danske", "deutsche", "usdoj"]),
  S("Regional Example: Two Networks for Hire", """
The <b>Russian Laundromat</b> moved between 20 and 80 billion dollars out of Russia from 2010 to 2014. It used a trick that turned a court into a tool. One shell company would pretend to lend money to another, with a Russian company and a citizen of Moldova as guarantors. The borrower would fail to repay. Because a Moldovan was involved, the case went to a court in Moldova, where a judge ordered the Russian company to pay the debt. The money, now covered by a court order, was paid into a bank in Moldova, moved to a bank in Latvia, which is inside the European Union, and from there went anywhere. Reporters traced payments to 5,140 companies with accounts at 732 banks in 96 countries.

The <b>Azerbaijani Laundromat</b> moved 2.9 billion dollars from 2012 to 2014 through four companies registered in Britain. Part of the money paid European politicians who then spoke well of Azerbaijan's government.

Both networks were built from one kind of British company: the limited partnership, especially the Scottish kind. It could be formed for a small fee, owned by anonymous companies offshore, and was not required to file accounts or pay tax if it did no business in Britain. A British address made it look respectable to a bank.
""", reg=True, p="Moscow, Chisinau, Riga and London", y="2010 to 2014", at=(20, 52), z=3.2, arcs=[("Moscow", "Chisinau"), ("Chisinau", "Riga"), ("Riga", "London"), ("Baku", "London")],
    pins=[("Moscow", "Moscow"), ("Chisinau", "Courts and banks, Moldova"), ("Riga", "Banks, Latvia"), ("London", "British partnerships"), ("Baku", "Baku")],
    add={"Russia": 0, "Moldova": 0, "Latvia": 0, "United Kingdom": 0, "Azerbaijan": 0}, src="https://www.occrp.org/en/project/the-russian-laundromat-exposed", ex=["ruslaundromat", "azlaundromat"], pl=["occrp", "companieshouse"]),
  S("The Banks Reported It, and Went On", """
A bank in the United States that sees a suspicious payment must file a report with a Treasury office called FinCEN. Filing the report protects the bank. It does not have to stop serving the customer.

In 2020 more than 2,100 of these reports were leaked. They covered about 2 trillion dollars of payments made between 1999 and 2017, which the banks' own staff had flagged as possibly criminal. The reports showed five of the world's largest banks moving money for people they had already reported, in some cases for years, and in some cases after being fined for doing the same thing before.

Fines are the usual result. In 2012 HSBC admitted that its Mexican arm had let the Sinaloa drug cartel deposit at least 881 million dollars. Cash had been delivered in boxes made to fit the bank's teller windows. HSBC paid 1.9 billion dollars, about five weeks of its profit. No one was charged. Officials said afterwards that they had feared a prosecution might damage the financial system.

The United Nations estimates that between 2 and 5 per cent of the world's output, 800 billion to 2 trillion dollars, is laundered each year. Less than 1 per cent of it is seized.

At that rate of seizure, laundering is not a risk for criminals. It is a fee.
""", y="1999 to 2020", p="The United States and Mexico", at=(-90, 32), z=2.8, pins=[("Washington", "FinCEN"), ("New York", "New York banks")], add={"United States": 0, "Mexico": 0},
    src="https://www.icij.org/investigations/fincen-files/", ex=["fincenfiles", "hsbc2012"], pl=["fincen", "hsbc", "jpmorgan", "deutsche", "icij", "unodc"]),
 ],
 src=[{"t": "Wikipedia, Danske Bank money laundering scandal", "u": W + "Danske_Bank_money_laundering_scandal"}, {"t": "OCCRP, The Russian Laundromat Exposed", "u": "https://www.occrp.org/en/project/the-russian-laundromat-exposed"},
      {"t": "ICIJ, FinCEN Files (2020)", "u": "https://www.icij.org/investigations/fincen-files/"}, {"t": "UN Office on Drugs and Crime, Money laundering", "u": "https://www.unodc.org/unodc/en/money-laundering/overview.html"}],
 dg=["crime", "shell", "bank", "agent", "dirty", "fatf"]))

FLOWS.append(F("bribe", 3, "Bribes, Sanctions and Smuggling",
 "A bribe paid by a large company, a tanker carrying banned oil and a dealer selling arms to a war all need the same thing: a seller and a buyer who cannot be named.",
 """
The last two chapters followed money after a crime. This one is about crimes that cannot be committed at all without an offshore structure.

A company that wants to bribe a minister cannot pay the minister from its own account. The payment would be in its books and its auditors would see it. It needs a second set of accounts that are not officially its own, and a company to receive the money that is not officially the minister's.

A country under sanctions cannot sell its oil under its own name, or buy weapons. It needs ships and trading firms that appear to belong to someone else.

A smuggler of arms, drugs, timber or wildlife needs planes and ships that cannot be traced back, and a way to be paid.

In each case the tools are the ones this map has already described. The only thing that changes is the cargo.
""",
 "The first slide shows that large companies, not only criminals, have run their bribery through offshore structures built for the purpose. The second shows sanctions being evaded with ships that change flag, which leads into the chapter on shipping. The third takes the city that has become the main meeting place for all of these trades.",
 "Corporate bribery, sanctions evasion and smuggling all depend on companies, accounts and ships whose owners are not recorded.",
 [
  S("The Bribe Needs a Shell", """
In 2011 the World Bank and the United Nations studied 150 large corruption cases from around the world. In almost all of them, a company or trust had been used to hide who received the money. The country whose companies appeared most often was the United States.

Some of the largest companies in the world have built their own systems for it.

<b>Siemens</b>, the German engineering group, admitted in 2008 to paying about 1.4 billion dollars in bribes in dozens of countries. It kept the money in accounts in Switzerland and Liechtenstein that did not appear in its books. It paid 1.6 billion dollars in penalties.

<b>Odebrecht</b>, a Brazilian construction group, admitted in 2016 to paying 788 million dollars in bribes in twelve countries. It ran a department for the purpose, with its own computer system, and bought a bank in the Caribbean island of Antigua to make the payments.

<b>Glencore</b>, the Swiss commodity trader, pleaded guilty in 2022 to bribing officials in seven countries, most of them in Africa, to win oil and mining contracts. It paid more than 1.1 billion dollars.

In each case the bribes bought contracts worth many times their cost, and the public in the country concerned paid inflated prices for roads, power stations and oil.
""", p="Germany, Brazil and Switzerland", y="2008 to 2022", at=(-15, 20), z=1.7, pins=[("Zurich", "Glencore, Switzerland"), ("St John's", "Odebrecht's bank, Antigua"), ("Vaduz", "Accounts in Liechtenstein")],
    add={"Germany": 0, "Brazil": 0, "Switzerland": 0}, src="https://star.worldbank.org/publications/puppet-masters", ex=["puppet", "odebrecht"], pl=["star", "worldbank", "siemens", "odebrecht", "glencore", "usdoj"]),
  S("Sanctions: A Fleet With No Owner", """
When a government places sanctions on a country, it forbids its own companies and banks to trade with it. The target then needs intermediaries who seem to have nothing to do with it.

Since 2022, when Western countries restricted the sale of Russian oil, a large group of old tankers has carried it anyway. Estimates of the number run from 600 to more than 1,000 ships. It is called the shadow fleet. Iran and Venezuela use the same ships and methods.

Each tanker is typically owned by a company that owns nothing else, registered in the Seychelles, the Marshall Islands or Dubai, and formed weeks before the ship was bought. The ship sails under the flag of a country that asks few questions, such as Gabon, Cameroon, Palau or the Cook Islands. When a flag is withdrawn, the ship takes another. Some have changed flag several times in a year.

A count of 1,445 ships placed under sanctions by the United States found that a third flew the flags of open registers, led by Panama with 260.

The tankers are old and poorly insured. Several have broken down or spilled oil in European waters. When that happens there is, in law, no one to send the bill to.

The next part of the map explains how a ship comes to fly the flag of a country it has never visited.
""", p="The Baltic Sea to Asia", y="2022 to today", at=(45, 35), z=2.1, pins=[("Victoria", "Owning companies: Seychelles"), ("Dubai", "Traders: Dubai"), ("Majuro", "Marshall Islands")], add={"Russia": 0, "Iran": 0, "Venezuela": 0},
    src=W + "Russian_shadow_fleet", ex=["shadowfleet"], pl=["imo", "ofac"]),
  S("Regional Example: Dubai", """
Dubai, one of the seven United Arab Emirates, has become the place where the trades in this part of the map meet. The United Arab Emirates scores 79 on the secrecy index, the highest of any country.

Three things draw the business. Dubai has about thirty free zones, each with its own company register and rules. It has a property market open to foreigners who pay in cash. And it is the largest centre for trading gold outside the West. A great deal of gold mined by hand in Africa, including in war zones, is flown to Dubai, refined and sold on as clean.

The United Arab Emirates sells long-term residence to anyone who buys property above a set value. It has no income tax, and has often been slow to hand over people wanted abroad.

The property leak described in Chapter 12 found homes owned by people wanted for drug trafficking, by politicians accused of theft, and by people under sanctions.

In 2022 the international body that sets rules against money laundering placed the United Arab Emirates on its list of countries with serious weaknesses. It was removed from the list in February 2024.

In the Tax Justice Network's count for 2023, the United Arab Emirates received more shifted company profit than any place except Singapore, Ireland, Switzerland and Hong Kong.
""", reg=True, p="Dubai, United Arab Emirates", y="2018 to 2024", at="Dubai", z=4.6, add={"United Arab Emirates": 0}, pins=[("Dubai", "Dubai")], src="https://www.occrp.org/en/project/dubai-unlocked", ex=["dubai", "fsi"], pl=["occrp", "fatf", "dmcc"]),
 ],
 src=[{"t": "World Bank and UNODC, The Puppet Masters: How the Corrupt Use Legal Structures to Hide Stolen Assets (2011)", "u": "https://star.worldbank.org/publications/puppet-masters"}, {"t": "Wikipedia, Russian shadow fleet", "u": W + "Russian_shadow_fleet"},
      {"t": "OCCRP, Dubai Unlocked (2024)", "u": "https://www.occrp.org/en/project/dubai-unlocked"}],
 dg=["crime", "multinational", "shell", "flag", "zone", "dirty", "fatf"]))

FLOWS.append(F("banks", 3, "The People Who Build It",
 "No one sets up an offshore structure alone. It is built by law firms, banks and the four largest accounting firms, most of them based in rich countries.",
 """
Every chapter so far has had the same people in the background. The owner of a hidden fortune did not draft a trust deed. The multinational did not design its own arrangement in Ireland. The official did not know how to register a company in the Seychelles. Each of them paid a professional.

Four kinds of firm do the work. <b>Law firms</b> design the structure and write the documents. <b>Company formation agents</b>, also called corporate service providers, register the companies and supply the address and the hired directors. <b>Banks</b> open the accounts and move the money. <b>Accounting firms</b> design the tax arrangements of large companies and then, as auditors, sign the accounts that result.

Researchers call them enablers. They matter to this story for a practical reason. There are millions of offshore companies and their owners are spread across the world, but the enablers are few, well known, licensed, and mostly based in a handful of rich cities. A government that wanted to end the trade would not need to find the customers. It would need only to regulate the sellers.
""",
 "The first slide shows how many other firms stood behind one law firm in Panama, which is the real size of the trade. The second shows the four accounting firms designing tax arrangements for companies and tax laws for governments, sometimes at once. The third compares what banks have paid in penalties with what they kept. The fourth maps where the intermediaries in the leaks were based, which answers the question of where the system could be closed.",
 "Offshore structures are built by a small number of law firms, formation agents, banks and accounting firms, most of them in rich countries.",
 [
  S("Regional Example: One Law Firm in Panama", """
Mossack Fonseca was a law firm in Panama City with offices in more than 35 countries. In 2016 a source who has never been named gave 11.5 million of its internal files to a German newspaper. They became known as the Panama Papers.

The files covered 214,488 offshore companies that the firm had created over forty years. More than half were registered in the British Virgin Islands.

The firm seldom dealt with the real owners. Its customers were other professionals: more than 14,000 banks, law firms and company agents around the world, who ordered companies on behalf of their own clients. More than 500 banks were among them. HSBC and its affiliates ordered more than 2,300 companies. UBS and Credit Suisse ordered more than 1,100 each.

So one firm in Panama was the workshop for much of the world's private banking industry. And it was the fourth largest firm of its kind, not the first.

The prime minister of Iceland resigned within days. The prime minister of Pakistan was removed by his country's supreme court. Governments have since recovered more than 1.3 billion dollars in unpaid tax and penalties.

Mossack Fonseca closed in 2018. In 2024 a court in Panama acquitted its two founders and 26 other defendants of money laundering.
""", reg=True, p="Panama City", y="1977 to 2024", at="Panama City", z=3.8, arcs=[("Panama City", "Road Town"), ("Zurich", "Panama City"), ("London", "Panama City"), ("Hong Kong", "Panama City")],
    pins=[("Panama City", "Mossack Fonseca"), ("Road Town", "British Virgin Islands"), ("Zurich", "Swiss banks"), ("London", "London"), ("Hong Kong", "Hong Kong")], add={"Panama": 0},
    src="https://www.icij.org/investigations/panama-papers/", ex=["panama", "mfacquit"], pl=["mossfon", "icij", "hsbc", "ubs", "creditsuisse"]),
  S("The Four Accounting Firms", """
Four firms audit almost every large company in the world: Deloitte, PwC, EY and KPMG. Together they earn more than 200 billion dollars a year and have offices in nearly every offshore centre, however small.

They do two jobs that pull against each other. They sell tax planning to multinationals. And they sign those companies' accounts as independent auditors, telling investors and governments that the figures can be trusted.

Their tax work is visible in the leaks. The Luxembourg agreements in Chapter 6 were prepared by PwC. The Isle of Man jet scheme in Chapter 12 involved EY. In 2005 KPMG admitted in the United States to criminal wrongdoing for selling tax shelters that created 11 billion dollars of false losses, and paid 456 million dollars.

They also advise governments. Staff from the four firms are lent to finance ministries to help write tax laws, and return to advise clients on the same laws. In 2023 it emerged that a PwC partner in Australia, while advising the government in confidence on new rules against tax avoidance by multinationals, had passed the details to colleagues, who used them to win clients wishing to get around the rules before they took effect.

None of the four has lost its licence to audit in any major country over its tax work.
""", p="London, New York and Amsterdam", y="2005 to 2023", at=(-40, 45), z=2.2, pins=[("London", "Deloitte, PwC and EY, London"), ("Amsterdam", "KPMG, Amstelveen"), ("Canberra", "Australian Treasury")],
    src=W + "Big_Four_accounting_firms", ex=["luxleaks", "kpmg2005", "pwcaus"], pl=["pwc", "deloitte", "ey", "kpmg"]),
  S("The Banks: Penalties and Profit", """
The same banks appear throughout this map. It is useful to set them side by side.

<b>UBS:</b> 780 million dollars in 2009 for helping Americans hide accounts, and a further 3.7 billion euros ordered by a French court in 2019 for the same conduct in France, later reduced. <b>Credit Suisse:</b> 2.6 billion dollars in 2014. <b>HSBC:</b> 1.9 billion dollars in 2012 for laundering in Mexico. <b>Danske Bank:</b> about 2 billion dollars in 2022. <b>Julius Baer:</b> 547 million dollars in 2016. <b>Goldman Sachs:</b> 2.9 billion dollars in 2020 for its part in 1MDB.

The sums are large, but they are paid by the bank's shareholders years after the event. They are small beside the profits of the years in question. Very few individuals have been convicted. In most of these cases the bank signed an agreement under which the charges were dropped after a period of good behaviour.

In 2022 a leak of Credit Suisse records covering 30,000 customers showed that the bank had gone on holding accounts for people convicted of bribery, money laundering and drug trafficking, and for the families of rulers accused of theft, long after its guilty plea.

Credit Suisse collapsed in 2023 and was taken over by UBS. The combined bank manages more private wealth than any other outside the United States.
""", p="Zurich, London, Copenhagen and New York", y="2009 to 2023", at=(-30, 48), z=2.5, pins=[("Zurich", "UBS, Credit Suisse, Julius Baer"), ("London", "HSBC"), ("Copenhagen", "Danske Bank"), ("New York", "Goldman Sachs")],
    src=W + "Suisse_secrets", ex=["ubs2009", "hsbc2012", "suissesecrets"], pl=["ubs", "creditsuisse", "hsbc", "danske", "juliusbaer", "goldman"]),
  S("Where the Intermediaries Are", """
The leaked files in the journalists' database name 26,768 intermediaries: the banks, law firms and agents that ordered offshore companies for clients. The map shows where they were based.

Hong Kong has the most, 4,911. Britain has 2,111, the United States 1,550, Switzerland 1,340, Taiwan 1,324 and Singapore 1,322.

The well-known island centres are far down the list. The firms that sell offshore structures are not on the islands. They are in the financial districts of rich economies, close to their customers, and they order from the islands as a shop orders from a warehouse.

This changes the answer to a question often asked about offshore, which is how large countries could ever control what small sovereign islands do. Most of the trade passes through firms that large countries already license. Lawyers in London and bankers in New York who set up structures for clients are subject to the law of the place where they sit.

In most rich countries lawyers and accountants are still under lighter rules against money laundering than banks are, or are supervised only by their own professional bodies.
""", y="2013 to 2021", p="Every country and territory in the database", data="icij_i", src=ICIJDB, ex=["icijdb"], pl=["icij", "trident", "asiaciti", "alcogal"]),
 ],
 src=[{"t": "ICIJ, The Panama Papers (2016)", "u": "https://www.icij.org/investigations/panama-papers/"}, {"t": "Wikipedia, Big Four accounting firms", "u": W + "Big_Four_accounting_firms"},
      {"t": "OCCRP, Suisse Secrets (2022)", "u": "https://www.occrp.org/en/project/suisse-secrets"}, {"t": "ICIJ, Offshore Leaks Database", "u": ICIJDB}],
 dg=["lawfirm", "agent", "bank", "bigfour", "nominee", "patron"]))
