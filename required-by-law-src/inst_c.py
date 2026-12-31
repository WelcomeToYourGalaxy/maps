# -*- coding: utf-8 -*-
# Families: land, water and air; crime and punishment; politics and speech.
from menu import I
WM = "Palace of Westminster"; CAP = "United States Capitol"; SCB = "United States Supreme Court Building"

# ============================================================ LAND, WATER AND AIR
I("en", 0, "T", 1972, "The polluter pays principle", "Paris", "France", "Château de la Muette",
  "The cost of preventing and cleaning up pollution should fall on whoever causes it. First set out by the OECD in 1972 and repeated in the Rio Declaration of 1992.",
  "Governments said a polluter who does not pay is being subsidised by everyone else.",
  wp="Polluter pays principle")
I("en", 0, "S", 1970, "Clean Air Act", "Donora, Pennsylvania", "United States", "Donora, Pennsylvania",
  "Sets national limits on air pollution and requires states and industries to meet them.",
  "Congress acted after deadly smogs, among them the one that killed 20 people in this steel town in 1948.",
  wp="Clean Air Act (United States)")
I("en", 0, "S", 1972, "Clean Water Act", "Cuyahoga River, Cleveland", "United States", "Cuyahoga River",
  "Makes it unlawful to discharge pollution from a pipe or other single source into United States waters without a permit.",
  "Congress acted after rivers caught fire, this one most famously in 1969, and set the aim of making waters fit for fishing and swimming.",
  wp="Clean Water Act")
I("en", 0, "S", 1969, "National Environmental Policy Act", "Santa Barbara, California", "United States", "Santa Barbara, California",
  "Requires a federal agency to study and publish the environmental effects of a major project before deciding on it. More than 100 countries now require such studies.",
  "Congress acted in the year of the oil spill off this coast, saying the government should look before it acts.",
  wp="National Environmental Policy Act")
I("en", 0, "T", 1992, "The precautionary principle (Rio Declaration)", "Rio de Janeiro", "Brazil", "Rio de Janeiro",
  "Where there is a threat of serious or irreversible damage, lack of full scientific certainty is not a reason to postpone action.",
  "Governments at the Earth Summit said that waiting for proof can mean waiting until the damage is done.",
  wp="Precautionary principle")
I("en", 0, "T", 1998, "Aarhus Convention", "Aarhus", "Denmark", "Aarhus",
  "Gives the public in Europe and Central Asia rights to environmental information, to take part in decisions and to go to court.",
  "Governments said people can protect their environment only if they can find out what is being done to it.",
  wp="Aarhus Convention")
I("en", 0, "T", 2018, "Escazú Agreement", "Escazú", "Costa Rica", "Escazú (canton)",
  "The Latin American and Caribbean counterpart of the Aarhus Convention, and the first treaty to require protection of environmental defenders.",
  "Governments acted in the region where the most environmental defenders are killed.",
  wp="Escazú Agreement")
I("en", 0, "T", 2015, "Paris Agreement", "Le Bourget, Paris", "France", "Paris–Le Bourget Airport",
  "Commits almost every country to hold the rise in global temperature well below 2 degrees Celsius, through national pledges that each country sets for itself.",
  "Governments said climate change is a common concern that no country can meet alone.",
  wp="Paris Agreement")
I("en", 0, "T", 1987, "Montreal Protocol", "Montreal", "Canada", "Montreal",
  "Phased out the chemicals that destroy the ozone layer. Every country in the world has ratified it.",
  "Governments acted two years after scientists reported a hole in the ozone layer over Antarctica.",
  wp="Montreal Protocol")
I("en", 0, "C", 2008, "Rights of nature (Constitution of Ecuador)", "Montecristi", "Ecuador", "Montecristi, Ecuador",
  "The first national constitution to give nature itself the right to exist and regenerate, which any person may ask a court to enforce.",
  "The constituent assembly said nature should be a holder of rights and no longer only an object of property.",
  wp="Rights of nature in Ecuador")
I("en", 0, "R", 2019, "Urgenda v Netherlands", "The Hague", "Netherlands", "Supreme Court of the Netherlands",
  "Ordered the Dutch government to cut the country's greenhouse gas emissions by at least 25 per cent from the 1990 level by the end of 2020.",
  "The Supreme Court said the state's duty to protect life under the European human rights convention extends to the danger of climate change.",
  wp="Urgenda Foundation v State of the Netherlands")
I("en", 1, "S", 2005, "Energy Policy Act, section 322 (the Halliburton loophole)", "Dimock, Pennsylvania", "United States", "Dimock Township, Susquehanna County, Pennsylvania",
  "Rewrote the Safe Drinking Water Act's definition of underground injection to leave out the fluids used in fracking for oil and gas, apart from diesel.",
  "Congress relied on a 2004 study by the Environmental Protection Agency which concluded that fracking in coal seams posed little or no threat to drinking water.",
  "The agency's full assessment, finished in 2016, found that fracking can and does affect drinking water in some circumstances. One of its own engineers, Weston Wilson, had told Congress in 2004 that the first study's conclusions were unsupportable and that members of its review panel had ties to the industry. In this township, wells were contaminated with methane from 2009, and the driller pleaded no contest to environmental crimes in 2022.",
  "B", wp="Exemptions for fracking under United States federal law", big=1, ch="pollute",
  ppl=[("Joe Barton", "Representative for Texas; sponsor of the Energy Policy Act of 2005"), ("George W. Bush", "President; signed the Act on 8 August 2005"),
       ("Dick Cheney", "Vice President and former chief executive of Halliburton, the oilfield company after which the exemption is nicknamed; led the 2001 energy task force")])
I("en", 1, "S", 1980, "Oil and gas waste exemption (the Bentsen amendment)", "Washington, DC", "United States", CAP,
  "Keeps drilling fluids, produced water and other waste from oil and gas wells outside the federal rules for hazardous waste, whatever they contain.",
  "Congress asked the Environmental Protection Agency to study the wastes first. In 1988 the agency decided against regulating them, saying the rules would be costly for the industry and state programmes were adequate.",
  "The agency's own study had found that the wastes can contain benzene, arsenic, lead and radioactive material. The stated ground for the exemption was the cost to the industry, and the waste is no less hazardous for it.",
  "D", wp="Resource Conservation and Recovery Act", ch="pollute",
  ppl=[("Lloyd Bentsen", "Senator for Texas; sponsor of the 1980 amendment")])
I("en", 1, "S", 1977, "Clean Water Act, farm runoff exemptions", "Des Moines, Iowa", "United States", "Des Moines Water Works",
  "Leaves runoff from fields and water draining back from irrigation outside the permit system that covers factories and sewage works.",
  "Congress said water running off millions of fields cannot be traced to a pipe, and left it to states and voluntary programmes.",
  "The Environmental Protection Agency's surveys name agriculture as the leading source of pollution in the rivers and streams it has assessed. This city's water utility sued upstream farm drainage districts in 2015 over the nitrate it has to remove from drinking water, and the case was dismissed in 2017.",
  "D", wp="Agricultural pollution")
I("en", 0, "R", 2022, "West Virginia v. EPA", "Charleston, West Virginia", "United States", "Charleston, West Virginia",
  "Held that the Environmental Protection Agency could not require a shift from coal to cleaner sources of power without clearer words from Congress.",
  "The court said decisions of great economic and political weight belong to elected legislators, and an agency must point to clear authority for them.",
  wp="West Virginia v. EPA")
I("en", 0, "R", 2023, "Sackett v. EPA", "Priest Lake, Idaho", "United States", "Priest Lake",
  "Narrowed the Clean Water Act to wetlands that have a continuous surface connection to a river, lake or sea.",
  "The court said the Act's word waters means bodies of water as ordinarily understood, and landowners need a clear rule about when they need a permit.",
  wp="Sackett v. Environmental Protection Agency (2023)")
I("en", 0, "R", 2024, "Loper Bright Enterprises v. Raimondo", "Cape May, New Jersey", "United States", "Cape May, New Jersey",
  "Ended the forty-year rule that courts defer to a federal agency's reasonable reading of an unclear statute.",
  "The court said interpreting the law is the task of judges, and the 1984 rule had handed it to the government.",
  wp="Loper Bright Enterprises v. Raimondo")
I("en", 1, "T", 1994, "Energy Charter Treaty", "Lisbon", "Portugal", "Lisbon",
  "Lets energy companies sue member states before private arbitrators over measures that reduce the value of their investments. Its protection lasts 20 years after a state leaves.",
  "It was written to protect Western energy investment in the former Soviet states after 1991, where courts could not be relied on.",
  "It became the treaty most often used by investors, mostly by companies in one European Union state against another. The European Union and member states including France, Germany, Spain and the Netherlands have withdrawn, saying it cannot be reconciled with their climate commitments. Italy left in 2016 and was sued under the 20-year clause over a ban on drilling near its coast.",
  "A", wp="Energy Charter Treaty", ch="isds")
I("en", 1, "S", 1926, "Percentage depletion allowance", "Washington, DC", "United States", CAP,
  "Lets owners of oil and gas wells deduct a fixed share of their income from tax each year, regardless of what the well cost them.",
  "Congress said a well is used up as it is pumped, and its owner should be compensated in the same way a factory owner writes off machinery.",
  "A factory owner can write off only what the machinery cost. This deduction is a share of income and has no such limit, so over a well's life it can exceed the whole investment several times. Congress withdrew it from the largest oil companies in 1975 and kept it for the rest.",
  "A", wp="Depletion (accounting)")
I("en", 1, "S", 2012, "Forest Code of 2012, the amnesty (Brazil)", "Brasília", "Brazil", "National Congress Palace",
  "Released landowners from the duty to replant forest they had cleared illegally before 22 July 2008.",
  "Congress said millions of farms had been put outside the law by rules that changed over the decades, and needed a way back into compliance.",
  "A study published in the journal Science in 2014 calculated that the new code cut the area of illegally cleared land that had to be restored by 58 per cent, from about 50 million hectares to 21 million. The benefit went to those who had broken the earlier law.",
  "D", wp="Brazilian Forest Code")
I("en", 1, "S", 2002, "Mining Code of 2002 (Democratic Republic of the Congo)", "Kolwezi", "Congo, Dem. Rep.", "Kolwezi",
  "Set royalties on copper and cobalt at 2 per cent and froze the tax terms of each mining project for ten years. It was drafted with the World Bank.",
  "The government and the bank said low and stable taxes were needed to bring investors back after the war.",
  "The Congolese state rewrote the code in 2018, raising royalties and ending the ten-year freeze, on the ground that the country had gained too little from the mining boom. The country supplies most of the world's cobalt.",
  "A", wp="Mining industry of the Democratic Republic of the Congo")
I("en", 1, "S", 2001, "Ok Tedi Mine Continuation Act (Papua New Guinea)", "Ok Tedi mine", "Papua New Guinea", "Ok Tedi Mine",
  "Let the mining company BHP leave the Ok Tedi copper and gold mine, whose waste had been released into the river system since 1984, and gave it legal immunity for the environmental damage.",
  "The government said the mine provided a large share of national revenue and closing it early would do more harm. BHP gave its 52 per cent share to a development fund.",
  "Parliament removed the immunity in 2013. About 50,000 people live along the rivers the waste has affected.",
  "A", wp="Ok Tedi environmental disaster")
I("en", 1, "S", 1972, "Aboriginal Heritage Act 1972, section 18 (Western Australia)", "Juukan Gorge, Pilbara", "Australia", "Juukan Gorge",
  "Let a minister consent to the destruction of an Aboriginal site. The landholder could appeal a refusal. The site's traditional owners could not appeal a consent.",
  "The state said the Act balanced the protection of heritage with the use of land.",
  "In May 2020 the mining company Rio Tinto, holding a consent given in 2013, blew up rock shelters here that held evidence of 46,000 years of human occupation, in order to reach iron ore. It was lawful. A parliamentary inquiry found the law had failed, and the state amended it.",
  "A", wp="Juukan Gorge")

# ============================================================ CRIME AND PUNISHMENT
I("cr", 0, "R", 1909, "New York Central & Hudson River Railroad v. United States", "New York", "United States", "Grand Central Terminal",
  "Established that a corporation can be convicted of a crime for the acts of its employees.",
  "The court said that if companies could not be punished, there would be no effective way of controlling the business most commerce was by then done through.",
  wp="Corporate liability", url="https://supreme.justia.com/cases/federal/us/212/481/")
I("cr", 1, "D", 2012, "Deferred prosecution agreements (United States v. HSBC)", "Federal court, Brooklyn, New York", "United States", "Theodore Roosevelt United States Courthouse",
  "A prosecutor files charges against a company and agrees to drop them later if it pays a sum and promises to reform. HSBC admitted laundering at least 881 million dollars of drug money, paid 1.92 billion dollars, and no one was tried.",
  "The Justice Department says a conviction can destroy a company and so punish employees, shareholders and customers who did nothing wrong. Its guidance has told prosecutors since 1999 to weigh such consequences.",
  "A congressional committee's staff reported in 2016 that the department's leaders overruled their own prosecutors, who had recommended charging HSBC, after British officials warned of the effect on financial markets. The rule spares the largest firms because they are large, and HSBC has since paid further penalties for failures in its controls.",
  "D", wp="Deferred prosecution", big=1, ch="money",
  ppl=[("Eric Holder", "Attorney General; told the Senate in 2013 that the size of some banks made them difficult to prosecute"), ("Lanny Breuer", "Assistant Attorney General for the Criminal Division; announced the agreement"),
       ("Loretta Lynch", "United States Attorney in Brooklyn; signed the agreement"), ("John Gleeson", "United States district judge; approved it"),
       ("George Osborne", "British Chancellor of the Exchequer; wrote to American officials warning against a prosecution, according to the 2016 committee report")])
I("cr", 0, "S", 1977, "Foreign Corrupt Practices Act", "Washington, DC", "United States", CAP,
  "Makes it a crime for a company linked to the United States to bribe officials of another country.",
  "Congress acted after more than 400 American companies admitted to making questionable payments abroad.",
  wp="Foreign Corrupt Practices Act")
I("cr", 0, "T", 1997, "OECD Anti-Bribery Convention", "Paris", "France", "Château de la Muette",
  "Commits its member states to make bribing a foreign official a crime under their own law.",
  "Governments said bribery distorts trade and undermines development.",
  wp="OECD Anti-Bribery Convention")
I("cr", 1, "S", 1999, "Bribes paid abroad as a tax deduction (Germany)", "Siemens, Munich", "Germany", "Siemens",
  "Until 1999 a German company could deduct bribes paid to win business abroad from its taxable income, as a business expense. France, the Netherlands, Switzerland and others had similar rules.",
  "Tax authorities said the tax system measures real net income and does not pass moral judgment on how it was earned.",
  "Germany ended the deduction in 1999 on joining the OECD's convention against bribery. This company kept paying. In 2008 it admitted to more than 1.3 billion dollars of suspect payments around the world and paid about 1.6 billion dollars to German and American authorities.",
  "A", wp="Siemens scandal")
I("cr", 0, "R", 2016, "McDonnell v. United States", "Richmond, Virginia", "United States", "Virginia State Capitol",
  "Overturned the corruption conviction of a governor who took gifts from a businessman, holding that arranging a meeting or hosting an event is not an official act.",
  "The court, without dissent, said a wider reading would make a crime of the ordinary help that officials give constituents.",
  wp="McDonnell v. United States")
I("cr", 1, "R", 2024, "Snyder v. United States", "Portage, Indiana", "United States", "Portage, Indiana",
  "Held that the federal law against bribery of state and local officials does not cover a payment made as thanks after the official has acted.",
  "The court said the statute is modelled on the bribery law for federal officials, and that punishing gifts given afterwards should be left to state and local rules.",
  "The statute says it applies to an official who corruptly accepts anything of value intending to be influenced or rewarded. Three justices wrote in dissent that the majority's reading leaves the word rewarded with nothing to do. The mayor in the case was paid 13,000 dollars by a truck company after his city had bought more than a million dollars of trucks from it.",
  "B", wp="Snyder v. United States", big=1, ch="money", sc=True)
I("cr", 1, "S", 1984, "Civil asset forfeiture and equitable sharing", "Tenaha, Texas", "United States", "Tenaha, Texas",
  "Lets police seize cash and property they suspect is linked to a crime without convicting the owner. The federal rules of 1984 let the seizing agency keep most of it.",
  "Congress said taking the proceeds of drug dealing would hit the trade harder than prison.",
  "The agency that decides what to seize keeps the money. In this town, police stopped drivers passing through, most of them Black or Latino, and had them sign over cash under threat of charges. The town settled a class action in 2012. The Institute for Justice counts at least 68.8 billion dollars forfeited since 2000. Four states have abolished the practice.",
  "D", wp="Civil forfeiture in the United States", big=1, ch="state",
  ppl=[("Ronald Reagan", "President; signed the Comprehensive Crime Control Act on 12 October 1984")])
I("cr", 1, "R", 1996, "Bennis v. Michigan", "Detroit, Michigan", "United States", "Detroit",
  "Upheld the forfeiture of a car that a woman owned jointly with her husband, after he used it without her knowledge to commit an offence.",
  "The court said a long line of cases allows property to be forfeited for the use made of it, whoever owns it, and that this gives owners a reason to take care.",
  "An owner cannot take care against something she does not know about. Four years later Congress wrote a defence for innocent owners into the federal forfeiture law.",
  "A", wp="Bennis v. Michigan", ch="state", sc=True)
I("cr", 0, "R", 2019, "Timbs v. Indiana", "Marion, Indiana", "United States", "Marion, Indiana",
  "Held that the constitution's ban on excessive fines applies to state governments, in a case where a state seized a vehicle worth four times the maximum fine for the offence.",
  "The court said protection against excessive fines has been part of English and American law since Magna Carta.",
  wp="Timbs v. Indiana")
I("cr", 1, "S", 2009, "The immigration detention bed quota", "Stewart Detention Center, Lumpkin, Georgia", "United States", "Stewart Detention Center",
  "A line in the yearly spending law that required the immigration agency to maintain a set number of detention beds every day: 33,400 from the 2010 budget year and 34,000 from 2012.",
  "Members of Congress said it ensured the agency used the enforcement capacity it was given.",
  "No other law enforcement agency has been told by statute how many people to hold. About seven in ten people in immigration detention are held in privately run centres, whose owners are paid by the bed. Congress dropped the wording in 2017.",
  "A", wp="Immigration detention in the United States",
  ppl=[("Robert Byrd", "Senator for West Virginia, chairman of the Appropriations Committee; put the quota into the 2010 spending law")])

# ============================================================ POLITICS AND SPEECH
I("po", 0, "C", 1791, "First Amendment (speech, press and petition)", "Federal Hall, New York", "United States", "Federal Hall",
  "Bars the government from restricting speech, the press or the right to petition. Most constitutions have an equivalent.",
  "Its authors said a people cannot govern itself unless it is free to criticise those in power.",
  wp="First Amendment to the United States Constitution")
I("po", 0, "R", 1976, "Buckley v. Valeo", "Washington, DC", "United States", SCB,
  "Held that spending money to influence an election is a form of speech. Limits on gifts to candidates were upheld, and limits on what a candidate or anyone else may spend were struck down.",
  "The court said that every means of reaching voters costs money, so a limit on spending is a limit on the amount of speech.",
  wp="Buckley v. Valeo", big=1)
I("po", 0, "R", 1978, "First National Bank of Boston v. Bellotti", "Boston, Massachusetts", "United States", "Boston",
  "Held that a corporation has a First Amendment right to spend money on a public vote about a law.",
  "The court said the public's right to hear an argument does not depend on whether the speaker is a person or a company.",
  wp="First National Bank of Boston v. Bellotti")
I("po", 1, "R", 2010, "Citizens United v. FEC", "Washington, DC", "United States", None,
  "Held that corporations and unions may spend without limit on advertising for or against candidates, so long as they do not coordinate with a campaign.",
  "The court said independent spending does not give rise to corruption or the appearance of corruption, and that prompt disclosure would let shareholders and voters hold the spenders to account.",
  "Both parts can be checked. Groups that hide their donors spent 1.9 billion dollars on the 2024 federal elections, by the Brennan Center's count, so the disclosure the court relied on did not happen. Outside groups are commonly run by a candidate's former staff. In a 2023 survey by the Pew Research Center, about eight in ten Americans, in both parties, said that people who give large sums to campaigns have too much influence over members of Congress.",
  "B", wp="Citizens United v. FEC", big=1, ch="money", sc=True, ll=[-76.9905, 38.8823],
  ppl=[("David Bossie", "President of Citizens United, the group that brought the case"), ("Theodore Olson", "Lawyer who argued the case for Citizens United"), ("James Bopp", "Lawyer who devised and first brought the case")])
I("po", 1, "R", 2010, "SpeechNow.org v. FEC", "Federal appeals court, Washington, DC", "United States", "E. Barrett Prettyman United States Courthouse",
  "Applied Citizens United to strike down the limit on gifts to groups that only make independent expenditures. These groups became known as super PACs.",
  "The appeals court said that since the Supreme Court had held independent spending does not corrupt, gifts to groups that only spend independently cannot corrupt either.",
  "It rests on the same premise, and the same evidence answers it. A single donor may now give a super PAC any sum, and the largest gifts in 2024 exceeded 100 million dollars each.",
  "B", wp="Super PAC", ch="money",
  ppl=[("David B. Sentelle", "Chief Judge of the Court of Appeals for the District of Columbia Circuit; wrote for the unanimous court")])
I("po", 0, "R", 2014, "McCutcheon v. FEC", "Hoover, Alabama", "United States", "Hoover, Alabama",
  "Struck down the limit on the total one person may give to all candidates and parties together in an election cycle.",
  "The court said the only corruption Congress may target is the direct exchange of money for an official act.",
  wp="McCutcheon v. FEC")
I("po", 0, "S", 1995, "Lobbying Disclosure Act", "Washington, DC", "United States", CAP,
  "Requires paid lobbyists to register and report whom they work for, what they lobby on and how much they are paid.",
  "Congress said the public has a right to know who is paid to influence its laws.",
  wp="Lobbying Disclosure Act of 1995")
I("po", 0, "S", 2006, "Federal Accountability Act (Canada)", "Ottawa", "Canada", "Parliament Hill",
  "Bans political donations by corporations and unions in federal politics and caps those by individuals.",
  "Parliament acted after a scandal over government advertising contracts, saying money from organisations should have no place in elections.",
  wp="Federal Accountability Act")
I("po", 0, "R", 2015, "Ban on corporate campaign donations (Supreme Federal Court of Brazil)", "Brasília", "Brazil", "Supreme Federal Court",
  "Held that donations by companies to election campaigns violate the constitution.",
  "The court said companies do not vote, and that their money gave economic power an unequal weight in elections.",
  wp="", url="https://portal.stf.jus.br/processos/detalhe.asp?incidente=4136819")
I("po", 0, "R", 1976, "Virginia State Pharmacy Board v. Virginia Citizens Consumer Council", "Richmond, Virginia", "United States", "Richmond, Virginia",
  "Held that advertising is protected speech, striking down a ban on pharmacies advertising drug prices.",
  "The court said consumers have a right to price information, and the poor and the sick need it most.",
  wp="Virginia State Pharmacy Board v. Virginia Citizens Consumer Council")
I("po", 0, "R", 2011, "Sorrell v. IMS Health", "Montpelier, Vermont", "United States", "Montpelier, Vermont",
  "Struck down a Vermont law that stopped pharmacies selling doctors' prescribing records to drug marketers.",
  "The court said the creation and sale of information is speech, and the law disfavoured one kind of speaker.",
  wp="Sorrell v. IMS Health Inc.")
I("po", 1, "S", 1959, "The social welfare rule for political non-profits (Treasury Regulation 1.501(c)(4)-1)", "Internal Revenue Service, Washington, DC", "United States", "Internal Revenue Service Building",
  "Lets a tax-exempt social welfare organisation spend on elections without naming its donors, provided politics is not its primary activity.",
  "The tax agency said in 1959 that an organisation meets the test if it is primarily engaged in promoting the common good.",
  "The statute says such an organisation must be operated exclusively for the promotion of social welfare. The regulation reads exclusively as primarily. The gap between the two words is the legal basis of dark money, groups that spend on elections and are not required to say who paid.",
  "C", wp="501(c)(4)", ch="money")
I("po", 1, "S", 2018, "Electoral bonds (India)", "New Delhi", "India", "Parliament House, New Delhi",
  "Let any person or company buy bearer bonds from the state bank and give them to a political party without the public learning who gave. The same reform removed the cap on company donations.",
  "The government said anonymous bonds bought through a bank would replace cash and keep undeclared money out of politics.",
  "The Supreme Court of India struck the scheme down unanimously in February 2024, holding that it violated voters' right to know who funds parties. The records then published showed bonds worth about 165 billion rupees had been sold, and that the governing party had received about half of the money.",
  "A", wp="Electoral bonds", ch="money",
  ppl=[("Arun Jaitley", "Finance Minister; announced the scheme in the 2017 budget"), ("D. Y. Chandrachud", "Chief Justice of India; led the bench that struck it down")])
