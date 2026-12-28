# -*- coding: utf-8 -*-
# Documented records: the evidence the story rests on. One source each. Each is placed at the body that published it or the place it concerns.
# Records marked CAP are taken from the compiled case list in ../drug-trade-src/data/capture.json, with the court record it cites.
import json, os
from common import *
R = {}
def r(k, n, c, lat, lng, y, status, d, inside, cite, url, org=""):
    R[k] = dict(n=n, c=c, lat=lat, lng=lng, y=y, status=status, d=d, inside=inside, cite=cite, url=url, org=org, who="")

r("warren", "A court ruled that police owe no duty to protect any one person", "United States", 38.8952, -77.0190, 1981, "ruling",
  "Three women in Washington who had called the police during a break-in were held for about fourteen hours and raped, robbed and beaten. The District of Columbia Court of Appeals ruled that the police owe a duty to the public at large and no specific legal duty to an individual.",
  "A person the police fail to protect usually has no claim against them.", "Warren v. District of Columbia, D.C. Court of Appeals, 21 December 1981", WP_WARREN)
r("castle", "The Supreme Court ruled there is no right to have a protection order enforced", "United States", 38.8906, -77.0044, 2005, "ruling",
  "Jessica Gonzales held a court order keeping her estranged husband away from her three daughters. He took them, police did nothing for hours despite her repeated calls, and he killed all three. The Supreme Court ruled 7 to 2 that she had no constitutional right to have the order enforced.",
  "Even a court order naming the danger creates no duty the police can be sued for ignoring.", "Town of Castle Rock v. Gonzales, US Supreme Court, 2005", WP_CASTLE, "scotus")
r("clearance", "Police closed 36.7 per cent of reported violent crimes and 12.1 per cent of property crimes", "United States", 38.9054, -77.0364, 2022, "official",
  "In 2022, 41.5 per cent of violent crimes and 31.8 per cent of household property crimes in the United States were reported to police, by the government's victim survey. Police cleared 36.7 per cent of the violent crimes reported to them and 12.1 per cent of the property crimes, by the FBI's count.",
  "Out of every 100 violent crimes, about 15 are closed.", "Pew Research Center, from Bureau of Justice Statistics and FBI figures for 2022", PEW, "pew")
r("rommel", "A handbook for officers describes planting evidence, perjury and killing suspects as working methods", "United States", 48.117, -122.760, 1993, "reported",
  "Dirty Tricks Cops Use (And Why They Use Them), by Bart Rommel, was published by Loompanics Unlimited of Port Townsend, Washington, in 1993. It says it is written for the new police officer. Its chapters cover speed traps run for revenue, provoking a suspect into an attack, moving a prisoner between stations to keep a lawyer away, anonymous emergency calls made to justify entering a home, planting drugs in cars and homes, perjury to support a search, paying informers in seized drugs, faking the legal warning on a tape, using a stun gun without leaving marks, carrying an untraceable weapon to leave beside a person shot by mistake, and the planned killing of suspects.",
  "The practices in this story were written down for officers as ordinary technique.", "Bart Rommel, Dirty Tricks Cops Use (And Why They Use Them), Loompanics Unlimited, 1993, ISBN 1-55950-101-4", ROMMEL, "loompanics")
r("gcb2013", "31 per cent of people who dealt with police paid a bribe", "Germany", 52.5244, 13.3437, 2013, "study",
  "Transparency International's Global Corruption Barometer 2013 surveyed 114,000 people in 107 countries. Police were the most often bribed of eight services: 31 per cent of people who had contact with them paid a bribe, against 24 per cent for the courts. In 36 countries the police were seen as the most corrupt institution, and in those an average of 53 per cent had been asked for a bribe.",
  "Worldwide, the police are the public service that most often takes bribes.", "Transparency International, Global Corruption Barometer 2013", TI13, "ti")
r("bribe_map", "Police bribery measured in 105 countries", "Germany", 52.5244, 13.3437, 2021, "study",
  "Regional editions of the Global Corruption Barometer give, for each country, the share of people in contact with the police who paid a bribe: 62 per cent in Venezuela, 52 in Mexico, 47 in Thailand, 42 in India, 41 in Indonesia and 15 in Bulgaria, the highest in the European Union. Afrobarometer gives the same measure for 38 African countries.",
  "In 44 of the 105 countries, at least three in ten paid.", "Transparency International, Global Corruption Barometer, regional editions 2016 to 2021", GCB_ASIA, "ti")
r("afro2025", "37 per cent of Africans who dealt with police paid a bribe, up from 27", "Ghana", 5.6508, -0.1870, 2025, "study",
  "Afrobarometer's 2024/2025 surveys in 38 countries found that 37 per cent of people who dealt with the police paid a bribe, gave a gift or did a favour. In 29 countries surveyed twice, the share rose from 27 per cent in 2016/2018. Forty-eight per cent said most or all police are corrupt, the worst result of eleven institutions. The report estimates that about 130 million people paid a bribe for a public service.",
  "The share of people paying the police is rising.", "Afrobarometer, Policy Paper 112, December 2026", AB112, "afro")
r("wjp_map", "Police and military use office for private gain in more than a third of countries scored", "United States", 38.9007, -77.0288, 2025, "study",
  "The World Justice Project scores 142 countries on whether officials in the police and military refrain from using public office for private gain. In 2025, 52 countries scored below 50 out of 100. The lowest were the Democratic Republic of the Congo (20), Cambodia (21), Cameroon (25), Kenya (26) and Uganda (26).",
  "A second, independent measure agrees with the bribery surveys.", "World Justice Project, Rule of Law Index 2025, sub-factor 2.3", WJP, "wjp")
r("forfeit", "At least 82 billion dollars taken through forfeiture since 2000", "United States", 38.8816, -77.1150, 2026, "study",
  "The Institute for Justice reported in March 2026 that governments in the United States had forfeited at least 82 billion dollars in property since 2000, more than 57 billion federally and almost 25 billion by states and localities. Among justice department forfeitures, 71 per cent were completed administratively, without a judge. An earlier edition found half of cash forfeitures in 21 states were worth less than 1,300 dollars. In 2014 federal forfeiture accounts took in more than 5 billion dollars, against 3.5 billion stolen by burglars.",
  "Police take more from the public through forfeiture than burglars do, mostly without a court hearing.", "Institute for Justice, Policing for Profit, 4th edition, 24 March 2026", IJ4, "ij")
r("us124700", "A court case in which the defendant was 124,700 dollars", "United States", 40.8136, -96.7026, 2006, "ruling",
  "A Nebraska state trooper stopped Emiliano Gonzolez for speeding in 2003 and found 124,700 dollars in a cooler in the car. No drugs were found. The government sued the money itself. A magistrate judge ruled for the owners, and in August 2006 the federal appeals court for the Eighth Circuit reversed that ruling, two judges to one, and ordered the money forfeited.",
  "", "United States v. $124,700 in U.S. Currency, 458 F.3d 822 (8th Circuit, 18 August 2006)", US124)
r("entrekin", "A sheriff lawfully kept more than 750,000 dollars meant to feed prisoners", "United States", 34.0143, -86.0066, 2018, "reported",
  "Under an Alabama law of 1939 a sheriff could keep unspent jail food money. The sheriff of Etowah County, Todd Entrekin, reported more than 250,000 dollars a year from it for three years on state ethics forms, and bought a house for 740,000 dollars in September 2017. Alabama changed the law in 2019.",
  "", "NPR, 14 March 2018, reporting the Birmingham News; Tom Aswell, America's Rogue Sheriffs (2023)", NPR_ENTREKIN)
r("foundations", "399 private foundations raise money for American police forces", "United States", 34.0522, -118.2437, 2022, "study",
  "Randy Lippert and Kevin Walby identified 399 police foundations in the United States. Thirteen reported more than a million dollars of income in a year by 2018 and 2019. In 2007 the Los Angeles police foundation obtained 200,000 dollars from Target to buy Palantir software outside the city's public bidding process, and Palantir then gave the foundation 10,000 dollars.",
  "", "Lippert and Walby, Police Funding, Dark Money, and the Greedy Institution (Routledge, 2022)", BK_LIPPERT)
r("cirg", "A police unit created to police protest against industry projects", "Canada", 48.63, -124.55, 2017, "study",
  "The Royal Canadian Mounted Police created the Community-Industry Response Group in British Columbia in 2017 for policing related to the energy industry. A 2022 study counted 480 arrests by the unit at the Fairy Creek logging blockades at the time it was written.",
  "", "Dunlap and Brock (editors), Enforcing Ecocide (Palgrave Macmillan, 2022)", BK_ECOCIDE)
r("stops", "2.8 million street stops in six years, almost nine in ten with nothing found", "United States", 40.7128, -74.0060, 2013, "study",
  "New York City police recorded 2.8 million stops from 2004 to 2009; in almost 90 per cent the person was released without a summons and about 5 per cent were arrested. Philadelphia police made 215,000 stops in the first half of 2012 and found contraband in 1.57 per cent.",
  "", "Barry Friedman, Unwarranted: Policing Without Permission (2017), citing court filings in Floyd v. City of New York and Bailey v. City of Philadelphia", BK_FRIEDMAN)
r("milwaukee", "98 per cent of a force's officers opposed suspending colleagues who returned a boy to his killer", "United States", 43.0389, -87.9065, 1991, "study",
  "In May 1991 three Milwaukee officers returned 14-year-old Konerak Sinthasomphone to Jeffrey Dahmer, who killed him. After the chief suspended them, a police union survey found 98 per cent of officers thought the suspensions wrong and 93 per cent had no confidence in the chief.",
  "", "Kappeler, Sluder and Alpert, Forces of Deviance, 2nd edition (1998), pages 163 to 164", BK_KAPPELER)
r("ferguson", "A town planned to raise 23 per cent of its budget from fines", "United States", 38.7442, -90.3054, 2015, "official",
  "The justice department found that Ferguson, Missouri, budgeted 3.09 million dollars of a 13.26 million dollar general fund from fines and fees, that the finance director pressed the police chief for more tickets, and that the town court issued more than 9,000 arrest warrants in 2013. Black residents were 67 per cent of the population, 85 per cent of vehicle stops, 90 per cent of citations and 93 per cent of arrests.",
  "The police force was being used as a source of town income.", "US Department of Justice, Investigation of the Ferguson Police Department, 4 March 2015", FERG, "fergpd")
r("brookside", "More than half of a town's income came from fines and forfeitures", "United States", 33.6382, -86.9167, 2022, "reported",
  "AL.com reported that in 2021 more than half of the income of Brookside, Alabama, a town of 1,253 people, came from fines and forfeitures. Its police force had grown from one officer in 2018 to nine, and tows rose from 50 in 2018 to 789 in 2020. The police chief resigned in January 2022.",
  "A small police force was rebuilt around what it could collect.", "AL.com, January 2022", AL_BROOK)
r("waldo", "A town disbanded its police after officers reported ticket quotas", "United States", 29.7897, -82.1673, 2014, "official",
  "In Waldo, Florida, a town of 846 people, the state police investigated ticket quotas in 2014 after allegations by the town's own officers. The city council voted to disband the police department on 1 October 2014.",
  "The quota was reported by the officers told to meet it.", "City of Waldo council vote, 1 October 2014", WP_WALDO)
r("quotas", "Ticket and arrest quotas found by an arbitrator and a jury", "United States", 40.6782, -73.9442, 2011, "ruling",
  "Police chiefs generally deny that quotas exist. An arbitrator found illegal ticket quotas in use in Brooklyn in 2006, and in 2011 a Los Angeles jury awarded two million dollars to officers who had complained about quotas.",
  "Quotas are denied in public and proved in hearings.", "Arbitration ruling, Brooklyn, 2006; Los Angeles jury verdict, 2011", WP_QUOTA)
r("stinson", "18,032 arrests of police officers in fifteen years", "United States", 41.3780, -83.6400, 2019, "study",
  "The Police Integrity Research Group at Bowling Green State University has recorded 18,032 criminal arrest cases from 2005 to 2019 against 14,722 officers employed by 5,033 agencies in 1,889 counties and all fifty states. Its study of 6,724 cases from 2005 to 2011 counted 3,328 involving violence, 1,592 for profit, 1,475 sex-related, 1,405 alcohol-related and 739 drug-related. It notes that no government agency in the United States collects data on crime by police.",
  "An American officer is arrested more than three times a day, on a count that only catches cases reported in the press.", "Bowling Green State University, Police Integrity Research Group", STINSON, "bgsu")
r("nre2020", "Police misconduct in 35 per cent of 2,400 wrongful convictions", "United States", 42.2742, -83.7397, 2020, "study",
  "The National Registry of Exonerations examined 2,400 exonerations from 1989 to 2019. Official misconduct contributed to 54 per cent of the false convictions, and police officers committed misconduct in 35 per cent. Concealing evidence of innocence occurred in 44 per cent. In cases with a death sentence the share with misconduct was 72 per cent.",
  "Misconduct by officials is a leading reason innocent people are convicted.", "National Registry of Exonerations, Government Misconduct and Convicting the Innocent, September 2020", NRE, "nre")
r("testilying", "Police perjury is common enough to have a nickname", "United States", 40.7128, -74.0060, 2018, "reported",
  "Lying in court by police is informally called testilying. Alan Dershowitz wrote that it was the police's own term and an open secret among prosecutors, defence lawyers and judges. Joseph McNamara, a former police chief of San Jose, estimated that hundreds of thousands of officers commit perjury each year, without offering data. The New York Times documented continuing cases in 2018.",
  "People who work in courts describe police perjury as routine.", "The New York Times, March 2018; sources collected in the article Police perjury", NYT_TEST)
r("johnston", "A 92-year-old was killed in a raid on a false warrant, and drugs were planted", "United States", 33.7630, -84.4280, 2006, "ruling",
  "On 21 November 2006 Atlanta officers obtained a warrant by claiming an informant had bought drugs at the home of Kathryn Johnston, 92, and shot her dead in the raid. The informant said police pressed him to lie, and an officer planted marijuana afterwards. Three officers were sentenced in 2009 to 10, 6 and 5 years. A federal inquiry found that false warrant statements were routine.",
  "The warrant, the drugs and the informant were all invented.", "US federal sentences of Smith, Junnier and Tesler, 2009", WP_JOHNSTON)
r("goines", "An officer's invented informant led to two deaths and 69 doubtful convictions", "United States", 29.6936, -95.2760, 2024, "ruling",
  "On 28 January 2019 Houston police raided a house on the sworn word of officer Gerald Goines that an informant had bought heroin there, and killed Dennis Tuttle and Rhogena Nicholas. No such purchase had been made. Goines was convicted of murder in September 2024 and sentenced to 60 years. Prosecutors identified 69 people who may have been convicted on his false evidence.",
  "One officer's word had been enough in dozens of earlier cases.", "Harris County District Court verdict, September 2024; Harris County District Attorney, February 2020", NBC_GOINES, "hpd")
r("taylor", "The affidavit behind a fatal raid contained a false statement", "United States", 38.2527, -85.7585, 2022, "ruling",
  "The sworn statement for the 2020 raid in which Louisville police killed Breonna Taylor said a postal inspector had verified that a suspect received packages at her flat. The postal service said this had not happened. Officer Kelly Goodlett pleaded guilty in August 2022 to conspiracy over the warrant. The city paid her estate 12 million dollars.",
  "The reason given to the judge was untrue.", "US v. Goodlett, guilty plea, August 2022", WP_TAYLOR)
r("fieldtest", "212 people convicted of drug possession when there was no drug", "United States", 29.7604, -95.3698, 2016, "reported",
  "ProPublica reported that roadside drug test kits costing about two dollars routinely produce false positives, and estimated that at least 100,000 people a year plead guilty to charges relying on them. In Harris County, Texas, it reviewed 212 people convicted from 2004 to 2015 where the laboratory later found no controlled substance. All had pleaded guilty, 58 per cent at arraignment. A Florida laboratory found 21 per cent of evidence listed as methamphetamine was not.",
  "People plead guilty on the strength of a test known to be unreliable.", "ProPublica, Busted, July 2016", PROPUB, "propublica")
r("parallel", "A federal unit told agents to hide how cases began", "United States", 38.8620, -77.0596, 2013, "reported",
  "Reuters reported in August 2013 that the Special Operations Division of the Drug Enforcement Administration passed tips drawn from intelligence agencies, foreign governments and phone taps to agents, and told them to construct a separate trail of evidence so that the true origin of the case stayed hidden. The practice is called parallel construction.",
  "A court cannot test the lawfulness of a first step it is never told about.", "Reuters, August 2013, as summarised in the article Parallel construction", WP_PARALLEL, "dea")
r("rampart", "106 convictions overturned after one anti-gang unit's evidence was found false", "United States", 34.0597, -118.2749, 2000, "reported",
  "An officer of the Los Angeles Police Department's Rampart anti-gang unit testified to fabricated evidence and perjury by himself and colleagues. More than 70 officers were implicated, 106 criminal convictions were overturned, more than 140 lawsuits were filed, and the city estimated settlements at about 125 million dollars. The National Registry of Exonerations puts the number of people cleared at about 156, and records that officers shot unarmed suspects and then planted guns on them.",
  "One unit accounted for more than a hundred false convictions.", "PBS Frontline, Rampart Scandal timeline", PBS_RAMP, "lapd")
r("tulia", "47 people arrested on one undercover officer's uncorroborated word", "United States", 34.5359, -101.7585, 1999, "ruling",
  "In Tulia, Texas, 47 people were arrested for cocaine dealing in 1999 on the testimony of undercover officer Tom Coleman, who had no recordings and no corroborating officer. Thirty-eight were Black, 10 to 20 per cent of the town's Black population. Thirty-eight were convicted. Governor Rick Perry pardoned 35, a collective settlement of 6 million dollars followed, and Coleman, who had been named Texas officer of the year, was convicted of perjury in 2005.",
  "A fifth of a town's Black residents were charged on the word of one officer.", "Texas State Historical Association, Tulia Drug Bust of 1999", TSHA_TULIA)
r("scott", "An officer dropped an object beside the man he had shot", "United States", 32.8546, -79.9748, 2015, "ruling",
  "On 4 April 2015 a North Charleston officer shot Walter Scott as he ran from a traffic stop, and reported that Scott had taken his Taser. A bystander's video shows the officer picking up an object and dropping it beside the body. He was sentenced to 20 years in federal prison in December 2017.",
  "The officer's report stood until a passer-by's video appeared.", "US v. Slager, sentence December 2017", WP_SCOTT)
r("marikana", "Weapons placed on the bodies of miners shot by police", "South Africa", -25.6996, 27.4795, 2012, "inquiry",
  "On 16 August 2012 South African police shot dead 34 striking miners at Marikana. Evidence to the inquiry showed that weapons were in effect planted on the bodies of at least six of the dead.",
  "The scene was altered after the shooting.", "Marikana Commission of Inquiry evidence, as summarised in the article Marikana massacre", WP_MARIKANA, "saps")
r("kian", "Three officers convicted of murdering a teenager they said had fired first", "Philippines", 14.6507, 120.9668, 2018, "ruling",
  "Kian delos Santos, 17, was killed by police in Caloocan on 16 August 2017. Police said he fired first and that a pistol and methamphetamine were found on him. Street cameras showed him being dragged away by two plainclothes men. Three officers were convicted of murder in November 2018, the first conviction of police in the campaign against drugs.",
  "The only conviction came in a killing that happened to be filmed.", "Philippine court judgment, November 2018", WP_KIAN, "pnp")
r("burge", "At least 118 people tortured by Chicago detectives", "United States", 41.7376, -87.5946, 2015, "ruling",
  "Between 1972 and 1991 Chicago police commander Jon Burge and detectives under him tortured at least 118 people in custody, by beating, suffocation, burning and electric shock. The time limit for charging the abuse had expired, and he was convicted in 2010 of perjury and obstruction of justice, sentenced to four and a half years, and kept his pension. Chicago approved a 5.5 million dollar reparations fund on 6 May 2015.",
  "The torture was proved and the only conviction was for lying about it.", "US v. Burge, N.D. Ill., 2010; City of Chicago reparations ordinance, May 2015", GUARD_BURGE, "cpd")
r("homan", "More than 7,000 people held at a police warehouse, 68 with access to a lawyer", "United States", 41.8683, -87.7101, 2015, "reported",
  "Police records obtained by The Guardian showed that from August 2004 to June 2015 Chicago police held more than 7,000 people at the Homan Square facility. Only 68 were allowed access to a lawyer or a public notice of their whereabouts. Of those held, 82.2 per cent were Black, against 32.9 per cent of the city's population.",
  "Thousands were questioned where no lawyer or relative could find them.", "The Guardian, 19 October 2015", GUARD_HOMAN, "guardian")
r("wmscs", "More than 100 cases overturned, no officer prosecuted", "United Kingdom", 52.4862, -1.8904, 1989, "inquiry",
  "The West Midlands Serious Crime Squad operated from 1974 to 1989. It fabricated and tampered with confessions and suffocated suspects with plastic bags. Over 100 cases collapsed or were overturned on appeal, including the convictions of the Birmingham Six. No officer was prosecuted for the corrupt investigations.",
  "A squad was disbanded and nobody answered for what it had done.", "Sources collected in the article West Midlands Serious Crime Squad", WP_WMSCS, "wmp")
r("thitisan", "A police station chief convicted of murder by torture", "Thailand", 15.7047, 100.1372, 2022, "ruling",
  "Thitisan Utthanaphon, superintendent of the Muang Nakhon Sawan police station, was dismissed in August 2021 and convicted on 8 June 2022 of murdering a suspect by torture. A death sentence was reduced to life imprisonment.",
  "The torture was carried out by the officer in charge of the station.", "Thai court judgment, 8 June 2022", WP_THITISAN, "rtp")
r("sars", "At least 82 cases of torture and killing by one squad in three years", "Nigeria", 9.0579, 7.4914, 2020, "study",
  "Amnesty International documented at least 82 cases of torture, ill-treatment and extrajudicial execution by Nigeria's Special Anti-Robbery Squad between January 2017 and May 2020. The squad was formed in 1992. Reforms were promised in 2016, 2017, 2018 and 2019, and it was dissolved on 11 October 2020.",
  "Four promises of reform came before the squad was closed.", "Amnesty International, Time to End Impunity, June 2020", AMNESTY_SARS, "amnesty")
r("india_cust", "1,888 deaths in police custody, 26 police convicted", "India", 28.5632, 77.1810, 2021, "official",
  "India's National Crime Records Bureau recorded 1,888 deaths in police custody between 2001 and 2020. Cases were registered against police in 893 of them, and 26 policemen were convicted.",
  "For every 73 deaths in custody, one officer was convicted.", "National Crime Records Bureau figures, as reported by Deccan Herald, November 2021", NCRB, "ncrb")
r("scarcella", "At least 21 murder convictions built by one detective cancelled", "United States", 40.6782, -73.9442, 2023, "reported",
  "At least 21 people have had convictions vacated in homicide cases handled by New York detective Louis Scarcella, who served from 1973 to 1999. The city and state have paid about 150 million dollars to 17 of them. The Brooklyn district attorney reviewed dozens of his cases.",
  "One detective's work cost at least 21 people their freedom.", "The New York Times, November 2023; tallies in the article Louis N. Scarcella", NYT_SCAR, "nypd")
r("hmic2014", "More than 800,000 reported crimes a year never recorded", "United Kingdom", 51.4957, -0.1353, 2014, "official",
  "Her Majesty's Inspectorate of Constabulary examined more than 8,000 reports of crime in England and Wales and found that about one in five was never recorded, more than 800,000 crimes a year. A third of violent crime went unrecorded, and 26 per cent of sexual offences.",
  "The crime figures left out a fifth of what the public reported.", "HM Inspectorate of Constabulary, Crime-recording: making the victim count, November 2014, as reported by BBC News", BBC_HMIC, "hmic")
r("lapd_stats", "Nearly 1,200 violent crimes recorded as minor offences in one year", "United States", 34.0523, -118.2449, 2014, "reported",
  "A Los Angeles Times review of police records found that the Los Angeles Police Department misclassified nearly 1,200 violent crimes as minor offences in a single year.",
  "The city's count of serious crime was lower than its own files showed.", "Los Angeles Times, August 2014", LAT_LAPD, "latimes")
r("schoolcraft", "An officer who recorded quotas was confined to a psychiatric ward", "United States", 40.6895, -73.9412, 2010, "reported",
  "New York officer Adrian Schoolcraft secretly recorded conversations at his station in 2008 and 2009. The tapes were evidence of arrest quotas and of crimes being under-reported to improve the statistics. After he raised his concerns, officers entered his home and he was committed to a psychiatric facility for six days.",
  "The officer who reported the practice was the one detained.", "The Village Voice, The NYPD Tapes, 2010, as summarised in the article Adrian Schoolcraft", WP_SCHOOL, "nypd")
r("hillsborough", "164 police statements altered after 97 deaths", "United Kingdom", 53.4114, -1.5006, 2012, "inquiry",
  "Ninety-seven people died as a result of the crush at Hillsborough stadium in 1989. The Hillsborough Independent Panel found in 2012 that 164 police statements had been altered, 116 of them to remove or change negative comments about South Yorkshire Police. An inquest jury ruled in 2016 that the victims were unlawfully killed. Three men tried over the alterations were found not guilty in 2021.",
  "The police version stood for 23 years.", "Hillsborough Independent Panel report, September 2012", WP_HILLS, "syp")
r("lancetpol", "Death records missed 55.5 per cent of police killings", "United States", 47.6553, -122.3035, 2021, "study",
  "Researchers compared the United States' death certificate system with three independent lists of people killed by police for 1980 to 2018. They estimated 30,800 deaths from police violence, of which the death certificates recorded 13,700. The remaining 17,100, or 55.5 per cent, were classified as something else.",
  "The official record holds fewer than half of the people killed by police.", "GBD 2019 Police Violence US Subnational Collaborators, The Lancet, October 2021", LANCET_POL, "ihme")
r("fe", "31,496 deaths in police encounters, 2000 to 2021", "United States", 39.53, -119.81, 2021, "study",
  "Fatal Encounters is a public list of deaths during encounters with police in the United States, built from news reports and public records. It holds 31,496 deaths with coordinates from 2000 to 2021, including deaths in vehicle pursuits.",
  "The fullest list of deaths involving American police was compiled outside government.", "Fatal Encounters", FE, "fe")
r("pkill", "Police killings counted for 65 countries and territories", "Venezuela", 10.49, -66.88, 2025, "study",
  "The fullest public list of killings by law enforcement gives 5,286 for Venezuela in 2019, at least 6,069 for the Philippines from 2016 to 2021, 6,602 for Brazil in 2025, 1,087 for El Salvador in 2017, 1,096 for the United States in 2022, 3 for the United Kingdom and 2 for Japan.",
  "No international body keeps this count.", "List of countries with annual rates and counts for killings by law enforcement officers", WP_POL)
r("stinson9", "104 officers charged over on-duty shootings in fourteen and a half years, 35 convicted", "United States", 41.3780, -83.6400, 2019, "study",
  "From the start of 2005 to 24 June 2019, 104 non-federal officers in the United States were arrested for murder or manslaughter over an on-duty shooting. Thirty-five had been convicted of a crime, 15 by guilty plea and 20 by jury.",
  "Fewer than three officers a year are convicted over a shooting.", "Stinson and Wentzlof, research brief no. 9, Bowling Green State University, 2019", STINSON9, "bgsu")
r("encounters", "Hundreds of alleged fake encounters counted in India, thousands of deaths in Pakistan", "India", 28.5746, 77.2114, 2018, "official",
  "India's National Human Rights Commission counted 440 alleged fake encounters from 2002 to 2008 and 555 from October 2009 to February 2013. The Human Rights Commission of Pakistan counted 3,345 people killed in 2,117 alleged police encounters from January 2014 to May 2018.",
  "A report of a shootout is the standard account of a killing in custody.", "National Human Rights Commission of India; Human Rights Commission of Pakistan", WP_ENC, "nhrc")
r("rab", "An elite police unit accused of more than a thousand killings", "Bangladesh", 23.8512, 90.4086, 2021, "official",
  "Bangladesh's Rapid Action Battalion was formed in 2004. An estimated 1,062 people were killed by it between 2004 and 2008, and in 2010 its commander attributed 622 deaths to crossfire. Human Rights Watch recorded more than 600 enforced disappearances by security forces from 2009 to 2023. The United States placed the unit under sanctions on 10 December 2021.",
  "The unit's own word for the deaths was crossfire.", "US Treasury designation, 10 December 2021; sources collected in the article Rapid Action Battalion", WP_RAB, "rab")
r("pdw", "6,229 people killed in police anti-drug operations", "Philippines", 14.6096, 121.0537, 2022, "official",
  "The Philippine government's own count of people killed in official anti-drug operations stood at 6,229 on 30 March 2022. Other estimates of the total killed in the campaign, including by unidentified gunmen, run from 20,000 to 30,000.",
  "The official figure counts only deaths the police acknowledge as theirs.", "Philippine government figures, as collected in the article Philippine drug war", WP_PDW, "pnp")
r("ap_sex", "About 1,000 officers lost their licences for sex offences in six years", "United States", 40.7128, -74.0146, 2015, "reported",
  "The Associated Press found about 1,000 officers who lost their licences from 2009 to 2014: some 550 for sexual assault, including rape and the extortion of sex under threat of arrest, and some 440 for other sex offences or misconduct. About a third of the cases involved juveniles. Nine states and the District of Columbia either did not decertify officers or gave no information.",
  "The count leaves out the states that could not or would not remove an officer's licence.", "Associated Press, 1 November 2015", AP_SEX, "ap")
r("holtzclaw", "An officer chose victims from police records", "United States", 35.4676, -97.5164, 2016, "ruling",
  "Oklahoma City officer Daniel Holtzclaw was convicted on 18 counts, including rape, against eight women and sentenced in January 2016 to 263 years. Police said he ran background checks to find women with warrants or criminal records.",
  "The police database was used to find women unlikely to be believed.", "Oklahoma court judgment, sentence January 2016", WP_HOLTZ)
r("couzens", "An officer used his warrant card and handcuffs to abduct and murder a woman", "United Kingdom", 51.4615, -0.1380, 2021, "inquiry",
  "On 3 March 2021 Wayne Couzens, an armed officer of the Metropolitan Police, showed his warrant card, handcuffed Sarah Everard under a false arrest, and raped and murdered her. He received a whole life sentence. An indecent exposure report in 2015 had not been acted on. The Angiolini Inquiry concluded that he should never have been a police officer.",
  "Warning signs were reported to police and missed.", "Sentence of 30 September 2021; Angiolini Inquiry", WP_COUZENS, "met")
r("carrick", "An armed officer given 36 life sentences for rapes over many years", "United Kingdom", 51.5028, -0.1247, 2023, "ruling",
  "David Carrick, of the same armed Metropolitan Police unit as Wayne Couzens, pleaded guilty to 49 charges in December 2022 and to four more rape charges in January 2023. He received 36 life sentences in February 2023.",
  "He remained an armed officer throughout.", "Guilty pleas of December 2022 and January 2023; sentence of February 2023", WP_CARRICK, "met")
r("ap_db", "Police databases misused for personal ends hundreds of times in two years", "United States", 39.7392, -104.9903, 2016, "reported",
  "The Associated Press found that officers and police employees who misused confidential databases were dismissed, suspended or resigned more than 325 times between 2013 and 2015, and received lesser discipline more than 250 times. It called the tally unquestionably an undercount. Searches were run on romantic partners, business associates, neighbours and journalists. A Minnesota state audit reported in 2013 found more than half of the state's 11,000 officers had misused driver data.",
  "Records collected to catch offenders are used to look up people officers know.", "Associated Press, 28 September 2016", AP_DB, "ap")
r("spycops", "About 140 undercover officers spied on more than 1,000 political groups", "United Kingdom", 51.5194, -0.1004, 2015, "inquiry",
  "The Undercover Policing Inquiry is examining two disbanded units, the Special Demonstration Squad and the National Public Order Intelligence Unit. About 140 undercover officers spied on more than 1,000 political groups over more than forty years from 1968. It is examining allegations that officers deceived women into intimate relationships and used the identities of dead children. The Metropolitan Police has apologised to women who were deceived.",
  "People who had broken no law were watched for decades.", "Undercover Policing Inquiry, England and Wales", WP_UPI, "upi")
r("connolly", "An FBI agent convicted of murder for protecting his informant", "United States", 42.3601, -71.0589, 2009, "ruling",
  "FBI agent John Connolly was the handler of gang leader James 'Whitey' Bulger. He tipped Bulger off to investigations, falsified reports and took bribes. He was sentenced to 10 years for racketeering in 2002 and to 40 years for second-degree murder, over a killing that followed one of his warnings.",
  "The informant arrangement protected the criminal from the police.", "Court convictions for racketeering (2002) and second-degree murder (sentenced 2009)", WP_CONNOLLY, "fbi")
r("gobbo", "A defence barrister informed on her own clients for police, affecting 1,011 cases", "Australia", -37.8226, 144.9520, 2020, "inquiry",
  "Victoria Police registered defence barrister Nicola Gobbo as an informant in 1995, 1999 and 2005, and she went on supplying information about her own clients until 2012. A royal commission put the number of cases that may be affected at 1,011. Appeal judges described the police conduct as reprehensible.",
  "Police ran the lawyer of the people they were prosecuting.", "Royal Commission into the Management of Police Informants, Victoria", WP_GOBBO, "vicpol")
r("stings", "Informants played an active part in the plot in almost 30 per cent of informant-based terrorism cases", "United States", 40.7484, -73.9857, 2014, "study",
  "Human Rights Watch reported that nearly 50 per cent of the more than 500 federal counter-terrorism convictions since 2001 came from informant-based cases, and that almost 30 per cent of those were sting operations in which the informant played an active role in the plot.",
  "Some of the crimes prosecuted were set in motion by the informant.", "Human Rights Watch, Illusion of Justice, July 2014", HRW_STING, "hrw")
r("sea_map", "People inside the state score 6 or more out of 10 as organised criminals in 118 countries", "Switzerland", 46.2044, 6.1432, 2025, "study",
  "The Global Organized Crime Index 2025 scores 193 countries from 1 to 10 for the influence of state-embedded actors, meaning people within the state apparatus who take part in or protect organised crime. Sixty-one countries scored 8 or more and 118 scored 6 or more.",
  "In most countries, organised crime includes people with authority over the police.", "Global Initiative Against Transnational Organized Crime, Global Organized Crime Index 2025", GITOC, "gitoc")
r("iguala", "Police handed 43 students to a drug gang", "Mexico", 18.3449, -99.5398, 2022, "inquiry",
  "On 26 September 2014, 43 students of the Ayotzinapa teachers' college disappeared in Iguala. Police from Iguala and Cocula took them into custody and handed them to the Guerreros Unidos gang. A government truth commission in 2022 called the disappearances a state crime, citing the involvement of local, state and federal authorities. Former attorney general Jesús Murillo Karam was arrested in August 2022.",
  "The disappearance was carried out by police and covered up by prosecutors.", "Mexican government truth commission report, August 2022", WP_IGUALA)
r("lasd_rand", "16 per cent of sheriff's department staff surveyed had been asked to join a deputy clique", "United States", 34.0098, -118.4912, 2021, "study",
  "RAND surveyed the Los Angeles County Sheriff's Department about secretive groups of deputies, which it calls subgroups. Of 1,608 respondents, 16 per cent said they had been asked to join one, a quarter of them in the last five years.",
  "The groups were still recruiting at the time of the survey.", "RAND Corporation, research report RR-A616-1, 2021", RAND_LASD, "rand")
r("meng", "A president of Interpol jailed for bribery", "China", 39.9075, 116.4075, 2020, "ruling",
  "Meng Hongwei was a vice-minister of public security of China from 2004 and president of Interpol from November 2016 to October 2018. He admitted accepting bribes of more than 14.5 million yuan and was sentenced on 21 January 2020 to thirteen and a half years.",
  "The head of the world police body was taking bribes at home.", "Chinese court judgment, 21 January 2020", WP_MENG, "interpol")
r("sunlijun", "A vice-minister of public security given a suspended death sentence", "China", 39.9042, 116.4028, 2022, "ruling",
  "Sun Lijun, a vice-minister of public security of China from 2018 to 2020, was found to have taken bribes worth more than 646 million yuan and received a suspended death sentence on 23 September 2022.",
  "A second official at the top of the same ministry within three years.", "Changchun Intermediate People's Court, 23 September 2022", WP_SUN, "mps")
r("lewis", "A state police commissioner jailed for corruption", "Australia", -27.4698, 153.0251, 1991, "ruling",
  "Terry Lewis, commissioner of the Queensland police, was convicted and jailed for corruption and forgery as a result of the Fitzgerald Inquiry, and stripped of his knighthood.",
  "The corruption the inquiry found ran to the commissioner.", "Conviction following the Fitzgerald Inquiry", WP_LEWIS, "qps")
r("kerik", "A former New York police commissioner pleaded guilty to eight federal crimes", "United States", 40.7122, -74.0019, 2009, "ruling",
  "Bernard Kerik, a former commissioner of the New York Police Department, pleaded guilty in 2009 in the Southern District of New York to eight federal felony charges.",
  "The commissioner of the largest American force became a convicted felon.", "US v. Kerik, S.D.N.Y., plea 2009", WP_KERIK, "nypd")
r("baca", "The sheriff of Los Angeles County convicted of obstruction", "United States", 34.0563, -118.2437, 2017, "ruling",
  "Lee Baca, sheriff of Los Angeles County from 1998 to 2014, was convicted in 2017 of felony obstruction of justice and of lying to the FBI.",
  "The head of the largest American sheriff's department was convicted of obstructing justice.", "US v. Baca, C.D. Cal., verdict 2017", WP_BACA, "lasd")
r("nij2000", "61 per cent of officers said police do not always report serious crimes by other police", "United States", 38.8949, -77.0218, 2000, "official",
  "A survey of 925 randomly selected officers from 121 departments found that 52.4 per cent agreed it is not unusual for officers to turn a blind eye to improper conduct by colleagues, 61 per cent said officers do not always report even serious criminal violations involving abuse of authority by fellow officers, and 67.4 per cent said officers who report misconduct are likely to be given the cold shoulder.",
  "Officers describe silence as the normal response to a colleague's crime.", "National Institute of Justice, Research in Brief, May 2000", NIJ_CODE, "nij")
r("mollen", "A commission found New York's police had failed at every level to root out corruption", "United States", 40.7128, -74.0060, 1994, "inquiry",
  "The Mollen Commission, appointed in 1992, found that the New York Police Department had failed at every level to root out corruption and had tolerated a culture that encouraged misconduct and concealed lawlessness by officers. Its 1994 report described the corruption of the time as brutality, theft, abuse of authority and active police criminality.",
  "The department's own controls were found not to work.", "Commission to Investigate Allegations of Police Corruption, report July 1994", WP_MOLLEN, "nypd")
r("fitzgerald", "An inquiry ended with a police commissioner and three ministers in prison", "Australia", -27.4698, 153.0251, 1989, "inquiry",
  "The Fitzgerald Inquiry into police corruption in Queensland led to the resignation of the state premier and the jailing of three former ministers and the police commissioner.",
  "Police corruption was tied to the government above it.", "Fitzgerald Inquiry, Queensland", WP_FITZ, "qps")
r("wood", "A royal commission found police corruption systemic and entrenched", "Australia", -33.8688, 151.2093, 1997, "inquiry",
  "The Royal Commission into the New South Wales Police Service, 1994 to 1997, found corruption to be systemic and entrenched, including regular bribes to detectives, drug trafficking, evidence tampering and serious assaults. Hundreds of officers were compelled to resign.",
  "The corruption was a system and not a few individuals.", "Royal Commission into the New South Wales Police Service, final report May 1997", WP_WOOD, "nswpf")
r("tiberius", "An internal report on organised crime infiltrating London's police", "United Kingdom", 51.5028, -0.1247, 2002, "reported",
  "Operation Tiberius was a 2002 internal Metropolitan Police report on corruption by organised crime, leaked by The Independent in January 2014. It records that 19 former and 42 then-serving officers were investigated for alleged corruption.",
  "The force had the findings for twelve years before the public did.", "The Independent, January 2014", WP_TIBERIUS, "met")
r("morgan", "A panel found a form of institutional corruption in London's police", "United Kingdom", 51.4416, -0.0540, 2021, "inquiry",
  "The Daniel Morgan Independent Panel reported in 2021 on the handling of the unsolved 1987 murder of a private investigator. It found that the Metropolitan Police had a form of institutional corruption, which had concealed or denied failings in the case.",
  "The finding was about the institution and not one officer.", "Daniel Morgan Independent Panel report, 2021", WP_MORGAN, "met")
r("bjs2002", "About 8 per cent of complaints about police use of force were upheld", "United States", 38.8949, -77.0218, 2006, "official",
  "Large American law enforcement agencies received 26,556 citizen complaints about the use of force in 2002. About 8 per cent were sustained, meaning there was sufficient evidence to justify disciplinary action.",
  "More than nine complaints in ten led to no discipline.", "Bureau of Justice Statistics, Citizen Complaints about Police Use of Force, 2006", BJS_FORCE, "bjs")
r("fired", "451 of 1,881 dismissed officers won their jobs back", "United States", 38.9029, -77.0306, 2017, "reported",
  "The Washington Post obtained records from 37 of the largest police forces in the United States. They had dismissed 1,881 officers for misconduct since 2006, and 451 were reinstated after appeals required by union contracts, mostly decided by arbitrators.",
  "Almost one dismissal in four was reversed.", "The Washington Post, Fired/Rehired, August 2017", WAPO_FIRED, "wapo")
r("wandering", "3 per cent of Florida's officers had been dismissed by an earlier force", "United States", 41.3118, -72.9280, 2020, "study",
  "A study of every officer employed by almost 500 Florida agencies over thirty years found that in any given year an average of just under 1,100 officers who had previously been dismissed, 3 per cent of all officers in the state, were working for another agency.",
  "Dismissal by one force does not end a police career.", "Grunwald and Rappaport, The Wandering Officer, Yale Law Journal, 2020", YALE_WANDER, "yale")
r("schwartz", "Officers paid 0.02 per cent of the damages awarded against them", "United States", 34.0729, -118.4382, 2014, "study",
  "A study of 44 large American law enforcement agencies found that from 2006 to 2011 plaintiffs were awarded more than 735 million dollars in about 9,225 police misconduct cases. Officers contributed to 0.41 per cent of the cases and paid 0.02 per cent of the money. Governments paid about 99.98 per cent, and officers paid none of the punitive damages.",
  "A court judgment against an officer is paid by the public.", "Joanna C. Schwartz, Police Indemnification, 89 N.Y.U. Law Review 885, 2014", SCHWARTZ, "ucla")
r("wapo_settle", "More than 3.2 billion dollars paid over police misconduct by 25 departments in a decade", "United States", 38.9029, -77.0306, 2022, "reported",
  "The Washington Post collected nearly 40,000 payments by 25 of the largest police and sheriff's departments from 2010 to 2020, totalling more than 3.2 billion dollars. About 1.5 billion involved officers with more than one paid claim. More than 7,600 officers had repeat payments, and more than 1,200 had five or more.",
  "Half of the money was paid for officers who had already cost the public before.", "The Washington Post, March 2022", WAPO_SETTLE, "wapo")
r("settle538", "29 cities paid 2.98 billion dollars in ten years", "United States", 40.7128, -74.0060, 2021, "study",
  "FiveThirtyEight and The Marshall Project obtained records of police misconduct settlements from American cities for 2010 to 2019. The 29 cities with usable amounts paid 2.98 billion dollars: New York 1.70 billion, Chicago 468 million and Los Angeles 304 million. The compilers caution that cities record these payments differently.",
  "The bill for misconduct is published city by city and paid by residents.", "FiveThirtyEight and The Marshall Project, police-settlements data, 2021", PS538, "marshall")

# ---------------------------------------------------------------- CAP: records from the compiled case list
_cap = json.load(open(os.path.dirname(os.path.abspath(__file__)) + "/../drug-trade-src/data/capture.json"))["cases"]
def cap(k, match, n, c, status, inside, url="", org=""):
    m = [x for x in _cap if match in x["n"]]; assert len(m) == 1, (match, len(m)); x = m[0]
    R[k] = dict(n=n, c=c, lat=x["lat"], lng=x["lng"], y=x["y"], status=status, d=x["d"], inside=inside, cite=x["cite"], url=url, org=org, who="")
cap("gttf", "Gun Trace Task Force", "Eight officers of one Baltimore squad convicted of racketeering", "United States", "ruling", "An elite squad robbed the people it was sent to police.", org="bpd")
cap("prinsloo", "Prinsloo", "A police colonel sold about two thousand police guns to gangs", "South Africa", "ruling", "Guns from police stores were used in more than a thousand shootings.", org="saps")
cap("minahasa", "Minahasa", "A police general convicted of selling seized methamphetamine", "Indonesia", "ruling", "The officer about to command the capital's police was dealing in seized drugs.", org="polri")
cap("ninja", "ninja cops", "Officers resold part of the drugs they seized, and the police chief resigned", "Philippines", "inquiry", "The practice was common enough to have a name.", org="pnp")
cap("guardshack", "Guard Shack", "89 officers charged with guarding cocaine deals", "United States", "ruling", "The FBI called it the largest police corruption case in its history.")
cap("watts", "Ronald Watts", "More than 200 convictions cancelled after a sergeant's team framed residents", "United States", "ruling", "People who would not pay were charged with crimes.", org="cpd")
cap("pct30", "30th Precinct", "33 officers of one station arrested and about 125 convictions cancelled", "United States", "ruling", "A whole station was robbing dealers and lying in court.", org="nypd")
cap("camden", "Camden narcotics", "About 200 cases dismissed after a drug squad planted evidence", "United States", "ruling", "The city later dissolved its police department.")
cap("golunov", "Golunov", "Five drug squad officers convicted of planting drugs on a journalist", "Russia", "ruling", "A rare case in which the planting of drugs by serving officers reached a verdict.", org="mvd")
cap("mexmuni", "Municipal police forces disbanded", "Whole town police forces disbanded for working for traffickers", "Mexico", "official", "The remedy is administrative, so almost none of it produces a conviction.")
cap("milicia", "Militia and elected office", "Militias begun by off-duty police hold territory in Rio de Janeiro", "Brazil", "ruling", "Former police tax the residents of the areas they control.", org="pmerj")
cap("susurluk", "Susurluk", "A deputy police chief and a wanted trafficker died in the same car", "Turkiye", "inquiry", "The crash exposed a working relationship that produced almost no convictions.")
cap("png", "Criminals in uniform", "A police commissioner said there were criminals in uniform in his force", "Papua New Guinea", "official", "The officers alleged to have helped were not charged.")
cap("selebi", "Jackie Selebi", "A national police commissioner and Interpol president convicted of corruption", "South Africa", "ruling", "He held both posts while taking payments from a trafficker.", url=WP_SELEBI, org="saps")
cap("garcialuna", "Garcia Luna", "The head of Mexico's federal police convicted of working for a drug gang", "Mexico", "ruling", "The official leading the fight against the gangs was paid by one of them.", url=WP_GARCIA, org="sspmx")
cap("bonilla", "'El Tigre' Bonilla", "A national police chief sentenced to 19 years for cocaine trafficking", "Honduras", "ruling", "The chief of police provided protection for cocaine loads.")
cap("sanabria", "Sanabria", "The head of Bolivia's anti-drug police sentenced for cocaine trafficking", "Bolivia", "ruling", "The officer in charge of stopping the trade was in it.")
cap("castillo", "Adan Castillo", "The director of Guatemala's anti-drug police pleaded guilty to cocaine conspiracy", "Guatemala", "ruling", "He was arrested while on a training visit paid for by the United States.")
cap("hamel", "Hamel", "The head of Algeria's national police convicted of corruption", "Algeria", "ruling", "He was removed after a cocaine seizure exposed the network around him.")

# ---------------------------------------------------------------- added 26 December 2026
r("polcor_map", "In %(polcor_33)s of %(polcor_n)s countries at least a third of the public says most or all police are corrupt", "Ghana", 5.6508, -0.1870, 2025, "study",
  "The share of people who say most or all police officers are corrupt, for %(polcor_n)s countries: Afrobarometer's 2024/2025 round for 38 African countries, where the average was 48 per cent and the police came worst of eleven institutions, and Transparency International's Global Corruption Barometer country cards for Asia (2020), Latin America and the Caribbean (2019) and the European Union (2021). The highest figures are 82 per cent in Venezuela and 73 per cent in Sierra Leone; the lowest are 2 per cent in Finland and Sweden.",
  "The surveys ask about corruption in general and do not ask about any one practice.", "Afrobarometer, Policy Paper 112, Table 2; Transparency International, Global Corruption Barometer country cards", AB112, "afro")
r("duty_map", "What courts have ruled about a police duty to protect, for %(duty_n)s countries", "France", 48.5967, 7.7740, 2015, "ruling",
  "Four groups. The United States: no constitutional right to police protection (Castle Rock v. Gonzales, 2005). The United Kingdom: no duty of care in negligence, though a human rights claim can be brought (Michael, 2015). Forty-five other European countries bound by Osman v. United Kingdom (1998), and 20 countries of the Americas that accept the Inter-American Court of Human Rights, which ruled against Mexico in the Cotton Field case (2009). Canada and South Africa, where a national court has held the police or the state liable (Jane Doe, 1998; Carmichele, 2001).",
  "The groups describe leading rulings and are not a full account of any country's law. Countries outside the four groups were not examined.", "The rulings named, each with its own record in this list", OSMAN, "echr")
r("michael", "Britain's highest court ruled that police owed no duty of care to a woman who called the emergency number", "United Kingdom", 51.5005, -0.1283, 2015, "ruling",
  "Joanna Michael, of Cardiff, called 999 shortly before she was murdered by a former partner, and the police responded slowly. The Supreme Court held by five votes to two that the police owed her no duty of care in negligence. It allowed a claim under the Human Rights Act and Article 2 of the European Convention on Human Rights to go to trial.",
  "The ruling follows Hill v. Chief Constable of West Yorkshire (1988), in which the House of Lords reached the same result.", "Michael v. Chief Constable of South Wales Police [2015] UKSC 2", MICHAEL, "uksc")
r("osman", "The European court ruled that a state must act on a real and immediate risk to life that it knows about", "France", 48.5967, 7.7740, 1998, "ruling",
  "In Osman v. United Kingdom, decided on 28 October 1998, the European Court of Human Rights held that the authorities must do all that can reasonably be expected of them to avoid a real and immediate risk to life of which they know or ought to know. It found that the British police had not known of such a risk in the case before it, so there was no violation of the right to life.",
  "The test binds the 46 member states of the Council of Europe. It is a duty on the state, tested after the event.", "Osman v. United Kingdom, European Court of Human Rights, 28 October 1998", OSMAN, "echr")
r("cottonfield", "The Inter-American court held Mexico responsible for failing to act when three young women went missing", "Costa Rica", 9.9281, -84.0907, 2009, "ruling",
  "Claudia Ivette González, aged 20, Esmeralda Herrera Monreal, 15, and Laura Berenice Ramos Monárrez, 17, disappeared in Ciudad Juárez in 2001 and were found dead in a cotton field on 6 November that year. In its judgment of 16 November 2009 the Inter-American Court of Human Rights held Mexico responsible for failing to act with due diligence to prevent, investigate and punish what was done to them, once their families had reported them missing.",
  "Twenty countries of the Americas accept the court's jurisdiction. The United States and Canada do not.", "González et al. (Cotton Field) v. Mexico, Inter-American Court of Human Rights, Series C No. 205", COTTON, "iacthr")
r("janedoe", "A Toronto court held police liable for not warning women about a rapist they knew of", "Canada", 43.6532, -79.3832, 1998, "ruling",
  "A woman known as Jane Doe was sexually assaulted in 1986 by a man who entered her flat from the balcony. She was his fifth victim in one neighbourhood. Police knew a serial rapist was attacking women who lived alone in flats with balconies that could be climbed, and chose not to warn them. In 1998 an Ontario court found the police liable in negligence and for breaching her rights under the Canadian Charter.",
  "One of the few rulings anywhere in which the police themselves were made to pay for failing to protect.", "Doe v. Metropolitan Toronto (Municipality) Commissioners of Police, Ontario Court (General Division), 1998", JANEDOE)
r("carmichele", "South Africa's Constitutional Court ruled the state can be liable for failing to protect a person", "South Africa", -26.1887, 28.0432, 2001, "ruling",
  "In Carmichele v. Minister of Safety and Security the Constitutional Court found that the state could be held liable for damages arising out of the unlawful omissions of its servants, in a case brought by a woman attacked by a man who was awaiting trial.",
  "The duty was drawn from the constitution's protection of life, dignity and security.", "Carmichele v. Minister of Safety and Security 2001 (4) SA 938 (CC)", CARMICHELE)
r("convict_region", "Four people convicted for every ten homicide victims worldwide, and fewer than two in the Americas", "Austria", 48.2350, 16.4170, 2021, "official",
  "The United Nations Office on Drugs and Crime sets the number of people convicted of homicide beside the number of victims. Across 82 countries with figures for 2021 there were four convictions for every ten victims: about eight in Europe, about six in Asia and fewer than two in the Americas. In 43 countries with long records, convictions fell from 47 for every 100 homicides in 2007 to 39 in 2016.",
  "Homicide is the crime most likely to be investigated, so the figure for other crimes is lower.", "UNODC, Global Study on Homicide 2023", GSH, "unodc")
r("ew_outcomes", "5.7 per cent of crimes recorded in England and Wales led to a charge", "United Kingdom", 51.4960, -0.1296, 2023, "official",
  "In the year ending March 2023, 5.7 per cent of the crimes recorded by police in England and Wales, excluding fraud and computer misuse, resulted in a charge or summons. In the year ending March 2015 the figure was 16 per cent. The most common reason for closing a case was that no suspect had been identified, at 39.3 per cent.",
  "The count starts from crimes the police recorded, so crimes left unrecorded are not in it.", "Home Office, Crime outcomes in England and Wales 2022 to 2023", EW_OUT)
r("envipe", "93.2 per cent of crimes in Mexico were never reported or never investigated", "Mexico", 21.8853, -102.2916, 2024, "official",
  "Mexico's national statistics office estimates from its yearly victim survey that 33.5 million crimes were committed in 2024. Only 9.6 per cent were reported, and an investigation file was opened for 6.8 per cent of the total. The remaining 93.2 per cent is what the office calls the hidden figure.",
  "The year before it was 92.9 per cent.", "INEGI, Encuesta Nacional de Victimización y Percepción sobre Seguridad Pública (ENVIPE) 2025", ENVIPE)
r("governing", "Nearly 600 American towns and counties take more than a tenth of their budget from fines", "United States", 38.9072, -77.0369, 2019, "reported",
  "Governing magazine compiled the accounts of thousands of local governments. Fines and forfeitures supplied more than 10 per cent of general fund revenue in nearly 600 jurisdictions, more than 20 per cent in at least 284 of them, and more than half in 80. Georgia had 52 localities above 20 per cent and Louisiana 49.",
  "Twenty per cent is the limit Missouri set after the federal report on Ferguson.", "Governing, Addicted to Fines (2019)", GOVERNING)
r("nre_groups", "At least 1,840 people cleared in 15 groups after officers were found framing suspects", "United States", 42.2742, -83.7397, 2017, "study",
  "The National Registry of Exonerations keeps a list of group exonerations: people cleared together because police officers had systematically framed them, usually by planting drugs. In 2017 the list had 15 groups in 13 cities and counties and at least 1,840 people. The largest were Philadelphia (812 in 2013 to 2016, and about 230 in 1995 to 1998), Camden (193), Los Angeles (about 156), Oaklyn, New Jersey (155, for drunk driving), Oakland (76), Benton Harbor (at least 69) and Louisville (about 50). By 2022 the registry counted 17 groups.",
  "The registry notes that most of the people framed pleaded guilty, and that they were overwhelmingly Black or Hispanic.", "National Registry of Exonerations, Group Exonerations and Race (2017), table", NRE_GROUP, "nre")
r("hrw_license", "Police reports claimed self-defence in all 24 Philippine police shootings that one inquiry examined", "Philippines", 14.5995, 120.9842, 2017, "reported",
  "Human Rights Watch examined 24 incidents between October 2016 and January 2017 in which Philippine police killed 32 people. The official police reports invariably claimed self-defence. Witnesses described unarmed people shot in custody, and the organisation found that police routinely planted guns, spent ammunition and drug packets beside the bodies.",
  "No officer had been meaningfully investigated for any of them when the report was published.", "Human Rights Watch, 'License to Kill' (March 2017)", HRW_LICENSE, "hrw")
r("danziger", "Five New Orleans officers convicted over the cover-up of the Danziger Bridge shootings", "United States", 30.0080, -90.0270, 2011, "ruling",
  "On 4 September 2005, days after Hurricane Katrina, New Orleans police shot a group of people on the Danziger Bridge. Officers reported that at least four suspects had been firing at them. A federal jury convicted five officers in 2011 of charges related to the cover-up and to depriving the victims of their civil rights. The convictions were set aside, and in 2016 the five pleaded guilty and received sentences of three to twelve years.",
  "A federal prosecutor called it the most significant police misconduct prosecution since the Rodney King case.", "United States v. Bowen et al., Eastern District of Louisiana", WP_DANZIGER)

GLOSS = {
 "bribe": "Money or a favour given to an official to do something, or to not do something, that the official should have done anyway.",
 "bribes": "Money or favours given to officials to do something, or to not do something, that they should have done anyway.",
 "civil forfeiture": "A legal process in which the government takes property it says is linked to a crime, without having to convict the owner.",
 "forfeiture": "The taking of property by the government because it is said to be linked to a crime.",
 "perjury": "Lying after swearing to tell the truth, in court or in a sworn written statement. It is a crime.",
 "warrant": "A judge's written permission for police to search a place or arrest a person.",
 "warrants": "A judge's written permissions for police to search a place or arrest a person.",
 "informant": "A person, often a criminal, who secretly gives police information about others.",
 "informants": "People, often criminals, who secretly give police information about others.",
 "arbitrator": "A person from outside, usually a lawyer, who is given the power to settle a dispute between an employer and an employee.",
 "racketeering": "Running an organised scheme to make money by crime, such as extortion or robbery.",
 "exonerations": "Cases in which a person convicted of a crime was later officially cleared.",
 "quotas": "Fixed numbers of tickets or arrests that officers are told to produce in a set time.",
 "custody": "Being held by the police or in a prison.",
 "reparations": "Payments made to people to make up for a wrong done to them.",
 "militias": "In Rio de Janeiro, armed groups, begun by off-duty and former police, that control neighbourhoods and charge residents for protection and services.",
 "indemnified": "Covered by an employer, which pays a legal bill on the employee's behalf.",
 "duty of care": "A legal obligation to take reasonable care for another person, which that person can sue over if it is broken.",
 "due diligence": "The care that a government is legally expected to take to prevent a harm it knows about, and to investigate it afterwards.",
 "sanctions": "Penalties placed by one government on a foreign person or body, such as freezing its money.",
}
