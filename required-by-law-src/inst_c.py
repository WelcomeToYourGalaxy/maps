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
I("en", 0, "R", 2022, "West Virginia v. EPA", "Charleston, West Virginia", "United States", "Charleston, West Virginia",
  "Held that the Environmental Protection Agency could not require a shift from coal to cleaner sources of power without clearer words from Congress.",
  "The court said decisions of great economic and political weight belong to elected legislators, and an agency must point to clear authority for them.",
  wp="West Virginia v. EPA")
I("en", 0, "R", 2024, "Loper Bright Enterprises v. Raimondo", "Cape May, New Jersey", "United States", "Cape May, New Jersey",
  "Ended the forty-year rule that courts defer to a federal agency's reasonable reading of an unclear statute.",
  "The court said interpreting the law is the task of judges, and the 1984 rule had handed it to the government.",
  wp="Loper Bright Enterprises v. Raimondo")
I("en", 1, "T", 1994, "Energy Charter Treaty", "Lisbon", "Portugal", "Lisbon",
  "Lets energy companies sue member states before private arbitrators over measures that reduce the value of their investments. Its protection lasts 20 years after a state leaves.",
  "It was written to protect Western energy investment in the former Soviet states after 1991, where courts could not be relied on.",
  "It became the treaty most often used by investors, mostly by companies in one European Union state against another. The European Union and member states including France, Germany, Spain and the Netherlands have withdrawn, saying it cannot be reconciled with their climate commitments. Italy left in 2016 and was sued under the 20-year clause over a ban on drilling near its coast.",
  "A", wp="Energy Charter Treaty", ch="isds")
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

# ============================================================ POLITICS AND SPEECH
I("po", 0, "C", 1791, "First Amendment (speech, press and petition)", "Federal Hall, New York", "United States", "Federal Hall",
  "Bars the government from restricting speech, the press or the right to petition. Most constitutions have an equivalent.",
  "Its authors said a people cannot govern itself unless it is free to criticise those in power.",
  wp="First Amendment to the United States Constitution")
I("po", 0, "R", 1976, "Buckley v. Valeo", "Washington, DC", "United States", SCB,
  "Held that spending money to influence an election is a form of speech. Limits on gifts to candidates were upheld, and limits on what a candidate or anyone else may spend were struck down.",
  "The court said that every means of reaching voters costs money, so a limit on spending is a limit on the amount of speech.",
  wp="Buckley v. Valeo", big=1)
I("po", 1, "R", 2010, "Citizens United v. FEC", "Washington, DC", "United States", None,
  "Held that corporations and unions may spend without limit on advertising for or against candidates, so long as they do not coordinate with a campaign.",
  "The court said independent spending does not give rise to corruption or the appearance of corruption, and that prompt disclosure would let shareholders and voters hold the spenders to account.",
  "Both parts can be checked. Groups that hide their donors spent 1.9 billion dollars on the 2024 federal elections, by the Brennan Center's count, so the disclosure the court relied on did not happen. Outside groups are commonly run by a candidate's former staff. In a 2023 survey by the Pew Research Center, about eight in ten Americans, in both parties, said that people who give large sums to campaigns have too much influence over members of Congress.",
  "B", wp="Citizens United v. FEC", big=1, ch="money", sc=True, ll=[-76.9905, 38.8823],
  ppl=[("David Bossie", "President of Citizens United, the group that brought the case"), ("Theodore Olson", "Lawyer who argued the case for Citizens United"), ("James Bopp", "Lawyer who devised and first brought the case")])
I("po", 0, "S", 1995, "Lobbying Disclosure Act", "Washington, DC", "United States", CAP,
  "Requires paid lobbyists to register and report whom they work for, what they lobby on and how much they are paid.",
  "Congress said the public has a right to know who is paid to influence its laws.",
  wp="Lobbying Disclosure Act of 1995")
I("po", 0, "R", 1976, "Virginia State Pharmacy Board v. Virginia Citizens Consumer Council", "Richmond, Virginia", "United States", "Richmond, Virginia",
  "Held that advertising is protected speech, striking down a ban on pharmacies advertising drug prices.",
  "The court said consumers have a right to price information, and the poor and the sick need it most.",
  wp="Virginia State Pharmacy Board v. Virginia Citizens Consumer Council")
I("po", 0, "R", 2011, "Sorrell v. IMS Health", "Montpelier, Vermont", "United States", "Montpelier, Vermont",
  "Struck down a Vermont law that stopped pharmacies selling doctors' prescribing records to drug marketers.",
  "The court said the creation and sale of information is speech, and the law disfavoured one kind of speaker.",
  wp="Sorrell v. IMS Health Inc.")
