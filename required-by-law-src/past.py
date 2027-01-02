# -*- coding: utf-8 -*-
"""Who is left off the map of people. A person is drawn only if he or she made, wrote, decided or pushed through a rule that is in force today,
or whose system a direct successor carries on. Left off: everyone tied to a rule that has ended, and everyone who only took part in the events
around a rule, or acted against it. They stay named in the accounts. "*" takes off every person of an entry."""
OFF = {
 # the rule itself has ended
 "Oil concession agreements (the D'Arcy Concession, Persia)": "*", "Concession agreements passed into law (Firestone, Liberia)": "*", "Railway land-grant contracts (the Soto-Keith contract, Costa Rica)": "*",
 "Inter caetera (the doctrine of discovery)": "*", "Terra nullius (Cooper v Stuart)": "*", "Lochner v. New York": "*", "Code Noir (France)": "*", "The Barbados Slave Code": "*", "Charter of the Royal African Company": "*",
 "The Asiento (the contract to supply slaves to Spanish America)": "*", "The mita of Potosí (ordinances of Viceroy Toledo)": "*", "The Haitian independence debt (Ordinance of Charles X)": "*",
 "Slavery Abolition Act 1833 and Slave Compensation Act 1837 (United Kingdom)": "*", "General Act of the Berlin Conference": "*", "The Congo Free State's decrees on vacant land": "*", "Treaty of Nanking": "*",
 "Decree of Muharrem (the Ottoman Public Debt Administration)": "*", "The Indian indenture system": "*", "The Combination Acts": "*", "Master and Servant Act 1823": "*", "The Permanent Settlement of Bengal": "*",
 "The Cultivation System (Java)": "*", "The Code de l'indigénat (France's law for its colonial subjects)": "*", "Nauru Island Agreement (the phosphate board)": "*", "Native Lands Act 1865 (New Zealand)": "*",
 "General Allotment Act (the Dawes Act)": "*", "Homestead Act": "*", "Natives Land Act 1913 (South Africa)": "*", "Crown Lands Ordinance 1915 (Kenya)": "*", "Land Law of 1850 (Brazil)": "*",
 "The Red Line Agreement (one cartel for the oil of the Middle East)": "*", "The Bracero Agreement (guest workers tied to one employer)": "*", "The Multi Fibre Arrangement (quotas on clothes)": "*",
 "Coalition Provisional Authority Order 17 (Iraq)": "*", "Law 2029 on drinking water (Bolivia)": "*", "Mining development agreements (Zambia)": "*", "The loans-for-shares decree (Russia)": "*", "The voucher privatisation decree (Russia)": "*",
 "Zones for Employment and Economic Development (Honduras)": "*", "Citizenship by investment (Malta)": "*", "Holding company law of 1929 (Luxembourg)": "*", "The Double Irish": "*", "The non-domiciled tax status (United Kingdom)": "*",
 "NAFTA, Chapter 11": "*", "The Irish bank guarantee": "*", "Troubled Asset Relief Program": "*", "The Greek loan agreement and its memorandum": "*", "Settlements that end all future claims (the Minamata contract, Japan)": "*",
 "Land Administration Law, the compensation cap (China)": "*", "Bribes paid abroad as a tax deduction (Germany)": "*", "Commodity Futures Modernization Act": "*", "Credit ratings written into law (SEC Rule 15c3-1)": "*",
 "Toxic Substances Control Act, the exemption of existing chemicals": "*", "Associated Gas Re-injection Act and the minister's permits (Nigeria)": "*", "Official Secrets Act 1911": "*", "Clean Development Mechanism (Kyoto Protocol, Article 12)": "*",
 "The World Bank's policy on moving people for its projects": "*", "Tethyan Copper v. Pakistan": "*", "Company registration without identity checks (United Kingdom)": "*",
 "Vacant and ownerless land (French West Africa, decree of 1904)": "*", "The Treuhand Act (the sale of East Germany's companies)": "*", "Mining before any other use of the land (Mexico, Mining Law of 1992)": "*",
 "Power contracts without tender or court (Bangladesh, the Quick Enhancement Act)": "*", "The Groningen gas agreement (Netherlands)": "*",
 # the rule stands, and the person took part in the events around it or acted against it
 "Forum non conveniens (In re Union Carbide)": ["Warren Anderson"], "The Texas divisional merger": "*", "General Mining Law": ["Bruce Babbitt"], "Law 14.701, the time-limit rule for Indigenous land (Brazil)": "*",
 "Technical Intern Training Program (Japan)": ["Fumio Kishida"], "The kafala sponsorship system": "*", "Ag-gag laws": ["Kathryn Vratil"], "Aboriginal Heritage Act 1972, section 18 (Western Australia)": "*",
 "Free entry mineral claims (British Columbia)": "*", "International Convention for the Regulation of Whaling, Article VIII": "*", "Export of pesticides banned at home (European Union Regulation 649/2012)": "*", "Rotterdam Convention, the consensus rule": "*",
 "Companies formed without naming their owners (United States)": ["Carolyn Maloney"], "Loan conditions of the International Monetary Fund and World Bank (structural adjustment)": ["Jonathan D. Ostry"],
 "European Union trade and fisheries agreements with Morocco covering Western Sahara": "*", "Patent boxes (from Ireland's Finance Act 1973)": ["Richie Ryan"], "The WTO subsidies agreement and the G20 promise (fossil fuels)": "*",
 "Generally recognised as safe (food additives, United States)": "*", "Confidentiality agreements over abuse": "*", "Kimberley Process (the definition of a conflict diamond)": "*", "Cost-plus contracts for war (United States)": "*", "Advance tax rulings (Luxembourg)": ["Antoine Deltour", "Raphaël Halet"],
}
