# -*- coding: utf-8 -*-
# Families: companies, liability and insolvency, property.
from menu import I
WM = "Palace of Westminster"; CAP = "United States Capitol"; SCB = "United States Supreme Court Building"

# ============================================================ COMPANIES
I("co", 0, "S", 1844, "Joint Stock Companies Act 1844", "Westminster, London", "United Kingdom", WM,
  "Let any group of people form a company by registering it, in place of asking the Crown or Parliament for a charter.",
  "Parliament said open registration would end the granting of charters as favours and put every company on a public register that anyone could inspect.",
  wp="Joint Stock Companies Act 1844")
I("co", 1, "R", 1919, "Dodge v. Ford Motor Co. (shareholder primacy)", "Highland Park, Michigan", "United States", "Highland Park Ford Plant",
  "Ordered Ford to pay its shareholders a dividend of 19.3 million dollars and stated that a business corporation is run primarily for the profit of its stockholders.",
  "The court said the shareholders had put in their money to earn a profit. Directors may choose how to earn it, but they may not turn the company to another purpose.",
  "The court treated the company as the shareholders' property. The same body of law treats the company as a separate person, so that shareholders do not pay its debts. They are given an owner's claim on the profit without an owner's responsibility for the harm, and the people who carry that harm have no claim at all.",
  "D", wp="Dodge v. Ford Motor Co.", big=1, ch="primacy",
  ppl=[("Russell C. Ostrander", "Chief Justice of the Michigan Supreme Court; wrote the opinion"), ("John F. Dodge", "Shareholder who brought the case"), ("Horace E. Dodge", "Shareholder who brought the case"),
       ("Milton Friedman", "Economist; his 1970 essay in the New York Times, that the social responsibility of business is to increase its profits, gave the rule its popular form")])
I("co", 1, "R", 1986, "Revlon v. MacAndrews & Forbes", "Revlon's head office, New York", "United States", "General Motors Building (Manhattan)",
  "Held that once a company is certain to be sold, its directors must act as auctioneers and get the highest price for the shareholders.",
  "The Delaware Supreme Court said that when a company is about to be broken up there is no long-term future left for the board to protect, so the only interest remaining is the price the shareholders receive.",
  "A sale is the moment when jobs, suppliers and the towns around a company's plants have the most to lose. The ruling says the board may consider them only where doing so brings some benefit to shareholders, so at the point of greatest risk they drop out of the board's lawful concerns.",
  "D", wp="Revlon, Inc. v. MacAndrews & Forbes Holdings, Inc.", ch="primacy",
  ppl=[("Andrew G. T. Moore II", "Justice of the Delaware Supreme Court; wrote the opinion"), ("Ronald Perelman", "Chairman of Pantry Pride, the bidder that brought the case and won control of Revlon")])
I("co", 1, "R", 2010, "eBay v. Newmark", "craigslist, San Francisco", "United States", None,
  "Struck down the measures craigslist's founders used to keep eBay from gaining control, because their aim was to protect a way of running the site that did not seek the most profit.",
  "The judge said the founders had chosen the for-profit company form and taken eBay's money, and so had accepted the duty to promote the company's value for its stockholders. A business with another purpose could use another legal form.",
  "When craigslist was incorporated in 1999, no other form existed for a business of its kind. The first benefit corporation statute in the United States passed in Maryland in 2010, and Delaware created its own in 2013, three years after the ruling. The choice the reasoning rests on was not on offer.",
  "B", wp="Shareholder primacy", ll=[-122.4660, 37.7636], big=1, ch="primacy",
  url="https://law.justia.com/cases/delaware/court-of-chancery/2010/143440-1.html",
  ppl=[("William B. Chandler III", "Chancellor of the Delaware Court of Chancery; wrote the opinion")])
I("co", 0, "D", 1984, "The business judgment rule (Aronson v. Lewis)", "Dover, Delaware", "United States", "Dover, Delaware",
  "Courts do not second-guess a business decision that directors made honestly and with care, even if it turns out badly.",
  "Judges are not managers. A board that could be sued over every decision that lost money would stop taking the risks a business has to take.",
  wp="Business judgment rule")
I("co", 1, "S", 1899, "Delaware General Corporation Law", "Dover, Delaware", "United States", "Old State House (Dover, Delaware)",
  "Sets the rules for the internal affairs of any company that registers in Delaware, wherever it does business. About two thirds of the Fortune 500 are registered there.",
  "Delaware says a flexible law, a specialist court and a large body of case law give companies certainty. The state copied New Jersey's liberal law in 1899 in order to draw registrations and the fees that come with them.",
  "Delaware is paid by the companies whose duties it writes. Fees from registered companies are among the largest sources of the state's revenue, while the workers, customers and neighbours of those companies in other states and countries have no vote in Delaware.",
  "D", wp="Delaware corporation", ch="primacy")
I("co", 1, "S", 2006, "Companies Act 2006, section 172", "Westminster, London", "United Kingdom", WM,
  "Tells a director to promote the success of the company for the benefit of its members, the shareholders, while having regard to employees, the community and the environment.",
  "The government's Company Law Review said that directors who look to the long term and take account of other groups will serve shareholders best, so one duty to shareholders would protect everyone.",
  "Only the company or its shareholders can enforce the duty. An employee, a neighbour or a campaign group cannot. In 2023 the High Court refused to let the charity ClientEarth, a shareholder, bring a claim against Shell's directors over climate risk. The groups the section lists have no way to make a board have regard to them.",
  "B", wp="Companies Act 2006", url="https://www.legislation.gov.uk/ukpga/2006/46/section/172", ch="primacy")
I("co", 0, "S", 1976, "Codetermination Act (Germany)", "Bonn", "Germany", "Bundeshaus (Bonn)",
  "Gives employees half of the seats on the supervisory board of any German company with more than 2,000 workers.",
  "The Bundestag said people who put their working lives into a company should share in its control alongside those who put in money.",
  wp="Codetermination in Germany")
I("co", 0, "S", 2013, "Companies Act 2013, section 135 (India)", "New Delhi", "India", "Parliament House, New Delhi",
  "Requires large Indian companies to spend 2 per cent of their average profit on social projects each year, or explain why they did not.",
  "Parliament said companies draw on society's resources and should return part of their profit to it.",
  wp="Companies Act, 2013")
I("co", 0, "S", 2010, "Benefit corporation statutes", "Annapolis, Maryland", "United States", "Maryland State House",
  "Let a for-profit company write a public benefit into its charter, so that directors may weigh it against shareholder return. Maryland passed the first in 2010.",
  "Legislators said founders who want to pursue a social purpose need protection from lawsuits by shareholders.",
  wp="Benefit corporation")
I("co", 0, "S", 2019, "PACTE Law (France)", "Paris", "France", "Palais Bourbon",
  "Rewrote the Civil Code to say a company is managed in its own corporate interest, taking into consideration the social and environmental effects of its activity.",
  "The government said the purpose of a company could no longer be reduced to the interest of its partners.",
  wp="", url="https://www.legifrance.gouv.fr/loda/id/JORFTEXT000038496102/")
I("co", 0, "S", 1976, "Corporations Law, article 154 (Brazil)", "Brasília", "Brazil", "National Congress Palace",
  "Says a company officer must pursue the company's interests while meeting the requirements of the public good and the social function of the company.",
  "Brazil's law treats property, including a company, as carrying a social function.",
  wp="", url="https://www.planalto.gov.br/ccivil_03/leis/l6404consol.htm")
I("co", 0, "S", 2023, "Company Law, article 20 (China)", "Beijing", "China", "Great Hall of the People",
  "Says a company shall take into account the interests of its employees, consumers and other parties, and of environmental protection.",
  "The legislature said companies should bear social responsibility as well as earn profit.",
  wp="Company Law of the People's Republic of China")
I("co", 0, "T", 1999, "OECD Principles of Corporate Governance", "Paris", "France", "Château de la Muette",
  "A non-binding international standard for how listed companies should be governed, used by regulators and stock exchanges.",
  "Governments said common standards would help investors trust companies in other countries.",
  wp="Corporate governance")
I("co", 0, "S", 2008, "Companies Act 2008, social and ethics committees (South Africa)", "Cape Town", "South Africa", "Houses of Parliament, Cape Town",
  "Requires listed and other large companies to appoint a board committee that monitors the company's record on labour, the environment and corruption.",
  "Parliament said companies are central to the country's social and economic life and should be held to account for more than profit.",
  wp="South African company law")

# ============================================================ LIABILITY AND INSOLVENCY
I("li", 0, "S", 1855, "Limited Liability Act 1855", "Westminster, London", "United Kingdom", WM,
  "Let the shareholders of a registered company lose no more than the money they paid for their shares, whatever the company owes.",
  "Parliament said small savers could then invest without staking their homes, and that anyone lending to a company, warned by the word Limited in its name, could protect themselves.",
  wp="Limited Liability Act 1855", big=1)
I("li", 0, "R", 1897, "Salomon v A Salomon & Co", "Whitechapel, London", "United Kingdom", "Whitechapel High Street",
  "Confirmed that a registered company is a separate legal person from its owners, even when one person owns nearly all of it.",
  "The House of Lords said the statute set no test of independence. Once a company is properly registered it is a different person from its members, and judges may not add conditions Parliament left out.",
  wp="Salomon v A Salomon & Co Ltd", big=1)
I("li", 1, "R", 1990, "Adams v Cape Industries", "Owentown, Texas", "United States", None,
  "Refused to enforce against the English parent company, Cape, the judgments won in Texas by workers made ill by asbestos at a factory supplied by its subsidiaries.",
  "The Court of Appeal said the law allows a group of companies to arrange its affairs so that future liabilities fall on a subsidiary. Whether or not that is desirable, it said, the right is inherent in company law.",
  "Limited liability was justified by the lender who can read the word Limited, check the accounts and charge for the risk. A worker breathing asbestos dust made no such choice. The ruling carries the protection from people who agreed to deal with a company over to people it injured.",
  "C", wp="Adams v Cape Industries plc", ll=[-95.1958, 32.4358], ch="shield",
  ppl=[("Christopher Slade", "Lord Justice of Appeal; gave the judgment of the court")])
I("li", 1, "D", 1986, "Forum non conveniens (In re Union Carbide)", "Federal court, Foley Square, New York", "United States", "Thurgood Marshall United States Courthouse",
  "Sent the lawsuits of the Bhopal victims against Union Carbide out of the American courts, on condition that the company accept the jurisdiction of India's.",
  "The judge said the plant, the witnesses and the victims were in India, and that keeping the case would be another example of imperialism, in which a foreign court imposed its rules on a developing country.",
  "The Government of India, suing for the victims, had told the court that its own courts could not handle a case of that size. The case ended three years later in a settlement worked out without a trial. Union Carbide's chairman was charged in India and never appeared.",
  "B", wp="Bhopal disaster", ch="shield",
  ppl=[("John F. Keenan", "United States district judge; made the order"), ("Warren Anderson", "Chairman of Union Carbide at the time of the leak; charged in India and never stood trial")])
I("li", 1, "R", 1989, "Union Carbide v. Union of India (the Bhopal settlement)", "Bhopal, Madhya Pradesh", "India", "Bhopal",
  "Approved a payment of 470 million dollars by Union Carbide to end every civil claim arising from the gas leak.",
  "The Supreme Court of India said the victims had waited five years and needed relief at once, which a full trial would delay for many more.",
  "The sum was worked out on about 3,000 deaths and 102,000 injuries. By 2003 the government had paid claims for 15,310 deaths and 554,895 injuries out of the same money. The average paid to the family of someone killed was about 2,200 dollars.",
  "B", wp="Bhopal disaster", ch="shield",
  ppl=[("R. S. Pathak", "Chief Justice of India; presided over the bench that approved the settlement")])
I("li", 1, "S", 1989, "The Texas divisional merger", "Austin, Texas", "United States", "Texas State Capitol",
  "Lets a Texas company divide itself into two or more new companies and choose which of them receives its debts.",
  "Texas said the provision gives businesses flexibility to reorganise without transferring each asset one at a time.",
  "The provision is now used to put injury claims into a new company and place only that company in bankruptcy. A federal appeals court threw out Johnson & Johnson's first attempt in 2023 because the new company, backed by its parent, was not in financial distress. The statute itself is unchanged.",
  "C", wp="Texas two-step bankruptcy", ch="shield",
  ppl=[("Thomas L. Ambro", "Judge of the United States Court of Appeals for the Third Circuit; wrote the 2023 opinion that rejected the first Johnson & Johnson filing"),
       ("Christopher M. Lopez", "United States bankruptcy judge in Houston; rejected the third filing on 31 March 2025")])
I("li", 0, "S", 1978, "Chapter 11 of the Bankruptcy Code", "Washington, DC", "United States", CAP,
  "Lets a company that cannot pay its debts keep operating under court protection while it agrees a plan with its creditors.",
  "Congress said a business kept running is worth more to creditors and workers than one sold off in pieces.",
  wp="Chapter 11, Title 11, United States Code")
I("li", 0, "R", 2024, "Harrington v. Purdue Pharma", "Stamford, Connecticut", "United States", "Stamford, Connecticut",
  "Held that a bankruptcy court cannot release the Sackler family, who had not filed for bankruptcy themselves, from the claims of opioid victims without the victims' consent.",
  "The court said the bankruptcy code gives a discharge to the debtor who puts its assets on the table, and to no one else.",
  wp="Harrington v. Purdue Pharma L.P.")
I("li", 0, "R", 2013, "Piercing the corporate veil (Prest v Petrodel)", "London", "United Kingdom", "Middlesex Guildhall",
  "Set out when a court may look through a company to the person behind it: when that person uses the company to evade a legal obligation that already exists.",
  "The Supreme Court said the separate company is the basis of commercial life and may be set aside only for abuse.",
  wp="Prest v Petrodel Resources Ltd")
I("li", 0, "R", 2019, "Vedanta Resources v Lungowe", "Chingola, Zambia", "Zambia", "Chingola",
  "Allowed 1,826 Zambian villagers to sue a London parent company in England over pollution from its subsidiary's copper mine.",
  "The Supreme Court said a parent that takes charge of its group's environmental standards may owe a duty of care to the people those standards are meant to protect.",
  wp="Lungowe v Vedanta Resources plc")
I("li", 0, "S", 2017, "Duty of Vigilance Law (France)", "Paris", "France", "Palais Bourbon",
  "Requires the largest French companies to publish and carry out a plan to prevent serious harm to people and the environment by their subsidiaries and suppliers.",
  "The National Assembly acted after the Rana Plaza factory collapse of 2013, saying parent companies should answer for the chains they control.",
  wp="", url="https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000034290626")
I("li", 0, "S", 2024, "Corporate Sustainability Due Diligence Directive (European Union)", "Brussels", "Belgium", "Europa building",
  "Requires large companies active in the European Union to find and address human rights and environmental harm in their chains of activity.",
  "The Union said voluntary standards had not worked and that one rule across its market was fairer to companies.",
  wp="Corporate Sustainability Due Diligence Directive")
I("li", 0, "S", 2021, "Supply Chain Due Diligence Act (Germany)", "Berlin", "Germany", "Reichstag building",
  "Requires large companies in Germany to check their direct suppliers for forced labour, child labour and certain environmental harm.",
  "The Bundestag said a government survey had found that fewer than one in five large companies met the voluntary standard.",
  wp="Supply Chain Act")
I("li", 1, "R", 1886, "Santa Clara County v. Southern Pacific Railroad", "San Jose, California", "United States", "San Jose, California",
  "A tax case whose printed headnote says corporations are persons under the Fourteenth Amendment. Later courts treated the note as settled law.",
  "No reason was given. The Chief Justice said from the bench, before argument, that the court did not wish to hear the question because all the justices were of the opinion that the amendment applies to corporations. The opinion itself does not decide it.",
  "The amendment was written in 1868 to protect people freed from slavery. Justice Hugo Black counted in 1938 that, of the cases in which the court had applied it in its first fifty years, less than one half of one per cent invoked it to protect Black Americans and more than half asked that its benefits be extended to corporations.",
  "C", wp="Santa Clara County v. Southern Pacific Railroad Co.", big=1, ch="shield", sc=True,
  ppl=[("J. C. Bancroft Davis", "Reporter of Decisions of the Supreme Court and a former railroad company president; wrote the headnote"), ("Morrison Waite", "Chief Justice; made the statement from the bench that the headnote records")])
I("li", 0, "R", 2014, "Burwell v. Hobby Lobby Stores", "Oklahoma City, Oklahoma", "United States", "Oklahoma City",
  "Held that a closely held for-profit company can claim a religious exemption from a federal rule, here the requirement to cover contraception in staff health insurance.",
  "The court said Congress defined person to include corporations, and that protecting a family company protects the religious freedom of the family that owns it.",
  wp="Burwell v. Hobby Lobby Stores, Inc.")

# ============================================================ PROPERTY: LAND, MINERALS AND IDEAS
I("pr", 0, "C", 1791, "Eminent domain with just compensation (Fifth Amendment)", "Federal Hall, New York", "United States", "Federal Hall",
  "Lets government take private property for public use and requires it to pay a fair price. Almost every country has an equivalent.",
  "A road, a railway or a reservoir could be blocked by a single owner, so the public is allowed to buy the land at a fair price without consent.",
  wp="Eminent domain in the United States")
I("pr", 1, "R", 2005, "Kelo v. City of New London", "Fort Trumbull, New London, Connecticut", "United States", "Fort Trumbull",
  "Allowed a city to take people's homes and hand the land to a private developer, on the ground that the new development would bring jobs and tax.",
  "The court said promoting economic development is a traditional function of government, and that judges should defer to a city's own judgment of what will benefit it.",
  "The development was never built. Pfizer, whose research centre the plan was designed around, left New London in 2009, and the land where the homes stood lay empty for more than a decade. More than forty states changed their laws afterwards to restrict such takings.",
  "B", wp="Kelo v. City of New London", big=1, ch="state", sc=True)
I("pr", 1, "S", 1894, "Land Acquisition Act 1894 (India)", "Nandigram, West Bengal", "India", "Nandigram",
  "A colonial statute that let the state take land for any public purpose, including for private companies, with payment set by an official. It stayed in force in India until 2013.",
  "The government of British India said railways, canals and industry could not be built if each owner had to agree.",
  "Parliament repealed it in 2013. The law that replaced it requires the consent of most affected families before land is taken for a private project, and a study of the social effects first. In 2007 police had shot dead 14 villagers at Nandigram who were resisting an acquisition for a chemical industry zone.",
  "A", wp="Land Acquisition Act 1894", ch="state")
I("pr", 0, "S", 2013, "Right to Fair Compensation in Land Acquisition Act (India)", "New Delhi", "India", "Parliament House, New Delhi",
  "Requires the consent of 80 per cent of affected families before land is taken for a private project, a study of the social effects, and higher payment.",
  "Parliament said the 1894 law had caused forced takings and long conflict.",
  wp="Right to Fair Compensation and Transparency in Land Acquisition, Rehabilitation and Resettlement Act, 2013")
I("pr", 1, "D", 1493, "Inter caetera (the doctrine of discovery)", "Vatican City", "Vatican City", "Apostolic Palace",
  "A papal decree granting Spain the lands its explorers found that no Christian ruler held. European powers built on it the rule that discovery gave them title to inhabited land.",
  "The decree said the Catholic faith should be spread and that barbarous nations should be brought to it, and treated land not ruled by a Christian as available.",
  "The Vatican repudiated the doctrine on 30 March 2023, saying it is not part of the teaching of the Catholic Church and that the decrees did not reflect the equal dignity and rights of Indigenous peoples. The court rulings built on it were not changed.",
  "A", wp="Inter caetera", big=1, ch="state",
  ppl=[("Pope Alexander VI", "Issued the decree on 4 May 1493")])
I("pr", 1, "R", 1823, "Johnson v. M'Intosh", "Vincennes, Indiana", "United States", "Vincennes, Indiana",
  "Made the doctrine of discovery part of United States law: the discovering nation owns the land, and Native nations keep only a right to occupy it that the government alone can buy or end.",
  "Chief Justice Marshall said every European power had acted on the principle, that title in the United States was built on it, and that a court of the conqueror could not question it, however extravagant the claim might appear.",
  "The opinion itself calls the claim an extravagant pretension. The religious premise under it was repudiated by the Vatican in 2023, and the courts of Australia and Canada have rejected the same doctrine. In the United States it is still cited.",
  "A", wp="Johnson v. McIntosh", big=1, ch="state", sc=True)
I("pr", 1, "R", 1888, "St Catherine's Milling v The Queen", "Wabigoon Lake, Ontario", "Canada", "Wabigoon Lake",
  "Described the land rights of Indigenous peoples in Canada as a personal right to use the land, dependent upon the good will of the Sovereign.",
  "The Privy Council in London said title to the land had been in the Crown since the royal proclamation of 1763, and the Indigenous interest was a burden on it that the Crown could remove.",
  "The Supreme Court of Canada held in 1973 that Indigenous title exists in law whether or not the Crown has recognised it, and in 2014 that the idea that no one owned the land before Europeans arrived never applied in Canada.",
  "A", wp="Aboriginal title", url="https://www.bailii.org/uk/cases/UKPC/1888/1888_70.html", ch="state",
  ppl=[("William Watson, Baron Watson", "Law lord; gave the judgment of the Privy Council")])
I("pr", 1, "R", 1903, "Lone Wolf v. Hitchcock", "Anadarko, Oklahoma", "United States", "Anadarko, Oklahoma",
  "Held that Congress may break a treaty with a Native nation and take its land without its consent.",
  "The court said Congress had always held full power over Native nations as their guardian, and must be presumed to act in good faith towards them.",
  "The law the court upheld opened more than two million acres of the Kiowa, Comanche and Apache reservation to settlers, on an agreement the tribes said had been obtained by fraud and without the signatures their treaty required. The good faith was presumed in the same case that showed its absence.",
  "B", wp="Lone Wolf v. Hitchcock", ch="state", sc=True)
I("pr", 1, "R", 1955, "Tee-Hit-Ton Indians v. United States", "Wrangell, Alaska", "United States", "Wrangell, Alaska",
  "Held that Native land never recognised by a treaty or statute can be taken by the government without any payment.",
  "The court said that every American schoolboy knows the tribes were deprived of their ancestral ranges by force, and that land held in this way is occupied by permission of the government and is not property.",
  "The reason is conquest. In Alaska there had been no war and no treaty: the Tlingit were living on the land when the government sold its timber to a pulp company in 1951. Congress did not rely on the ruling when it settled Alaska Native claims in 1971 with payment and 44 million acres.",
  "B", wp="Tee-Hit-Ton v. United States", ch="state", sc=True)
I("pr", 1, "D", 1889, "Terra nullius (Cooper v Stuart)", "Sydney, New South Wales", "Australia", "Sydney",
  "Treated Australia in 1788 as land without settled inhabitants or settled law, so that the whole continent became the property of the British Crown.",
  "The Privy Council said New South Wales had been a tract of territory practically unoccupied, peacefully annexed to the British dominions.",
  "The High Court of Australia overruled it in 1992 in the Mabo case. It called the premise a fiction that depended on a discriminatory denigration of Indigenous inhabitants, and held that their title to land had survived.",
  "A", wp="Terra nullius", ch="state",
  ppl=[("William Watson, Baron Watson", "Law lord; gave the judgment of the Privy Council")])
I("pr", 0, "R", 1992, "Mabo v Queensland (No 2)", "Mer (Murray Island), Torres Strait", "Australia", "Murray Island, Queensland",
  "Recognised that Indigenous title to land survived British settlement in Australia.",
  "The High Court said the common law could not keep a rule that rested on treating a people as too low to own land.",
  wp="Mabo v Queensland (No 2)")
I("pr", 0, "R", 2014, "Tsilhqot'in Nation v British Columbia", "Nemaiah Valley, British Columbia", "Canada", "Nemaiah Valley",
  "The first court declaration of Aboriginal title to a specific area in Canada, about 1,750 square kilometres.",
  "The Supreme Court said regular use of land for hunting, fishing and other purposes is enough to show title, which gives the right to decide how the land is used.",
  wp="Tsilhqotʼin Nation v British Columbia")
I("pr", 0, "T", 1989, "ILO Convention 169 on Indigenous and Tribal Peoples", "Geneva", "Switzerland", "International Labour Organization",
  "A binding treaty requiring governments to consult Indigenous peoples and recognise their ownership of the land they traditionally occupy.",
  "The International Labour Organization said its earlier convention had wrongly aimed at assimilation.",
  wp="Indigenous and Tribal Peoples Convention, 1989")
I("pr", 0, "T", 2007, "UN Declaration on the Rights of Indigenous Peoples", "United Nations, New York", "United States", "Headquarters of the United Nations",
  "Sets out the rights of Indigenous peoples to their lands and to free, prior and informed consent. 143 states voted for it and four against.",
  "The General Assembly said Indigenous peoples had suffered historic injustices through colonisation and the taking of their lands.",
  wp="Declaration on the Rights of Indigenous Peoples")
I("pr", 1, "R", 2005, "City of Sherrill v. Oneida Indian Nation", "Sherrill, New York", "United States", "Sherrill, New York",
  "Held that the Oneida Nation could not regain authority over land inside its old reservation by buying it back, because too much time had passed.",
  "The court said two centuries had gone by, the land was now governed by the state and its towns, and upsetting settled expectations so late would be disruptive.",
  "The same court had accepted in 1985 that New York bought the land in breach of federal law. For most of the two centuries that followed, the Oneida had no means of suing: tribes gained a general right to bring federal cases without the government's consent only in 1966. The delay counted against them was built into the law.",
  "B", wp="City of Sherrill v. Oneida Indian Nation of New York", ch="state", sc=True)
I("pr", 1, "S", 2023, "Law 14.701, the time-limit rule for Indigenous land (Brazil)", "Ibirama-La Klãnõ territory, Santa Catarina", "Brazil", None,
  "Says Indigenous peoples can claim only the land they physically occupied on 5 October 1988, the day Brazil's constitution came into force.",
  "Supporters in Congress said a fixed date gives farmers and investors legal certainty and ends claims without limit.",
  "Brazil's Supreme Federal Court had ruled the same rule unconstitutional by nine votes to two in September 2023, in a case brought by the Xokleng people. Congress passed it as a statute a week later and overrode the president's veto in December. Many peoples were not on their land in 1988 because they had been driven off it.",
  "A", wp="Milestone thesis", ll=[-49.6278, -26.9578], ch="state")
I("pr", 1, "S", 1927, "Indian Forest Act 1927", "New Delhi", "India", "Parliament House, New Delhi",
  "Lets the state declare any forest to be government property and makes it an offence for the people living there to graze animals, cut wood or farm without permission.",
  "The colonial government said forests had to be managed scientifically to secure a lasting supply of timber.",
  "Parliament recorded in the Forest Rights Act of 2006 that the rights of forest-dwelling peoples were not recognised when state forests were consolidated, under colonial rule and after it, and called the result a historical injustice. The 1927 Act is still in force beside it.",
  "A", wp="Indian Forest Act, 1927")
I("pr", 0, "S", 2006, "Forest Rights Act (India)", "Niyamgiri hills, Odisha", "India", "Niyamgiri",
  "Recognises the rights of forest-dwelling communities to live in, use and manage forest land. Under it, twelve village councils voted in 2013 to refuse a bauxite mine in the Niyamgiri hills.",
  "Parliament said it was correcting a historical injustice done when forests were taken over by the state.",
  wp="Forest Rights Act (India)")
I("pr", 1, "S", 1872, "General Mining Law", "Goldstrike mine, Nevada", "United States", "Goldstrike mine",
  "Lets anyone who finds gold, silver, copper or other hardrock minerals on federal public land stake a claim and mine them. The miner pays no royalty to the public.",
  "Congress said free access to minerals would draw settlers to the West and develop it.",
  "The West has been settled for more than a century, and oil, gas and coal on the same land have paid royalties since 1920. In 1994 the Interior Secretary had to sign over land at this mine holding gold then valued at about 10 billion dollars for 9,765 dollars. The Government Accountability Office counted at least 140,000 abandoned hardrock mine features on federal land in 2020.",
  "C", wp="General Mining Act of 1872", big=1, ch="pollute",
  ppl=[("William M. Stewart", "Senator for Nevada and mining lawyer; chief author of the mining laws of 1866 and 1872"), ("Ulysses S. Grant", "President; signed the Act on 10 May 1872"),
       ("Bruce Babbitt", "Interior Secretary; signed the 1994 transfer under protest and called it the biggest gold heist since the days of Butch Cassidy")])
I("pr", 0, "S", 1920, "Mineral Leasing Act", "Teapot Dome, Wyoming", "United States", "Teapot Dome scandal",
  "Took oil, gas and coal on federal land out of the 1872 system. Companies lease the right to extract them and pay the public a royalty.",
  "Congress said the public should be paid for fuel taken from public land.",
  wp="Mineral Leasing Act of 1920")
I("pr", 1, "S", 2001, "Land Law 2001, economic land concessions (Cambodia)", "Sre Ambel, Koh Kong", "Cambodia", "Srae Ambel District",
  "Lets the government lease state land to companies for plantations for up to 99 years.",
  "The government said large plantations would bring investment, jobs and rural development.",
  "In May 2012 the government itself stopped granting new concessions and ordered a review of the existing ones, after years of evictions. In Koh Kong, families lost their farmland in 2006 to sugar plantations that exported to Europe.",
  "A", wp="Land grabbing")
I("pr", 0, "S", 1624, "Statute of Monopolies (patents)", "Westminster, London", "United Kingdom", WM,
  "Banned royal monopolies, with one exception: a grant of limited length to the true inventor of a new manufacture. Modern patents last 20 years.",
  "Parliament said a short exclusive right rewards invention, and that the public gains when the invention is published and the right runs out.",
  wp="Statute of Monopolies")
I("pr", 0, "T", 1886, "Berne Convention (copyright)", "Bern", "Switzerland", "Bern",
  "Makes copyright automatic in every member country from the moment a work is created.",
  "States said authors should be protected abroad on the same terms as at home.",
  wp="Berne Convention")
I("pr", 0, "R", 1980, "Diamond v. Chakrabarty", "Schenectady, New York", "United States", "Schenectady, New York",
  "Allowed a patent on a living thing for the first time, a bacterium engineered in a General Electric laboratory.",
  "The court said the patent statute covers anything under the sun that is made by man, and that it was for Congress to draw any line.",
  wp="Diamond v. Chakrabarty")
I("pr", 1, "R", 2001, "J.E.M. Ag Supply v. Pioneer Hi-Bred", "Belmond, Iowa", "United States", "Belmond, Iowa",
  "Held that seeds and plants can be covered by ordinary patents, in addition to the special protection Congress had written for plant breeders.",
  "The court said the patent statute is broad, and nothing in the plant laws takes plants out of it.",
  "Congress had struck its own balance for seed in the Plant Variety Protection Act of 1970, which lets farmers save seed from their crop and lets researchers use protected varieties. An ordinary patent has neither exception. The ruling let seed companies choose the right that leaves the farmer's exception out.",
  "C", wp="J. E. M. Ag Supply, Inc. v. Pioneer Hi-Bred International, Inc.", ch="claim", sc=True)
I("pr", 1, "R", 2013, "Bowman v. Monsanto Co.", "Sandborn, Indiana", "United States", "Sandborn, Indiana",
  "Held that a farmer who plants patented seed and saves seed from the crop to plant again has made an illegal copy.",
  "The court said that if buying one seed gave the right to grow endless generations, a patent on seed would be worthless after the first sale.",
  "The patent bargain was designed for machines, which do not reproduce. Applied to seed, it gives the patent owner control of every later generation of a crop, which is the control Congress declined to give breeders in 1970. Monsanto had filed 144 lawsuits involving 410 farmers by 2013, according to the Center for Food Safety.",
  "C", wp="Bowman v. Monsanto Co.", ch="claim", sc=True)
I("pr", 1, "T", 1994, "TRIPS Agreement", "Marrakesh", "Morocco", "Marrakesh",
  "Requires every member of the World Trade Organization to grant patents of at least 20 years in all fields, including medicines, and to protect plant varieties.",
  "The governments that proposed it said strong protection everywhere rewards research and encourages companies to bring technology to poorer countries.",
  "The members had to qualify it within seven years. In 2000 a year of patented HIV treatment cost about 10,000 dollars a patient. In 2001 the Indian firm Cipla offered a generic version for 350 dollars, and 39 drug companies were suing South Africa over a law to import cheaper medicines. That November the members declared that the agreement should not prevent them from protecting public health.",
  "A", wp="TRIPS Agreement", big=1, ch="claim",
  ppl=[("Edmund T. Pratt Jr.", "Chief executive of Pfizer; chaired the United States government's trade advisory committee and co-founded the Intellectual Property Committee of company heads that drafted the industry's proposals"),
       ("John R. Opel", "Chairman of IBM; co-founded the Intellectual Property Committee with Pratt in 1986")])
I("pr", 1, "T", 1991, "UPOV Convention, 1991 Act", "Geneva", "Switzerland", "International Union for the Protection of New Varieties of Plants",
  "Gives plant breeders exclusive rights over new varieties and narrows the farmer's freedom to save, exchange and sell seed of a protected variety.",
  "Its members said breeders will invest in better varieties only if they can earn a return on each one.",
  "It was written by a small group of industrial countries for commercial seed markets. It is now a condition in trade agreements with countries where most seed is still saved and exchanged by farmers, and where saving it becomes an offence.",
  "C", wp="International Union for the Protection of New Varieties of Plants", ch="claim")
I("pr", 0, "T", 2001, "Doha Declaration on TRIPS and Public Health", "Doha", "Qatar", "Doha",
  "Affirms that each member of the World Trade Organization may override a patent to protect public health and decide for itself what counts as an emergency.",
  "Members said the patent agreement should not prevent them from protecting public health.",
  wp="Doha Declaration")
I("pr", 0, "S", 1980, "Bayh-Dole Act", "West Lafayette, Indiana", "United States", "Purdue University",
  "Lets universities and companies own patents on inventions made with federal research money.",
  "Congress said thousands of patents owned by the government were going unused and that private owners would bring them to market.",
  wp="Bayh–Dole Act")
I("pr", 0, "R", 2013, "Novartis v. Union of India (Patents Act, section 3(d))", "Chennai, Tamil Nadu", "India", "Chennai",
  "Upheld India's rule that a new form of a known medicine cannot be patented unless it works markedly better.",
  "Parliament wrote the rule to stop patents being extended by small changes, and the Supreme Court said it applied to the cancer drug in the case.",
  wp="Novartis v. Union of India and Others")
I("pr", 1, "S", 1998, "Copyright Term Extension Act", "Derry, New Hampshire", "United States", "Derry, New Hampshire",
  "Added 20 years to copyright in the United States, for works not yet made and for works made decades earlier. Company-owned works went from 75 to 95 years.",
  "Congress said a longer term would match the European Union's and give authors more reason to create.",
  "A longer term cannot cause a work that already exists to be created. Seventeen economists, five of them Nobel laureates, told the Supreme Court that the extra years added almost nothing to the reward for new works. The Act kept the earliest Mickey Mouse film out of the public domain until 2024.",
  "B", wp="Copyright Term Extension Act",
  ppl=[("Bill Clinton", "President; signed the Act on 27 October 1998")])
