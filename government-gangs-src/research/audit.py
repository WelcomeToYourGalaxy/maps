"""Map-wide audit of 30 December 2026: groups left off the map as incidental, and rewritten 'Put simply' lines.
Both are keyed by the record's title. assemble.py applies them."""
DROP = ["Canada gave an untendered contract to a charity that had paid the prime minister's mother and brother",
 "The Spanish prime minister's wife is to stand trial for trading on her position",
 'An Alaska governor appointed his daughter to the US Senate seat he had just left',
 "The son of India's home minister ran Indian cricket at 31 and world cricket at 36",
 'A former deputy premier of New South Wales was given a $500,000 trade post his own government had created',
 'A financier given a desk in Downing Street later hired the prime minister, who lobbied ministers for him by text',
 "The French president's bodyguard beat a protester while dressed as police, and the palace kept him on",
 "The French president's top aide for eight years was indicted over his family ties to a shipping company",
 "South Africa's health minister's former aides won a R150 million pandemic contract, and his son got a car",
 "Japan's prime minister made his son his secretary and dismissed him after parties at the official residence",
 "A New York governor's son worked on his staff for $1 a year and later held the governorship himself",
 "The man who helped Britain's prime minister get an £800,000 loan was made chairman of the BBC weeks later",
 "Britain's prime minister gave a seat in the House of Lords to a friend whose parties he attended",
 "The French president's 23-year-old son, a law student, was put forward to run Europe's largest business district",
 'The nephew of a former Argentine president presides over the lower house',
 "Ghana's government awarded a gold mine lease to the president's brother's company",
 "Bangladesh's prime minister kept her son as her technology adviser, and he was later sentenced over state land",
 "A Japanese parliamentary seat passed from a prime minister's grandson to his own son at a by-election",
 "A US transport secretary married to the Senate's leader was found to have used her office to help her family's shipping firm",
 "Ontario's premier named a family friend to head the provincial police, and his chief of staff quit over jobs for acquaintances",
 "A former Argentine president's cousin governs the capital the president once ran",
 "Venezuela's president created a post of presidential inspector for his 23-year-old son",
 'The elder brother of a South Korean president, a six-term lawmaker, was convicted of bribery',
 'The wife of a Nepali party president and former prime minister was foreign minister until the 2025 revolt',
 "A Japanese prime minister's son took over his seat at 28 and is now defence minister",
 "The son of an Italian party's founder won a regional seat at 21 and resigned in an inquiry into the party's funds",
 "The Romanian president's daughter, a former model, won a seat in the European Parliament at 29",
 "Canada's prime minister of nine years was the first to be the child of an earlier prime minister",
 "Madrid's regional government bought masks without tender from a family friend's firm, which paid the president's brother",
 "A Dominican president's wife was first lady for eight years and then vice-president for eight more",
 "An Arkansas governor's daughter ran his campaigns, became the president's spokeswoman, and now holds his old office",
 'A father and his son governed California for 24 of the 60 years from 1959',
 "A US vice-president's daughter held senior State Department posts while he was in office, and later his old seat in Congress",
 'The son of a British Labour leader and of a Labour MEP sits in parliament and is a minister',
 "The son-in-law of Tunisia's Ennahda leader was foreign minister, and was later jailed for corruption",
 "A father and son each governed Mexico's Oaxaca state twelve years apart",
 "Chile's president twice made his cousin interior minister, and the Senate barred the cousin from office",
 "The son of Malawi's second president leads his father's party and held five ministries in six years",
 'The son of a Portuguese president and prime minister was mayor of Lisbon and later a minister',
 "A British prime minister faced questions in parliament over her son's part in a British firm's bid in Oman",
 'The son of a Guatemalan president was elected president of Congress at 32',
 "The son of Panama's military ruler was elected its president 23 years after his father's death",
 "The Italian Socialist leader's brother-in-law was mayor of Milan until months before the bribery scandal broke",
 "The son of Assam's chief minister of 15 years took over his uncle's seat and now leads the state party",
 'A Jordanian prime minister was the son of a prime minister who went on to preside over the Senate',
 "The son of Namibia's founding president was a minister for 15 years without a break",
 "Bolivia's new president is the son of one former president and the great-nephew of another",
 "A Chilean president's son was president 24 years after him and then a senator for life",
 "A Colombian president's son later became president himself",
 "The grandson of a Mexican president governed the family's home state and now runs the president's office",
 "A Puerto Rican governor's son became governor, and resigned when his inner circle's group chat leaked",
 "A Kentucky governor's son became the state's attorney general the year after his father left office, then governor",
 'The son of a Cypriot president has led the Democratic Party since 2013',
 "A Japanese prime minister's daughter took his seat after he died in office and resigned as a minister over her political funds",
 "Taipei's mayor is described as the great-grandson of Chiang Kai-shek",
 "An Indian minister's son won his mother's seat at 26 and married a chief minister's daughter",
 "Israel's president is the son of an earlier president and the grandson of a chief rabbi",
 "An Israeli prime minister's son, a lawmaker, was jailed for illegally financing his father's campaign",
 "Nigeria's first lady was made a permanent secretary in a state government after thirteen years on leave from the service",
 "A Costa Rican president's son became president and was later convicted of corruption over hospital contracts",
 "The European Commission promoted its president's chief of staff to its top civil service job in nine minutes",
 "Auditors found the Commonwealth's secretary-general gave a contract to a friend's firm and bypassed tender rules more than 50 times",
 "The European Commission's president gave a well-paid envoy post to a member of her own party over two higher-rated women",
 "Indonesia's president moved his nephew from the finance ministry to the central bank",
 "A Mexican president's son ran the organisation of the ruling party his father founded",
 "Sri Lanka's central bank governor's son-in-law's firm profited from a bond sale the governor oversaw",
 "Japan sold public land to a school linked to the prime minister's wife at an 86 per cent discount",
 'US presidents of both parties have pardoned their own relatives',
 "A UN agency's managers lent tens of millions in donor money to contractors that kept failing to deliver",
 "A village mayor from Poland's ruling party was put in charge of the state oil company",
 "A Malaysian prime minister's wife was convicted of taking bribes to steer a schools contract",
 "The King of Spain's son-in-law was jailed for taking public money from regional governments through a non-profit institute",
 "South Sudan's president made his financial adviser, a businessman under US sanctions, vice-president for nine months"]
INSIDE = {"A Brazilian Senate leader's son governed their home state of Alagoas and is now a federal minister": 'A father leads in the Senate while his son governs their state and then joins the cabinet, so the family sits on both sides of every federal '
                                                                                                       'decision about that state.',
 "A Brazilian president-elect's grandson governed their state, and his sister and cousin were arrested for collecting money for him": "Police say a senator's sister and cousin collected money from a businessman for him, in a family that has held "
                                                                                                                                      "the state's politics for two generations.",
 'A Costa Rican president made his brother chief minister in both his governments': "The president's chief minister in both his governments was his brother, who went on to preside over the Legislative Assembly, so the family's hold outlasted the "
                                                                                    'presidency.',
 "A French president made his son his adviser on Africa, where he was nicknamed 'Papamadit'": "For six years France's dealings with African governments ran through the president's son, an adviser who answered only to his father.",
 'A French president was convicted of having put 28 party workers on the Paris city payroll when he was mayor': "The city's taxpayers paid the wages of a party's staff while its leader, the mayor, prepared his run for the presidency.",
 "A Japanese prime minister's grandson, himself prime minister, ran the finance ministry for nine years and was succeeded by his brother-in-law": "The ministry that writes Japan's budget passed from one brother-in-law to the other, both from prime "
                                                                                                                                                  "ministers' families.",
 "A Lebanese party's leadership has passed from grandfather to father to son": "A community's political leadership is handed down like a title. The heir was presented at a family ceremony six years before the party voted, and nobody stood against "
                                                                               'him.',
 "A Lebanese president's son-in-law held three ministries in turn and leads his party": "One man sat in every cabinet for twelve years because the posts belonged to his father-in-law's party, whichever government was formed.",
 "A Malaysian prime minister kept his cousin, himself a prime minister's son, at the home and defence ministries for nine years": "The ministries in charge of the police and the armed forces were held by the prime minister's cousin through the "
                                                                                                                                  'whole of his nine years in office.',
 'A New Hampshire governor and White House chief of staff has one son who was governor and another who was a US senator': "Two sons followed their father into high office, so one surname has been on the state's ballots for two generations.",
 "A New Orleans mayor's son became mayor and his daughter a US senator": "A father and two of his children held the city's and the state's main elected posts over fifty years, so one family was on the ballot for most of that time.",
 "A Northern Ireland minister resigned when it emerged he was on his father's payroll, then inherited his father's seat": "The son drew a wage from his father's public allowance while holding a minister's post, and the family kept the seat for 54 "
                                                                                                                          'years.',
 "A Philippine president's daughter became president, then took a seat in congress that her son had kept for her": "A former president's home seat was held by her son between her own terms, so she never lost her place in congress and rose to lead "
                                                                                                                   'the House.',
 'A Philippine senator sits in the Senate while his wife and son sit in the House': 'A husband, wife and son hold three seats in Congress at once, which gives one household three votes on every law.',
 'A Philippine senator sits in the Senate with his sister while his wife is mayor of their city': "A brother and sister cast two of the Senate's 24 votes while his wife runs their city, so one family speaks for the city at every level of "
                                                                                                  'government.',
 'A Philippine senator tried for plunder has a wife, a brother and three sons in elected office in one province': "While the senator was on trial and in detention, the family's other seats stayed with his wife, brother and sons, so losing him cost "
                                                                                                                  'the family nothing at home.',
 "A Rio de Janeiro governor's wife won the governorship after him and made him her security secretary": 'The governorship stayed in one household for eight years, and the governor put her husband, the previous governor, in charge of the police.',
 "A Spanish minister's driver-turned-adviser, the minister and the ruling party's organiser are accused of selling public contracts": "The people who ran the governing party's organisation are accused of selling public contracts, so the party "
                                                                                                                                      "machine and the state's purchasing were in the same hands.",
 "A chief minister's son founded a party in his father's name and governed Odisha for 24 years": 'The party is named after the father and has had one leader, the son, so 24 years of state government rested on a single household.',
 "A former Indian speaker's son governs Meghalaya, and his sister gave up her seat so that he could take it": "A state's ruling party, its chief minister and the seat he needed all came from one family, so the party cannot change its leader except "
                                                                                                              'through that family.',
 'A former South African president founded a party and filled its benches with his daughters': "A party built around one man hands its seats to his children, so a place in parliament depends on the founder's favour.",
 "An Ecuadorian president removed as 'mentally unfit' came from a family of mayors and presidents, and passed his party to his son": 'A president whom congress had removed ran his party from exile for eleven years and then passed it to his son.',
 "An Indian minister's son inherited his party, fell out with his uncle over it, and gave his old seat to his brother-in-law": 'A party founded by one man became the object of a family quarrel, and its seats in parliament moved between his son, his '
                                                                                                                               'brother, his nephew and his son-in-law.',
 "Andhra Pradesh's chief minister twice made his son a minister, the first time before the son had won an election": "The founder's grandson holds the party's second post and a ministry in his father's cabinet, so the party's succession and the "
                                                                                                                     "state's government are settled inside one family.",
 'Four generations of one US family produced a senator, two presidents, two governors and a Texas land commissioner': 'Each generation began with the name, the donors and the contacts of the last, an advantage no rival candidate could match.',
 "Grandfather, father and son have each held the same seat in India's parliament for Rohtak": 'One seat in parliament has been held by three generations of a family that also ran the state government.',
 "Hugo Chávez's father and two of his brothers governed his home state of Barinas one after another": 'While one brother ruled the country, his father and brothers governed the state they came from, so nobody in either capital was placed to check '
                                                                                                      'the other.',
 "Iraq's prime minister kept the interior and security ministries for himself and put his son in charge of his protection": 'The prime minister held the police and security ministries himself and had his son and sons-in-law in his office, so nobody '
                                                                                                                            'outside his household stood between him and the armed forces.',
 "Italy's prime minister leads with her sister running the party and her sister's former partner in cabinet": 'The head of government, the manager of her party and one of her ministers came from one household, so the party that governs Italy is run '
                                                                                                              'by a family circle.',
 "Ivory Coast's first lady led the ruling party's bloc in parliament and was later sentenced to 20 years": "The president's wife led his party's bloc in parliament, so the chamber that should have checked him was managed from his own home.",
 "Malawi's president named three pairs of relatives to his first cabinet, and voters cited nepotism when they removed him": 'Six seats in one cabinet went to three pairs of relatives, and nepotism was among the reasons voters gave for removing the '
                                                                                                                            'president.',
 "Mauritania's former president was sentenced to 15 years for enriching himself, and his son-in-law was charged with him": 'The president, his prime ministers and his son-in-law were charged together, and the court file listed 17 houses and 468 '
                                                                                                                           'plots of land among what was taken.',
 'One Louisiana family held the governorship, both Senate seats in turn and four House seats between 1928 and 1987': "For sixty years one state's voters were offered the founder's widow, brother, son and cousins, and usually elected them.",
 "One family has supplied four of Nepal's prime ministers": "Nepal's premiership went to members of one family eight times, and the party they led is still one of the three that share out state posts.",
 "Papua New Guinea's first prime minister put his son in charge of the state's companies and its share in a gas project": "The minister who committed the state's assets to its biggest project was the prime minister's son, and the state lost its "
                                                                                                                          'shares when the loan went unpaid.',
 "Peru's first lady led the ruling party while her husband was president, and both were sentenced to 15 years": "The president's wife held no elected post but ran the governing party, so the person steering the government could not be voted out or "
                                                                                                                'questioned in congress.',
 "Portugal's cabinet held a husband and wife and a father and daughter until a law limited family appointments": "Husbands, wives, parents and children of ministers filled one party's government, and the outcry led to a law against appointing "
                                                                                                                 'relatives.',
 "South Sudan's president made his financial adviser, a businessman under US sanctions, vice-president for nine months": "The vice-presidency was given by decree to the president's money man and taken away by decree nine months later, which shows "
                                                                                                                         "the office is the president's to lend.",
 "St Vincent's prime minister of 24 years made his son ambassador, then foreign minister, then finance minister": "A prime minister's son was moved up through the cabinet's most senior posts while his father led it, and for years the open question "
                                                                                                                  'was whether the office would pass to him.',
 "Taiwan's president, his wife and his son-in-law were all prosecuted over money taken during his eight years in office": 'The president, his wife and his son-in-law were each prosecuted over money taken during his term, and he was sentenced to '
                                                                                                                          'life.',
 "The King of Spain's son-in-law was jailed for taking public money from regional governments through a non-profit institute": "Regional governments paid the king's son-in-law without asking what they were buying, because of who he was.",
 'The daughter of a Chinese premier ran a state power company, and leaked files showed offshore firms in her name': "A premier's daughter ran a state power company while holding offshore companies that Chinese citizens learned of only from foreign "
                                                                                                                    'leaks.',
 "The nephew of West Bengal's chief minister became her party's general secretary and its leader in parliament": "The party's second post went to the leader's nephew, and investigators have questioned him about the sale of school teaching jobs "
                                                                                                                 'under her government.',
 "The son of Bosnia's first president has led his father's party since 2014, and his wife ran Sarajevo's main hospital": "One couple held the party, a seat on the state presidency and the capital's main hospital, so the same household stood over "
                                                                                                                         'politics and public health care in the capital.',
 "The son of Guinea's president of 24 years confessed on television to drug trafficking after his father died": "The president's son was arrested for drug trafficking only once his father was dead and the army had taken over.",
 "The son of Mali's president chaired parliament's defence committee until protests forced him out": "Parliament's check on the army was led by the president's son, so the army's spending was examined by the family of its commander-in-chief.",
 "The son of a Jharkhand party's founder is chief minister, as his father was, and returned to the post after five months in jail": "The office was kept for the founder's son while he was in jail and handed back on his release, which shows the post "
                                                                                                                                    'belongs to the family and not to the party.',
 "The sons of two former Tanzanian presidents hold the presidency of Zanzibar and a ministry in the president's office": "Two former presidents' sons hold the Zanzibar presidency and a ministry at the same time, which shows how the ruling party "
                                                                                                                         "passes office to its leaders' children.",
 "The wife of Ghana's ruler of 19 years led a national women's movement and then his party's vice-chair": "The ruler's wife led a national movement during his rule and took a senior post in his party after it, so the couple kept a hold on the party "
                                                                                                          'once he had left office.',
 "The wife of Moscow's mayor of 18 years became Russia's richest woman through a construction firm": "The mayor governed Russia's capital for 18 years while his wife built a billion-dollar fortune from a construction firm there.",
 "The wife of Serbia's ruler led her own party in coalition with his and was called the power behind him": "The ruler's wife led the junior party in his coalition, so the two halves of the government were husband and wife.",
 "Tonga gave its satellite slots to a company tied to the king's daughter, and a court found Chinese payments went to her and not the state": "Income from a national asset, the kingdom's satellite positions, went to the king's daughter when it "
                                                                                                                                              'should have gone to the treasury.',
 "Two Iranian brothers headed parliament and the judiciary, two of the state's three branches": 'The chamber that makes the laws and the body that applies them were led by brothers, so a dispute between parliament and the courts was a dispute '
                                                                                                'inside one family.',
 "Two brothers governed Argentina's San Luis province for 34 of the 40 years from 1983": "One household governed a province for 34 years, so a generation there grew up under a single family's administration.",
 "Two brothers have each been governor of Mexico's Zacatecas state, and the elder leads the ruling party's deputies": "One family holds a state's governorship and the ruling party's leadership in congress, so the state has no strong voice in the "
                                                                                                                      "capital that is not the family's.",
 'Two cousins from one Punjabi family founded a party together, and one was arrested over jobs he handed out as chief minister': "One family twice supplied the chief minister of Pakistan's largest province, and he is accused of filling its "
                                                                                                                                 "assembly's staff with his own people."}
