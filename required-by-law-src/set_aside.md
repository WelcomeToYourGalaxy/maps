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
