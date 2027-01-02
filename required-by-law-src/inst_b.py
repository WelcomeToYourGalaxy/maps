# -*- coding: utf-8 -*-
# Families: contracts, credit and markets; work; harm and the courts.
from menu import I
WM = "Palace of Westminster"; CAP = "United States Capitol"; SCB = "United States Supreme Court Building"

# ============================================================ CONTRACTS, CREDIT AND MARKETS
I("ma", 0, "D", 1875, "Freedom of contract", "London", "United Kingdom", "Royal Courts of Justice",
  "Adults may make whatever lawful bargains they choose, and courts will hold them to what they signed.",
  "Judges said people are the best judges of their own interests, and trade depends on promises being kept.",
  wp="Freedom of contract")
I("ma", 0, "S", 1993, "Unfair Contract Terms Directive (European Union)", "Brussels", "Belgium", "Europa building",
  "Makes a term in a standard consumer contract void if it tips the balance unfairly against the consumer.",
  "The Union said a consumer handed a printed contract has no power to bargain over it.",
  wp="Unfair Terms in Consumer Contracts Directive 1993")
I("ma", 0, "S", 1925, "Federal Arbitration Act", "New York", "United States", "Chamber of Commerce Building (Manhattan)",
  "Makes a written agreement to settle a dispute by private arbitration as binding as any other contract term.",
  "New York merchants who asked for the law said arbitration between businesses was quicker and cheaper than the courts, which at the time refused to enforce such agreements.",
  wp="Federal Arbitration Act")
I("ma", 1, "R", 2011, "AT&T Mobility v. Concepcion", "San Diego, California", "United States", "San Diego",
  "Held that a company's contract can ban customers from joining together in a class action, and that state law cannot stop it.",
  "The court said arbitration is meant to be quick and informal, and class proceedings would make it slow, costly and risky for the company.",
  "The claim was for 30.22 dollars of sales tax charged on a phone advertised as free. The dissent pointed out that no lawyer takes a single case for that sum, so a ban on joining claims is in practice a ban on bringing them. The saving goes to the company and the loss is spread over every customer.",
  "D", wp="AT&T Mobility LLC v. Concepcion", ch="claim", sc=True)
I("ma", 0, "S", 1890, "Sherman Antitrust Act", "Cleveland, Ohio", "United States", "Cleveland",
  "Bans agreements that restrain trade and attempts to monopolise a market. Most countries now have a competition law of this kind.",
  "Congress acted against the oil, sugar and railway trusts, saying no private body should hold the power of a king over the necessaries of life.",
  wp="Sherman Antitrust Act")
I("ma", 0, "S", 1933, "Securities Act 1933", "Wall Street, New York", "United States", "New York Stock Exchange Building",
  "Requires a company selling shares to the public to publish the facts an investor needs, and makes it liable for false statements.",
  "Congress acted after the crash of 1929, saying those who sell securities should tell the truth about them.",
  wp="Securities Act of 1933")
I("ma", 0, "T", 1988, "Basel Accords (bank capital)", "Basel", "Switzerland", "Bank for International Settlements",
  "International standards for how much of its own money a bank must hold against its loans.",
  "Bank supervisors said a common minimum would stop banks competing by running down their safety margin.",
  wp="Basel Framework")
I("ma", 1, "S", 1975, "Credit ratings written into law (SEC Rule 15c3-1)", "Lower Manhattan, New York", "United States", "7 World Trade Center",
  "Made the grades of a few approved private rating agencies part of financial regulation. Many funds may buy only what the agencies rate highly, and the agencies are paid by the sellers of what they rate.",
  "The Securities and Exchange Commission said the ratings were a ready measure of risk that regulators could rely on.",
  "The Financial Crisis Inquiry Commission found that Moody's gave its top grade to an average of 30 mortgage securities every working day in 2006, and that 83 per cent of that year's top-rated mortgage securities were later downgraded. In 2010 Congress ordered regulators to remove references to ratings from their rules.",
  "A", wp="Nationally recognized statistical rating organization")
I("ma", 1, "R", 2012, "NML Capital v. Argentina", "Buenos Aires", "Argentina", "Buenos Aires",
  "Ordered that Argentina could not pay the creditors who had accepted a reduction of its debt unless it paid in full a group of funds that had bought old bonds cheaply and refused the deal.",
  "The New York courts said the bonds promised equal treatment and a contract must be enforced as written.",
  "Holders of about 93 per cent of the debt had accepted the reduction. The order let the remainder block payment to all of them, and Argentina defaulted again in 2014. In 2016 it paid the four main funds 4.65 billion dollars. A country, unlike a company, has no bankruptcy court to bind a minority of creditors.",
  "D", wp="Argentine debt restructuring",
  ppl=[("Thomas P. Griesa", "United States district judge in New York; made the orders"), ("Paul Singer", "Founder of Elliott Management, whose fund NML Capital led the case")])
I("ma", 0, "S", 2010, "Debt Relief (Developing Countries) Act (United Kingdom)", "Westminster, London", "United Kingdom", WM,
  "Stops creditors using British courts to collect in full on old debts of the poorest countries that other creditors have agreed to reduce.",
  "Parliament said funds were buying such debts cheaply and suing for the whole sum, taking money given as debt relief.",
  wp="", url="https://www.legislation.gov.uk/ukpga/2010/22/contents")
I("ma", 0, "S", 1996, "Communications Decency Act, section 230", "White Plains, New York", "United States", "White Plains, New York",
  "Says an online service is not the publisher of what its users post, and may remove posts without becoming liable for the rest.",
  "Congress acted after a court held a service liable because it had tried to moderate its forums, saying services should be free to remove harmful material.",
  wp="Section 230")

# ============================================================ WORK
I("wk", 0, "S", 1938, "Fair Labor Standards Act", "Washington, DC", "United States", CAP,
  "Set a federal minimum wage, overtime pay after 40 hours and limits on child labour.",
  "Congress said labour conditions below a minimum standard of living burden commerce and should be ended.",
  wp="Fair Labor Standards Act of 1938")
I("wk", 1, "D", 1877, "Employment at will", "Albany, New York", "United States", "Albany, New York",
  "An employer may dismiss a worker at any time, for a good reason, a bad reason or none. It is the default rule in 49 of the 50 states.",
  "Courts said the arrangement is mutual: the worker is equally free to leave at any time.",
  "The rule entered American law through an 1877 treatise by the Albany lawyer Horace Wood, and legal historians have found that the cases he cited did not support it. The mutuality is in form only: an employer replaces one worker among many, and the worker loses a whole income. Most other countries require a valid reason for dismissal.",
  "B", wp="At-will employment", big=1,
  ppl=[("Horace Gay Wood", "Albany lawyer; stated the rule in his 1877 treatise on master and servant")])
I("wk", 0, "T", 1930, "ILO Forced Labour Convention (No. 29)", "Geneva", "Switzerland", "International Labour Organization",
  "Commits states to end forced labour. It allows prison labour only under a public authority, and not hired out to private companies.",
  "The International Labour Organization said work extracted under threat of a penalty has no place in a modern economy.",
  wp="Forced Labour Convention")
I("wk", 0, "S", 1935, "National Labor Relations Act", "Washington, DC", "United States", CAP,
  "Gives most private-sector workers the right to form a union, bargain together and strike.",
  "Congress said the inequality of bargaining power between a worker and a corporation depresses wages and causes strikes.",
  wp="National Labor Relations Act of 1935")
I("wk", 1, "D", 1950, "The kafala sponsorship system", "Doha", "Qatar", "Doha",
  "Ties a migrant worker's right to stay in the country to one employer, whose permission was needed to change jobs or leave. Forms of it apply across the Gulf states, Jordan and Lebanon.",
  "Governments said making the employer the sponsor gives someone responsibility for each foreign worker and lets the state manage a large temporary workforce.",
  "Qatar removed the exit permit and the employer's veto over job changes between 2018 and 2020, after a complaint at the International Labour Organization, and Saudi Arabia eased its own rules in 2021. The Guardian counted more than 6,500 deaths of migrant workers from five South Asian countries in Qatar between 2010 and 2020.",
  "A", wp="Kafala system")
I("wk", 0, "S", 2020, "Proposition 22 (California)", "San Francisco", "United States", "San Francisco",
  "Classifies drivers for ride and delivery apps as independent contractors, outside the wage and hour law for employees. The app companies spent more than 200 million dollars to pass it.",
  "The companies said drivers want flexible hours and that treating them as employees would end the service in its present form.",
  wp="2020 California Proposition 22")
I("wk", 0, "S", 2015, "Modern Slavery Act (United Kingdom)", "Westminster, London", "United Kingdom", WM,
  "Requires large companies to publish a yearly statement of what they have done to keep forced labour out of their supply chains.",
  "Parliament said buyers and investors would press companies that could be seen to do nothing.",
  wp="Modern Slavery Act 2015")
I("wk", 0, "T", 1948, "ILO Conventions 87 and 98 (freedom to organise)", "Geneva", "Switzerland", "International Labour Organization",
  "Commit states to let workers form unions of their own choosing and bargain collectively.",
  "The International Labour Organization said freedom of association is essential to sustained progress.",
  wp="Freedom of Association and Protection of the Right to Organise Convention")

# ============================================================ HARM AND THE COURTS
I("ha", 0, "R", 1932, "Donoghue v Stevenson (negligence)", "Paisley, Scotland", "United Kingdom", "Paisley, Renfrewshire",
  "Established that a maker owes a duty of care to whoever ends up using the product, with or without a contract between them.",
  "The House of Lords said a person must take reasonable care not to injure those who would foreseeably be affected by what they do.",
  wp="Donoghue v Stevenson")
I("ha", 0, "S", 1985, "Product Liability Directive (European Union)", "Brussels", "Belgium", "Europa building",
  "Makes a producer liable for injury caused by a defective product without the injured person having to prove fault.",
  "The Union said the producer is best placed to prevent a defect and to insure against it.",
  wp="Product Liability Directive 1985")
I("ha", 0, "S", 1966, "Class actions (Federal Rule 23)", "Washington, DC", "United States", SCB,
  "Lets one person sue on behalf of everyone who suffered the same wrong, so that many small claims can be heard as one case.",
  "The rule's drafters said some wrongs are too small for anyone to sue over alone and would otherwise go unanswered.",
  wp="Class action")
I("ha", 1, "S", 1957, "Price-Anderson Act", "Shippingport, Pennsylvania", "United States", "Shippingport Atomic Power Station",
  "Caps what the owner of a nuclear power plant must pay after an accident and has the public carry the rest.",
  "Congress said no private insurer would cover a reactor accident, and that the young industry needed the protection for its first ten years.",
  "The ten years have been renewed for nearly seventy. In 2024 Congress extended the Act to 2065. An industry that still cannot buy insurance for its largest risk after seven decades is being carried by the public.",
  "C", wp="Price–Anderson Nuclear Industries Indemnity Act",
  ppl=[("Clinton P. Anderson", "Senator for New Mexico; sponsor"), ("Melvin Price", "Representative for Illinois; sponsor")])
I("ha", 1, "S", 1851, "Limitation of Liability Act", "Francis Scott Key Bridge, Baltimore", "United States", "Francis Scott Key Bridge (Baltimore)",
  "Lets the owner of a ship limit what it owes for an accident to the value of the ship afterwards, plus the freight it was earning.",
  "Congress said American shipowners needed the same protection as their British rivals, at a time when a single wreck could ruin an owner.",
  "The Act dates from before modern marine insurance. The owners of the Titanic used it to limit their liability to about 92,000 dollars, the value of the lifeboats and the fares. After a container ship destroyed this bridge in 2024, killing six men, its owner and manager filed under the Act to limit their liability to 43.7 million dollars.",
  "C", wp="Limitation of Liability Act of 1851")
I("ha", 1, "D", 2025, "Defamation law used against critics (Energy Transfer v. Greenpeace)", "Mandan, North Dakota", "United States", "Mandan, North Dakota",
  "Defamation and conspiracy law used by a company against the people who campaigned against it. Such cases are known as SLAPPs, for strategic lawsuits against public participation.",
  "The law of defamation exists to protect a reputation from false statements. The pipeline company said the group had spread falsehoods and incited the protests at Standing Rock.",
  "A jury in this town awarded the pipeline company about 667 million dollars against Greenpeace in March 2025, which the judge later reduced to about 345 million. North Dakota is one of the states with no law allowing such cases to be dismissed early. More than 30 states and the European Union have passed such laws, on the ground that the cost of defending the case is itself the punishment.",
  "C", wp="Energy Transfer v. Greenpeace")
I("ha", 0, "S", 2024, "Anti-SLAPP Directive (European Union)", "Brussels", "Belgium", "Europa building",
  "Lets courts dismiss at an early stage a cross-border lawsuit brought to silence a journalist or campaigner, and order the claimant to pay the costs.",
  "The Union acted after the murder of the Maltese journalist Daphne Caruana Galizia, who was facing more than 40 lawsuits when she died.",
  wp="Strategic lawsuit against public participation")
I("ha", 0, "S", 1789, "Alien Tort Statute", "Federal Hall, New York", "United States", "Federal Hall",
  "One sentence from the first Congress that lets a foreigner sue in a United States court for a wrong committed in violation of the law of nations.",
  "The first Congress wanted foreigners such as ambassadors and merchants to have a remedy in federal court, so that their governments had no cause for quarrel.",
  wp="Alien Tort Statute")
I("ha", 0, "R", 2013, "Kiobel v. Royal Dutch Petroleum", "Bori, Ogoniland", "Nigeria", "Bori City",
  "Held that the Alien Tort Statute does not reach conduct that took place wholly in another country.",
  "The court said American law is presumed not to apply abroad, and that judging foreign conduct risks conflict with other governments.",
  wp="Kiobel v. Royal Dutch Petroleum Co.")
I("ha", 0, "R", 2018, "Jesner v. Arab Bank", "Amman", "Jordan", "Amman",
  "Held that foreign corporations cannot be sued under the Alien Tort Statute.",
  "The court said such cases had caused diplomatic friction for years, and that deciding whether companies can be liable is for Congress.",
  wp="Jesner v. Arab Bank, PLC")
I("ha", 1, "R", 2021, "Nestlé USA v. Doe", "Daloa, cocoa belt", "Cote d'Ivoire", "Daloa",
  "Dismissed the claims of six men from Mali who said they were trafficked as children to cocoa farms in Ivory Coast, against two American companies that buy the cocoa.",
  "The court said the forced labour took place abroad, and that decisions made at the companies' offices in the United States were general corporate activity, which is not enough of a link.",
  "The rule against applying American law abroad exists to avoid judging foreign conduct and offending foreign governments. Here the defendants were American companies and the conduct alleged was their own decisions, taken in the United States. The reason for the rule was absent, and the rule was applied.",
  "C", wp="Nestlé USA, Inc. v. Doe", big=1, ch="isds", sc=True)
I("ha", 0, "R", 2020, "Nevsun Resources v. Araya", "Bisha mine", "Eritrea", "Bisha mine",
  "Allowed Eritrean workers to sue a Canadian mining company in Canada over forced labour at its mine in Eritrea.",
  "The Supreme Court of Canada said international law against slavery and forced labour is part of Canadian law and companies are not exempt from it.",
  wp="Nevsun Resources Ltd v Araya")
