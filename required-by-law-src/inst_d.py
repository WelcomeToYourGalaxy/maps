# -*- coding: utf-8 -*-
# Families: the state's own powers; tax and public money; across borders.
from menu import I
WM = "Palace of Westminster"; CAP = "United States Capitol"; SCB = "United States Supreme Court Building"

# ============================================================ THE STATE'S OWN POWERS
I("st", 0, "D", 1300, "Sovereign immunity", "Westminster, London", "United Kingdom", "Westminster Hall",
  "A government cannot be sued in its own courts unless it has agreed to be. Most states have since agreed by statute for ordinary claims.",
  "It began with the English rule that the king's courts could not issue orders against the king. Modern courts say it protects public money and leaves spending decisions to elected bodies.",
  wp="Sovereign immunity", big=1)
I("st", 0, "S", 1947, "Crown Proceedings Act 1947 and Federal Tort Claims Act 1946", "Westminster, London", "United Kingdom", WM,
  "The statutes by which Britain and the United States agreed to be sued for most ordinary wrongs by their employees.",
  "Legislators said a citizen injured by a government lorry should have the same remedy as one injured by a private lorry.",
  wp="Crown Proceedings Act 1947")
I("st", 1, "R", 1953, "United States v. Reynolds (state secrets)", "Waycross, Georgia", "United States", "Waycross, Georgia",
  "Established that the government can keep evidence out of court by declaring it a state secret, without the judge seeing it.",
  "The court accepted the Air Force's statement that the report on a bomber crash near this town could not be shown without revealing secret electronic equipment.",
  "The report became public in 2000. It contained nothing about secret equipment. It described engine failure and maintenance orders that had not been carried out. The widows of the three civilian engineers killed had been refused it on the government's word.",
  "B", wp="United States v. Reynolds", ch="state", sc=True)
I("st", 0, "S", 1766, "Freedom of the Press Act (Sweden)", "Stockholm", "Sweden", "Parliament House, Stockholm",
  "The first law giving the public a right to read government documents. More than 120 countries now have freedom of information laws.",
  "The Swedish parliament said free inquiry and open records would expose abuses.",
  wp="Freedom of information laws by country")
I("st", 0, "T", 1961, "Vienna Convention on Diplomatic Relations", "Vienna", "Austria", "Vienna",
  "Makes diplomats immune from the courts of the country they are posted to.",
  "States said diplomats cannot do their work if the host government can arrest or sue them.",
  wp="Vienna Convention on Diplomatic Relations")
I("st", 1, "R", 2016, "Georges v. United Nations (immunity for the cholera epidemic in Haiti)", "Mirebalais, Haiti", "Haiti", "Mirebalais",
  "A United States appeals court held that the United Nations could not be sued over the cholera its peacekeepers brought to Haiti in 2010, which killed about 10,000 people.",
  "The 1946 convention on the organisation's privileges gives it immunity from every form of legal process, so that no member state's courts can control it.",
  "The same convention requires the United Nations to provide another way of settling such claims. It provided none, and rejected the victims' claims in 2013 as not receivable. The Secretary-General apologised to the Haitian people in 2016. The immunity was kept and the condition attached to it was not met.",
  "A", wp="2010s Haiti cholera outbreak",
  ppl=[("Ban Ki-moon", "Secretary-General of the United Nations; his office rejected the claims in 2013 and he apologised in December 2016")])
I("st", 1, "R", 1901, "The Insular Cases (Downes v. Bidwell)", "San Juan, Puerto Rico", "United States", "San Juan, Puerto Rico",
  "Held that the United States can own territories whose people do not have the full protection of the constitution. The case was about a tariff on oranges from Puerto Rico.",
  "The lead opinion said that territories inhabited by alien races, differing from Americans in religion, customs and laws, could not for a time be governed by Anglo-Saxon principles.",
  "The reason given is racial. The Justice Department has called the reasoning indefensible while still relying on the cases, and in 2022 Justice Gorsuch wrote that they rest on a rotten foundation and should be overruled. About 3.5 million people live in the five territories and cannot vote for the president or for a voting member of Congress.",
  "A", wp="Downes v. Bidwell", sc=True)
I("st", 0, "R", 2024, "Trump v. United States", "Washington, DC", "United States", SCB,
  "Held that a former president cannot be prosecuted for acts within the core powers of the office and is presumed immune for other official acts.",
  "The court said a president must be able to act boldly without fear of prosecution by the next government.",
  wp="Trump v. United States")
I("st", 0, "R", 2019, "Jam v. International Finance Corporation", "Mundra, Gujarat", "India", "Mundra",
  "Held that international organisations such as the World Bank's private lending arm do not have absolute immunity from lawsuits in the United States.",
  "The court said the 1945 statute gives them the same immunity as foreign governments, and that immunity now has an exception for commercial activity.",
  wp="Jam v. International Finance Corp.")
I("st", 0, "D", 1892, "The public trust doctrine (Illinois Central Railroad v. Illinois)", "Chicago lakefront, Illinois", "United States", "Grant Park (Chicago)",
  "Holds that a government owns shorelines and navigable waters in trust for the public and cannot give them away to a private company.",
  "The court said a state can no more give up its trust over such property than it can give up its police powers.",
  wp="Public trust doctrine")
I("st", 1, "S", 1981, "Water Code of 1981 (Chile)", "Petorca", "Chile", "Petorca",
  "Turned rights to use water into private property, granted free of charge and for ever, which can be bought and sold separately from the land.",
  "The military government's economists said a market would move water to its most valuable use.",
  "In this province the rights were bought up for avocado plantations grown for export, rivers ran dry, and villages came to rely on water delivered by lorry. In 2022 Congress reformed the code, declaring water for human consumption the first priority and making new rights temporary.",
  "A", wp="Water privatization in Chile",
  ppl=[("Augusto Pinochet", "Head of the military government that decreed the code")])

# ============================================================ TAX AND PUBLIC MONEY
I("tx", 0, "T", 1963, "OECD Model Tax Convention", "Paris", "France", "Château de la Muette",
  "The template for more than 3,000 treaties between pairs of countries that divide the right to tax income crossing a border.",
  "Governments said the same income should not be taxed twice.",
  wp="Tax treaty")
I("tx", 1, "D", 1933, "The arm's length principle", "League of Nations, Geneva", "Switzerland", "Palace of Nations",
  "Each company in a multinational group is taxed as if it were an independent business dealing with the others at market prices.",
  "The League of Nations adopted it in the 1930s as a fair way to divide one group's profit between the countries where it works.",
  "The OECD and the Group of Twenty reported in 2013 that the rules allow profit to be separated from the activity that produces it. In 2021 more than 130 countries agreed a minimum tax of 15 per cent to limit the damage. The EU Tax Observatory estimates that about a trillion dollars of profit was shifted to tax havens in 2022.",
  "A", wp="Transfer pricing", big=1, ch="tax",
  ppl=[("Mitchell B. Carroll", "American lawyer; wrote the 1933 League of Nations report that recommended the principle")])
I("tx", 1, "S", 1997, "Check-the-box regulations", "Treasury Department, Washington, DC", "United States", "Treasury Building (Washington, D.C.)",
  "Let a company choose, by ticking a box on a form, whether a foreign subsidiary exists for United States tax purposes.",
  "The Treasury said the old tests for classifying a business were complicated and the choice would simplify the paperwork.",
  "Companies used the choice to make payments between their own foreign subsidiaries invisible to the tax authority. The Treasury tried to withdraw it for foreign entities within a year, in 1998, and gave way after objections from companies and members of Congress. In 2009 it estimated that reform would raise more than 80 billion dollars over ten years.",
  "A", wp="Entity classification election", ch="tax",
  ppl=[("Robert Rubin", "Treasury Secretary when the regulations were issued")])
I("tx", 1, "S", 1934, "Banking Act 1934, article 47 (Swiss bank secrecy)", "Bern", "Switzerland", "Federal Palace of Switzerland",
  "Made it a crime for a bank employee to reveal a customer's affairs, including to foreign tax authorities.",
  "Swiss banks later said the law was passed to protect the savings of Jewish customers from the Nazi government in Germany.",
  "Historians, among them Sébastien Guex, have found no support for that account, which first appeared in a Swiss bank's bulletin in 1966. The law followed a raid in Paris in 1932, in which French police seized lists of French citizens holding undeclared accounts at a Basel bank. Switzerland began sending account information to other countries' tax authorities in 2018.",
  "B", wp="Banking in Switzerland")
I("tx", 1, "S", 1984, "International Business Companies Act (British Virgin Islands)", "Road Town, British Virgin Islands", "United Kingdom", "Road Town",
  "Created a company that pays no local tax, does no business locally and need not publish its owners or accounts.",
  "The territory said it needed a new source of income.",
  "The territory replaced the Act in 2004 after the OECD listed such regimes as harmful. More than half of the 214,000 offshore entities in the Panama Papers leak of 2016 were registered there.",
  "A", wp="International Business Companies Act")
I("tx", 1, "S", 1993, "The carried interest rule (Revenue Procedure 93-27)", "Internal Revenue Service, Washington, DC", "United States", "Internal Revenue Service Building",
  "Lets managers of private equity and hedge funds pay the lower capital gains rate on their share of the profit they make with other people's money.",
  "The tax agency said a share of future profit is hard to value when it is granted, so it is taxed when the profit arrives, in the form in which the fund earned it.",
  "The managers are paid for their work with money that is not theirs, which is what a salary is. Presidents Obama, Trump and Biden each called for the rule to end, and Congress has kept it each time.",
  "A", wp="Carried interest")
I("tx", 1, "S", 1799, "The non-domiciled tax status (United Kingdom)", "Westminster, London", "United Kingdom", WM,
  "Let a person living in Britain whose permanent home was held to be abroad pay no British tax on foreign income unless it was brought into the country.",
  "It dates from the first income tax of 1799, and spared those with property in the colonies from tax on income they left there.",
  "Parliament abolished it from 6 April 2025. For 226 years a resident's tax bill could depend on the country that his or her father had regarded as home.",
  "A", wp="Taxation in the United Kingdom",
  ppl=[("William Pitt the Younger", "Prime Minister; introduced the income tax of 1799")])
I("tx", 1, "T", 1982, "India-Mauritius tax treaty", "Port Louis", "Mauritius", "Port Louis",
  "Let a company based in Mauritius sell shares in Indian companies and pay capital gains tax in neither country.",
  "The two governments said the treaty would prevent the same income being taxed twice and encourage investment.",
  "About a third of all foreign investment recorded as entering India between 2000 and 2015 came through Mauritius, an island of 1.3 million people, much of it Indian money sent out and brought back. India renegotiated the treaty in 2016 to tax the gains.",
  "A", wp="Mauritius route")
I("tx", 0, "T", 2021, "Global minimum tax (OECD Pillar Two)", "Paris", "France", "Château de la Muette",
  "An agreement among more than 130 countries that large multinational groups should pay at least 15 per cent tax on their profit in every country.",
  "Governments said competition to cut tax rates had left all of them with less revenue.",
  wp="Global minimum corporate tax rate")
I("tx", 0, "T", 2014, "Common Reporting Standard", "Paris", "France", "Château de la Muette",
  "More than 100 countries send each other, every year, details of the bank accounts held by each other's residents.",
  "Governments said tax evasion through foreign accounts could be ended only if banks everywhere reported.",
  wp="Common Reporting Standard")
I("tx", 0, "T", 2024, "United Nations Framework Convention on International Tax Cooperation (terms agreed)", "United Nations, New York", "United States", "Headquarters of the United Nations",
  "The General Assembly voted to negotiate a global tax convention at the United Nations, where every country has a vote.",
  "The African Group, which proposed it, said tax rules had been written at the OECD by the rich countries.",
  wp="", url="https://financing.desa.un.org/unfcitc")

# ============================================================ ACROSS BORDERS
I("xb", 0, "T", 1947, "General Agreement on Tariffs and Trade and the World Trade Organization", "Geneva", "Switzerland", "Centre William Rappard",
  "The rules of world trade: members may not discriminate between each other's goods and must keep tariffs within agreed limits.",
  "Governments said the trade wars of the 1930s had deepened the Depression.",
  wp="General Agreement on Tariffs and Trade")
I("xb", 0, "T", 1944, "Articles of Agreement of the International Monetary Fund", "Bretton Woods, New Hampshire", "United States", "Mount Washington Hotel",
  "Set up the fund that lends to governments short of foreign currency, on conditions it sets.",
  "Governments said a lender of last resort would prevent the currency crises of the 1930s.",
  wp="Bretton Woods Conference")
I("xb", 0, "T", 1959, "Germany-Pakistan investment treaty", "Bonn", "Germany", "Bonn",
  "The first bilateral investment treaty. Each state promised to protect the other's investors and pay for anything it took from them.",
  "West Germany, which had lost its foreign assets after the war, said investors needed a guarantee before they would go abroad again.",
  wp="Bilateral investment treaty")
I("xb", 0, "T", 1958, "New York Convention on arbitral awards", "United Nations, New York", "United States", "Headquarters of the United Nations",
  "Requires the courts of more than 170 countries to enforce the awards of private arbitrators made in other countries.",
  "Governments said international trade needs a way of settling disputes that both sides trust.",
  wp="Convention on the Recognition and Enforcement of Foreign Arbitral Awards")
I("xb", 1, "T", 1965, "ICSID Convention", "World Bank, Washington, DC", "United States", "World Bank Group headquarters",
  "Set up a centre at the World Bank where a foreign investor can bring a claim against a state before three private arbitrators, with no appeal to any court.",
  "The World Bank said a neutral forum would take investment disputes out of politics and bring more investment to poorer countries.",
  "Studies, among them one published by the World Bank itself in 2003, have found little evidence that signing investment treaties brings a country more investment. Bolivia and Venezuela left the convention. South Africa, India and Indonesia ended most of their investment treaties, and the United States and Canada removed investor arbitration between themselves in 2020.",
  "B", wp="International Centre for Settlement of Investment Disputes", big=1, ch="isds",
  ppl=[("Aron Broches", "General Counsel of the World Bank; principal drafter of the convention")])
I("xb", 1, "R", 2019, "Tethyan Copper v. Pakistan", "Reko Diq, Balochistan", "Pakistan", "Reko Diq Mine",
  "A panel at the World Bank's arbitration centre ordered Pakistan to pay 5.84 billion dollars for refusing a mining licence for a copper and gold deposit.",
  "The arbitrators said a state that breaks its promise of fair treatment must pay the investor what the investment was worth, and valued the mine by the profit it would have made.",
  "The mine had not been built. The award was based on decades of forecast profit and came to about the size of the loan Pakistan agreed with the International Monetary Fund in the same month to avoid default.",
  "D", wp="Reko Diq Mine", ch="isds")
I("xb", 0, "R", 2016, "Philip Morris v. Uruguay", "Montevideo", "Uruguay", "Montevideo",
  "Arbitrators rejected the tobacco company's claim against Uruguay over large health warnings and a limit on brand variants, and ordered it to pay the state's costs.",
  "The panel said a state has the right to regulate in good faith to protect public health.",
  wp="Philip Morris v. Uruguay")
I("xb", 0, "R", 2018, "Chevron v. Ecuador (Permanent Court of Arbitration)", "Lago Agrio (Nueva Loja)", "Ecuador", "Nueva Loja",
  "Arbitrators held that the 9.5 billion dollar pollution judgment won against Chevron in Ecuador had been obtained by fraud and ordered Ecuador to prevent its enforcement.",
  "The panel found, as a United States court had in 2014, that the villagers' lawyers had bribed a judge and written the judgment for him.",
  wp="Lago Agrio oil field")
I("xb", 0, "R", 2018, "Slovak Republic v Achmea", "Luxembourg", "Luxembourg", "Court of Justice of the European Union",
  "Held that investment treaties between member states of the European Union are incompatible with Union law.",
  "The court said private arbitrators cannot be left to rule on Union law outside the Union's courts.",
  wp="", url="https://curia.europa.eu/juris/liste.jsf?num=C-284/16")
I("xb", 0, "T", 2011, "UN Guiding Principles on Business and Human Rights", "Geneva", "Switzerland", "Palace of Nations",
  "A non-binding standard: states must protect people from abuse by companies, companies must respect human rights, and victims must have a remedy.",
  "The Human Rights Council said the reach of companies had outrun the law.",
  wp="United Nations Guiding Principles on Business and Human Rights")
I("xb", 0, "T", 1998, "Rome Statute of the International Criminal Court", "Rome", "Italy", "Food and Agriculture Organization",
  "Set up a court to try individuals for genocide, crimes against humanity and war crimes. Companies cannot be tried there.",
  "Governments said the gravest crimes should not go unpunished when national courts fail.",
  wp="Rome Statute")
I("xb", 0, "T", 1982, "UN Convention on the Law of the Sea", "Montego Bay", "Jamaica", "Montego Bay",
  "Sets out who controls which waters and the seabed, and says there must be a genuine link between a ship and the state whose flag it flies.",
  "Governments wanted one settled law for the oceans.",
  wp="United Nations Convention on the Law of the Sea")
I("xb", 1, "D", 1948, "Flags of convenience (open ship registries)", "Monrovia", "Liberia", "Monrovia",
  "A shipowner can register a vessel in a country it has no other connection with, and the ship is then governed by that country's tax, labour and safety law.",
  "The registries say every state has the right to grant its flag on its own terms.",
  "The law of the sea requires a genuine link between ship and flag, and no body enforces it. Liberia's registry was set up in 1948 by American businessmen and is run from an office in Virginia. Panama, Liberia and the Marshall Islands together flag more than two fifths of the world's merchant tonnage.",
  "C", wp="Flag of convenience")
I("xb", 0, "T", 1989, "Basel Convention on hazardous waste", "Basel", "Switzerland", "Basel",
  "Requires the consent of the receiving country before hazardous waste is shipped to it.",
  "Governments acted after toxic waste from rich countries was found dumped in Africa in the 1980s.",
  wp="Basel Convention")
I("xb", 1, "T", 1885, "General Act of the Berlin Conference", "Berlin", "Germany", "Reich Chancellery",
  "Fourteen powers agreed the rules for claiming African territory and recognised the Congo basin as the possession of an association controlled by King Leopold II of Belgium.",
  "The Act said its purposes were free trade, the suppression of the slave trade and the improvement of the moral and material well-being of the native populations.",
  "No African ruler was present. Leopold ran the Congo as a private estate for rubber and ivory under a system of forced labour that killed millions, and Belgium took it from him in 1908 after an international outcry. The borders drawn in those years are still the borders of African states.",
  "B", wp="Berlin Conference",
  ppl=[("Otto von Bismarck", "Chancellor of Germany; convened and chaired the conference"), ("Leopold II of Belgium", "King of the Belgians; received the Congo as his personal possession")])
