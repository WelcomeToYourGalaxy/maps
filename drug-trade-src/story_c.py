# -*- coding: utf-8 -*-
"""The Protected Trade: parts 6 and 7 (who pays; why it stays, and the whole in one view)."""
from common import *

PMC = "https://pmc.ncbi.nlm.nih.gov/articles/PMC4800748/"
PRISONMAP = "https://welcometoyourgalaxy.github.io/maps/prison_industry.html"
FLOWS = []

# =====================================================================================  PART 6
FLOWS.append(F("cell", 5, "The Cell",
 "About 2.2 million people are in prison for drugs. Almost all of them come from the bottom of the trade.",
 """
Every level described so far has been paid. This part of the story is about the people who pay, and it starts with the person most likely to meet the drug laws in the form of handcuffs. The law that the presidents, ministers and bankers of the earlier chapters broke is the same law that is applied here, and the difference in how it is applied is the plainest finding on this map. The slides give the size of the world's drug prison population and who is in it. They then give the American arrest figures, which can be set beside what President Nixon's adviser said the laws were for, and one rule that set the punishment by the form of the drug. They end by putting the bank cases beside the street cases.
""",
 "",
 "One prisoner in five worldwide is held for drugs, mostly users and small sellers, while the banks and officials above them went free.",
 [
  S("One Prisoner in Five", """
There are about 11.5 million people in the world's prisons. The research group Penal Reform International estimated in 2022 that 2.2 million of them were held for drug offences, about one in five. Of those, 470,000 were there for nothing more than having a drug for their own use.

The figures leave some people out. In seven countries of East and Southeast Asia, between 440,000 and 500,000 people who use drugs are held in compulsory "treatment" centres without having been tried.

Prisons hold the people who are easy to catch. A user or a street seller stands in a public place with the product in a pocket. The person who owns the shipment never touches it. A woman paid a few hundred dollars to swallow capsules and board a flight is carrying, at the moment of arrest, more evidence than a prosecutor will ever find against the bank that holds the proceeds. In several Latin American countries more than half of the women in prison are there for drug offences, mostly for carrying or selling small amounts.
""", p="The whole world", y="2022", pins=[("London", "Penal Reform International: 2.2 million held for drugs")], ex=["pri22"], src=PRI, pl=["pri"]),
  S("Regional Example: Who Is Arrested in the United States", """
American police made 1,558,862 arrests for drug offences in 2019, according to the Federal Bureau of Investigation. That was more than for any other kind of crime. In 86.7 per cent of them the charge was possession. Only about 13 per cent were for selling or making.

Surveys find that Black and white Americans use marijuana at about the same rate. The American Civil Liberties Union went through the arrest records of every county and found that from 2010 to 2018 a Black person was 3.64 times as likely as a white person to be arrested for having it.

A drug arrest is more than a night in a cell. In much of the country a conviction can end a person's right to public housing, student aid and many jobs, and in some states the right to vote.

An earlier chapter quoted President Nixon's adviser on what the laws were meant to do. These are the figures fifty years on.
""", p="United States", y="2010 to 2019", at=(-96, 38.5), z=3.2, reg=True, pins=[("Washington", "FBI: 1,558,862 drug arrests, 2019")], add={"United States": 0}, ex=["fbi19", "aclu"], src=ACLU, pl=["aclu"]),
  S("The Same Drug, a Hundred Times the Sentence", """
Cocaine comes as a powder, which is sniffed, and as crack, a cheap solid form that is smoked. They are the same drug. In the 1980s powder was mostly used by richer and whiter Americans and crack mostly in poor Black districts.

In 1986 the United States Congress set fixed minimum prison terms for both. Selling 500 grams of powder brought five years. Selling 5 grams of crack, about the weight of a teaspoon of sugar, brought the same five years. The ratio was 100 to 1.

For the next quarter of a century the great majority of people sentenced in federal courts for crack were Black. Congress cut the ratio to 18 to 1 in 2010 and has not removed it.

Other countries wrote their own versions. In Singapore a person convicted of trafficking more than 15 grams of heroin must be sentenced to death, and a person holding a much smaller amount is presumed to be trafficking. The 1,212 executions of 2025, described in an earlier chapter, were carried out under rules of this kind.
""", p="United States and Singapore", y="1986 to 2025", at="Washington", z=3.6, pins=[("Washington", "Congress, 1986: 100 to 1")], add={"United States": 0, "Singapore": 0}, ex=["hri1212"], src=HRI, pl=["hri"],
    m="The United States and Singapore are shaded as the two countries whose laws the slide describes. No line joins them."),
  S("Set Side by Side", """
Put the cases from this map next to each other.

Wachovia let 378 billion dollars from Mexican exchange houses through unchecked. It paid a fine and nobody was charged. HSBC admitted that cartels moved 881 million dollars through it. It paid a fine and nobody was charged. The family that owned Purdue took more than 10 billion dollars from the sale of an opioid that started an epidemic. Nobody in the family was charged. A president convicted of protecting 400 tons of cocaine was pardoned after less than four years.

In the same country in the same years, a person caught selling 5 grams of crack went to prison for five years, and more than a million people a year were arrested for having a drug in a pocket.

The treaties, the laws and the agencies are the same in every one of these cases. What differs is the rank of the person, and whether the institution involved is one a government feels it cannot do without.
""", p="The whole world", y="1986 to 2025", pins=[("New York", "Banks: fines, no charges"), ("Washington", "Possession: over a million arrests a year")], ex=["wachovia", "hsbc", "purdue", "joh", "fbi19"], src=TBTJ, pl=["hsbc", "wachovia", "purdue"]),
 ],
 src=[{"t": "Penal Reform International and Thailand Institute of Justice, Global Prison Trends 2022", "u": PRI},
      {"t": "American Civil Liberties Union, A Tale of Two Countries: Racially Targeted Arrests in the Era of Marijuana Reform (2020)", "u": ACLU},
      {"t": "Federal Bureau of Investigation, Crime in the United States 2019: persons arrested", "u": FBI19}]))

FLOWS.append(F("dead", 5, "The Dead",
 "The drug war kills in three ways: through the trade's own violence, through killings by governments, and through a supply that no one tests.",
 """
Prison is the most common cost and not the heaviest. The drug laws are the only laws in most of the world whose enforcement has a death toll counted in the hundreds of thousands. Some of the dead are killed by the groups that the ban created, fighting over routes and corners because they have no court to go to. Some are killed by police and soldiers acting without trial, sometimes on the order of a president. And some die from the product itself, which under prohibition has grown steadily stronger and less predictable. The slides take the three in turn.
""",
 "",
 "Hundreds of thousands have died in drug-war violence and state killings, and prohibition has made the drugs themselves more lethal.",
 [
  S("Regional Example: Mexico Since 2006", """
In December 2006 a new Mexican president, Felipe Calderón, sent the army into the state of Michoacán to fight the cartels. The official in charge of the federal police for the next six years was Genaro García Luna, who an earlier chapter showed was on the payroll of the Sinaloa Cartel throughout.

Mexico's murder rate had been falling. It tripled within five years. A count for an American public television programme found more than 164,000 people killed from 2007 to 2014, more than died in the wars in Afghanistan and Iraq together in the same years. The Council on Foreign Relations now puts the number of killings since 2006 above 460,000. More than 100,000 people are officially listed as disappeared.

The dead include mayors, journalists, priests and thousands of police officers. Most were young men from poor districts. Through all of it the flow of drugs north did not fall, and the guns used came mostly from shops in the United States.
""", p="Mexico", y="2006 to 2025", at="Mexico City", z=3.8, reg=True, pins=[("Mexico City", "Mexico")], add={"Mexico": 0}, ex=["mexico460", "~Genaro Garcia Luna"], src=CFR, pl=["sinaloa", "cjng"]),
  S("Killing by Order", """
Rodrigo Duterte was elected President of the Philippines in 2016 on a promise to kill drug dealers. Police and masked gunmen then shot thousands of people in the poor districts of Manila and other cities. The government admits to 6,252 deaths in police operations up to 2022. Human rights groups put the total at up to 30,000. Many of the dead were users or small sellers named on lists drawn up by local officials. On 11 March 2025 Duterte was arrested and flown to the International Criminal Court in The Hague, charged with crimes against humanity.

The method has been used elsewhere. Thailand's "war on drugs" of 2003 left more than 2,000 dead in three months. Bangladesh killed hundreds in 2018.

The boat strikes of 2025 and 2026 belong to the same family. The 223 people killed at sea by August 2026 were not arrested, charged or identified in public. Whatever they were carrying, the penalty in American law for carrying it is prison.
""", p="The Philippines", y="2016 to 2026", at="Manila", z=4.0, pins=[("Manila", "Manila"), ("Bangkok", "Thailand, 2003")], add={"Philippines": 0, "Thailand": 0, "Bangladesh": 0}, ex=["duterte", "boats223", "~The drug war killings", "~The Teknaf yaba"], src=ICC, pl=["icc"]),
  S("Why Banned Drugs Grow Stronger", """
A smuggler is paid by the risk of each trip, so each trip should carry as much effect in as little space as possible.

When the United States banned alcohol from 1920 to 1933, beer almost vanished and spirits took over, because a lorry of whisky carried many more drinks than a lorry of beer. The same pressure has worked on every banned drug since. Opium for smoking gave way to heroin. Coca leaf gave way to cocaine and then crack. Heroin has given way to fentanyl, fifty times stronger, and fentanyl is now being joined by laboratory opioids stronger again.

The user cannot know the dose. A legal bottle of spirits states its strength on the label. A counterfeit pill bought on the street may hold a tenth of a fatal dose or three times one.

The United Nations counted almost half a million drug-related deaths in 2023, 29 per cent more than ten years earlier. In North America most of those deaths are poisonings by a supply nobody tested.
""", p="The whole world", y="1920 to 2023", pins=[("Vienna", "UN: almost half a million drug deaths, 2023")], ex=["wdr331", "cdc"], src=WDR26HL, pl=["unodc"]),
 ],
 src=[{"t": "Council on Foreign Relations, Mexico's Long War: Drugs, Crime, and the Cartels", "u": CFR},
      {"t": "International Criminal Court, Situation in the Republic of the Philippines", "u": ICC},
      {"t": "UNODC, World Drug Report 2026, highlights", "u": WDR26HL}]))

FLOWS.append(F("land", 5, "The Field and the Forest",
 "The farmer at the start of the chain earns about a hundredth of the final price, and the war has been fought on the farmer's land and in the forest.",
 """
The chain that ends in a prison or a grave begins on a hillside. The growers of coca and opium are the largest group of people in the drug trade and the poorest. They are also the part of the trade that governments have attacked most directly, with soldiers, aircraft and herbicide, because a field cannot hide. The damage has not stopped at the field. As enforcement pushed the routes into remote country, drug money followed, and it has cleared tropical forest and taken Indigenous land across Central America. The three slides cover the farmer's share, the spraying campaigns and the forest.
""",
 "",
 "Growers earn about one per cent of the trade's value and have borne its eradication campaigns, while drug money clears protected forest.",
 [
  S("The Farmer's Share", """
The United Nations estimate from an early chapter is worth repeating with the farmer in mind. Of the 84 billion dollars that cocaine earned in 2009, about 1 billion reached the people who grew the leaf. That is a little over one per cent.

A coca farmer in Colombia or Peru is usually a smallholder on a few hectares, far from any road. Coca can be harvested four times a year, the buyer comes to the farm and pays cash, and the leaf does not rot on the way to market as fruit does. For many families no legal crop comes close.

Governments have offered substitutes such as coffee, cocoa and palm oil. These programmes have mostly failed for a plain reason. The farm has no road, no credit and no buyer for the new crop, and the armed group that taxes the coca is still there.

Poppy farmers in Afghanistan lost their income almost overnight when the crop was banned in 2022. No replacement was provided.
""", p="The Andes", y="2009 to 2023", at=(-74, -4), z=3.4, pins=[("Putumayo", "Putumayo, Colombia"), ("Lima", "Peru"), ("La Paz", "Bolivia")], add={"Colombia": 0, "Peru": 0, "Bolivia": 0}, ex=["unodc84"], src=IFFOJP, pl=["unodc"]),
  S("Regional Example: Poison From the Air", """
From 1994 to 2015 aircraft sprayed the weedkiller glyphosate over the coca-growing regions of Colombia. The programme was paid for largely by the United States under a package called Plan Colombia, which cost American taxpayers about 10 billion dollars. Much of the flying was done by an American military contractor.

The spray drifted. It killed food crops, pasture and fish ponds alongside the coca, and villagers reported skin and breathing illness. Ecuador took Colombia to the International Court of Justice over spray crossing the border and received a payment in settlement.

Colombia stopped in 2015, after the World Health Organization's cancer agency classed glyphosate as a probable cause of cancer in humans.

Farmers had replanted after each pass, often by clearing new forest further from the roads. In 2023 the area under coca in Colombia was the largest ever measured.
""", p="Colombia", y="1994 to 2023", at="Putumayo", z=4.4, reg=True, pins=[("Putumayo", "Putumayo"), ("Bogota", "Bogotá")], add={"Colombia": 0, "Ecuador": 1}, src=CRSCOL, pl=["inl"]),
  S("The Forest Bought With Drug Money", """
In the early 2000s enforcement pushed the cocaine route out of the Caribbean and into the forests of Honduras, Guatemala and Nicaragua. Small aircraft landed on strips cut into the jungle.

The traffickers needed two things there: control of land along the route, and a way to turn dollars into something legal. Cattle ranching gave them both. They bought or seized forest, burned it, put cows on it and sold the land on.

A team of American scientists compared satellite records of forest loss with records of cocaine flights. They estimated that drug trafficking accounted for between 15 and 30 per cent of all the forest lost each year in those three countries. Between 30 and 60 per cent of the loss was inside protected areas, among them parks and Indigenous territories such as the Río Plátano reserve of the Miskito and Pech peoples in Honduras.

The researchers called it narco-deforestation and described the policy that moved the route as a cause of it.
""", p="Honduras, Guatemala and Nicaragua", y="2001 to 2014", at=(-87, 15), z=4.6, pins=[("Olancho", "Eastern Honduras"), ("Peten", "Petén, Guatemala")], add={"Honduras": 0, "Guatemala": 0, "Nicaragua": 0}, ex=["sesnie"], src=SESNIE),
 ],
 src=[{"t": "Sesnie and others, A spatio-temporal analysis of forest loss related to cocaine trafficking in Central America, Environmental Research Letters (2017)", "u": SESNIE},
      {"t": "Phys.org, Narco-deforestation study links loss of Central American tropical forests to cocaine (2017)", "u": SESNIE2}]))

FLOWS.append(F("budget", 5, "Who Is Paid to Fight It",
 "The war on drugs is also an income. Police forces keep what they seize, and budgets, equipment and prisons have grown with it.",
 """
The farmer, the prisoner and the dead pay for the system. One more group needs to be placed before the story asks why the system survives, and that is the group paid to enforce it. A war that has run for fifty years builds organisations that depend on it: police units funded by what they confiscate, agencies whose budgets are justified by the size of the threat, companies that build and supply prisons, and contractors that fly the spray planes. None of this requires anyone to act in bad faith. It does mean that the people with the most detailed knowledge of the drug war's failure are also people whose jobs would end with it.
""",
 "",
 "Seized property, growing budgets, surplus military equipment and prison contracts give enforcement bodies a stake in the war continuing.",
 [
  S("Keeping What They Seize", """
In the United States, police can take cash, cars and houses they say are linked to drugs without convicting the owner of anything. The procedure is called civil forfeiture. The case is brought against the property itself, and the owner must go to court to prove it innocent. Many do not, because a lawyer costs more than the sum taken.

In most states the police force that makes the seizure keeps most or all of it. The Institute for Justice, a law firm that campaigns on the issue, added up the public records and found that state and federal agencies took in at least 68.8 billion dollars this way from 2000 to 2019.

Half of the cash seizures it studied in detail were for less than about 1,300 dollars. Such sums come from ordinary people stopped on a road, not from drug bosses.

A police force that pays for its vehicles and overtime out of seizures has a reason to look for cash, which travels south from the sale, and less reason to look for drugs, which travel north.
""", p="United States", y="2000 to 2019", at=(-96, 38.5), z=3.2, pins=[("Arlington", "Institute for Justice: 68.8 billion dollars forfeited")], add={"United States": 0}, ex=["ij688"], src=IJ, pl=["ij"]),
  S("Budgets, Armour and Prisons", """
Spending on American police roughly doubled between 1992 and 2008 after allowing for inflation, and the drug war was the main argument made for it.

The equipment changed too. A federal programme begun in the 1990s to help police fight drugs has passed them more than 7 billion dollars' worth of surplus military goods, among them armoured vehicles and rifles. The armed raid on a home at dawn, once rare, became a routine way to serve a drug warrant.

Then there are the prisons. The number of Americans behind bars rose from about half a million in 1980 to more than two million. Holding them is a business for the companies that build and run prisons and for those that sell them food, telephone calls, health care and money transfers at prices the prisoner cannot refuse. A companion map on this site, The Captive Market, lists more than 4,100 such companies.

Each of these is a group of employers and employees who lose if drug arrests fall.
""", p="United States", y="1980 to 2020", at=(-96, 38.5), z=3.2, pins=[("Washington", "Washington")], add={"United States": 0}, src=PMC, pl=["dea"]),
  S("The International Version", """
The same interests exist between countries.

American aid to fight drugs is largely spent on American goods and services: helicopters, training, radar and contractors. Plan Colombia's 10 billion dollars went in large part to American aircraft makers and to the company that flew the spray planes. A country marked as failing on the yearly report card can lose aid and loans. A country that cooperates receives equipment and the goodwill of its largest trading partner. For many governments the drug war is the price of that relationship.

In Vienna the office that counts the world's drugs depends on gifts from the same donor governments for about 95 per cent of its income. The campaign group Transform noted that its 2026 report on rising use and deaths does not mention human rights or harm reduction.

At each level, from a county sheriff to a United Nations agency, the body best placed to say that the policy has failed is funded by the policy.
""", p="Washington, Bogotá and Vienna", y="2000 to 2026", at=(-40, 30), z=2.0, pins=[("Washington", "Washington"), ("Bogota", "Bogotá"), ("Vienna", "Vienna")], arcs=[("Washington", "Bogota")], ex=["unodc95", "majors27"], src=TRANSFORM26, pl=["unodc", "inl", "transform"]),
 ],
 src=[{"t": "Institute for Justice, Policing for Profit: The Abuse of Civil Asset Forfeiture, 3rd edition (2020)", "u": IJ},
      {"t": "Cooper, War on Drugs Policing and Police Brutality, Substance Use and Misuse (2015)", "u": PMC},
      {"t": "The Captive Market: companies profiting from US corrections (companion map)", "u": PRISONMAP}]))

# =====================================================================================  PART 7
FLOWS.append(F("stay", 6, "Why It Stays",
 "The system has been declared a failure by former presidents and by its own statistics. It continues because each level above the street gains from it.",
 """
A policy that had failed at its stated purpose for fifty years, at this cost, would normally have been dropped. This one has been examined many times and kept. The chapters so far supply the reason. Each level of the system above the street receives something from the present arrangement, and the people who bear its costs have the least say. The four slides bring those interests together, record the verdicts that have already been given, look at what has happened where governments tried something else, and close with the case that defenders of prohibition make and the answers to it.
""",
 "",
 "Prohibition survives because every level above the street is paid by it, and the alternatives tried so far have been small, reversed or taken over by companies.",
 [
  S("What Each Level Would Lose", """
Go back down the chain and ask what would change for each level if the trade were no longer illegal.

<b>The trafficker</b> would lose the price. A product that costs a few dollars to make sells for thousands only because of the ban.

<b>The corrupt official</b> would lose the bribe. Nobody pays a customs officer to ignore a legal cargo.

<b>The intelligence service</b> would lose allies who finance themselves.

<b>The bank and the launderer</b> would lose a stream of deposits and fees that the United Nations put in the hundreds of billions of dollars a year.

<b>The enforcement agency</b> would lose seizures, budget and purpose.

<b>The enforcing government</b> would lose a tool it uses on other countries: the report card, the sanctions list, the courtroom in New York and now the missile.

<b>The politician</b> would lose a subject on which promising to be harsher has almost always won votes.

The user, the farmer, the prisoner and the people of the countries on the routes would gain. They are not at the table in Vienna.
""", p="The whole world", y="Today", top=1, pins=[], pl=["cnd", "unodc", "inl", "dea", "ofac", "cia", "hsbc", "td", "sinaloa", "ndrangheta"]),
  S("The Verdicts Already Given", """
In June 2011 a group calling itself the Global Commission on Drug Policy published a report. Its members included Kofi Annan, the former Secretary-General of the United Nations; former presidents of Mexico, Colombia and Brazil, who had each run a drug war; a former American Secretary of State; and a former head of the American central bank. Its first sentence was: "The global war on drugs has failed."

The official figures say the same. The United Nations drug office has reported rising use, rising production and rising deaths in almost every year of this century. In 2016 and again in 2019 the world's governments met to review the policy and renewed it.

The Commission in Vienna has now appointed 19 experts to review the system before 2029. The United States voted against creating the panel and then won a seat on it for its own candidate. The panel can recommend. Only governments can change the treaties, and any large one can refuse.
""", p="Geneva and Vienna", y="2011 to 2029", at=(11, 47.3), z=4.6, pins=[("Geneva", "Global Commission on Drug Policy, 2011"), ("Vienna", "Expert panel reports before 2029")], ex=["gcdp2011", "res686"], src=GCDP, pl=["gcdp", "cnd", "idpc"]),
  S("What Happened Where Something Else Was Tried", """
<b>Portugal</b> stopped prosecuting people for personal use in 2001 and spent the money on treatment. Deaths from drugs, new HIV infections among people who inject and the number of people in prison for drugs all fell, and drug use did not rise above the European average. Selling remained a crime, so the trade and its money were untouched.

<b>The American state of Oregon</b> copied the first half of that in 2021 without building the treatment system. Public drug use rose with the arrival of fentanyl, and the state made possession a crime again in 2024.

<b>Cannabis</b> is now legal for adults in Uruguay, Canada, Germany and about half of the American states. Arrests fell sharply. Within months of Canada's law, the tobacco company Altria paid 1.8 billion dollars for a large share of one Canadian grower and the drinks company Constellation Brands put 4 billion dollars into another.

So far the trade has passed either to no one or to the industries behind the two deadliest legal drugs.
""", p="Portugal, Oregon and Canada", y="2001 to 2024", at=(-60, 45), z=2.0, pins=[("Lisbon", "Portugal, 2001"), ("Salem", "Oregon, 2021 and 2024"), ("Ottawa", "Canada, 2018")], add={"Portugal": 0, "Canada": 0, "Uruguay": 0, "Germany": 0, "United States": 1}, src=PORTUGAL, pl=["transform", "altria", "constellation"],
    m="Portugal, Canada, Uruguay and Germany are shaded as the countries the text names, and the United States in a second colour because only some of its states have changed their law. No line is drawn between the places."),
  S("The Case for Prohibition, and the Answers", """
Defenders of the present system make three arguments that deserve a hearing.

<b>Legal drugs are used more.</b> Alcohol and tobacco have far more users than any banned drug, and they kill more. Making other drugs legal would raise their use. This is probably true, and the opioid epidemic shows what a company will do with a licence to sell an addictive product.

<b>The groups would not disappear.</b> Crime groups extort, kidnap and steal as well. Taking away drugs would not take away the guns. Also true, although drugs are their largest income.

<b>Some countries with harsh laws have little drug use.</b> Singapore and Japan are the usual examples.

The answers come from this map. The choice is not between prohibition and a free market run by Purdue or a tobacco company. Other arrangements exist: supply by prescription, state monopolies, non-profit clubs. And whatever its effect on use, the present system has put the trade inside governments, banks and police forces on every continent. That cost is seldom counted when the system is defended.
""", p="The whole world", y="Today", pins=[], pl=["gcdp", "transform"]),
 ],
 src=[{"t": "Global Commission on Drug Policy, War on Drugs (June 2011)", "u": GCDP},
      {"t": "Transform Drug Policy Foundation, Drug decriminalisation in Portugal: setting the record straight", "u": PORTUGAL},
      {"t": "International Drug Policy Consortium, The CND independent expert panel on drugs", "u": IDPCPANEL}]))

FLOWS.append(F("whole", 6, "The Whole in One View",
 "Every level of the story on one slide, from the treaties in Vienna to the field, and a note on what no map of this subject can count.",
 """
The story has gone from the top of the system to the bottom and back to the question of why it lasts. This closing chapter puts the levels together in the order they were met, so that each can be seen as following from the one above it. It then says what the map cannot show. The evidence on these pages is the part of the trade's hold on governments and companies that reached a courtroom or an official report, and there are reasons to think that part is small and comes mostly from the countries where the hold is weakest.
""",
 "",
 "A ban written in Vienna and enforced from Washington creates a profit that buys officials and passes through banks, and the costs fall on the street and the farm.",
 [
  S("From Vienna to the Field", """
<b>The rules.</b> Three treaties, managed in Vienna, require almost every country to treat a fixed list of drugs as crimes. The list followed trade and politics, not harm.

<b>The enforcer.</b> The treaties have no police. The United States supplies grades, sanctions, agents, trials and force, and applies them to enemies more than to allies.

<b>The price.</b> The ban makes cheap products extremely valuable. That margin pays for everything below.

<b>The state.</b> The margin buys presidents, ministers, anti-drug chiefs, police, judges and port workers. Spies have protected traffickers for reasons of their own.

<b>The companies.</b> Banks move the money and pay fines. Chemical firms and shipping lines supply ingredients and transport. A licensed drug company started the largest epidemic.

<b>The trade.</b> More than a thousand groups compete for it. Removing one makes room for another.

<b>The cost.</b> 2.2 million prisoners, hundreds of thousands of dead, farmers on one per cent, burned forest.

<b>The result.</b> More drugs, more users and more deaths than when it began.
""", p="The whole world", y="1961 to 2026", top=1, rings=1, pins=[("Vienna", "The rules"), ("Washington", "The enforcer"), ("New York", "The courts and the banks"), ("Culiacan", "The trade"), ("Putumayo", "The field")],
    pl=["cnd", "incb", "unodc", "who", "fatf", "inl", "dea", "ofac", "sdny", "cia", "hsbc", "td", "purdue", "msc", "sinaloa", "ndrangheta", "pcc"],
    m="The ringed organisations are the ones with the most weight at each level of the story. The dots are named groups and the lines are trafficking routes. No country is shaded."),
  S("What No Map Can Count", """
The 422 cases against officials and companies on this map are what reached a court, a sanctions list or an inquiry. They are a sample, and a skewed one.

A case needs a prosecutor who is free to bring it. The countries where officials are most deeply involved in the trade are the countries where no prosecutor is. Most of the cases against foreign leaders were brought by the United States, which chooses its targets by its own interests, as the pardon of one president and the seizure of another showed. A country with many cases on this map may simply be a country with honest courts.

The United Nations estimate gives a sense of scale. If 0.2 per cent of laundered money is seized, the cases that come to light are likely to be a similarly small part of what exists.

So the map cannot say what share of any government or bank works for the trade. It can say that every kind of office and company has been proved to have done so somewhere, and that the system which produces the profit remains in force.
""", p="The whole world", y="Today", pins=[], ex=["launder16"], src=CAPTURE, rings=1,
    m="The diamonds are all the documented records. No country is shaded, because the number of records in a country reflects how free its prosecutors are as much as how much wrongdoing there is."),
 ],
 src=[{"t": "Drug Underworld Map (the companion map, with its method and its limits)", "u": CAPTURE}]))
