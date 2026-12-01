# -*- coding: utf-8 -*-
# Documented records: the evidence the story rests on. One source each. Coordinates are the city the record concerns or the body that published it.
R = {}
def r(k, n, c, lat, lng, y, status, d, inside, cite, url, org="", who=""):
    R[k] = dict(n=n, c=c, lat=lat, lng=lng, y=y, status=status, d=d, inside=inside, cite=cite, url=url, org=org, who=who)
US, UK = "United States", "United Kingdom"
W = "https://en.wikipedia.org/wiki/"

r("unodc2023", "About 458,000 people were killed in 2021", "Austria", 48.2350, 16.4160, 2023, "official",
  "The UN Office on Drugs and Crime estimated about 458,000 victims of intentional homicide in 2021, an average of 52 an hour. In most years since 2000 the number has been between 400,000 and 450,000. The Americas had the highest rate, 15 per 100,000 people, and Africa the highest number, 176,000.",
  "This is the size of the caseload that the chain of single desks has to carry each year, counting only deaths recorded as killings.",
  "UNODC, Global Study on Homicide 2023, press release, 8 December 2023", "https://unis.unvienna.org/unis/pressrels/2023/uniscp1165.html", "unodc", "UN Office on Drugs and Crime")
r("unodc2013", "43 people convicted for every 100 homicide victims", "Austria", 48.2340, 16.4180, 2014, "official",
  "Using figures from 60 countries for 2011 or the latest year, the UN Office on Drugs and Crime found that police identified a suspect in a little over 60 per cent of homicides. About 80 per cent of cases were cleared in Asia, 85 per cent in Europe and about 50 per cent in the Americas. Worldwide 43 people were convicted for every 100 victims, and 24 in the Americas.",
  "Fewer than half of recorded killings reach the last desk in the chain, and in the region with the most killings it is one in four.",
  "UNODC, findings of the Global Study on Homicide 2013 on the police and judicial response, 8 May 2014", "https://www.unodc.org/unodc/en/frontpage/2014/May/police-judicial-response-to-homicide-found-to-be-prompt-albeit-with-marked-regional-disparities.html", "unodc", "UN Office on Drugs and Crime")
r("whocrvs", "Two-thirds of deaths are never registered", "Switzerland", 46.2330, 6.1340, 2024, "official",
  "The World Health Organization's page on civil registration states that an estimated two-thirds of deaths worldwide are never registered and so are not counted in vital statistics.",
  "A death with no record cannot be counted as a homicide, examined or reopened.",
  "World Health Organization, Civil registration and vital statistics", "https://www.who.int/data/data-collection-tools/civil-registration-and-vital-statistics-(crvs)", "who", "World Health Organization")
r("garbage", "Between 7 and 66 per cent of recorded causes of death are unusable", "Australia", -37.7990, 144.9610, 2020, "research",
  "A study of 20 national datasets from the World Health Organization's mortality database measured the share of deaths given a so-called garbage code, a cause that is not a valid underlying cause of death or is ill-defined. The share ranged from 7 to 66 per cent between countries.",
  "Even where a death is registered, the cause written down often says nothing about what happened.",
  "Iburg and others, Are cause of death data fit for purpose? Evidence from 20 countries, PLOS ONE, 2020", "https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0237539", "", "PLOS ONE")
r("shipman", "A family doctor certified the deaths of at least 218 patients he had killed", UK, 53.4513, -2.0794, 2005, "official",
  "The Shipman Inquiry concluded that Harold Shipman, a family doctor in Hyde near Manchester, killed at least 218 patients between 1975 and 1998; its chair later estimated about 250. He often signed the death certificates himself. Other doctors countersigned his cremation forms; they were later charged with misconduct and acquitted. He was caught after a victim's daughter questioned a forged will and an exhumation found the drug diamorphine.",
  "Where the person who certifies a death is trusted without a second look, that person can kill for decades and leave a clean record.",
  "Wikipedia, Harold Shipman (summarising the Shipman Inquiry)", W + "Harold_Shipman", "", "The Shipman Inquiry")
r("bjs2018", "2,040 death offices, 890 autopsy doctors, 17 per cent accredited", US, 38.8990, -77.0200, 2021, "official",
  "The 2018 census of medical examiner and coroner offices in the United States found nearly 2,040 offices. More than 1.3 million deaths were referred to them that year and they accepted 605,000. They employed about 890 autopsy pathologists. About 17 per cent of offices were accredited.",
  "It is the only national count of who holds the certifier's desk, and it shows how thin the trained staff are against the caseload.",
  "US Bureau of Justice Statistics, Medical Examiner and Coroner Offices, 2018 (November 2021)", "https://bjs.ojp.gov/library/publications/medical-examiner-and-coroner-offices-2018", "bjs", "US Bureau of Justice Statistics")
r("sciam", "Nearly 80 per cent of American coroners are elected", US, 40.7400, -73.9900, 2022, "press",
  "Scientific American reported that nearly 80 per cent of coroners in the United States are elected, that in many states a candidate need only be of legal age with no felony conviction, that only 16 states and the District of Columbia have a centralised medical examiner system, and that there is no federal oversight. It described counties where the sheriff is also the coroner, and the resignation of two forensic pathologists in San Joaquin County, California, who said the sheriff-coroner shielded officers in custody deaths.",
  "The official who rules on a suspicious death is often a local politician without medical training, and sometimes the head of the police.",
  "Scientific American, Those who investigate premature deaths should have medical training", "https://www.scientificamerican.com/article/those-who-investigate-premature-deaths-should-have-medical-training/", "", "Scientific American")
r("bts", "Bone and tissue taken from bodies awaiting cremation and sold", US, 40.8500, -73.9700, 2005, "official",
  "Biomedical Tissue Services, a New Jersey company, was shut down by the US Food and Drug Administration in 2005. Its president and employees were charged with taking bone, organs and tissue from corpses awaiting cremation at funeral homes, forging consent forms and selling the parts to medical companies.",
  "The people who handle the dead can profit from them, and the evidence is destroyed by the same hands.",
  "Wikipedia, Biomedical Tissue Services", W + "Biomedical_Tissue_Services", "", "US Food and Drug Administration")
r("maryland", "Outside reviewers disagreed with 44 of 87 rulings on deaths in custody", US, 39.2904, -76.6122, 2025, "official",
  "An audit ordered by Maryland's attorney general examined rulings by the state medical examiner's office from 2003 to 2019. From more than 1,300 deaths in custody, 87 deaths during or after restraint were each reviewed by three independent forensic pathologists. In 44 cases at least one reviewer disagreed with the original manner of death. In 36 all three concluded the death should have been ruled a homicide. Excited delirium was cited in nearly half the cases. Deaths of Black people and deaths involving police restraint were significantly less likely to have been ruled homicides.",
  "When one office's rulings were finally checked by outsiders, more than half did not hold.",
  "Maryland Office of the Attorney General, press release on the audit of the Office of the Chief Medical Examiner, 15 May 2025", "https://www.marylandattorneygeneral.gov/press/2025/051525.pdf", "mdag", "Maryland Office of the Attorney General")
r("exd", "Excited delirium: a cause of death no major medical body recognises", US, 32.7800, -96.8000, 2023, "reference",
  "Excited delirium is not recognised by the World Health Organization, the International Classification of Diseases, the American Medical Association, the American Psychiatric Association or the National Association of Medical Examiners. The American College of Emergency Physicians endorsed it in 2009 and withdrew that approval in 2023. It is mainly applied to deaths in police custody, especially during restraint. Reuters found it listed in at least 276 deaths after taser use since 2000.",
  "A label with no accepted medical basis has let deaths under restraint be certified as something other than homicide.",
  "Wikipedia, Excited delirium", W + "Excited_delirium", "", "Reuters and medical bodies' statements")
r("lancet2021", "More than half of deaths from police violence missing from US death records", US, 47.6062, -122.3321, 2021, "research",
  "A study in The Lancet compared the United States National Vital Statistics System, which is built from death certificates, with three independent databases of people killed by police. It estimated 30,800 deaths from police violence from 1980 to 2018, of which 17,100, or 55.5 per cent, were not recorded as such in the official system. Black Americans were an estimated 3.5 times as likely to die from police violence as white Americans.",
  "The certifier's desk under-recorded killings by the state by more than half for forty years.",
  "GBD 2019 Police Violence US Subnational Collaborators, The Lancet, 2021", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8485022", "ihme", "Institute for Health Metrics and Evaluation")
r("philippines", "6,229 killed by the official count, 12,000 to 30,000 by others", "Philippines", 14.5995, 120.9842, 2022, "reference",
  "The Philippine government counted 6,229 people killed in its anti-drug campaign up to March 2022. Human rights groups and academics estimate that between 12,000 and 30,000 civilians were killed. The former president, Rodrigo Duterte, was arrested in March 2025 and sent to the International Criminal Court on charges of crimes against humanity.",
  "Where the state is the killer, the official count of the dead and the independent count are far apart.",
  "Wikipedia, Philippine drug war", W + "Philippine_drug_war", "", "Philippine government; rights groups")
r("autopsy", "Autopsy rates have fallen for decades", US, 39.0000, -77.1000, 2020, "reference",
  "In the United States the autopsy rate fell from 17 per cent of deaths in 1980 to 11.5 per cent in 1989. In England and Wales 22.5 per cent of deaths had a post-mortem in 2004. Germany's rate is below 5 per cent, while Sweden and Finland reach 20 to 30 per cent. In most Western countries hospital autopsies have declined every year since 1955. A systematic review found major diagnostic errors in about 25 per cent of autopsies historically.",
  "The one examination that leaves something to review is done on a small and shrinking share of deaths.",
  "Wikipedia, Autopsy", W + "Autopsy", "", "Published studies summarised by Wikipedia")
r("mexico", "More than 72,100 unidentified bodies", "Mexico", 19.4326, -99.1332, 2024, "press",
  "Reporters from Quinto Elemento Lab and A dónde van los desaparecidos counted more than 72,100 bodies that passed through Mexico's forensic services without being identified, as of September 2024. The federal government acknowledged about 52,000 in 2021 and called it a forensic crisis. The national statistics office found 53,347 bodies and remains in storage in 2022, 87.6 per cent of them unidentified. Official data in 2025 listed about 133,000 people as disappeared or not located.",
  "A body with no name has no certificate anyone will question and no case file.",
  "Quinto Elemento Lab and A dónde van los desaparecidos, 24 September 2024", "https://grupoanimal.mx/politica/sexenio-amlo-desaparecidos-cuerpos-sin-identificar", "quinto", "Quinto Elemento Lab")
r("dookhan", "21,587 cases dismissed after one chemist's fraud", US, 42.3090, -71.1020, 2017, "court",
  "Annie Dookhan worked at the Hinton State Laboratory in Boston from 2003 to 2012. She admitted reporting results for drug samples she had not tested and tampering with evidence. In April 2017 the Massachusetts Supreme Judicial Court ordered 21,587 cases dismissed. She pleaded guilty in 2013 and served about three years.",
  "One analyst's signature stood under more than twenty thousand convictions, and it took five years from her arrest to undo them.",
  "Massachusetts Supreme Judicial Court, press release, April 2017", "https://www.mass.gov/news/supreme-judicial-court-dismisses-over-21000-cases-affected-by-the-breach-at-the-hinton-state-laboratory-institute", "", "Massachusetts Supreme Judicial Court")
r("farak", "About 6,000 more cases dropped over a second chemist", US, 42.3732, -72.5199, 2017, "press",
  "Sonja Farak, a chemist at the Massachusetts state laboratory in Amherst, was arrested in 2013 and pleaded guilty to stealing drugs from the laboratory. In 2017 prosecutors said they would dismiss about 6,000 cases tied to her work, a number expected to grow.",
  "The same state had a second analyst whose work could not be trusted, at a different laboratory, in the same years.",
  "Reuters, Massachusetts prosecutors to toss 6,000 cases tied to drug chemist, 2017", "https://news.yahoo.com/massachusetts-prosecutors-toss-6-000-cases-tied-drug-033810910.html", "", "Reuters")
r("gilchrist", "Twelve executed before a police chemist's work was reviewed", US, 35.4676, -97.5164, 2001, "reference",
  "Joyce Gilchrist was a forensic chemist for the Oklahoma City police for 21 years and worked on more than 3,000 cases. Her evidence helped lead to 23 death sentences, and 12 of those people were executed. She was fired in 2001 for flawed work and never charged with a crime. The state reviewed more than 1,700 of her cases.",
  "The evidence could be reviewed. Twelve of the people it was used against could not be brought back.",
  "Wikipedia, Joyce Gilchrist", W + "Joyce_Gilchrist", "", "Oklahoma state review")
r("zain", "As many as 134 wrongful convictions tied to one blood analyst", US, 38.3498, -81.6326, 1993, "court",
  "Fred Zain was a forensic serology technician for the West Virginia state police from 1977 and for Bexar County, Texas, from 1989. As many as 134 wrongful convictions were linked to him in West Virginia. In 1993 the state's Supreme Court called his actions a corruption of the legal system.",
  "An analyst who moved to another state took the same failure with him.",
  "Wikipedia, Fred Zain", W + "Fred_Zain", "", "Supreme Court of Appeals of West Virginia")
r("smith", "Substantial problems in 20 of 44 child-death autopsies", "Canada", 43.6570, -79.3870, 2008, "official",
  "Charles Smith was head of forensic pathology at Toronto's Hospital for Sick Children from 1982 to 2003 and performed more than 1,000 autopsies on children. A review of 44 of his cases found substantial problems in 20. Thirteen of the 44 had led to criminal charges and convictions. A public inquiry found that he actively misled his superiors.",
  "One pathologist's opinion on how a child died was enough to convict a parent.",
  "Wikipedia, Charles Smith (pathologist)", W + "Charles_Smith_(pathologist)", "", "Goudge Inquiry, Ontario")
r("motherisk", "Hair tests used in about 16,000 child-protection cases found unreliable", "Canada", 43.6590, -79.3900, 2015, "official",
  "The Motherisk laboratory at Toronto's Hospital for Sick Children tested hair for drugs and alcohol from the early 1990s to April 2015. Its tests were requested in about 16,000 child-protection cases and sometimes used in criminal proceedings. A 2015 review led by a retired judge found the testing inadequate and unreliable.",
  "One laboratory's method decided whether thousands of families kept their children.",
  "Wikipedia, Motherisk", W + "Motherisk", "", "Lang review, Ontario")
r("randox", "More than 10,000 cases reviewed after data tampering arrests", UK, 53.4808, -2.2426, 2017, "reference",
  "In 2017 two employees of Randox Testing Services in Manchester were arrested on suspicion of tampering with data. Police reviewed more than 10,000 cases, and in 2021 Greater Manchester Police said up to 27,000 could be affected. By November 2017 about 50 prosecutions for driving offences had been dropped.",
  "A private laboratory that tests for many police forces is a single point for all of them.",
  "Wikipedia, Randox", W + "Randox", "randox", "National Police Chiefs' Council")
r("queensland", "A DNA laboratory fault running back to 2007", "Australia", -27.4698, 153.0251, 2023, "official",
  "Two public inquiries, in 2022 and 2023, examined Queensland's state forensic laboratory. They found that it had reported samples as having no or insufficient DNA when they could have been tested, and had used an automated extraction method that did not recover as much DNA as it should. About 37,000 cases dating back to 2007, later put at 41,000, were to be reviewed, and more than 100,000 samples might need retesting. By April 2024 fewer than 2 per cent of the cases had been reviewed; of the first 440, close to a quarter yielded evidence that had not been detected.",
  "A single method, applied to every sample for fifteen years, did the same damage as a dishonest analyst.",
  "ABC News (Australia), 20 April 2024; Australian Associated Press, November 2023", "https://abc.gov.au/news/2024-04-20/queensland-dna-lab-review-forensics-inquiry-crime/103748990", "fssqld", "Commissions of inquiry, Queensland")
r("kits", "Hundreds of thousands of rape kits never tested", US, 42.3314, -83.0458, 2014, "reference",
  "Estimates of untested rape kits in the United States run from about 200,000 to 400,000. When 900 previously untested kits from Detroit were tested, they produced 259 matches in the national DNA database, 69 of them pointing to serial offenders.",
  "Evidence that would have named an attacker sat in police stores because nobody sent it to the laboratory.",
  "Wikipedia, Rape kit", W + "Rape_kit", "", "US federal estimates; Detroit testing project")
r("hair", "Flawed hair testimony in 257 of 268 trials", US, 38.5221, -77.3186, 2015, "official",
  "In 2015 the US Department of Justice and the FBI released findings on the first 268 trials reviewed in which FBI examiners had given microscopic hair comparison testimony. Examiners gave flawed testimony that overstated the evidence in 257 of them. Thirty-two of the defendants had been sentenced to death, and 14 of those had been executed or had died in prison.",
  "A whole method was taught wrong, so every examiner who used it erred in the same direction.",
  "Wikipedia, Hair analysis", W + "Hair_analysis", "fbilab", "US Department of Justice and FBI")
r("nas2009", "Many forensic methods were never tested for error", US, 38.8930, -77.0480, 2009, "research",
  "A 2009 report of the US National Academy of Sciences found that many traditional forensic sciences had never been empirically validated, and that bite-mark comparison in particular lacked sufficient scientific support.",
  "Courts had accepted these methods as science for decades before anyone measured how often they are wrong.",
  "Wikipedia, Forensic science (summarising the 2009 National Academy of Sciences report)", W + "Forensic_science", "nas", "National Academy of Sciences")
r("mayfield", "A fingerprint matched to the wrong man", US, 45.5152, -122.6784, 2004, "reference",
  "In May 2004 the FBI arrested Brandon Mayfield, an Oregon lawyer, after matching his fingerprint to one found after the Madrid train bombings. He was held for two weeks. Spanish authorities identified the print as another man's. The United States government paid him 2 million dollars in 2006.",
  "Even the most trusted comparison method depends on an examiner's judgement, and the error was caught only because a second police force had the same print.",
  "Wikipedia, Brandon Mayfield", W + "Brandon_Mayfield", "", "US Department of Justice")
r("meadow", "A 1 in 73 million figure with no statistical basis", UK, 51.5140, -0.1130, 2003, "court",
  "At the trial of Sally Clark, the paediatrician Roy Meadow told the jury that the chance of two cot deaths in one family like hers was 1 in 73 million, a figure reached by squaring 1 in 8,500. The Royal Statistical Society said it had no statistical basis. The convictions of Sally Clark, Angela Cannings and Donna Anthony were overturned.",
  "A jury cannot check an expert's arithmetic, so one wrong number convicted a mother of murder.",
  "Wikipedia, Roy Meadow", W + "Roy_Meadow", "rss", "Court of Appeal of England and Wales")
r("postoffice", "More than 900 people convicted on the output of one computer system", UK, 51.5200, -0.1000, 2024, "official",
  "Between 1999 and 2015 more than 900 people who ran British post offices were convicted of theft, fraud or false accounting on data from Horizon, an accounting system built by Fujitsu. A Fujitsu engineer gave expert evidence that the system was accurate although he knew of faults. An Act of Parliament in 2024 quashed the convictions in England, Wales and Northern Ireland. At least 13 suicides have been linked to the scandal.",
  "A machine was treated as a witness that could not be wrong, and it was the only witness in hundreds of trials.",
  "Wikipedia, British Post Office scandal", W + "British_Post_Office_scandal", "fujitsu", "Post Office Horizon IT Inquiry")
r("nre", "3,698 people convicted and later cleared", US, 33.6846, -117.8265, 2025, "research",
  "As of 28 June 2025 the National Registry of Exonerations listed 3,698 exonerations in the United States since 1989. Its 2012 study of the first 873 found perjury or false accusation in 51 per cent, mistaken witness identification in 43 per cent and false or misleading forensic evidence in 24 per cent.",
  "It is a count of failures that were caught, in the one country that keeps such a list.",
  "Wikipedia, National Registry of Exonerations", W + "National_Registry_of_Exonerations", "nre", "National Registry of Exonerations")
r("burge", "At least 118 people tortured into confessing", US, 41.8781, -87.6298, 2010, "court",
  "Jon Burge, a Chicago police commander, and detectives under him were accused of torturing at least 118 people into confessions between 1972 and 1991. Four death row prisoners were pardoned. He was fired in 1993 and convicted in 2010 of perjury and obstruction of justice. The city paid a 19.8 million dollar settlement in 2007 and set up a 5.5 million dollar reparations fund in 2015.",
  "A confession is evidence a detective can produce alone, and it took two decades for anyone to act on how these were produced.",
  "Wikipedia, Jon Burge", W + "Jon_Burge", "", "US federal court, Chicago")
r("japan", "Up to 23 days of detention before charge, and a conviction rate above 99 per cent", "Japan", 35.6895, 139.6917, 2017, "reference",
  "In Japan a suspect can be held for up to 23 days before being charged. The conviction rate was over 99.8 per cent as of 2001, and 97.8 per cent in first-instance trials in 2017. Critics use the term hostage justice for prolonged detention and questioning without a lawyer present.",
  "Where almost every case that reaches court ends in conviction, the decisions that matter are made earlier, at the detective's and prosecutor's desks.",
  "Wikipedia, Criminal justice system of Japan", W + "Criminal_justice_system_of_Japan", "", "Published statistics summarised by Wikipedia")
r("imbler", "Prosecutors are absolutely immune from being sued", US, 38.8906, -77.0044, 1976, "court",
  "In Imbler v. Pachtman (1976) the US Supreme Court held that state prosecutors acting within their role as prosecutors are absolutely immune from civil suits for damages, in a case that alleged the withholding of evidence.",
  "The desk that controls the file carries no personal cost for getting it wrong.",
  "Wikipedia, Imbler v. Pachtman, 424 U.S. 409", W + "Imbler_v._Pachtman", "", "Supreme Court of the United States")
r("fairtrials", "66 of 90 countries now let the accused give up the trial", UK, 51.5230, -0.1100, 2017, "research",
  "Fair Trials examined 90 countries and found that 66 operate formal trial waiver systems, under which an accused person gives up a full trial in return for some benefit. In 1990 the number was 19.",
  "A case that ends without a trial is a case in which no earlier desk's work is tested.",
  "Fair Trials, The Disappearing Trial", "https://www.fairtrials.org/articles/publications/the-disappearing-trial/", "fairtrials", "Fair Trials")
r("deathrow", "201 people sentenced to death and later cleared", US, 38.9050, -77.0400, 2025, "research",
  "The Death Penalty Information Center's database listed 201 exonerations of people sentenced to death in the United States since 1973, as of 5 December 2025. A separate study published in 2014 estimated that at least 4.1 per cent of people sentenced to death in the United States are innocent.",
  "These are the cases reopened in time. An execution ends the review.",
  "Wikipedia, List of exonerated death row inmates; Gross and others, PNAS, 2014", W + "List_of_exonerated_death_row_inmates", "dpic", "Death Penalty Information Center")
r("kids", "Two judges paid to fill private juvenile detention centres", US, 41.2459, -75.8813, 2011, "court",
  "Judges Mark Ciavarella and Michael Conahan of Luzerne County, Pennsylvania, took a 2.1 million dollar finder's fee from the builder of two private juvenile detention centres and about 770,000 dollars from a co-owner. Ciavarella was sentenced to 28 years and Conahan to 17 and a half. The Pennsylvania Supreme Court overturned hundreds of juvenile adjudications from 2003 to 2008 and ordered the records of 2,401 juveniles expunged.",
  "One judge sitting alone decided every child's case in a county for five years.",
  "Wikipedia, Kids for cash scandal", W + "Kids_for_cash_scandal", "", "US federal court; Supreme Court of Pennsylvania")
r("gcb", "From 1 to 84 per cent of people paid a bribe for a public service", "Germany", 52.5230, 13.3840, 2013, "research",
  "Transparency International's Global Corruption Barometer ranked 95 countries by the share of people who said they had paid a bribe, from 1 per cent in Australia, Denmark, Finland and Japan to 84 per cent in Sierra Leone.",
  "Where paying an official is ordinary, a single signature is also a single point of sale.",
  "Wikipedia, Global Corruption Barometer", W + "Global_Corruption_Barometer", "ti", "Transparency International")
r("unicef", "About 150 million children under five have no registered birth", US, 40.7500, -73.9690, 2024, "official",
  "UNICEF estimates that about 150 million children under the age of five, roughly one in five, have never had their birth registered.",
  "A person the state never recorded cannot be recorded as missing or dead.",
  "UNICEF, Birth registration", "https://data.unicef.org/topic/child-protection/birth-registration/", "unicef", "UNICEF")
r("covid", "14.9 million excess deaths in two years", "Switzerland", 46.2320, 6.1360, 2022, "official",
  "The World Health Organization estimated that about 14.9 million more people died in 2020 and 2021 than would have been expected without the pandemic, with a range of 13.3 to 16.6 million.",
  "The size of the pandemic's toll was established by an outside estimate, not by adding up countries' own death records.",
  "World Health Organization, news release, 5 May 2022", "https://www.who.int/news/item/05-05-2022-14.9-million-excess-deaths-were-associated-with-the-covid-19-pandemic-in-2020-and-2021", "who", "World Health Organization")
r("greece", "A deficit forecast of 6 to 8 per cent corrected to 15.4", "Greece", 37.9838, 23.7275, 2010, "reference",
  "Greece under-reported its deficit and debt statistics for years. After revisions the 2009 deficit rose from a forecast of 6 to 8 per cent of output to 15.4 per cent. Eurostat cited the lack of quality of Greek fiscal statistics.",
  "Every lender and every government that dealt with Greece had relied on one office's figures.",
  "Wikipedia, Greek government-debt crisis", W + "Greek_government-debt_crisis", "eurostat", "Eurostat")
r("msando", "The election's computer chief found dead before the vote", "Kenya", -1.2921, 36.8219, 2017, "reference",
  "Christopher Msando, head of information technology at Kenya's election commission, was found dead on 27 July 2017 with apparent marks of torture, before the general election of 8 August. On 1 September the Supreme Court annulled the presidential result, citing among other things thousands of missing result forms and the commission's refusal of access to its servers.",
  "The person who holds the count is a single point, and here that person was killed.",
  "Wikipedia, 2017 Kenyan general election", W + "2017_Kenyan_general_election", "", "Supreme Court of Kenya")
r("vioxx", "An approved painkiller linked to 88,000 to 139,000 heart attacks", US, 39.0350, -76.9830, 2004, "research",
  "Rofecoxib, sold as Vioxx, was approved in May 1999 and withdrawn in September 2004. More than 80 million people were prescribed it. A trial published in November 2000 found a 4.25-fold risk of heart attack against an older drug. David Graham, a scientist at the Food and Drug Administration, estimated 88,000 to 139,000 heart attacks in the United States, 30 to 40 per cent of them probably fatal.",
  "One approval was repeated in every prescription written under it.",
  "Wikipedia, Rofecoxib", W + "Rofecoxib", "fda", "US Food and Drug Administration scientist David Graham")
r("max", "An aircraft certified largely by its maker's own staff", US, 47.4829, -122.2171, 2019, "official",
  "The US Federal Aviation Administration delegated certification work on the Boeing 737 MAX to Boeing's own staff under its Organization Designation Authorization scheme. Two aircraft crashed, in Indonesia in October 2018 and in Ethiopia in March 2019. An international review found that the authority's limited involvement prevented an independent assessment and noted undue pressures on Boeing's delegated staff. A report of the US House of Representatives blamed both Boeing and the authority.",
  "The firm being judged supplied the judges, and the certification was in every aircraft of the type.",
  "Wikipedia, Boeing 737 MAX certification", W + "Boeing_737_MAX_certification", "faa", "Joint Authorities Technical Review")
r("brumadinho", "270 dead below a dam an inspection firm was contracted to inspect", "Brazil", -20.1435, -44.1997, 2019, "court",
  "A mining waste dam at Brumadinho, Brazil, collapsed on 25 January 2019, killing 270 people. The German firm TÜV Süd, contracted to inspect the dam, was named in January 2020 charges of intentional homicide and environmental crimes together with 16 individuals.",
  "The people below the dam had no way to check the inspection they were living under.",
  "Wikipedia, Brumadinho dam disaster", W + "Brumadinho_dam_disaster", "tuvsud", "Prosecutors of Minas Gerais, Brazil")
r("rana", "1,134 dead in a building whose factories had been audited", "Bangladesh", 23.8460, 90.2580, 2013, "reference",
  "The Rana Plaza building near Dhaka collapsed on 24 April 2013, killing 1,134 people. Two of the factories inside had undergone social compliance audits under the procedures of the Business Social Compliance Initiative. The auditors did not detect structural concerns, and the scheme said building safety was outside its scope.",
  "An audit that does not look at the building still produces a certificate that the buyers rely on.",
  "Wikipedia, Rana Plaza collapse", W + "Rana_Plaza_collapse", "", "Business Social Compliance Initiative")
r("grenfell", "72 dead in a tower whose refurbishment was certified", UK, 51.5140, -0.2157, 2017, "official",
  "The Grenfell Tower fire in London on 14 June 2017 killed 72 people. The local council certified the refurbishment work, which included new external cladding, after 16 inspections.",
  "Sixteen visits by the same inspecting body were not a second check.",
  "Wikipedia, Grenfell Tower fire", W + "Grenfell_Tower_fire", "", "Grenfell Tower Inquiry")
r("wirecard", "1.9 billion euros in audited accounts that could not be found", "Germany", 48.1900, 11.6500, 2020, "reference",
  "The German payments company Wirecard filed for insolvency in June 2020 after reporting that 1.9 billion euros was missing. Ernst and Young had audited it for about twelve years. A special audit by KPMG found that the auditor had failed to verify the existence of the cash.",
  "Investors, banks and regulators had all relied on one auditor's signature.",
  "Wikipedia, Wirecard scandal", W + "Wirecard_scandal", "ey", "KPMG special audit")
r("ratings", "73 per cent of top-rated 2006 mortgage securities cut to junk", US, 40.7130, -74.0130, 2010, "reference",
  "Moody's downgraded to junk 73 per cent of the mortgage securities it had rated AAA in 2006, by April 2010. Hundreds of billions of dollars of top-rated mortgage securities were downgraded to junk. The agencies are paid by the issuers, mainly investment banks. The three largest agencies issued 97 per cent of credit ratings in the year to June 2011.",
  "Buyers treated the grade as a fact. It was an opinion paid for by the seller.",
  "Wikipedia, Credit rating agencies and the subprime crisis", W + "Credit_rating_agencies_and_the_subprime_crisis", "moodys", "US Financial Crisis Inquiry Commission")
r("retractions", "More than 10,000 studies withdrawn in one year", UK, 51.5300, -0.1250, 2023, "reference",
  "Retractions of scientific papers rose from about 1,600 in 2013 to more than 10,000 in 2023. Most retractions in biomedical and life sciences involve misconduct. Retracted studies continue to be cited, often by authors unaware of the retraction. Examples include the 1998 paper linking a childhood vaccine to autism, retracted in 2010, and a 2020 study in The Lancet based on data from the company Surgisphere.",
  "A published finding is copied forward by everyone who cites it, and a retraction does not reach them.",
  "Wikipedia, Retraction in academic publishing", W + "Retraction_in_academic_publishing", "cope", "Published counts summarised by Wikipedia")
r("minnesota", "The international standard for examining a suspicious death is guidance", "Switzerland", 46.2200, 6.1400, 2016, "official",
  "The Minnesota Protocol is a set of international guidelines for investigating potentially unlawful deaths, especially where the state may be responsible. First issued in 1991, it was revised in 2016 by experts convened by United Nations bodies. It says investigations should be prompt, effective, thorough, independent, impartial and transparent. It describes itself as a technical document.",
  "The one worldwide standard for the certifier's desk has no force behind it.",
  "Wikipedia, Minnesota Protocol", W + "Minnesota_Protocol", "ohchr", "Office of the UN High Commissioner for Human Rights")

r("evidence", "Thousands of items missing from one police evidence room", US, 42.2070, -71.0000, 2016, "official",
  "An audit of the Braintree, Massachusetts, police evidence room released in 2016 found 4,709 pieces of narcotics evidence missing, more than 60 guns unaccounted for and more than 400,000 dollars of seized cash missing, in records going back to 1999. Prosecutors reviewed 200 to 400 drug cases and at least 27 were thrown out. Elsewhere, a Florida state audit found 7,877 items missing from Sweetwater's evidence rooms, prosecutors dismissed 100 cases over evidence destroyed at a Harris County, Texas, constable's office, and inspectors reported 2,316 items that Salt Lake City police could not locate.",
  "Every case with an item in a failed store room is put in doubt at the same moment.",
  "NBC Boston, Police audit finds thousands of pieces of evidence missing, 2016; Governing; Houston Chronicle; Fox 13 Salt Lake City", "https://www.nbcboston.com/news/local/police-audit-finds-thousands-of-pieces-of-evidence-missing/1920043/", "", "Audit for the Town of Braintree")
r("interpreters", "One contract for every court interpreter, and 58 per cent of bookings met", UK, 51.4990, -0.1330, 2012, "official",
  "The Ministry of Justice gave court interpreting in England and Wales to a single company, Applied Language Solutions, bought by Capita before the contract began in January 2012. The Ministry estimated 1,200 interpreters were needed; the contract went live with 280. The company met 58 per cent of bookings at the start, against a target of 98 per cent. The Public Accounts Committee found the Ministry could not be sure all interpreters had the required skills, experience and character. Court staff made more than 5,000 complaints in six months, and more than 600 magistrates' court trials and more than 30 Crown Court trials were recorded as ineffective.",
  "The interpreter is the only person who knows what the defendant said, and the quality of that work was not being checked.",
  "House of Commons Public Accounts Committee, The Ministry of Justice's language service contract, 2012; International Business Times; House of Commons debate", "https://publications.parliament.uk/pa/cm201213/cmselect/cmpubacc/620/62003.htm", "mojuk", "House of Commons Public Accounts Committee")
r("guardianship", "1.3 million adults under guardianship, and almost no data", US, 38.8920, -77.0090, 2018, "official",
  "The United States Senate Special Committee on Aging reported in 2018 that about 1.3 million people were under guardianship, with about 50 billion dollars held in guardianship accounts. A 2018 report of the National Council on Disability found that only a handful of states track and report reasonably reliable data on guardianships.",
  "The courts that take away an adult's control of their own life do not count what happens next.",
  "Above the Law, summary of the Senate Special Committee on Aging guardianship report, December 2018; Insider", "https://abovethelaw.com/2018/12/guardianship-report-of-the-senate-special-committee-on-the-aging-reveals-need-for-reform-in-management-of-guardians/", "", "US Senate Special Committee on Aging")
r("land", "Only about 30 per cent of people have legally registered rights to their land", US, 38.8990, -77.0420, 2017, "official",
  "The World Bank states that 70 per cent of the world's population lacks access to proper land titling or demarcation, and that only about 30 per cent of the global population has legally registered rights to its land and homes.",
  "For most people, ownership of their home rests on one official's word or on no record at all.",
  "World Bank, 7 reasons for land and property rights to be at the top of the global agenda", "https://blogs.worldbank.org/en/voices/7-reasons-land-and-property-rights-be-top-global-agenda", "worldbank", "World Bank")
r("interpoldna", "INTERPOL's DNA database: 280,000 profiles from 87 countries", "France", 45.7820, 4.8480, 2025, "official",
  "INTERPOL's DNA database, created in 2002, contains more than 280,000 profiles contributed by 87 member countries. INTERPOL has 195 member countries.",
  "One international body sets how police forces exchange the identifying data that cases are built on.",
  "INTERPOL, DNA", "https://www.interpol.int/en/How-we-work/Forensics/DNA", "interpol", "INTERPOL")
r("ilac", "121 accreditation bodies, 93,000 laboratories", "Australia", -33.8400, 151.0500, 2025, "official",
  "As of October 2025 the International Laboratory Accreditation Cooperation had 121 signatories to its mutual recognition arrangement, representing 122 economies. In 2023 those signatories had accredited more than 93,279 laboratories and 14,549 inspection bodies.",
  "Laboratory inspection around the world runs through one network and one set of standards.",
  "ILAC, Facts and figures; Update from the Secretariat, October 2025", "https://ilac.org/about-ilac/facts-and-figures/", "ilac", "ILAC")
r("crimelabs", "326 public crime laboratory systems, 3.3 million requests, 710,900 waiting", US, 38.8960, -77.0220, 2023, "official",
  "The United States had 326 publicly funded forensic crime laboratories and multi-laboratory systems in 2020, 423 individual laboratories in all. They received more than 3.3 million requests that year and had a backlog of about 710,900 requests not completed within 30 days. An earlier census found that 88 per cent of the 409 publicly funded crime laboratories were accredited at the end of 2014.",
  "The laboratories carry millions of requests a year, and most are accredited, unlike the offices that certify deaths.",
  "US Bureau of Justice Statistics, Publicly Funded Forensic Crime Laboratories, 2020 (December 2023) and Quality Assurance Practices, 2014", "https://bjs.ojp.gov/library/publications/publicly-funded-forensic-crime-laboratories-2020", "bjs", "US Bureau of Justice Statistics")
r("dnakits", "Five companies hold more than half the market in forensic DNA products", US, 42.3760, -71.2360, 2025, "company",
  "The market research firm Global Market Insights states that the top five companies in DNA forensics, Thermo Fisher Scientific, QIAGEN, Promega, Illumina and Danaher, account for more than 50 per cent of the market. Another firm, MarketsandMarkets, calls the market for human identification products highly consolidated and notes that a Promega kit received approval from the Federal Bureau of Investigation in 2025 for use in the National DNA Index System. A third study gives Thermo Fisher alone 17 per cent.",
  "Nearly every forensic DNA result depends on products from a few suppliers, approved for the United States database by one agency.",
  "Global Market Insights, DNA forensics market; MarketsandMarkets, Human identification market", "https://www.gminsights.com/industry-analysis/dna-forensics-market", "thermofisher", "Global Market Insights")
r("eurofins", "One company provides over 80 per cent of outside forensic work in England and Wales", UK, 51.4985, -0.1250, 2026, "official",
  "A February 2026 report of the House of Lords Science and Technology Committee found that over 80 per cent of external forensic services in England and Wales are provided by a single company, Eurofins, and described the market as dysfunctional. The state-owned Forensic Science Service, closed in 2012, had held about 60 per cent of the market.",
  "A whole country's outside forensic testing now rests largely on one provider.",
  "House of Lords Science and Technology Committee, Rebuilding forensic science for criminal justice: an urgent need, February 2026", "https://www.wired-gov.net/wg/news.nsf/articles/Collapsing+forensic+science+system+is+a+national+scandal+in+the+making+Lords+warn+18022026092500?open", "eurofins", "House of Lords Science and Technology Committee")
r("big4", "Four firms earn 98 per cent of large-company audit fees", UK, 51.5070, -0.0880, 2025, "official",
  "The United Kingdom's Financial Reporting Council reported that Deloitte, EY, KPMG and PwC earned 98 per cent of the audit fees of FTSE 350 companies in 2024. Twenty-nine FTSE 350 companies changed auditor that year, and all of them switched from one of the four firms to another.",
  "A large company that wants a different auditor has three others to choose from.",
  "Financial Reporting Council, Audit market and competition developments, 2025 update; Bloomberg Law, 4 December 2025", "https://www.frc.org.uk/docs/8922/html/", "frc", "Financial Reporting Council")
r("publishers", "Five publishers put out more than half of scientific papers", "Canada", 45.5040, -73.6150, 2015, "research",
  "A study of papers indexed from 1973 to 2013 found that the five most prolific publishers, Reed-Elsevier, Springer, Wiley-Blackwell, Taylor and Francis and Sage, accounted for more than 50 per cent of all papers published in 2013, up from 20 per cent in 1973.",
  "The check on published science is run by a small number of companies.",
  "Larivière, Haustein and Mongeon, The oligopoly of academic publishers in the digital era, PLOS ONE, 2015", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4465327", "elsevier", "University of Montreal")

r("whoicd", "Every member state uses the WHO's list of causes of death", "Switzerland", 46.2310, 6.1350, 2024, "official",
  "The World Health Organization states that the International Classification of Diseases has been translated into 43 languages and is used by all member states, and that 117 countries use it to report mortality data. As of May 2024, 132 member states and areas were at some stage of moving to its eleventh revision.",
  "One body decides the categories in which every country records why its people died.",
  "World Health Organization, Importance of ICD", "https://www.who.int/standards/classifications/frequently-asked-questions/importance-of-icd", "who", "World Health Organization")
r("iapmembers", "One association for prosecutors in 177 countries", "Netherlands", 52.0800, 4.3200, 2025, "company",
  "The International Association of Prosecutors, established in 1995, says it has more than 183 organisational members from over 177 countries. Its annual reports give the number of prosecutors represented as about 250,000.",
  "The professional standards for prosecutors are set through one worldwide association.",
  "International Association of Prosecutors, About the IAP", "https://iap-association.org/About", "iap", "International Association of Prosecutors")
r("nameaccr", "About 130 death offices accredited, out of more than 2,000", "United States", 38.8930, -77.0190, 2024, "official",
  "At a 2024 National Academies meeting the National Association of Medical Examiners reported 90 fully accredited offices serving about 180 million people, and the International Association of Coroners and Medical Examiners reported 40 accredited offices. A US Department of Justice paper put the number of death investigation offices in the country at an estimated 2,479, fewer than 100 of them accredited at the time.",
  "Most offices that certify deaths in the United States have never been inspected by an outside body.",
  "National Academies, Advancing the Field of Forensic Pathology, session on standards, certification and accreditation, June 2024", "https://nationalacademies.org/event/docs/DCE276B2C91E90C6209620AC9D03416FBBFE700CA93A?noSaveAs=1", "name", "National Association of Medical Examiners")
r("chinadna", "China's police DNA database: 68 million profiles", "China", 39.9100, 116.3900, 2018, "research",
  "A study at Griffith University reports that China's national DNA database, begun in 2005 and governed by the Institute of Forensic Science of the Ministry of Public Security, held 68 million profiles by the agency's own figures in September 2018, making it by far the largest in the world, ahead of about 17.5 million in the United States index that year. A 2020 report by the Australian Strategic Policy Institute estimated more than 100 million.",
  "The largest collection of forensic DNA in the world is run by one police ministry.",
  "Bernotaite, Building of the World's Largest DNA Database: The China Case, Griffith University", "https://research-repository.griffith.edu.au/items/79f61c43-d00e-4508-b9af-c46b71d62909", "mpsifs", "Griffith University")
r("indialabs", "India keeps no national count of cases waiting in its state forensic laboratories", "India", 28.6139, 77.2090, 2026, "research",
  "A 2026 study of answers given in India's parliament found that there is no central tracking of cases pending in the country's 32 state and 97 regional forensic science laboratories, where most routine casework is done. The home ministry told parliament in 2015 that there were seven central laboratories, six of them under the Directorate of Forensic Science Services.",
  "The backlog that matters most in the world's most populous country is not measured.",
  "International Journal of Law Management and Humanities, backlogs in forensic laboratories and trial delays in India, 2026", "https://ijlmh.com/article/view/legal-empirical-backlogs-laboratories-trial-delays-india-under-section-176/1566", "dfss", "Answers to the Lok Sabha")
r("sadna", "More than 140,000 DNA cases waiting at South Africa's police laboratory", "South Africa", -33.9250, 18.4240, 2025, "official",
  "In March 2025 the chair of the South African parliament's police committee said the DNA backlog at the South African Police Service Forensic Science Laboratory exceeded 140,000 cases and asked the Auditor-General for an audit. The laboratory service has four regional laboratories.",
  "A whole country's forensic DNA work runs through one police service, and it is far behind.",
  "Parliament of South Africa, media statement, 11 March 2025", "https://www.parliament.gov.za/press-releases/media-statement-dna-backlog-exceeding-140-000-cases-threatens-criminal-justice-and-requires-urgent-audit-auditor-general", "sapsfsl", "Portfolio Committee on Police")
r("brazildna", "Brazil's network of police DNA laboratories runs on the FBI's software", "Brazil", -15.7942, -47.8825, 2025, "official",
  "Brazil's Integrated Network of Genetic Profile Banks links the official forensic laboratories of 22 states and the Federal District. By May 2025 it held about 193,000 profiles of people registered in criminal cases and had recorded 10,661 confirmed matches. Profiles are entered through the CODIS platform, the software developed by the United States Federal Bureau of Investigation.",
  "The method and the software of one country's police laboratory are used well beyond its borders.",
  "Government of Paraná, May 2025 figures of the Rede Integrada de Bancos de Perfis Genéticos; Agência Minas; Diário do Nordeste", "https://www.parana.pr.gov.br/Audio/Parana-amplia-banco-de-perfis-geneticos-para-casos-criminais-e-cresce-15-em-12-meses", "pfbr", "Rede Integrada de Bancos de Perfis Genéticos")
r("isa130", "One board's auditing standards in about 130 jurisdictions", "United States", 40.7570, -73.9800, 2023, "company",
  "The International Auditing and Assurance Standards Board reports that approximately 130 jurisdictions have adopted or committed to adopting its International Standards on Auditing.",
  "What an audit has to check is decided in one place for most of the world.",
  "IAASB, 2022-2023 public report", "https://www.iaasb.org/publications/iaasb-2022-2023-public-report-balancing-effectiveness-and-timeliness-audit-and-assurance-standard", "iaasb", "IAASB")
r("cope", "The journals' ethics body: 12,500 members, and advisory", "United Kingdom", 51.5200, -0.1200, 2024, "company",
  "The Committee on Publication Ethics has more than 12,500 members from 103 countries. Springer Nature, a member, describes its mission as primarily educational and says it is an advisory body, not a regulator.",
  "The body that guides journals on withdrawing false findings cannot require them to.",
  "Springer Nature, Research integrity", "https://group.springernature.com/de/editors/research-integrity", "cope", "Springer Nature")
r("duopoly", "Two makers deliver about 93 per cent of new airliners", "United States", 38.8850, -77.0200, 2024, "press",
  "The aviation analysis site AirInsight states that Airbus and Boeing together deliver about 93 per cent of every new commercial airliner.",
  "The two authorities that first certify those makers' designs, in Europe and the United States, are in effect certifying for the world.",
  "AirInsight, A duopoly delivery ratio guide to industry health", "https://airinsight.com/a-duopoly-delivery-ratio-guide-to-industry-health/", "faa", "AirInsight")
r("tic", "No agreed figure for the inspection firms' share", "Switzerland", 46.2040, 6.1430, 2026, "company",
  "Commercial market studies name the same firms as the largest in testing, inspection and certification but disagree on their share. Global Market Insights puts the top five at 11.7 per cent of a market of 265.6 billion dollars in 2025. Another study says the top three hold less than 8 per cent. Others give the top five 46 to 47 per cent.",
  "Unlike auditing or credit rating, the size of the largest safety inspectors' hold on their field cannot be stated from published sources.",
  "Global Market Insights, Testing, inspection and certification services market; Research and Markets; Industry Research", "https://www.gminsights.com/industry-analysis/testing-inspection-certification-tic-market", "sgs", "Commercial market studies")
r("notaries", "Notaries of 93 countries in one union", "Italy", 41.9030, 12.4960, 2025, "company",
  "The International Union of Notaries says it has 93 member notariats, among them those of 22 of the 27 member states of the European Union and 15 of the 19 countries of the G20.",
  "The officials who certify property transfers in most countries with written civil codes belong to one body.",
  "International Union of Notaries, About us", "https://uinl.org/mission/about-us/", "uinl", "International Union of Notaries")

r("custody", "A broken chain of custody can keep evidence out of court", US, 38.9000, -77.0300, 2024, "reference",
  "Chain of custody is the chronological record of the custody, control, transfer, analysis and disposal of a piece of evidence. If the chain is broken, meaning it cannot be shown who had the evidence at a given time, the defendant can ask for the evidence to be declared inadmissible.",
  "A case can fail, or a wrong one succeed, on the paperwork of a store room.",
  "Wikipedia, Chain of custody", "https://en.wikipedia.org/wiki/Chain_of_custody", "", "Rules of evidence summarised by Wikipedia")
r("gao2010", "Courts failed to screen or oversee guardians who stole", US, 38.8980, -77.0170, 2010, "official",
  "In 2010 the US Government Accountability Office reviewed 20 closed cases in which guardians had stolen or improperly obtained assets from the people in their care. Courts had failed to screen the guardian adequately in 6 cases and failed to oversee the guardian in 12. About 1.3 million people in the United States were under conservatorship in 2021.",
  "The court that appoints a guardian is the only check on the guardian, and it was often absent.",
  "Wikipedia, Legal guardian (summarising the US Government Accountability Office, 2010)", "https://en.wikipedia.org/wiki/Legal_guardian", "", "US Government Accountability Office")
r("torrens", "Title belongs to whoever is entered on the register", "New Zealand", -41.2866, 174.7756, 1967, "court",
  "Under the Torrens system of land registration the register records the title itself, and a registered owner's title is conclusive and can be challenged only in limited cases. In Frazer v Walker (1967) the Privy Council confirmed that title vests once a person is registered as owner. Torrens systems operate in Australia, New Zealand, Ireland, Malaysia, Singapore, Turkey, the Philippines, Israel and other countries.",
  "Where the register is guaranteed, the entry itself makes the owner, so the registrar's desk is where ownership is decided.",
  "Wikipedia, Torrens title", "https://en.wikipedia.org/wiki/Torrens_title", "", "Judicial Committee of the Privy Council")
r("noid", "About 800 million people have no official proof of identity", US, 38.8995, -77.0425, 2025, "official",
  "The 2025 edition of the World Bank's Identification for Development dataset indicates that approximately 800 million people around the world do not have an official identity document, down from about 850 million in 2021.",
  "A person with no identity record cannot be traced through any of the other records in this map.",
  "World Bank, ID4D Global Dataset", "https://id4d.worldbank.org/global-dataset", "worldbank", "World Bank")
r("coroners2024", "174,900 deaths reported to coroners in England and Wales", "United Kingdom", 51.5135, -0.1120, 2025, "official",
  "In 2024, 174,900 deaths were reported to coroners in England and Wales, out of about 568,600 deaths. Coroners ordered 81,200 post-mortem examinations, 46 per cent of the deaths reported, and opened 36,700 inquests.",
  "It shows how much of one country's dead pass through the coroner's desk, and that fewer than half of those are examined.",
  "Ministry of Justice, Coroners statistics 2024: England and Wales, 8 May 2025", "https://www.gov.uk/government/statistics/coroners-statistics-2024/coroners-statistics-2024-england-and-wales", "chiefcoroner", "Ministry of Justice")
r("enfsi", "Europe's national forensic laboratories in one network", "Germany", 50.0900, 8.2500, 2020, "reference",
  "The European Network of Forensic Science Institutes, founded in 1995, had 71 member laboratories from 39 countries. Its secretariat is hosted by Germany's Federal Criminal Police Office in Wiesbaden, and the European Commission recognised it in 2009.",
  "The shared methods of Europe's police laboratories are agreed inside one association.",
  "Wikipedia, European Network of Forensic Science Institutes", "https://en.wikipedia.org/wiki/European_Network_of_Forensic_Science_Institutes", "enfsi", "ENFSI")
r("icmje", "5,570 journals say they follow one committee's rules", US, 39.9480, -75.1500, 2020, "reference",
  "As of January 2020, 5,570 journals worldwide stated that they follow the recommendations of the International Committee of Medical Journal Editors. The committee itself has 16 members, most of them journals.",
  "What a medical journal asks of its authors and reviewers is largely set by a small committee.",
  "Wikipedia, ICMJE recommendations", "https://en.wikipedia.org/wiki/ICMJE_recommendations", "icmje", "ICMJE")
r("fdafees", "Industry fees fund 46 per cent of the US medicines regulator", US, 39.0360, -76.9820, 2021, "reference",
  "The US Food and Drug Administration oversees about 2.7 trillion dollars of food, medical and tobacco products. Fees paid by the industries it regulates cover 46 per cent of its budget, and Forbes has reported that pharmaceutical firms provide 75 per cent of its drug review budget.",
  "The reviewer who signs that a medicine is safe is paid in large part by the companies whose medicines are under review.",
  "Wikipedia, Food and Drug Administration", "https://en.wikipedia.org/wiki/Food_and_Drug_Administration", "fda", "US Food and Drug Administration")

r("interpus", "A guilty plea overturned because of the interpreter", "United States", 39.7684, -86.1581, 2017, "court",
  "The Illinois courts' office reports that in the case of Victor Ponce the Indiana Supreme Court overturned a felony drug conviction because of an ineffective interpreter, finding that his guilty plea was not knowingly and voluntarily given. It notes that nobody else in the courtroom can challenge whether the interpreter is doing the job, and that court reporters capture only the interpreter's English. The Innocence Project notes that United States courts have ruled a defendant is entitled to a competent interpreter, not necessarily a certified one.",
  "The record of a trial holds only the interpreter's version, so an error can rarely be shown afterwards.",
  "Illinois Courts, The silent injustice of ineffective interpreting and how courts can prevent it, 23 June 2017; Innocence Project, 2026", "https://www.illinoiscourts.gov/News/879/The-Silent-Injustice-of-Ineffective-Interpreting-and-How-Courts-Can-Prevent-It/news-detail/", "", "Supreme Court of Indiana")
r("unodc202", "One office compiles homicide figures for 202 countries and territories", "Austria", 48.2360, 16.4170, 2019, "official",
  "The UN Office on Drugs and Crime's homicide statistics dataset of 2019 presents data for 202 countries and territories, drawn from criminal justice or public health systems. For its 2013 study, figures for 70 countries where neither source was available were derived from World Health Organization statistical models.",
  "The world's count of killings is assembled in one place, partly from estimates where no national count exists.",
  "UNODC, Global Study on Homicide 2019, methodological annex", "https://unodc.org/documents/data-and-analysis/statistics/Homicide/homicide2018/Methodology.pdf", "unodc", "UN Office on Drugs and Crime")
r("unsd68", "Only 68 per cent of countries register at least 90 per cent of deaths", "United States", 40.7500, -73.9680, 2021, "official",
  "The United Nations Statistics Division, which tracks the coverage of civil registration for more than 230 countries and areas, reports that 73 per cent of them register at least 90 per cent of births and 68 per cent register at least 90 per cent of deaths.",
  "By the standard-setter's own count, a third of countries miss more than one death in ten.",
  "United Nations Statistics Division, Civil registration and vital statistics", "https://unstats.un.org/unsd/demographic-social/crvs/", "unsd", "UN Statistics Division")
r("osac", "217 forensic standards on a voluntary register", "United States", 39.1400, -77.2150, 2025, "official",
  "The Organization of Scientific Area Committees for Forensic Science, run by the US National Institute of Standards and Technology, keeps a register of forensic standards. In late 2024 it held 217 standards covering more than 20 disciplines. By September 2025 about 280 forensic service providers had declared that they had implemented standards on it.",
  "The standards exist, and each laboratory decides for itself whether to follow them.",
  "NIST, OSAC Registry implementers; OSAC Standards Bulletin", "https://www.nist.gov/organization-scientific-area-committees-forensic-science/osac-registry-implementers", "nist", "National Institute of Standards and Technology")
r("nfi", "One institute does most forensic work in Dutch criminal cases", "Netherlands", 52.0440, 4.3580, 2024, "company",
  "The Netherlands Forensic Institute, an agency of the justice ministry, states that most forensic work in criminal cases in the Netherlands is performed by it, on request of the police or the public prosecution service only. It has more than eight hundred employees, handles tens of thousands of cases a year and manages the national DNA database, which held profiles of more than 400,000 people in 2024.",
  "Dutch police and prosecutors send nearly all their forensic questions to one government body.",
  "Netherlands Forensic Institute, Organisation profile", "https://forensicinstitute.nl/about-nfi/organisation/profile", "nfi", "Netherlands Forensic Institute")
r("inmlco", "One institute controls forensic medicine across Colombia", "Colombia", 4.6000, -74.0800, 2026, "official",
  "Under Colombian law the National Institute of Legal Medicine and Forensic Sciences organises and controls the system of legal medicine and forensic science throughout the country. Its director said it expected to carry out about 35,000 autopsies in 2026, more than 15,500 of them related to homicides.",
  "Every violent death in the country that is examined is examined by one body.",
  "Blu Radio, Medicina Legal projects 35,000 autopsies in 2026; Colombian Law 938 of 2004", "https://www.bluradio.com/nacion/medicina-legal-alerta-deficit-de-300-000-millones-y-registra-35-000-necropsias-en-2026-rg10", "inml", "Instituto Nacional de Medicina Legal y Ciencias Forenses")
r("japanautopsy", "An autopsy for 11.7 per cent of unusual deaths in Japan", "Japan", 35.6760, 139.7520, 2014, "official",
  "National Police Agency figures show that in 2014 only 11.7 per cent of deaths classed as unusual in Japan resulted in an autopsy, against about 40 per cent in England and Wales. Twenty of the country's 47 prefectures had only one professor performing autopsies, according to the Japanese Society of Forensic Medicine.",
  "Where the police decide which deaths are examined and few are, a killing can pass as a natural death.",
  "South China Morning Post, Getting away with murder: is Japan's low autopsy rate hiding killers?, 2016", "https://www.scmp.com/news/asia/east-asia/article/1912448/getting-away-murder-japans-low-autopsy-rate-hiding-killers", "nrips", "National Police Agency of Japan")

GLOSS = {
 "critical node": "A point in a network that everything else has to pass through. If it fails, everything connected to it fails or is distorted.",
 "single point of failure": "One part of a system with no spare and no backup, so that its failure stops the whole system.",
 "common-cause failure": "One flaw that spoils many separate results at once, because they all came from the same person, machine or method.",
 "look-back review": "Going back through all the past work of a person or laboratory after one error is found, to see how many other results were wrong.",
 "exposure": "How much harm one failure can do: how many cases it touches and how far back it reaches.",
 "autopsy": "A full medical examination of a dead body, inside and out, to find the cause of death.",
 "coroner": "An official who decides the cause and manner of a death. In many places a coroner does not have to be a doctor.",
 "medical examiner": "A doctor, usually trained in examining the dead, who decides the cause and manner of a death.",
 "manner of death": "The category a death is put in: natural, accident, suicide, homicide or undetermined.",
 "civil registration": "The official recording of births, deaths and marriages by a government.",
 "garbage codes": "Causes written on death records that are not real causes, such as heart stopped or unknown.",
 "cremated": "Burned to ash after death, which leaves nothing that can be examined later.",
 "accredited": "Inspected by an outside body and found to meet a written standard.",
 "exonerations": "Cases in which a convicted person is later officially cleared.",
 "immune": "Protected by law from being sued or prosecuted for something.",
 "retraction": "The withdrawal of a published scientific study by the journal that printed it.",
 "homicide": "The killing of one person by another.",
 "forensic": "To do with using science to examine evidence for a court.",
 "serology": "The testing of blood and other body fluids.",
 "restraint": "Holding a person down or tying them so they cannot move.",
 "guardianship": "A court order that gives one person the power to make decisions for another adult.",
 "chain of custody": "The written record of everyone who has handled a piece of evidence, from the scene to the court.",
 "accreditation": "Inspection by an outside body against a written standard.",
}
