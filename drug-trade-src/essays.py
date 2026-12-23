# -*- coding: utf-8 -*-
"""Illegal Drugs Worldwide: the reference library. Twelve essays, each gathering one criticism of world drug policy from across the chapters."""
from common import *


def E(id, title, kick, paras, src, flows):
    return {"id": id, "title": title, "kick": kick, "html": "".join("<p>" + " ".join(p.split()) + "</p>" for p in paras), "src": [{"t": t, "u": u} for t, u in src], "flows": flows}


T_WDR = ("UNODC, World Drug Report 2026, highlights", WDR26HL)
T_WDRF = ("UNODC, World Drug Report 2026, key findings", WDR26F)
T_WDRN = ("UN News on the World Drug Report 2026", WDR26UN)
T_IFF = ("UNODC estimate of cocaine value and farm income (2011)", IFFOJP)
T_GI = ("Global Initiative Against Transnational Organized Crime, Global Organized Crime Index 2025", GITOCREP)
T_HSBC = ("US Department of Justice, HSBC press release (2012)", HSBC)
T_TBTJ = ("US House Committee on Financial Services, Too Big to Jail (2016)", TBTJ)
T_INCB = ("INCB on access to controlled medicines (2021)", INCBPAIN)
T_WHOP = ("WHO, Left behind in pain (2023)", WHOPAIN)
T_GSHR = ("Harm Reduction International, The Global State of Harm Reduction 2024", GSHR)
T_AID = ("Harm Reduction International, Aid for the War on Drugs (2023)", HRIAID)
T_CAN = ("UNODC, World Drug Report 2026, cannabis legislation", WDRCAN)

ESSAYS = [
 E("rigged", "Two Kinds of Justice",
   "The charge that drug law is applied by rank: prison for the person with a pocketful, a fine for the bank with billions.",
   ["""The most common criticism of drug enforcement is also the easiest to test, because it compares outcomes under one set of laws.""",
    """<b>The evidence at the bottom.</b> About 5.9 million people came before police and courts for drugs in 2024, two-thirds of them for using or holding a drug. American police made more than 1.5 million drug arrests in 2019, and 86.7 per cent were for possession. From 1986 a person selling 5 grams of crack cocaine faced a fixed five years in American federal prison. Worldwide about 2.2 million people are in prison for drug offences, 470,000 of them for possession alone, and in 2025 at least 1,212 people were executed.""",
    """<b>The evidence at the top.</b> Wachovia failed to check 378 billion dollars from Mexican exchange houses and paid 160 million. HSBC admitted that two cartels moved 881 million dollars through it and paid about five weeks of profit. TD Bank pleaded guilty and its senior managers kept their freedom. Purdue Pharma pleaded guilty over the painkiller that began the American opioid epidemic, and no member of the family that owned it was charged. A former president convicted of protecting 400 tons of cocaine was pardoned.""",
    """<b>Why it happens.</b> A street seller carries the evidence. A bank has a legal department, and it can argue that convicting it would hurt innocent staff and customers. Prosecutors accepted that argument in the HSBC case, on the record. The result is that punishment falls as the sums rise.""",
    """<b>The reply.</b> Prosecutors say corporate fines recover more money than a trial would, and that proving what an individual banker knew is hard. Both are true. Neither explains why the difficulty has been overcome for couriers and never for a chief executive."""],
   [T_WDRF, ("Federal Bureau of Investigation, Crime in the United States 2019", FBI19), T_HSBC, T_TBTJ, ("Penal Reform International, Global Prison Trends 2022", PRI)], ["punish", "money", "street", "enforcer"]),
 E("price", "Prohibition as a Price Support",
   "The charge that the ban is what makes the trade rich, violent and able to buy officials.",
   ["""Economists of very different politics have made this argument for fifty years. It says the worst features of the drug trade are products of the law.""",
    """<b>The price.</b> Coca, poppy and the chemicals for laboratory drugs are cheap. Of the 84 billion dollars cocaine earned in 2009, farmers received about 1 billion. The rest is a payment for risk, and it exists because the product is illegal.""",
    """<b>The violence.</b> A legal business with a dispute goes to court. An illegal one cannot, so it uses force. Mexico's murder rate tripled in the five years after the army was sent against the cartels in 2006.""",
    """<b>The bribes.</b> A margin of that size makes any official affordable. A port worker can be offered several years of pay for a few minutes' work, and it costs the group a small fraction of one shipment.""",
    """<b>The strength.</b> Smugglers prefer strong, compact products because each trip carries the same risk. Under prohibition users have moved from opium to heroin to fentanyl, and now to the nitazenes.""",
    """<b>The reply.</b> A high price also keeps some people from using. If drugs cost what they cost to make, more people might take them. The disagreement is over whether that benefit is worth the profit, violence and corruption that come with it."""],
   [T_IFF, T_WDR, ("Council on Foreign Relations, Mexico's Long War", CFR)], ["market", "groups", "street"]),
 E("cage", "The Treaty Cage",
   "The charge that three old treaties stop countries from choosing their own drug policy.",
   ["""Every government that wants to change its drug laws meets the same obstacle: it has signed treaties that require prohibition.""",
    """<b>The evidence.</b> The 1961 convention placed coca leaf and cannabis among the most strictly controlled substances on the science of the 1950s. Coca has been chewed in the Andes for thousands of years. Bolivia had to leave the treaty and rejoin with a reservation to keep the practice legal at home, and a World Health Organization review completed in 2026 recommended no change. Cannabis was moved out of the strictest list in 2020 by two votes.""",
    """<b>Who decides.</b> The Commission that votes has 53 seats. For decades it worked by consensus, so one large government could block anything. The office that advises it depends on donor governments for about 95 per cent of its money. The country that polices compliance through its yearly list has one of the largest drug markets in the world and is not on the list.""",
    """<b>Why it matters.</b> Uruguay, Canada and the American states that sell cannabis did so in breach of the treaties and nothing happened, because they can absorb the criticism. A poor country that depends on aid and loans cannot take the same risk.""",
    """<b>The reply.</b> The treaties also oblige countries to supply morphine and other medicines, although most of the world still goes without, and they stop one country's loose rules from flooding its neighbours. A panel of 19 experts is reviewing the system before 2029."""],
   [("UNODC on the expert panel for the 2029 review", PANEL), ("UN News on the 2020 cannabis vote", CND2020), ("The White House, 2027 Majors List", MAJORS27)], ["rules", "enforcer", "stay"]),
 E("pain", "Left in Pain",
   "The charge that the drug treaties, built to keep drugs from pleasure, have kept them from the sick.",
   ["""The drug treaties promise two things: to stop controlled drugs being used for pleasure and to make them available for medicine. Critics argue that the first has crowded out the second.""",
    """<b>The evidence.</b> The International Narcotics Control Board estimates that 92 per cent of the world's morphine is used by 17 per cent of its people, in rich countries, and that 75 per cent of the world's population has limited or no access to proper pain relief. The World Health Organization found in 2023 that typical morphine use is 5 to 63 times higher in high-income countries than in lower-income ones, and that it does not follow medical need. Morphine is cheap to make and is on the WHO's list of essential medicines.""",
    """<b>How it happens.</b> Each country must estimate its medical needs in advance and may import no more. Many governments set low estimates, require special licences and prescription forms, and punish mistakes. Doctors avoid prescribing and pharmacies stop stocking. Human Rights Watch has named the harsh drug laws passed in the years of the drug war as a key reason.""",
    """<b>Why it matters.</b> The people affected are mostly patients with cancer, AIDS and severe injuries in poorer countries. Their suffering appears in no drug statistic and is seldom mentioned when drug policy is debated.""",
    """<b>The reply.</b> The Board and the WHO agree that access is too low and run programmes to raise it. Supporters of strict control point to the American opioid epidemic as the cost of loose rules. Critics answer that in most countries the problem is the opposite one."""],
   [T_INCB, T_WHOP, ("Human Rights Watch, No relief for 5.5 billion people (2015)", "https://www.hrw.org/news/2015/03/05/dispatches-painful-truth-no-relief-55-billion-people")], ["rules"]),
 E("health", "Punishment Instead of Treatment",
   "The charge that drug policy spends on arrests what it should spend on health, and that the gap costs lives.",
   ["""Almost every government says drug use is a health problem. Critics argue that budgets and laws say otherwise.""",
    """<b>The evidence.</b> Only one person in twelve who needs treatment for drug use receives it, and one woman in twenty-three. In 2024, 5.9 million people came before police and courts for drugs, two-thirds of them for use or possession. Between 440,000 and 500,000 people are held in compulsory centres in East and Southeast Asia without trial. Harm reduction services exist in fewer than half of the world's countries, and no country in Asia has a supervised consumption room. Donor governments spent 974 million dollars of aid on drug control from 2012 to 2021, some of it in countries that execute people for drugs.""",
    """<b>How it works against health.</b> A person who can be arrested for carrying a syringe or for calling an ambulance to an overdose has reasons to stay away from services. A criminal record makes jobs and housing harder to find, which makes recovery harder.""",
    """<b>Why it matters.</b> Nearly half a million people died from drug use in 2023. Many of the causes, such as overdose and hepatitis C, are preventable or curable with services that already exist.""",
    """<b>The reply.</b> Supporters of enforcement argue that the threat of arrest pushes some people into treatment and deters others from starting, and that drug courts can order treatment that people would not seek. The evidence for compulsory detention centres is weak, and the treatment figures above are the world's actual result."""],
   [T_WDRF, ("Penal Reform International, Global Prison Trends 2022", PRI), T_GSHR, T_AID], ["punish", "street", "market"]),
 E("toobig", "Too Big to Jail",
   "The charge that the banking system is the drug trade's most protected partner.",
   ["""A drug business cannot use its income until a bank or a money firm accepts it. The criticism is that banks have accepted it knowingly or carelessly for decades, because the penalty is smaller than the profit.""",
    """<b>The evidence.</b> Wachovia, HSBC and TD Bank each admitted failures covering hundreds of millions to hundreds of billions of dollars. The case records on this map include 57 cases against banks and money transfer firms, among them Credit Suisse, Danske Bank, ING, Rabobank, Western Union and Westpac. The American Treasury reported that banks flagged about 312 billion dollars of suspected dealings with Chinese underground laundering networks from 2020 to 2024.""",
    """<b>The decision.</b> Congressional investigators found that American prosecutors wanted to charge HSBC with a crime in 2012 and were overruled, out of concern for the financial system. The Attorney General said the following year that the size of some banks made prosecution difficult. HSBC paid 1.92 billion dollars, about five weeks of its profit.""",
    """<b>Why it matters.</b> A fine paid by shareholders does not change the behaviour of managers. TD Bank's failures ran from 2014 to 2023, after the HSBC case was supposed to have taught the lesson.""",
    """<b>The reply.</b> Banks handle billions of transactions and cannot inspect each one, and they now spend heavily on compliance staff. The cases on record are not about transactions that slipped through. They are about warnings from the banks' own employees that were ignored for years."""],
   [T_HSBC, T_TBTJ, ("US Department of Justice, TD Bank guilty plea (2024)", TD), ("FinCEN, advisory on Chinese money laundering networks (2025)", FINCEN)], ["money", "state"]),
 E("narcostate", "When the State Is the Cartel",
   "The charge that in many countries the drug trade is a branch of government.",
   ["""The usual picture is of criminals corrupting a state from outside. In much of the record the direction is reversed.""",
    """<b>The evidence.</b> The 2025 crime index found that officials inside the state are the most widespread kind of criminal actor in the world, and 80 countries score 7.5 or more out of 10 on that measure. The case records on this map include cases against heads of state or their families, ministers and security chiefs, judges and prosecutors, elected officials and police, customs and military officers, on every continent where drugs are grown or carried.""",
    """<b>The pattern.</b> The officials convicted are disproportionately the ones appointed to fight drugs: security ministers, heads of anti-drug police, narcotics detectives. Protection is worth most from the person who knows where the raids will be.""",
    """<b>Why it matters.</b> Aid, training and equipment sent to such a government to fight drugs can strengthen the people running the trade. Mexico's federal police were built up with American support while their commander was on a cartel payroll.""",
    """<b>The reply.</b> Most officials in most countries are honest, and a score built from expert opinion is not proof against anyone. Both points are fair. The court cases are proof, and they come from every region."""],
   [T_GI, ("NPR on the Hernández pardon (2025)", JOH)], ["state", "enforcer"]),
 E("profit", "Policing for Profit",
   "The charge that enforcement has become an industry with its own income.",
   ["""A policy that runs for fifty years creates jobs, budgets and contracts. Critics argue these now keep the drug war going whatever its results.""",
    """<b>The evidence.</b> American police agencies took in at least 68.8 billion dollars through forfeiture from 2000 to 2019, much of it from people never convicted, and in most states the agency keeps what it takes. Police spending in the United States doubled in real terms between 1992 and 2008. The prison population there grew more than fourfold from 1980, and supplying prisons became a business for many companies.""",
    """<b>Abroad.</b> Thirty donor governments spent 974 million dollars of foreign aid on drug control from 2012 to 2021. The United Nations drug office lives on earmarked gifts from the governments most committed to enforcement.""",
    """<b>Why it matters.</b> The agencies with the most knowledge of how the policy is working are the ones that would shrink if it ended. Their evidence to legislatures is not disinterested.""",
    """<b>The reply.</b> Police and drug agents did not write the laws, and many have called for change. Forfeiture, its defenders say, takes the profit out of crime. The records show that half of cash seizures are for sums under about 1,300 dollars, which is not where the profit of the drug trade lies."""],
   [("Institute for Justice, Policing for Profit, 3rd edition", IJ), ("Cooper, War on Drugs Policing and Police Brutality", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4800748/"), T_AID], ["street", "enforcer"]),
 E("forest", "The Farmer and the Forest",
   "The charge that the drug war's heaviest burden falls on poor rural people and on the land.",
   ["""The people at the start of the chain earn the least and have been attacked most directly.""",
    """<b>The farmer.</b> Andean growers receive about one per cent of the value of cocaine. For twenty-one years Colombia's coca regions were sprayed from the air with weedkiller, which also killed food crops. Afghan poppy farmers lost their income when the crop was banned in 2022. In both countries nothing comparable replaced it.""",
    """<b>The forest.</b> When patrols closed the Caribbean, cocaine flights moved into the forests of Central America. Traffickers bought and burned land for cattle to control the route and launder money. Scientists attribute 15 to 30 per cent of yearly forest loss in Honduras, Guatemala and Nicaragua to this, much of it in protected areas and Indigenous territories. In Europe, laboratories dump chemical waste in fields and streams.""",
    """<b>Why it matters.</b> These costs appear in no drug budget. The people who bear them, smallholders and Indigenous communities, have no seat where policy is made.""",
    """<b>The reply.</b> Coca and poppy growing also clear forest, and armed groups that tax the crop abuse the same communities. That is true. The research finding is that enforcement moved the damage into the most valuable forests left."""],
   [("Sesnie and others, Environmental Research Letters (2017)", SESNIE), T_IFF, T_WDR], ["regions", "markets"]),
 E("legalmarket", "Who Owns a Legal Market",
   "The charge that legal cannabis has been handed to companies with an interest in heavy use.",
   ["""Where cannabis has been made legal, the next question has been who may sell it. Critics on both sides of the debate argue that the answer matters as much as the law.""",
    """<b>The evidence.</b> As of December 2025 the UN counted two countries, Canada and Uruguay, and 28 jurisdictions in the United States with legal sale. Uruguay sells through licensed pharmacies and clubs under close state control. Canada and most American states licensed private companies, and within months of Canada's law in 2018 the tobacco company Altria and the drinks company Constellation Brands had put billions of dollars into Canadian growers. Between 2015 and 2024, 57 countries and territories outside North America named the region as a source of cannabis they seized, against 11 in the decade before.""",
    """<b>Why it matters.</b> A company earns most from its heaviest customers. Critics of the commercial model point to tobacco, where companies spent decades selling more to the people most harmed. A state monopoly or non-profit clubs can sell without that pressure.""",
    """<b>The reply.</b> Supporters of commercial markets say legal shops end arrests for buying, take money away from criminal groups and give buyers a tested product, and that tight state control keeps prices high enough for the illegal market to survive. Both models are recent, and the evidence on use and health is still coming in."""],
   [T_CAN, T_WDRN, ("USAFacts, marijuana laws by state (2026)", USCANN)], ["rules", "markets", "regions", "stay"]),
 E("lab", "The Laboratory Turn",
   "The charge that synthetic drugs have made the old methods of drug control obsolete.",
   ["""The drug war was designed for plants: crops that can be seen, counted, sprayed and pulled up. The market is moving to drugs that need no field.""",
    """<b>The evidence.</b> In 2024 the UN counted 755 new psychoactive substances on sale, 118 of them reported for the first time. Seizures of methamphetamine have grown about 13 per cent a year. At least 34 nitazenes, opioids that can be stronger than fentanyl, have been found in 37 countries since 2019. In West Africa a synthetic mixture called kush spread so fast that the region accounted for 70 per cent of world seizures of synthetic cannabinoids from 2020 to 2024. When Afghanistan stopped growing opium, buyers in Europe and North America were offered laboratory opioids instead.""",
    """<b>Why the old tools fail.</b> A laboratory can be rebuilt in a week anywhere officials will not look. The chemicals it uses are made legally for other purposes, and when one is banned the recipe changes. A new drug is legal until a government lists it.""",
    """<b>Why it matters.</b> Each change has brought a stronger and less predictable product, and most overdose deaths in North America are now poisonings by a supply nobody tested.""",
    """<b>The reply.</b> Synthetic drugs depend on a small number of chemical makers, which gives governments a point of control if those makers can be regulated. Fentanyl deaths fell sharply in North America in 2024, which the UN linked in part to wider access to naloxone."""],
   [T_WDR, T_WDRF, T_WDRN], ["markets", "money", "street"]),
 E("count", "The Count Nobody Can Make",
   "The charge that the true extent of the trade's hold on states and firms is unknown, and that this suits those involved.",
   ["""Every figure in this field is an estimate, and the most important one does not exist.""",
    """<b>What is measured.</b> The United Nations counts users, seizures and crop areas from what governments report. A research institute scores each country from expert opinion. Courts produce cases.""",
    """<b>What is not.</b> No body counts how many officials or banks work with the trade. Cases arise only where a prosecutor is free to act, so the worst-affected countries produce the fewest. Most cases against foreign leaders were brought by one government, which chooses its targets by its own interests. The size of the trade itself is known only within a wide range: one estimate runs from 426 to 652 billion dollars a year.""",
    """<b>What is left out.</b> The UN's report of 2026, according to the campaign group Transform, did not mention human rights or harm reduction. Executions in China, Vietnam and North Korea are state secrets. Deaths in drug-war violence are not counted as drug deaths, and pain left untreated for lack of morphine is counted nowhere.""",
    """<b>Why it matters.</b> A problem that cannot be measured is easy to deny. The case records on this map show that something happens at every rank and in every kind of company. They are no guide to how often."""],
   [T_GI, ("Transform Drug Policy Foundation on the World Drug Report 2026", TRANSFORM26), ("Global Financial Integrity, Transnational Crime and the Developing World (2017)", GFI)], ["state", "stay"]),
]
