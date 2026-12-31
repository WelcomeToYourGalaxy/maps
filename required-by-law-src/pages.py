# -*- coding: utf-8 -*-
TITLE = "Required by Law"
LEDE = "The whole field of law that governs money and power, set out as a menu, with the rules whose stated reasons do not hold marked in red. One story, told on the map."

ABOUT = """
<h2>About This Map</h2>

<p class="big">When a company or a government harms people or land for money, the usual assumption is that it broke a rule. This map shows how often the rule itself allowed the harm, protected whoever did it, or required the choice in the first place.</p>

<p>I built it for a reader with no legal training. Every legal term is explained where it first appears.</p>


<h3>The Whole Picture</h3>

<p>A single rule cannot be judged without seeing the field it sits in. So the map starts from a menu of the whole field: %(inst)s legal instruments from %(ctys)s countries, sorted into twelve families of law. An instrument is a doctrine, a statute, a court ruling, a treaty or a constitutional text. The twelve families are meant to cover every kind of law that decides how money is made and who carries the cost: companies, liability, property, contracts and markets, work, injury and the courts, the environment, crime, politics, the powers of the state, tax, and the law between countries.</p>

<p>%(red)s of the %(inst)s are marked in red. The other %(grey)s are on the menu so that the whole field is in view. They include the rules that push the other way, such as laws that give workers seats on company boards or make a parent company answer for its suppliers. They are not judged and the story does not discuss them.</p>

<p>The button marked The whole picture, at the top of the screen, opens the menu at any time. Each entry opens a card that says what the rule does and the reason its makers gave for it.</p>


<h3>How an Entry Comes to Be Red</h3>

<p>Every rule was made for a reason, and a rule that causes harm may be preventing a greater harm. So an entry is not marked red because of its consequences alone. It is marked red when the reason given for it fails one of four tests, and its card says which test and on what evidence.</p>

%(testlist)s

<p>An entry stays grey when its reason holds, or when the evidence is disputed among people who have studied it. Several well-known rulings that are often criticised are grey here for that second reason. Grey does not mean harmless, and red is a judgment that a reader can check against the reason and the evidence shown.</p>


<h3>One Story in %(parts)s Parts</h3>

<p>The story has %(chapters)s chapters and %(slides)s slides, and it discusses only rules in red. The first part sets out the field and the tests. The second is the rule at the centre: a company must be run for its shareholders, and the shareholders are shielded from what it owes. The third follows the cost to land and water, to workers and to buyers. The fourth shows how election spending, payments to officials and corporate crime were given legal cover. The fifth covers the powers governments kept for themselves, from taking homes to the title to Indigenous land. The sixth crosses borders: the private courts open to investors, the courts closed to people harmed abroad, and the movement of profit to tax havens. The last puts the chain together and names the people.</p>

<p>Each slide shades the whole world by a measure that bears on its subject, and marks the places in its text. Use the buttons at the bottom of the screen to move through the slides. The list on the left opens any chapter directly.</p>


<h3>The Menu, in Full</h3>

<p>The dots on the map are the menu, placed at %(sites)s points. A red dot holds at least one red entry. Each entry below gives what the rule does, the reason given for it and, where it is red, why that reason does not hold.</p>

%(menulist)s


<h3>The People</h3>

<p>The map names %(ppl)s people tied to the rules in red: the judges who wrote or joined a ruling, the legislators who sponsored a statute, the presidents who signed it, and the executives, lawyers and officials who asked for it. The button marked The people opens the list, and each red entry's card names the people tied to it. The list is not yet complete for every red entry.</p>

<p>Being named says that a person made, sought or signed one of these rules, in a public role and on the public record. It does not say that the person broke any law.</p>


<h3>The Bodies</h3>

<p>The ringed circles are %(orgs)s bodies: the courts that made the rulings, the legislatures and departments behind the statutes, the international bodies that keep the treaties, companies named in a slide, three business lobbies, and the researchers whose counts the story uses. Each is drawn at its own address. A company is named because a ruling was made in its case. That is not a statement that it broke the law. In most of these cases the point is that it did not.</p>


<h3>What This Map Does Not Say</h3>

<p>It does not say that every company uses every rule in red, or that every country has them. It does not hold every statute of every country: each family lists its principal instruments. %(us_n)s of the %(inst)s entries come from the United States, for the reasons given in Method, and the menu will grow in later rounds. Some rulings shown were partly reversed by later statutes or are contested in the courts now. Where I know of a later change, the entry says so.</p>
"""

METHOD = """
<h2>Method and Sources</h2>

<p class="big">Every figure in the story is taken from a named source, and the link is on the slide. Each entry of the menu links to a reference for the law or ruling. The marking in red is my own judgment, made by the tests set out below, and the reason and the evidence are shown so that it can be checked.</p>

<p>Built on %(built)s.</p>


<h2>How the Menu Was Assembled</h2>

<p>The twelve families were set first, so that between them they cover the law of companies, obligations, property, work, courts, the environment, crime, politics, the state, tax and international dealings. Within each family I listed the instruments that the rest of that family's law is built on or measured against, from any country, and the instruments most often named in writing about corporate and government abuse. Each family therefore holds both rules that are criticised and rules that restrain them.</p>

<p>The menu holds %(inst)s entries: %(n_R)s court rulings, %(n_S)s statutes and regulations, %(n_T)s treaties and other international texts, %(n_D)s doctrines and %(n_C)s constitutional texts. It is not every law in every country. %(us_n)s entries are from the United States. That is partly because the largest companies are organised under American law and American courts publish their reasons in full, and partly because it is the law I know best. %(nonus_red)s of the %(red)s red entries are from elsewhere.</p>


<h2>How Red Was Decided</h2>

<p>For each entry I wrote down the reason its makers gave: the court's stated ground, the legislature's stated purpose, or the explanation given by the government that proposed it. I took that reason seriously, including the harm the rule was meant to prevent. An entry was marked red only where the reason fails one of these tests on evidence I could state.</p>

%(testlist)s

<p>Where a rule's effects are argued over by serious people on both sides, and no test is clearly met, the entry is grey. That includes Buckley v. Valeo, McDonnell v. United States, Kiobel, Janus, Sackett, West Virginia v. EPA, Loper Bright, the Taft-Hartley Act, Proposition 22 and the arbitration panel's ruling for Chevron against Ecuador. A reader who would mark some of these red, or would unmark some of mine, has the reason and the evidence on each card to do it with.</p>


<h2>How Far Each Part Was Checked</h2>

<p><b>Checked on the build date against a source read by the build scripts or opened while building.</b> That each of the %(wiki_n)s Wikipedia articles used as a reference exists under the title linked. The coordinates of the places, taken from Wikidata. The vote of each justice in %(oyez_n)s United States Supreme Court rulings, from the Oyez record of each case. The vote of every country on the United Nations declaration of 2007 and the table of laws on board seats for workers, from the Wikipedia articles named in the table below. The figures for Bhopal claims paid by 2003; the jury award and the judge's reduction in Energy Transfer v. Greenpeace; the removal of BHP's immunity by Papua New Guinea in 2013; the count of missing trainees in Japan in 2022 and 2023; Cambodia's moratorium of May 2012; the history of the Swiss banking law; the detention bed quota and its dates; and the broadening of Delaware's holding company exemption in 1984. Also, from the first build: the dividend in Dodge v. Ford; eBay's stake and the outcome of eBay v. Newmark; the Bhopal settlement; the three Johnson & Johnson filings; the terms of the General Mining Law; the Exxon Valdez damages and Exxon's 2007 profit; the arbitration survey; and the 2024 election spending totals.</p>

<p><b>Given from my own knowledge of well-known rulings, statutes and reports, with a reference link but not re-read while building.</b> Most of the entries' accounts of what a rule does and the reason given for it, and most of the evidence quoted against a reason, including figures. The quoted words of courts are given as I know them and are not in quotation marks for that reason. These should be read against their references before being quoted elsewhere. %(old_n)s rulings have their judges typed by hand from the published opinions: those decided before 1955, where only the author and the dissenters named in the opinion are used, and Citizens United, read from the information box of its Wikipedia article.</p>

<p><b>Links.</b> Where an entry has a reference of its own that I could give with confidence, such as a page on legislation.gov.uk or the United States Reports, it is linked. Otherwise the link is to the Wikipedia article about the instrument, and where there is no such article, to an article on its subject. Links to official pages outside Wikipedia were written from memory and not opened by the build.</p>


<h2>The People</h2>

<p>For the %(sc_red)s red rulings of the United States Supreme Court, the list holds every justice recorded in the majority. For other entries it holds the people I could name with confidence from the record: the judge who wrote the opinion, the sponsor of the bill, the president who signed it, the head of the body that issued it, and in some cases the executive or lawyer who asked for it. It is incomplete. It leaves out the legislators who voted for each statute, most of the lawyers who argued the cases and the lobbyists. Those are for a later round. People are not drawn as separate points, because each acted at the place of the rule: the card of a red entry names them, and choosing a person in the list rings that person's rules on the map.</p>


<h2>World Data on the Slides</h2>

<p>%(nser)s measures shade the map, one on each slide that has one. Several were built for this site's other story maps and are reused here from those pages. A country is left clear where the source has no figure for it.</p>

<table class="srs"><tr><th>Measure</th><th>Source</th><th>Countries</th></tr>%(serlist)s</table>

<p>The legal system of each country is the CIA World Factbook's description, sorted into six groups by its opening words. The grouping is mine. The two World Bank scores on shareholder lawsuits and directors' liability are from its Doing Business series, which the bank stopped publishing in 2021 after finding irregularities in other parts of the data. They are the last figures, for 2019, and they measure the law on paper.</p>


<h2>Where Things Are Placed</h2>

<p>A ruling is placed where its dispute arose. A statute is placed where the event that led to it or its best-known use took place, when there is one, and otherwise at the legislature that passed it. A treaty is placed where it was signed or where the body that keeps it sits. A doctrine is placed where it was first set down. Entries that share a place are shown as one dot that lists them all, and nothing is spread out in a ring. %(manual_n)s places have coordinates typed by hand, because Wikidata had none for them. The bodies are placed at the building they work from.</p>


<h2>Limits</h2>

<p>The map is one person's reading of a very large field. The families are meant to be complete. The lists inside them are not. Law outside the English-speaking countries is thin here, and the law of China, Russia, the Arab states and most of Africa is nearly absent. The judgment of which reasons hold is open to argument, and the map is built so that the argument can be had entry by entry.</p>
"""
