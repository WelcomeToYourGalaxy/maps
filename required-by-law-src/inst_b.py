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
I("ma", 1, "R", 2001, "Circuit City Stores v. Adams", "Santa Rosa, California", "United States", "Santa Rosa, California",
  "Held that the arbitration statute of 1925 covers employment contracts, so an employer can require a worker to give up the right to sue as a condition of the job.",
  "The court said the Act's exclusion of seamen, railroad employees and any other class of workers engaged in commerce means transport workers only, so every other job contract is covered.",
  "The Act was requested by merchants for disputes between businesses. At the Senate hearing in 1923 the lawyer presenting the bill for the American Bar Association said it was not intended to be an act referring to labour disputes at all. Four justices dissented on that history.",
  "C", wp="Circuit City Stores, Inc. v. Adams", ch="claim", sc=True)
I("ma", 1, "R", 2011, "AT&T Mobility v. Concepcion", "San Diego, California", "United States", "San Diego",
  "Held that a company's contract can ban customers from joining together in a class action, and that state law cannot stop it.",
  "The court said arbitration is meant to be quick and informal, and class proceedings would make it slow, costly and risky for the company.",
  "The claim was for 30.22 dollars of sales tax charged on a phone advertised as free. The dissent pointed out that no lawyer takes a single case for that sum, so a ban on joining claims is in practice a ban on bringing them. The saving goes to the company and the loss is spread over every customer.",
  "D", wp="AT&T Mobility LLC v. Concepcion", ch="claim", sc=True)
I("ma", 1, "R", 2018, "Epic Systems Corp. v. Lewis", "Verona, Wisconsin", "United States", "Verona, Wisconsin",
  "Held that an employer can require workers to waive the right to bring wage claims together, and to take each claim alone to private arbitration.",
  "The court said Congress told judges in 1925 to enforce arbitration agreements as written, and the later labour law does not clearly say otherwise.",
  "A survey for the Economic Policy Institute found 56 per cent of private-sector workers outside unions bound by such terms, about 60 million people, and about one covered worker in 10,400 filing a claim in a year. In 2022 Congress itself took sexual assault and harassment claims back out of forced arbitration.",
  "C", wp="Epic Systems Corp. v. Lewis", big=1, ch="claim", sc=True)
I("ma", 0, "S", 1890, "Sherman Antitrust Act", "Cleveland, Ohio", "United States", "Standard Oil Company Building (Cleveland)",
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
I("ma", 1, "S", 2000, "Commodity Futures Modernization Act", "Wilton, Connecticut", "United States", "Wilton, Connecticut",
  "Barred federal and state regulators from overseeing most privately traded derivatives, the contracts whose value depends on the price of something else.",
  "The Treasury, the Federal Reserve and the Securities and Exchange Commission told Congress that large banks could police these contracts themselves, and that rules would drive the business abroad.",
  "Eight years later the insurer AIG could not pay out on contracts of this kind, written from this town, and received 182 billion dollars of public support. The Financial Crisis Inquiry Commission called the Act a key turning point in the march toward the crisis. Congress reversed it in 2010.",
  "A", wp="Commodity Futures Modernization Act of 2000",
  ppl=[("Phil Gramm", "Senator for Texas, chairman of the Banking Committee; had the derivatives provisions added to a spending bill in December 2000"), ("Bill Clinton", "President; signed the Act on 21 December 2000"),
       ("Lawrence Summers", "Treasury Secretary; recommended the exemption"), ("Alan Greenspan", "Chairman of the Federal Reserve; recommended the exemption")])
I("ma", 0, "R", 1978, "Marquette National Bank v. First of Omaha", "Minneapolis, Minnesota", "United States", "Minneapolis",
  "Held that a national bank may charge customers anywhere the interest rate allowed by its home state. Card issuers then moved to states with no limit.",
  "The court said the National Bank Act of 1864 lets a bank charge the rate of the state where it is located, and that Congress could change the rule if it wished.",
  wp="Marquette National Bank of Minneapolis v. First of Omaha Service Corp.")
I("ma", 1, "S", 2005, "Student loans that bankruptcy cannot clear", "Washington, DC", "United States", CAP,
  "Makes student debt almost impossible to cancel in bankruptcy. The rule began with federal loans in 1976 and was extended to loans from private lenders in 2005.",
  "Congress said new graduates would otherwise borrow, declare bankruptcy on leaving and walk away from the debt.",
  "When the rule was first passed, the government's own auditors had found that fewer than 1 per cent of federally insured student loans were being discharged in bankruptcy. The abuse the rule was written to stop was not happening.",
  "B", wp="Bankruptcy Abuse Prevention and Consumer Protection Act",
  ppl=[("Chuck Grassley", "Senator for Iowa; sponsor of the 2005 Act"), ("George W. Bush", "President; signed the 2005 Act on 20 April 2005")])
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
I("wk", 1, "S", 1938, "Fair Labor Standards Act, exclusion of farm and domestic workers", "Washington, DC", "United States", CAP,
  "Left farm workers and domestic servants out of the minimum wage and overtime rules. Farm workers still have no federal right to overtime, and children may work on farms from the age of 12.",
  "Sponsors said farms and private homes were local matters and too scattered for federal inspectors to supervise.",
  "Historians who have read the record of the debates, among them Ira Katznelson, show that the exclusions were the price of the votes of Southern members of Congress. Most Black workers in the South at the time were farm labourers or domestic servants.",
  "B", wp="Fair Labor Standards Act of 1938")
I("wk", 1, "D", 1877, "Employment at will", "Albany, New York", "United States", "Albany, New York",
  "An employer may dismiss a worker at any time, for a good reason, a bad reason or none. It is the default rule in 49 of the 50 states.",
  "Courts said the arrangement is mutual: the worker is equally free to leave at any time.",
  "The rule entered American law through an 1877 treatise by the Albany lawyer Horace Wood, and legal historians have found that the cases he cited did not support it. The mutuality is in form only: an employer replaces one worker among many, and the worker loses a whole income. Most other countries require a valid reason for dismissal.",
  "B", wp="At-will employment", big=1,
  ppl=[("Horace Gay Wood", "Albany lawyer; stated the rule in his 1877 treatise on master and servant")])
I("wk", 1, "R", 1905, "Lochner v. New York", "Utica, New York", "United States", "Utica, New York",
  "Struck down a New York law limiting bakery workers to 60 hours a week, as an interference with the freedom of employer and worker to contract.",
  "The court said bakers are able to look after themselves, and the state had no reasonable ground to limit the hours they chose to agree to.",
  "The Supreme Court abandoned the doctrine in 1937, saying the constitution does not speak of freedom of contract. For the 32 years between, courts struck down minimum wage and working hours laws across the country.",
  "A", wp="Lochner v. New York", sc=True)
I("wk", 1, "C", 1865, "Thirteenth Amendment, punishment clause", "Louisiana State Penitentiary, Angola", "United States", "Louisiana State Penitentiary",
  "Abolished slavery and involuntary servitude, except as a punishment for crime. People in prison can be made to work for little or no pay.",
  "The wording was taken from the Northwest Ordinance of 1787. Its authors said hard labour was an accepted part of a criminal sentence.",
  "Southern states used the clause within months, arresting freed people under new vagrancy laws and leasing them to plantations and mines. A 2022 study found prison workers in the United States paid an average of 13 to 52 cents an hour. Since 2018 voters in eight states have removed the exception from their own constitutions.",
  "C", wp="Thirteenth Amendment to the United States Constitution", big=1, ch="claim",
  ppl=[("Lyman Trumbull", "Senator for Illinois; chairman of the Judiciary Committee that reported the text")])
I("wk", 0, "T", 1930, "ILO Forced Labour Convention (No. 29)", "Geneva", "Switzerland", "International Labour Organization",
  "Commits states to end forced labour. It allows prison labour only under a public authority, and not hired out to private companies.",
  "The International Labour Organization said work extracted under threat of a penalty has no place in a modern economy.",
  wp="Forced Labour Convention")
I("wk", 0, "S", 1935, "National Labor Relations Act", "Washington, DC", "United States", CAP,
  "Gives most private-sector workers the right to form a union, bargain together and strike.",
  "Congress said the inequality of bargaining power between a worker and a corporation depresses wages and causes strikes.",
  wp="National Labor Relations Act of 1935")
I("wk", 0, "S", 1947, "Taft-Hartley Act", "Washington, DC", "United States", CAP,
  "Banned strikes in support of other workers, let states forbid contracts that require union dues, and let the president halt strikes for 80 days.",
  "Congress, overriding the president's veto, said the 1935 law had given unions too much power over employers and over their own members.",
  wp="Taft–Hartley Act")
I("wk", 1, "R", 2002, "Hoffman Plastic Compounds v. NLRB", "Paramount, California", "United States", "Paramount, California",
  "Held that a worker without immigration papers who is illegally fired for joining a union cannot be awarded the lost pay.",
  "The court said awarding back pay to someone who was never allowed to work would condone the breach of immigration law.",
  "The ruling leaves an employer who breaks labour law with nothing to pay if the worker lacks papers. That makes such workers cheaper to hire and to fire, which is the opposite of what the immigration law intends. The Inter-American Court of Human Rights held in 2003 that labour rights cannot depend on migration status.",
  "D", wp="Hoffman Plastic Compounds, Inc. v. NLRB", sc=True)
I("wk", 0, "R", 2018, "Janus v. AFSCME", "Springfield, Illinois", "United States", "Springfield, Illinois",
  "Held that government employees who do not join a union cannot be required to pay it a fee for the bargaining it does on their behalf.",
  "The court said forcing a person to pay for a union's speech on public matters violates the First Amendment.",
  wp="Janus v. AFSCME")
I("wk", 0, "R", 2011, "Wal-Mart Stores v. Dukes", "Pittsburg, California", "United States", "Pittsburg, California",
  "Refused to let about 1.5 million women who worked for Wal-Mart sue together over pay and promotion.",
  "The court said decisions made by thousands of local managers did not raise a single common question that one trial could answer.",
  wp="Wal-Mart Stores, Inc. v. Dukes")
I("wk", 1, "D", 1950, "The kafala sponsorship system", "Doha", "Qatar", "Doha",
  "Ties a migrant worker's right to stay in the country to one employer, whose permission was needed to change jobs or leave. Forms of it apply across the Gulf states, Jordan and Lebanon.",
  "Governments said making the employer the sponsor gives someone responsibility for each foreign worker and lets the state manage a large temporary workforce.",
  "Qatar removed the exit permit and the employer's veto over job changes between 2018 and 2020, after a complaint at the International Labour Organization, and Saudi Arabia eased its own rules in 2021. The Guardian counted more than 6,500 deaths of migrant workers from five South Asian countries in Qatar between 2010 and 2020.",
  "A", wp="Kafala system")
I("wk", 0, "S", 2020, "Proposition 22 (California)", "San Francisco", "United States", "San Francisco",
  "Classifies drivers for ride and delivery apps as independent contractors, outside the wage and hour law for employees. The app companies spent more than 200 million dollars to pass it.",
  "The companies said drivers want flexible hours and that treating them as employees would end the service in its present form.",
  wp="2020 California Proposition 22")
I("wk", 1, "S", 2019, "Export processing zone labour law (Bangladesh)", "Dhaka Export Processing Zone, Savar", "Bangladesh", "Savar Upazila",
  "Bars trade unions in the country's export zones, where garments and other goods are made for foreign buyers. Workers may form only a welfare association inside each factory.",
  "The government said investors need assurance of uninterrupted production.",
  "Bangladesh ratified the International Labour Organization's convention on freedom of association in 1972. The organisation's committee of experts has repeatedly asked the country to bring the zone law into line with it.",
  "A", wp="Bangladesh Export Processing Zone Authority")
I("wk", 1, "S", 1993, "Technical Intern Training Program (Japan)", "Tokyo", "Japan", "National Diet Building",
  "Brings workers from poorer Asian countries to Japanese farms, factories and building sites for up to five years as trainees who, in general, could not change employer.",
  "The government said the purpose was to pass on skills to developing countries.",
  "A government panel concluded in 2023 that the programme had become a way of securing cheap labour and recommended ending it. The Diet passed a law in June 2024 to replace it. By the government's own count, more than 9,000 trainees left their employers and went missing in each of 2022 and 2023.",
  "A", wp="Technical Intern Training Program")
I("wk", 1, "S", 2020, "Job Creation Law (Indonesia)", "Jakarta", "Indonesia", "MPR/DPR/DPD building",
  "One statute that amended more than 70 laws, cutting severance pay, widening the use of contract work and easing environmental permits.",
  "The government said the changes would attract investment and create jobs.",
  "Indonesia's Constitutional Court ruled in November 2021 that the law had been made in breach of the constitution's requirements for public participation, and gave the government two years to repair it. The government reissued it as an emergency regulation in December 2022.",
  "A", wp="Indonesia omnibus law protests")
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
I("ha", 1, "R", 2011, "PLIVA v. Mensing", "Owatonna, Minnesota", "United States", "Owatonna, Minnesota",
  "Held that the maker of a generic drug cannot be sued under state law for failing to warn of a risk.",
  "The court said federal rules require a generic drug's label to match the brand-name label, so the maker could not have changed it, and a company cannot be held liable for failing to do what federal law forbids.",
  "The majority wrote that it acknowledged the unfortunate hand that federal drug regulation had dealt the plaintiffs. A patient given the brand-name drug can sue and one given the identical generic cannot, and generics are nine in ten prescriptions. The drug regulator proposed a rule in 2013 to close the gap and withdrew it in 2018.",
  "D", wp="PLIVA, Inc. v. Mensing", big=1, ch="claim", sc=True)
I("ha", 1, "R", 2008, "Riegel v. Medtronic", "Medtronic, Fridley, Minnesota", "United States", "Fridley, Minnesota",
  "Held that a patient injured by a medical device cannot sue the maker under state law if the device passed the federal regulator's full approval.",
  "The court said the Medical Device Amendments of 1976 forbid states to set requirements different from the federal ones, and a jury verdict is such a requirement.",
  "Senator Edward Kennedy, who sponsored the 1976 law in the Senate, told the court in a written brief filed with Representative Henry Waxman that Congress never intended it to stop injured patients from suing.",
  "C", wp="Riegel v. Medtronic, Inc.", ch="claim", sc=True)
I("ha", 1, "S", 2005, "Protection of Lawful Commerce in Arms Act", "Newtown, Connecticut", "United States", "Sandy Hook Elementary School shooting",
  "Bars most lawsuits against gun makers and sellers over harm done with their products.",
  "Congress said a lawful industry should not be held responsible for the crimes of people who misuse what it sells, and that such lawsuits threatened to bankrupt it.",
  "No other consumer industry has such a shield. The families of nine people killed at this school in 2012 found a route through one of the Act's exceptions, and in 2022 the rifle's maker settled with them for 73 million dollars. The claim had merit and the Act would otherwise have stopped it at the door.",
  "D", wp="Protection of Lawful Commerce in Arms Act", ch="claim",
  ppl=[("Larry Craig", "Senator for Idaho; sponsor of the Act"), ("George W. Bush", "President; signed the Act on 26 October 2005")])
I("ha", 1, "S", 1957, "Price-Anderson Act", "Shippingport, Pennsylvania", "United States", "Shippingport Atomic Power Station",
  "Caps what the owner of a nuclear power plant must pay after an accident and has the public carry the rest.",
  "Congress said no private insurer would cover a reactor accident, and that the young industry needed the protection for its first ten years.",
  "The ten years have been renewed for nearly seventy. In 2024 Congress extended the Act to 2065. An industry that still cannot buy insurance for its largest risk after seven decades is being carried by the public.",
  "C", wp="Price–Anderson Nuclear Industries Indemnity Act",
  ppl=[("Clinton P. Anderson", "Senator for New Mexico; sponsor"), ("Melvin Price", "Representative for Illinois; sponsor")])
I("ha", 1, "S", 1990, "Oil Pollution Act, liability limit", "Macondo well, Gulf of Mexico", "United States", None,
  "Limits what the owner of an offshore oil well owes for damage beyond the cost of cleaning up, unless gross negligence is proved. The limit was 75 million dollars.",
  "Congress said a fixed limit lets operators buy insurance and plan.",
  "The blowout at this well in 2010 killed eleven workers and released oil for 87 days. BP has put its own total cost above 60 billion dollars, hundreds of times the limit. It waived the limit under public pressure. The statute did not require it to.",
  "B", wp="Oil Pollution Act of 1990", ll=[-88.3658, 28.7381], ch="pollute",
  ppl=[("George H. W. Bush", "President; signed the Act on 18 August 1990")])
I("ha", 1, "R", 2008, "Exxon Shipping Co. v. Baker", "Bligh Reef, Prince William Sound, Alaska", "United States", "Bligh Reef",
  "Cut the punitive damages for the Exxon Valdez oil spill from 2.5 billion dollars to 507.5 million, the same amount as the losses Exxon had been ordered to repay.",
  "The court said punitive awards are unpredictable, and that in cases at sea a ratio of one to one between punishment and loss is a fair upper limit.",
  "The jury had first set the punishment at 5 billion dollars in 1994. Exxon's profit in the year before the ruling was 40.6 billion dollars. Punishment set no higher than the damage leaves a company that weighs the cost of safety against the cost of a spill with nothing to fear beyond the bill it would owe anyway.",
  "D", wp="Exxon Shipping Co. v. Baker", big=1, ch="pollute", sc=True)
I("ha", 1, "S", 1851, "Limitation of Liability Act", "Francis Scott Key Bridge, Baltimore", "United States", "Francis Scott Key Bridge (Baltimore)",
  "Lets the owner of a ship limit what it owes for an accident to the value of the ship afterwards, plus the freight it was earning.",
  "Congress said American shipowners needed the same protection as their British rivals, at a time when a single wreck could ruin an owner.",
  "The Act dates from before modern marine insurance. The owners of the Titanic used it to limit their liability to about 92,000 dollars, the value of the lifeboats and the fares. After a container ship destroyed this bridge in 2024, killing six men, its owner and manager filed under the Act to limit their liability to 43.7 million dollars.",
  "C", wp="Limitation of Liability Act of 1851")
I("ha", 0, "R", 1992, "Lujan v. Defenders of Wildlife", "Washington, DC", "United States", SCB,
  "Held that a person can sue to enforce an environmental law only if they can show a concrete injury to themselves.",
  "The court said the constitution confines judges to real disputes between parties, and leaves the general enforcement of the law to the president.",
  wp="Lujan v. Defenders of Wildlife")
I("ha", 1, "D", 2025, "Lawsuits against critics (Energy Transfer v. Greenpeace)", "Mandan, North Dakota", "United States", "Mandan, North Dakota",
  "Defamation and conspiracy law used by a company against the people who campaigned against it. Such cases are known as SLAPPs, for strategic lawsuits against public participation.",
  "The law of defamation exists to protect a reputation from false statements. The pipeline company said the group had spread falsehoods and incited the protests at Standing Rock.",
  "A jury in this town awarded the pipeline company about 667 million dollars against Greenpeace in March 2025, which the judge later reduced to about 345 million. North Dakota is one of the states with no law allowing such cases to be dismissed early. More than 30 states and the European Union have passed such laws, on the ground that the cost of defending the case is itself the punishment.",
  "C", wp="Energy Transfer v. Greenpeace")
I("ha", 0, "S", 2024, "Anti-SLAPP Directive (European Union)", "Brussels", "Belgium", "Europa building",
  "Lets courts dismiss at an early stage a cross-border lawsuit brought to silence a journalist or campaigner, and order the claimant to pay the costs.",
  "The Union acted after the murder of the Maltese journalist Daphne Caruana Galizia, who was facing more than 40 lawsuits when she died.",
  wp="Strategic lawsuit against public participation")
I("ha", 1, "S", 1990, "Ag-gag laws", "Topeka, Kansas", "United States", "Kansas State Capitol",
  "State laws that make it a crime to film or take a job inside a farm or slaughterhouse in order to record what happens there. Kansas passed the first in 1990.",
  "Legislators said farms needed protection from trespass, from damage to their business and from risks to the health of their animals.",
  "Federal courts have struck down central parts of these laws in Kansas, Idaho, Utah and North Carolina as violations of free speech. The appeals court in the Kansas case found that the law singled out people who meant to criticise the industry.",
  "A", wp="Ag-gag")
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
