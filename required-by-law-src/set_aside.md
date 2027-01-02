# Entries taken off the map

Seventeen entries were taken off on 1 January 2027 because they had little effect beyond their own case or country, and seventeen with worldwide reach went in (`inst_f.py`). Nothing here is read by the build. To put one back, copy its fields into an `inst_` file, its account into a `writeups_` file, its paragraph into `reach.txt`, its people into `people.py`, `who.py` and `places.py`, and, for an entry in grey, its letter into `grey.py` (see the README).

## Corporations Law, article 154 (Brazil)

```python
I("co", 0, "S", 1976, "Corporations Law, article 154 (Brazil)", "Brasília", "Brazil", "National Congress Palace",
  "Says a company officer must pursue the company's interests while meeting the requirements of the public good and the social function of the company.",
  "Brazil's law treats property, including a company, as carrying a social function.",
  wp="", url="https://www.planalto.gov.br/ccivil_03/leis/l6404consol.htm")
```

Grey letter: `P`

Account (`writeups_`):

Brazilian law treats all property as carrying a social function, and a company is property. So its officers are told to pursue the company's interests while meeting the requirements of the public good.

Reach (`reach.txt`, grade 0):

Few people outside Brazil have heard of this article, and no other country is known to have copied it. It shows that the shareholder rule was never the only one available. The largest economy in Latin America has told company officers since 1976 to serve the public good as well, and its history since then shows how little such words do when nobody is given the right to enforce them.


## Ok Tedi Mine Continuation Act (Papua New Guinea)

```python
I("en", 1, "S", 2001, "Ok Tedi Mine Continuation Act (Papua New Guinea)", "Ok Tedi mine", "Papua New Guinea", "Ok Tedi Mine",
  "Let the mining company BHP leave the Ok Tedi copper and gold mine, whose waste had been released into the river system since 1984, and gave it legal immunity for the environmental damage.",
  "The government said the mine provided a large share of national revenue and closing it early would do more harm. BHP gave its 52 per cent share to a development fund.",
  "Parliament removed the immunity in 2013. About 50,000 people live along the rivers the waste has affected.",
  "A", wp="Ok Tedi environmental disaster")
```

More people: `[('Mekere Morauta', 'Prime Minister of Papua New Guinea when the Act was passed'), ("Peter O'Neill", 'Prime Minister; had Parliament remove the immunity in September 2013')]`

Account (`writeups_`):

From 1984 the Ok Tedi copper and gold mine released its waste into the rivers of western Papua New Guinea, where about 50,000 people live. In 2001 the government of Mekere Morauta passed an Act that let the mining company BHP leave, with legal immunity for the damage. The mine brought in a large share of the country's revenue, and closing it early would have done more harm, the government held. BHP gave its 52 per cent share to a development fund.

Parliament took the immunity away in September 2013, under Peter O'Neill.

Reach (`reach.txt`, grade 0):

The Act had no influence on the law of other countries and was later reversed. What gives it a place here is the pattern. When a mine has done damage that cannot be repaired, the company leaves, a fund or a government takes over what remains, and a law or contract closes the claims. Bougainville, in the same country, was left by Rio Tinto in 1989 with no clean-up at all.

- Mekere Morauta (at Parliament House, Port Moresby, `'National Parliament House, Port Moresby'`). Prime Minister of Papua New Guinea from 1999 to 2002. His government passed the 2001 Act that let BHP leave the Ok Tedi mine with immunity from claims over the waste it had put into the river.
- Peter O'Neill (at Parliament House, Port Moresby, `'National Parliament House, Port Moresby'`). Prime Minister of Papua New Guinea from 2011 to 2019. On the two rules here he acted against them: his government removed the mining company BHP's immunity over the Ok Tedi mine in 2013, and he tabled the inquiry into the land leases and promised to cancel them. Many leases stayed.

## Bennis v. Michigan

```python
I("cr", 1, "R", 1996, "Bennis v. Michigan", "Detroit, Michigan", "United States", "Detroit",
  "Upheld the forfeiture of a car that a woman owned jointly with her husband, after he used it without her knowledge to commit an offence.",
  "The court said a long line of cases allows property to be forfeited for the use made of it, whoever owns it, and that this gives owners a reason to take care.",
  "An owner cannot take care against something she does not know about. Four years later Congress wrote a defence for innocent owners into the federal forfeiture law.",
  "A", wp="Bennis v. Michigan", ch="state", sc=True)
```

Account (`writeups_`):

Tina Bennis owned a car with her husband. He used it without her knowledge to commit an offence in Detroit, and the police took it. In 1996 Chief Justice William Rehnquist held that she was owed nothing for her share. A long line of cases allows property to be forfeited for the use made of it, whoever owns it, which gives owners a reason to take care.

An owner cannot take care against something she does not know about. Four years later Congress wrote a defence for innocent owners into the federal forfeiture law.

Reach (`reach.txt`, grade 0):

No other country has taken anything from this ruling, and Congress has since softened it at the federal level. It is on the map as the clearest statement of what makes forfeiture possible: the case is brought against the thing and not the person, so the owner's innocence is no answer. Many states still work that way.


## Timbs v. Indiana

```python
I("cr", 0, "R", 2019, "Timbs v. Indiana", "Marion, Indiana", "United States", "Marion, Indiana",
  "Held that the constitution's ban on excessive fines applies to state governments, in a case where a state seized a vehicle worth four times the maximum fine for the offence.",
  "The court said protection against excessive fines has been part of English and American law since Magna Carta.",
  wp="Timbs v. Indiana")
```

Grey letter: `P`

Account (`writeups_`):

Tyson Timbs was convicted of selling a small amount of heroin. Indiana took his car, which was worth four times the largest fine he could have been given. In 2019 the Supreme Court held without dissent that the constitution's ban on excessive fines binds the states as well. The protection goes back to Magna Carta.

Reach (`reach.txt`, grade 0):

The case is a limit on American states and has no effect elsewhere. Its worth to this map is as a check on the forfeiture rules in red, and a modest one, since it took the owner seven years and a trip to the Supreme Court to keep a used car. Most people whose property is seized never get in front of a judge.


## The immigration detention bed quota

```python
I("cr", 1, "S", 2009, "The immigration detention bed quota", "Stewart Detention Center, Lumpkin, Georgia", "United States", "Stewart Detention Center",
  "A line in the yearly spending law that required the immigration agency to maintain a set number of detention beds every day: 33,400 from the 2010 budget year and 34,000 from 2012.",
  "Members of Congress said it ensured the agency used the enforcement capacity it was given.",
  "No other law enforcement agency has been told by statute how many people to hold. About seven in ten people in immigration detention are held in privately run centres, whose owners are paid by the bed. Congress dropped the wording in 2017.",
  "A", wp="Immigration detention in the United States",
  ppl=[("Robert Byrd", "Senator for West Virginia, chairman of the Appropriations Committee; put the quota into the 2010 spending law")])
```

Account (`writeups_`):

From 2009 the yearly spending law required the American immigration agency to keep a set number of detention beds every day: 33,400 at first, and 34,000 from 2012. Senator Robert Byrd, chairman of the Appropriations Committee, had put the line in. Its defenders in Congress wanted to be sure the agency used the capacity it was given.

No other law enforcement agency has been told by statute how many people to hold. About seven in ten people in immigration detention are in privately run centres such as Stewart in Lumpkin, Georgia, whose owners are paid by the bed. Congress dropped the wording in 2017.

Reach (`reach.txt`, grade 0):

No other government is known to have written such a number into its law, and it is gone from this one. The idea survives in contracts. Private prison companies in the United States have obtained promises from states to keep their buildings as much as 90 per cent full or pay for the empty beds, and companies from the same industry run detention centres in Britain and Australia.

- Robert Byrd (at the United States Capitol, Washington, DC, `'United States Capitol'`). Senator for West Virginia and chairman of the Senate Appropriations Committee. In 2009 he put into the homeland security budget the requirement that the immigration service keep at least 33,400 detention beds filled every day.

## Federal Accountability Act (Canada)

```python
I("po", 0, "S", 2006, "Federal Accountability Act (Canada)", "Ottawa", "Canada", "Parliament Hill",
  "Bans political donations by corporations and unions in federal politics and caps those by individuals.",
  "Parliament acted after a scandal over government advertising contracts, saying money from organisations should have no place in elections.",
  wp="Federal Accountability Act")
```

Grey letter: `P`

Account (`writeups_`):

After a scandal over government advertising contracts, Canada banned donations by companies and unions in federal politics and set a low cap on what a person may give.

Reach (`reach.txt`, grade 0):

Canada's ban has not been widely copied, though Brazil and some Canadian provinces have taken a similar path. It is here as a comparison. A neighbour of the United States with a similar legal tradition decided that a company is not a citizen and may not pay for politics, and its elections cost a small fraction of the American ones.


## Ban on corporate campaign donations (Supreme Federal Court of Brazil)

```python
I("po", 0, "R", 2015, "Ban on corporate campaign donations (Supreme Federal Court of Brazil)", "Brasília", "Brazil", "Supreme Federal Court",
  "Held that donations by companies to election campaigns violate the constitution.",
  "The court said companies do not vote, and that their money gave economic power an unequal weight in elections.",
  wp="", url="https://portal.stf.jus.br/processos/detalhe.asp?incidente=4136819")
```

Grey letter: `P`

Account (`writeups_`):

Companies do not vote, and their money was giving economic power an unequal weight in elections. On that ground Brazil's Supreme Federal Court held in 2015 that donations by companies to campaigns violate the constitution. The country was then in the middle of the largest corruption scandal in its history, much of it about builders who paid politicians.

Reach (`reach.txt`, grade 0):

The ruling applies to Brazil and has not been followed by courts abroad, though many countries reach the same result by statute. It takes the opposite view from Citizens United on the same question. In its place Brazil set up a large public fund for campaigns, which has problems of its own, and wealthy individuals may still give in their own names.


## Electoral bonds (India)

```python
I("po", 1, "S", 2018, "Electoral bonds (India)", "New Delhi", "India", "Parliament House, New Delhi",
  "Let any person or company buy bearer bonds from the state bank and give them to a political party without the public learning who gave. The same reform removed the cap on company donations.",
  "The government said anonymous bonds bought through a bank would replace cash and keep undeclared money out of politics.",
  "The Supreme Court of India struck the scheme down unanimously in February 2024, holding that it violated voters' right to know who funds parties. The records then published showed bonds worth about 165 billion rupees had been sold, and that the governing party had received about half of the money.",
  "A", wp="Electoral bonds", ch="money",
  ppl=[("Arun Jaitley", "Finance Minister; announced the scheme in the 2017 budget"), ("D. Y. Chandrachud", "Chief Justice of India; led the bench that struck it down")])
```

Account (`writeups_`):

Arun Jaitley, India's finance minister, announced a new way of paying for politics in 2017. Any person or company could buy bearer bonds from the state bank and give them to a party, and the public would not learn who gave. The cap on company donations went at the same time. Bonds bought through a bank, the government promised, would drive out cash of unknown origin.

In February 2024 the Supreme Court, led by Chief Justice D. Y. Chandrachud, struck the scheme down without dissent. Voters have a right to know who funds the parties. The records then published showed that bonds worth about 165 billion rupees had been sold, and that the governing party had received about half of the money.

Reach (`reach.txt`, grade 0):

The scheme was India's own, and it is over. No other country had copied it. It belongs to a worldwide family of arrangements that let companies pay for politics without being seen, of which the American social welfare group is the best known. Among the buyers of the bonds were companies that had been raided by the authorities or that won public contracts around the time they gave.

- Arun Jaitley (at the Finance Ministry, New Delhi, `'Secretariat Building, New Delhi'`; still on the map). India's Finance Minister from 2014 to 2019. He introduced electoral bonds in the 2017 budget, saying they would clean up political funding. They let companies give unlimited sums to parties in secret. In 2016 he renegotiated the tax treaty with Mauritius, so that gains on Indian shares held through the island are taxed in India.
- D. Y. Chandrachud (at the Supreme Court of India, New Delhi, `'Supreme Court of India'`). Chief Justice of India from 2022 to 2024. He ruled against the scheme listed here: his bench struck down electoral bonds in February 2024 and ordered the names of the donors published.

## Special Agricultural and Business Leases (Papua New Guinea)

```python
I("pr", 1, "S", 1996, "Special Agricultural and Business Leases (Papua New Guinea)", "Port Moresby", "Papua New Guinea", "Port Moresby",
  "Let the state lease customary land from its owners and lease it on to a company for up to 99 years, suspending customary rights for that time.",
  "The government said the leases would let landowners turn their land into farming businesses with outside partners.",
  "More than five million hectares, about 12 per cent of the country, were leased in under a decade, mostly to logging companies. A Commission of Inquiry reported in 2013 that of the 42 leases it had examined, only four had the owners' real consent. The prime minister promised to cancel the unlawful leases. Many were still in place years later.",
  "B", wp="Deforestation in Papua New Guinea", ppl=[("Peter O'Neill", "Prime Minister; tabled the Commission of Inquiry's report in 2013 and promised to cancel the leases")])
```

Account (`writeups_`):

Nearly all the land in Papua New Guinea belongs to clans and cannot be sold. Under this scheme the state leased it from them and leased it on to a company for up to 99 years, and the clan's own rights were suspended meanwhile. It was offered as a way for landowners to become partners in farming businesses.

More than five million hectares, about 12 per cent of the country, went this way in under a decade, mostly to logging companies. A commission examined 42 of the leases and found that only four had the owners' real consent. Prime Minister Peter O'Neill tabled its report in 2013 and promised to cancel the unlawful ones. Many were still in place years later.

Reach (`reach.txt`, grade 0):

No other country has copied this scheme, and it is included as one case of something widespread. In the rush for land after 2007 companies obtained customary land in Africa, Asia and the Pacific with papers that looked like consent. Papua New Guinea became the largest exporter of tropical logs in the world, and most of them went to China to be made into floors and furniture for other markets.

- Peter O'Neill (at Parliament House, Port Moresby, `'National Parliament House, Port Moresby'`). Prime Minister of Papua New Guinea from 2011 to 2019. On the two rules here he acted against them: his government removed the mining company BHP's immunity over the Ok Tedi mine in 2013, and he tabled the inquiry into the land leases and promised to cancel them. Many leases stayed.

## Vacant, Fallow and Virgin Lands Management Law (Myanmar)

```python
I("pr", 1, "S", 2012, "Vacant, Fallow and Virgin Lands Management Law (Myanmar)", "Naypyidaw", "Myanmar", "Naypyidaw",
  "Lets the government class land with no registered title as vacant and grant it to investors. A 2018 amendment gave people already on such land six months to apply for a permit or face up to two years in prison for trespass.",
  "The government said idle land should be put to productive use to attract investment in agriculture.",
  "About a third of the country's land falls into the vacant category, most of it in the ethnic minority states, where villages farm by custom without papers and where many people had fled fighting when the deadline ran. The law counts the gain to the investor and not the villagers who were already there.",
  "D", wp="Land grabbing")
```

More people: `[('Thein Sein', 'President of Myanmar; signed the law in 2012'), ('Win Myint', 'President of Myanmar; signed the 2018 amendment')]`

Account (`writeups_`):

Myanmar's government may class land with no registered title as vacant and grant it to investors, under a law signed by President Thein Sein in 2012. Idle land should be put to use, went the reasoning. An amendment signed by President Win Myint in 2018 gave people already living on such land six months to apply for a permit, or face up to two years in prison for trespass.

About a third of the country falls into the category. Most of it is in the ethnic minority states, where villages farm by custom and have no papers. When the deadline ran out many of their people had already fled the fighting.

Reach (`reach.txt`, grade 0):

The law has had no influence on other countries. It is one more version, and a recent one, of the colonial rule that land without papers is empty, and it was inherited almost directly from British regulations on waste land. Rubber, palm oil and mining companies, many of them foreign or tied to the army, were the ones to benefit. The same reasoning stands behind larger entries such as those on Cambodia and Indonesia.

- Thein Sein (at Naypyidaw, `'Naypyidaw'`). President of Myanmar from 2011 to 2016 and a former general. He signed the 2012 law that lets the state class untitled land as vacant and grant it to investors.
- Win Myint (at Naypyidaw, `'Naypyidaw'`). President of Myanmar from 2018 until the coup of 2021. He signed the 2018 amendment that made staying on land classed as vacant a criminal trespass.

## Coal block allocation by committee (India)

```python
I("pr", 1, "S", 1993, "Coal block allocation by committee (India)", "New Delhi", "India", "Supreme Court of India",
  "From 1993 to 2010 a committee of officials gave coal mining rights to private and state companies without an auction, for no payment beyond the ordinary royalty.",
  "The government said steel, cement and power companies needed their own coal quickly, and that an auction would raise the price of electricity.",
  "In 2014 the Supreme Court held that the allocations were arbitrary and unlawful and cancelled 214 of the 218 blocks. The national auditor had estimated the gain handed to the companies at 1.86 trillion rupees. A former coal secretary and several company heads were later convicted.",
  "A", wp="Indian coal allocation scam", ppl=[("R. M. Lodha", "Chief Justice of India; wrote the judgment that cancelled the allocations")])
```

Account (`writeups_`):

From 1993 to 2010 a committee of Indian officials handed out coal mining rights without an auction, for nothing beyond the ordinary royalty. Steel, cement and power companies needed coal quickly, the government argued, and an auction would raise the price of electricity.

The national auditor put the gain to the companies at 1.86 trillion rupees. In 2014 Chief Justice R. M. Lodha held that the allocations had been arbitrary and unlawful, and the court cancelled 214 of the 218. A former coal secretary and several company heads were later convicted.

Reach (`reach.txt`, grade 0):

This was an Indian practice, ended by an Indian court, and nobody abroad took it up. Handing out public minerals cheaply to chosen companies is one of the oldest ways of turning public wealth into private fortunes, and the American mining law, the Russian auctions and the Zambian contracts on this map are better known forms of it. India is the second largest producer of coal in the world.

- R. M. Lodha (at the Supreme Court of India, New Delhi, `'Supreme Court of India'`). Chief Justice of India in 2014. He ruled against the practice listed here: his judgment held the coal allocations of 1993 to 2010 unlawful and cancelled 214 of them.

## Baleni v Minister of Mineral Resources (South Africa)

```python
I("pr", 0, "R", 2018, "Baleni v Minister of Mineral Resources (South Africa)", "Xolobeni", "South Africa", "Xolobeni",
  "The High Court held that the government may not grant a right to mine titanium on the Xolobeni community's land without the community's full and informed consent.",
  "The court said a statute passed to protect people who hold land by custom requires their consent, not just consultation, before they are deprived of it.",
  wp="Xolobeni mine", g="P")
```

Account (`writeups_`):

An Australian company wanted to mine titanium from the dunes at Xolobeni on South Africa's Wild Coast. In 2018 the High Court held that the government may not grant the right without the full and informed consent of the community that lives there. A law passed to protect people who hold land by custom requires more than asking them what they think.

Reach (`reach.txt`, grade 0):

The ruling applies in South Africa and had not yet been followed abroad when this was written. It is a useful counterweight to the land entries in red because of its clarity. Consultation means a company explains what it is about to do, and consent means the community can say no. Most mining laws in the world offer the first and describe it as the second.


## Deep Water Royalty Relief Act

```python
I("en", 1, "S", 1995, "Deep Water Royalty Relief Act", "Port Fourchon", "United States", "Port Fourchon, Louisiana",
  "Let companies that leased deep-water tracts in the Gulf of Mexico from 1996 to 2000 produce set volumes of oil and gas without paying the government its royalty.",
  "Congress said that with oil at about 18 dollars a barrel, companies would not drill in deep water without the incentive.",
  "The relief was meant to stop if prices rose. The leases signed in 1998 and 1999 left out the price limit, and a court later held that the limit could not be applied to any of the leases. Oil passed 100 dollars a barrel. The Government Accountability Office estimated in 2008 that the public would forgo between 21 and 53 billion dollars.",
  "B", wp="Offshore oil and gas in the Gulf of Mexico (United States)", ppl=[("J. Bennett Johnston", "Senator for Louisiana; sponsor of the Act"), ("Bill Clinton", "President; signed the Act on 28 November 1995")])
```

Account (`writeups_`):

Oil was about 18 dollars a barrel in 1995, and companies were not expected to drill in deep water without an incentive. Senator J. Bennett Johnston of Louisiana sponsored an Act, signed by Bill Clinton, that let those leasing tracts in the Gulf of Mexico over the next five years produce set amounts of oil and gas without paying the public its royalty.

The relief was meant to stop if prices rose. The leases signed in 1998 and 1999 left that out, and a court later held that the limit could not be applied to any of them. Oil went past 100 dollars a barrel. In 2008 government auditors estimated that the public would forgo between 21 and 53 billion dollars.

Reach (`reach.txt`, grade 0):

The Act has force only in American waters, and no other country took its error over. Governments everywhere do offer oil companies relief from royalties and tax when prices are low, and the offer tends to outlast the reason for it. The sums lost here were unusually well measured, by government auditors, which is why this case stands for the rest.

- J. Bennett Johnston (at the United States Capitol, Washington, DC, `'United States Capitol'`). Senator for Louisiana, the main onshore base of the Gulf oil industry. He sponsored the 1995 Act that waived royalties on deep-water oil and gas.
- Bill Clinton (at the White House, Washington, DC, `'White House'`; still on the map). President of the United States from 1993 to 2001. He signed five of the rules in red here: the extension of copyright by twenty years, the ban on breaking digital locks, the exemption of financial derivatives from regulation, royalty-free drilling in the deep Gulf of Mexico, and the trade agreement that let investors sue governments.

## Legislative Decrees 1090 and 1064 (Peru)

```python
I("en", 1, "S", 2008, "Legislative Decrees 1090 and 1064 (Peru)", "Bagua", "Peru", "Bagua, Peru",
  "Two of about a hundred decrees issued by the president to carry out a trade agreement with the United States. They removed forest protection from large areas of the Amazon and made it easier to sell communal land.",
  "The president said the Amazon's resources lay idle and that the decrees were needed to bring in investment and meet the terms of the trade agreement.",
  "Indigenous organisations had not been consulted, as a convention Peru had ratified requires. After two months of road blockades, police moved on protesters near Bagua on 5 June 2009 and 33 people died, 23 of them police. Congress repealed both decrees two weeks later.",
  "A", wp="2009 Peruvian political crisis", ppl=[("Alan García", "President of Peru; issued the decrees under powers delegated by Congress")])
```

Account (`writeups_`):

Alan García, the president of Peru, issued about a hundred decrees in 2008 to carry out a trade agreement with the United States. Two of them removed forest protection from large areas of the Amazon and made communal land easier to sell. The Amazon's resources lay idle, he argued, and investment would put them to use.

The Indigenous peoples of the Amazon had not been consulted, as a convention Peru had ratified requires. They blockaded the roads for two months. On 5 June 2009 police moved on them near Bagua and 33 people died, 23 of them police. Congress repealed both decrees two weeks later.

Reach (`reach.txt`, grade 0):

The decrees lasted a year, and their lasting effect was the reverse of what they intended. In 2011 Peru became the first country in Latin America to pass a general law on consulting Indigenous peoples, and Bagua is remembered across the continent. They are here as an example of how a trade agreement with a rich country can be used at home to push through changes that had little to do with it.

- Alan García (at the Government Palace, Lima, `'Government Palace, Peru'`). President of Peru from 1985 to 1990 and 2006 to 2011. In 2007 he wrote that the people of the Amazon were like a dog in a manger, sitting on resources they would not use. He issued the forest decrees the next year under powers given to him to carry out the trade agreement with the United States.

## Presidential pardons for convicted business leaders (South Korea)

```python
I("cr", 1, "D", 2008, "Presidential pardons for convicted business leaders (South Korea)", "Seoul", "Korea, Rep.", "Cheong Wa Dae",
  "The president's constitutional power of special pardon, used to clear the records of the heads of the largest family-controlled business groups after convictions for bribery, embezzlement or tax evasion.",
  "Presidents have said each time that the pardon was in the national interest because the economy needed the business leader back at work.",
  "The chairman of Hyundai Motor was pardoned in 2008. The chairman of Samsung, Lee Kun-hee, was pardoned alone in December 2009, four months after his sentence was confirmed, to help the country's bid for the Winter Olympics. The chairman of SK was pardoned in 2008 and again in 2015. Lee Jae-yong of Samsung, convicted of bribing a president, was pardoned in 2022. Courts had often already suspended the prison sentences.",
  "D", wp="Chaebol", ppl=[("Lee Myung-bak", "President of South Korea; granted the pardons of 2008 and 2009"), ("Yoon Suk-yeol", "President of South Korea; granted the pardon of 2022"), ("Park Geun-hye", "President of South Korea; granted the pardon of 2015")])
```

Account (`writeups_`):

The families that control South Korea's largest business groups have a record of being convicted and then forgiven. Presidents have explained each time that the economy needed the business leader back at work. Lee Myung-bak pardoned the chairman of Hyundai Motor in 2008, and in December 2009 he pardoned Lee Kun-hee of Samsung alone, four months after his sentence was confirmed, to help the country's bid for the Winter Olympics.

The chairman of SK was pardoned twice, the second time by Park Geun-hye in 2015. In 2022 Yoon Suk-yeol pardoned Lee Jae-yong of Samsung, who had been convicted of bribing Park. The courts had often suspended the prison sentences already.

Reach (`reach.txt`, grade 0):

The pardons are decisions by Korean presidents, and no legal rule abroad follows from them. They are here because the companies are known all over the world, and because the reason given is the same one the American prosecutors gave over HSBC, in a franker form. The firm is too important to the economy for its head to be treated like anyone else. Most countries reach that result without saying so.

- Lee Myung-bak (at the Blue House, Seoul, `'Cheong Wa Dae'`). President of South Korea from 2008 to 2013 and a former chief executive of Hyundai Construction. He pardoned the heads of Hyundai Motor, SK and Samsung. In 2020 the Supreme Court upheld his own conviction for taking bribes, including payments from Samsung that the court linked to the pardon of its chairman.
- Yoon Suk-yeol (at the presidential office, Yongsan, Seoul, `'Yongsan Presidential Office'`). President of South Korea from 2022 to 2025. As a prosecutor he had led the case that convicted Samsung's Lee Jae-yong of bribery. As president he pardoned him.
- Park Geun-hye (at the Blue House, Seoul, `'Cheong Wa Dae'`). President of South Korea from 2013 to 2017. She pardoned the chairman of SK in 2015. She was removed from office in 2017 and convicted of taking bribes from Samsung and other groups.

## Ensuring Patient Access and Effective Drug Enforcement Act

```python
I("cr", 1, "S", 2016, "Ensuring Patient Access and Effective Drug Enforcement Act", "Washington", "United States", "United States Capitol",
  "Raised the standard the Drug Enforcement Administration must meet before it can freeze suspicious shipments of prescription narcotics from a drug distributor.",
  "Its sponsors said the agency's freeze orders were cutting off medicine to patients in pain and that distributors needed clearer rules.",
  "The agency's chief administrative law judge wrote in 2017 that the new standard made it all but impossible to use the power. Freeze orders against distributors had already dropped sharply. The Act passed both houses without a recorded vote, at the height of an epidemic in which opioid overdoses were killing more than 40,000 Americans a year. Its first sponsor withdrew from nomination as the nation's drug policy chief after the Washington Post and CBS reported on the law.",
  "D", wp="Ensuring Patient Access and Effective Drug Enforcement Act", ppl=[("Tom Marino", "Representative for Pennsylvania; first sponsor of the bill"), ("Orrin Hatch", "Senator for Utah; negotiated the final text in the Senate"), ("Barack Obama", "President; signed the Act on 19 April 2016")])
```

Account (`writeups_`):

Drug distributors were shipping millions of opioid pills to small towns, and the Drug Enforcement Administration could freeze a suspicious shipment. In 2016 Congress raised the standard it had to meet. Tom Marino sponsored the bill, Orrin Hatch settled the final text in the Senate, it passed without a recorded vote and Barack Obama signed it. Patients in pain were being cut off, its sponsors argued, and distributors needed clearer rules.

The agency's chief administrative law judge wrote the next year that the new standard made the power all but impossible to use. Opioid overdoses were then killing more than 40,000 Americans a year. Marino withdrew from nomination as the nation's drug policy chief after the Washington Post and CBS reported on the law.

Reach (`reach.txt`, grade 0):

The Act changed one American standard and has no counterpart abroad. It is a small case that shows a large pattern, in which an industry under pressure pays for a change in the law that looks technical and goes through without debate. The opioid crisis it touched has killed hundreds of thousands of Americans, and the same companies later agreed to pay about 50 billion dollars in settlements.

- Tom Marino (at the United States Capitol, Washington, DC, `'United States Capitol'`). Representative for Pennsylvania and a former federal prosecutor. He was the first sponsor of the 2016 Act that weakened the drug agency's power over opioid distributors. He withdrew from nomination as national drug policy director in 2017 after the law was reported on.
- Orrin Hatch (at the United States Capitol, Washington, DC, `'United States Capitol'`). Senator for Utah from 1977 to 2019. He negotiated the final text of the 2016 opioid distribution Act with the drug agency and took it through the Senate.
- Barack Obama (at the White House, Washington, DC, `'White House'`). President of the United States from 2009 to 2017. He signed the 2016 opioid distribution Act, which had passed Congress without objection.

## Compact of Free Association, section 177 (Marshall Islands)

```python
I("st", 1, "T", 1986, "Compact of Free Association, section 177 (Marshall Islands)", "Bikini Atoll", "Marshall Islands", "Bikini Atoll",
  "Settled all claims, past, present and future, arising from the 67 nuclear weapons the United States tested in the Marshall Islands from 1946 to 1958, for a fund of 150 million dollars, and closed American courts to those claims.",
  "The United States said the fund was a full and final settlement, based on what was then known about the damage.",
  "The tribunal the agreement set up went on to award more than 2 billion dollars for injury and for land that cannot be lived on. The fund ran out after paying a small part. The Marshall Islands petitioned Congress in 2000 on the ground that the damage was greater than had been disclosed in 1986. The petition was not granted.",
  "B", wp="Nuclear testing at Bikini Atoll", ppl=[("Ronald Reagan", "President; signed the Compact of Free Association Act on 14 January 1986")])
```

Account (`writeups_`):

The United States tested 67 nuclear weapons in the Marshall Islands between 1946 and 1958. In 1986 Ronald Reagan signed an agreement that settled every claim arising from them, past, present and future, for a fund of 150 million dollars, and closed the American courts to the islanders. It was called full and final, on what was then known about the damage.

The tribunal it created went on to award more than 2 billion dollars, for injuries and for land that cannot be lived on. The fund ran out after paying a small part. The Marshall Islands told Congress in 2000 that the damage was greater than had been disclosed when they signed. Their petition was not granted.

Reach (`reach.txt`, grade 0):

The agreement concerns one small country and has no followers. People in French Polynesia, Algeria, Kazakhstan and Australia who lived near other nuclear tests met the same approach, in which compensation is low and late and the full facts come out after the papers are signed. It is a state's version of the contract that Chisso put before the victims at Minamata.

- Ronald Reagan (at the White House, Washington, DC, `'White House'`; still on the map). President of the United States from 1981 to 1989. He signed three of the rules in red here: the 1984 crime act that lets local police keep most of what they seize when they hand a forfeiture to federal agencies, the compact that closed the claims of the Marshall Islanders over nuclear testing, and the 1988 trade act behind the yearly list of countries whose patent laws the United States objects to.

## Taken off in round 9, because they are not legal instruments

The Xinjiang programmes are now described in the entry on the Uyghur Forced Labor Prevention Act, and the Doing Business report in the one on employment at will.

```
@ Labour transfer
Local officials in Xinjiang are given quotas for moving Uyghurs and other Muslim minorities out of their villages and into factory and farm work, some of it in other provinces. The programmes grew while Chen Quanguo was the region's Communist Party secretary. The Chinese government calls them voluntary, a way of relieving poverty with skills and jobs.

China has ratified a convention against forced labour, and the committee of experts that watches over it reported in 2022 that the programmes carried many signs of coercion. Official documents describe quotas, political training and guarded transport. The region grows about a fifth of the world's cotton. China denies any coercion.

@ Doing Business
From 2003 the World Bank ranked about 190 countries every year by how easy their laws made it to run a company. The economist Simeon Djankov was one of its founders. Governments rewrote their laws to climb, and the bank counted more than 3,500 reforms it had inspired. Lighter rules would bring investment and jobs.

For its first years the ranking marked a country down for having a minimum wage, limits on working hours or protection from dismissal. The bank's own evaluators found in 2008 that the evidence did not support that. In 2021 an outside law firm found that the scores of China, Saudi Arabia and others had been altered under pressure from the bank's leadership, and the report was stopped.

@ Labour transfer programmes in Xinjiang (China) | 2
As a law it has had little influence. Tibet has a programme of a similar kind, and no other country is known to have copied it. What makes it a matter for the whole world is where the work goes. Cotton, tomatoes, aluminium and much of the material for solar panels come from the region, and they pass through ordinary trade into goods sold on every continent by companies that never signed anything in Xinjiang.

It has also changed the law elsewhere. In 2021 the United States passed an Act that treats anything made there as the product of forced labour unless the importer proves otherwise, which turned the burden of proof round for the first time on such a scale. The European Union adopted a ban on goods made with forced labour in 2024, to apply from the end of 2027. So the programmes are on this map less as a model than as the case that made governments look at what the ordinary rules of trade allow a buyer not to ask.

@ Doing Business rankings (World Bank) | 3
Few documents without legal force have changed so much law. Governments hired consultants to raise their score, and countries from Rwanda to India and Georgia made the ranking a national goal. It taught a generation of officials that a law protecting workers, land or the public purse is a cost to business. The bank has since replaced it with a new index that gives some weight to labour and the environment.

I("wk", 1, "S", 2017, "Labour transfer programmes in Xinjiang (China)", "Ürümqi", "China", "Ürümqi",
  "Government programmes that move Uyghurs and other Muslim minorities from villages into factory and farm work, inside Xinjiang and in other provinces, with quotas set for local officials.",
  "The Chinese government says the programmes are voluntary and relieve poverty by giving rural people skills and jobs.",
  "The committee of experts of the International Labour Organization, reviewing China's obligations under a convention it has ratified, said in 2022 that the programmes carried many signs of coercive measures. Official documents describe quotas, political training and guarded transport. The region grows about a fifth of the world's cotton. China denies any coercion.",
  "A", wp="Xinjiang cotton industry")

I("xb", 1, "T", 2003, "Doing Business rankings (World Bank)", "Washington", "United States", "World Bank Group headquarters",
  "A yearly ranking of about 190 countries by how easy their laws made it to run a company. Governments rewrote laws to climb it: the bank counted more than 3,500 reforms it had inspired.",
  "The bank said lighter regulation brings investment and jobs, and that a ranking would spur reform.",
  "For its first years the ranking marked countries down for laws on minimum pay, working hours and dismissal. The bank's own evaluators found in 2008 that the evidence did not support that scoring. In 2021 an outside law firm found that the rankings of China, Saudi Arabia and others had been altered under pressure from the bank's leadership, and the bank stopped publishing the report.",
  "AB", wp="Ease of doing business index", ppl=[("Simeon Djankov", "World Bank economist; co-founder of the report")])

"Simeon Djankov": "Bulgarian economist at the World Bank. He co-founded the Doing Business report in 2003 from his research on how many steps it takes to register a company, and later served as Bulgaria's finance minister.",

"Chen Quanguo": "Communist Party chief of Xinjiang from 2016 to 2021, after holding the same post in Tibet. The detention camps and the labour transfer quotas grew under him. The United States placed him under sanctions in 2020.",
```


# Taken off on 2 January 2027

Rules that stay within one country are on the map only where they pass the three tests in Method (a whole field or public, a question every country has to settle, the controlling rule on it). These six share their question with a rule that stays.

## Lone Wolf v. Hitchcock

Why: the map keeps Tee-Hit-Ton as the American rule on taking native land.

```python
I("pr", 1, "R", 1903, "Lone Wolf v. Hitchcock", "Anadarko, Oklahoma", "United States", "Anadarko, Oklahoma",
  "Held that Congress may break a treaty with a Native nation and take its land without its consent.",
  "The court said Congress had always held full power over Native nations as their guardian, and must be presumed to act in good faith towards them.",
  "The law the court upheld opened more than two million acres of the Kiowa, Comanche and Apache reservation to settlers, on an agreement the tribes said had been obtained by fraud and without the signatures their treaty required. The good faith was presumed in the same case that showed its absence.",
  "B", wp="Lone Wolf v. Hitchcock", ch="state", sc=True)
```

Reach:

@ Lone Wolf v. Hitchcock | 1
The ruling applies to Native nations in the United States and has no force elsewhere. Within that country it opened tens of millions of acres to settlers, railways and later oil companies. It belongs to a wider pattern on this map, in which a promise to an Indigenous people can be broken by the side that made it, while a contract with a company is protected against the same government.

## City of Sherrill v. Oneida Indian Nation

Why: the map keeps Tee-Hit-Ton as the American rule on taking native land.

```python
I("pr", 1, "R", 2005, "City of Sherrill v. Oneida Indian Nation", "Sherrill, New York", "United States", "Sherrill, New York",
  "Held that the Oneida Nation could not regain authority over land inside its old reservation by buying it back, because too much time had passed.",
  "The court said two centuries had gone by, the land was now governed by the state and its towns, and upsetting settled expectations so late would be disruptive.",
  "The same court had accepted in 1985 that New York bought the land in breach of federal law. For most of the two centuries that followed, the Oneida had no means of suing: tribes gained a general right to bring federal cases without the government's consent only in 1966. The delay counted against them was built into the law.",
  "B", wp="City of Sherrill v. Oneida Indian Nation of New York", ch="state", sc=True)
```

Reach:

@ City of Sherrill v. Oneida Indian Nation | 1
No country outside the United States follows this case. Inside it, courts used it within a few years to throw out the land claims of the Cayuga and the Onondaga, which covered a large part of New York. The idea it relies on is found everywhere on this map: a wrong that has lasted long enough becomes a settled expectation, and those who profit from it may keep it.

## McCutcheon v. FEC

Why: SpeechNow is the controlling rule on gifts to American campaigns.

```python
I("po", 0, "R", 2014, "McCutcheon v. FEC", "Hoover, Alabama", "United States", "Hoover, Alabama",
  "Struck down the limit on the total one person may give to all candidates and parties together in an election cycle.",
  "The court said the only corruption Congress may target is the direct exchange of money for an official act.",
  wp="McCutcheon v. FEC")
```

Account:

@ McCutcheon v. FEC
An Alabama businessman wanted to give the legal maximum to more candidates than the overall limit allowed. In 2014 the Supreme Court struck the overall limit down. The only corruption Congress may target, it held, is the direct exchange of money for an official act. The limit on what one person may give to each candidate still stands.

Reach:

@ McCutcheon v. FEC | 1
The ruling concerns American elections only. It removed the last overall ceiling on what a wealthy person may give directly, and it narrowed the meaning of corruption to something close to a cash bargain. The Snyder ruling ten years later rests on a similar view. Most other democracies treat unequal influence itself as a reason to act.

## First National Bank of Boston v. Bellotti

Why: Citizens United carries it further.

```python
I("po", 0, "R", 1978, "First National Bank of Boston v. Bellotti", "Boston, Massachusetts", "United States", "Boston",
  "Held that a corporation has a First Amendment right to spend money on a public vote about a law.",
  "The court said the public's right to hear an argument does not depend on whether the speaker is a person or a company.",
  wp="First National Bank of Boston v. Bellotti")
```

Reach:

@ First National Bank of Boston v. Bellotti | 1
This was the first time the court gave companies a right to speak on politics, and it is the direct ancestor of Citizens United. It governs American law only. In many European and Latin American countries a company may not fund a campaign at all. Referendums in American states on tax, drugs, food labels and gig work have since been decided with very large sums of company money.

## McDonnell v. United States

Why: Snyder is the controlling rule on gifts to American officials.

```python
I("cr", 0, "R", 2016, "McDonnell v. United States", "Richmond, Virginia", "United States", "Virginia State Capitol",
  "Overturned the corruption conviction of a governor who took gifts from a businessman, holding that arranging a meeting or hosting an event is not an official act.",
  "The court, without dissent, said a wider reading would make a crime of the ordinary help that officials give constituents.",
  wp="McDonnell v. United States")
```

Account:

@ McDonnell v. United States
The governor of Virginia and his wife took a watch, loans and holidays from a businessman who wanted his help. In 2016 the Supreme Court overturned the governor's conviction without dissent. Arranging a meeting or hosting an event is not an official act, it held, and a wider reading would make a crime of the ordinary help officials give to constituents. Prosecutors say it has made corruption much harder to prove.

Reach:

@ McDonnell v. United States | 1
The ruling applies to American federal law. Prosecutors dropped or lost other cases because of it, among them convictions of leading politicians in New York. Most countries take a wider view of what an official may not sell. It matters beyond Virginia because access to American officials is worth paying for by companies and governments all over the world.

## Janus v. AFSCME

Why: the Taft-Hartley Act is the controlling rule on union fees.

```python
I("wk", 0, "R", 2018, "Janus v. AFSCME", "Springfield, Illinois", "United States", "Springfield, Illinois",
  "Held that government employees who do not join a union cannot be required to pay it a fee for the bargaining it does on their behalf.",
  "The court said forcing a person to pay for a union's speech on public matters violates the First Amendment.",
  wp="Janus v. AFSCME")
```

Account:

@ Janus v. AFSCME
A union has to bargain for everyone in a workplace, members or not, and used to be allowed to charge non-members a fee for it. In 2018 the Supreme Court ended that for government employees and overruled its own decision of 1977, Abood v. Detroit Board of Education, because making someone pay for a union's speech on public matters violates the First Amendment. The unions reply that people are now free to take the benefit without sharing the cost.

Reach:

@ Janus v. AFSCME | 1
The decision covers American public employees only, and its supporters hoped for imitators abroad that have not appeared. It is part of a longer line on this map in which a right to free speech is used against a collective body of workers. The groups that paid for the case were funded by some of the same wealthy donors who appear in the rulings on election money.

Account of Lone Wolf
A treaty promised the Kiowa, Comanche and Apache that none of their reservation in Oklahoma would be given up unless three quarters of the adult men signed. Congress opened more than two million acres of it to settlers without those signatures, on an agreement the tribes called a fraud. In 1903 Justice Edward Douglass White upheld what Congress had done. It had always held full power over Native nations as their guardian, he wrote, and must be presumed to act in good faith towards them.

The good faith was presumed in the very case that had shown its absence. The rule that Congress may break a treaty with a Native nation has not been overturned.

Account of City of Sherrill
New York bought most of the Oneida Nation's land around 1800 in breach of federal law. The Supreme Court had accepted that in 1985, in County of Oneida v. Oneida Indian Nation. When the Oneida bought some of the land back on the open market and treated it as their own again, the city of Sherrill sent a tax bill. In 2005 Justice Ruth Bader Ginsburg wrote that they could not regain authority over it. Two centuries had gone by, the state and its towns now governed the area, and upsetting settled expectations so late would be disruptive.

For most of those two centuries the Oneida had no means of suing. Tribes gained a general right to bring federal cases without the government's consent only in 1966. The delay held against them had been built into the law.

Account of First National Bank of Boston
A bank wanted to campaign against a state income tax that was going to a public vote. In 1978 the Supreme Court held that it could. The public's right to hear an argument does not depend on whether the speaker is a person or a company. The dissenters feared that corporate wealth, gathered with the law's help, would drown out everyone else.


# Taken off on 2 January 2027 (second pass)

Two tests: an entry governs companies, or government activity broadly, and is a main route worldwide; and it is in force, or a rule in force still rests on it that no other entry carries. Everything below failed one of them. Each block starts with the file it came from, so it can be pasted back.


## Aboriginal Heritage Act 1972, section 18 (Western Australia)

```python

I("en", 1, "S", 1972, "Aboriginal Heritage Act 1972, section 18 (Western Australia)", "Juukan Gorge, Pilbara", "Australia", "Juukan Gorge",
  "Let a minister consent to the destruction of an Aboriginal site. The landholder could appeal a refusal. The site's traditional owners could not appeal a consent.",
  "The state said the Act balanced the protection of heritage with the use of land.",
  "In May 2020 the mining company Rio Tinto, holding a consent given in 2013, blew up rock shelters here that held evidence of 46,000 years of human occupation, in order to reach iron ore. It was lawful. A parliamentary inquiry found the law had failed, and the state amended it.",
  "A", wp="Juukan Gorge")

reach.txt:

@ Aboriginal Heritage Act 1972, section 18 (Western Australia) | 2
Western Australia supplies more than half of the iron ore carried by sea, much of it to the steel mills of China, so the section governed the heart of a world trade. Hundreds of consents were given under it and very few refused. After Juukan Gorge investors in several countries asked mining companies about their dealings with Indigenous peoples. The state passed a stronger Act in 2021, and repealed it within weeks of its start in 2023, after farmers and miners complained.

grip_entries.txt:

@ Aboriginal Heritage Act 1972, section 18 (Western Australia)
Under this section a minister could consent to the destruction of a place, and did in all but a few cases. After the caves at Juukan Gorge were blown up in 2020, a new act was passed and then withdrawn in 2023 after five weeks, and the old one came back with small changes: both sides may now appeal, and new facts must be reported. Traditional owners can also ask the federal minister for a declaration under an act of 1984. Agreements with the miner often forbid speaking out, so read that clause before signing.

writeups_1.txt:

@ Aboriginal Heritage Act
Under this law of Western Australia a minister could consent to the destruction of an Aboriginal site. A landholder who was refused could appeal. The people whose site it was could not appeal a consent. The state described this as a balance between heritage and the use of land.

In May 2020 Rio Tinto, holding a consent given in 2013, blew up rock shelters at Juukan Gorge that held evidence of 46,000 years of human life, to reach iron ore. It was lawful. The company's chief executive, Jean-Sébastien Jacques, resigned that September. A parliamentary inquiry found that the law had failed, and the state amended it.


## Ag-gag laws

```python

I("ha", 1, "S", 1990, "Ag-gag laws", "Topeka, Kansas", "United States", "Kansas State Capitol",
  "State laws that make it a crime to film or take a job inside a farm or slaughterhouse in order to record what happens there. Kansas passed the first in 1990.",
  "Legislators said farms needed protection from trespass, from damage to their business and from risks to the health of their animals.",
  "Federal courts have struck down central parts of these laws in Kansas, Idaho, Utah and North Carolina as violations of free speech. The appeals court in the Kansas case found that the law singled out people who meant to criticise the industry.",
  "A", wp="Ag-gag")

reach.txt:

@ Ag-gag laws | 2
Alberta in 2019 and Ontario in 2020 passed laws with the same aim under the name of farm trespass and food safety. Australia made it a federal crime in 2019 to use the internet to incite trespass on farms, and several of its states added laws of their own. The food industry in all three countries sells meat around the world. Most of what the public knows about cruelty and disease in slaughterhouses came from hidden cameras, so a ban on the camera protects the practice from the customer.

grip_entries.txt:

@ Ag-gag laws
Such laws punish those who film in a barn or take a job there to show what happens, and not those who do it. Federal courts struck them down wholly or in part in Idaho, Utah, Iowa, Kansas and North Carolina, because lying to get in is not a crime by itself and recording is speech. Newer ones are written as trespass or theft laws to survive. So a reporter should ask a lawyer about the state first. Workers can report cruelty or spoiled meat to federal inspectors, and a federal law protects those who do.

writeups_1.txt:

@ Ag-gag laws
Kansas, under Governor Mike Hayden, made it a crime in 1990 to film inside a farm or slaughterhouse without permission, or to take a job there in order to record what happens. Other farming states followed. Legislators wanted to protect farms from trespass, from damage to their business and from risks to the health of their animals.

Federal courts have struck down central parts of these laws in Kansas, Idaho, Utah and North Carolina as violations of free speech. Judge Kathryn Vratil ruled against most of the Kansas law in January 2020. The appeals court upheld her, and found that the law singled out people who meant to criticise the industry.


## Andean Decision 24 (rules for foreign companies)

grip_entries.txt:

@ Andean Decision 24 (rules for foreign companies)
Foreign firms had to sell a majority to locals within fifteen or twenty years, could send home only 14 per cent a year and had to hand over technology. Five countries in the Andes agreed in 1970. Chile left in 1976, and it was given up in 1987 and 1991. Japan and Korea had similar rules and grew. Most of this is now forbidden by trade rules and treaties, with exceptions: buying by the state, conditions for a loan, and services that were not listed. So a country can still ask for local jobs and training. Indonesia's nickel plants and Mexico's rules on lithium show it. A group of countries can hold out better than one, as the five knew.

round8_d.txt:

@ Andean Decision 24 (rules for foreign companies) | xb | T | 1970 | Lima | Peru | -77.0428,-12.0464 | P | 2 | https://cambridge.org/core/journals/international-legal-materials/article/andean-foreign-investment-code/99D9CA448D843E11B79405D11CEA80F3
Bolivia, Chile, Colombia, Ecuador and Peru decided together in December 1970 how foreign companies could work in their countries. Most had to sell a majority to local owners within fifteen to twenty years. They could send home no more than 14 per cent of what they had invested each year. Contracts for technology were checked, and disputes stayed in local courts. Acting together, the five hoped not to be played off against each other.
~ It was the boldest use of the Calvo doctrine, also on this map, and countries in Africa and Asia took ideas from it. American business campaigned against it from the start. Chile left in 1976 under its military government, to attract capital on its own. The debt crisis did the rest, and the members replaced it in 1987 and 1991 with rules that welcome investors on their terms. No group of poor countries has tried the like since.


## Animal Welfare Act (farm animals left out)

grip_entries.txt:

@ Animal Welfare Act (farm animals left out)
The act protects animals in laboratories and zoos and says that farm animals used for food are none. Another law covers slaughter and leaves out chickens, nine in ten of those killed. So rules come from states and buyers. Massachusetts and California ban the sale of eggs and pork from the smallest cages, also when they come from elsewhere, and the Supreme Court upheld that in 2023. The pork industry has tried to have Congress overturn it through the farm bill, and the senate's draft of 2026 left that out. Supermarkets' promises are tracked by groups, year by year. The Union promised a ban on cages and has not brought it. Contracts of chicken growers fall under another act, which pays for reporting abuse.

round8_c.txt:

@ Animal Welfare Act (farm animals left out) | ha | S | 1966 | Washington | United States | White House | CD | 2 | wp=Animal Welfare Act of 1966
Stories of stolen pets sold to laboratories brought Congress more letters in 1965 than the war in Vietnam. Representative Joseph Resnick introduced a bill, and Lyndon B. Johnson signed it in August 1966. It covers dogs, cats, monkeys and some others. Animals raised for food are left out. Farming was for the states to deal with, and farmers were thought to take good care of what they live from.
State laws in turn exempt whatever is customary in farming. The industry thus sets the standard by doing something often enough. Around ten billion land animals a year are killed for food in the United States, most of them raised in closed buildings, and no federal law covers how they are kept there.
~ The system of farming that grew up under the exemption has been exported to Brazil, China, Thailand and eastern Europe, along with its buildings and its contracts. It uses most of the world's antibiotics and is a likely place for a new disease to start. The European Union has banned the smallest cages for hens and calves in directives of 1999 and 2008. Laws against filming inside farms, also on this map, protect the same exemption from being seen.
+ Joseph Resnick | Representative for New York; introduced the bill | United States Capitol | the United States Capitol, Washington, DC | Inventor of a television aerial and Representative for New York from 1965 to 1969. He took up the matter when a dealer refused to let a family in his district look for their stolen dalmatian.
+ Lyndon B. Johnson | President; signed the Act on 24 August 1966 | White House | the White House, Washington, DC | President of the United States from 1963 to 1969. He signed the civil rights and health insurance laws of the 1960s, and many of the first federal laws on clean air, water and consumer protection.


## Associated Gas Re-injection Act and the minister's permits (Nigeria)

```python

I("en", 1, "S", 1979, "Associated Gas Re-injection Act and the minister's permits (Nigeria)", "Warri", "Nigeria", "Warri",
  "Made it unlawful from 1984 to burn off the gas that comes up with oil, unless the oil minister issues a certificate allowing it for a fee.",
  "The government said some fields had no practical use for the gas, and that the fee would push companies to end flaring.",
  "The exception became the practice. The fee stayed at a token level for decades and deadlines to end flaring were set and missed in 1984, 2008 and later years. In 2005 the Federal High Court ruled, in a case brought from a community near here, that flaring violated the constitutional rights to life and dignity. The order was not carried out. Nigeria remains among the ten countries that flare the most gas.",
  "C", wp="Environmental issues in the Niger Delta")

reach.txt:

@ Associated Gas Re-injection Act and the minister's permits (Nigeria) | 1
The Act is Nigerian and was not copied as such. Yet most oil countries have a ban on flaring with a permit to get round it, and the amount burned off worldwide each year would supply the whole of Africa with power. Companies that flare very little in Norway have flared for decades in the Niger Delta. The difference between the two is the law, and whether anyone applies it.

grip_entries.txt:

@ Associated Gas Re-injection Act and the minister's permits (Nigeria)
Burning off gas had been forbidden since 1984 unless a minister signed a paper, and the papers were hardly ever shown. In the Gbemre case of 2005 a Nigerian court found flaring a breach of the right to life, and it was not obeyed. The petroleum act of 2021 puts a fine on it that is meant to go to the communities. The satellite map of the World Bank shows each flare with a yearly volume, so a fine can be calculated. British claims against Shell include gas. Oil left behind by the sale of wells has the same problem, so ask who holds the duty now.

writeups_2.txt:

@ Associated Gas Re-injection
Gas comes up with oil, and burning it off is cheaper than using it. In 1979 the military government of Olusegun Obasanjo decreed that flaring would be unlawful in Nigeria from 1984, unless the oil minister gave a certificate allowing it for a fee. Some fields had no practical use for the gas, and the fee would push companies to stop.

The exception became the practice. The fee stayed at a token level for decades, and one deadline after another was missed. In 2005 Judge C. V. Nwokorie ruled, in a case brought from a community in the Niger Delta, that flaring violated the constitutional rights to life and dignity. His order was not carried out. Nigeria is still among the ten countries that flare the most gas.


## Bribes paid abroad as a tax deduction (Germany)

```python

I("cr", 1, "S", 1999, "Bribes paid abroad as a tax deduction (Germany)", "Siemens, Munich", "Germany", "Siemens",
  "Until 1999 a German company could deduct bribes paid to win business abroad from its taxable income, as a business expense. France, the Netherlands, Switzerland and others had similar rules.",
  "Tax authorities said the tax system measures real net income and does not pass moral judgment on how it was earned.",
  "Germany ended the deduction in 1999 on joining the OECD's convention against bribery. This company kept paying. In 2008 it admitted to more than 1.3 billion dollars of suspect payments around the world and paid about 1.6 billion dollars to German and American authorities.",
  "A", wp="Siemens scandal")

reach.txt:

@ Bribes paid abroad as a tax deduction (Germany) | 3
This was the normal position in much of the rich world for decades, in countries that were lecturing poorer ones about corruption. The treasury of the exporting state paid a part of each bribe, and the public of the importing state paid the rest in overpriced roads, weapons and power stations. Few rules show so directly that corruption was treated as an ordinary cost of doing business.

grip_entries.txt:

@ Bribes paid abroad as a tax deduction (Germany)
Until 1999 a German firm wrote foreign bribes off against tax, if it named the recipient at home. That has ended in all OECD countries, and the other side of the coin has not: fines and damages can often still be deducted. So the thing to ask after a settlement is whether the company got part of it back. In the United States the agreement must say which part is not deductible. Tax offices in Germany have to report a suspicion of bribery to prosecutors, and that is how some later cases began.

writeups_1.txt:

@ Bribes paid abroad
Until 1999 a German company could, under the Income Tax Act, deduct the bribes it paid to win business abroad from its taxable income, as a business expense. France, the Netherlands, Switzerland and others had similar rules. The tax system measures real income, the authorities held, and does not pass moral judgment on how it was earned.

Ingomar Hauchler, a Social Democrat in the Bundestag, brought motions to have the deduction ended. It went in the tax act of 1999, which Finance Minister Oskar Lafontaine defended in the chamber as Germany joined the OECD Anti-Bribery Convention. Siemens, of Munich, went on paying. In 2008 it admitted to more than 1.3 billion dollars of suspect payments around the world and paid about 1.6 billion to German and American authorities.


## British Indian Ocean Territory Order 1965 (the Chagos Islands)

```python

I("st", 1, "S", 1965, "British Indian Ocean Territory Order 1965 (the Chagos Islands)", "Diego Garcia", "Mauritius", "Diego Garcia",
  "Detached the Chagos Islands from the colony of Mauritius, three years before its independence, so that the largest island could be leased to the United States as a military base. The 1,500 or more islanders were removed between 1968 and 1973.",
  "The British government said the base was needed for the defence of the West, and told the United Nations that the islands had no permanent population.",
  "The islanders' families had lived there for generations. Britain received a discount of 14 million dollars on Polaris nuclear missiles from the United States. In 2019 the International Court of Justice advised that the detachment had been unlawful and that Britain should end its administration. Britain signed a treaty in 2025 recognising Mauritius's sovereignty while leasing back the base.",
  "AB", wp="Expulsion of the Chagossians", ppl=[("Harold Wilson", "Prime Minister; his government detached the islands and agreed the lease")])

reach.txt:

@ British Indian Ocean Territory Order 1965 (the Chagos Islands) | 2
The opinion on Chagos strengthened the rule that a colony may not be cut up before independence. Its reach also came through the base, from which the wars in Iraq and Afghanistan were partly fought. Most entries on this map concern money. This one is about the state itself as the party that wanted the land, and it used the same method, by declaring that nobody really lived there.

grip_entries.txt:

@ British Indian Ocean Territory Order 1965 (the Chagos Islands)
Britain cut the islands off from Mauritius in 1965 and removed everyone for an American base. The world court said in 2019 that this was unlawful. A treaty signed in May 2025 returns them and leases Diego Garcia back for 99 years, and it is not in force: the British bill for it lapsed in April 2026, after the American president had turned against it. Chagossians were not at the table. Some have sued in London, and a fund of 40 million pounds is promised. They can claim British citizenship by a simple form until late 2027. The right to go home, also to the outer islands, is the demand on which all the groups agree.

writeups_2.txt:

@ British Indian Ocean
In 1965 Harold Wilson's government separated the Chagos Islands from Mauritius, which was about to become independent, so that the largest of them, Diego Garcia, could be leased to the United States as a military base. The 1,500 or more people who lived there were removed between 1968 and 1973. The base was needed for the defence of the West, and Britain told the United Nations that the islands had no permanent population.

The islanders' families had been there for generations, and a United Nations resolution of 1960 on ending colonies forbids dividing a territory before independence. Britain had been given a discount of 14 million dollars on American nuclear missiles. In 2019 the International Court of Justice advised that the separation had been unlawful. In 2025 Britain signed a treaty recognising that the islands belong to Mauritius, and leased the base back.


## Browning-Ferris and the joint employer rule

grip_entries.txt:

@ Browning-Ferris and the joint employer rule
If two firms share control over the work, both must bargain and both can answer for a breach. The rule has changed four times since 2015 with the party in power. Today direct control counts again, after a court struck down the wider version in 2024. So evidence of orders is what matters: schedules from the brand, cameras, an app, a list of people not to send. For unpaid wages some states go further, and California makes a client answer for its labour contractor. Warehouses and fast food are the field. In a country that writes a labour code anew, one sentence does it: the one who benefits from the work and can influence it is liable.

round8_c.txt:

@ Browning-Ferris and the joint employer rule | wk | R | 2015 | Washington | United States | -77.0054,38.8796 | Q | 1 | wp=Joint employment
Workers who sorted rubbish at a plant in California were employed by an agency, and the company that owned the plant decided how fast the belt ran. The labour board held in 2015 that both were their employers, so a union could bargain with the one that held the power. Companies replied that they would become liable for firms they do not run.
~ The rule was reversed in 2020, widened again in 2023 and struck down by a court in Texas the next year. Few other countries know the term. The problem behind it is worldwide, since hotels, parcels, clothing and fast food all work through layers of contractors. South Korea passed a law in 2025 that lets the employees of a contractor bargain with the company at the top.


## Burwell v. Hobby Lobby Stores

```python

I("li", 0, "R", 2014, "Burwell v. Hobby Lobby Stores", "Oklahoma City, Oklahoma", "United States", "Oklahoma City",
  "Held that a closely held for-profit company can claim a religious exemption from a federal rule, here the requirement to cover contraception in staff health insurance.",
  "The court said Congress defined person to include corporations, and that protecting a family company protects the religious freedom of the family that owns it.",
  wp="Burwell v. Hobby Lobby Stores, Inc.")

reach.txt:

@ Burwell v. Hobby Lobby Stores | 1
The ruling is American and rests on the Religious Freedom Restoration Act of 1993, a statute written to protect believers from the government. It took the idea of the company as a person one step further than speech or property, to having a religion. That step is the reason it matters here. Once a right belongs to the company, its owners can use it against the people who work there.

grip_entries.txt:

@ Burwell v. Hobby Lobby Stores
The ruling covers closely held companies, where a few people own most of the shares, and that is about half of American private employment. An employer's faith can decide what insurance a worker gets. It rests on a statute of 1993 and not on the Constitution, so Congress could change it. Meanwhile the worker can look to the state, since more than thirty have laws on birth control cover, and ask the insurer directly for the separate payment the rules provide.

writeups_1.txt:

@ Burwell v. Hobby Lobby
The family that owns a chain of craft shops objected on religious grounds to a rule that staff health insurance must cover contraception. In 2014 the Supreme Court held that a closely held company can claim a religious exemption of this kind. Congress had defined a person to include corporations, the court noted, and protecting a family company protects the religious freedom of the family. The dissenters replied that the employees, who may not share the family's faith, were the ones who paid for it.


## Caps on medical malpractice damages (Texas House Bill 4)

```python

I("ha", 1, "S", 2003, "Caps on medical malpractice damages (Texas House Bill 4)", "Austin", "United States", "Texas State Capitol",
  "Limits what a patient injured by a doctor's negligence can recover for pain, disfigurement and loss of the enjoyment of life to 250,000 dollars, whatever a jury finds.",
  "The governor and the bill's sponsors said lawsuits were driving doctors out of Texas, and that a cap would bring them back and lower the cost of care.",
  "Studies of the state's own licensing data by law and medical school researchers found no rise in the number of doctors per person beyond the earlier trend, and no fall in health spending. Claims by the elderly, children and people who did not work fell most, because they have little lost income to claim for.",
  "B", wp="Medical malpractice in the United States", ppl=[("Rick Perry", "Governor of Texas; signed the bill and campaigned for the constitutional amendment that secured it"), ("Joe Nixon", "State representative; sponsor of the bill")])

reach.txt:

@ Caps on medical malpractice damages (Texas House Bill 4) | 1
California passed the first such cap, known as MICRA, in 1975 and about half of the American states now have one, most after campaigns by insurers and doctors. Other countries limit awards of this kind through guidelines made by judges, and have public health care to catch those who lose out. Texas matters as a test. The promised benefits could be measured there, and they did not appear.

grip_entries.txt:

@ Caps on medical malpractice damages (Texas House Bill 4)
Pain and suffering is worth 250,000 dollars at most against doctors, whatever happened, a sum unchanged since 2003. For a child or a pensioner, who lose no wages, that is often the whole claim, and so hardly any lawyer takes it. A notice has to be sent 60 days before the suit and an expert's report soon after. Studies found that doctors' costs did not fall as promised. Courts in several states, Georgia, Illinois and Washington among them, struck such caps down under their own constitutions, and California raised its own in 2022.

writeups_2.txt:

@ Caps on medical malpractice
Whatever a jury finds, a Texas patient injured by a doctor's negligence can recover no more than 250,000 dollars for pain, disfigurement and the loss of a normal life. Joe Nixon sponsored the bill in 2003 and Governor Rick Perry signed it. Lawsuits were driving doctors out of the state, they argued, and a cap would bring them back and make care cheaper.

Researchers who used the state's own licensing data found no rise in the number of doctors per person beyond the earlier trend, and no fall in health spending. Claims fell most for the old, for children and for people who did not work, because they have little lost income to claim for.


## Charter of the Dutch East India Company

```python

I("co", 0, "S", 1602, "Charter of the Dutch East India Company", "Amsterdam", "Netherlands", "Oost-Indisch Huis",
  "Created the first company with permanent share capital that the public could buy into, and gave it the powers of a state east of the Cape of Good Hope: to make treaties, wage war and govern territory.",
  "The States General said that merging the rival Dutch trading ventures would end their price war and give the republic strength against Spain and Portugal.",
  wp="Dutch East India Company", g="N")

reach.txt:

@ Charter of the Dutch East India Company | 3
The Dutch company was the first to have freely traded shares and limited risk for its investors, and England, France, Denmark and Sweden gave similar powers to companies of their own. They governed parts of India and Indonesia and traded in enslaved people. Nearly everything else on this map follows from one thing tried here, which was to put the power of a state behind the interests of shareholders.

grip_entries.txt:

@ Charter of the Dutch East India Company
Shares anyone could buy, a board and a right to wage war, all in one paper of 1602. The company was wound up in 1799, and its model of shares without a say in the company is what remains. On the Banda Islands almost the whole people were killed or sold for nutmeg in 1621, and Dutch courts ruled in 2011 that heirs of a later massacre, at Rawagede, could still be paid although the time limit had run out. That judgment is the one to read for old colonial claims, and the Dutch state has apologised for slavery.

writeups_2.txt:

@ Charter of the Dutch East India
In 1602 the Dutch merged their rival trading ventures into one company, sold shares in it to anyone who wanted them, and gave it the powers of a state east of the Cape of Good Hope. It could make treaties, wage war and govern territory. The States General wanted an end to the price war between its own merchants, and a weapon against Spain and Portugal. The modern share-owning company begins here, and it began with an army.


## Charter of the Royal African Company

grip_entries.txt:

@ Charter of the Royal African Company
The Crown gave one company the English trade in African people, and the king and his brother had shares. It carried more of them across the Atlantic than any other single firm. The list of investors has survived, and the crown commissioned research on it in 2022 and 2023. Lloyd's, the Bank of England, some universities and the Church have published their own past and put money aside. A question to a school, bank or town that had a part in it can be supported with the voyages database, which has 36,000 entries with ships, owners and numbers.

round8_a.txt:

@ Charter of the Royal African Company | co | S | 1672 | London | United Kingdom | -0.1269,51.5045 | D | 3 | wp=Royal African Company
Charles II gave this company the sole right to trade along the west coast of Africa. It could build forts, raise troops and seize the ships of competitors. His brother James, Duke of York, was its governor and largest shareholder. A monopoly was needed, the Crown said, because forts were costly and the Dutch and French were strong there.
The trade was in people. The company shipped about 187,000 of them across the Atlantic between 1672 and 1731, more than any other single institution, and some 16,000 died on the way. It branded many with its initials. The charter speaks of them in a list of goods, between ivory and wax.
~ It shows the joint stock company being used in its first century for what nobody would have put their own name to. Shareholders in London bought and sold their part without ever seeing a ship. When Parliament opened the trade to all comers in 1698 it grew several times over. The wealth went into ports, banks and estates, and the legal habit of treating people as cargo passed into insurance and property law on both sides of the ocean.
+ Charles II | King of England, Scotland and Ireland; granted the charter | -0.1269,51.5045 | Whitehall Palace, London | King from 1660 to 1685. He granted the charters of several trading companies, among them the Royal African Company and the Hudson's Bay Company, which received a large part of Canada.
+ James, Duke of York | Governor of the company and its largest shareholder | -0.1269,51.5045 | Whitehall Palace, London | Brother of Charles II, and king himself as James II from 1685 until he was deposed in 1688. He was governor of the Royal African Company throughout its most active years.


## Circuit City Stores v. Adams

```python

I("ma", 1, "R", 2001, "Circuit City Stores v. Adams", "Santa Rosa, California", "United States", "Santa Rosa, California",
  "Held that the arbitration statute of 1925 covers employment contracts, so an employer can require a worker to give up the right to sue as a condition of the job.",
  "The court said the Act's exclusion of seamen, railroad employees and any other class of workers engaged in commerce means transport workers only, so every other job contract is covered.",
  "The Act was requested by merchants for disputes between businesses. At the Senate hearing in 1923 the lawyer presenting the bill for the American Bar Association said it was not intended to be an act referring to labour disputes at all. Four justices dissented on that history.",
  "C", wp="Circuit City Stores, Inc. v. Adams", ch="claim", sc=True)

reach.txt:

@ Circuit City Stores v. Adams | 1
The ruling covers American workers only. Most European countries do not let an employer demand in advance that a worker give up going to court. Its importance is that it opened the door. Before it, forced arbitration at work was rare in the United States, and within two decades it bound more than half of the private workforce in the largest economy in the world.

grip_entries.txt:

@ Circuit City Stores v. Adams
The court read an exemption for seamen, railway workers and other workers engaged in commerce as meaning transport workers only. That part is now growing: in 2022 it covered those who load planes and in 2024 drivers of a bakery's goods, whoever their employer is. A driver for a delivery firm should therefore argue it first. State law may also protect transport workers where the federal act does not apply. An employee has to agree, and continuing to work after an email can count as that.

writeups_1.txt:

@ Circuit City
Saint Clair Adams had to sign away his right to sue in order to be considered for a sales job at an electronics shop in Santa Rosa, California. In 2001 Justice Anthony Kennedy held that the arbitration law of 1925 covers job contracts like his. The Act leaves out seamen, railroad employees and any other class of workers engaged in commerce, and he read that to mean transport workers only.

Merchants had asked for the Act to settle disputes between businesses. At the Senate hearing in 1923 the lawyer who presented the bill for the American Bar Association told the senators it was not intended to be an act referring to labour disputes at all. Four justices dissented on that history.


## Citizenship by investment (Malta)

```python

I("st", 1, "S", 2020, "Citizenship by investment (Malta)", "Valletta", "Malta", "Auberge de Castille",
  "Granted Maltese nationality, and with it citizenship of the European Union, in return for set payments and investments of about a million euros.",
  "The Maltese government said that granting nationality is a matter for each member state, and that the scheme brought in investment.",
  "Malta had sold passports since 2014 and raised more than a billion euros. In April 2025 the Court of Justice of the European Union ruled that a state may not grant its nationality, and so Union citizenship, as a commercial transaction, and that the scheme broke Union law.",
  "A", wp="Maltese nationality law", ppl=[("Joseph Muscat", "Prime Minister of Malta; introduced the first scheme in 2014")])

reach.txt:

@ Citizenship by investment (Malta) | 2
More than a dozen countries sell citizenship, beginning with Saint Kitts and Nevis in 1984, and many more sell residence. Malta's offer was worth the most because it opened 27 countries at once. The trade lets people with money leave behind taxes, courts or sanctions in their own country, while others are turned back at the same borders. The European ruling is the first serious limit on it.

grip_entries.txt:

@ Citizenship by investment (Malta)
A passport that opened all of the Union was for sale for about a million euros, until the court said in April 2025 that citizenship is a bond and not merchandise. Residence for money is still sold in Greece, Cyprus, Italy and others. Names of those who bought appeared in Malta's gazette among all new citizens, in order of first name, and journalists picked them out. Other sellers in the Caribbean and the Pacific depend on visa-free travel, which the Union can now suspend for that reason. Reports of a wrongly given passport can lead to its loss.

writeups_2.txt:

@ Citizenship by investment
For about a million euros in payments and investments, Malta would make a person a citizen, and so a citizen of the whole European Union. Joseph Muscat's government began the sales in 2014 and they raised more than a billion euros. Granting nationality is a matter for each member state, Malta maintained.

In April 2025 the Union's highest court disagreed. A state may not grant citizenship of the Union as a commercial transaction, it ruled, and the scheme broke the law.


## Civil asset forfeiture and equitable sharing

```python

I("cr", 1, "S", 1984, "Civil asset forfeiture and equitable sharing", "Tenaha, Texas", "United States", "Tenaha, Texas",
  "Lets police seize cash and property they suspect is linked to a crime without convicting the owner. The federal rules of 1984 let the seizing agency keep most of it.",
  "Congress said taking the proceeds of drug dealing would hit the trade harder than prison.",
  "The agency that decides what to seize keeps the money. In this town, police stopped drivers passing through, most of them Black or Latino, and had them sign over cash under threat of charges. The town settled a class action in 2012. The Institute for Justice counts at least 68.8 billion dollars forfeited since 2000. Four states have abolished the practice.",
  "D", wp="Civil forfeiture in the United States", big=1, ch="state",
  ppl=[("Ronald Reagan", "President; signed the Comprehensive Crime Control Act on 12 October 1984")])

reach.txt:

@ Civil asset forfeiture and equitable sharing | 2
The United States promoted forfeiture abroad as part of its policy on drugs, and Britain in its Proceeds of Crime Act of 2002, the states of Australia, the provinces of Canada and many others have since allowed the state to take property without a conviction. Some of them let the police keep a share, as Britain does. The idea was aimed at kingpins. In practice the sums are small, and they come mainly from people for whom a lawyer would cost more than the property is worth.

grip_entries.txt:

@ Civil asset forfeiture and equitable sharing
Police can take cash or a car without charging anyone, and the owner has to claim it back, usually within 35 days of the letter and with a form. Most never do. New Mexico, Nebraska, Maine and North Carolina have ended the practice, and others ask for a conviction first. The federal sharing programme lets local police keep up to 80 per cent in spite of that, unless the state forbids it. The Institute for Justice gives free help in some cases and grades each state's law, and records of seizures can be requested.

writeups_1.txt:

@ Civil asset forfeiture
Police in the United States can seize cash and property they suspect is linked to a crime without convicting the owner of anything. Under the Comprehensive Crime Control Act signed by Ronald Reagan in 1984 the agency that makes the seizure can keep most of it. Congress expected that taking the proceeds of drug dealing would hit the trade harder than prison.

The agency that decides what to seize is the one that keeps the money. In Tenaha, Texas, police stopped drivers passing through, most of them Black or Latino, and had them sign over their cash under threat of charges. The town settled a lawsuit in 2012. The Institute for Justice counts at least 68.8 billion dollars forfeited since 2000. Four states have abolished the practice.


## Clean Water Act, farm runoff exemptions

```python

I("en", 1, "S", 1977, "Clean Water Act, farm runoff exemptions", "Des Moines, Iowa", "United States", "Des Moines Water Works",
  "Leaves runoff from fields and water draining back from irrigation outside the permit system that covers factories and sewage works.",
  "Congress said water running off millions of fields cannot be traced to a pipe, and left it to states and voluntary programmes.",
  "The Environmental Protection Agency's surveys name agriculture as the leading source of pollution in the rivers and streams it has assessed. This city's water utility sued upstream farm drainage districts in 2015 over the nitrate it has to remove from drinking water, and the case was dismissed in 2017.",
  "D", wp="Agricultural pollution")

reach.txt:

@ Clean Water Act, farm runoff exemptions | 2
Farming is the main source of water pollution in much of the world, and most countries regulate it lightly. Europe has had limits on nitrate since a directive of 1991 and has struggled to enforce them. The American exemption sends fertiliser down the Mississippi to the Gulf, where it leaves an area without oxygen that in some summers is larger than Jamaica. The crops it grows feed animals and export markets worldwide.

grip_entries.txt:

@ Clean Water Act, farm runoff exemptions
The runoff from a field is the chief cause of dead water in the Gulf, and it needs no permit because a field is not a pipe. Large animal farms do need one if they discharge, and groups have won by showing it with photographs after rain. Cities that clean nitrate out of drinking water, as Des Moines tried in 2015, have not been able to charge the drainage districts. States can act: Ohio and Minnesota require buffer strips or plans in some areas. Federal farm money, renewed every five years or so, can be tied to it.

writeups_1.txt:

@ Clean Water Act, farm runoff
A factory needs a permit to discharge into a river. A farm whose fertiliser runs off its fields does not, and water draining back from irrigation was exempted in 1977, in amendments signed by Jimmy Carter. Runoff from millions of fields cannot be traced to a pipe, Congress reasoned, and was better left to the states and to voluntary programmes.

The Environmental Protection Agency's own surveys name agriculture as the leading source of pollution in the rivers and streams it has assessed. In 2015 the water utility of Des Moines, Iowa, sued drainage districts upstream over the nitrate it has to take out of the city's drinking water. The case was dismissed in 2017.


## Coalition Provisional Authority Order 17 (Iraq)

```python

I("st", 1, "S", 2004, "Coalition Provisional Authority Order 17 (Iraq)", "Nisour Square, Baghdad", "Iraq", "Nisour Square massacre",
  "Made foreign contractors working for the occupation in Iraq immune from Iraqi law.",
  "The occupation authority said contractors, like the troops they supported, needed protection from a legal system that was not yet working.",
  "In 2007 guards employed by the security company Blackwater shot dead 17 Iraqi civilians in this square, by the Iraqi government's count. Iraq could not prosecute them. The immunity was ended from January 2009 by the agreement under which American forces stayed in the country.",
  "A", wp="Coalition Provisional Authority Order 17",
  ppl=[("L. Paul Bremer", "Head of the Coalition Provisional Authority; signed the order")])

reach.txt:

@ Coalition Provisional Authority Order 17 (Iraq) | 2
The order applied to Iraq, but the United States has obtained protection from local courts for its forces in scores of countries, and contractors have often been included. War has meanwhile become an industry, with more contractors than soldiers in Iraq and Afghanistan at times. International law binds states and armies. Nobody has yet settled how it binds a company that is paid to fight.

grip_entries.txt:

@ Coalition Provisional Authority Order 17 (Iraq)
Contractors were placed outside Iraqi law from 2004 until the end of 2008. The guards of Blackwater were later tried in America and pardoned in 2020. The same words come back in agreements on bases and aid elsewhere, called status of forces agreements, which a parliament can ask to see. About the torture at Abu Ghraib a jury awarded three men 42 million dollars in 2024. The Montreux Document of 2008 sets out what states should require of private guards, and an association in Geneva accepts complaints against its members.

writeups_1.txt:

@ Coalition Provisional Authority
Two days before the American occupation of Iraq formally ended in 2004, its head, L. Paul Bremer, signed an order that made foreign contractors immune from Iraqi law. They needed protection, like the troops they supported, from a legal system that was not yet working.

In September 2007 guards from the security company Blackwater shot dead 17 civilians in Nisour Square in Baghdad, by the Iraqi government's count. Iraq could not prosecute them. The immunity ended in January 2009, under the security agreement of 2008 that let American forces stay.


## Code Noir (France)

```python

I("wk", 1, "S", 1685, "Code Noir (France)", "Versailles", "France", "Palace of Versailles",
  "The French royal decree that governed slavery in the colonies. It declared enslaved people to be movable property that could be bought, sold, mortgaged and inherited.",
  "The crown said the code would keep order in the colonies and see that the enslaved were baptised and fed.",
  "It stayed in force, with a break during the Revolution, until 1848. When France abolished slavery it compensated the owners and not the enslaved. In 2001 the French Parliament declared the slave trade and slavery a crime against humanity.",
  "A", wp="Code noir", ppl=[("Louis XIV", "King of France; issued the decree in March 1685"), ("Jean-Baptiste Colbert", "Minister of the navy and colonies; began the drafting, completed after his death by his son")])

reach.txt:

@ Code Noir (France) | 3
Spain, Britain, Portugal and the Netherlands each had slave laws for their colonies, and the French code was among the most complete and was extended to Louisiana in 1724. Together such laws made the sugar, cotton and coffee trades possible, and with them much early European capital. They also worked out the techniques, mortgages and insurance on human beings among them, that finance later used for other things.

grip_entries.txt:

@ Code Noir (France)
The code of 1685 listed what could be done to a human being as property. No one had formally abolished it after 1848, and the French parliament did so on 20 October 2026. The new law also makes the government report on what colonial law has left behind and leaves out reparation, though several senators asked for work on it to go on. An association in Martinique lost its claim for reparation in the highest court in 2019 and 2023, because the time had run out and nobody alive had been harmed in law. The questions of land in the Antilles and of the pesticide chlordecone, which a court held against the state in 2025, carry on the argument today.

writeups_2.txt:

@ Code Noir
In 1685 Louis XIV signed the decree that governed slavery in the French colonies. His minister Jean-Baptiste Colbert had begun the drafting. It declared enslaved people to be movable property that could be bought, sold, mortgaged and inherited. The crown described it as a way to keep order and to see that the enslaved were baptised and fed.

With one break during the Revolution it stayed in force until 1848. When France then abolished slavery it compensated the owners, in a law of 1849. In 2001 the French Parliament declared the slave trade and slavery a crime against humanity.


## Commodity Futures Modernization Act

```python

I("ma", 1, "S", 2000, "Commodity Futures Modernization Act", "Wilton, Connecticut", "United States", "Wilton, Connecticut",
  "Barred federal and state regulators from overseeing most privately traded derivatives, the contracts whose value depends on the price of something else.",
  "The Treasury, the Federal Reserve and the Securities and Exchange Commission told Congress that large banks could police these contracts themselves, and that rules would drive the business abroad.",
  "Eight years later the insurer AIG could not pay out on contracts of this kind, written from this town, and received 182 billion dollars of public support. The Financial Crisis Inquiry Commission called the Act a key turning point in the march toward the crisis. Congress reversed it in 2010.",
  "A", wp="Commodity Futures Modernization Act of 2000",
  ppl=[("Phil Gramm", "Senator for Texas, chairman of the Banking Committee; had the derivatives provisions added to a spending bill in December 2000"), ("Bill Clinton", "President; signed the Act on 21 December 2000"),
       ("Lawrence Summers", "Treasury Secretary; recommended the exemption"), ("Alan Greenspan", "Chairman of the Federal Reserve; recommended the exemption")])

reach.txt:

@ Commodity Futures Modernization Act | 3
The contracts it freed from oversight were traded between banks in every financial centre, and when they failed the losses went round the world. The crash of 2008 cost tens of millions of people their jobs in countries that had no say in the American law. Britain had taken the same light approach, partly to compete with New York, which is how one country's loose rule becomes the standard for others.

grip_entries.txt:

@ Commodity Futures Modernization Act
The act put private bets on loans, oil and food outside the supervision of any agency. The law of 2010 brought most of them to clearing houses and reporting, with gaps for foreign branches and for firms that say they are hedging. Today the live issue is limits on how much one trader may hold in wheat or oil, set by the commission CFTC after public comment. Groups from countries that import food have filed comments there. Its weekly reports show who holds what.

writeups_1.txt:

@ Commodity Futures
A derivative is a contract whose value depends on the price of something else. In December 2000 Phil Gramm, chairman of the Senate Banking Committee, had provisions added to a spending bill that barred regulators from overseeing most of those traded privately. Lawrence Summers at the Treasury and Alan Greenspan at the Federal Reserve had recommended it. Large banks could police such contracts themselves, they argued, and rules would drive the business abroad. Bill Clinton signed the bill four days before Christmas.

Eight years later the insurer AIG could not pay out on contracts of this kind, written from an office in Wilton, Connecticut, and received 182 billion dollars of public support. The commission on the crisis called the Act a key turning point in the march toward it. Congress reversed it in the Dodd-Frank Act of 2010.


## Companies Act 2008, social and ethics committees (South Africa)

```python

I("co", 0, "S", 2008, "Companies Act 2008, social and ethics committees (South Africa)", "Cape Town", "South Africa", "Houses of Parliament, Cape Town",
  "Requires listed and other large companies to appoint a board committee that monitors the company's record on labour, the environment and corruption.",
  "Parliament said companies are central to the country's social and economic life and should be held to account for more than profit.",
  wp="South African company law")

reach.txt:

@ Companies Act 2008, social and ethics committees (South Africa) | 1
The committee is a requirement of South African law and has had little effect outside the country. South Africa is, however, where many of Africa's largest mining, retail and banking groups are based, so it touches companies working across the continent. It is one of the few attempts anywhere to put the public interest inside the boardroom by law, next to the many that leave it to a yearly report.

grip_entries.txt:

@ Companies Act 2008, social and ethics committees (South Africa)
The committee must report to the shareholders' meeting on labour, corruption, the environment and consumers, and its members can be questioned there by anyone who holds a share or a proxy. Groups in Johannesburg such as Just Share buy one for that purpose. An amendment signed in 2024 will give shareholders a say on who sits on it and on how pay differs between the top and the bottom. State companies must have one too.

writeups_1.txt:

@ Companies Act 2008, social and ethics
South Africa requires listed and other large companies to appoint a board committee that watches over the company's record on labour, the environment and corruption. Parliament reasoned that companies are central to the country's social and economic life and should answer for more than their profit.


## Company registration without identity checks (United Kingdom)

```python

I("tx", 1, "S", 2006, "Company registration without identity checks (United Kingdom)", "Cardiff", "United Kingdom", "Cardiff",
  "For most of its history the British company register recorded whatever it was sent. It had no power to check that a director or owner was a real person or that an address was real.",
  "Governments said a register that was fast and cheap made Britain an easy place to start a business.",
  "British limited liability partnerships and Scottish limited partnerships with owners in secrecy jurisdictions carried much of the roughly 200 billion euros of suspect money that passed through Danske Bank's Estonian branch from 2007 to 2015. Parliament gave the registrar power to query and reject filings in 2023, and identity checks for directors began in 2025.",
  "A", wp="Companies House")

reach.txt:

@ Company registration without identity checks (United Kingdom) | 3
A British company has a respectable name and could be made in a day for about 12 pounds, and criminals all over the world bought them by the thousand. The register was open to the public, which most are not, and it was free to consult, so false entries looked like official facts. Britain's overseas territories offered secrecy, and Britain itself offered credibility. Many schemes used both.

grip_entries.txt:

@ Company registration without identity checks (United Kingdom)
Anyone could register a company with a false name from an armchair, and some did so as Donald Duck. Directors and owners have had to prove who they are since November 2025, over a year. The registrar can now ask questions, refuse and strike off, and errors can be reported by a form on the page of each company. That works: whole streets of false firms were removed after neighbours complained of the letters. Limited partnerships from Scotland remain a gap until the rest of the act of 2023 comes in. Agents must be registered too.

writeups_2.txt:

@ Company registration without
For most of its history the British company register wrote down whatever it was sent, and the Companies Act of 2006 kept it that way. Nobody checked that a director existed, or that an address did. Governments were proud of how quickly a business could be started. The registrar, Louise Smyth from 2017 to 2025, had to accept a filing that was complete even if it looked false.

British partnerships with owners hidden in other countries carried much of the roughly 200 billion euros of suspect money that passed through one Estonian bank branch, Danske Bank's, between 2007 and 2015. Parliament gave the registrar power to question and reject filings in the Economic Crime and Corporate Transparency Act of 2023, and checks on the identity of directors began in November 2025.


## Concession agreements passed into law (Firestone, Liberia)

```python

I("pr", 1, "S", 1926, "Concession agreements passed into law (Firestone, Liberia)", "Harbel", "Liberia", "Harbel",
  "Leased up to one million acres of Liberia to the Firestone rubber company for 99 years at six cents an acre a year, with a loan from a Firestone subsidiary that put American advisers in charge of the government's revenue.",
  "The Liberian government said the plantation and the loan would bring investment and clear its foreign debts.",
  "The lease covered about a tenth of the country's farmable land. A League of Nations commission reported in 1930 that officials had forced men to work, including on labour recruited for the plantation, and the president and vice-president resigned. The loan repayments took a large share of government revenue through the 1930s. The lease, revised several times, is still in force.",
  "D", wp="Firestone Natural Rubber Company", ppl=[("Harvey S. Firestone", "Founder of the Firestone Tire and Rubber Company; negotiated the concession and the loan"), ("Charles D. B. King", "President of Liberia; signed the agreements and resigned in 1930 after the League of Nations report")])

reach.txt:

@ Concession agreements passed into law (Firestone, Liberia) | 1
Agreements with the same four parts, one company, a very long lease, a small rent and a set of exemptions from the general law, governed fruit in Honduras and Guatemala, copper in Zambia and oil in the Gulf. They are still passed today. Liberia approved palm oil concessions on this model in 2009 and 2010, and about half of its land was at one time promised to companies. The answer to them has also been written into law: Liberia's Act of 2009 that obliges companies and the government to publish their contracts and payments, and its Land Rights Act of 2018, which recognises what villages own by custom. Neither of them undoes an agreement already signed.

grip_entries.txt:

@ Concession agreements passed into law (Firestone, Liberia)
A contract passed as a law cannot be changed by the next government alone, and in Liberia one from 1926 still shapes a whole region. Firestone's terms were renegotiated in 2008, and the text is public. Workers there won an elected union in 2007 and lower quotas. The IFC upheld complaints about a neighbouring estate in 2024. When a parliament is asked to ratify a contract as a statute, the right moves are to ask for a hearing in the district, a limit of years and a clause that later health and labour law will apply.

writeups_2.txt:

@ Concession agreements passed into law (Firestone, Liberia)
A concession agreement of this kind is signed by a government and a company and then passed by parliament, so that it stands as a special law for one investor and overrides the ordinary law on tax, land and labour. In 1926 Harvey S. Firestone wanted rubber that the British Empire did not control. Charles D. B. King, the president of Liberia, leased him up to one million acres for 99 years at six cents an acre a year, and the legislature approved it. With the lease came a loan from a Firestone subsidiary that put American advisers in charge of the government's revenue. The government hoped for investment and a way out of its foreign debts.

The lease covered about a tenth of the country's farmable land. In 1930 a League of Nations commission reported that officials had forced men to work, including some recruited for the plantation, and King resigned. Repaying the loan took a large share of the government's income through the 1930s. A new agreement was passed in 2005 and improved in 2008, and it runs until 2041.


## Contracts that no later law can change (Peru, article 62 of the Constitution)

round8_e.txt:

@ Contracts that no later law can change (Peru, article 62 of the Constitution) | xb | C | 1993 | Lima | Peru | -77.0249,-12.0476 | D | 1 | https://lpderecho.pe/contrato_ley-ordenamiento-juridico-peruano/
Peru lets its government sign a contract-law, a contrato-ley, with an investor. Once signed, the tax rate and other rules named in it stay as they were for the whole term, whatever Congress decides afterwards. Article 62 of the constitution passed under President Alberto Fujimori puts this beyond the reach of any statute. The country had just come through hyperinflation and war, and the promise was meant to bring companies back.
Mining companies signed the largest of them. When metal prices rose after 2003 and the public asked for a tax on the windfall, companies with such contracts could not be made to pay, and agreed to a voluntary contribution of their own. Voters may choose a new parliament, and for these companies nothing follows from it.
~ Promises to freeze the law are found in mining and oil contracts from Mongolia to Zambia, usually as a clause. Peru and a few neighbours wrote them into general law, and Peru alone among them put them in its constitution. They matter because a mine may run for thirty years, while a majority lasts five.
~ The contracts are signed by the energy and mines ministry or the investment agency ProInversión, and their texts can be asked for under the access to information law, Law 27806. The frozen list is the thing to read: in general it covers tax, currency and export rules, and a company cannot use it to escape a new safety or environmental duty that the contract does not name. Each contract has an end date and a new one requires a new investment, so a renewal can be opposed in advance. A change to article 62 needs two votes of two thirds in Congress, or a majority there and a referendum.
+ Alberto Fujimori | President of Peru; his majority in the constituent congress wrote the constitution of 1993 | -77.0300,-12.0450 | Government Palace, Lima | President of Peru from 1990 to 2000. He closed Congress in 1992, had a new constitution written, and sold most state companies. He was later imprisoned for killings by an army squad and for corruption, and died in 2024.


## Criminal defamation (Thailand, sections 326 to 328 of the Criminal Code)

round8_e.txt:

@ Criminal defamation (Thailand, sections 326 to 328 of the Criminal Code) | po | S | 1956 | Lopburi | Thailand | 100.6530,14.7990 | C | 1 | https://www.ilaw.or.th/articles/60189
Fourteen workers from Myanmar told Thailand's human rights commission in 2016 that a chicken farm near Lopburi paid them too little and kept their papers. The farm, Thammakaset, filed criminal complaints against them, and then, in the following years, against reporters, researchers and others who had repeated the story. Most were acquitted after years in court. Under the code issued by the government of Plaek Phibunsongkhram in 1956, defamation is a crime, with up to two years in prison if it is published. Its purpose is to protect a person's good name.
A private company can bring such a criminal case by itself, in any province where the words could be read. One study counted more than 595 suits of this kind to silence criticism.
~ Thailand packs much of the world's tuna, rubber gloves and chicken, and nearly everything known about the work there comes from workers and the groups that help them. In most of Asia, and in parts of Europe, a false statement about a company is still a matter for the criminal law. The English name for the suits is SLAPP, short for strategic lawsuit against public participation.
~ Section 161/1 of the Criminal Procedure Code, added in 2019, lets a court throw out a private case brought in bad faith. Lawyers report that it is hardly ever used, and it does not apply when the complaint goes through the police. Two bills to do better were being discussed at the end of 2026, one from the justice ministry and one from an opposition party, and support from buyers abroad carries weight with that government. Section 329 protects fair comment on a public matter, so reports are safest when they quote official findings. Under the European Union's due diligence rules a buyer has to ask how its supplier treats people who complain.
+ Plaek Phibunsongkhram | Prime Minister of Thailand when the Criminal Code was issued in 1956 | 100.5120,13.7640 | Government House, Bangkok | Field marshal and Prime Minister of Thailand for most of the years from 1938 to 1957. The country's Criminal Code dates from the end of his time in office.


## Decree of Muharrem (the Ottoman Public Debt Administration)

grip_entries.txt:

@ Decree of Muharrem (the Ottoman Public Debt Administration)
Bondholders had their own office in Istanbul, with 5,000 and more officials, who collected the tax on salt, tobacco, silk and stamps. The sultan signed it in 1881, because he could not pay. It took about a quarter of the state's income. Turkey paid the last of it in 1954. Look for the same in a modern loan: an account abroad into which the customs or the oil pay first, a foreign director in the ministry, a tax pledged to one lender. Greece in 1898 and Egypt in 1876 had the like. Today it is called an escrow or a revenue pledge, and the promise not to give such a thing is in World Bank loans, so a government can refuse with that.

round8_d.txt:

@ Decree of Muharrem (the Ottoman Public Debt Administration) | xb | T | 1881 | Istanbul | Turkiye | 28.9744,41.0123 | D | 3 | wp=Ottoman Public Debt Administration
The Ottoman Empire had borrowed heavily in London and Paris and stopped paying in 1875. Sultan Abdul Hamid II agreed in December 1881 to hand part of his state over to the lenders. A council of their representatives would collect the taxes on salt, tobacco, stamps, spirits, fish and silk and send the money abroad. The debt was cut by almost half in return, and credit was restored.
The administration came to employ 5,000 people and more, at times more than the finance ministry. It answered to bondholders. Peasants who grew a little tobacco for themselves were hunted by the guards of a private monopoly, and thousands of people died in the clashes.
~ Egypt had been put under a similar control in 1876, which ended in British occupation, and Tunisia, Greece, Serbia, China, the Dominican Republic and Haiti followed. European and American officials collected the customs in each. The International Monetary Fund and the supervisors sent to Athens after 2010 do not take the money themselves. They write the conditions, and the comparison has been made by Turks and Greeks alike. Turkey paid the last instalment in 1954.
+ Abdul Hamid II | Ottoman sultan; issued the decree | 29.0115,41.0497 | Yıldız Palace, Istanbul | Sultan from 1876 until he was deposed in 1909. He suspended the constitution, ruled through the police and is held responsible for massacres of Armenians in the 1890s.


## Dismissal at a fixed price (France, the Macron scale)

round8_e.txt:

@ Dismissal at a fixed price (France, the Macron scale) | wk | S | 2017 | Paris | France | 2.3190,48.8570 | A | 1 | https://www.actu-juridique.fr/social/bareme-macron-le-comite-europeen-des-droits-sociaux-rouvre-le-debat/
What does it cost to dismiss someone without a good reason? In France a table gives the answer, by years of service, and it ends at twenty months' pay. Before 2017 a labour judge set the sum from the damage the person had suffered. President Emmanuel Macron and the labour minister, Muriel Pénicaud, brought in the scale by ordinance, saying that small employers were afraid to hire as long as the risk was unknown.
A known price can be put in the budget. Someone with two years in the job can get at most three and a half months' pay, however long the unemployment afterwards. In March 2022 the European Committee of Social Rights found that the scale breaks the European Social Charter, which France has signed and which promises adequate compensation. Two months later the Court of Cassation told French judges to apply it all the same.
~ Italy tried a fixed tariff in its Jobs Act of 2015 and its Constitutional Court struck down the automatic part in 2018. Spain has had a set number of days' pay for a long time and was also found in breach of the Charter. The American rule is employment at will, where the price is usually nothing. Europe has been moving toward the idea that a wrongful dismissal is a cost of business and not a wrong to be undone.
~ The ceiling falls away where the dismissal was void and not simply unjustified. That covers harassment, discrimination, union activity, pregnancy, whistleblowing and the breach of a basic freedom, and there the minimum is six months' pay with no maximum. So the facts to gather are the ones that show such a motive. The case starts at the conseil de prud'hommes, the labour court, within twelve months of the dismissal. Trade unions can bring further complaints to the European Committee, which has repeated its finding.
+ Emmanuel Macron | President of France; signed the ordinance of 22 September 2017 | 2.3165,48.8704 | Élysée Palace, Paris | President of France since 2017, earlier a banker and economy minister. He loosened the labour code by ordinance in his first months in office.
+ Muriel Pénicaud | labour minister; presented the ordinance | 2.3190,48.8570 | Ministry of Labour, Paris | French labour minister from 2017 to 2020, earlier head of human resources at the food company Danone.


## Energy Policy Act, section 322 (the Halliburton loophole)

```python

I("en", 1, "S", 2005, "Energy Policy Act, section 322 (the Halliburton loophole)", "Dimock, Pennsylvania", "United States", "Dimock Township, Susquehanna County, Pennsylvania",
  "Rewrote the Safe Drinking Water Act's definition of underground injection to leave out the fluids used in fracking for oil and gas, apart from diesel.",
  "Congress relied on a 2004 study by the Environmental Protection Agency which concluded that fracking in coal seams posed little or no threat to drinking water.",
  "The agency's full assessment, finished in 2016, found that fracking can and does affect drinking water in some circumstances. One of its own engineers, Weston Wilson, had told Congress in 2004 that the first study's conclusions were unsupportable and that members of its review panel had ties to the industry. In this township, wells were contaminated with methane from 2009, and the driller pleaded no contest to environmental crimes in 2022.",
  "B", wp="Exemptions for fracking under United States federal law", big=1, ch="pollute",
  ppl=[("Joe Barton", "Representative for Texas; sponsor of the Energy Policy Act of 2005"), ("George W. Bush", "President; signed the Act on 8 August 2005"),
       ("Dick Cheney", "Vice President and former chief executive of Halliburton, the oilfield company after which the exemption is nicknamed; led the 2001 energy task force")])

reach.txt:

@ Energy Policy Act, section 322 (the Halliburton loophole) | 2
The exemption is American, and the boom it helped changed the world's energy supply. Fracking made the United States the largest producer of oil and gas and a leading exporter, and companies took the method to Argentina, Canada, Australia and China. France, Germany and others banned it instead. An industry that asks to be left out of the water law has in effect said that it expects to touch the water.

grip_entries.txt:

@ Energy Policy Act, section 322 (the Halliburton loophole)
The company need not tell the water authority what it pumps into the ground, unless it is diesel. Over twenty states ask for a list on the site FracFocus, with trade secrets left out. A landowner should have the well tested before drilling starts, because without that first result no later one proves anything. Towns have used their planning powers, and New York, Vermont, Maryland, Washington and California have banned the method or ended new permits. Injection wells for the waste do need a federal permit, with a public hearing.

writeups_1.txt:

@ Energy Policy Act, section 322
Anyone who injects fluid underground in the United States needs a permit, because it can reach drinking water. That is the rule of the Safe Drinking Water Act of 1974. In 2005 Congress rewrote its definition so that fluids used in fracking for oil and gas are not counted, apart from diesel. Joe Barton sponsored the Act and George W. Bush signed it. It is known as the Halliburton loophole, after the oilfield company that Vice President Dick Cheney had run. Congress relied on a study of 2004 by the Environmental Protection Agency, which found that fracking in coal seams posed little or no threat to drinking water.

One of the agency's own engineers, Weston Wilson, had told Congress that the study's conclusions were unsupportable and that members of its review panel had ties to the industry. The agency's full assessment, finished in 2016, found that fracking can and does affect drinking water in some circumstances. In Dimock, Pennsylvania, wells were contaminated with methane from 2009, and the driller pleaded no contest to environmental crimes in 2022.


## Epic Systems Corp. v. Lewis

```python

I("ma", 1, "R", 2018, "Epic Systems Corp. v. Lewis", "Verona, Wisconsin", "United States", "Verona, Wisconsin",
  "Held that an employer can require workers to waive the right to bring wage claims together, and to take each claim alone to private arbitration.",
  "The court said Congress told judges in 1925 to enforce arbitration agreements as written, and the later labour law does not clearly say otherwise.",
  "A survey for the Economic Policy Institute found 56 per cent of private-sector workers outside unions bound by such terms, about 60 million people, and about one covered worker in 10,400 filing a claim in a year. In 2022 Congress itself took sexual assault and harassment claims back out of forced arbitration.",
  "C", wp="Epic Systems Corp. v. Lewis", big=1, ch="claim", sc=True)

reach.txt:

@ Epic Systems Corp. v. Lewis | 1
No other rich country allows an employer to do this to so many people, and the ruling has no force abroad. With Circuit City and Concepcion it completed a line of three cases that removed most American workers and customers from the public courts. Wage theft costs workers in the United States billions of dollars a year, and this is a main reason why so little of it is ever claimed back.

grip_entries.txt:

@ Epic Systems Corp. v. Lewis
About 60 million American workers are bound by such clauses, and together they may not go to court over unpaid hours. The labour board and the department of labour are not bound, so a complaint there can still cover a whole shop. In California workers use the Private Attorneys General Act to sue for the state. A walkout by two or more people over pay is still protected by section 7 of the labour act, arbitration clause or not. The bill called the FAIR Act would end such clauses.

writeups_1.txt:

@ Epic Systems
Workers at a software company in Wisconsin tried to bring a claim for unpaid overtime together. Their employer had sent them an email saying that by continuing to work there they agreed to take any claim alone to a private arbitrator. In 2018 Justice Neil Gorsuch held them to it. Congress told judges in 1925 to enforce arbitration agreements as written, he reasoned, and the later labour law does not clearly say otherwise.

A survey for the Economic Policy Institute found 56 per cent of private-sector workers outside unions bound by such terms, about 60 million people, and about one in 10,400 of them filing a claim in a year. In 2022 Congress took claims of sexual assault and harassment back out of forced arbitration.


## European Union trade and fisheries agreements with Morocco covering Western Sahara

```python

I("xb", 1, "T", 2019, "European Union trade and fisheries agreements with Morocco covering Western Sahara", "Luxembourg", "Luxembourg", "Court of Justice of the European Union",
  "Extended the European Union's lower tariffs and its fishing rights under agreements with Morocco to Western Sahara, a territory Morocco has controlled since 1975 and which the United Nations lists as not yet decolonised.",
  "The European Commission and Council said the agreements benefited the population of the territory and that they had consulted local groups.",
  "The court here ruled in October 2024 that the people of Western Sahara had not consented to the agreements, that consulting the present population was not the same thing, and that the agreements were invalid. It had already ruled in 2016 and 2018 that the earlier agreements could not apply to the territory.",
  "A", wp="EU–Morocco Fisheries Partnership Agreement")

reach.txt:

@ European Union trade and fisheries agreements with Morocco covering Western Sahara | 2
The judgments have a meaning for every occupied territory, because they say that an occupier cannot sell what belongs to the people under it. Western Sahara has phosphate for the world's fertiliser, rich fishing grounds and now wind farms. In 2025 the European Union made a new arrangement with Morocco that again lets in goods from the territory. Other states, among them the United States, have recognised Morocco's claim outright.

grip_entries.txt:

@ European Union trade and fisheries agreements with Morocco covering Western Sahara
Goods and fish from Western Sahara need the consent of its people, and the judgments of October 2024 ended the deals that lacked it. A new arrangement in 2025 speaks of benefits to the population in place of consent and is being challenged again. Shops and importers can be asked for the region on the label of melons and tomatoes from Dakhla, which the court requires. Fleets from Spain lost their permits. The Polisario Front can bring the cases, so the question of who speaks for a people without a state has an answer there that others could use.

writeups_2.txt:

@ European Union trade and fisheries
Morocco has controlled Western Sahara since 1975, and the United Nations lists the territory as not yet decolonised. The European Union's trade and fishing agreements with Morocco covered it anyway. The Commission maintained that they benefited the local population and that it had consulted local groups.

In October 2024 the Union's own highest court, with Koen Lenaerts as its president, ruled that the people of Western Sahara had not consented, that asking whoever lives there now is not the same thing, and that the agreements were invalid. It had already ruled against earlier versions in 2016 and 2018.


## Export processing zone labour law (Bangladesh)

```python

I("wk", 1, "S", 2019, "Export processing zone labour law (Bangladesh)", "Dhaka Export Processing Zone, Savar", "Bangladesh", "Savar Upazila",
  "Bars trade unions in the country's export zones, where garments and other goods are made for foreign buyers. Workers may form only a welfare association inside each factory.",
  "The government said investors need assurance of uninterrupted production.",
  "Bangladesh ratified the International Labour Organization's convention on freedom of association in 1972. The organisation's committee of experts has repeatedly asked the country to bring the zone law into line with it.",
  "A", wp="Bangladesh Export Processing Zone Authority")

reach.txt:

@ Export processing zone labour law (Bangladesh) | 2
The Bangladeshi law matters less for its own text than as one example of a model used almost everywhere. The United Nations counts more than 5,000 special zones in close to 150 countries, many offering companies lower taxes and weaker labour rights to attract them. Bangladesh is the second largest exporter of clothing in the world, so what its zones forbid is in wardrobes on every continent.

grip_entries.txt:

@ Export processing zone labour law (Bangladesh)
A worker in the zone can join a welfare association and not a union, and its leaders can be named to the zone authority for dismissal. The complaint against this is at the ILO, and the European Union has made one labour law for all part of its conditions. Buyers such as H&M and Inditex have signed global agreements with IndustriALL that apply also in zones, and the complaint goes through that union. The list of factories in a zone is on the authority's website, so a label can be matched with a place.

writeups_1.txt:

@ Export processing zone
Trade unions are barred from Bangladesh's export zones, where clothing and other goods are made for foreign buyers. Under the law passed in 2019 by the government of Sheikh Hasina, workers may form only a welfare association inside each factory. The government said investors need assurance of uninterrupted production.

Bangladesh ratified ILO Convention 87, on the freedom to form unions, in 1972. The committee that watches over the convention has asked the country again and again to bring its zone law into line.


## Exxon Shipping Co. v. Baker

```python

I("ha", 1, "R", 2008, "Exxon Shipping Co. v. Baker", "Bligh Reef, Prince William Sound, Alaska", "United States", "Bligh Reef",
  "Cut the punitive damages for the Exxon Valdez oil spill from 2.5 billion dollars to 507.5 million, the same amount as the losses Exxon had been ordered to repay.",
  "The court said punitive awards are unpredictable, and that in cases at sea a ratio of one to one between punishment and loss is a fair upper limit.",
  "The jury had first set the punishment at 5 billion dollars in 1994. Exxon's profit in the year before the ruling was 40.6 billion dollars. Punishment set no higher than the damage leaves a company that weighs the cost of safety against the cost of a spill with nothing to fear beyond the bill it would owe anyway.",
  "D", wp="Exxon Shipping Co. v. Baker", big=1, ch="pollute", sc=True)

reach.txt:

@ Exxon Shipping Co. v. Baker | 1
The one-to-one limit binds American courts in cases at sea, and lower courts have borrowed it elsewhere. Most legal systems do not allow punitive damages at all, so the United States was one of the few places where a company could be made to fear a jury. The case took nineteen years, and thousands of fishermen and Alaska Natives who were owed money died before it was paid.

grip_entries.txt:

@ Exxon Shipping Co. v. Baker
A jury had set five billion dollars, and the court allowed about 500 million, one dollar of punishment for each dollar of harm. The ratio binds only cases at sea, and lawyers for companies quote it everywhere. States set their own limits, and some have none. For claimants the lesson is to prove as much actual damage as possible, lost seasons, illness and stress included, because the punishment is a multiple of that. Some of the oil can still be found under the stones of Prince William Sound.

writeups_1.txt:

@ Exxon Shipping
In 1989 the tanker Exxon Valdez ran onto Bligh Reef in Alaska and spilled about eleven million gallons of oil. A jury ordered Exxon to pay 5 billion dollars in punishment, which an appeals court halved. In 2008 Justice David Souter cut it to 507.5 million, the same as the losses Exxon had to repay. Punitive awards are unpredictable, he wrote, and in cases at sea one to one is a fair upper limit.

Exxon's profit the year before was 40.6 billion dollars. A company weighing the cost of safety against the cost of a spill has little to fear from a punishment no higher than the bill it would owe anyway.


## Fair Labor Standards Act, exclusion of farm and domestic workers

```python

I("wk", 1, "S", 1938, "Fair Labor Standards Act, exclusion of farm and domestic workers", "Washington, DC", "United States", CAP,
  "Left farm workers and domestic servants out of the minimum wage and overtime rules. Farm workers still have no federal right to overtime, and children may work on farms from the age of 12.",
  "Sponsors said farms and private homes were local matters and too scattered for federal inspectors to supervise.",
  "Historians who have read the record of the debates, among them Ira Katznelson, show that the exclusions were the price of the votes of Southern members of Congress. Most Black workers in the South at the time were farm labourers or domestic servants.",
  "B", wp="Fair Labor Standards Act of 1938")

reach.txt:

@ Fair Labor Standards Act, exclusion of farm and domestic workers | 2
Leaving out the people who grow food and clean houses is a worldwide habit. The International Labour Organization counts about 76 million domestic workers and found that a large share have no limit on their hours and no right to a minimum wage. Its Domestic Workers Convention of 2011, also on this map, was written to end that. The American exclusion is one of the best documented cases of why such gaps exist and whom they fall on.

grip_entries.txt:

@ Fair Labor Standards Act, exclusion of farm and domestic workers
Farm workers still have no federal right to overtime and home carers got it only in 2015, a rule the labour department has proposed to take back. States have stepped in: California, New York, Washington, Oregon and Colorado have extended overtime to the fields in stages, and more than ten have a bill of rights for domestic workers. A live-in worker can still claim the minimum wage for each hour. The exclusion was written in 1938 to satisfy planters, a history that is useful in a legislature.

writeups_1.txt:

@ Fair Labor Standards Act, exclusion
The law of 1938 that gave American workers a minimum wage and overtime left out farm workers and domestic servants. Its sponsors called farms and private homes local matters, too scattered for federal inspectors to supervise. Franklin D. Roosevelt signed it.

Historians who have read the record of the debates, among them Ira Katznelson, show that the exclusions were the price of the votes of Southern members of Congress. Most Black workers in the South at the time were farm labourers or domestic servants. Farm workers still have no federal right to overtime, and children may work on farms from the age of 12.


## Federal Mining Act (Germany) and the Garzweiler ruling

round8_e.txt:

@ Federal Mining Act (Germany) and the Garzweiler ruling | pr | S | 1980 | Garzweiler, Rhineland | Germany | 6.5000,51.0600 | Q | 1 | https://www.bundesverfassungsgericht.de/SharedDocs/Pressemitteilungen/DE/2013/bvg13-076.html
Coal under a German village does not belong to the village. The Federal Mining Act of 1980 treats the chief minerals as free of the landowner, and lets a company that holds the mining right apply to have houses and churches expropriated where the public good requires a supply of raw materials. The open pit of Garzweiler in the Rhineland meant moving around 7,000 people.
For a long time those people could go to court only at the end, when their own house was to be taken and the pit had reached the garden. In December 2013 the Constitutional Court ruled that they must be able to challenge the plan for the whole mine at the start. It also left the plan for Garzweiler in place.
~ The act gives energy supply a weight that the climate did not have in 1980, and mining companies elsewhere have similar privileges, for instance in the General Mining Law of the United States. The timing point reaches further, because in most countries the decision that matters is taken in a framework plan that nobody living there has read.
~ From the ruling comes a practical rule: go to court against the framework plan, in German the Rahmenbetriebsplan, and do not wait for the letter about the house. Public good has to be shown for the whole project, and since a climate ruling of the same court in 2021 the state's duty to future generations can be part of that. The villages of the last pits were saved in some cases by politics, when the phase-out of Rhineland coal was brought forward to 2030, and Lützerath was still cleared in 2023.


## Feres v. United States

```python

I("st", 1, "R", 1950, "Feres v. United States", "Pine Camp (now Fort Drum), New York", "United States", "Fort Drum",
  "Held that members of the armed forces cannot sue the government for injuries connected to their service, including injuries from the mistakes of military doctors.",
  "The court said service members already receive benefits for injury, and that lawsuits would bring civilian courts into questions of military discipline.",
  "A surgeon's error in a military hospital raises no question of discipline. Justice Scalia wrote for four justices in 1987 that the case was wrongly decided. In 2019 Congress opened a claims process for medical malpractice in military hospitals, accepting that the reason did not reach those cases.",
  "A", wp="Feres v. United States", ch="state", sc=True)

reach.txt:

@ Feres v. United States | 1
Britain removed a similar bar in 1987, and no other country follows the American case. It reaches into business in one way. In 1988, in Boyle v. United Technologies, the Supreme Court drew on the same line of thought to protect companies that build military equipment to government order, so a soldier killed by a badly designed helicopter often has no claim against the state or the manufacturer.

grip_entries.txt:

@ Feres v. United States
A soldier hurt by a military doctor's mistake cannot sue, and neither can the family. Since 2019 there is a claim inside the army for medical errors, with a deadline of two years, decided by the army itself, and few have been paid. The water at Camp Lejeune led to an act in 2022 that opened the courts for one base, which shows that Congress can make an exception. Contractors can be sued in some cases. The justices have been asked again and again to overturn the rule, and Justice Thomas has agreed each time.

writeups_1.txt:

@ Feres v. United States
Rudolph Feres died in a barracks fire at Pine Camp, New York, in 1947. In another of the cases joined to his, an army surgeon had left a towel inside a soldier. In 1950 Justice Robert H. Jackson held that members of the armed forces cannot sue the government for injuries connected to their service. They already receive benefits, he wrote, and lawsuits would bring civilian courts into questions of military discipline.

A surgeon's mistake raises no question of discipline. Justice Antonin Scalia wrote for four justices in 1987 that the case was wrongly decided. In 2019 Congress opened a way to claim for malpractice in military hospitals, accepting that the reason did not reach those cases.


## Free entry mineral claims (British Columbia)

```python

I("pr", 1, "S", 1996, "Free entry mineral claims (British Columbia)", "Banks Island", "Canada", "Banks Island (British Columbia)",
  "Lets anyone with a free miner certificate register a mineral claim over Crown land through an online map, for a small fee, without telling the First Nation whose territory it is.",
  "The province says free entry, a rule from the gold rush of the 1850s, gives prospectors the certainty they need to explore.",
  "In 2023 the Supreme Court of British Columbia ruled, in a case brought by the Gitxaała Nation, that granting claims this way breaches the Crown's constitutional duty to consult, and gave the province 18 months to change the system.",
  "A", wp="Gitxaala Nation")

reach.txt:

@ Free entry mineral claims (British Columbia) | 1
Other Canadian provinces and territories have the same system or had it until courts intervened, and it comes from the same gold rush rules as the American mining law of 1872. Canada matters here because so many of the world's mining companies are raised and listed there. They learn at home that a claim comes first and that the people on the land are dealt with afterwards.

grip_entries.txt:

@ Free entry mineral claims (British Columbia)
Anyone could claim minerals on another's land with a computer and a few dollars. The Gitxaała and Ehattesaht won in 2023, when the court said that the province has to consult before it grants a claim, and since March 2025 it does so. In December 2025 the appeal court went further and said that the whole system did not fit the province's own act on Indigenous rights. The province has answered by planning to repeal that act in the spring of 2027, and the Supreme Court of Canada put off the hearing for it, so the act itself is now what has to be defended. Landowners and towns can check claims on the public map. Ontario, Quebec and the Yukon have similar systems, and cases are under way there.

writeups_2.txt:

@ Free entry mineral claims
Anyone with a cheap certificate can claim the minerals under Crown land in British Columbia by clicking on an online map, under the Mineral Tenure Act of 1996. The rule goes back to the gold rush of the 1850s, and the province defends it as giving prospectors the certainty they need. Nobody had to tell the First Nation whose land it was.

The Gitxaała Nation went to court over claims on Banks Island. In 2023 Justice Alan Ross of the province's Supreme Court ruled that granting claims in this way breaches the Crown's constitutional duty to consult, and gave the government 18 months to change the system.


## General Allotment Act (the Dawes Act)

```python

I("pr", 1, "S", 1887, "General Allotment Act (the Dawes Act)", "Washington", "United States", "United States Capitol",
  "Broke up tribal reservations into plots for individual tribal members and declared the rest surplus, to be sold to settlers.",
  "Its sponsors said private ownership would turn Native Americans into self-supporting farmers and citizens.",
  "Tribal land fell from about 138 million acres in 1887 to about 48 million by 1934, much of the remainder desert. Congress ended allotment in the Indian Reorganization Act of 1934, after a report it had commissioned found the policy had produced poverty and not farmers.",
  "AB", wp="Dawes Act", ppl=[("Henry L. Dawes", "Senator for Massachusetts, chairman of the Committee on Indian Affairs; sponsor of the Act"), ("Grover Cleveland", "President; signed the Act on 8 February 1887")])

reach.txt:

@ General Allotment Act (the Dawes Act) | 2
Canada tried it in its Indian Act and Mexico in a law of 1856 that broke up village lands, and giving out individual title remains standard advice from development banks to countries where land is held in common. The Act is the best documented test of that advice, because its makers were largely sincere and the land was still lost. What is left is so divided among heirs that oil and grazing companies can often lease it cheaply.

grip_entries.txt:

@ General Allotment Act (the Dawes Act)
Ninety million acres left Native hands, and what was kept is split among so many heirs that one field may have hundreds of owners. None can use it without the rest. A federal programme spent 1.7 billion dollars until 2022 buying such shares for tribes, after the Cobell lawsuit had shown that the government lost track of the rents. Heirs can write a will that keeps the land whole, and legal groups help. A tribe may also ask the interior department to take bought land into trust, which frees it from state tax.

writeups_2.txt:

@ General Allotment Act
Senator Henry L. Dawes of Massachusetts believed that private property would turn Native Americans into self-supporting farmers. His Act, which Grover Cleveland signed in 1887, broke reservations into plots for individual tribal members and opened what was left to settlers.

Tribal land fell from about 138 million acres to about 48 million by 1934, and much of the remainder was desert. A report for the government had by then found that the policy produced poverty and not farmers. Congress ended it that year.


## Harlow v. Fitzgerald (qualified immunity)

```python

I("st", 1, "R", 1982, "Harlow v. Fitzgerald (qualified immunity)", "The Pentagon, Virginia", "United States", "The Pentagon",
  "Shields a government official from a lawsuit for violating someone's rights unless an earlier court had already held very similar conduct unlawful.",
  "The court said officials would otherwise be distracted from their duties and deterred from acting by the fear of paying damages themselves.",
  "A study by the law professor Joanna Schwartz of 81 police departments over six years found that officers personally paid 0.02 per cent of the money awarded against them. Their employers paid the rest. The personal ruin the court set out to prevent was not occurring.",
  "B", wp="Harlow v. Fitzgerald", ch="state", sc=True)

reach.txt:

@ Harlow v. Fitzgerald (qualified immunity) | 1
The rule is American, and most other rich countries let a victim sue the police or the state directly. It has become known worldwide since 2020 through the protests over police killings. It belongs to this map for what it does to the price of abuse. If the official is immune and the city is hard to sue, the cost of a violation falls on the person who suffered it.

grip_entries.txt:

@ Harlow v. Fitzgerald (qualified immunity)
An official pays only if earlier cases had already said that nearly the same act was unlawful. Colorado and New Mexico now allow suits under their own constitutions without that defence, since 2020 and 2021, and other states can pass the same. A city or county has no immunity if a policy or a lack of training was to blame, so that should be pleaded as well. Officers almost never pay themselves. Payments are public, and a city council can be asked for the yearly sum and for the names that come up twice.

writeups_1.txt:

@ Harlow v. Fitzgerald
An official who violates someone's rights cannot be sued for it unless an earlier court had already held very similar conduct unlawful. Justice Lewis F. Powell Jr. set the rule in this form in 1982, in a case about two of President Nixon's aides. Officials would otherwise be distracted from their duties, he wrote, and afraid to act for fear of paying damages themselves.

The law professor Joanna Schwartz studied 81 police departments over six years and found that officers had personally paid 0.02 per cent of the money awarded against them. Their employers paid the rest. The ruin that the court set out to prevent was not happening.


## Harrington v. Purdue Pharma

```python

I("li", 0, "R", 2024, "Harrington v. Purdue Pharma", "Stamford, Connecticut", "United States", "Stamford, Connecticut",
  "Held that a bankruptcy court cannot release the Sackler family, who had not filed for bankruptcy themselves, from the claims of opioid victims without the victims' consent.",
  "The court said the bankruptcy code gives a discharge to the debtor who puts its assets on the table, and to no one else.",
  wp="Harrington v. Purdue Pharma L.P.")

reach.txt:

@ Harrington v. Purdue Pharma | 1
The decision binds only American courts, and it closed a route by which wealthy owners could buy protection from lawsuits through someone else's bankruptcy. That route had been used for asbestos makers, the Catholic Church and the Boy Scouts. It has an effect abroad because the drug makers and funds that used such releases work in many countries, and because it is a rare case of a court refusing to stretch protection meant for the bankrupt.

grip_entries.txt:

@ Harrington v. Purdue Pharma
The judges held by five votes to four that bankruptcy may not free people who are not bankrupt themselves, here the Sackler family, unless those harmed agree. A new plan with more money, about 7.4 billion dollars, was approved in November 2025 and releases only those who accept. For other cases the thing to look for is the opt-out: in many plans silence counts as consent, so a form has to be sent back to keep the right to sue.

writeups_1.txt:

@ Harrington v. Purdue
The Sackler family, who owned the maker of the painkiller OxyContin, offered billions of dollars to its bankruptcy in return for being released from every opioid lawsuit. They had not filed for bankruptcy themselves. In 2024 the Supreme Court refused. A discharge is for a debtor who puts its assets on the table, the court held, and nobody else.


## Hoffman Plastic Compounds v. NLRB

```python

I("wk", 1, "R", 2002, "Hoffman Plastic Compounds v. NLRB", "Paramount, California", "United States", "Paramount, California",
  "Held that a worker without immigration papers who is illegally fired for joining a union cannot be awarded the lost pay.",
  "The court said awarding back pay to someone who was never allowed to work would condone the breach of immigration law.",
  "The ruling leaves an employer who breaks labour law with nothing to pay if the worker lacks papers. That makes such workers cheaper to hire and to fire, which is the opposite of what the immigration law intends. The Inter-American Court of Human Rights held in 2003 that labour rights cannot depend on migration status.",
  "D", wp="Hoffman Plastic Compounds, Inc. v. NLRB", sc=True)

reach.txt:

@ Hoffman Plastic Compounds v. NLRB | 1
Courts abroad have not followed it, and the Inter-American Court rejected its reasoning for a whole continent. In the United States it bears on roughly eight million people who work without papers, in farming, meat packing, building and cleaning. The same bargain is found wherever migrants work without secure status: the less right a person has to be in a country, the less it costs to cheat them.

grip_entries.txt:

@ Hoffman Plastic Compounds v. NLRB
A worker without papers who is dismissed for joining a union gets no back pay, which makes breaking the law cheap. Other rights remain. Wages for hours already worked must be paid, courts have said so since, and injury insurance covers such workers in most states. An employer who threatens to call the immigration service during a dispute breaks the law in California and several other states. Some who report abuse can ask for a U or T visa, and the labour agency can support the request.

writeups_1.txt:

@ Hoffman Plastic
José Castro was fired from a plastics factory in California for supporting a union, which is illegal. He had no immigration papers. In 2002 Chief Justice William Rehnquist held that he could not be awarded the wages he had lost, because paying someone who was never allowed to work would condone a breach of immigration law.

An employer who breaks labour law therefore has nothing to pay if the worker lacks papers. Such workers become cheaper to hire and to fire, which is the opposite of what the Immigration Reform and Control Act of 1986 intends. The Inter-American Court of Human Rights held in 2003 that labour rights cannot depend on migration status.


## Holding company law of 1929 (Luxembourg)

```python

I("tx", 1, "S", 1929, "Holding company law of 1929 (Luxembourg)", "Luxembourg", "Luxembourg", "Hôtel de la Chambre",
  "Exempted companies that only held shares in other companies, or licensed patents and lent within a group, from Luxembourg's tax on profits and from tax on the dividends and interest they paid out.",
  "The government said it would attract capital to a small country with a shrinking steel industry.",
  "By the 2000s about 14,000 such companies were registered. In 2006 the European Commission ruled that the regime was unlawful state aid that drew profits away from other member states, and Luxembourg closed it at the end of 2010. Other arrangements replaced it: leaked documents published in 2014 showed tax rulings for more than 340 multinational groups.",
  "A", wp="LuxLeaks")

reach.txt:

@ Holding company law of 1929 (Luxembourg) | 3
This was among the first laws written to attract the holding companies of other countries, and the Dutch participation exemption, Liechtenstein's company law of 1926 and Cyprus's tax rules competed for the same business. Luxembourg has about 670,000 people and is home to investment funds worth more than 5 trillion euros. Income leaves the country where it was earned and passes through such a place, and by the time it arrives there is little left to tax.

grip_entries.txt:

@ Holding company law of 1929 (Luxembourg)
The law was ended in 2010 after the European Union had called it unlawful aid, and its successors are the company for holdings called SOPARFI and the family wealth company, SPF, which pays a quarter of one per cent of its capital at the most. Their accounts are at the register for nothing. The handle is the parent's country, which can refuse a deduction for interest paid to a firm with no staff. A proposal to do that for the whole Union, called Unshell, was dropped in 2025, and could be asked for again by any member state.

writeups_2.txt:

@ Holding company law of 1929
Luxembourg exempted companies that only held shares in other companies, or licensed patents and lent money within a group, from tax on their profits. Finance Minister Pierre Dupong argued for the law in the Chamber, with Joseph Bech as prime minister. The country was small and it wanted foreign capital.

By the 2000s about 14,000 such companies were registered there. In 2006 Neelie Kroes, the European Commissioner for Competition, ruled that the law was unlawful state aid that drew profits away from other countries, and Luxembourg closed it at the end of 2010. Other arrangements took its place. Leaked papers published in 2014 showed private tax rulings for more than 340 multinational groups.


## Homestead Act

grip_entries.txt:

@ Homestead Act
Free land of 160 acres for settlers was land from which others had been driven, about a tenth of the United States in the end. Hardly any went to freed people, though an act of 1866 had offered some in the South. The land office has the files of each claim online, with names, so that a family or a nation can trace a field. A few tribes have bought such land back or had it returned. What the law shows is that the state can give ordinary people property if it wants to, and who was left out is part of that story. Small towns in Kansas and Nebraska still give away plots on the same model.

round8_b.txt:

@ Homestead Act | pr | S | 1862 | Washington | United States | White House | D | 2 | wp=Homestead Acts
Abraham Lincoln signed this Act in May 1862. Any head of a family who had not fought against the Union could claim 160 acres in the West, and owned them after farming there for five years. Land should go to those who work it, its supporters said, and not to slave owners or speculators. About 270 million acres were given away by it, a tenth of the country.
The land was called public. Much of it had been taken from Native nations by treaties made under pressure and by war, some of it while the claims were being filed. They could not claim under the Act unless they gave up their tribe, and few freed slaves were ever able to. In the same summer the railways were given still more land than the settlers.
~ It gave millions of European families their start, and by some estimates a quarter of American adults descend from them. Canada's Dominion Lands Act of 1872, Australia's selection Acts of the 1860s and Argentina's home law of 1884 were of the same kind, each with the same silence about who was there before. Governments in the Amazon, in West Papua and in the West Bank have moved settlers onto other people's land on similar terms in living memory.
+ Abraham Lincoln | President; signed the Act on 20 May 1862 | White House | the White House, Washington, DC | President of the United States from 1861 until his murder in 1865. In the same months of 1862 he signed the Homestead Act, the grant of land to the Pacific railways and, in Minnesota, the order to hang 38 Dakota men.


## International Convention for the Regulation of Whaling, Article VIII

```python

I("en", 1, "T", 1946, "International Convention for the Regulation of Whaling, Article VIII", "Shimonoseki", "Japan", "Shimonoseki",
  "Lets a government give its own nationals a permit to kill whales for scientific research, outside any limit set by the International Whaling Commission, and to sell the meat.",
  "The drafters said scientists needed specimens to learn how many whales there were.",
  "After commercial whaling was halted in 1986, Japan issued itself such permits and its fleet killed more than 10,000 whales under them. In 2014 the International Court of Justice ruled that the Antarctic programme was not for purposes of scientific research. Japan left the commission in 2019 and resumed commercial whaling in its own waters.",
  "C", wp="Whaling in Japan")

reach.txt:

@ International Convention for the Regulation of Whaling, Article VIII | 1
The treaty covers about ninety states, but the exception was used on a large scale by Japan alone, and the money involved was small. It is here as a pattern in miniature. A ban is agreed, an exception is left for science, tradition or safety, and the trade goes on through the exception. The entries on gas flaring and farm runoff in this family work in the same way.

grip_entries.txt:

@ International Convention for the Regulation of Whaling, Article VIII
Each government could write its own permit to kill whales for science and sell the meat. The world court ruled in 2014 that Japan's programme in the Antarctic was not for science, because its numbers could not be explained. Japan left the convention in 2019 and hunts in its own waters. The wider lesson is the method: judges asked whether the design fits the stated purpose, and the same question can be put to any exception for research, such as trawling for samples or test mining. Iceland and Norway hunt under formal objections, and their licences are public.

writeups_2.txt:

@ International Convention for the Regulation of Whaling
A government may give its own nationals a permit to kill whales for scientific research, outside any international limit, and the meat may be sold. Scientists in 1946 needed specimens to learn how many whales there were.

Commercial whaling was halted in 1986. Japan then issued itself such permits, and its fleet killed more than 10,000 whales under them. In 2014 the International Court of Justice, with Peter Tomka presiding, ruled that the Antarctic programme was not for purposes of scientific research. Japan left the whaling commission in 2019 and resumed commercial whaling in its own waters.


## Job Creation Law (Indonesia)

```python

I("wk", 1, "S", 2020, "Job Creation Law (Indonesia)", "Jakarta", "Indonesia", "MPR/DPR/DPD building",
  "One statute that amended more than 70 laws, cutting severance pay, widening the use of contract work and easing environmental permits.",
  "The government said the changes would attract investment and create jobs.",
  "Indonesia's Constitutional Court ruled in November 2021 that the law had been made in breach of the constitution's requirements for public participation, and gave the government two years to repair it. The government reissued it as an emergency regulation in December 2022.",
  "A", wp="Indonesia omnibus law protests")

reach.txt:

@ Job Creation Law (Indonesia) | 1
No other country has copied this statute, though passing a mass of deregulation in one bill has been tried in others. It matters through what Indonesia sells. The country has the fourth largest population in the world and supplies more than half of its nickel and palm oil, so easier permits and weaker protection there feed the batteries, food and cosmetics of everyone else.

grip_entries.txt:

@ Job Creation Law (Indonesia)
The Constitutional Court said in 2021 that the law had been passed wrongly, and in October 2024 it ordered a separate labour act within two years and restored several points: a wage by sector, a limit of five years on short contracts, and no dismissal without a final ruling. Parliament's new act is therefore the thing to follow. Regional wage councils meet each autumn. For projects, the change that took public objection out of most environmental studies still holds, and only people directly affected can comment.

writeups_1.txt:

@ Job Creation Law
This one Indonesian statute of 2020 amended more than 70 others. It cut severance pay, widened the use of contract work and made environmental permits easier to get. Joko Widodo, the president who proposed and signed it, promised investment and jobs.

The Constitutional Court ruled a year later that it had been passed in breach of the constitution's requirements for public participation, and gave the government two years to repair it. The president reissued it as an emergency regulation instead, and parliament made that Law 6 of 2023.


## Kelo v. City of New London

```python

I("pr", 1, "R", 2005, "Kelo v. City of New London", "Fort Trumbull, New London, Connecticut", "United States", "Fort Trumbull",
  "Allowed a city to take people's homes and hand the land to a private developer, on the ground that the new development would bring jobs and tax.",
  "The court said promoting economic development is a traditional function of government, and that judges should defer to a city's own judgment of what will benefit it.",
  "The development was never built. Pfizer, whose research centre the plan was designed around, left New London in 2009, and the land where the homes stood lay empty for more than a decade. More than forty states changed their laws afterwards to restrict such takings.",
  "B", wp="Kelo v. City of New London", big=1, ch="state", sc=True)

reach.txt:

@ Kelo v. City of New London | 1
The ruling has force only in the United States, and it was so disliked that most states narrowed it. Taking homes for private development is a practice all over the world, and in most places it needs no court case at all. Kelo is the best known statement of the reasoning behind it, that a private profit becomes a public use when it is expected to raise the tax income of a city.

grip_entries.txt:

@ Kelo v. City of New London
After this loss more than forty states changed their laws, and some of the changes have teeth, such as Florida's and Michigan's, while others leave a hole for so-called blight. So the first thing to look up is the state's own definition of blight and who declares it, usually a city council at an open meeting. The homes in New London were cleared and the drug company left, and the land was empty for almost twenty years, a fact to put to any council that promises jobs.

writeups_1.txt:

@ Kelo v. City
New London, Connecticut, wanted to clear a neighbourhood so that a private developer could build offices, a hotel and housing beside a new research centre for the drug company Pfizer. Susette Kelo and her neighbours refused to sell. In 2005 Justice John Paul Stevens, writing for five of the nine judges, let the city take the homes. Promoting economic development is a traditional function of government, he reasoned, and judges should defer to a city's own judgment of what will benefit it.

The homes were taken and nothing was built. Pfizer left New London in 2009, and the land lay empty for more than a decade. More than forty states changed their laws afterwards to restrict such takings.


## Land Administration Law, the compensation cap (China)

```python

I("pr", 1, "S", 1998, "Land Administration Law, the compensation cap (China)", "Beijing", "China", "Great Hall of the People",
  "Allowed farmland owned by a village collective to be built on only after the state had taken it, and capped compensation at 30 times the land's average yearly farm output. Local governments then sold the building rights at market price.",
  "The National People's Congress said state control of conversion would protect farmland and keep urban growth orderly.",
  "The gap between the capped price paid to villagers and the market price paid by developers became a main source of income for local governments. Surveys by Chinese and foreign researchers estimated that tens of millions of farmers lost land this way. The 2019 revision of the law removed the cap and let collectives lease some land for building directly.",
  "A", wp="Land use in China", big=1)

reach.txt:

@ Land Administration Law, the compensation cap (China) | 2
The system worked inside one country, and what it paid for changed the world economy. Cheap land let local governments offer sites to factories at low cost, and a large share of the world's manufactured goods came to be made on them. Other Asian governments have studied the method. The debts that Chinese cities and builders took on against the price of land are now a worry for markets everywhere.

grip_entries.txt:

@ Land Administration Law, the compensation cap (China)
The ceiling of thirty times the yearly harvest was dropped in 2020, and villages are paid by a district price that is reviewed every three years. Before the land is taken a notice has to be posted for at least thirty days, and if more than half of the members object there must be a hearing. Those objections should be in writing with names. Going to court against the notice of compensation is possible within six months. The difference between what the village got and what the city earned can be worked out from published auctions.

writeups_2.txt:

@ Land Administration Law
Farmland in China belongs to the village collective, and for decades it could be built on only after the state had taken it. The law that Jiang Zemin signed in 1998 capped the compensation at 30 times what the land had earned in an average year of farming. Local governments then sold the building rights at the market price. State control was meant to protect farmland and keep the growth of cities orderly.

The gap between the two prices became a main source of income for local governments. Researchers in China and abroad have estimated that tens of millions of farmers lost land in this way. A revision in 2019 removed the cap and let villages lease some building land directly.


## Land Law 2001, economic land concessions (Cambodia)

```python

I("pr", 1, "S", 2001, "Land Law 2001, economic land concessions (Cambodia)", "Sre Ambel, Koh Kong", "Cambodia", "Srae Ambel District",
  "Lets the government lease state land to companies for plantations for up to 99 years.",
  "The government said large plantations would bring investment, jobs and rural development.",
  "In May 2012 the government itself stopped granting new concessions and ordered a review of the existing ones, after years of evictions. In Koh Kong, families lost their farmland in 2006 to sugar plantations that exported to Europe.",
  "A", wp="Land grabbing")

reach.txt:

@ Land Law 2001, economic land concessions (Cambodia) | 2
Cambodia was among the countries hit hardest in a worldwide rush for farmland, in which companies obtained tens of millions of hectares in Africa and Asia after food prices rose in 2007. The tool was the same nearly everywhere: a state claims the land and leases it over the heads of the people on it. Sugar grown on the seized land entered Europe free of duty under a scheme called Everything but Arms, which was meant to help the poorest countries.

grip_entries.txt:

@ Land Law 2001, economic land concessions (Cambodia)
A concession may not exceed 10,000 hectares for one person, and companies got round it with several firms side by side. It has to lie on state private land after a study, and much of what was given was farmed by people who had been there over five years before August 2001, which in the act is a right of possession. Those dates are the case. The land can be registered as communal title by an Indigenous community. Licences were reviewed in 2012 and some cancelled, and groups keep maps.

writeups_1.txt:

@ Land Law 2001
Cambodia's government may lease state land to companies for plantations for up to 99 years, and under Hun Sen it leased about two million hectares, promising investment, jobs and rural development. In Koh Kong province families lost their farmland in 2006 to sugar plantations that exported to Europe.

After years of evictions like that one, Hun Sen himself stopped new concessions in May 2012 and ordered a review of the existing ones.


## Land Law of 1850 (Brazil)

```python

I("pr", 1, "S", 1850, "Land Law of 1850 (Brazil)", "Rio de Janeiro", "Brazil", "Paço Imperial",
  "Ended the acquiring of public land by occupying and farming it. From then on, land could be had from the state only by purchase.",
  "The imperial government said it would put order into land titles and that the proceeds would pay for bringing free immigrant workers.",
  "It was passed two weeks after the law that ended the Atlantic slave trade to Brazil. Freed people and poor immigrants had no money to buy land, so they stayed as labourers on the estates. Large holders regularised what they already occupied. Brazil remains among the countries with the most unequal land ownership, and its 1988 constitution orders the redistribution of land that the 1850 law closed off.",
  "D", url="https://pt.wikipedia.org/wiki/Lei_de_Terras", ppl=[("Pedro II of Brazil", "Emperor of Brazil; sanctioned the law on 18 September 1850")])

reach.txt:

@ Land Law of 1850 (Brazil) | 2
The law belongs to a wider movement in which governments put a price on free land so that poor people would have to work for others. The British colonial writer Edward Gibbon Wakefield had recommended it openly for Australia and New Zealand. Brazil is now one of the largest food exporters in the world, and the great estates that supply the trade descend in part from this law.

grip_entries.txt:

@ Land Law of 1850 (Brazil)
Land could be had only by purchase from 1850, so freed people and migrants could not settle, and that was the intention. Brazil's map of owners still shows it. What undoes some of it is in the constitution of 1988: descendants of runaway slaves can claim title to their quilombos, land that fails its social function can be taken for reform, and someone who has lived on a small plot for five years without dispute becomes its owner. The census of 2022 counted 1.3 million quilombolas, and few have title. The agency INCRA keeps the list.

writeups_2.txt:

@ Land Law of 1850
Until 1850 anyone in Brazil could acquire public land by settling on it and farming it. This law, approved by the emperor Pedro II of Brazil, ended that. From then on land could be had from the state only by buying it. The government wanted order in land titles, and money from the sales to bring in European workers.

It came two weeks after the Eusébio de Queirós law, which closed the slave trade to Brazil. Freed people and poor immigrants had nothing to buy land with, so they stayed on the estates as labourers, while large holders had their existing claims confirmed. Land ownership in Brazil is still among the most unequal in the world. Its constitution of 1988 orders the redistribution that the law of 1850 had closed off.


## Land recovered for development (Vietnam, Land Law of 2024, article 79)

round8_e.txt:

@ Land recovered for development (Vietnam, Land Law of 2024, article 79) | pr | S | 2024 | Hanoi | Vietnam | 105.8375,21.0373 | D | 1 | https://luatminhkhue.vn/32-truong-hop-nha-nuoc-thu-hoi-dat-theo-dieu-79-luat-dat-dai-2024.aspx
Nobody owns land in Vietnam. It belongs to the whole people and is managed by the state, and a family holds a right to use it. Article 79 lists the purposes for which the state may take that right back. Beside roads and schools it names industrial zones, new urban areas and mining. The National Assembly under Vương Đình Huệ passed the law in January 2024, after a long debate, with the aim of making compensation fairer and projects faster.
Land disputes are the largest source of complaints to the Vietnamese state. A farmer's plot is paid for as a field and sold afterwards as part of a town, and the difference goes to the developer and the province. The new law drops the old fixed price table and promises prices close to the market and new housing before people are moved.
~ China works the same way, and much of the world's clothing, phones and furniture comes from industrial zones that were built on such land. The taking is legal and the price is the quarrel. In countries with private land the same is done through eminent domain, and Kelo v. City of New London is the American case on handing the land to a developer.
~ Under the law a family must be given notice 90 days before farmland is taken and 180 days for other land, and a plan for compensation has to be posted and discussed. An objection is made first to the office that took the decision and then to the administrative court. Projects outside the list in article 79 have to be agreed with the land user, so the first question is whether a project is really on the list. Foreign brands and lenders that follow the World Bank Group's standard on resettlement have duties that go beyond the local law.
+ Vương Đình Huệ | chairman of the National Assembly; signed the Land Law in January 2024 | 105.8375,21.0373 | National Assembly, Hanoi | Economist, finance minister and then chairman of Vietnam's National Assembly from 2021 until he resigned in April 2024 during the party's campaign against corruption.


## Law 14.701, the time-limit rule for Indigenous land (Brazil)

```python

I("pr", 1, "S", 2023, "Law 14.701, the time-limit rule for Indigenous land (Brazil)", "Ibirama-La Klãnõ territory, Santa Catarina", "Brazil", None,
  "Says Indigenous peoples can claim only the land they physically occupied on 5 October 1988, the day Brazil's constitution came into force.",
  "Supporters in Congress said a fixed date gives farmers and investors legal certainty and ends claims without limit.",
  "Brazil's Supreme Federal Court had ruled the same rule unconstitutional by nine votes to two in September 2023, in a case brought by the Xokleng people. Congress passed it as a statute a week later and overrode the president's veto in December. Many peoples were not on their land in 1988 because they had been driven off it.",
  "A", wp="Milestone thesis", ll=[-49.6278, -26.9578], ch="state")

reach.txt:

@ Law 14.701, the time-limit rule for Indigenous land (Brazil) | 2
The rule is Brazilian, and what hangs on it is not. Indigenous lands hold some of the best protected parts of the Amazon, which affects rainfall across South America and the climate everywhere. The law was sought by the farm lobby of the world's largest exporter of soy and beef. Mining and farming companies gain wherever a claim is ruled out for being late.

grip_entries.txt:

@ Law 14.701, the time-limit rule for Indigenous land (Brazil)
The date is void and a delay remains. When the court struck it down in December 2025 it kept new steps in the process and payments to farmers for bare land, which the state may be too poor to make. Appeals on those points were before the judges in August 2026. Peoples who are waiting can ask the federal prosecutors, the MPF, to sue over a marking that has stalled, and buyers of soy and beef can be shown the map of pending lands kept by the institute ISA.

writeups_1.txt:

@ Law 14.701
Under this Brazilian law, Indigenous peoples can claim only the land they physically occupied on 5 October 1988, the day the constitution came into force. Its supporters in Congress wanted a fixed date that would give farmers and investors certainty and put an end to claims.

Many peoples were not on their land in 1988 because they had been driven off it. The Supreme Federal Court had ruled the date unconstitutional by nine votes to two in September 2023, in a case brought by the Xokleng people of Santa Catarina. Congress passed it as a statute a week later. President Luiz Inácio Lula da Silva vetoed it, and Congress overrode the veto in December. In December 2025 the court struck the date down again.


## Law 2029 on drinking water (Bolivia)

```python

I("st", 1, "S", 1999, "Law 2029 on drinking water (Bolivia)", "Cochabamba", "Bolivia", "Cochabamba",
  "Allowed a city's water system, and the wells and local systems people had built for themselves, to be handed to a single private company.",
  "The government, under a condition of World Bank lending, said private investment would extend the water network without public debt.",
  "Within weeks of taking over in Cochabamba, the company, led by the American firm Bechtel, raised bills by an average of more than a third. After mass protests in which a 17-year-old was shot dead, the government cancelled the contract in April 2000 and amended the law.",
  "A", wp="Cochabamba Water War")

reach.txt:

@ Law 2029 on drinking water (Bolivia) | 2
The law was one of many written to the same advice, since in those years the World Bank made private water a condition of loans across Africa, Asia and Latin America. Cochabamba became the symbol of resistance to it. Researchers have since counted several hundred towns in dozens of countries, Paris and Berlin among them, that took their water back from private companies.

grip_entries.txt:

@ Law 2029 on drinking water (Bolivia)
The law gave a company the rights to wells that people had dug themselves, and prices in Cochabamba rose by a third and more. It was changed in April 2000 after a week of blockades. The company, a branch of Bechtel, asked for 50 million dollars before arbitrators and settled for two coins in 2006, after protests at its offices. Local water committees still run much of the supply. When a city considers a concession, the points to check are who owns the existing wells, how the price is indexed and where disputes go.

writeups_1.txt:

@ Law 2029
Under a condition of World Bank lending, Bolivia passed Law 2029 in 1999 that let a whole city's water be handed to one private company, along with the wells and small systems people had built for themselves. President Hugo Banzer signed it. Private investment was to extend the network without adding to public debt.

In Cochabamba the company, led by the American firm Bechtel, raised bills by an average of more than a third within weeks. The city rose against it, and a 17-year-old was shot dead. In April 2000 Banzer's government cancelled the contract and amended the law.


## Lochner v. New York

```python

I("wk", 1, "R", 1905, "Lochner v. New York", "Utica, New York", "United States", "Utica, New York",
  "Struck down a New York law limiting bakery workers to 60 hours a week, as an interference with the freedom of employer and worker to contract.",
  "The court said bakers are able to look after themselves, and the state had no reasonable ground to limit the hours they chose to agree to.",
  "The Supreme Court abandoned the doctrine in 1937, saying the constitution does not speak of freedom of contract. For the 32 years between, courts struck down minimum wage and working hours laws across the country.",
  "A", wp="Lochner v. New York", sc=True)

reach.txt:

@ Lochner v. New York | 2
The ruling is dead in law and very much alive as a pattern. The idea that a limit on hours or pay violates a business's freedom returned in Europe in the Viking and Laval cases, and investors make a similar argument before arbitrators, as the French company Veolia did after Egypt raised its minimum wage. Lawyers everywhere use the name of this baker as shorthand for judges who put contracts above people.

grip_entries.txt:

@ Lochner v. New York
The judgment was dropped in 1937, and its idea, that a judge may strike down a labour law because it meddles with a free bargain, comes back in new clothes. Look for it in rulings that call a rule on prices or wages a taking, and in treaties that protect an investor's expectations. Its best answer is the dissent by Justice Holmes, one page long, which says that a constitution is not meant to contain one theory of economics. It has been quoted in courts from India to South Africa.

writeups_1.txt:

@ Lochner v. New York
A New York law limited bakery workers to 60 hours a week. A baker in Utica named Joseph Lochner was fined for breaking it, and in 1905 Justice Rufus W. Peckham struck the law down. Bakers were able to look after themselves, he wrote, and the state had no reasonable ground to interfere with the hours that they and their employer had agreed.

For the next 32 years courts used the ruling to strike down minimum wage and working hours laws across the country. The Supreme Court abandoned the idea in West Coast Hotel v. Parrish in 1937, observing that the constitution does not speak of freedom of contract.


## London Agreement on German External Debts

```python

I("xb", 0, "T", 1953, "London Agreement on German External Debts", "London", "United Kingdom", "Lancaster House",
  "Creditor countries cancelled about half of West Germany's pre-war and post-war debts and tied repayment of the rest to its trade surplus, so that it paid only when it earned.",
  "The creditors said a Germany crushed by debt, as after 1919, would not recover or remain stable.",
  wp="London Agreement on German External Debts", g="P")

reach.txt:

@ London Agreement on German External Debts | 2
Campaigners for debt relief use it as proof that the rules can be different. Creditors accepted that a debtor must be able to live and grow before it pays, and it worked. Nothing like it has been offered since to Zambia, Argentina or Greece. What was different in 1953 was the politics, because the United States wanted a strong Germany beside the Soviet bloc.

grip_entries.txt:

@ London Agreement on German External Debts
Germany had half of its debts forgiven in 1953 and paid the rest only out of what it earned by exporting, never more than about 3 per cent of that. Zambia and Ghana today are asked for far more. Each part of it can be demanded: all lenders at one table, private ones too, a payment tied to exports, and interest lowered. Greece was one of the countries that forgave. Campaigns use the 27th of February, the day it was signed. Greece and Poland have asked for war damages that the agreement put off and Germany considers closed.

writeups_2.txt:

@ London Agreement
In 1953 the creditors of West Germany, Greece among them, cancelled about half of its debts. It had to repay the rest only when it earned a trade surplus. A Germany crushed by debt, as it had been after 1919, would not recover. The recovery that followed is often called a miracle.


## Lujan v. Defenders of Wildlife

```python

I("ha", 0, "R", 1992, "Lujan v. Defenders of Wildlife", "Washington, DC", "United States", SCB,
  "Held that a person can sue to enforce an environmental law only if they can show a concrete injury to themselves.",
  "The court said the constitution confines judges to real disputes between parties, and leaves the general enforcement of the law to the president.",
  wp="Lujan v. Defenders of Wildlife")

reach.txt:

@ Lujan v. Defenders of Wildlife | 1
The test is one for American federal courts, and it is stricter than in many other countries. India lets almost anyone sue for the public, and the Aarhus Convention gives environmental groups a right to go to court in Europe. It matters abroad because American agencies pay for dams, pipelines and mines overseas, and the people who object to them there have even less standing.

grip_entries.txt:

@ Lujan v. Defenders of Wildlife
Three things are asked of anyone who sues: a harm of their own, caused by the act, and likely to be cured by a judgment. Caring about a species is not enough, and a planned visit with a date to the place where it lives is. So groups look for a member who fishes, walks or breathes there and write it down. State courts have their own, often easier rules, and in Europe and much of Latin America groups can sue in the public interest. Some American statutes give a right to sue after sixty days' notice.

writeups_1.txt:

@ Lujan v. Defenders
To sue over a breach of environmental law in the United States, a person has to show a concrete injury of their own. The Supreme Court held so in 1992, on the ground that the constitution confines judges to real disputes and leaves general enforcement to the president. Someone who cares about a species on the other side of the world has no case. Supporters see a limit on judges. Critics see laws that nobody can enforce when the government chooses not to.


## Marquette National Bank v. First of Omaha

```python

I("ma", 0, "R", 1978, "Marquette National Bank v. First of Omaha", "Minneapolis, Minnesota", "United States", "Minneapolis",
  "Held that a national bank may charge customers anywhere the interest rate allowed by its home state. Card issuers then moved to states with no limit.",
  "The court said the National Bank Act of 1864 lets a bank charge the rate of the state where it is located, and that Congress could change the rule if it wished.",
  wp="Marquette National Bank of Minneapolis v. First of Omaha Service Corp.")

reach.txt:

@ Marquette National Bank v. First of Omaha | 1
The ruling is about American banks. It is an early and very clear case of something that appears all over this map: a company chooses the place with the weakest rule and takes that rule with it to customers everywhere else. Tax havens, ship registries and Delaware work in the same way. South Dakota went on from credit cards to the dynasty trusts that are also on this map.

grip_entries.txt:

@ Marquette National Bank v. First of Omaha
A bank may charge the interest allowed in its home state to customers in all the others, so South Dakota and Delaware set the price of a credit card in Texas. Twenty per cent and more is normal as a result. A state can opt out for its own banks under a law of 1980, and Iowa did. For soldiers there is a cap of 36 per cent, a federal act of 2006, and a bill would give it to everybody. Borrowers should check for the partner bank behind an online lender, since courts have questioned that arrangement.

writeups_1.txt:

@ Marquette National Bank
In 1978 the Supreme Court held that a national bank may charge customers anywhere the interest rate its home state allows. That is what the National Bank Act of 1864 said, and Congress could change it if it wished. Credit card companies then moved to states that set no limit, which is why so many American cards are issued from South Dakota and Delaware. Economists disagree about whether the result was more expensive credit or more people able to get it.


## Master and Servant Act 1823

grip_entries.txt:

@ Master and Servant Act 1823
A worker who left was sent to prison, while a master who did not pay could only be sued. About ten thousand a year were convicted in the 1860s in Britain, and the law went to a hundred colonies. Parts are still found: leaving is a breach of public duty for a migrant in some Gulf states, and employers report a worker as absconding. So a right to resign must be written out, with notice and without a debt. Bonds that a nurse or a pilot has to pay back for training are the modern form, and several American states and a court in Britain have limited them. The ILO counts such threats as a sign of forced labour.

round8_c.txt:

@ Master and Servant Act 1823 | wk | S | 1823 | London | United Kingdom | Palace of Westminster | AD | 3 | wp=Master and Servant Act
A worker who left a job before the contract ended could be sent to prison with hard labour under this Act. An employer who broke the same contract could only be sued for the wages. Contracts must be kept, the reasoning went, and a labourer has no money to pay damages with.
In Britain about 10,000 people a year were prosecuted between 1858 and 1875. Employers used it most when workers were in demand and could have earned more elsewhere. The magistrates were often employers themselves. Alexander Macdonald, a miner from Lanarkshire who had gone down the pit at eight, helped to lead a long campaign against it from Glasgow. Parliament took prison out of it in 1875, after working men had been given the vote.
~ Versions of it ran in Australia, Canada, India, the Caribbean and above all in Africa, where settlers and mines relied on it. Kenya kept it until the 1950s and South Africa until 1974. It was the ordinary law behind indentured labour and behind the contracts of miners. Gulf states where leaving an employer is reported to the police as absconding have kept its central idea.
+ Alexander Macdonald | Miners' leader; helped to lead the campaign that ended prison for breaking a contract | -4.2518,55.8642 | Glasgow, where the campaign began | Miner who paid for his own studies at Glasgow University by working underground in the summers. He led the miners' national union and in 1874 became one of the first two working men in Parliament. He is here for acting against the Act.


## Medicare Part D, the ban on negotiating drug prices

```python

I("ma", 1, "S", 2003, "Medicare Part D, the ban on negotiating drug prices", "Washington", "United States", "United States Capitol",
  "Created the drug benefit of the United States public health insurer for older people, and forbade the government to negotiate the prices it pays.",
  "Congress said that private insurance plans competing with each other would bargain prices down better than the government could.",
  "Medicare went on paying far more than the veterans' health service, which does negotiate, and more than other rich countries. The chairman of the committee that wrote the bill left Congress within months to run the drug industry's lobby. In 2022 Congress repealed the ban for a list of high-cost drugs, and the first negotiated prices took effect in 2026.",
  "A", wp="Medicare Part D", ppl=[("Billy Tauzin", "Representative for Louisiana, chairman of the Energy and Commerce Committee; steered the bill and became head of the drug industry's lobby, PhRMA, in 2005"), ("George W. Bush", "President; signed the Act on 8 December 2003")])

reach.txt:

@ Medicare Part D, the ban on negotiating drug prices | 2
The United States pays for a very large part of the world drug industry's profit, often estimated at half or more, so this clause helped to set the industry's income worldwide. It also affected prices abroad, since companies use the American price as their starting point elsewhere. Few laws show more plainly what it is worth to an industry to have one sentence put into a bill.

grip_entries.txt:

@ Medicare Part D, the ban on negotiating drug prices
For twenty years the largest buyer of medicines in the world could not ask for a discount. Since 2022 it may for a growing list, and the first ten prices, lower by between 38 and 79 per cent on the list, came into force in January 2026, with fifteen more a year later. A patient on the programme pays at most about 2,100 dollars a year. Companies have sued in several courts and lost so far. The public may comment on each drug before the price is set, and patients' accounts of what a medicine does for them count.

writeups_2.txt:

@ Medicare Part D
When Congress gave older Americans a drug benefit in 2003 it forbade the government to negotiate the prices. Private insurance plans competing with each other would bargain better, it was argued. Billy Tauzin, who chaired the committee that wrote the bill, left Congress and became head of the drug industry's lobby. George W. Bush signed it.

Medicare went on paying far more than the veterans' health service, which does negotiate, and more than other rich countries. Congress ended the ban for a list of expensive drugs in the Inflation Reduction Act of 2022, and the first negotiated prices took effect in 2026.


## Mining before any other use of the land (Mexico, Mining Law of 1992)

round8_e.txt:

@ Mining before any other use of the land (Mexico, Mining Law of 1992) | pr | S | 1992 | Ixtacamaxtitlán, Puebla | Mexico | -97.8160,19.6240 | D | 1 | https://politica.expansion.mx/sociedad/2022/03/05/voces-comunidades-indigenas-resisten-contra-mineras
For thirty years Mexican law ranked the uses of land, and mining came first. Article 6 of the Mining Law, passed in 1992 under President Carlos Salinas de Gortari on the way to the free trade agreement with the United States and Canada, called it preferential over any other use, farming and homes included. A concession ran for fifty years, could be renewed, and was given without telling the people who lived on top. Foreign capital was to revive a run-down industry, and it did.
The Nahua community of Tecoltemi in Puebla found that its land lay inside two concessions of a Canadian company, Almaden. In February 2022 the Supreme Court cancelled both, covering more than 14,000 hectares, because the community had not been consulted. A reform of May 2023 took out the preference, shortened new concessions, and required consultation and consent before one is given. The concessions already given remain.
~ More than half of Mexico's exploration companies come from Canada, and the gold and silver go to world markets. The law of 1992 belongs with the mining codes that the World Bank encouraged in those years in Ghana, Peru and the Philippines. Almaden has brought an arbitration claim against Mexico over its cancelled concessions, so the public may pay for the ruling.
~ Tecoltemi won by a suit called amparo, which a community can file as soon as it learns of a concession, and for Indigenous land there is no deadline. The public map of concessions, CartoMinera, shows whose they are. The Supreme Court upheld the 2023 reform in 2025 against a series of suits by mining companies. An ejido, the village that holds land in common, can also vote in its assembly to declare itself free of mining and has to agree before a company may occupy the surface.
+ Carlos Salinas de Gortari | President of Mexico; signed the Mining Law of 1992


## Mining development agreements (Zambia)

```python

I("tx", 1, "D", 1997, "Mining development agreements (Zambia)", "Kitwe", "Zambia", "Kitwe",
  "Contracts signed when Zambia sold its state copper mines from 1997 to 2000. They set the royalty at 0.6 per cent of sales in place of the 3 per cent in the law, let losses be carried forward for up to twenty years, and froze these terms for fifteen to twenty years.",
  "The government and its advisers at the World Bank said the mines were losing money and that no one would buy them on ordinary terms.",
  "The copper price rose fourfold from 2003. In the 2006 financial year the mines paid royalties of about 25 million dollars on sales of about 3 billion. Parliament cancelled the agreements by statute in 2008.",
  "A", wp="Mining in Zambia", ppl=[("Frederick Chiluba", "President of Zambia; his government sold the mines and signed the agreements"), ("Levy Mwanawasa", "President of Zambia; his government cancelled them in 2008")])

reach.txt:

@ Mining development agreements (Zambia) | 2
Contracts of this type, made possible by mining laws written for the purpose, were signed across Africa in the 1980s and 1990s, in Tanzania, Ghana, Guinea and the Congo among others, usually with the World Bank's advice. Frozen terms mean that a newly elected government cannot change the tax a mine pays. Zambia is among the ten largest copper producers in the world, and it defaulted on its foreign debt in 2020 with the copper still leaving the country.

grip_entries.txt:

@ Mining development agreements (Zambia)
The state gave up most of the tax on copper for up to twenty years and signed to keep it secret. Journalists and the group Christian Aid got the contracts in 2007, and a law cancelled them in 2008, without one successful claim by a company. So the fear of being sued was larger than the risk. When a mining company asks for stability, offer a short list, tax only, and a fixed end, and demand publication. Zambia's revenue now comes more from a royalty that rises with the price, a figure the public can check each month against the London exchange.

writeups_2.txt:

@ Mining development agreements
Frederick Chiluba's government sold Zambia's state copper mines between 1997 and 2000 and signed contracts with the buyers. The Mines and Minerals Act of 1995 allowed such contracts to depart from the general law. The royalty was set at 0.6 per cent of sales, although the law said 3, and the terms were frozen for up to twenty years. The mines were losing money, and the World Bank's advisers warned that nobody would buy them on ordinary terms.

From 2003 the price of copper rose fourfold. In one year the mines sold about 3 billion dollars of metal and paid about 25 million in royalties. In 2008 the government of Levy Mwanawasa had Parliament cancel the agreements.


## NAFTA, Chapter 11

```python

I("xb", 1, "T", 1994, "NAFTA, Chapter 11", "San Antonio, Texas", "United States", "San Antonio",
  "Let investors from the United States, Canada and Mexico sue each other's governments before arbitrators over measures that reduced the value of an investment.",
  "The governments said investors needed protection in Mexico, whose courts they did not trust.",
  "The chapter was used most against Canada. In 1998 Canada withdrew a ban on a petrol additive it considered a health risk and paid the American maker 13 million dollars to end a claim. The three governments replaced the treaty in 2020 and removed investor arbitration between the United States and Canada.",
  "A", wp="North American Free Trade Agreement", ch="isds")

reach.txt:

@ NAFTA, Chapter 11 | 3
This was the chapter that showed companies everywhere what investment treaties could be used for. Its wording was carried into American treaties with Central America, Chile, Colombia and Peru, and it provoked the first large public opposition to such claims. Mexico, Canada and the United States all ended up paying lawyers to defend laws on waste, fuel and mining. The chapter is gone, and hundreds of treaties like it remain, among them the investment chapter of the Trans-Pacific Partnership.

grip_entries.txt:

@ NAFTA, Chapter 11
The chapter ended for new investments in 2020 and for old ones in 2023. Between the United States and Canada no investor can now sue under the agreement that replaced it, and with Mexico only for a few kinds of contract. That shows that it can be taken out without harm to trade. The last large case, over the Keystone pipeline and 15 billion dollars, was dismissed in 2024 because it came too late. The review of the agreement which began in July 2026 is where it could come back.

writeups_1.txt:

@ NAFTA, Chapter 11
George H. W. Bush, Brian Mulroney and Carlos Salinas de Gortari signed the North American trade agreement in December 1992, and Bill Clinton signed the law that put it into effect. Its eleventh chapter let investors from each country sue the others' governments before private arbitrators over measures that reduced the value of an investment. American and Canadian companies did not trust Mexico's courts.

It was used most against Canada. In 1998 Canada withdrew a ban on a petrol additive it considered a health risk, and paid the American maker 13 million dollars to end a claim. The three governments replaced the agreement in 2020 and took investor claims between the United States and Canada out of it.


## Native Lands Act 1865 (New Zealand)

```python

I("pr", 1, "S", 1865, "Native Lands Act 1865 (New Zealand)", "Wellington", "New Zealand", "Parliament House, Wellington",
  "Set up the Native Land Court to convert Māori land held by a tribe in common into titles held by named individuals, which could then be sold.",
  "Parliament said individual title would give Māori the same rights as settlers and bring their land into productive use.",
  "At first the court put no more than ten names on a title, and those ten could sell land that belonged to hundreds. Māori paid survey and court costs, often in land. By 1900 Māori held roughly a tenth of the country. Since the 1990s the Crown has signed settlements with tribes that say the court's system broke the Treaty of Waitangi, and has apologised for it in Acts of Parliament.",
  "A", wp="Native Lands Act 1865", ppl=[("Francis Dart Fenton", "First Chief Judge of the Native Land Court and a drafter of the Act")])

reach.txt:

@ Native Lands Act 1865 (New Zealand) | 2
The method was to turn what a community owns into separate shares and then buy the shares one at a time. The United States did it to Native nations from 1887 under the Dawes Act, and land programmes in Africa and the Pacific still recommend individual title as the way to development. New Zealand is also one of the few countries to have admitted the harm in law and paid something back, which other claims now point to.

grip_entries.txt:

@ Native Lands Act 1865 (New Zealand)
Land that belonged to a whole hapū was given to ten names or fewer, who could sell it. Two thirds of the North Island was gone by 1900. The Waitangi Tribunal has written the story of most districts, with sums and names, and these reports are free and accepted as evidence. Settlements have returned some land and about two per cent of the value. Māori land that remains can be sold only under the act of 1993, which protects it, and owners of tiny shares can find them on the website Māori Land Online.

writeups_2.txt:

@ Native Lands Act 1865
Māori tribes held their land in common. In 1865 New Zealand set up a court to turn it into titles held by named individuals, who could then sell. Parliament presented this as giving Māori the same rights as settlers. The first chief judge, Francis Dart Fenton, had helped to draft the Act.

At first the court put no more than ten names on a title, and those ten could sell land that belonged to hundreds. Owners had to pay for surveys and hearings, often in land. By 1900 Māori held roughly a tenth of the country. Since the 1990s the Crown has signed settlements with one tribe after another accepting that the court's system broke the Treaty of Waitangi, and has apologised for it in Acts of Parliament.


## Natives Land Act 1913 (South Africa)

```python

I("pr", 1, "S", 1913, "Natives Land Act 1913 (South Africa)", "Cape Town", "South Africa", "Houses of Parliament, Cape Town",
  "Barred black South Africans, about two thirds of the population, from buying or renting land outside reserves that made up about 7 per cent of the country, later raised to 13 per cent.",
  "The government said that separating land ownership by race would reduce conflict between the races.",
  "Families who had farmed as tenants or sharecroppers were turned off the land and became a labour supply for the mines and white-owned farms. Parliament repealed the Act in 1991, and the 1994 Restitution of Land Rights Act takes 19 June 1913, the day it came into force, as the date from which dispossession can be claimed back.",
  "A", wp="Natives Land Act, 1913", big=1, ppl=[("Jacobus Wilhelmus Sauer", "Minister of Native Affairs; introduced the bill"), ("Louis Botha", "Prime Minister of the Union of South Africa when the Act was passed")])

reach.txt:

@ Natives Land Act 1913 (South Africa) | 3
It was the foundation on which apartheid was built, and Southern Rhodesia passed its Land Apportionment Act on the same pattern in 1930. The Group Areas Act of 1950 did the same to South Africa's towns. The purpose was openly economic as well as racial. Gold mines needed cheap workers, and people with land of their own would not go. The mines made South Africa the largest producer of gold in the world, and land there is still owned mostly by the white minority.

grip_entries.txt:

@ Natives Land Act 1913 (South Africa)
The line drawn in 1913 is still the line in the law of restitution, which pays only for losses after that year. Claims had to be lodged by 1998, and a second window was closed by the courts in 2016, so many wait. Labour tenants can claim the land they work under an act of 1996, and a special master was appointed in 2019 because the department had failed them. The expropriation act, in force since 2025, allows taking without payment in narrow cases. Title in former homelands is still held in trust, and a court let residents challenge that.

writeups_2.txt:

@ Natives Land Act 1913
Black South Africans, about two thirds of the population, were forbidden to buy or rent land outside reserves that made up about 7 per cent of the country, later raised to 13 per cent. Jacobus Wilhelmus Sauer brought the bill to Parliament for Louis Botha's government, which argued that dividing the land by race would reduce conflict between the races.

Families who had farmed as tenants for generations were put on the road with their cattle, and became a supply of labour for the mines and the white-owned farms. Parliament repealed the Act in 1991. The Restitution of Land Rights Act of 1994, which lets people claim land back, counts from 19 June 1913, the day it came into force.


## Nauru Island Agreement (the phosphate board)

grip_entries.txt:

@ Nauru Island Agreement (the phosphate board)
Britain, Australia and New Zealand dug out an island to spread it on their fields at cost price. Nauru's case before the world court led to a settlement of over 100 million Australian dollars in 1993. So a state can answer for damage done while it governed for others. It is the best precedent for former trust territories, in the Pacific above all. The fund made from the phosphate was badly used, and its history is a list of what to avoid: no outside check, loans against it and hotels. The neighbours on Banaba lost their case in London in 1977 and were given a sum as a favour, which they still dispute.

round8_b.txt:

@ Nauru Island Agreement (the phosphate board) | pr | T | 1919 | London | United Kingdom | -0.1276,51.5034 | AD | 2 | wp=Nauru Island Agreement
Nauru is a Pacific island of 21 square kilometres that was covered in phosphate. After the First World War Britain, Australia and New Zealand agreed to own it jointly and to sell the phosphate to their own farmers at cost price. David Lloyd George, Billy Hughes and William Massey made the agreement in 1919. The League of Nations then gave them the island as a sacred trust for the well-being of its people.
The islanders received a halfpenny or so a ton at first. By independence in 1968 a third of the island had been dug away, leaving a desert of coral pillars. Nauru sued Australia at the International Court of Justice, which settled in 1993 and agreed to pay 107 million Australian dollars.
~ Banaba in Kiribati was mined out by the same board, and its people were moved to Fiji. Cheap phosphate made the pastures of Australia and New Zealand productive, and so the gain is still in their soil. It was the first time that a former trust territory had called its guardian to account in the world court. Nauru, short of other income, later sold passports, housed asylum seekers for Australia and sponsored a licence to mine the deep sea.
+ David Lloyd George | Prime Minister of the United Kingdom; made the agreement | 10 Downing Street | 10 Downing Street, London | Prime Minister of the United Kingdom from 1916 to 1922, and earlier the founder of its first national insurance and old age pensions. At the peace talks he dealt with the former German colonies, of which Nauru was one.
+ Billy Hughes | Prime Minister of Australia; made the agreement | 144.9631,-37.8110 | Parliament House, Melbourne, then the seat of government | Prime Minister of Australia from 1915 to 1923. He wanted Nauru outright for its phosphate and fought at the peace talks for control of the Pacific islands.
+ William Massey | Prime Minister of New Zealand; made the agreement | Parliament House, Wellington | Parliament House, Wellington | Farmer and Prime Minister of New Zealand from 1912 to 1925. He told the peace conference that his country's farms could not do without Nauru's phosphate.


## Obstructing a licensed mine (Indonesia, Mining Law, article 162)

round8_e.txt:

@ Obstructing a licensed mine (Indonesia, Mining Law, article 162) | po | S | 2020 | Jakarta | Indonesia | 106.8003,-6.2100 | C | 1 | https://www.hukumonline.com/berita/a/ahli--uu-minerba-kriminalisasi-pembela-ham-lt61e93e88733c2/
Anyone in Indonesia who hinders or disturbs mining by a licensed company can be jailed for a year or fined 100 million rupiah, about 6,000 dollars. The article was in the mining law of 2009 and was kept in the revision that President Joko Widodo signed in June 2020, while the country was under pandemic restrictions. It was meant to let lawful work go ahead without extortion.
It does not say what hindering is. Villagers who stood in front of an excavator or refused to leave a road have been questioned and charged under it, some of them on land they had never sold. Legal scholars told the Constitutional Court that it turns people who defend their surroundings into criminals.
~ Indonesia is the largest exporter of coal for power stations and mines more than half of the world's nickel, the metal in many car batteries. Laws against blocking mines and pipelines have spread in the same years in the United States, Canada, Australia and the Philippines. In Indonesia the company's licence decides the matter, and whether the licence was properly given is left for later.
~ There is a shield in another law. Article 66 of the Environment Law, number 32 of 2009, says that nobody may be prosecuted or sued for defending the right to a good environment, and the environment ministry put it into practice in a regulation of 2024. It has to be raised early, at the police stage, with evidence that the protest was about the environment. The legal aid foundation YLBHI and the mining network JATAM take such cases. The state administrative court can be asked to cancel the licence, within 90 days of learning of it.
+ Joko Widodo | President of Indonesia; signed the revised mining law in June 2020


## Obstruction of business (South Korea, article 314 of the Criminal Act)

round8_e.txt:

@ Obstruction of business (South Korea, article 314 of the Criminal Act) | wk | S | 1953 | Jeonju | Korea, Rep. | 127.0900,35.9500 | A | 1 | https://www.lawtimes.co.kr/news/articleView.html?idxno=231224
Workers at a Hyundai subcontractor in Jeonju refused to work their day off. They used no violence and blocked no gate, and they were convicted of a crime. Article 314 punishes anyone who obstructs another's business by force, with up to five years in prison, and the courts have counted a group of people staying at home as force. The code was issued under President Syngman Rhee in 1953 to protect business from threats and thugs.
South Korea's constitution guarantees the right to act collectively, and in 2021 the country ratified the ILO convention on freedom to organise. The Supreme Court narrowed the crime in 2011 to strikes that come by surprise and cause great loss. In May 2022 five of the nine constitutional judges found its use against a peaceful refusal to work unconstitutional. Six were needed, and so it stands.
~ The idea that a strike is an offence against the employer is the one behind Britain's Combination Acts, and Japan's code has a similar article from which the Korean one descends. Employers in Korea used it together with civil claims for the losses of a strike, which could reach sums no worker would ever earn.
~ A change that took effect on 10 March 2026, known as the yellow envelope law after the envelopes of donations sent to sued strikers, limits those civil claims and makes a large firm bargain with its subcontractors' workers where it actually decides their conditions. It does not touch article 314. Unions therefore give notice of a strike and keep a record of it, because under the ruling of 2011 a strike that the employer could foresee is not a crime. Complaints to the ILO's Committee on Freedom of Association have named this article for years and can be added to.
+ Syngman Rhee | President of the Republic of Korea; the Criminal Act was issued in his name in September 1953 | 126.9748,37.5866 | The presidential residence, Seoul | First president of South Korea, from 1948 until protests drove him from office in 1960. Most of the country's basic codes date from his time.


## Oil Pollution Act, liability limit

```python

I("ha", 1, "S", 1990, "Oil Pollution Act, liability limit", "Macondo well, Gulf of Mexico", "United States", None,
  "Limits what the owner of an offshore oil well owes for damage beyond the cost of cleaning up, unless gross negligence is proved. The limit was 75 million dollars.",
  "Congress said a fixed limit lets operators buy insurance and plan.",
  "The blowout at this well in 2010 killed eleven workers and released oil for 87 days. BP has put its own total cost above 60 billion dollars, hundreds of times the limit. It waived the limit under public pressure. The statute did not require it to.",
  "B", wp="Oil Pollution Act of 1990", ll=[-88.3658, 28.7381], ch="pollute",
  ppl=[("George H. W. Bush", "President; signed the Act on 18 August 1990")])

reach.txt:

@ Oil Pollution Act, liability limit | 2
Most countries that license drilling at sea have no clear limit at all or a low one, and there is no world treaty on damage from offshore wells. Oil carried by tankers is covered by the Civil Liability Convention of 1969, also on this map, which caps what an owner owes. The American figure was widely noticed after 2010, when it became plain that the legal price of a disaster was less than a day's sales for the company that caused it.

grip_entries.txt:

@ Oil Pollution Act, liability limit
The ceiling for an offshore well is 137.7 million dollars for damage, adjusted every few years, and there is none for the clean-up, or where the spill came from gross negligence or broken safety rules. BP paid over sixty billion for that reason. So the inspection reports of a rig are the key papers, and they can be requested. Fishers and hotels should file with the company first, within three years, and can go to the federal fund if it refuses after 90 days. Bills to lift the ceiling have failed since 2010.

writeups_1.txt:

@ Oil Pollution Act
After the Exxon Valdez spill Congress passed a new law on oil pollution, and George H. W. Bush signed it in 1990. It says that the owner of an offshore well owes no more than 75 million dollars for damage beyond the cost of the clean-up, unless gross negligence is proved. A fixed limit would let operators buy insurance and plan.

In 2010 BP's Macondo well blew out in the Gulf of Mexico, killed eleven workers and released oil for 87 days. BP has put its own total cost above 60 billion dollars, hundreds of times the limit. It paid because it waived the limit under public pressure. The statute did not require it to.


## Oil and gas waste exemption (the Bentsen amendment)

```python

I("en", 1, "S", 1980, "Oil and gas waste exemption (the Bentsen amendment)", "Washington, DC", "United States", CAP,
  "Keeps drilling fluids, produced water and other waste from oil and gas wells outside the federal rules for hazardous waste, whatever they contain.",
  "Congress asked the Environmental Protection Agency to study the wastes first. In 1988 the agency decided against regulating them, saying the rules would be costly for the industry and state programmes were adequate.",
  "The agency's own study had found that the wastes can contain benzene, arsenic, lead and radioactive material. The stated ground for the exemption was the cost to the industry, and the waste is no less hazardous for it.",
  "D", wp="Resource Conservation and Recovery Act", ch="pollute",
  ppl=[("Lloyd Bentsen", "Senator for Texas; sponsor of the 1980 amendment")])

reach.txt:

@ Oil and gas waste exemption (the Bentsen amendment) | 1
No other country took over this clause. It covers waste from the largest oil and gas industry in the world, close to a trillion gallons of water a year and a great deal of sludge, some of which is spread on roads and fields. The method is a common one: the law defines the harmful thing out of the category that would have to be controlled, and then the law on paper stays strong.

grip_entries.txt:

@ Oil and gas waste exemption (the Bentsen amendment)
Waste from drilling that contains salt, metals and radium is not called hazardous by law, whatever a laboratory finds. So it can go to an ordinary dump or on to a field. States may be stricter, and the nearest rule is therefore the state's. Workers who handle it can ask for the radiation readings under the right to know of the safety act. Lawsuits for harm remain possible. An agency review of 2019 decided to leave the matter, and a petition can ask for a new one, as groups did before with a court deadline.

writeups_1.txt:

@ Oil and gas waste exemption
The waste that comes up with oil and gas can contain benzene, arsenic, lead and radioactive material. Under an amendment that Senator Lloyd Bentsen of Texas added in 1980, none of it counts as hazardous waste under the Resource Conservation and Recovery Act, the federal law on waste, whatever is in it. Congress asked the Environmental Protection Agency to study the matter. In 1988 the agency decided to leave the exemption in place, because rules would be costly for the industry and state programmes were adequate.

It was the agency's own study that had found the poisons. The cost to the industry was the stated ground, and the waste is no less hazardous for it.


## Only the parties may challenge a state contract (Egypt, Law 32 of 2014)

round8_e.txt:

@ Only the parties may challenge a state contract (Egypt, Law 32 of 2014) | cr | S | 2014 | Cairo | Egypt | 31.2357,30.0400 | D | 1 | https://manshurat.org/node/72287
After the revolution of 2011, Egyptian citizens and lawyers went to court against the cheap sale of state factories and land, and judges cancelled several sales. In April 2014 the interim president, Adly Mansour, himself a judge, issued a decree-law while there was no parliament. From then on only the government and the buyer could challenge a contract between them. Investors needed certainty, it was said, and lawsuits by strangers frightened them off.
The two parties left with a right to complain are the two who agreed on the price. The Supreme Constitutional Court upheld the law in January 2023.
~ The privatised factories and the land sales were part of the programme that the International Monetary Fund and World Bank had supported since 1991. Elsewhere the rule that a stranger to a contract may not sue on it is a matter of private law. Egypt extended it to the sale of what belongs to everybody, and other governments that are selling assets under loan agreements would find it useful.
~ The law leaves one door ajar. A third party may still sue where a criminal court has convicted someone of theft or damage of public money in the same deal. The cases therefore begin with a complaint to the public prosecutor or a report of the Accountability State Authority, the state auditor. Buyers from abroad can be reached at home under bribery laws, and the development banks that finance a sale have complaint offices that do not ask whether the complainant signed the contract. The texts of the law and its rulings are collected in Arabic by the archive Manshurat.
+ Adly Mansour | interim President of Egypt; issued Law 32 in April 2014 | 31.3240,30.0880 | Ittihadiya Palace, Cairo | Judge, head of Egypt's Supreme Constitutional Court and interim president from July 2013 to June 2014, after the army removed Mohamed Morsi.


## Orphan Well Association v. Grant Thornton (Redwater)

grip_entries.txt:

@ Orphan Well Association v. Grant Thornton (Redwater)
A bankrupt company's first duty is to close its wells, ahead of the bank. The court said that in 2019, and it gave lenders a reason to ask what a clean-up will cost before they lend. Other countries can use the reasoning: a duty to the public is not a debt. It came too late for thousands of wells in Alberta that had no owner left. Landowners there can apply to a board for unpaid rent. Before a transfer of old wells from a large to a small company, the regulator can ask for a deposit, and neighbours may object to the licence. The same pattern of sales is found in the North Sea and Nigeria.

round8_b.txt:

@ Orphan Well Association v. Grant Thornton (Redwater) | en | R | 2019 | Ottawa | Canada | -75.7056,45.4217 | P | 2 | https://scc-csc.ca/judgments-jugements/cb/2019/37627/
An oil company in Alberta went bankrupt with a few good wells and many worn-out ones. Its bank wanted to sell the first and leave the second to the public. Canada's Supreme Court refused in 2019. The duty to close a well safely is not a debt that waits behind the lenders, it held, but a law the estate must obey before anybody is paid.
~ There are millions of abandoned oil and gas wells in the world, many leaking methane, and the same arithmetic applies to mines and nuclear plants. Companies sell old sites to smaller firms, which fail. In most countries the deposit a company must leave would pay for only a small part of the cleaning up. This ruling shows that the order in which a bankrupt company's money is paid out is a choice.


## PLIVA v. Mensing

```python

I("ha", 1, "R", 2011, "PLIVA v. Mensing", "Owatonna, Minnesota", "United States", "Owatonna, Minnesota",
  "Held that the maker of a generic drug cannot be sued under state law for failing to warn of a risk.",
  "The court said federal rules require a generic drug's label to match the brand-name label, so the maker could not have changed it, and a company cannot be held liable for failing to do what federal law forbids.",
  "The majority wrote that it acknowledged the unfortunate hand that federal drug regulation had dealt the plaintiffs. A patient given the brand-name drug can sue and one given the identical generic cannot, and generics are nine in ten prescriptions. The drug regulator proposed a rule in 2013 to close the gap and withdrew it in 2018.",
  "D", wp="PLIVA, Inc. v. Mensing", big=1, ch="claim", sc=True)

reach.txt:

@ PLIVA v. Mensing | 1
The rule protects companies only in American courts, but the makers are often abroad, since a large share of generic drugs taken in the United States comes from India. It shows what can happen when a product has to be approved by a regulator. The approval was meant to protect the patient and became a protection for the company.

grip_entries.txt:

@ PLIVA v. Mensing
Someone hurt by the original medicine can sue for a missing warning, and someone who took the cheaper copy cannot, because its maker may not change the label. Nine in ten prescriptions are for such copies. California, Massachusetts and a few other courts let a patient sue the original maker for the text that the copy had to repeat, so a lawyer should look there. Faults in making the pill remain open. Anyone can report a side effect to the agency, and the reports are a public database.

writeups_1.txt:

@ PLIVA v. Mensing
Gladys Mensing took a generic stomach drug for years and developed a severe, permanent movement disorder. The label had not given an adequate warning. In 2011 Justice Clarence Thomas held that she could not sue the maker under state law. The Hatch-Waxman Act of 1984 requires a generic drug's label to match the brand-name label, so the maker could not have changed it, and a company cannot be liable for failing to do what federal law forbids.

A patient given the brand-name drug can sue, and one given the identical generic cannot. Generics are nine in ten American prescriptions. The opinion itself acknowledged the unfortunate hand that federal drug regulation had dealt her. The regulator proposed a rule in 2013 to close the gap and withdrew it in 2018.


## Percentage depletion allowance

```python

I("en", 1, "S", 1926, "Percentage depletion allowance", "Washington, DC", "United States", CAP,
  "Lets owners of oil and gas wells deduct a fixed share of their income from tax each year, regardless of what the well cost them.",
  "Congress said a well is used up as it is pumped, and its owner should be compensated in the same way a factory owner writes off machinery.",
  "A factory owner can write off only what the machinery cost. This deduction is a share of income and has no such limit, so over a well's life it can exceed the whole investment several times. Congress withdrew it from the largest oil companies in 1975 and kept it for the rest.",
  "A", wp="Depletion (accounting)")

reach.txt:

@ Percentage depletion allowance | 2
Until 1975 American companies could also claim the allowance on wells abroad, which helped to finance their expansion in the Middle East and Venezuela. Canada had a similar allowance. Governments round the world still support fossil fuels with hundreds of billions of dollars a year, and this is among the oldest of those supports. It began as a wartime measure to find oil and has lasted a century.

grip_entries.txt:

@ Percentage depletion allowance
A company takes fifteen per cent of its income from a well off its tax every year, even after it has written off more than the well cost. Large groups lost it in 1975, and independent firms, some of them large, still have it. It costs the treasury a billion dollars or so a year, a figure in the official list of tax expenditures. Each tax bill is a chance to end it, and presidents of both parties have proposed to. State treasuries often copy the federal rule and can drop it on their own.

writeups_1.txt:

@ Percentage depletion
A factory owner can write off the cost of machinery as it wears out. In 1926, in an Act signed by Calvin Coolidge, Congress gave the owners of oil wells something like it, because a well is used up as it is pumped.

The factory's allowance stops when the machine has been paid for. The oil allowance is a fixed share of income and never stops, so that over a well's life it can exceed the whole investment several times. Congress took it away from the largest companies in the Tax Reduction Act of 1975 and kept it for the rest.


## Petroleum Act 1998, the duty to maximise economic recovery (United Kingdom)

```python

I("en", 1, "S", 2015, "Petroleum Act 1998, the duty to maximise economic recovery (United Kingdom)", "Aberdeen", "United Kingdom", "Aberdeen",
  "Makes it the principal objective of the oil and gas regulator, and a legal duty of every licence holder, to maximise the economic recovery of the United Kingdom's petroleum.",
  "A government review in 2014 said that without a duty of this kind, companies would abandon fields early and the country would lose tax revenue and energy security.",
  "Parliament wrote the duty into law in 2015. In 2019 the same Parliament made it a legal duty to cut the country's greenhouse gas emissions to net zero by 2050. The regulator's strategy was revised in 2021 to tell companies to assist with that as well. The duty to maximise recovery remains in the Act.",
  "A", wp="North Sea Transition Authority", ppl=[("Ian Wood", "Oil services businessman; wrote the 2014 government review that proposed the duty")])

reach.txt:

@ Petroleum Act 1998, the duty to maximise economic recovery (United Kingdom) | 1
The duty is particular to Britain. Norway and others manage their fields closely without writing such a duty into law, and no country is known to have copied the wording. The North Sea gives a small share of the world's oil. It is on the map because few statutes say so openly that a government's task is to get the most oil out, and because it stands beside a climate law that says the opposite.

grip_entries.txt:

@ Petroleum Act 1998, the duty to maximise economic recovery (United Kingdom)
The state's regulator has to help companies get the most out of the North Sea, with taxpayers refunding a large part of closing the wells. Since 2021 it must weigh net zero too, and since the Finch judgment the burning of the oil has to be counted in the study. The permits for Rosebank and Jackdaw were quashed on that ground in January 2025 and had to be decided again. Jackdaw was approved in October 2026, and Rosebank was still open at the end of that year. Comments on a study are open for thirty days or more, and the regulator's register shows each field.

writeups_2.txt:

@ Petroleum Act 1998
In 2014 the government asked Ian Wood, who had made his fortune servicing North Sea oil, how to get more out of a declining field. On his advice Parliament made it a legal duty of the regulator, and of every licence holder, to maximise the economic recovery of the country's petroleum. Without it, his report warned, companies would abandon fields early and tax revenue would be lost.

Four years after enacting that duty Parliament set another under the Climate Change Act, to cut greenhouse gas emissions to net zero by 2050. The regulator now has to tell companies to help with both. The duty to maximise recovery is still in the Act.


## Police hired out to mining companies (Peru, Legislative Decree 1267)

round8_e.txt:

@ Police hired out to mining companies (Peru, Legislative Decree 1267) | st | S | 2016 | Challhuahuacho, Las Bambas mine | Peru | -72.2400,-14.1200 | C | 1 | https://tc.gob.pe/jurisprudencia/2020/00009-2019-AI.pdf
In Peru a mining company can rent the police. Officers on leave, in state uniform and with state weapons, guard the mine under a contract between the company and the national police, and the company pays. The decree that reorganised the force under President Pedro Pablo Kuczynski in December 2016 keeps this as an extraordinary police service. The state lacks officers, the argument goes, and whoever needs more protection than others should pay for it.
Researchers counted 181 agreements and additions between 2003 and 2021, worth about 18.5 million dollars, with Yanacocha, Southern, Las Bambas and Antapaccay among the customers. The Ombudsman recorded 289 deaths and more than 5,000 injuries in social conflicts from 2006 to 2020. When farmers block a mine's road, the officer who faces them is being paid by the other side.
~ Governments lend soldiers and police to mines and pipelines in many countries, including Colombia, Indonesia and the Philippines, mostly without saying so. Peru does it in the open and by contract, and that has made it the clearest case for the courts.
~ The Constitutional Tribunal ruled on it in 2020, in case 00009-2019-AI. It kept the arrangement with limits: officers hired this way must follow the same rules on force as any others, and the service may not be treated as private security. Its reasoning said that in areas of conflict companies should turn to private guards first, though the order itself leaves that out, and lawyers use that gap. The agreements can be requested by name from the interior ministry. The Voluntary Principles on Security and Human Rights, which several of the parent companies have signed, give a further place to complain, as do lenders and the parents' home courts.
+ Pedro Pablo Kuczynski | President of Peru; issued Legislative Decree 1267 in December 2016 | -77.0300,-12.0450 | Government Palace, Lima | Economist and banker, President of Peru from 2016 until he resigned in 2018. As finance and energy minister in earlier governments he had also worked to open mining and oil to foreign companies.


## Power contracts without tender or court (Bangladesh, the Quick Enhancement Act)

round8_e.txt:

@ Power contracts without tender or court (Bangladesh, the Quick Enhancement Act) | st | S | 2010 | Dhaka | Bangladesh | 90.3786,23.7625 | C | 1 | https://www.prothomalo.com/bangladesh/9k3ji7vkax
Dhaka had hours of blackout every day in 2010. Parliament, led by Sheikh Hasina, passed an act for two years that let the government buy power plants by negotiation and without competing bids, and section 9 said that no court could question anything done under it. A crisis left no time for tenders.
The two years were extended again and again, to fourteen. Contracts were signed that pay the owners for capacity whether or not they produce any power, in dollars. By the 2020s the country had far more plants than it could use, and still had blackouts because it could not afford the fuel. The High Court struck down the two sections in November 2024, and the act was repealed some days later by an ordinance that kept the contracts already signed.
~ A capacity payment works like rent for an empty house. Such contracts came with private power plants to Pakistan, Ghana, Kenya and Indonesia as well, often on models promoted by the World Bank. Emergency laws are the usual way around a tender, and the emergency tends to outlast the shortage.
~ The act is gone, and what people still pay for is in the contracts. The Consumers Association of Bangladesh has gone to court against the clause that saved them. A review committee found signs of collusion, which can undo a contract where ordinary unfairness cannot. In any country the things to ask for are the same: the capacity payment in each contract, the currency, the years left, and what ending it would cost. The Adani contract for power from Godda in India became a public matter only after its text leaked.
+ Sheikh Hasina | Prime Minister of Bangladesh; her government passed and renewed the act


## Private prison contracts (Tennessee)

grip_entries.txt:

@ Private prison contracts (Tennessee)
A private firm runs the prison for a fee per bed, and contracts often promise that up to nine tenths will be filled or paid for. Migrants make up most of the business now, and it has grown fast since 2025, when Congress gave 45 billion dollars for such places. A town or county often signs in between, and can refuse or end that, as some have. States, among them California, Illinois and New Jersey, have tried to forbid them, and courts have split. Detained people can sue for a wage above a dollar a day: Washington state won against GEO, and the Supreme Court let such suits go on in 2026. Banks that stopped lending have been pressed to return.

round8_d.txt:

@ Private prison contracts (Tennessee) | cr | D | 1984 | Chattanooga, Tennessee | United States | -85.3097,35.0456 | B | 2 | wp=Private prison
Thomas W. Beasley, a former chairman of his party in Tennessee, founded a company in 1983 to run prisons for profit. You just sell it like you were selling cars, or real estate, or hamburgers, he told a magazine. It took over a county jail the next year, and in 1986 Tennessee passed a Private Prison Contracting Act to allow more. Prisons were overcrowded, and a business would run them better and for less.
Studies for the American government and others have found the savings small or absent. Where there are any, they come from fewer and worse paid staff, and there is more violence. Many contracts oblige the state to keep most of the beds full or to pay for empty ones.
~ Britain opened its first in 1992 and now has a larger share of prisoners in such places than the United States. Australia's share is higher still. South Africa, Brazil, Chile and New Zealand have them too. In the United States most people detained over their immigration papers are in private hands, and the companies' shares rose by half in the days after the election of November 2024. Israel's highest court ruled in 2009 that punishing people for profit is an offence against their dignity.
+ Thomas W. Beasley | Founder of the company that received the first contract | -86.7816,36.1627 | the company's head office, Nashville, Tennessee | Lawyer and former chairman of the Republican Party in Tennessee. He founded Corrections Corporation of America, now called CoreCivic, with two partners in 1983. Early investors included friends in the state's politics.


## Production Sharing Agreements Act (Russia, Sakhalin)

round8_e.txt:

@ Production Sharing Agreements Act (Russia, Sakhalin) | pr | S | 1995 | Prigorodnoye, Sakhalin | Russia | 142.9100,46.6200 | D | 1 | https://www.vedomosti.ru/business/articles/2022/08/04/934605-kolonialnii-dogovor
In the early 1990s Russia needed foreign companies to drill under the ice off Sakhalin, and they would not come without protection from its changing taxes. President Boris Yeltsin signed law 225 of 1995, which allowed contracts that replace most taxes with a share of the oil and gas. Companies first take back their costs from the output, and the state gets its full share later.
Cost overruns are therefore paid by the state. At Sakhalin-2, run by Shell with Mitsui and Mitsubishi, the estimate doubled to about 20 billion dollars. A Russian newspaper put the income of the three agreements at some 160 billion dollars and the part that reached public budgets at under 47 billion. No more were signed, and the three ran on. In 2006 the state forced Shell to sell control to Gazprom, with environmental breaches as the lever, and in 2022 it replaced the operator by decree.
~ The model came from Indonesia in the 1960s and has been used in some seventy countries, and the order in which costs and profit are shared decides who carries the risk. Western advisers wrote much of the Russian law. Once the state had grown strong it did not go to court over the terms, it took control, which shows how little a contract protects anyone, companies or villagers, where the courts obey.
~ For a campaign in any country with such contracts the clause to find is the one on cost recovery, and above all whether it has a ceiling. Without one the state can wait for decades. The Resource Contracts database holds over 3,000 texts. Sakhalin's Indigenous peoples won a development plan from the company in 2006 by going to the banks that were asked to lend, and western grey whales got a scientific panel in the same way. Since 2022 those banks have gone, and that route is closed in Russia.
+ Boris Yeltsin | President of Russia; signed the act on 30 December 1995


## Protection of Lawful Commerce in Arms Act

```python

I("ha", 1, "S", 2005, "Protection of Lawful Commerce in Arms Act", "Newtown, Connecticut", "United States", "Sandy Hook Elementary School shooting",
  "Bars most lawsuits against gun makers and sellers over harm done with their products.",
  "Congress said a lawful industry should not be held responsible for the crimes of people who misuse what it sells, and that such lawsuits threatened to bankrupt it.",
  "No other consumer industry has such a shield. The families of nine people killed at this school in 2012 found a route through one of the Act's exceptions, and in 2022 the rifle's maker settled with them for 73 million dollars. The claim had merit and the Act would otherwise have stopped it at the door.",
  "D", wp="Protection of Lawful Commerce in Arms Act", ch="claim",
  ppl=[("Larry Craig", "Senator for Idaho; sponsor of the Act"), ("George W. Bush", "President; signed the Act on 26 October 2005")])

reach.txt:

@ Protection of Lawful Commerce in Arms Act | 2
The shield stops at no border. Most guns recovered at crime scenes in Mexico and traced came from the United States, and when Mexico sued the makers, the Supreme Court threw the case out in 2025 under this Act without dissent. It is the clearest example anywhere of an industry obtaining from a legislature a general protection against the people harmed by what it sells.

grip_entries.txt:

@ Protection of Lawful Commerce in Arms Act
The act stops suits over crimes committed with a gun and leaves six openings, such as selling to someone who should not have one, and breaking a law on sales. Families from Sandy Hook used that for the maker's advertising and received 73 million dollars in 2022. New York, California, Illinois and others have since passed laws on public nuisance written to fit the opening. Mexico's case failed in the Supreme Court in June 2025 because it could not show that makers had knowingly helped particular dealers.

writeups_1.txt:

@ Protection of Lawful Commerce
Since 2005 most lawsuits against gun makers and sellers over harm done with their products have been barred. Senator Larry Craig sponsored the Act and George W. Bush signed it. A lawful industry should not be held responsible for the crimes of people who misuse what it sells, Congress held, and the lawsuits threatened to bankrupt it.

No other consumer industry has such a shield. The families of nine people killed at Sandy Hook school in Newtown, Connecticut, in 2012 found a way through one of the Act's exceptions, over how the rifle had been advertised. Ten years later the maker settled with them for 73 million dollars.


## Railway land-grant contracts (the Soto-Keith contract, Costa Rica)

grip_entries.txt:

@ Railway land-grant contracts (the Soto-Keith contract, Costa Rica)
A debt in London, a railway and 800,000 acres on which bananas were planted, all in a contract of 1884. The land came free and without tax for twenty years. Trains for minerals, ports and now data centres are paid for in the same way: a builder gets land or rights worth more than the work. So the valuation of the land is the number to look at, and who owns the line at the end. Costa Rica took the railway back after about a century. The company that grew out of it lives on as Chiquita, and was held liable by an American jury in 2024 for its payments to gunmen in Colombia.

round8_b.txt:

@ Railway land-grant contracts (the Soto-Keith contract, Costa Rica) | pr | T | 1884 | San José | Costa Rica | -84.0907,9.9281 | D | 3 | wp=Minor C. Keith
Costa Rica owed money in London for a railway that stopped halfway to the coast. In April 1884 its minister, Bernardo Soto, signed a contract, which Congress then passed as law, with an American builder, Minor Keith, who would finish the line and settle the debt. In return he received the railway for 99 years and 800,000 acres of land free of tax, about 6 per cent of the country. The government had no other way to get the line built.
Keith planted bananas beside the track to have something to carry. The port, the railway and the plantations all belonged to him, so no grower could sell except on his terms, and most of the country's trade went through his hands.
~ His business became part of the United Fruit Company in 1899, which made arrangements of the same sort in Guatemala, Honduras, Panama and Colombia. The phrase banana republic comes from there. In 1928 Colombian troops shot striking banana workers, and in 1954 the American government helped to overthrow Guatemala's president after he took back unused land of the company. Railways and ports are still offered in exchange for minerals, now often by Chinese companies.
+ Bernardo Soto | Minister and later President of Costa Rica; signed the contract | -84.0907,9.9281 | San José, the capital | Minister in Costa Rica's government in 1884, and President from 1885 to 1889. He also began free public schooling.
+ Minor Keith | American railway builder; received the concession | -84.0907,9.9281 | San José, the capital | Builder from Brooklyn who went to Costa Rica at 23. Thousands of workers from Jamaica, Italy and China died on his railway, three of his brothers among the dead. He became a founder of the United Fruit Company.


## Riegel v. Medtronic

```python

I("ha", 1, "R", 2008, "Riegel v. Medtronic", "Medtronic, Fridley, Minnesota", "United States", "Fridley, Minnesota",
  "Held that a patient injured by a medical device cannot sue the maker under state law if the device passed the federal regulator's full approval.",
  "The court said the Medical Device Amendments of 1976 forbid states to set requirements different from the federal ones, and a jury verdict is such a requirement.",
  "Senator Edward Kennedy, who sponsored the 1976 law in the Senate, told the court in a written brief filed with Representative Henry Waxman that Congress never intended it to stop injured patients from suing.",
  "C", wp="Riegel v. Medtronic, Inc.", ch="claim", sc=True)

reach.txt:

@ Riegel v. Medtronic | 1
European patients have no such bar, and thousands won damages over faulty hips and breast implants that were also sold in America. The ruling applies in the United States, which buys around two fifths of the world's medical devices. Industries making pesticides and other approved products have asked courts and Congress for the same shield ever since.

grip_entries.txt:

@ Riegel v. Medtronic
A device that went through the full approval is protected from suits under state law, as a court would be second-guessing the agency. About one in a hundred new devices takes that path, and the others, cleared because they resemble an older one, can still be sued over, hips and mesh among them. Claims that the company broke the federal rules themselves survive, and the inspection reports known as form 483 are where that is found. The approval type of each device can be looked up by its number.

writeups_1.txt:

@ Riegel v. Medtronic
A balloon catheter burst in Charles Riegel's artery during heart surgery. In 2008 Justice Antonin Scalia held that he could not sue the maker under state law, because the device had passed the federal regulator's full approval. The Medical Device Amendments of 1976 forbid states to add requirements of their own to devices, and a jury's verdict counts as one.

Senator Edward Kennedy had sponsored that statute. He told the court in a written brief, with Representative Henry Waxman, that Congress never intended it to stop injured patients from suing.


## Sackett v. EPA

```python

I("en", 0, "R", 2023, "Sackett v. EPA", "Priest Lake, Idaho", "United States", "Priest Lake",
  "Narrowed the Clean Water Act to wetlands that have a continuous surface connection to a river, lake or sea.",
  "The court said the Act's word waters means bodies of water as ordinarily understood, and landowners need a clear rule about when they need a permit.",
  wp="Sackett v. Environmental Protection Agency (2023)")

reach.txt:

@ Sackett v. EPA | 1
The effect is confined to the United States, where tens of millions of acres of wetland may have lost federal protection. Builders, farms and mines had asked for the change for decades. Internationally wetlands are covered by the Ramsar Convention of 1971, which relies on each country's own law, so what one court decides about the meaning of a word settles what happens on the ground.

grip_entries.txt:

@ Sackett v. EPA
Wetlands count only if they join a river by a continuous surface, so more than half of them lost federal protection, by the agency's own estimate. A builder no longer has to ask. Some states protect them by themselves, among them Colorado, which passed a law in 2024, and others have none, so look first at the state. A town can use its zoning and flood rules, and insurance maps give a reason. Groups buy or receive easements, a right registered with the land that forbids building for ever.

writeups_1.txt:

@ Sackett v. EPA
Michael and Chantell Sackett wanted to build a house near Priest Lake in Idaho, and were told their plot was a protected wetland. In 2023 the Supreme Court narrowed the Clean Water Act to wetlands with a continuous surface connection to a river, lake or sea, so that landowners would have a clear rule. All nine justices sided with the Sacketts. They split on the new test, which leaves out a large share of the country's wetlands.


## Slavery Abolition Act 1833 and Slave Compensation Act 1837 (United Kingdom)

```python

I("xb", 1, "S", 1837, "Slavery Abolition Act 1833 and Slave Compensation Act 1837 (United Kingdom)", "Westminster, London", "United Kingdom", WM,
  "Paid 20 million pounds, about 40 per cent of the government's yearly budget, to the owners of enslaved people in the British colonies for the loss of their property. The people freed received nothing.",
  "Parliament said that slave owners held property recognised by law, and abolition without payment would be confiscation.",
  "The property was human beings, and the same Parliament had just declared the ownership of them unlawful. The government borrowed the money, and the Treasury confirmed in 2018 that the debt was not fully repaid until 2015.",
  "B", wp="Slave Compensation Act 1837")

reach.txt:

@ Slavery Abolition Act 1833 and Slave Compensation Act 1837 (United Kingdom) | 3
Sweden in 1847, France and Denmark after 1848 and the Netherlands in its law of 1862 followed the British example and paid the owners when they ended slavery, and so did some Latin American states. So across most of the Atlantic world the law treated the loss of human property as the injury to be repaired. Much of the money went into railways, banks and estates, and researchers can now trace which firms and families it built.

grip_entries.txt:

@ Slavery Abolition Act 1833 and Slave Compensation Act 1837 (United Kingdom)
The twenty million pounds went to the owners, and the loan for it was paid off in 2015, so living British taxpayers helped to pay it. The names of all 46,000 who received it are in a free database at University College London, with the sums. People have used that to ask banks, universities, churches and families for an answer, and the Church of England set up a fund of 100 million pounds. The fifteen states of the Caribbean Community have a plan with ten points, and the African Union has joined the demand since 2025.

writeups_1.txt:

@ Slavery Abolition Act
When Britain abolished slavery in its colonies it paid 20 million pounds, about 40 per cent of the government's yearly budget, to the slave owners. The people who were freed received nothing. Edward Stanley, the Colonial Secretary, brought the bill before Parliament, which held that the owners had property recognised by law and that taking it without payment would be confiscation. The banker Nathan Mayer Rothschild raised the loan that paid them.

The property was human beings, and the same Parliament had just declared the ownership of them unlawful. The Treasury confirmed in 2018 that the debt was not fully repaid until 2015.


## Snyder v. United States

```python

I("cr", 1, "R", 2024, "Snyder v. United States", "Portage, Indiana", "United States", "Portage, Indiana",
  "Held that the federal law against bribery of state and local officials does not cover a payment made as thanks after the official has acted.",
  "The court said the statute is modelled on the bribery law for federal officials, and that punishing gifts given afterwards should be left to state and local rules.",
  "The statute says it applies to an official who corruptly accepts anything of value intending to be influenced or rewarded. Three justices wrote in dissent that the majority's reading leaves the word rewarded with nothing to do. The mayor in the case was paid 13,000 dollars by a truck company after his city had bought more than a million dollars of trucks from it.",
  "B", wp="Snyder v. United States", big=1, ch="money", sc=True)

reach.txt:

@ Snyder v. United States | 1
Nothing abroad follows this case, and most countries with a law against bribery punish a reward given afterwards. Within the United States it is the latest in a line of rulings that have left the federal law on corruption with less and less to cover. The OECD convention of 1997 and the United Nations Convention against Corruption of 2003, which Washington asked other countries to sign, are stricter than what now applies to an American mayor.

grip_entries.txt:

@ Snyder v. United States
A gift given as thanks after the decision is no longer a federal crime for state and local officials, and one promised before it is. So the date and the messages are everything. States have laws of their own on gifts, with limits and public registers, and those were not touched. A city can write a rule that forbids any gift from a contractor, before or after. Anyone can compare a list of contracts with the list of donors, both public in most places, which is how the truck deal in Portage, Indiana came to light.

writeups_1.txt:

@ Snyder v. United States
A truck company paid James Snyder, the mayor of Portage, Indiana, 13,000 dollars after his city had bought more than a million dollars of trucks from it. A jury convicted him. In 2024 Justice Brett Kavanaugh wrote that the federal law against bribing state and local officials does not cover a payment made as thanks afterwards. The law was modelled on the one for federal officials, he reasoned, and gifts of that kind should be left to state and local rules.

The statute covers an official who corruptly accepts anything of value intending to be influenced or rewarded. Three justices wrote in dissent that the majority's reading leaves the word rewarded with nothing to do.


## Special Economic Zones Act (India)

round8_e.txt:

@ Special Economic Zones Act (India) | tx | S | 2005 | Mundra, Gujarat | India | 69.7000,22.7800 | B | 1 | https://cag.gov.in/en/audit-report/details/987
India had export zones from 1965, run by the state. The act of 2005, brought in by the government of Manmohan Singh and its commerce minister, Kamal Nath, let private developers build them, with the first five years of export profit free of tax and no duty on what is brought in. Exports, foreign money and jobs would come of it, they said.
Hundreds of zones were approved within a few years. In 2014 the country's auditor examined them and found more than 31,000 hectares lying unused in seven states and another 5,400 that had been released and put to other business, in some cases housing. At the Adani port zone in Mundra 87 per cent of the land notified in 2009 was idle. It counted tax concessions of more than 83,000 crore rupees in seven years, about 14 billion dollars, and noted that the figure was incomplete. 
~ India copied Shenzhen and left out what had made it work, a whole city with a port, and allowed zones of ten hectares for software firms that would have set up anyway. More than 5,000 zones exist in about 150 countries. In the long run most of them move a factory from one side of a fence to the other and take it off the tax roll.
~ The auditor's report, number 21 of 2014, names developers and hectares and can be quoted in any dispute. Land acquired for a zone and left idle can be asked for back: the Right to Fair Compensation Act of 2013 speaks of return after five years without use, and the Supreme Court gave farmers at Singur their land back in 2016 in a different case. In Goa, protests in 2007 and 2008 led the state to cancel its zones altogether. A request under the Right to Information Act to the zone's development commissioner brings out the jobs promised and the jobs created.
+ Manmohan Singh | Prime Minister of India; his government brought in the act | 77.2055,28.6143 | Prime Minister's Office, New Delhi | Economist, finance minister of India from 1991 and prime minister from 2004 to 2014. He opened the economy to foreign companies and later passed laws on information, forest rights and fair compensation for land. He died in 2024.
+ Kamal Nath | commerce minister; promoted the zones | 77.2130,28.6120 | Ministry of Commerce, New Delhi | Commerce and industry minister of India from 2004 to 2009 and later chief minister of Madhya Pradesh. He argued for the zones against the finance ministry, which warned of lost tax.


## SpeechNow.org v. FEC

```python

I("po", 1, "R", 2010, "SpeechNow.org v. FEC", "Federal appeals court, Washington, DC", "United States", "E. Barrett Prettyman United States Courthouse",
  "Applied Citizens United to strike down the limit on gifts to groups that only make independent expenditures. These groups became known as super PACs.",
  "The appeals court said that since the Supreme Court had held independent spending does not corrupt, gifts to groups that only spend independently cannot corrupt either.",
  "It rests on the same premise, and the same evidence answers it. A single donor may now give a super PAC any sum, and the largest gifts in 2024 exceeded 100 million dollars each.",
  "B", wp="Super PAC", ch="money",
  ppl=[("David B. Sentelle", "Chief Judge of the Court of Appeals for the District of Columbia Circuit; wrote for the unanimous court")])

reach.txt:

@ SpeechNow.org v. FEC | 1
The super PAC is an American invention without a copy abroad. It is the part of the system through which most of the very large sums now pass, and in 2024 a few hundred people gave a large share of everything spent on the federal elections. Of all the rulings on election money this lower court decision has changed the most in practice, and the government never appealed it.

grip_entries.txt:

@ SpeechNow.org v. FEC
This ruling of an appeals court made the super PAC. It was never taken to the Supreme Court, which is a reason why several law professors and the state of Maine are trying to bring the question there: a limit on gifts to such groups, and not on what they spend. Maine's voters passed one in November 2024 by three to one. Any other state with citizens' initiatives can do the same. Meanwhile coordination between a candidate and the group is forbidden, and complaints to the commission need only a letter sworn before a notary.

writeups_1.txt:

@ SpeechNow.org
Two months after Citizens United, Judge David B. Sentelle of the federal appeals court in Washington applied it to gifts. If independent spending does not corrupt, he reasoned, then giving money to a group that only spends independently cannot corrupt either. The limit on such gifts fell, and the groups became known as super PACs.

It rests on the same premise and has the same weakness. One donor may give a super PAC any sum, and the largest gifts in 2024 were above 100 million dollars each.


## Stepped-up basis at death (United States)

grip_entries.txt:

@ Stepped-up basis at death (United States)
Someone buys shares for one million that grow to a hundred, and dies. The heirs may sell on the next day and pay no tax on the 99. The rich therefore borrow against their shares and never sell. It costs about 60 billion dollars a year by the official list. Canada taxes the gain at death, so do Denmark and others. A bill in 2021 failed after advertisements with family farms, which would have been exempt. So an exception for farms should be in the first line. States that tax income can tax it by themselves, and hardly any does. Washington's tax on large gains was upheld by its court in 2023 and by voters in 2024.

round8_d.txt:

@ Stepped-up basis at death (United States) | tx | S | 1921 | Washington | United States | White House | C | 1 | wp=Stepped-up basis
Someone buys shares for a thousand dollars and dies when they are worth a million. The heirs sell them the next day, and the gain of 999,000 dollars is never taxed by anyone. A treasury rule accepted this from the start of the income tax, and Warren G. Harding signed it into law in 1921. The estate had already paid a tax on the whole sum, it was thought, and nobody could say what grandfather had paid for the farm.
The estate tax now begins at about 15 million dollars, and prices are on record. What remains is an exemption that is worth most to the very rich. They need never sell. They borrow against their shares, live on the loan and let their heirs pay it back after the slate has been wiped clean.
~ It costs the American government tens of billions of dollars a year. Britain, Australia and a number of others also forget the gain in some form at death, while Canada taxes it. The rule matters abroad because so much of the world's private wealth is American. Large family fortunes are handed on without ever having been income in the eyes of the law.
+ Warren G. Harding | President; signed the Revenue Act of 1921 | White House | the White House, Washington, DC | President of the United States from 1921 until he died in office in 1923. His treasury secretary, Andrew Mellon, who was one of the richest people in the country, went on to cut the top rate of tax from 73 to 25 per cent.


## Student loans that bankruptcy cannot clear

```python

I("ma", 1, "S", 2005, "Student loans that bankruptcy cannot clear", "Washington, DC", "United States", CAP,
  "Makes student debt almost impossible to cancel in bankruptcy. The rule began with federal loans in 1976 and was extended to loans from private lenders in 2005.",
  "Congress said new graduates would otherwise borrow, declare bankruptcy on leaving and walk away from the debt.",
  "When the rule was first passed, the government's own auditors had found that fewer than 1 per cent of federally insured student loans were being discharged in bankruptcy. The abuse the rule was written to stop was not happening.",
  "B", wp="Bankruptcy Abuse Prevention and Consumer Protection Act",
  ppl=[("Chuck Grassley", "Senator for Iowa; sponsor of the 2005 Act"), ("George W. Bush", "President; signed the 2005 Act on 20 April 2005")])

reach.txt:

@ Student loans that bankruptcy cannot clear | 1
The ban is American, and it applies to a debt of about 1.8 trillion dollars owed by more than 40 million people. Britain excluded its own student loans from bankruptcy in 2004, though those are repaid only as a share of income. It shows a wider rule about debt. Companies may walk away from theirs under a protective law, and the people least able to bargain are the ones held to every cent.

grip_entries.txt:

@ Student loans that bankruptcy cannot clear
Other debts end in bankruptcy, and this one ends only on proof of undue hardship, a test judges have read very strictly. Since November 2022 the justice department has used a form under which many borrowers who apply succeed, and hardly anyone applies. It is called an attestation, and a legal aid office can help with it. Loans for schools that were not accredited and some private loans were never protected, so they can be wiped out in the usual way.

writeups_1.txt:

@ Student loans
Almost any debt can be cleared in bankruptcy in the United States. Student debt almost never can. Congress began the rule with federal loans in 1976, expecting that graduates would otherwise borrow, declare bankruptcy on leaving and walk away. In 2005 it extended the rule to loans from private lenders, in an Act sponsored by Senator Chuck Grassley and signed by George W. Bush.

When the rule was first passed, the government's own auditors had found that fewer than 1 per cent of federally insured student loans were being discharged in bankruptcy. The abuse it was written to stop was not happening.


## Taft-Hartley Act

```python

I("wk", 0, "S", 1947, "Taft-Hartley Act", "Washington, DC", "United States", CAP,
  "Banned strikes in support of other workers, let states forbid contracts that require union dues, and let the president halt strikes for 80 days.",
  "Congress, overriding the president's veto, said the 1935 law had given unions too much power over employers and over their own members.",
  wp="Taft–Hartley Act")

reach.txt:

@ Taft-Hartley Act | 1
The Act applies only in the United States, where more than half of the states now use the power it gave them to weaken union funding. Its ban on strikes in support of other workers has a counterpart in Britain's Employment Act of 1990. It marks the point at which the largest economy in the world turned from strengthening its unions to containing them, and pay and productivity later parted company.

grip_entries.txt:

@ Taft-Hartley Act
Three rules in it matter daily. States may forbid contracts that make everyone pay for the union that bargains for them, and 26 do. A union may not ask others to stop serving the employer, the secondary boycott. And managers may call staff into meetings against the union, which about a dozen states have begun to ban. Missouri's voters threw out their state's version by two to one in 2018, and Michigan repealed its own in 2023, so the first rule can be undone by a state.

writeups_1.txt:

@ Taft-Hartley
Twelve years after unions won their rights, Congress cut them back over the president's veto. The Act of 1947 banned strikes in support of other workers, let states forbid contracts that require union dues, and let the president halt a strike for 80 days. The unions had been given too much power over employers and over their own members, its supporters held. Whether it restored a balance or began the long decline of American unions depends on whom you ask.


## Te Awa Tupua Act (the Whanganui River, New Zealand)

```python

I("en", 0, "R", 2017, "Te Awa Tupua Act (the Whanganui River, New Zealand)", "Whanganui", "New Zealand", "Whanganui River",
  "Declares the Whanganui River a legal person with its own rights, represented by two guardians, one named by the Crown and one by the river's tribes.",
  "Parliament said the Act settled the tribes' claim, pursued since the 1870s, and recognised their view of the river as an indivisible living whole.",
  wp="Whanganui River", g="P")

reach.txt:

@ Te Awa Tupua Act (the Whanganui River, New Zealand) | 2
Rivers in Colombia, India, Bangladesh and Canada have been declared legal persons by courts or councils in the same period, often with reference to this Act. It uses the tool on which the company is built, a person created by law, and gives it to a river. It did not give the tribes ownership of the water, and a power company's right to divert part of it was left in place.

grip_entries.txt:

@ Te Awa Tupua Act (the Whanganui River, New Zealand)
The river is a person in law, with two guardians, one chosen by the iwi and one by the Crown, and a fund of 30 million dollars. It does not stop a dam by itself. What it changes is that nobody can decide about the river without them. The same was done for the forest Te Urewera and, in 2025, for Mount Taranaki. In Bangladesh, India and Colombia courts have named rivers as persons with less to show for it, because no one was paid to speak. So a proposal should name the guardian, the budget and the powers.

writeups_2.txt:

@ Te Awa Tupua
The tribes of the Whanganui River in New Zealand had been pressing their claim to it since the 1870s. In 2017 Parliament settled it by declaring the river a legal person, an indivisible living whole from the mountains to the sea. Two guardians speak for it, one named by the Crown and one by the tribes.


## Technical Intern Training Program (Japan)

```python

I("wk", 1, "S", 1993, "Technical Intern Training Program (Japan)", "Tokyo", "Japan", "National Diet Building",
  "Brings workers from poorer Asian countries to Japanese farms, factories and building sites for up to five years as trainees who, in general, could not change employer.",
  "The government said the purpose was to pass on skills to developing countries.",
  "A government panel concluded in 2023 that the programme had become a way of securing cheap labour and recommended ending it. The Diet passed a law in June 2024 to replace it. By the government's own count, more than 9,000 trainees left their employers and went missing in each of 2022 and 2023.",
  "A", wp="Technical Intern Training Program")

reach.txt:

@ Technical Intern Training Program (Japan) | 2
South Korea ran a trainee system on the same lines until the 2000s and dropped it after similar abuses. Japan's had more than 400,000 people in it at its height, most from Vietnam, Indonesia and the Philippines, and their work went into cars, clothing and food sold abroad. Temporary permits that tie a migrant to one employer are common across the rich world. Few were described so plainly as something they were not.

grip_entries.txt:

@ Technical Intern Training Program (Japan)
The programme is to be replaced in April 2027 by one in which a worker may move to another employer in the same field after one or two years. Until then a trainee can change only if the rules were broken, and the supervising body, OTIT, has a telephone line in the languages of the countries of origin. Fees paid to a broker at home are usually against the agreement with Japan. Local unions accept a single foreign member, and an employer must then talk to them. Keeping a passport is punishable.

writeups_1.txt:

@ Technical Intern
Since 1993, when Kiichi Miyazawa was prime minister, Japan has brought workers from poorer Asian countries to its farms, factories and building sites under the name of trainees, for up to five years. In general they could not change employer. The official purpose was to pass on skills to developing countries.

A panel set up by Fumio Kishida's government concluded in 2023 that the programme had become a way of securing cheap labour and should end, and the Diet passed a law in June 2024 to replace it with a system called Employment for Skill Development, under which workers may change employer after a time. More than 9,000 trainees left their employers and went missing in each of the two years before that, by the government's own count.


## Tee-Hit-Ton Indians v. United States

```python

I("pr", 1, "R", 1955, "Tee-Hit-Ton Indians v. United States", "Wrangell, Alaska", "United States", "Wrangell, Alaska",
  "Held that Native land never recognised by a treaty or statute can be taken by the government without any payment.",
  "The court said that every American schoolboy knows the tribes were deprived of their ancestral ranges by force, and that land held in this way is occupied by permission of the government and is not property.",
  "The reason is conquest. In Alaska there had been no war and no treaty: the Tlingit were living on the land when the government sold its timber to a pulp company in 1951. Congress did not rely on the ruling when it settled Alaska Native claims in 1971 with payment and 44 million acres.",
  "B", wp="Tee-Hit-Ton v. United States", ch="state", sc=True)

reach.txt:

@ Tee-Hit-Ton Indians v. United States | 1
This is law only for the United States, where it allowed timber, minerals and land to be taken from peoples without a treaty and without payment. What it shows is general. When the state's claim to a resource is tested against the people living on it, the courts of the state decide, and the company that bought the trees is not asked to return them.

grip_entries.txt:

@ Tee-Hit-Ton Indians v. United States
Land held by long use may be taken by the federal government without paying, unless Congress has recognised the title. That holds for much of Alaska and the West in theory even today. The answers are in statutes: recognised title is paid for, and a tribe may ask for protection of a place under acts on graves, religion and history. Some federal agencies have signed agreements to manage land jointly, as at Bears Ears, and those can be demanded elsewhere.

writeups_1.txt:

@ Tee-Hit-Ton
In 1951 the government sold the timber on Tlingit land near Wrangell, Alaska, to a pulp company, and the Tee-Hit-Ton clan asked to be paid for it. Justice Stanley F. Reed refused in 1955. Every American schoolboy knows, he wrote, that the tribes of the continent were deprived of their ancestral ranges by force, and land held that way is occupied by permission of the government and is not property.

The reason given is conquest, and in Alaska there had been no war and no treaty. The Tlingit were living on the land when the trees were sold. When Congress settled Alaska Native claims in an Act of 1971 it did not rely on the ruling. It paid, and returned 44 million acres.


## The Asiento (the contract to supply slaves to Spanish America)

grip_entries.txt:

@ The Asiento (the contract to supply slaves to Spanish America)
Spain sold the right to bring in Africans as a monopoly, and Britain won it in the treaty of 1713. Companies with shares in it were traded in London and Genoa. Names of investors are known, and city museums in Liverpool, Nantes, Amsterdam and Seville show them. In legal terms it is the first large public contract for the supply of labour given to a private firm, with a number per year and a tax per head. Governments now make agreements on workers with quotas and agencies. The safeguard that was lacking then is one that can be asked for now: that the person who is moved is a party to the contract and has a copy.

round8_c.txt:

@ The Asiento (the contract to supply slaves to Spanish America) | xb | T | 1713 | Utrecht | Netherlands | 5.1214,52.0907 | D | 3 | wp=Asiento de Negros
Spain forbade its own ships to buy people in Africa and sold the right to supply its colonies to others. Britain won it in the peace settlement at Utrecht in 1713, for 30 years and 4,800 people a year. Queen Anne announced it to Parliament as one of the gains of the war, which would be good for trade. Robert Harley, her chief minister, gave the contract to the South Sea Company, which he had founded to take over the government's debts.
The contract measured its cargo in pieces of India, meaning a healthy adult, with children counted as fractions. The company shipped tens of thousands of people. Its shares rose tenfold in 1720 on hopes of the trade with Spanish America, and then collapsed.
~ For two centuries the right changed hands between Portuguese, Genoese, Dutch, French and British merchants as a prize of diplomacy. It shows a trade in human beings written into a peace treaty beside tariffs and fishing rights. The South Sea Bubble is remembered as a story about greedy investors, and what the company was for is often left out.
+ Queen Anne | Queen of Great Britain; accepted the contract | -0.1378,51.5048 | St James's Palace, London | Queen of Great Britain from 1702 to 1714. She took part of the profit of the Asiento for the Crown and then passed most of her share to the company.
+ Robert Harley | Chief minister; gave the contract to the South Sea Company, of which he was governor | -0.1378,51.5048 | St James's Palace, London | Politician who led Queen Anne's government from 1710 to 1714 and founded the South Sea Company. He was later imprisoned in the Tower for two years and acquitted. His collection of manuscripts is one of the foundations of the British Library.


## The Barbados Slave Code

grip_entries.txt:

@ The Barbados Slave Code
Written in 1661, it let an owner beat an enslaved person to death for a small fine or none, and Jamaica, South Carolina and others copied it. The plantation Drax Hall has been in one family since then, and a descendant who sat in Parliament has been asked for it as repair. Barbados has a commission and a plan shared with its neighbours. Its archives are being digitised, among the largest on slavery in the world. What the code shows is how law makes a group of people into things, by small steps: who may testify, move, own or meet. That is the list to hold beside any law that treats workers of one origin apart.

round8_c.txt:

@ The Barbados Slave Code | wk | S | 1661 | Bridgetown | Barbados | -59.6167,13.0975 | D | 3 | wp=Barbados Slave Code
Sugar had made Barbados rich within twenty years, and enslaved Africans were becoming the majority. Its assembly of planters passed this code in September 1661, under Humphrey Walrond, the president of its council. It called Africans a heathenish and brutish people who had to be governed by other laws than the English, and protected, it said, as men protect their other goods.
A master who killed a slave while punishing him committed no crime. A slave who struck a Christian was whipped, then had his nose slit, then was put to death. English servants who were also bound to work kept the right to a jury.
~ Jamaica took the code over almost word for word, and South Carolina and Georgia built on it, and through them much of the American South. It is the first full statement in English law that some people are property because of their race. France issued the Code Noir, also on this map, in 1685. Insurance, mortgages and inheritance were built on that definition, and compensation was later paid on it, to the owners, under Britain's Slave Compensation Act of 1837.
+ Humphrey Walrond | President of the council of Barbados and acting governor when the code was passed | -59.6167,13.0975 | Bridgetown, Barbados | Royalist planter who fled England's civil war, led the island's council and acted as governor from 1660 to 1663. He was later accused of taking bribes to let Spanish ships buy slaves there.


## The Bracero Agreement (guest workers tied to one employer)

round8_c.txt:

@ The Bracero Agreement (guest workers tied to one employer) | wk | T | 1942 | Mexico City | Mexico | Los Pinos | BD | 3 | wp=Bracero Program
The United States was short of farm workers during the war. In August 1942 it agreed with the government of Manuel Ávila Camacho to bring Mexicans on short contracts, with a promised wage, housing and the fare home. Mexico saw a part in the war effort and a school for modern farming.
The war ended, and the farmers kept the scheme for nineteen more years. Harry Truman signed Public Law 78 in 1951, which made it permanent, although his own commission had advised against it. Workers were sprayed with pesticide at the border and sent home if they complained. A tenth of their wages was held back for savings accounts in Mexico, and many never saw it. Between four and five million contracts were signed.
~ The idea is now used all over the world. Germany, the Gulf states, Canada, Israel, South Korea and Malaysia bring in workers who may stay only as long as the employer wants them. The American H-2A visa for farm work, created by an Act of 1986 and used for some 380,000 jobs a year, is its direct descendant, and Canada's seasonal programme of 1966 and the kafala rules of the Gulf work the same way. It supplies labour without the people who do it gaining the right to change jobs, to vote or to grow old in the country.
+ Manuel Ávila Camacho | President of Mexico; his government made the agreement | Los Pinos | Los Pinos, Mexico City | President of Mexico from 1940 to 1946. He brought his country into the Second World War on the side of the Allies, and the workers were presented as its soldiers of production.
+ Harry Truman | President of the United States; signed the law that made the programme permanent in July 1951 | White House | the White House, Washington, DC | President of the United States from 1945 to 1953. He signed the 1951 law on Mexican farm workers with a message regretting that it did not punish those who hired people without papers. As a senator he had made his name by exposing waste in war contracts.

grip_entries.txt:

@ The Bracero Agreement (guest workers tied to one employer)
Over four million contracts tied Mexican men to one farm, until 1964. Ten per cent of the pay of the first years was kept for them in Mexican banks and lost, and the state paid some of them from 2005, so papers from that time are still worth something. The H-2A visa of today has the same tie, for almost 400,000 workers. They can ask for the contract in their language, a room and travel at the employer's cost, and wages that are set for each state, which were lowered by a rule in October 2025. Fees paid to a recruiter can be claimed back. The union FLOC made a contract with growers in North Carolina in 2004.


## The Code de l'indigénat (France's law for its colonial subjects)

grip_entries.txt:

@ The Code de l'indigénat (France's law for its colonial subjects)
A governor or an officer could punish a subject without a court, for a list of offences such as leaving without a permit or speaking against France. It was abolished in 1946 and lasted in Algeria in practice until independence. Independent states kept pieces: emergency powers from 1955 are used in Cameroon, Chad and France itself. So look up the decree on which a ban on meeting or a house arrest rests, as it can be older than the state, and a constitutional court may strike it down. New Caledonia and Mayotte have rules apart today. Human rights bodies treat punishment by an official without a judge as unlawful in itself.

round8_c.txt:

@ The Code de l'indigénat (France's law for its colonial subjects) | wk | S | 1881 | Algiers | Algeria | 3.0588,36.7753 | AD | 3 | wp=Native code (France)
France gave citizens the rights of man and gave the people of its colonies this code. The decree of June 1881 for Algeria, made under the president Jules Grévy, listed offences that only natives could commit, such as speaking disrespectfully of an official or travelling without a permit. An administrator could punish them at once, without a judge. A small staff had to govern a large country, the government said, and ordinary courts were too slow.
It was meant to last seven years. It spread instead to West and Central Africa, Indochina, Madagascar and New Caledonia. Refusing to work on a road or to pay a tax was an offence under it, so it served to supply labour to public works and private plantations. Félix Houphouët-Boigny, a doctor and planter from the Ivory Coast, gave his name to the law that ended forced labour in 1946.
~ It was the everyday law for tens of millions of people. Britain, Belgium, the Netherlands and Portugal had separate laws for natives of much the same sort. Cameroon, Ivory Coast and others kept the powers of the local administrator, and the map of who owns what still shows who could once be made to work.
+ Jules Grévy | President of France when the decree was made | 2.3167,48.8704 | the Élysée Palace, Paris | President of France from 1879 to 1887, and a convinced republican who opposed colonial adventures in speeches. He resigned after his son-in-law was found to be selling medals from the palace.
+ Félix Houphouët-Boigny | Deputy from the Ivory Coast; author of the law that ended forced labour in 1946 | Palais Bourbon | the National Assembly, Paris | Doctor, cocoa planter and union founder who entered the French parliament in 1945. He is here for acting against the system. As President of Ivory Coast from 1960 to 1993 he governed with one party and built the largest church in the world in his home village.


## The Combination Acts

grip_entries.txt:

@ The Combination Acts
In 1799 and 1800 it became a crime for workers to agree on wages, and employers who did the same were never charged. It ended in 1824. The idea is alive in countries where a strike is obstruction or a breach of public order. The complaint to the ILO, a list of arrested people and letters from unions in the buyer's country are the usual defence. Even in Britain a union's funds were at risk until 1906, and the acts of 2016 and 2023 made strikes harder before they were mostly repealed in 2025. So rights to organise are won and lost again by plain statutes, and one should read each bill for the word damages.

round8_c.txt:

@ The Combination Acts | wk | S | 1799 | London | United Kingdom | Palace of Westminster | AD | 3 | wp=Combination Act 1799
Workers who joined together to ask for higher pay were committing a crime in Britain from 1799. William Pitt the Younger hurried the Act through Parliament in less than a month. The country was at war with revolutionary France, and he spoke of a danger to the public. Two magistrates could send a person to prison for up to three months, without a jury.
The second Act, of 1800, forbade employers to combine as well, and hardly any was ever prosecuted for it. Unions went underground and called themselves friendly societies. Parliament repealed the law in 1824, after a committee heard that it had set the classes against each other.
~ France had banned workers' associations in the Le Chapelier law of 1791 and kept the ban until 1884. Colonies and young industrial states did the same, and judges in the United States treated strikes as conspiracies. The freedom to organise was won against these laws one country at a time, and ILO Conventions 87 and 98, also here, made it international in 1948 and 1949. It is still a crime in some, and employers who agree on wages are still seldom charged.
+ William Pitt the Younger | Prime Minister; brought in the Act


## The Cultivation System (Java)

grip_entries.txt:

@ The Cultivation System (Java)
Villages had to plant a fifth of their land with sugar, coffee or indigo for the state, at a price that it set, and up to a third of the Dutch budget came from it. Famines followed in the 1840s. A novel by an official, Max Havelaar, helped to end it in 1870. Contract farming with one buyer, who also lends the seed, can work the same way when the price is set after planting. Four points make the difference: a written price, a second buyer, a fair scale and the right to refuse. Nucleus estates for palm oil in Indonesia owe a fifth of their area to smallholders, and that number is checked too seldom.

round8_b.txt:

@ The Cultivation System (Java) | pr | S | 1830 | Bogor | Indonesia | 106.7977,-6.5980 | BD | 3 | wp=Cultivation System
Johannes van den Bosch, the new governor-general of the Dutch East Indies, ordered the villages of Java in 1830 to set aside a fifth of their land for coffee, sugar or indigo, or to work 66 days a year on government fields. They would be freed from the land tax in return, he said, and everybody would gain.
In practice much more than a fifth was taken and the tax was often collected as well. Officials were paid a share of the harvest. Rice fields went over to sugar, and in the 1840s famine killed hundreds of thousands. At its height the system brought in half of the income of the Dutch state, which used it to pay its debts, build railways and compensate slave owners.
~ A former official described it in the novel Max Havelaar in 1860, and the scandal helped to end it. It was replaced in 1870 by the Agrarian Law and a decree that declared all land without a proven title to belong to the state and leased it to private companies for 75 years. Indonesia's forestry law and Papua's plantations still rest on that reasoning. Belgium's king studied the Dutch accounts with admiration before he founded his own colony.
+ Johannes van den Bosch | Governor-General of the Dutch East Indies; introduced the system | 106.7977,-6.5980 | the governor-general's palace, Bogor | Dutch officer and reformer who had founded farm colonies for the poor at home. In Java he used villages as a source of export crops, and was made a count for the profits.


## The Delaware holding company exemption

```python

I("tx", 1, "S", 1984, "The Delaware holding company exemption", "1209 North Orange Street, Wilmington", "United States", "Corporation Trust Center",
  "Exempts from Delaware income tax a company whose only activity in the state is holding intangible assets such as trademarks and patents. The exemption is older, and Delaware broadened it in 1984.",
  "Delaware said the rule would bring company registrations and fees to the state.",
  "A company moves its brand to a Delaware subsidiary, pays that subsidiary royalties and deducts them from its taxable income in the states where it trades. The New York Times reported in 2012 that this had cut the taxes paid to other states by an estimated 9.5 billion dollars over ten years.",
  "D", wp="Delaware", ch="tax")

reach.txt:

@ The Delaware holding company exemption | 1
The benefit is taken from other American states, and no foreign country is involved. It is the same method that is used between nations, seen on a small scale and inside a single country. A place with few people offers to hold a company's brand name, charges a little for it, and its neighbours lose a great deal more than it gains.

grip_entries.txt:

@ The Delaware holding company exemption
A company's brand is owned by a firm in Wilmington that pays no tax there on royalties, and the shops in other states pay it and deduct the cost. States that tax a group as one unit, called combined reporting, have closed this, and 28 or so do. Maryland, Pennsylvania and a few others have argued about it for years. So in such a state the demand is a bill with that name, which usually comes with an official estimate. Accounts of store chains list the trademark company among their subsidiaries.

writeups_1.txt:

@ The Delaware holding company
Under section 1902(b)(8) of Delaware's tax code a company whose only activity there is to hold things such as trademarks and patents pays no income tax. The rule is an old one, broadened in 1984 under Governor Pete du Pont to bring in registrations and fees.

A business elsewhere moves its brand to a Delaware subsidiary, pays that subsidiary for the use of it, and deducts the payment from its taxable income in the states where it trades. The New York Times reported in 2012 that this had cut the taxes paid to other states by an estimated 9.5 billion dollars over ten years.


## The Double Irish

```python

I("tx", 1, "S", 1999, "The Double Irish", "Grand Canal Dock, Dublin", "Ireland", "Grand Canal Dock",
  "Irish law let a company registered in Ireland count as resident wherever it was managed. A group could register a subsidiary in Ireland, manage it from Bermuda, and pay tax on its profit in neither.",
  "Ireland said its tax rules were open to all companies and had brought employers to the country.",
  "Ireland closed the arrangement to new companies in 2015 and ended it in 2020, under pressure from the European Union and the United States. Filings reported by Reuters showed that in 2017 Google moved 19.9 billion euros through a Dutch company to Bermuda by this route.",
  "A", wp="Double Irish arrangement", ch="tax")

reach.txt:

@ The Double Irish | 3
Most of the largest American technology and drug companies used it or something close to it, and the tax was lost by every country where their customers lived. By one estimate Ireland alone receives more shifted profit than all the islands of the Caribbean. The scheme is closed, others replaced it, and the scandal it caused helped to bring about the OECD's project on profit shifting of 2013 and then the global minimum tax.

grip_entries.txt:

@ The Double Irish
The gap closed for new companies in 2015 and for all in 2020. Much of the money came home to Ireland with the patents, where buying a patent from oneself can be written off over years, a trick with the name Green Jersey. That explains why Ireland's national income looks far larger than its people's. The accounts of the Irish companies are at the register for 2.50 euros each. Apple paid its thirteen billion in full in 2024 and 2025, and how that money is spent is now an Irish debate in which anyone may speak.

writeups_1.txt:

@ The Double Irish
Under Irish law a company registered in Ireland could count as resident wherever it was managed. So a group could register a subsidiary in Dublin, manage it from Bermuda, and pay tax on its profit in neither place. The press named Feargal O'Rourke, a tax partner at the accounting firm PwC, as its architect. Ireland's answer was that its rules were open to all and had brought employers to the country.

Under pressure from the European Union and the United States, Finance Minister Michael Noonan closed the arrangement to new companies in 2015 and let the existing ones go on until 2020. Reuters reported from company filings that in 2017 Google moved 19.9 billion euros through a Dutch company to Bermuda in this way.


## The Greek loan agreement and its memorandum

```python

I("xb", 1, "T", 2010, "The Greek loan agreement and its memorandum", "Athens", "Greece", "Syntagma Square",
  "The terms of the 110 billion euro loan to Greece from the euro area and the International Monetary Fund in May 2010: cuts to wages, pensions and public spending and rises in tax, with no reduction of the debt owed to private banks.",
  "The lenders said Greece could repay in full, and forecast that the economy would shrink by about 5 per cent and return to growth in 2012.",
  "Output fell by about a quarter and unemployment reached 27 per cent. The Fund's review of its own programme in 2013 listed notable failures, said it had underestimated the damage the cuts would do, and said the delay in restructuring the debt had let private lenders leave at the public's expense. French and German banks held most of that debt in 2010.",
  "AB", wp="First Economic Adjustment Programme for Greece", ppl=[("Dominique Strauss-Kahn", "Managing Director of the International Monetary Fund; proposed the programme to its board"), ("George Papandreou", "Prime Minister of Greece; signed the memorandum")])

reach.txt:

@ The Greek loan agreement and its memorandum | 2
Ireland, Portugal and Cyprus signed memorandums of the same kind. In 2012 the countries that use the euro made the method permanent in the treaty on the European Stability Mechanism, which lends only under strict conditions, and their highest court approved it that year in Pringle v Ireland. It held in Ledra Advertising in 2016 that such a memorandum is not itself an act of European law, so that the rights in the Union's charter protect people against it only indirectly. A government can therefore be bound in every detail by a text that no court can easily strike down. It brought to a rich continent the structural adjustment loans that poorer ones had known since 1980.

grip_entries.txt:

@ The Greek loan agreement and its memorandum
Parliament passed hundreds of pages in a day, and the minimum wage was lowered for the young to below the poverty line. The European Committee of Social Rights found that several of the measures broke the Charter. Courts in Greece and Luxembourg mostly said that the lenders could not be sued, and the Ledra ruling of 2016 left a small opening: the Commission must still respect basic rights when it signs such a text. The debt runs until 2070, with a review in 2032, so the terms can be argued over again. The European Stability Mechanism publishes them.

writeups_2.txt:

@ The Greek loan agreement and its memorandum
Two documents governed Greece after May 2010. One was a loan agreement for 110 billion euros with its European partners and the International Monetary Fund. The other was a memorandum that Prime Minister George Papandreou's government signed and parliament passed as Law 3845. It listed what had to be done before each payment: cuts to wages, pensions and public spending, higher taxes, weaker collective bargaining, and no reduction of what was owed to private banks. Dominique Strauss-Kahn took the plan to the Fund's board. Greece could repay in full, the lenders said, and would be growing again in 2012.

Output fell by about a quarter and unemployment reached 27 per cent. French and German banks held much of the debt, and the delay in reducing it let private lenders leave at the public's expense. That last point is from the Fund's own review of 2013, which also admitted that it had underestimated the damage the cuts would do. In 2012 the committee that watches over the European Social Charter found that the pension cuts had broken it.


## The Groningen gas agreement (Netherlands)

round8_e.txt:

@ The Groningen gas agreement (Netherlands) | st | C | 1963 | Slochteren | Netherlands | 6.8050,53.2050 | C | 1 | https://nos.nl/artikel/2430488-innige-samenwerking-ministerie-en-nam-bij-gaswinning-blijkt-uit-geheime-notulen
One of the largest gas fields in the world was found under a farm at Slochteren in 1959. Four years later the economics minister, Jan Willem de Pous, settled how it would be run. The state joined Shell and Exxon in a partnership, the Maatschap Groningen, with decisions taken together and most of the income going to the treasury. The public would profit from its own gas, and for decades it did. Part of the agreement was kept secret from parliament and came out only many years later.
The state earned about 360 billion euros and was at the same table as the companies it was supposed to supervise. When the ground began to shake, the mining inspectorate advised in January 2013 to cut production as fast as possible. That year more gas was taken than before. Around a hundred thousand people live in houses that were damaged or declared unsafe. A parliamentary inquiry concluded in 2023 that their interests had been structurally ignored.
~ Profit sharing between state and company is often put forward as the fair way to use a natural resource, and the money in this case built much of the Dutch welfare state. It also shows what it does to the referee. The same conflict sits in the state oil companies of Norway, Nigeria and Brazil, and in every ministry whose budget depends on the thing it licenses.
~ The field was closed by law in April 2024. Shell and ExxonMobil have gone to arbitration against the Dutch state over who pays for what, one case under the agreement of 2018 and two under the Energy Charter Treaty, and the government reports on their progress to parliament, in letters anyone can read. What residents gained came from three steps others can repeat. A court ruled in 2015 that a loss in the value of a house must be paid before it is sold, the law turned the burden of proof round so that damage counts as caused by the gas, and a separate public institute, the IMG, now pays the claims. Minutes of the partnership came out through requests under the open government law.
+ Jan Willem de Pous | economics minister of the Netherlands; made the agreement


## The Haitian independence debt (Ordinance of Charles X)

```python

I("xb", 1, "S", 1825, "The Haitian independence debt (Ordinance of Charles X)", "Port-au-Prince", "Haiti", "Port-au-Prince",
  "France recognised Haiti's independence on condition that Haiti pay 150 million francs, later reduced to 90 million, to compensate the former slave owners. The demand was delivered by warships.",
  "The French crown said the colonists had lost their property, meaning their plantations and the people they had enslaved.",
  "The people who had freed themselves were made to pay their former owners. Haiti borrowed from French banks to pay, and was still repaying related loans in 1947. The New York Times calculated in 2022 that the payments came to about 560 million dollars in today's money. In April 2025 the President of France acknowledged the injustice and set up a commission.",
  "A", wp="Haitian independence debt",
  ppl=[("Charles X of France", "King of France; issued the ordinance on 17 April 1825")])

reach.txt:

@ The Haitian independence debt (Ordinance of Charles X) | 3
It is the starkest example of a debt being used to take back with a contract what had been lost in war. Later cases are less extreme and run on the same lines: a weak country borrows on terms set by a strong one, and repaying comes before schools and hospitals. Haiti's history is now cited in the wider movement for reparations in the Caribbean and Africa.

grip_entries.txt:

@ The Haitian independence debt (Ordinance of Charles X)
Haiti paid for its own freedom until 1947, with loans from French and then American banks. In April 2025 France agreed to a commission of historians from both countries, and Haitian groups and the Caribbean states ask that it lead to repayment. Crédit Industriel et Commercial, one of the banks, belongs today to a French group that has promised an inquiry of its own. The documents are published. Anyone writing to a deputy or to the bank has the sums and dates at hand, which is rare in claims of this age.

writeups_1.txt:

@ The Haitian independence
The people of Haiti freed themselves from slavery and from France in 1804. In 1825 King Charles X of France sent warships with an ordinance. France would recognise their independence if they paid 150 million francs, later reduced to 90 million, to the people who had owned them. The colonists had lost their property, the crown held, meaning their plantations and the people they had enslaved.

Haiti borrowed from French banks to pay, and was still repaying related loans in 1947. The New York Times calculated in 2022 that the payments came to about 560 million dollars in today's money. In April 2025 the president of France acknowledged the injustice and set up a commission.


## The Inclosure Acts (England)

```python

I("pr", 0, "S", 1801, "The Inclosure Acts (England)", "London", "United Kingdom", "Palace of Westminster",
  "By about 4,000 Acts of Parliament, turned open fields and common land that villagers had shared into fenced private farms. The 1801 Act standardised the procedure.",
  "Landowners and agricultural writers said enclosed farms grew more food than open fields.",
  wp="Inclosure (Consolidation) Act 1801", g="Q")

reach.txt:

@ The Inclosure Acts (England) | 3
English enclosure was taken abroad by people who had seen it work at home. The idea that common land is wasted land went with settlers and officials to Ireland, India, Africa, North America and Australia, and the Native Lands Act in New Zealand, the Dawes Act and the Crown Lands Ordinances, all here, follow from it. Economists still use the story of the commons to argue for private ownership, although later research found that many commons were carefully managed.

grip_entries.txt:

@ The Inclosure Acts (England)
Over four thousand acts of Parliament took common land in two centuries. About three per cent of England is still common, and it cannot be fenced or built on without the minister's consent, under an act of 2006. Anyone may ask for lost commons or a village green to be registered after twenty years of use. Rights of way used for twenty years can be added to the map as well, and a deadline for old ones was lifted. Scotland goes further with a general right to roam and a right for communities to buy the land.

writeups_2.txt:

@ The Inclosure Acts
For centuries English villagers shared open fields and common land. About 4,000 Acts of Parliament turned those into fenced private farms, and the Act of 1801 made it easier. Landowners held that enclosed farms grew more food. Historians still argue over how much more, and over how many of the people who lost the commons were driven into the towns by it.


## The Indian indenture system

```python

I("wk", 1, "S", 1837, "The Indian indenture system", "Port Louis", "Mauritius", None,
  "Regulated the shipping of Indian workers to plantations abroad under five-year contracts, enforced with fines and prison.",
  "Officials and planters said this was free labour under a written contract, and nothing like the slavery it replaced.",
  "A worker who left or refused work could be jailed, many could not read what they had signed, and the government of India itself suspended the traffic in 1839 and ended it in 1917.",
  "AB", wp="Indian indenture system", ll=[57.5031, -20.1586],
  ppl=[("John Gladstone", "Owner of sugar estates in British Guiana; asked for Indian workers in 1836"), ("Lord Hardinge", "Viceroy of India; accepted in 1916 that the system had to end")])

reach.txt:

@ The Indian indenture system | 3
French and Dutch colonies recruited in India under the same system, and Chinese and Pacific workers were shipped under similar contracts. It made the sugar, tea and rubber trades possible after slavery, and the populations of Mauritius, Fiji, Guyana, Trinidad and Suriname descend in large part from it. Its central idea, a contract that makes leaving your employer an offence, is still at work in the Gulf and in the temporary work permits of richer countries.

grip_entries.txt:

@ The Indian indenture system
After slavery ended more than two million people signed for five or ten years in the cane, with prison for leaving. The ships' registers, with names, villages and pictures, are kept in Mauritius, Suriname, Trinidad and Durban, and descendants can search many without charge. Today's recruitment for the Gulf has the same parts: a debt, a contract seen on arrival and a penalty for leaving. The ILO's fair recruitment principles say that the employer pays all costs, and a country that sends workers can put that in its agreement with the one that receives them.

writeups_3.txt:

@ The Indian indenture system
When slavery ended in the British colonies, the planters looked for other workers. John Gladstone, who owned sugar estates in British Guiana, wrote to a firm in Calcutta in 1836 to ask for Indians. The rules made by the East India Company's government the next year allowed them to be shipped abroad under contracts of five years. Officials called this free labour, entered into by agreement.

A worker who left the estate, or refused to work, could be fined or jailed. Many had put a thumbprint to a paper they could not read, and on some early voyages more than one in six died. The government in India stopped the traffic in 1839 after reports of abuse, and allowed it again within three years. About 1.6 million people were sent. Lord Hardinge, the viceroy, accepted in 1916 that the system had to end, and it was stopped the year after.


## The Irish bank guarantee

```python

I("ma", 1, "S", 2008, "The Irish bank guarantee", "Dublin", "Ireland", "Government Buildings",
  "Overnight on 29 September 2008 the Irish government guaranteed about 440 billion euros of the debts of six Irish banks, more than twice the country's yearly output.",
  "The government said the banks were sound and were short only of cash because of the panic abroad, so the guarantee would never be called on.",
  "The banks were insolvent. Rescuing them cost the state about 64 billion euros, and in 2010 Ireland had to take a loan from the European Union and the International Monetary Fund with spending cuts attached. A commission of inquiry reported in 2011 that the government had decided without the information it needed. The banks' senior bondholders were repaid in full.",
  "B", wp="Credit Institutions (Financial Support) Act 2008", ppl=[("Brian Cowen", "Taoiseach; decided on the guarantee"), ("Brian Lenihan Jnr", "Minister for Finance; announced it and brought the Act through the Dáil")])

reach.txt:

@ The Irish bank guarantee | 2
Within weeks most European governments had given guarantees of their own, some of them because deposits were flowing to Ireland. Governments across the world then put trillions behind their banks. Ireland shows the pattern at its most extreme. The profits of the good years had been private, and the losses were given to taxpayers who had never been asked, along with cuts to the services they used.

grip_entries.txt:

@ The Irish bank guarantee
One night's promise covered 440 billion euros, and the state ended by paying about 40 billion net, which each household has carried in taxes and cuts. Lenders who had bought the banks' riskiest bonds were paid in full at the wish of the European Central Bank. Since 2016 the Union's rules say that owners and lenders lose first, up to 8 per cent of the balance sheet, before the public pays. Governments look for ways round that in each crisis, and quoting the percentage is the answer. An inquiry of the parliament in 2016 has the documents.

writeups_2.txt:

@ The Irish bank guarantee
In one night in September 2008 the Irish government guaranteed about 440 billion euros of the debts of six banks, more than twice what the country produced in a year. Brian Cowen, the Taoiseach, took the decision and Brian Lenihan Jnr, the finance minister, brought it into law. The banks were sound, they believed, and only short of cash in the panic, so the guarantee would never be called on.

The banks were insolvent. Rescuing them cost the public about 64 billion euros, and in 2010 Ireland had to borrow from the European Union and the International Monetary Fund, with spending cuts attached. A commission later found that the government had decided without the information it needed. The banks' senior lenders were repaid in full.


## The Multi Fibre Arrangement (quotas on clothes)

grip_entries.txt:

@ The Multi Fibre Arrangement (quotas on clothes)
From 1974 to 2004 rich countries could limit clothes from poor ones, country by country, though trade was meant to be free. Factories moved to where a quota was still open, which is how Bangladesh, Lesotho and Cambodia got theirs. When it ended, China took half the market, and wages were pressed elsewhere. Duties on clothes are still three or four times those on other goods, and the American ones of 2025 hit Bangladesh, Sri Lanka and Lesotho. So who sews a shirt depends on a tariff. Preferences with conditions on unions have improved wages, as in Cambodia's first agreement of 1999. Unions can ask for that link in the next one.

round8_d.txt:

@ The Multi Fibre Arrangement (quotas on clothes) | xb | T | 1974 | Geneva | Switzerland | Centre William Rappard | C | 3 | wp=Multi Fibre Arrangement
Cotton goods from Japan and Hong Kong were putting mills in Europe and America out of work. A short-term arrangement in 1961 allowed limits on them, and it was followed by a long-term one. In 1974 this treaty extended the limits to wool and synthetic fibres as well. Industries needed time to adjust, said the governments, and Olivier Long, the head of the trade organisation, oversaw the talks.
The time to adjust lasted until 2005. Free trade was preached for everything in which rich countries were strong and suspended for what poor ones could sell. The quotas are estimated to have cost developing countries tens of billions of dollars a year, and each job they saved cost shoppers several times its wage.
~ It shaped where clothes are made. Companies chased unused quotas from country to country, which is how factories came to Bangladesh, Cambodia, Mauritius and Lesotho. When it ended, many lost them to China within a year. The system had taught the trade to move on quickly, and that is still how it treats a country where wages go up.
+ Olivier Long | Director-general of the trade organisation GATT; oversaw the talks | Centre William Rappard | the Centre William Rappard, Geneva | Swiss diplomat who headed the GATT from 1968 to 1980. He had earlier carried messages in secret between France and the Algerian independence movement, which led to peace in 1962.


## The Permanent Settlement of Bengal

grip_entries.txt:

@ The Permanent Settlement of Bengal
In 1793 tax collectors were made owners, and the sum they owed was fixed for ever, while that which they took from peasants was not. Bengal abolished it in the 1950s, and West Bengal registered over a million sharecroppers from 1978, who cannot be put out and keep three quarters of the harvest. That register, called Barga, was done by going to the village in the evening with an officer, and it is a model of how to make a right on paper real. Similar middlemen are made today when a state gives one firm the right to buy, tax or collect for a whole district. The question then is what the firm may charge.

round8_b.txt:

@ The Permanent Settlement of Bengal | pr | S | 1793 | Kolkata | India | 88.3474,22.5673 | BD | 3 | wp=Permanent Settlement
The East India Company needed a steady income from Bengal. Lord Cornwallis, its governor-general, fixed the land tax for ever in 1793 and made the tax collectors, the zamindars, owners of the land they had collected from. An owner with a secure title would improve the land, he believed, as landlords did in England.
Those who farmed it became tenants who could be evicted. Few landlords improved anything. Many sold out to merchants in Calcutta, and layers of middlemen grew up between the field and the tax office, each taking a part. The tax had to be paid in famine years too.
~ It is one of the first times that a government turned the use of land into property by decree, for millions of people at once, in order to collect revenue. The British tried other systems elsewhere in India with similar results for the peasants, and the idea that a title makes people invest is still the reason given for land registration. East Bengal ended it in an Act of 1950 and West Bengal in Acts of 1953 and 1955.
+ Lord Cornwallis | Governor-General of Bengal; made the settlement | 88.3474,22.5673 | Government House, Kolkata | British general who surrendered at Yorktown in 1781, and Governor-General in India from 1786 to 1793. He reformed the courts and the tax system there, and barred Indians from the higher posts.


## The Red Line Agreement (one cartel for the oil of the Middle East)

grip_entries.txt:

@ The Red Line Agreement (one cartel for the oil of the Middle East)
Four groups drew a line in red round the old Ottoman lands and promised not to look for oil there alone, so that no one would raise the price by competing. It ended in 1948. Agreements like it are illegal now between companies and allowed between states. What is worth copying is the evidence: an American Senate report of 1952 laid out the whole cartel from company papers, and is online. When all companies in a country offer the same low terms, or only one turns up at an auction, a parliament can ask each in writing whether they have an agreement on the area.

round8_a.txt:

@ The Red Line Agreement (one cartel for the oil of the Middle East) | ma | T | 1928 | Ostend | Belgium | 2.9200,51.2300 | D | 3 | wp=Red Line Agreement
The great Western oil companies met at Ostend in July 1928 and agreed that none of them would look for oil on its own anywhere in the former Ottoman Empire. They would act only together, through a company in which they held fixed shares. Calouste Gulbenkian, the Armenian dealer who kept five per cent, is said to have drawn the boundary on the map with a red pencil. Competition would be wasteful, the companies held, and would flood the market.
The countries inside the line were not asked. Iraq wanted its oil produced faster and had to wait, because some partners had plenty elsewhere.
~ A few weeks later the heads of Shell, Anglo-Persian and Standard Oil of New Jersey met at a Scottish castle and agreed to keep their shares of the world market as they were. Seven companies ran the trade in oil on those lines until the 1970s. It was a private contract with the force of law between its members, and it was given up in 1948, when the American partners' lawyers concluded that it broke the Sherman Act. The agreement explains both the founding of OPEC and why borders and regimes in the region mattered so much to companies in London, Paris and New York.
+ Calouste Gulbenkian | Oil dealer; brokered the agreement and kept five per cent | 2.2950,48.8690 | his house on the avenue d'Iéna, Paris | Armenian dealer born in Istanbul, who put together the first company for Iraq's oil and never gave up his five per cent. It made him one of the richest people in the world. His collection and most of his fortune went to a foundation in Lisbon.


## The Texas divisional merger

```python

I("li", 1, "S", 1989, "The Texas divisional merger", "Austin, Texas", "United States", "Texas State Capitol",
  "Lets a Texas company divide itself into two or more new companies and choose which of them receives its debts.",
  "Texas said the provision gives businesses flexibility to reorganise without transferring each asset one at a time.",
  "The provision is now used to put injury claims into a new company and place only that company in bankruptcy. A federal appeals court threw out Johnson & Johnson's first attempt in 2023 because the new company, backed by its parent, was not in financial distress. The statute itself is unchanged.",
  "C", wp="Texas two-step bankruptcy", ch="shield",
  ppl=[("Thomas L. Ambro", "Judge of the United States Court of Appeals for the Third Circuit; wrote the 2023 opinion that rejected the first Johnson & Johnson filing"),
       ("Christopher M. Lopez", "United States bankruptcy judge in Houston; rejected the third filing on 31 March 2025")])

reach.txt:

@ The Texas divisional merger | 1
The device works only in American courts, where Arizona, Pennsylvania and, for some kinds of company, Delaware have a merger law of the same kind. Its reach comes from who has used it. Large companies have put the claims of hundreds of thousands of people harmed by asbestos and talc into it, including the American arm of a French building materials group. It is the plainest case on this map of the separate company being used as a container for injured people.

grip_entries.txt:

@ The Texas divisional merger
A company splits in two under Texas law, puts the claims of the sick in one half and the business in the other, and then lets the first go bankrupt, the Texas two-step. Judges have since thrown out all three attempts by Johnson & Johnson over its powder, the last in March 2025, because the company was not in financial distress. So a claimant's lawyers should contest the bankruptcy itself, early. Bills in Congress would forbid the manoeuvre.

writeups_1.txt:

@ The Texas divisional merger
Texas lets a company split itself into two or more new companies and choose which of them receives its debts. The provision dates from 1989 and was offered as a convenience, a way to reorganise a business without transferring each asset one at a time.

It is now used to put injury claims into a new company and send only that company into bankruptcy. Johnson & Johnson did it in 2021 with the claims of people who said its talc powder gave them cancer. Judge Thomas L. Ambro of the federal appeals court in Philadelphia threw the attempt out in 2023, because the new company was backed by its parent's wealth and was in no financial distress. In March 2025 a bankruptcy judge in Houston, Christopher M. Lopez, rejected the company's third try. The Texas statute has not changed.


## The Treuhand Act (the sale of East Germany's companies)

round8_e.txt:

@ The Treuhand Act (the sale of East Germany's companies) | ma | S | 1990 | Berlin | Germany | 13.3845,52.5080 | B | 1 | https://www.bpb.de/shop/zeitschriften/apuz/archiv/537119/treuhandanstalt-bilanz-und-perspektiven/
In June 1990 the last East German parliament, under the prime minister Lothar de Maizière, passed a law to turn every state company into a private one. About 8,500 firms with four million workers were handed to one agency, the Treuhandanstalt. Selling quickly was the best way of making firms sound, the agency held, and the proceeds were expected to pay for the change.
Most went to West German buyers, some of whom wanted a competitor closed. Of the four million jobs about one and a half million were promised to remain. The agency ended with a loss of around 270 billion marks where a profit had been forecast. East Germans ended up owning very little of what had been counted as the people's property.
~ It was the quickest and largest sale of a state economy at the time, and officials from Russia, Poland and the Czech Republic studied it while choosing vouchers and other methods. Every country that sells state companies has to settle who may buy, at what price and with which duties to keep people on. The agency wrote promises of jobs and investment into its contracts with a penalty for each breach, and buyers often got out of them by renegotiating.
~ Those contract promises are the useful lesson, because a sale can include a penalty that is really collected for each job lost, a right to buy the company back and a duty to publish. Anyone facing a privatisation can ask for all three while the terms are still open. The agency's files are being opened year by year at the German Federal Archives, after a thirty-year closure, and former workers are using them to find out why their plant was shut.
+ Lothar de Maizière | last prime minister of East Germany; his government brought in the act


## The Yawata Steel case (Japan, gifts by companies to parties)

round8_e.txt:

@ The Yawata Steel case (Japan, gifts by companies to parties) | po | R | 1970 | Tokyo | Japan | 139.7434,35.6802 | Q | 1 | https://www.ritsumei.ac.jp/acd/cg/law/lex/00-34/nakajima.htm
In 1960 Yawata Steel gave 3.5 million yen to the governing Liberal Democratic Party. A shareholder who was also a lawyer sued the directors, because a steel company exists to make steel. Japan's Supreme Court ruled against him in June 1970 with all its justices sitting. A company is a real part of society, it said, and like a natural person it is free to support a party or oppose one.
~ That came six years before Buckley v. Valeo and forty before Citizens United, and it goes further than the American cases did at the time, because it covers money given straight to a party. Companies cannot vote, and the judgment gave them what is often worth more. Scholars in Japan have argued about it since. Gifts to individual politicians were later forbidden, and gifts to parties and their local branches are still allowed.
~ What a novice should know is that a local branch is often run by one politician, so the ban on gifts to a person is easy to get round. The Political Funds Control Act requires yearly reports, which the internal affairs ministry and the prefectures publish every November, and they show which company gave what to which branch. Shareholders can still ask about such gifts at the annual meeting, and holders of 300 votes for six months can put a resolution there. Proposals to ban company gifts to parties have been before the Diet since the scandal over hidden party funds in 2023.


## The decrees that kept the Ilva steelworks open (Italy)

round8_e.txt:

@ The decrees that kept the Ilva steelworks open (Italy) | en | S | 2012 | Taranto | Italy | 17.2000,40.5000 | A | 1 | https://giurcost.org/decisioni/2018/0058s-18.html
In July 2012 a judge in Taranto ordered the furnaces of Europe's largest steelworks to be seized, because dust and dioxin from it were making the city ill. In December the government of Mario Monti passed a decree, number 207, under which a works of strategic national interest may go on producing for up to three years even while it is under seizure. Twelve thousand jobs and much of Italy's steel hung on it, and his environment minister, Corrado Clini, said a plan of improvements would do more for health than closure.
The Constitutional Court accepted this in 2013 as a balance between health and work. More decrees followed, well over a dozen in all, and some protected the managers from prosecution. One of 2015 was struck down in 2018, after a worker had been killed at a furnace, because it gave no weight to life and safety at all. In 2019 the European Court of Human Rights found that Italy had violated the rights of the people of Taranto.
~ Governments everywhere are asked to choose between a polluting works and the town that lives on it. Italy's answer was to make the company an exception by statute, each time for a short while. The European Union's own deadlines for cleaner steel were met in the same way, by extension.
~ The two Italian rulings together give a test that can be used: production may go on only if each delay is tied to measures with dates, and if they are missed the protection ends. In June 2024 the Court of Justice in Luxembourg, in case C-626/22 brought by parents in Taranto, added that health effects must be assessed before a permit under the Industrial Emissions Directive is renewed, and that a works which is a serious danger must be suspended. Residents near any large plant in the Union can cite that judgment in their own courts.
+ Mario Monti | Prime Minister of Italy; his government issued Decree-Law 207 | 12.4798,41.9013 | Palazzo Chigi, Rome | Economist, European commissioner for competition and Prime Minister of Italy from 2011 to 2013, at the head of a government of experts.
+ Corrado Clini | environment minister; defended the decree | 12.4798,41.9013 | Palazzo Chigi, Rome | Environment minister of Italy from 2011 to 2013, before that the ministry's director for many years.


## The loans-for-shares decree (Russia)

```python

I("st", 1, "S", 1995, "The loans-for-shares decree (Russia)", "Moscow", "Russia", "Kremlin",
  "Had the Russian state borrow from a few private banks against its shares in the largest oil and metals companies. When it did not repay, as expected, the banks kept the shares.",
  "The government said the budget needed money urgently and that the banks had bid for the right to lend.",
  "The auctions were run by the banks that won them, and rival bids were disqualified. A controlling stake in Norilsk Nickel went for about 170 million dollars and 78 per cent of Yukos for about 310 million. Within a few years those stakes were worth billions. The official who ran privatisation said later that the aim had been to keep the Communists from returning to power.",
  "B", wp="Loans for shares scheme", big=1, ppl=[("Boris Yeltsin", "President of Russia; signed Decree 889 on 31 August 1995"), ("Vladimir Potanin", "Head of Onexim Bank; proposed the scheme to the cabinet, and his bank won Norilsk Nickel"), ("Anatoly Chubais", "Deputy prime minister in charge of privatisation; carried the scheme out")])

reach.txt:

@ The loans-for-shares decree (Russia) | 2
It was the boldest of a great number of sales across the former Soviet bloc, where about a third of the world's land area changed its economic system in ten years with advice from Western banks and institutions. The fortunes made then moved to London, Cyprus and Switzerland through British Virgin Islands companies, Swiss bank secrecy and shelf companies from the British register, all on this map. The anger it left behind helped to bring a stronger and less democratic state to power.

grip_entries.txt:

@ The loans-for-shares decree (Russia)
Shares in the best oil and metal companies went to a few bankers as security for loans that the state was never going to repay, in auctions run by the same bankers. They kept them. Russia's audit office wrote a report in 2004 that gives the prices. Some of the fortunes went to London, Cyprus and Monaco and came under sanctions in 2022, and the trusts that hold them are described in those decisions. Wherever a state borrows against shares, the warning signs are the same: an auctioneer who bids, a short notice and a minister who changes sides.

writeups_2.txt:

@ The loans-for-shares
In 1995 the Russian government was short of money. The banker Vladimir Potanin proposed that private banks lend to it and hold its shares in the largest oil and metals companies as security. Boris Yeltsin signed the decree and Anatoly Chubais carried it out. When the state did not repay, as everyone expected, the banks kept the shares.

The auctions were run by the banks that won them, and rival bids were disqualified. A controlling stake in Norilsk Nickel went for about 170 million dollars and 78 per cent of the oil company Yukos for about 310 million. Within a few years they were worth billions. Chubais later said that the aim had been to keep the Communists from returning to power.


## The mita of Potosí (ordinances of Viceroy Toledo)

grip_entries.txt:

@ The mita of Potosí (ordinances of Viceroy Toledo)
One man in seven from the villages had to go to the silver mine each year, for a wage on which nobody could live. A viceroy regulated it in 1573, and it lasted until 1812. The mountain is still dug by cooperatives, in which boys work, and its top is sinking. The law required a wage, hours and a limit, and all were broken with the knowledge of officials, which is the lesson: a rule without a complaint by the worker is an excuse. Bolivia's silver goes to the same world market. Groups there help with health papers for lung disease, and widows can claim a pension if the cooperative has paid in.

round8_c.txt:

@ The mita of Potosí (ordinances of Viceroy Toledo) | wk | S | 1573 | Potosí | Bolivia | -65.7531,-19.5836 | D | 3 | wp=Francisco de Toledo
The silver mountain at Potosí needed workers, and few came freely. Francisco de Toledo, the viceroy of Peru, ordered some 150 districts of the Andes in 1573 to send a seventh of their men each year. The Inca had had a duty of the same name to work for the state. He argued that the Crown could not live without silver and that idleness was bad for the people.
They walked for weeks with their families, carried ore up ladders by candlelight and breathed the dust and the mercury. The pay did not cover their food. Villages emptied as men fled the draft, and those who stayed had to supply the same number. It lasted until 1812.
~ The silver paid for Spain's wars, set off a century of rising prices in Europe and bought silk and porcelain in China, and it has been called the first world economy. Economists have found that the districts that had to send men are still poorer than their neighbours across the old line. Colonial governments in Africa later copied the method of drafting labour by district for mines and railways.
+ Francisco de Toledo | Viceroy of Peru; ordered the draft | -77.0300,-12.0453 | the viceroy's palace, Lima | Spanish nobleman and viceroy of Peru from 1569 to 1581. He moved more than a million people into new towns where they could be taxed, and had the last Inca ruler, Túpac Amaru, beheaded in Cusco.


## The offshore regime (Tunisia, Law 72-38)

round8_e.txt:

@ The offshore regime (Tunisia, Law 72-38) | tx | S | 1972 | Tunis | Tunisia | 10.1690,36.7975 | B | 2 | https://managers-tn.com/2025/03/11/flashback-loi-72-ombre-et-lumiere-de-ce-modele
A factory in Tunisia can be offshore without leaving the country. Under the law of April 1972, brought in by the prime minister Hédi Nouira, a company that makes goods for export paid no tax on its profit for ten years and little for the next ten, and could take its money out in foreign currency. Jobs and the skills of modern industry were supposed to come with it.
The jobs came, above all for women who sew clothes for French, Italian and German firms. The skills mostly did not, because cloth, designs and customers stayed abroad. A company called offshore buys little from the one next door. In 2022 more than 34,000 firms had this status and two thirds of exports came from them, while ordinary companies paid a higher tax.
~ Shannon in Ireland and the maquiladoras of Mexico worked the same way, and Morocco, Egypt and Jordan followed with regimes of their own. Europe gained a workshop two days away by lorry. After fifty years Tunisia can hardly tax these firms, because the fabric could be sent to Morocco next month.
~ The difference in tax has been shrinking: offshore firms began to pay 10 per cent in 2014, and reforms since then have brought the two rates closer. What remains is the dependence on a few buyers. Agreements that the union federation UGTT signs for the textile sector apply to offshore firms as well, and the labour inspectorate has the right to enter them. Brands from France and Germany have a legal duty to watch these suppliers, under the French law of 2017 and the German one of 2021, so a documented complaint from one workshop can be sent to the buyer and its regulator together. The Tunisian group FTDES publishes studies of the workshops of Monastir.
+ Hédi Nouira | Prime Minister of Tunisia; his government brought in the law | 10.1690,36.7975 | Government palace, Tunis | Banker and politician, founder of Tunisia's central bank and prime minister from 1970 to 1980. He turned the country from state cooperatives to private and foreign investment.


## The rule of capture for groundwater (Houston & Texas Central Railway v. East)

```python

I("pr", 1, "R", 1904, "The rule of capture for groundwater (Houston & Texas Central Railway v. East)", "Denison", "United States", "Denison, Texas",
  "Lets a landowner in Texas pump as much groundwater as the pump can lift, even if the neighbours' wells run dry, with no liability to them.",
  "The court said the movement of water underground was so secret and hidden that no court could make rules about it.",
  "Hydrologists have been able to map aquifers and measure the effect of one well on another for most of a century. The Texas Supreme Court kept the rule in 1999 in a case over a bottled-water plant, while saying it was open to the legislature to change it. The Ogallala aquifer under the Texas Panhandle has lost a large share of its water to pumping.",
  "B", wp="Rule of capture")

reach.txt:

@ The rule of capture for groundwater (Houston & Texas Central Railway v. East) | 1
The rule came from an English case of 1843, Acton v Blundell, and nearly every other American state has dropped it. Texas is the exception that remains. The problem is worldwide, since water under the ground is unregulated or barely regulated in India, Mexico, Iran and much of Africa, and wells run dry there for the same reason. Whoever can pay for the deepest pump takes what the others were relying on.

grip_entries.txt:

@ The rule of capture for groundwater (Houston & Texas Central Railway v. East)
Whoever pumps first owns the water, even if the neighbour's well runs dry. In Texas the exception is waste or malice, and the real limits come from about a hundred local districts, whose boards are elected with few votes and whose meetings are open. That is the place to speak on a permit for a bottler or a pipeline. In large parts of the state there is no district. Arizona and others regulate some basins. The ruling of 1904 called the movement of water secret and occult, and a survey can now show it, a point made in every reform.

writeups_2.txt:

@ The rule of capture for groundwater
In 1904 a railroad's well at Denison, Texas, drained the well of a neighbour. Justice Frank A. Williams held that the neighbour had no claim. The movement of water underground was so secret and hidden, the court reasoned, that no one could make rules about it. A landowner in Texas may still pump as much as the pump can lift, even if every well nearby runs dry.

Hydrologists have been able to map aquifers and measure the effect of one well on another for most of a century. The Texas Supreme Court kept the rule in 1999, in a case about a bottled-water plant, and left any change to the legislature. The Ogallala aquifer under the Texas Panhandle has lost a large share of its water.


## The social welfare rule for political non-profits (Treasury Regulation 1.501(c)(4)-1)

```python

I("po", 1, "S", 1959, "The social welfare rule for political non-profits (Treasury Regulation 1.501(c)(4)-1)", "Internal Revenue Service, Washington, DC", "United States", "Internal Revenue Service Building",
  "Lets a tax-exempt social welfare organisation spend on elections without naming its donors, provided politics is not its primary activity.",
  "The tax agency said in 1959 that an organisation meets the test if it is primarily engaged in promoting the common good.",
  "The statute says such an organisation must be operated exclusively for the promotion of social welfare. The regulation reads exclusively as primarily. The gap between the two words is the legal basis of dark money, groups that spend on elections and are not required to say who paid.",
  "C", wp="501(c)(4)", ch="money")

reach.txt:

@ The social welfare rule for political non-profits (Treasury Regulation 1.501(c)(4)-1) | 1
The regulation is purely American. What passes through it is not, since groups of this kind have paid for campaigns against climate treaties, health rules and taxes that affect other countries. It shows how much can turn on a single word changed by an official. No vote was taken, and Congress has for years put a line in its spending laws to stop the tax agency from correcting it.

grip_entries.txt:

@ The social welfare rule for political non-profits (Treasury Regulation 1.501(c)(4)-1)
The statute says exclusively for social welfare, and a regulation of 1959 turned that into primarily, so almost half of the money may go to politics with no donor named. Congress has forbidden the tax office year after year to change it, in a line of the budget. A complaint can be made on form 13909. The yearly return, form 990, is public and shows the total, the directors and the grants to other groups, which is how chains of such groups are traced. Some states, California and Arizona among them, ask for the real donors.

writeups_1.txt:

@ The social welfare rule
American law exempts a group from tax if it is operated exclusively for the promotion of social welfare. In June 1959 the Commissioner of Internal Revenue, Dana Latham, signed a regulation that reads exclusively as primarily. A group passes if the common good is its main purpose, and it may spend on elections with the rest.

It does not have to name its donors. The gap between those two words is the legal basis of dark money.


## The voucher privatisation decree (Russia)

grip_entries.txt:

@ The voucher privatisation decree (Russia)
Each citizen got a paper worth a share in the country's companies, and most sold it for little or put it into a fund that vanished. A few people collected them. By 1996 over 70 per cent of firms were private, and men's life expectancy had fallen by six years, for several reasons. Poland went slower and did better. If a country plans to give out shares, four things protect people: they cannot be sold for some years, the funds are supervised, an auction is open and the largest companies are kept out. In the Czech Republic the courts looked into the emptied funds for decades. Mongolia gave shares of a coal mine in 2011, with a mixed result.

round8_d.txt:

@ The voucher privatisation decree (Russia) | st | S | 1992 | Moscow | Russia | White House (Moscow) | B | 3 | wp=Privatization in Russia
Every Russian received a slip of paper worth 10,000 roubles in the autumn of 1992, to exchange for shares in the country's factories. Boris Yeltsin had ordered it by Decree 914, and Anatoly Chubais, who ran it, promised that each would one day be worth two Volga cars. Turning citizens into owners quickly would make it impossible to go back to communism, they argued.
Prices rose twenty-five times that year, and wages went unpaid. Many people sold their slip for a few bottles of vodka, or gave it to funds that vanished. Two thirds of firms ended up with their own managers, who owned them cheaply and often sold what they could. National income fell by about 40 per cent in the decade and men's life expectancy by six years.
~ The Czech lands had gone first, and Poland, Ukraine, Kazakhstan, Mongolia and others did it in their own ways, advised by the same foreign experts. About 15,000 firms with most of Russia's industrial workers changed hands within two years. It was the largest transfer of property by law in modern times, and it prepared the ground for the loans-for-shares decree, also on this map.
+ Boris Yeltsin | President of Russia; ordered the programme by decree in August 1992
+ Anatoly Chubais | Head of the state property committee; designed and ran the programme


## Thirteenth Amendment, punishment clause

```python

I("wk", 1, "C", 1865, "Thirteenth Amendment, punishment clause", "Louisiana State Penitentiary, Angola", "United States", "Louisiana State Penitentiary",
  "Abolished slavery and involuntary servitude, except as a punishment for crime. People in prison can be made to work for little or no pay.",
  "The wording was taken from the Northwest Ordinance of 1787. Its authors said hard labour was an accepted part of a criminal sentence.",
  "Southern states used the clause within months, arresting freed people under new vagrancy laws and leasing them to plantations and mines. A 2022 study found prison workers in the United States paid an average of 13 to 52 cents an hour. Since 2018 voters in eight states have removed the exception from their own constitutions.",
  "C", wp="Thirteenth Amendment to the United States Constitution", big=1, ch="claim",
  ppl=[("Lyman Trumbull", "Senator for Illinois; chairman of the Judiciary Committee that reported the text")])

reach.txt:

@ Thirteenth Amendment, punishment clause | 2
The United States holds close to a fifth of the world's prisoners. Goods and services from their work enter the supply chains of well-known food and retail companies. Many other countries make prisoners work as well, and the Forced Labour Convention of 1930 contains an exception for it. This is the only such exception written into the sentence that abolished slavery.

grip_entries.txt:

@ Thirteenth Amendment, punishment clause
Some 800,000 prisoners work, many of them for cents or nothing, and refusing may cost them visits or parole. Colorado, Nebraska, Utah, Alabama, Tennessee, Oregon and Vermont have struck the exception out of their constitutions since 2018, and California's voters refused in 2024. Lawsuits in Alabama and Colorado test what the new words change. Companies that buy goods from prison industries are listed in state records, which can be asked for, and a federal programme requires normal wages for goods sold across state lines.

writeups_1.txt:

@ Thirteenth Amendment
The amendment that abolished slavery in 1865 allows involuntary servitude as a punishment for crime. Lyman Trumbull, who chaired the Senate committee that reported the text, had taken the wording from the Northwest Ordinance of 1787, and hard labour was then an accepted part of a sentence.

Southern states used the exception within months, arresting freed people under new vagrancy laws and leasing them to plantations and mines. Angola, the Louisiana state prison where people still work the fields, was once a plantation. A 2022 study found that prison workers in the United States were paid an average of 13 to 52 cents an hour. Since 2018 voters in eight states have taken the exception out of their own constitutions.


## Treaty of Nanking

```python

I("xb", 1, "T", 1842, "Treaty of Nanking", "Nanjing", "China", "Nanjing",
  "Ended the First Opium War. China ceded Hong Kong to Britain, opened five ports to British merchants, paid 21 million silver dollars and, in a supplement the next year, gave up the right to try British subjects or set its own tariffs.",
  "The British government said it was securing free trade and redress for its merchants, whose opium the Chinese authorities had seized and destroyed.",
  "The opium had been imported in breach of Chinese law. The treaty was the first of a series that other powers copied. Britain and the United States gave up their treaty rights in China in 1943, and Hong Kong was returned in 1997.",
  "AD", wp="Treaty of Nanking", ppl=[("Henry Pottinger", "British plenipotentiary; negotiated and signed the treaty"), ("Lord Palmerston", "Foreign Secretary; sent the expedition and set its demands")])

reach.txt:

@ Treaty of Nanking | 3
It was the first of the unequal treaties, and Siam in the Bowring Treaty of 1855, Japan in the treaties of 1858 and Korea in that of 1876 were made to sign similar ones. The central idea was that a country could be compelled to trade and could not set its own terms. Chinese governments still describe the century that followed as one of humiliation, and it affects how they see foreign demands on trade, courts and Hong Kong today.

grip_entries.txt:

@ Treaty of Nanking
China had to open five ports, give up Hong Kong, pay 21 million silver dollars and fix its duties at a low rate. Foreigners were not under its courts. The unequal treaties are why Chinese officials speak so much of sovereignty in trade talks today. Three things in them are met again and again: tariffs fixed by a treaty, a foreign court and an indemnity. In a modern agreement they are called binding, arbitration and compensation, and comparing them is a quick way to explain a trade deal at a public meeting.

writeups_2.txt:

@ Treaty of Nanking
British merchants sold opium in China against Chinese law. When officials seized and destroyed it in 1839, Lord Palmerston, the Foreign Secretary, sent a fleet. Henry Pottinger dictated the peace aboard a warship in 1842. China gave up Hong Kong, opened five ports, paid 21 million silver dollars and, the next year, lost the right to try British subjects or to set its own tariffs. Britain described this as free trade and redress for its merchants.

The Treaty of the Bogue of 1843 added the rights over courts. Other powers demanded the same, the United States and France in treaties of 1844. Britain and the United States gave up their treaty rights in China in 1943, and Hong Kong was returned in 1997.


## Troubled Asset Relief Program

grip_entries.txt:

@ Troubled Asset Relief Program
The state put 426 billion dollars into banks and car makers and got a little more back, and the help to people losing their homes reached about one in ten of those promised. Where a rescue is being prepared the terms can be asked for now: a share in the company, a limit on pay and dividends, jobs, and a fixed part for households. The American law had an inspector of its own, whose inquiries sent bankers to prison and whose reports are online. Airlines got such terms in 2020, with a ban on buying back shares, so there is a more recent model.

round8_a.txt:

@ Troubled Asset Relief Program | ma | S | 2008 | Washington | United States | Treasury Building (Washington, D.C.) | CD | 3 | wp=Troubled Asset Relief Program
In the autumn of 2008 the Treasury Secretary, Henry Paulson, asked Congress for 700 billion dollars to buy bad mortgages from banks. Credit was freezing, he said, and ordinary businesses would soon be unable to pay wages. George W. Bush signed the Act on 3 October. Within weeks the plan had changed, and the money went to buy shares in the banks themselves, with few conditions on bonuses or lending.
The Act also promised help to families losing their homes. About 46 billion dollars was set aside for that, and only a tenth of it had been spent four years later. Several million homes were repossessed. Most of the money lent to banks was paid back, and the officials who ran the programme say that it prevented a depression.
~ Britain's Banking (Special Provisions) Act, Germany's stabilisation fund law and the Irish bank guarantee, all of 2008, made similar rescues, and central banks lent far larger sums on the side. They were set up in days, while the relief for households that came with them was slow and small. What was learnt by every large bank in the world is that in a real emergency the rules about risk and loss will be suspended for it.
+ Henry Paulson | Secretary of the Treasury; proposed and ran the programme | Treasury Building (Washington, D.C.) | the Treasury, Washington, DC | Secretary of the Treasury from 2006 to 2009 and before that chief executive of Goldman Sachs, which was among the banks that received money. He has said that the decisions were unpopular and that the alternative was collapse.
+ George W. Bush | President; signed the Act on 3 October 2008


## Union Carbide v. Union of India (the Bhopal settlement)

```python

I("li", 1, "R", 1989, "Union Carbide v. Union of India (the Bhopal settlement)", "Bhopal, Madhya Pradesh", "India", "Bhopal",
  "Approved a payment of 470 million dollars by Union Carbide to end every civil claim arising from the gas leak.",
  "The Supreme Court of India said the victims had waited five years and needed relief at once, which a full trial would delay for many more.",
  "The sum was worked out on about 3,000 deaths and 102,000 injuries. By 2003 the government had paid claims for 15,310 deaths and 554,895 injuries out of the same money. The average paid to the family of someone killed was about 2,200 dollars.",
  "B", wp="Bhopal disaster", ch="shield",
  ppl=[("R. S. Pathak", "Chief Justice of India; presided over the bench that approved the settlement")])

reach.txt:

@ Union Carbide v. Union of India (the Bhopal settlement) | 3
Bhopal remains the worst industrial disaster on record, and its price became a measure of what a mass death abroad may cost a company. India answered with the Environment (Protection) Act of 1986 and, in the M.C. Mehta ruling on this map, the strictest liability rule of any large country. The United States answered with an Act of 1986 that makes factories tell their neighbours which chemicals they hold. Dow Chemical, which bought Union Carbide in 2001, has always said that the settlement closed the matter.

grip_entries.txt:

@ Union Carbide v. Union of India (the Bhopal settlement)
The sum divided by the number of victims came to about 500 dollars for a life's injury. India's Supreme Court refused in March 2023 to reopen it. What is still undone is the cleaning of the ground and water, and Dow Chemical, which bought Union Carbide in 2001, denies any duty. Waste was taken away for burning in 2025 on a court's order. The survivors' clinics, among them Sambhavna, hold medical records that the state never collected.

writeups_1.txt:

@ Union Carbide v. Union of India
Four years after the Bhopal gas leak nobody had been paid. In 1989 the Supreme Court of India, under Chief Justice R. S. Pathak, approved a payment of 470 million dollars by Union Carbide to end every civil claim. The victims had waited long enough, the court reasoned, and a full trial would keep them waiting for many more years.

The sum was worked out on about 3,000 deaths and 102,000 injuries. By 2003 the government had paid claims for 15,310 deaths and 554,895 injuries out of the same money. The average paid to the family of someone killed was about 2,200 dollars.


## Urgent expropriation (Turkey, Law 2942, article 27)

round8_e.txt:

@ Urgent expropriation (Turkey, Law 2942, article 27) | pr | S | 1983 | Akbelen forest, Milas | Turkiye | 27.8700,37.2000 | C | 1 | https://bianet.org/haber/danistay-akbelen-de-679-parselin-acele-kamulastirilmasi-hukuka-uygun-324575
A state normally has to value land, offer a price and hear objections before it takes any. Article 27 lets it skip that and take possession first, with a court fixing a deposit within seven days. It was written under the military government of Kenan Evren for national defence and for emergencies, when there is no time.
Since then it has been used for power plants, dams, mines, pipelines and building projects, by presidential decision, in many hundreds of cases. At the Akbelen forest near Milas the trees and olive groves of several villages were wanted for a coal mine that feeds two power stations. In April 2026 the Council of State halted the urgent taking of 679 plots there, and in October the same chamber dismissed the villagers' case by a majority. Energy supply was at stake and the old pit was running out, it said. The judges who dissented answered that nobody had shown what made it urgent.
~ Fast-track taking exists in most laws, and it becomes a tool of companies wherever a minister alone decides what is urgent. India's Land Acquisition Act of 1894 had such a clause in its section 17, and it was abused until the act of 2013 confined it to defence and disaster. Turkish contractors build on the same model abroad.
~ The decision is published in the Resmî Gazete, the official gazette, often with nothing but a list of plot numbers, and the time to sue is short, so villages have learned to check it. The case goes to the Council of State with a request to stay execution, separately from the local court that fixes the price. Taking the money in that local court does not in itself end the first case. At Akbelen some 96 cases were filed together, which brought a halt of half a year, and the villagers have said that they will go on. The dissent and the order of April are both in writing and can be cited in the next case. Lenders to the plants are another point of pressure, as most European banks have stopped financing coal.
+ Kenan Evren | head of state of Turkey when Law 2942 was passed in November 1983 | 32.8640,39.8860 | Çankaya, Ankara | General who led the coup of 1980 and was President of Turkey until 1989. The constitution of 1982 and many statutes still in force were written under military rule. He was convicted for the coup in 2014 and died in 2015.


## Wal-Mart Stores v. Dukes

```python

I("wk", 0, "R", 2011, "Wal-Mart Stores v. Dukes", "Pittsburg, California", "United States", "Pittsburg, California",
  "Refused to let about 1.5 million women who worked for Wal-Mart sue together over pay and promotion.",
  "The court said decisions made by thousands of local managers did not raise a single common question that one trial could answer.",
  wp="Wal-Mart Stores, Inc. v. Dukes")

reach.txt:

@ Wal-Mart Stores v. Dukes | 1
The ruling governs American federal courts, but the employer was the largest private one in the world. It made it much harder for the employees of any very large company to act together, since the more managers a company has, the less its workers are said to have in common. Size became a defence. Few other countries have allowed such claims at all.

grip_entries.txt:

@ Wal-Mart Stores v. Dukes
The judges said that a million and a half women had nothing in common because no written policy told managers to pay them less. Groups now sue for one region, one job or one practice, and some have won. Under a law of 2009 each unequal pay cheque starts the time limit again. Pay ranges must be printed in job advertisements in more than a dozen states, which gives the proof that was missing. Outside America, a European directive on pay transparency had to become national law by June 2026.

writeups_1.txt:

@ Wal-Mart Stores
About 1.5 million women who worked for Wal-Mart tried to sue together over pay and promotion. In 2011 the Supreme Court would not let them. Thousands of local managers had made the decisions, and the court found no single common question that one trial could answer. The justices were unanimous on part of the ruling and split five to four on the rest.


## Zones for Employment and Economic Development (Honduras)

```python

I("st", 1, "S", 2013, "Zones for Employment and Economic Development (Honduras)", "Roatán", "Honduras", "Roatán",
  "Let private investors set up zones inside Honduras with their own laws, courts, police and tax rates, under a constitutional amendment that could be undone only by a two-thirds vote and with fifty years' guarantee by treaty.",
  "The government said the zones would create jobs by offering investors better institutions than the country's own.",
  "The Supreme Court had struck down an earlier version in 2012, and Congress then replaced four of the court's judges. In 2022 Congress repealed the law by a unanimous vote, and in 2024 the Supreme Court declared the zones unconstitutional. The company that runs the zone on this island has claimed more than 10 billion dollars from Honduras before an investment tribunal, about a third of the country's yearly output.",
  "A", wp="Zone for Employment and Economic Development", ppl=[("Juan Orlando Hernández", "President of Congress when the law was passed and later President of Honduras; its chief promoter"), ("Porfirio Lobo Sosa", "President of Honduras; signed the law")])

reach.txt:

@ Zones for Employment and Economic Development (Honduras) | 2
No country has gone as far, but the idea has backers in Silicon Valley and has been proposed in several others, from Madagascar to Nigeria. It takes the special economic zone to its end point, a territory governed by its investors. The claim it led to is a warning to every small state, since repealing a law that the courts call unconstitutional can still cost a third of the national income.

grip_entries.txt:

@ Zones for Employment and Economic Development (Honduras)
Foreign investors could found towns with their own law, courts and taxes. The congress repealed the law in 2022, and in 2024 the Supreme Court held that it had never been valid. Próspera claims almost eleven billion dollars, two thirds of a yearly budget, and the case goes on. Honduras had left the arbitration centre in 2024, and a new president signed it back in on 6 March 2026. Economists in large numbers and members of the American Congress have asked for the claim to be dropped. Neighbours in Crawfish Rock have kept a record. Similar plans, called charter or freedom cities, are being sold to other states and to Washington, and the Honduran text shows what to look for: who appoints the judges.

writeups_2.txt:

@ Zones for Employment
Honduras let private investors set up zones with their own laws, courts, police and tax rates. Juan Orlando Hernández pushed the law through as president of Congress, and President Porfirio Lobo Sosa signed it in 2013. Investors would be offered better institutions than the country's own, and jobs would follow. The Supreme Court had struck down an earlier version in 2012, and Congress had then replaced four of its judges.

A new Congress repealed the law without a vote against in 2022, and in 2024 the Supreme Court declared the zones unconstitutional. The company that runs the zone on the island of Roatán has claimed more than 10 billion dollars from Honduras before an investment tribunal under the trade agreement between Central America and the United States, about a third of what the country produces in a year.

