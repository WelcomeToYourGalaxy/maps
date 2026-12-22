"""Patterns behind the scenes and reference essays for the Discrimination Map (December 2026).
Writes discrimination_data/discrimination_patterns.json. Run: python3 discrimination_patterns.py <repo>
Each fact rests on the source given beside it; single-source claims and unproven points are listed apart."""
import json, sys, os

P = []

P.append({
 "id": "colonial_sodomy_laws", "kind": "researched",
 "title": "One clause, many countries: the colonial 'sodomy' laws",
 "hook": "How did a clause written for British India in 1860 end up in the criminal codes of countries from Uganda to Papua New Guinea?",
 "summary": "In 1860 the British government of India enacted the Indian Penal Code. Its Section 377 punished 'carnal intercourse against the order of nature' with up to life in prison. Versions of the clause, and of later colonial codes modelled on it, were carried across the British Empire, from Africa to Southeast Asia and the Pacific. Human Rights Watch's 2008 report This Alien Legacy found that laws in more than three dozen countries derive from this single colonial model, and that more than half the countries then criminalising same-sex conduct did so because of British rule. England and Wales themselves decriminalised it in 1967; many former colonies kept the laws after independence.\n\nCourts and parliaments have since taken different paths. India's Supreme Court struck down Section 377 for consenting adults in September 2018. Botswana's High Court struck down its law in 2019, upheld on appeal in 2021, and Singapore repealed Section 377A in 2022. Kenya's High Court upheld its sections in 2019, and in 2023 Uganda passed an Anti-Homosexuality Act that goes further than the colonial law, including the death penalty for 'aggravated homosexuality'. Defenders of the laws in several countries now present them as local values, though the wording came from London.\n\nThe pattern: a law written by a colonial power for its own purposes outlives the empire and is later defended as tradition.",
 "countries": [
  {"iso3": "GBR", "role": "where the model law came from", "note": "The Indian Penal Code (1860) was drafted and enacted under British rule; England and Wales decriminalised same-sex conduct in 1967."},
  {"iso3": "IND", "role": "law struck down or repealed", "note": "Section 377 struck down for consenting adults by the Supreme Court, September 2018."},
  {"iso3": "SGP", "role": "law struck down or repealed", "note": "Section 377A repealed by Parliament in 2022."},
  {"iso3": "BWA", "role": "law struck down or repealed", "note": "High Court struck down the law in 2019; Court of Appeal upheld the ruling in 2021."},
  {"iso3": "KEN", "role": "colonial law still in force", "note": "High Court upheld the colonial-era sections in May 2019."},
  {"iso3": "UGA", "role": "colonial law expanded", "note": "Anti-Homosexuality Act 2023 adds the death penalty for 'aggravated homosexuality'."},
  {"iso3": "MYS", "role": "colonial law still in force", "note": "Sections 377A and 377B of the Penal Code, inherited from British rule."},
  {"iso3": "PAK", "role": "colonial law still in force", "note": "Section 377 of the Pakistan Penal Code, carried over from the 1860 code."},
  {"iso3": "BGD", "role": "colonial law still in force", "note": "Section 377 of the Penal Code, carried over from the 1860 code."},
  {"iso3": "MMR", "role": "colonial law still in force", "note": "Section 377 of the Penal Code, from the British Indian code."},
  {"iso3": "NGA", "role": "colonial law expanded", "note": "Colonial criminal code provisions, and the Same Sex Marriage (Prohibition) Act of 2014."},
  {"iso3": "PNG", "role": "colonial law still in force", "note": "Named by Human Rights Watch as one of the countries whose law derives from the colonial model."}
 ],
 "links": [
  {"from": "London", "to": "British India", "a": [-0.1276, 51.5072], "b": [77.2090, 28.6139], "years": "1860", "label": "Indian Penal Code enacted with Section 377.", "source_url": "https://www.hrw.org/news/2008/12/17/sodomy-laws-show-survival-colonial-injustice"},
  {"from": "London", "to": "Uganda", "a": [-0.1276, 51.5072], "b": [32.5825, 0.3476], "years": "colonial period", "label": "Colonial criminal code with a 'sodomy' clause, later kept and expanded.", "source_url": "https://www.hrw.org/news/2008/12/17/sodomy-laws-show-survival-colonial-injustice"},
  {"from": "London", "to": "Nigeria", "a": [-0.1276, 51.5072], "b": [3.3792, 6.5244], "years": "colonial period", "label": "Colonial criminal code with a 'sodomy' clause.", "source_url": "https://www.hrw.org/news/2008/12/17/sodomy-laws-show-survival-colonial-injustice"},
  {"from": "London", "to": "Papua New Guinea", "a": [-0.1276, 51.5072], "b": [147.1803, -9.4438], "years": "colonial period", "label": "Colonial criminal code with a 'sodomy' clause.", "source_url": "https://www.hrw.org/news/2008/12/17/sodomy-laws-show-survival-colonial-injustice"}
 ],
 "places": [
  {"name": "New Delhi", "lat": 28.6139, "lon": 77.2090, "year": "2018", "note": "Supreme Court strikes down Section 377 for consenting adults (6 September 2018)."},
  {"name": "Gaborone", "lat": -24.6282, "lon": 25.9231, "year": "2019", "note": "Botswana's High Court strikes down the law; upheld on appeal in 2021."},
  {"name": "Kampala", "lat": 0.3476, "lon": 32.5825, "year": "2023", "note": "Anti-Homosexuality Act passed (May 2023)."}
 ],
 "timeline": [
  {"year": "1860", "event": "Indian Penal Code with Section 377 enacted under British rule.", "source_url": "https://www.hrw.org/reports/lgbt1208web.pdf"},
  {"year": "1967", "event": "England and Wales decriminalise same-sex conduct."},
  {"year": "2008", "event": "Human Rights Watch publishes This Alien Legacy.", "source_url": "https://www.hrw.org/news/2008/12/17/sodomy-laws-show-survival-colonial-injustice"},
  {"year": "2018", "event": "India's Supreme Court strikes down Section 377 for consenting adults."},
  {"year": "2019", "event": "Botswana's High Court strikes down its law; Kenya's High Court upholds its law."},
  {"year": "2022", "event": "Singapore repeals Section 377A."},
  {"year": "2023", "event": "Uganda's Anti-Homosexuality Act."}
 ],
 "confirmed_by": [
  {"title": "Human Rights Watch, This Alien Legacy: The Origins of 'Sodomy' Laws in British Colonialism, December 2008", "url": "https://www.hrw.org/reports/lgbt1208web.pdf"},
  {"title": "Human Rights Watch, 'Sodomy' laws show survival of colonial injustice, 17 December 2008", "url": "https://www.hrw.org/news/2008/12/17/sodomy-laws-show-survival-colonial-injustice"}
 ],
 "claims_per_author": [],
 "uncertain": ["Which present-day laws derive from the 1860 code and which from other colonial codes (such as the Queensland criminal code) is traced country by country in the HRW report; the map colours only countries named in this writeup."]
})

P.append({
 "id": "sterilisation_laws", "kind": "researched",
 "title": "The sterilisation laws that travelled",
 "hook": "Why did a German university give an honorary degree in 1936 to an American who wrote a model law for sterilising people?",
 "summary": "Indiana passed the first compulsory sterilisation law in 1907. Harry Laughlin, superintendent of the Eugenics Record Office at Cold Spring Harbor, New York, drafted a Model Eugenical Sterilization Law in 1922; Virginia passed one based on it in 1924, and in 1927 the US Supreme Court upheld it in Buck v. Bell. Dozens of states sterilised people judged 'unfit': people in institutions, people with disabilities, poor women and, in later decades, many Black, Latina and Native women.\n\nOn 14 July 1933, Nazi Germany enacted its Law for the Prevention of Hereditarily Diseased Offspring; hereditary health courts ordered the sterilisation of an estimated 400,000 people. In 1936 the University of Heidelberg gave Laughlin an honorary degree, and he wrote to thank its medical dean for the 'high honor'. The same ideas ran into the welfare states and beyond: Sweden sterilised about 63,000 people between 1935 and 1975, and Japan's Eugenic Protection Law (1948\u20131996) led to about 16,500 sterilisations without consent. On 3 July 2024 Japan's Supreme Court ruled that law unconstitutional and set aside the 20-year time limit on claims. Programmes continued long after: Peru's health ministry recorded about 272,000 women sterilised under a 1996\u20132000 programme aimed at poor and Indigenous women, and the Czech Republic passed a law in 2021 to compensate Roma and other women sterilised without consent between 1966 and 2012.\n\nThe pattern: a policy presented as science spreads between governments, falls hardest on the disabled, the poor and ethnic minorities, and is admitted decades later, usually only after survivors sue.",
 "countries": [
  {"iso3": "USA", "role": "where the laws started", "note": "Indiana 1907; Laughlin's model law 1922; Buck v. Bell 1927."},
  {"iso3": "DEU", "role": "sterilisation programme", "note": "1933 law; an estimated 400,000 sterilised by order of hereditary health courts."},
  {"iso3": "SWE", "role": "sterilisation programme", "note": "About 63,000 people sterilised, 1935\u20131975; compensation law 1999."},
  {"iso3": "JPN", "role": "sterilisation programme", "note": "About 16,500 sterilised without consent, 1948\u20131996; Supreme Court ruling 2024; compensation act in force January 2025."},
  {"iso3": "PER", "role": "sterilisation programme", "note": "About 272,000 women sterilised in 1996\u20132000, many poor and Indigenous; many say without consent."},
  {"iso3": "CZE", "role": "sterilisation programme", "note": "Roma and other women sterilised without consent 1966\u20132012; compensation law 2021."}
 ],
 "links": [
  {"from": "Cold Spring Harbor (Eugenics Record Office)", "to": "Heidelberg", "a": [-73.4568, 40.8715], "b": [8.6724, 49.3988], "years": "1922\u20131936", "label": "Laughlin's model law and German eugenicists' ties; Heidelberg's honorary degree to Laughlin in 1936.", "source_url": "https://perspectives.ushmm.org/item/dr-harry-h-laughlin-to-dr-carl-schneider"}
 ],
 "places": [
  {"name": "Indianapolis", "lat": 39.7684, "lon": -86.1581, "year": "1907", "note": "Indiana passes the first compulsory sterilisation law."},
  {"name": "Cold Spring Harbor", "lat": 40.8715, "lon": -73.4568, "year": "1922", "note": "Eugenics Record Office; Laughlin drafts the Model Eugenical Sterilization Law."},
  {"name": "Berlin", "lat": 52.5200, "lon": 13.4050, "year": "1933", "note": "Law for the Prevention of Hereditarily Diseased Offspring (14 July 1933).", "source_url": "https://newspapers.ushmm.org/events/german-law-authorizes-sterilization-for-prevention-of-hereditary-diseases"},
  {"name": "Tokyo", "lat": 35.6762, "lon": 139.6503, "year": "2024", "note": "Supreme Court rules the Eugenic Protection Law unconstitutional (3 July 2024).", "source_url": "https://www.nbcnews.com/news/world/japans-top-court-orders-government-compensate-disabled-people-forcibly-rcna160306"}
 ],
 "timeline": [
  {"year": "1907", "event": "Indiana's sterilisation law."},
  {"year": "1922", "event": "Laughlin's Model Eugenical Sterilization Law."},
  {"year": "1927", "event": "US Supreme Court upholds Virginia's law in Buck v. Bell."},
  {"year": "1933", "event": "Nazi Germany's sterilisation law (14 July).", "source_url": "https://newspapers.ushmm.org/events/german-law-authorizes-sterilization-for-prevention-of-hereditary-diseases"},
  {"year": "1936", "event": "Heidelberg gives Laughlin an honorary degree.", "source_url": "https://perspectives.ushmm.org/item/dr-harry-h-laughlin-to-dr-carl-schneider"},
  {"year": "1948", "event": "Japan's Eugenic Protection Law (in force until 1996)."},
  {"year": "1996", "event": "Peru's sterilisation programme begins (to 2000)."},
  {"year": "2021", "event": "Czech Republic passes a compensation law for women sterilised without consent."},
  {"year": "2024", "event": "Japan's Supreme Court rules the 1948 law unconstitutional (3 July).", "source_url": "https://www.jurist.org/news/2024/07/japanese-top-court-finds-forced-sterilisation-law-unconstitutional"}
 ],
 "confirmed_by": [
  {"title": "US Holocaust Memorial Museum, German law authorizes sterilization (14 July 1933)", "url": "https://newspapers.ushmm.org/events/german-law-authorizes-sterilization-for-prevention-of-hereditary-diseases"},
  {"title": "US Holocaust Memorial Museum, Letter from Dr. Harry H. Laughlin to Dr. Carl Schneider", "url": "https://perspectives.ushmm.org/item/dr-harry-h-laughlin-to-dr-carl-schneider"},
  {"title": "US Holocaust Memorial Museum, The Biological State: Nazi Racial Hygiene, 1933–1939", "url": "https://encyclopedia.ushmm.org/content/en/article/the-biological-state-nazi-racial-hygiene-1933-1939"},
  {"title": "NBC News, Japan's top court orders government to compensate disabled people who were forcibly sterilized, July 2024", "url": "https://www.nbcnews.com/news/world/japans-top-court-orders-government-compensate-disabled-people-forcibly-rcna160306"},
  {"title": "Jurist, Japan top court finds forced sterilisation law unconstitutional, July 2024", "url": "https://www.jurist.org/news/2024/07/japanese-top-court-finds-forced-sterilisation-law-unconstitutional"}
 ],
 "claims_per_author": [],
 "uncertain": ["How many of the people sterilised in Peru and Sweden gave real consent: official counts include both voluntary and coerced operations."]
})

P.append({
 "id": "borrowed_segregation", "kind": "researched",
 "title": "Borrowed segregation: Jim Crow, Nuremberg and apartheid",
 "hook": "Why did Nazi lawyers drafting the Nuremberg Laws study the race laws of the United States?",
 "summary": "In the early 1930s, the United States had laws in many states that banned marriage between white and Black people, enforced segregation, and restricted immigration and citizenship by race. The legal historian James Q. Whitman, in Hitler's American Model (Princeton University Press, 2017), documents that Nazi lawyers studied these laws closely when drafting the Nuremberg Laws of 15 September 1935, which stripped Jews of citizenship and banned marriage and sexual relations between Jews and 'Germans'. At a meeting of officials on 5 June 1934, recorded in a transcript, participants discussed American race law at length; some of the more radical lawyers held it up as an example, while others found parts of it too crude.\n\nSouth Africa built its own system. The Natives Land Act of 1913 limited land ownership by Black South Africans to a small share of the country. After 1948 the National Party government passed the apartheid laws, including the Population Registration Act of 1950, which classified every person by race. The US Supreme Court struck down state bans on interracial marriage in Loving v. Virginia in 1967; South Africa repealed the Population Registration Act in 1991.\n\nThe pattern: laws that sort people by race are drafted with an eye on other countries' laws, and the first step in each is an official definition of who belongs to which group.",
 "countries": [
  {"iso3": "USA", "role": "segregation and race laws", "note": "Jim Crow segregation, state bans on interracial marriage (until 1967), race-based immigration and citizenship rules."},
  {"iso3": "DEU", "role": "segregation and race laws", "note": "Nuremberg Laws, 15 September 1935."},
  {"iso3": "ZAF", "role": "segregation and race laws", "note": "Natives Land Act 1913; apartheid laws from 1948; Population Registration Act 1950\u20131991."}
 ],
 "links": [
  {"from": "United States (race laws)", "to": "Berlin (Nazi lawyers)", "a": [-77.0369, 38.9072], "b": [13.4050, 52.5200], "years": "1933\u20131935", "label": "Nazi lawyers study American race law while drafting the Nuremberg Laws (Whitman, 2017).", "source_url": "https://press.princeton.edu/books/hardcover/9780691172422/hitlers-american-model"}
 ],
 "places": [
  {"name": "Nuremberg", "lat": 49.4521, "lon": 11.0767, "year": "1935", "note": "The Nuremberg Laws announced at the Nazi party rally (15 September 1935)."},
  {"name": "Pretoria", "lat": -25.7479, "lon": 28.2293, "year": "1950", "note": "Population Registration Act classifies every South African by race (repealed 1991)."},
  {"name": "Washington, DC", "lat": 38.8899, "lon": -77.0047, "year": "1967", "note": "Supreme Court strikes down bans on interracial marriage in Loving v. Virginia."}
 ],
 "timeline": [
  {"year": "1913", "event": "South Africa's Natives Land Act."},
  {"year": "1934", "event": "Meeting of Nazi officials discussing American race law (5 June)."},
  {"year": "1935", "event": "Nuremberg Laws (15 September)."},
  {"year": "1950", "event": "South Africa's Population Registration Act."},
  {"year": "1967", "event": "Loving v. Virginia."},
  {"year": "1991", "event": "South Africa repeals the Population Registration Act."}
 ],
 "confirmed_by": [
  {"title": "James Q. Whitman, Hitler's American Model: The United States and the Making of Nazi Race Law (Princeton University Press, 2017)", "url": "https://press.princeton.edu/books/hardcover/9780691172422/hitlers-american-model"}
 ],
 "claims_per_author": [
  {"author": "James Q. Whitman", "work": "Hitler's American Model (2017)", "claim": "American race law was a direct and important influence on the Nuremberg Laws.", "status": "some historians argue the influence was smaller and that Nazi law had mainly German roots"}
 ],
 "uncertain": ["How much the American example changed the final text of the Nuremberg Laws, as against being cited in debate."]
})

P.append({
 "id": "taking_the_children", "kind": "researched",
 "title": "Taking the children: boarding schools and removals",
 "hook": "Why did the US government find in 2024 that at least 973 children died at schools it ran or paid for?",
 "summary": "From 1819 to 1969 the United States ran or funded a system of Indian boarding schools whose aim was to assimilate Native children by taking them from their families, languages and religions. The Interior Department's investigation, the first by the federal government, identified 417 schools across 37 states or then-territories, found at least 973 American Indian, Alaska Native and Native Hawaiian children died while attending them, and found at least 74 marked or unmarked burial sites at 65 schools. It said the true number of deaths is likely higher and recommended a formal apology, which President Biden made in October 2024.\n\nCanada's Indian Residential Schools ran from the 1880s to 1996; about 150,000 First Nations, M\u00e9tis and Inuit children attended, and the Truth and Reconciliation Commission in 2015 called the system cultural genocide. In Australia, the 1997 Bringing Them Home inquiry found that between one in three and one in ten Aboriginal and Torres Strait Islander children were taken from their families between 1910 and 1970. Similar removals were made in Europe: in Switzerland, the charity Pro Juventute took about 600 Yenish children from their families between 1926 and 1973 under its 'Children of the Country Road' programme, and in 1951 Denmark sent 22 Greenlandic children to Denmark in an experiment to raise them as Danes; Denmark apologised in 2020.\n\nThe pattern: a state that wants a people to stop existing as a people starts with its children, and the record comes out only when survivors and their descendants force an inquiry.",
 "countries": [
  {"iso3": "USA", "role": "children removed from their families", "note": "417 federal Indian boarding schools, 1819\u20131969; at least 973 deaths confirmed (2024)."},
  {"iso3": "CAN", "role": "children removed from their families", "note": "Indian Residential Schools; about 150,000 children; Truth and Reconciliation Commission 2015."},
  {"iso3": "AUS", "role": "children removed from their families", "note": "The Stolen Generations; Bringing Them Home inquiry 1997."},
  {"iso3": "CHE", "role": "children removed from their families", "note": "About 600 Yenish children removed by Pro Juventute, 1926\u20131973."},
  {"iso3": "GRL", "role": "children removed from their families", "note": "22 children sent to Denmark in 1951; Denmark apologised in 2020."},
  {"iso3": "DNK", "role": "the state that removed them", "note": "Ran the 1951 experiment with Greenlandic children."}
 ],
 "links": [
  {"from": "Nuuk", "to": "Copenhagen", "a": [-51.7216, 64.1814], "b": [12.5683, 55.6761], "years": "1951", "label": "22 Greenlandic children sent to Denmark to be raised as Danes."}
 ],
 "places": [
  {"name": "Carlisle Indian Industrial School", "lat": 40.2079, "lon": -77.1700, "year": "1879", "note": "The model for the US federal boarding schools, Pennsylvania (1879\u20131918)."},
  {"name": "Kamloops Indian Residential School", "lat": 50.6788, "lon": -120.3195, "year": "2021", "note": "Where the T\u02bckemlúps te Secw\u00e9pemc Nation reported possible unmarked graves in 2021, which led to the US investigation."},
  {"name": "Washington, DC", "lat": 38.8945, "lon": -77.0429, "year": "2024", "note": "Interior Department final report (30 July 2024).", "source_url": "https://www.doi.gov/pressreleases/secretary-haaland-announces-major-milestones-federal-indian-boarding-school"}
 ],
 "timeline": [
  {"year": "1819", "event": "US Civilization Fund Act begins federal funding of schools to assimilate Native children."},
  {"year": "1926", "event": "Pro Juventute begins removing Yenish children in Switzerland (to 1973)."},
  {"year": "1951", "event": "Denmark's experiment with 22 Greenlandic children."},
  {"year": "1997", "event": "Australia's Bringing Them Home report."},
  {"year": "2015", "event": "Canada's Truth and Reconciliation Commission final report."},
  {"year": "2020", "event": "Denmark apologises to the Greenlandic children."},
  {"year": "2024", "event": "US Interior Department final report (30 July); presidential apology (October).", "source_url": "https://www.doi.gov/pressreleases/secretary-haaland-announces-major-milestones-federal-indian-boarding-school"}
 ],
 "confirmed_by": [
  {"title": "US Department of the Interior, Secretary Haaland announces major milestones for Federal Indian Boarding School Initiative, 30 July 2024", "url": "https://www.doi.gov/pressreleases/secretary-haaland-announces-major-milestones-federal-indian-boarding-school"},
  {"title": "NPR, Nearly a thousand children died at Indian boarding schools funded by the U.S., 30 July 2024", "url": "https://npr.org/2024/07/30/nx-s1-5051912/interior-dept-report-indian-boarding-schools"},
  {"title": "Truth and Reconciliation Commission of Canada, final report, 2015"},
  {"title": "Human Rights and Equal Opportunity Commission (Australia), Bringing Them Home, 1997"}
 ],
 "claims_per_author": [],
 "uncertain": ["The full number of children who died in the US and Canadian systems: both governments say the confirmed counts are lower than the real ones."]
})

P.append({
 "id": "made_foreign", "kind": "researched",
 "title": "Made foreign in their own country",
 "hook": "How can a court ruling turn people born in a country, with birth certificates, into foreigners overnight?",
 "summary": "Myanmar's 1982 Citizenship Law listed the 'national races' entitled to full citizenship and left the Rohingya off the list, so most Rohingya could not prove citizenship. Without it they were barred from free movement, many jobs and higher education; in 2017 more than 700,000 were driven into Bangladesh.\n\nOn 23 September 2013 the Dominican Republic's Constitutional Court ruled, in the case of Juliana Deguis Pierre, born in the country in 1984 to Haitian parents, that children born to parents without legal status had never been entitled to citizenship, and applied that reading back to 1929. The Inter-American Commission on Human Rights said the ruling would strip citizenship from tens of thousands of people; UNHCR warned it could leave them stateless. In India's Assam state, the National Register of Citizens published on 31 August 2019 left out about 1.9 million of the 33 million people who applied; those left out must prove their citizenship before Foreigners' Tribunals.\n\nThe pattern: citizenship is redefined by law or ruling so that a minority already living in the country falls outside it, and the burden of proof moves to the people who lose it.",
 "countries": [
  {"iso3": "MMR", "role": "citizenship taken away", "note": "1982 Citizenship Law left the Rohingya out of the listed national races."},
  {"iso3": "DOM", "role": "citizenship taken away", "note": "Constitutional Court ruling TC/0168/13 (23 September 2013), applied back to 1929."},
  {"iso3": "IND", "role": "citizenship taken away", "note": "Assam's National Register of Citizens (2019) left out about 1.9 million people."},
  {"iso3": "BGD", "role": "where those driven out went", "note": "More than 700,000 Rohingya arrived from August 2017."},
  {"iso3": "HTI", "role": "ancestry of those affected", "note": "Most of those affected by the Dominican ruling are of Haitian descent."}
 ],
 "links": [],
 "places": [
  {"name": "Santo Domingo", "lat": 18.4861, "lon": -69.9312, "year": "2013", "note": "Constitutional Court ruling 168-13 (23 September 2013).", "source_url": "https://www.oas.org/en/iachr/media_center/PReleases/2013/073.asp"},
  {"name": "Guwahati", "lat": 26.1445, "lon": 91.7362, "year": "2019", "note": "Final NRC for Assam published (31 August 2019).", "source_url": "https://www.aljazeera.com/news/2019/8/31/india-excludes-nearly-2-million-people-from-assam-citizen-list"},
  {"name": "Cox's Bazar", "lat": 21.4272, "lon": 92.0058, "year": "2017", "note": "Rohingya camps in Bangladesh."}
 ],
 "timeline": [
  {"year": "1982", "event": "Myanmar's Citizenship Law."},
  {"year": "2013", "event": "Dominican Constitutional Court ruling 168-13 (23 September); UNHCR and the IACHR protest.", "source_url": "https://www.unhcr.org/au/node/16098"},
  {"year": "2017", "event": "Rohingya driven into Bangladesh."},
  {"year": "2019", "event": "Assam's final NRC leaves out about 1.9 million (31 August).", "source_url": "https://www.aljazeera.com/news/2019/8/31/india-excludes-nearly-2-million-people-from-assam-citizen-list"},
  {"year": "2020", "event": "Dominican decree allows about 750 people deprived of citizenship to naturalise.", "source_url": "https://www.unhcr.org/news/press/2020/9/5f6b31884/unhcr-welcomes-dominican-republic-move-citizenship.html"}
 ],
 "confirmed_by": [
  {"title": "Inter-American Commission on Human Rights, concern over ruling TC/0168, 8 October 2013", "url": "https://www.oas.org/en/iachr/media_center/PReleases/2013/073.asp"},
  {"title": "UNHCR, concern over Dominican court decision on persons of Haitian descent, 1 October 2013", "url": "https://www.unhcr.org/au/node/16098"},
  {"title": "Al Jazeera, India excludes nearly 2 million people from Assam citizen list, 31 August 2019", "url": "https://www.aljazeera.com/news/2019/8/31/india-excludes-nearly-2-million-people-from-assam-citizen-list"}
 ],
 "claims_per_author": [],
 "uncertain": ["How many people the Dominican ruling affected: estimates run from tens of thousands to over 200,000."]
})

P.append({
 "id": "caste_abroad", "kind": "researched",
 "title": "Caste follows the diaspora",
 "hook": "Why did Seattle in 2023 become the first US city to ban a form of discrimination its laws had never named?",
 "summary": "India's constitution abolished untouchability in 1950, and caste discrimination is unlawful there, though the map's caste layers show it persists. As people of South Asian origin settled abroad, complaints of caste discrimination followed them into workplaces, especially in technology. In 2020 California's civil rights agency sued Cisco Systems and two managers, alleging that a Dalit engineer was treated worse by higher-caste colleagues; the case was still pending in 2023.\n\nOn 21 February 2023 Seattle amended its human rights code to name caste, the first US city to do so; Fresno followed. California's legislature passed SB 403 to add caste to the state's civil rights laws, but on 7 October 2023 Governor Gavin Newsom vetoed it, saying caste discrimination was already illegal under existing categories such as ancestry. Hindu American groups opposed the bill, saying it singled out their community; Dalit groups and labour unions supported it. In the United Kingdom, the Equality Act 2010 gave ministers a power to add caste, which has not been used.\n\nThe pattern: a form of discrimination that the law of the new country never named is argued over as either already covered or not covered at all, and the people affected must prove which.",
 "countries": [
  {"iso3": "IND", "role": "where caste discrimination began", "note": "Untouchability abolished by the constitution (1950); caste discrimination persists."},
  {"iso3": "USA", "role": "diaspora: law named or debated", "note": "Seattle ordinance (2023); California SB 403 vetoed (2023); California v. Cisco."},
  {"iso3": "GBR", "role": "diaspora: law named or debated", "note": "Equality Act 2010 power to add caste, not used."}
 ],
 "links": [
  {"from": "India", "to": "Seattle", "a": [77.2090, 28.6139], "b": [-122.3321, 47.6062], "years": "2023", "label": "Seattle names caste in its anti-discrimination code (21 February 2023).", "source_url": "https://www.jdsupra.com/legalnews/an-emerging-protected-class-caste-4809733"},
  {"from": "India", "to": "San Jose (Cisco)", "a": [77.2090, 28.6139], "b": [-121.8863, 37.3382], "years": "2020", "label": "California sues Cisco over alleged caste discrimination against a Dalit engineer."}
 ],
 "places": [
  {"name": "Seattle", "lat": 47.6062, "lon": -122.3321, "year": "2023", "note": "First US city to ban caste discrimination by name.", "source_url": "https://www.jdsupra.com/legalnews/an-emerging-protected-class-caste-4809733"},
  {"name": "Sacramento", "lat": 38.5767, "lon": -121.4934, "year": "2023", "note": "Governor vetoes SB 403 (7 October 2023).", "source_url": "https://www.ebglaw.com/workforce-bulletin/tag/caste-discrimination"}
 ],
 "timeline": [
  {"year": "1950", "event": "India's constitution abolishes untouchability."},
  {"year": "2010", "event": "UK Equality Act gives ministers a power to add caste."},
  {"year": "2020", "event": "California's civil rights agency sues Cisco."},
  {"year": "2023", "event": "Seattle ordinance (21 February); SB 403 vetoed (7 October).", "source_url": "https://news.bloomberglaw.com/states-of-play/newsom-vetoes-californias-first-in-nation-ban-on-caste-bias"}
 ],
 "confirmed_by": [
  {"title": "Bloomberg Law, Newsom vetoes California's first-in-nation ban on caste bias, October 2023", "url": "https://news.bloomberglaw.com/states-of-play/newsom-vetoes-californias-first-in-nation-ban-on-caste-bias"},
  {"title": "JD Supra, An emerging protected class: caste discrimination in the United States", "url": "https://www.jdsupra.com/legalnews/an-emerging-protected-class-caste-4809733"},
  {"title": "Epstein Becker Green, Workforce Bulletin on SB 403", "url": "https://www.ebglaw.com/workforce-bulletin/tag/caste-discrimination"}
 ],
 "claims_per_author": [
  {"author": "Hindu American Foundation", "work": "statements on SB 403, 2023", "claim": "Naming caste singles out people of South Asian and Hindu origin; existing law already covers it.", "status": "one side of a disputed question"}
 ],
 "uncertain": ["Whether US federal law (Title VII) covers caste: case law is scarce, and courts have not settled it."]
})

P.append({
 "id": "discrimination_by_algorithm", "kind": "researched",
 "title": "Discrimination by algorithm",
 "hook": "Why did a whole Dutch government resign in 2021 over a fraud-detection system?",
 "summary": "From 2013 the Dutch Tax and Customs Administration used a risk-scoring system to look for fraud in childcare benefits. It treated having a nationality other than Dutch as a risk factor. Tens of thousands of parents were wrongly accused of fraud and ordered to repay benefits, many of them families with migrant backgrounds; some lost their homes. A parliamentary inquiry found 'unprecedented injustice', and on 15 January 2021 Prime Minister Mark Rutte's government resigned. In December 2021 the Dutch data protection authority fined the tax administration \u20ac2.75 million, finding that it had processed applicants' dual nationality in an 'unlawful, discriminatory and therefore improper' way; it still held dual-nationality data on 1.4 million people in 2018.\n\nIn the United States, ProPublica reported in 2016 that a widely used criminal risk score, COMPAS, wrongly flagged Black defendants as likely to reoffend at almost twice the rate of white defendants; the company disputed the analysis. In 2018 Reuters reported that Amazon had scrapped an experimental hiring tool after finding it marked down CVs that included the word 'women's'.\n\nThe pattern: a rule that would be plainly illegal if a person applied it is built into software, treated as neutral, and found only after the harm is done.",
 "countries": [
  {"iso3": "NLD", "role": "discrimination by algorithm", "note": "Childcare benefits scandal; government resigned 2021; \u20ac2.75 million fine."},
  {"iso3": "USA", "role": "discrimination by algorithm", "note": "COMPAS risk scores (ProPublica, 2016); Amazon's scrapped hiring tool (Reuters, 2018)."}
 ],
 "links": [],
 "places": [
  {"name": "The Hague", "lat": 52.0705, "lon": 4.3007, "year": "2021", "note": "Rutte government resigns (15 January); data protection authority fines the tax administration (December).", "source_url": "https://nltimes.nl/node/55903"},
  {"name": "Broward County, Florida", "lat": 26.1224, "lon": -80.1373, "year": "2016", "note": "ProPublica's analysis of COMPAS scores for 7,000 people arrested here."}
 ],
 "timeline": [
  {"year": "2013", "event": "Dutch tax administration's risk system in use."},
  {"year": "2016", "event": "ProPublica's Machine Bias report on COMPAS."},
  {"year": "2018", "event": "Reuters reports Amazon scrapped a hiring tool that marked down women."},
  {"year": "2021", "event": "Dutch government resigns (15 January); \u20ac2.75 million fine (December).", "source_url": "https://www.dutchnews.nl/news/2021/12/tax-office-fined-e2-7m-for-discriminating-against-dual-national-families/"}
 ],
 "confirmed_by": [
  {"title": "NL Times, Tax office fined €2.75 million for privacy violations in benefits scandal, December 2021", "url": "https://nltimes.nl/node/55903"},
  {"title": "DutchNews, Tax office fined \u20ac2.7m for discriminating against dual national families, December 2021", "url": "https://www.dutchnews.nl/news/2021/12/tax-office-fined-e2-7m-for-discriminating-against-dual-national-families/"},
  {"title": "ProPublica, Machine Bias, May 2016", "url": "https://www.propublica.org/article/machine-bias-risk-assessments-in-criminal-sentencing"}
 ],
 "claims_per_author": [
  {"author": "Northpointe (now Equivant), maker of COMPAS", "work": "reply to ProPublica, 2016", "claim": "The scores are equally accurate for Black and white defendants; ProPublica's measure of bias is the wrong one.", "status": "disputed; researchers showed both measures cannot be met at once when reoffending rates differ"}
 ],
 "uncertain": ["How widely other governments use similar risk scores: few publish their criteria."]
})

P.append({
 "id": "roma_school_segregation", "kind": "researched",
 "title": "Separate classrooms for Roma children",
 "hook": "Why were Roma children in one Czech city 27 times more likely than other children to be sent to schools for the mentally disabled?",
 "summary": "In 1999, 18 Roma children from Ostrava in the Czech Republic took the state to court over their placement in 'special schools' for children with mental disabilities. When the case was brought, Roma children in the Czech Republic were 27 times more likely than non-Roma children to be placed in such schools; more than half of Roma children attended them. On 13 November 2007, the Grand Chamber of the European Court of Human Rights ruled 13 to 4 in D.H. and Others v. the Czech Republic that this was unlawful discrimination. By then the children were in their twenties.\n\nThe same court later found against Greece, Croatia and Hungary in similar cases. The European Commission opened infringement proceedings against the Czech Republic in 2014 and Slovakia in 2015, and on 19 April 2023 referred Slovakia to the Court of Justice of the EU for failing to end the segregation of Roma children in schools.\n\nThe pattern: segregation by ethnicity is carried out through tests, catchment areas and 'special needs' labels rather than an openly racial rule, and court rulings against it take decades to change what happens in classrooms.",
 "countries": [
  {"iso3": "CZE", "role": "segregation found unlawful", "note": "D.H. and Others v. Czech Republic (2007); EU infringement proceedings from 2014."},
  {"iso3": "SVK", "role": "segregation found unlawful", "note": "Referred to the EU Court of Justice in April 2023."},
  {"iso3": "HUN", "role": "segregation found unlawful", "note": "European Court of Human Rights ruling, Horv\u00e1th and Kiss v. Hungary (2013)."},
  {"iso3": "GRC", "role": "segregation found unlawful", "note": "European Court of Human Rights ruling, Sampanis v. Greece (2008)."},
  {"iso3": "HRV", "role": "segregation found unlawful", "note": "European Court of Human Rights ruling, Or\u0161u\u0161 v. Croatia (2010)."}
 ],
 "links": [],
 "places": [
  {"name": "Ostrava", "lat": 49.8209, "lon": 18.2625, "year": "1999", "note": "Home of the 18 Roma children who brought the D.H. case.", "source_url": "https://www.errc.org/cikk.php?cikk=2945"},
  {"name": "Strasbourg (European Court of Human Rights)", "lat": 48.5966, "lon": 7.7745, "year": "2007", "note": "Grand Chamber judgment in D.H. (13 November 2007).", "source_url": "https://www.bailii.org/eu/cases/ECHR/2007/922.html"},
  {"name": "Brussels", "lat": 50.8467, "lon": 4.3525, "year": "2023", "note": "European Commission refers Slovakia to the EU Court of Justice (19 April 2023).", "source_url": "https://ec.europa.eu/commission/presscorner/api/files/document/print/en/ip_23_2249/IP_23_2249_EN.pdf"}
 ],
 "timeline": [
  {"year": "1999", "event": "Ostrava case begins in Czech courts."},
  {"year": "2007", "event": "European Court of Human Rights Grand Chamber judgment (13 November).", "source_url": "https://www.bailii.org/eu/cases/ECHR/2007/922.html"},
  {"year": "2014", "event": "European Commission opens infringement proceedings against the Czech Republic."},
  {"year": "2023", "event": "Slovakia referred to the EU Court of Justice (19 April).", "source_url": "https://ec.europa.eu/commission/presscorner/api/files/document/print/en/ip_23_2249/IP_23_2249_EN.pdf"}
 ],
 "confirmed_by": [
  {"title": "European Court of Human Rights, D.H. and Others v. the Czech Republic, Grand Chamber, 13 November 2007 (BAILII)", "url": "https://www.bailii.org/eu/cases/ECHR/2007/922.html"},
  {"title": "Open Society Justice Initiative, D.H. and Others v. Czech Republic", "url": "https://www.justiceinitiative.org/litigation/dh-and-others-v-czech-republic"},
  {"title": "European Commission, refers Slovakia to the Court of Justice over discrimination against Roma children at school, 19 April 2023", "url": "https://ec.europa.eu/commission/presscorner/api/files/document/print/en/ip_23_2249/IP_23_2249_EN.pdf"}
 ],
 "claims_per_author": [],
 "uncertain": ["How far segregation has fallen since 2007: governments and Roma rights groups give different figures."]
})

P.append({
 "id": "gender_persecution_afghanistan", "kind": "researched",
 "title": "Gender persecution: the first arrest warrants",
 "hook": "Why did an international court in 2025 issue its first-ever arrest warrants for persecution on grounds of gender?",
 "summary": "After the Taliban took power in Afghanistan in August 2021, they barred girls from secondary school (March 2022) and women from universities and from working for aid groups (December 2022), and in August 2024 issued a 'vice and virtue' law restricting women's dress, travel and even the sound of their voices in public. On 8 July 2025 the International Criminal Court issued arrest warrants for the Taliban's Supreme Leader, Haibatullah Akhundzada, and its Chief Justice, Abdul Hakim Haqqani, finding reasonable grounds to believe they committed the crime against humanity of persecution on gender grounds against girls and women, people who do not conform to the Taliban's gender policy, and people seen as allies of women and girls. It was the first time ICC judges issued warrants on this charge. The judges said gender persecution includes not only direct violence but also systemic, institutional harm, such as imposing discriminatory social norms. In October 2026 the court unsealed four warrants, adding the education minister and the higher education minister. The Taliban called the warrants 'nonsense'.\n\nThe pattern: discrimination written into the law of a state is, for the first time, charged as an international crime in itself.",
 "countries": [
  {"iso3": "AFG", "role": "discrimination written into law", "note": "Bans on girls' secondary schooling (2022), women at university and in aid work (2022), 'vice and virtue' law (2024)."},
  {"iso3": "NLD", "role": "court that judged it", "note": "The Hague: ICC arrest warrants (July\u2013September 2025, unsealed October 2026)."}
 ],
 "links": [],
 "places": [
  {"name": "Kabul", "lat": 34.5553, "lon": 69.2075, "year": "2022", "note": "Girls barred from secondary school (March) and women from universities (December)."},
  {"name": "The Hague", "lat": 52.1067, "lon": 4.3255, "year": "2025", "note": "ICC arrest warrants for Akhundzada and Haqqani (8 July 2025).", "source_url": "https://www.icc-cpi.int/news/situation-afghanistan-icc-pre-trial-chamber-ii-issues-arrest-warrants-haibatullah-akhundzada"}
 ],
 "timeline": [
  {"year": "2021", "event": "Taliban take power (15 August)."},
  {"year": "2022", "event": "Girls barred from secondary school (March); women barred from universities and aid work (December)."},
  {"year": "2024", "event": "'Vice and virtue' law (August)."},
  {"year": "2025", "event": "ICC prosecutor requests warrants (23 January); warrants issued (8 July).", "source_url": "https://www.icc-cpi.int/news/statement-icc-office-prosecutor-issuance-arrest-warrants-situation-afghanistan"},
  {"year": "2026", "event": "ICC unseals four warrants, including two ministers (October).", "source_url": "https://news.un.org/en/story/2026/10/1168521"}
 ],
 "confirmed_by": [
  {"title": "International Criminal Court, Pre-Trial Chamber II issues arrest warrants for Haibatullah Akhundzada and Abdul Hakim Haqqani, 8 July 2025", "url": "https://www.icc-cpi.int/news/situation-afghanistan-icc-pre-trial-chamber-ii-issues-arrest-warrants-haibatullah-akhundzada"},
  {"title": "UN News, ICC unseals four arrest warrants over Taliban persecution of women and girls, October 2026", "url": "https://news.un.org/en/story/2026/10/1168521"},
  {"title": "Dawn, Taliban reject the ICC warrants as 'nonsense', 9 July 2025", "url": "https://www.dawn.com/news/1922932"}
 ],
 "claims_per_author": [],
 "uncertain": ["Whether the warrants will be enforced: the ICC has no police, and the accused are unlikely to travel to member states."]
})

P.append({
 "id": "chained", "kind": "researched",
 "title": "Living in chains: shackling people with mental health conditions",
 "hook": "Why are hundreds of thousands of people chained to trees, beds and walls in about 60 countries?",
 "summary": "In October 2020 Human Rights Watch reported that men, women and children with real or perceived mental health conditions, some as young as ten, are chained or locked in confined spaces for weeks, months and even years in about 60 countries across Asia, Africa, Europe, the Middle East and the Americas. Based on a study of 110 countries, it found the practice across ages, religions, income groups and both towns and villages. Families often do it in their own homes, and people are also chained in state and private institutions and in religious and traditional healing centres. It described two women chained in a room at a church in Kisumu, Kenya, where over 60 people were held, and children in Guatemala tied to furniture or locked in cages.\n\nThe report traced the practice to a lack of mental health services (more than two-thirds of countries do not cover mental health care in national health insurance) and to beliefs that mental health conditions come from evil spirits or sin. It found no data and no coordinated international effort to end it.\n\nThe pattern: people with disabilities are confined and hidden, by their own families as well as by institutions, where there is no care and no record.",
 "countries": [
  {"iso3": "KEN", "role": "shackling documented", "note": "People chained in faith healing centres, including over 60 at a church in Kisumu (HRW, 2020)."},
  {"iso3": "GTM", "role": "shackling documented", "note": "Children with disabilities tied to furniture or locked in cages (HRW, 2020)."},
  {"iso3": "IDN", "role": "shackling documented", "note": "Practice known as pasung; documented by HRW."},
  {"iso3": "GHA", "role": "shackling documented", "note": "People chained in prayer camps; documented by HRW."},
  {"iso3": "NGA", "role": "shackling documented", "note": "People chained in religious and traditional healing centres; documented by HRW."},
  {"iso3": "MEX", "role": "shackling documented", "note": "Cited in HRW's 2020 report."},
  {"iso3": "OMN", "role": "shackling documented", "note": "Family members chained at home; cited in HRW's 2020 report."}
 ],
 "links": [],
 "places": [
  {"name": "Kisumu", "lat": -0.0917, "lon": 34.7680, "year": "2020", "note": "Over 60 people with mental health conditions held at a church; two women found chained (HRW).", "source_url": "https://www.ecoi.net/en/document/2039275.html"}
 ],
 "timeline": [
  {"year": "2020", "event": "Human Rights Watch report Living in Chains and the #BreakTheChains campaign (6 October).", "source_url": "https://www.hrw.org/report/2020/10/06/living-chains/shackling-people-psychosocial-disabilities-worldwide"}
 ],
 "confirmed_by": [
  {"title": "Human Rights Watch, Living in Chains: Shackling of People with Psychosocial Disabilities Worldwide, October 2020", "url": "https://www.hrw.org/report/2020/10/06/living-chains/shackling-people-psychosocial-disabilities-worldwide"},
  {"title": "Human Rights Watch, People with mental health conditions living in chains, 6 October 2020", "url": "https://www.hrw.org/news/2020/10/06/people-mental-health-conditions-living-chains"}
 ],
 "claims_per_author": [],
 "uncertain": ["How many people are shackled: HRW says hundreds of thousands, but no country collects data."]
})

E = []

E.append({"id": "equal_on_paper", "title": "Equal on paper",
 "kick": "Most countries have laws against discrimination. Why does the map still fill up?",
 "html": "<p><b>The criticism.</b> Nearly every country on this map has signed treaties against racial and sex discrimination, and most have laws that forbid it. The gap between those laws and what people meet in practice is what the World Justice Project's question 4.1 tries to measure: it asks people and experts whether everyone is treated equally by officials, courts and employers. In the 2026 edition the best score, Denmark's, is 0.85 on a scale where 1 would mean no discrimination at all, and of the 102 countries scored in both 2015 and 2026, 71 score lower now than then.</p>"
 "<p>The record behind the map shows why. In the Czech Republic, Europe's human rights court ruled in 2007 that sending Roma children to schools for the disabled was discrimination; the children who brought the case had by then left school, and in 2023 the EU took Slovakia to court for the same practice. In India, untouchability was abolished in 1950, yet the caste layers here show attacks and complaints in every state. In the United States, the EEOC layer holds about five thousand cases the federal agency brought or settled, a small share of the charges people file each year, and settlements commonly state that the employer admits no wrongdoing.</p>"
 "<p>Critics say three things keep the gap open: enforcement depends on victims who can afford to complain, fines are small next to what discrimination saves or earns, and the officials who should enforce the law are sometimes the ones discriminating.</p>"
 "<p><b>The usual reply.</b> Laws change behaviour slowly but they do change it: the categories people may not lawfully use become narrower, cases set precedents, and once a practice is illegal, data on it begins to be collected. Supporters point out that the D.H. ruling led to Czech school reforms and that EU infringement cases forced governments to report numbers they had never published. The gap, they argue, is a reason to enforce the laws better, not evidence that they fail.</p>",
 "src": [{"t": "European Court of Human Rights, D.H. and Others v. the Czech Republic, 13 November 2007", "u": "https://www.bailii.org/eu/cases/ECHR/2007/922.html"},
         {"t": "European Commission, Slovakia referred to the EU Court of Justice, 19 April 2023", "u": "https://ec.europa.eu/commission/presscorner/api/files/document/print/en/ip_23_2249/IP_23_2249_EN.pdf"},
         {"t": "World Justice Project, Rule of Law Index (factor 4, fundamental rights)", "u": "https://worldjusticeproject.org/rule-of-law-index/"}]})

E.append({"id": "what_is_not_counted", "title": "What is not counted",
 "kick": "Many layers on this map are thin in places. Is that because discrimination is rare there, or because nobody counts it?",
 "html": "<p><b>The criticism.</b> Discrimination that is not recorded cannot be mapped, prosecuted or measured over time, and many governments do not record it. Amnesty International noted in 2013, after six Roma were murdered in Hungary, that the country collected no statistics on hate crimes against Roma. Human Rights Watch found in 2019 that India's official crime statistics did not track killings by 'cow protection' vigilantes, so its count of 44 dead came from news reports. In 2023, a hundred years after the killing of Koreans following the Kanto earthquake, Japan's government said it had no records establishing what happened. Hate-crime reporting by US police agencies to the FBI is voluntary, and many agencies report none.</p>"
 "<p>Some countries go further and forbid the data. France's Constitutional Council ruled in 2007 that statistics on ethnic or racial origin could not be collected in official surveys, so French researchers measure discrimination indirectly, for example by sending identical job applications under different names.</p>"
 "<p><b>The usual reply.</b> Data on ethnicity, religion and nationality can be used to discriminate, not only to measure discrimination. The Dutch childcare benefits scandal on this map is the clearest case: the tax administration held dual-nationality data on 1.4 million people and used it to flag families as fraud risks, and the data protection authority fined it for doing so. Germany's history of population registers is the reason many Europeans distrust ethnic records. Defenders of the French approach say a state that does not sort its citizens by origin cannot use that sorting against them. Critics answer that the choice is not between counting and not counting, but between counting with safeguards and leaving discrimination invisible.</p>",
 "src": [{"t": "Amnesty International, Hungary: murder convictions are 'wake-up call', August 2013", "u": "https://www.amnesty.org/en/latest/news/2013/08/hungary-roma-trial-verdict/"},
         {"t": "Bloomberg (via BNN), Cow vigilantes in India killed at least 44 people, report finds, February 2019", "u": "https://www.bnnbloomberg.ca/cow-vigilantes-in-india-killed-at-least-44-people-report-finds-1.1216830"},
         {"t": "NL Times, Tax office fined €2.75 million for privacy violations in benefits scandal, December 2021", "u": "https://nltimes.nl/node/55903"},
         {"t": "Conseil constitutionnel, decision 2007-557 DC (15 November 2007)"}]})

E.append({"id": "born_into_it", "title": "Born into it",
 "kick": "Caste, citizenship and ancestry are fixed at birth. Why do so many systems still sort people by them?",
 "html": "<p><b>The criticism.</b> The hardest discrimination to escape is the kind fixed before a person can do anything: the family, caste or people they are born into, and the country whose papers they can or cannot get. Several layers and patterns on this map show it. In the Dominican Republic, a 2013 court ruling applied a new reading of citizenship back to 1929, so that people born and registered in the country, most of Haitian descent, lost their nationality. In Assam, about 1.9 million people were left off India's citizenship register in 2019 and must prove in tribunals that they belong. In Myanmar, the 1982 citizenship law left the Rohingya out of the list of national races, which made them stateless before they were driven out. Caste, abolished in India's law since 1950, still shapes marriage, work and violence there, and followed emigrants to Silicon Valley, where California sued Cisco in 2020.</p>"
 "<p>The map's mobility layer measures how much a child's schooling depends on their parents' (0 means not at all, 1 means entirely); in many countries the figure is high, which means birth decides far more than talent or effort.</p>"
 "<p><b>The usual reply.</b> Every state has to decide who its citizens are, and rules based on birth and descent are used by many countries without any intent to exclude. Governments defend registers such as Assam's as a way to identify people who entered illegally, and the Dominican government said its courts were applying the constitution's own wording. On caste, opponents of new laws argue that ancestry and religion are already protected, and that naming caste singles out one community. Supporters of change answer that a rule which leaves people stateless, or a protection no court has ever applied, gives no protection at all.</p>",
 "src": [{"t": "Inter-American Commission on Human Rights, concern over ruling TC/0168, 8 October 2013", "u": "https://www.oas.org/en/iachr/media_center/PReleases/2013/073.asp"},
         {"t": "Al Jazeera, India excludes nearly 2 million people from Assam citizen list, 31 August 2019", "u": "https://www.aljazeera.com/news/2019/8/31/india-excludes-nearly-2-million-people-from-assam-citizen-list"},
         {"t": "Bloomberg Law, Newsom deems caste bias already illegal, but case law is scarce, October 2023", "u": "https://news.bloomberglaw.com/employment/newsom-deems-caste-bias-already-illegal-but-case-law-is-scarce"}]})

E.append({"id": "who_decides_fit", "title": "Who decides who is fit",
 "kick": "Why have so many governments claimed the right to decide whose children should be born?",
 "html": "<p><b>The criticism.</b> Disabled people have been the first target of the policies that later reached others. Under laws modelled on Harry Laughlin's 1922 model law, US states sterilised people judged unfit, and the Supreme Court upheld it in 1927. Nazi Germany's 1933 law led to about 400,000 sterilisations, and its killing programme Aktion T4 (a layer on this map) murdered disabled patients before the death camps were built. Sweden, Japan, Peru and Czechoslovakia sterilised people into the 1970s, 1990s and beyond; Japan's Supreme Court only ruled its law unconstitutional in 2024. Today Human Rights Watch finds people with mental health conditions chained in about 60 countries, and the institutions layer shows where disabled people still live apart from everyone else.</p>"
 "<p>This is also why the map's layer of eugenics organisations, drawn from Wikidata, is short: Wikidata records 'eugenics' as the ideology of very few organisations, though there were many (the Eugenics Record Office, national eugenics societies, sterilisation boards and courts). A gap in a shared database is itself a record of what has not been written down.</p>"
 "<p><b>The usual reply.</b> Supporters of these programmes in their time presented them as public health and welfare policy, backed by the science of the day, and many were passed by democratic parliaments. Today the argument is mostly about consent and care: governments say institutions exist because families cannot cope, and families who chain relatives often do so because no care is available. Disability rights groups answer that the UN Convention on the Rights of Persons with Disabilities requires community care and the person's own consent, and that 'no services' is a choice governments make.</p>",
 "src": [{"t": "US Holocaust Memorial Museum, German law authorizes sterilization (14 July 1933)", "u": "https://newspapers.ushmm.org/events/german-law-authorizes-sterilization-for-prevention-of-hereditary-diseases"},
         {"t": "Jurist, Japan top court finds forced sterilisation law unconstitutional, July 2024", "u": "https://www.jurist.org/news/2024/07/japanese-top-court-finds-forced-sterilisation-law-unconstitutional"},
         {"t": "Human Rights Watch, Living in Chains, October 2020", "u": "https://www.hrw.org/report/2020/10/06/living-chains/shackling-people-psychosocial-disabilities-worldwide"}]})

E.append({"id": "built_into_the_system", "title": "Built into the system",
 "kick": "Can a rule discriminate if no one involved intends it to?",
 "html": "<p><b>The criticism.</b> Much discrimination on this map is done not by a person who dislikes a group but by a rule, a test or a piece of software. The Czech 'special schools' placed Roma children through tests that looked neutral. The Dutch tax administration's fraud system treated dual nationality as a risk factor, and the families it wrongly accused were disproportionately of migrant origin. ProPublica found in 2016 that a criminal risk score used by US courts wrongly labelled Black defendants as likely to reoffend at almost twice the rate of white defendants. Women's lower scores in the companies layer (WBA's gender assessment, out of 100) come mostly from what companies fail to measure or disclose about pay and promotion, not from written rules against women.</p>"
 "<p>Critics say anti-discrimination law, built around proving intent, misses most of this, and that 'disparate impact' rules, which look at results, are the only way to reach it.</p>"
 "<p><b>The usual reply.</b> Judging rules by their results, not their intent, can punish employers and governments for differences they did not cause and push them toward quotas. The maker of the COMPAS score argued that it was equally accurate for both groups, and researchers later showed that two common definitions of fairness cannot both be met when groups' underlying rates differ. Defenders of tests and algorithms say they are more consistent than human judgement and that their bias can at least be measured and fixed, which a biased official's cannot.</p>",
 "src": [{"t": "ProPublica, Machine Bias, May 2016", "u": "https://www.propublica.org/article/machine-bias-risk-assessments-in-criminal-sentencing"},
         {"t": "DutchNews, Tax office fined \u20ac2.7m for discriminating against dual national families, December 2021", "u": "https://www.dutchnews.nl/news/2021/12/tax-office-fined-e2-7m-for-discriminating-against-dual-national-families/"},
         {"t": "Open Society Justice Initiative, D.H. and Others v. Czech Republic", "u": "https://www.justiceinitiative.org/litigation/dh-and-others-v-czech-republic"}]})

E.append({"id": "case_against", "title": "The case against anti-discrimination law",
 "kick": "The arguments made by those who say these laws go too far, and the replies.",
 "html": "<p>Not everyone agrees that more anti-discrimination law is the answer. These are the main arguments made against it, set out as its critics make them.</p>"
 "<p><b>Freedom of association and contract.</b> The legal scholar Richard Epstein argued in Forbidden Grounds (Harvard University Press, 1992) that private employers should be free to hire whom they choose, and that competition, not law, would punish employers who turn away good workers for irrelevant reasons. On this view, the law should bind the state but not private choices.</p>"
 "<p><b>Conscience and speech.</b> In 303 Creative v. Elenis (2023), the US Supreme Court ruled that Colorado could not compel a website designer to create wedding websites for same-sex couples against her beliefs, because the designs were her own speech. Religious groups argue that broad laws force believers to choose between their faith and their work.</p>"
 "<p><b>Colour-blind rules.</b> In Students for Fair Admissions v. Harvard (2023), the Supreme Court ruled that race-conscious university admissions violated the Constitution's equal protection clause. Critics of affirmative action argue that sorting people by race to remedy discrimination repeats the wrong it means to cure. In Ames v. Ohio Department of Youth Services (2025), the court ruled unanimously that people from majority groups need not meet a higher bar to bring discrimination claims.</p>"
 "<p><b>Unintended effects.</b> Economists Jennifer Doleac and Benjamin Hansen found that 'ban the box' laws, which stop employers asking about criminal records early in hiring, reduced employment of young Black and Hispanic men without degrees, apparently because some employers guessed at records from race instead. Critics also point to the veto of California's caste bill, where the governor said existing law already covered caste, as an example of new categories adding conflict without adding protection.</p>"
 "<p><b>The reply.</b> Supporters answer that markets did not end segregation in the US South or apartheid in South Africa, both of which were enforced by law and custom together; that conscience exemptions, if they spread, can leave groups unable to get services in whole regions; that the ban-the-box finding shows employers discriminating by race, which is an argument for enforcing the law better; and that the record on this map, from the Roma classrooms to the Dutch tax algorithm, shows what happens where rules are weak or unenforced.</p>",
 "src": [{"t": "Richard A. Epstein, Forbidden Grounds: The Case Against Employment Discrimination Laws (Harvard University Press, 1992)"},
         {"t": "US Supreme Court, 303 Creative LLC v. Elenis (2023)", "u": "https://www.supremecourt.gov/opinions/22pdf/21-476_c185.pdf"},
         {"t": "US Supreme Court, Students for Fair Admissions v. Harvard (2023)", "u": "https://www.supremecourt.gov/opinions/22pdf/20-1199_hgdj.pdf"},
         {"t": "US Supreme Court, Ames v. Ohio Department of Youth Services (2025)", "u": "https://www.supremecourt.gov/opinions/24pdf/23-1039_c0n2.pdf"},
         {"t": "Jennifer L. Doleac and Benjamin Hansen, The Unintended Consequences of 'Ban the Box' (NBER working paper 22469)", "u": "https://www.nber.org/papers/w22469"},
         {"t": "Bloomberg Law, Newsom vetoes California's first-in-nation ban on caste bias, October 2023", "u": "https://news.bloomberglaw.com/states-of-play/newsom-vetoes-californias-first-in-nation-ban-on-caste-bias"}]})


def main():
    repo = sys.argv[1] if len(sys.argv) > 1 else "."
    out = {"_meta": {"made": "December 2026", "by": "discrimination-src/patterns/discrimination_patterns.py",
                     "note": "Researched writeups for the Discrimination Map's box of patterns and essays. Facts rest on the linked sources; single-source claims and unproven points are listed apart."},
           "patterns": P, "essays": E}
    f = os.path.join(repo, "discrimination_data", "discrimination_patterns.json")
    json.dump(out, open(f, "w"), ensure_ascii=False, indent=1)
    print(len(P), "patterns", len(E), "essays")


if __name__ == "__main__":
    main()
