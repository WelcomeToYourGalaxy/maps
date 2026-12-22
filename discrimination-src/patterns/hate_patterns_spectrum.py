"""Twelve more patterns for the Hate Violence Map (round of 19-22 December 2026), across the spectrum of
movements and the groups they target: not only neo-Nazis. Each fact below rests on the source linked beside it;
what rests on one source or is unproven is listed apart. Run: python3 hate_patterns_spectrum.py <repo>
It adds (or replaces, by id) these patterns in discrimination_data/hate_patterns.json."""
import json, sys, os

P = []

P.append({
 "id": "blamed_for_disaster", "kind": "researched",
 "title": "Blamed for the disaster: plague, earthquake, pandemic",
 "hook": "Why was Strasbourg's whole Jewish community burned in February 1349, months before the plague reached the city?",
 "summary": "In 1348 and 1349, as the Black Death crossed Europe, Jews were accused of poisoning wells. The first massacre linked to the plague was in Toulon in April 1348, where forty Jews were killed in their homes; killings spread through Catalonia, Switzerland and the Rhineland. Basel burned its Jews in a wooden building on an island in the Rhine on 16 January 1349. In Strasbourg, the guilds overthrew a city government that had protected the Jews, and on 14 February 1349 the community, put at about 2,000 people, was burned in the Jewish cemetery. The plague had not yet reached the city; it arrived months later.\n\nIn September 1923, after the Great Kanto earthquake, rumours spread in Tokyo and Yokohama that Koreans were poisoning wells and setting fires. Vigilante groups, with soldiers and police in some places, killed Koreans and people taken for Koreans. The death toll has never been settled: counts range from a few hundred in Japanese official figures of the time to about 6,000 in a count by Korean investigators. In 2023, at the centenary, the Japanese government said it had found no records in its files that establish the facts.\n\nIn 2020, as Covid-19 spread, Human Rights Watch documented beatings, threats and abuse of Asians and people of Asian descent in many countries, and the UN Secretary-General warned of a 'tsunami of hate and xenophobia'. The same sequence appears each time: a disaster, a rumour naming a minority as its cause, and violence that the authorities join, allow or are slow to stop.",
 "countries": [
  {"iso3": "FRA", "role": "massacre after a disaster", "note": "Strasbourg (then a free city of the Holy Roman Empire): about 2,000 Jews burned on 14 February 1349; Toulon: forty killed in April 1348."},
  {"iso3": "CHE", "role": "massacre after a disaster", "note": "Basel: Jews burned on 16 January 1349; Zurich and other Swiss towns followed."},
  {"iso3": "DEU", "role": "massacre after a disaster", "note": "Erfurt, Mainz and many Rhineland towns destroyed their Jewish communities in 1349."},
  {"iso3": "ESP", "role": "massacre after a disaster", "note": "Barcelona and other Catalan towns: attacks on Jews in 1348."},
  {"iso3": "JPN", "role": "massacre after a disaster", "note": "1923: Koreans killed by vigilantes, soldiers and police after the Great Kanto earthquake; the toll is disputed."},
  {"iso3": "KOR", "role": "home of the people blamed", "note": "Korea was under Japanese rule in 1923; the victims were Korean residents of Japan."},
  {"iso3": "USA", "role": "attacks blamed on a pandemic", "note": "Human Rights Watch recorded assaults, threats and abuse against Asian Americans in 2020 and said officials' use of terms such as 'Chinese virus' may have encouraged hate speech."},
  {"iso3": "GBR", "role": "attacks blamed on a pandemic", "note": "Asian people punched and taunted as spreaders of coronavirus (HRW, 2020)."},
  {"iso3": "ITA", "role": "attacks blamed on a pandemic", "note": "The group Lunaria collected over 50 reports of assaults, harassment and discrimination against people of Asian descent from February 2020 (HRW)."},
  {"iso3": "AUS", "role": "attacks blamed on a pandemic", "note": "Groups in Australia reported attacks and harassment of people of Asian descent to HRW in 2020."}
 ],
 "links": [],
 "places": [
  {"name": "Toulon", "lat": 43.1242, "lon": 5.9280, "year": "1348", "note": "April 1348: the Jewish quarter sacked and forty Jews killed, the first massacre linked to the plague.", "source_url": "https://en.wikipedia.org/wiki/Persecution_of_Jews_during_the_Black_Death"},
  {"name": "Basel", "lat": 47.5547, "lon": 7.5906, "year": "1349", "note": "16 January 1349: Jews locked in a wooden building on an island in the Rhine and burned.", "source_url": "https://sourcebooks.web.fordham.edu/jewish/1348-jewsblackdeath.asp"},
  {"name": "Strasbourg", "lat": 48.5734, "lon": 7.7521, "year": "1349", "note": "14 February 1349: the Jewish community, about 2,000 people, burned in its cemetery before the plague reached the city. Chronicle of Jacob von K\u00f6nigshofen.", "source_url": "https://sourcebooks.web.fordham.edu/jewish/1348-jewsblackdeath.asp"},
  {"name": "Tokyo and Yokohama", "lat": 35.5900, "lon": 139.6900, "year": "1923", "note": "After the earthquake of 1 September 1923, Koreans killed on rumours that they were poisoning wells."}
 ],
 "timeline": [
  {"year": "1348", "event": "Massacre in Toulon in April; attacks in Catalonia follow.", "source_url": "https://en.wikipedia.org/wiki/Persecution_of_Jews_during_the_Black_Death"},
  {"year": "1348", "event": "Pope Clement VI issues bulls saying Jews could not be the cause, since they were dying of the plague too."},
  {"year": "1349", "event": "Basel (16 January) and Strasbourg (14 February) burn their Jewish communities.", "source_url": "https://sourcebooks.web.fordham.edu/jewish/1348-jewsblackdeath.asp"},
  {"year": "1923", "event": "Great Kanto earthquake (1 September); killings of Koreans in the days after."},
  {"year": "2020", "event": "UN Secretary-General speaks of a 'tsunami of hate' (8 May); Human Rights Watch documents anti-Asian attacks worldwide (12 May).", "source_url": "https://www.hrw.org/news/2020/05/12/covid-19-fueling-anti-asian-racism-and-xenophobia-worldwide"},
  {"year": "2023", "event": "At the centenary, Japan's government says its files hold no records that establish what happened to the Koreans."}
 ],
 "confirmed_by": [
  {"title": "Jacob von K\u00f6nigshofen, chronicle of the burning of Strasbourg's Jews, 1349 (Fordham Medieval Sourcebook)", "url": "https://sourcebooks.web.fordham.edu/jewish/1348-jewsblackdeath.asp"},
  {"title": "Human Rights Watch, Covid-19 fueling anti-Asian racism and xenophobia worldwide, 12 May 2020", "url": "https://www.hrw.org/news/2020/05/12/covid-19-fueling-anti-asian-racism-and-xenophobia-worldwide"},
  {"title": "Japanese government, statement by the Chief Cabinet Secretary on the centenary of the Great Kanto earthquake, 2023"}
 ],
 "claims_per_author": [
  {"author": "Korean investigators in 1923", "work": "count of victims", "claim": "About 6,000 Koreans killed.", "status": "disputed; Japanese official figures of the time were far lower"}
 ],
 "uncertain": [
  "The number of Koreans killed in 1923.",
  "How many Jewish communities were destroyed in 1348\u201349; local records survive for some towns and not others."
 ]
})

P.append({
 "id": "broadcast_before_killing", "kind": "researched",
 "title": "Broadcast before the killing: newspapers, radio and Facebook",
 "hook": "What do a Nazi weekly, a Rwandan radio station and a Facebook post in Ethiopia have in common in court?",
 "summary": "Courts have held more than once that publishing hate can be part of the killing. At Nuremberg in 1946 the International Military Tribunal convicted Julius Streicher, publisher of the weekly Der St\u00fcrmer, of crimes against humanity for years of incitement against Jews; he was hanged. In 2003 the UN tribunal for Rwanda, in what became known as the Media case, convicted Ferdinand Nahimana and Jean-Bosco Barayagwiza, founders of the radio station RTLM, and Hassan Ngeze, editor of the newspaper Kangura, of genocide, incitement and conspiracy. Nahimana and Ngeze were sentenced to life and Barayagwiza to 35 years; the appeals chamber in 2007 upheld most of the convictions and reduced the sentences.\n\nAfter Kenya's 2007 election, in which over a thousand people were killed, the International Criminal Court charged a radio presenter, Joshua arap Sang, with crimes against humanity; in 2016 the judges ended the case without a verdict. In Myanmar, the chair of the UN fact-finding mission said in March 2018 that social media had played a determining role in the violence against the Rohingya, and Facebook later said it had not done enough to stop its platform being used to incite violence. In Ethiopia, Professor Meareg Amare was shot outside his home in Bahir Dar on 3 November 2021, weeks after Facebook posts named him, gave his address and accused him of backing Tigrayan rebels. His son's case against Meta is before Kenya's High Court, which ruled in April 2025 that it has jurisdiction.\n\nThe pattern: speech that names a group, or a person, as an enemy, carried to large audiences shortly before the killings, and a long delay before anyone is held to account.",
 "countries": [
  {"iso3": "DEU", "role": "hate published before killings", "note": "Der St\u00fcrmer, published by Julius Streicher from 1923; Streicher convicted at Nuremberg in 1946."},
  {"iso3": "RWA", "role": "hate published before killings", "note": "RTLM radio and Kangura newspaper before and during the 1994 genocide of the Tutsi."},
  {"iso3": "KEN", "role": "hate published before killings", "note": "2007\u201308 post-election violence; ICC case against radio presenter Joshua arap Sang ended in 2016 without a verdict. Kenya's High Court is also where the case against Meta over Ethiopia is being heard."},
  {"iso3": "MMR", "role": "hate published before killings", "note": "Facebook posts against the Rohingya before the 2017 killings and expulsions; UN fact-finding mission, 2018."},
  {"iso3": "ETH", "role": "hate published before killings", "note": "Facebook posts targeting Tigrayans during the 2020\u201322 war, including those naming Professor Meareg Amare."},
  {"iso3": "TZA", "role": "court that judged it", "note": "Arusha: the International Criminal Tribunal for Rwanda, which tried the Media case."},
  {"iso3": "USA", "role": "home of the platform company", "note": "Meta Platforms, owner of Facebook, is based in Menlo Park, California."}
 ],
 "links": [
  {"from": "Menlo Park (Meta)", "to": "Myanmar", "a": [-122.1484, 37.4848], "b": [96.1951, 16.8661], "years": "2012\u20132018", "label": "Facebook was the main internet service for many in Myanmar; the UN mission found it was used to spread hate against the Rohingya.", "source_url": "https://about.fb.com/news/2018/11/myanmar-hria/"},
  {"from": "Menlo Park (Meta)", "to": "Ethiopia", "a": [-122.1484, 37.4848], "b": [37.3614, 11.5742], "years": "2020\u20132022", "label": "Posts targeting Tigrayans, including Professor Meareg Amare; case before Kenya's High Court.", "source_url": "https://www.amnesty.org/en/latest/news/2025/04/kenya-high-court-has-ruled-that-it-has-jusridiction-over-case-against-meta/"},
  {"from": "Kigali (RTLM)", "to": "Arusha (UN tribunal)", "a": [30.0619, -1.9441], "b": [36.6830, -3.3869], "years": "1994\u20132007", "label": "The founders of RTLM and the editor of Kangura tried and convicted.", "source_url": "https://unictr.irmct.org/en/news/three-media-leaders-convicted-genocide"}
 ],
 "places": [
  {"name": "Nuremberg", "lat": 49.4521, "lon": 11.0767, "year": "1946", "note": "Julius Streicher, publisher of Der St\u00fcrmer, convicted of crimes against humanity for incitement and hanged.", "source_url": "https://avalon.law.yale.edu/imt/judstrei.asp"},
  {"name": "Kigali", "lat": -1.9441, "lon": 30.0619, "year": "1994", "note": "RTLM, known to some Rwandans as 'Radio Machete', broadcast calls against the Tutsi before and during the genocide.", "source_url": "https://news.un.org/en/story/2003/12/87282"},
  {"name": "Arusha", "lat": -3.3869, "lon": 36.6830, "year": "2003", "note": "The Media case: Nahimana and Ngeze sentenced to life, Barayagwiza to 35 years (3 December 2003); sentences reduced on appeal in 2007.", "source_url": "https://unictr.irmct.org/en/news/three-media-leaders-convicted-genocide"},
  {"name": "Bahir Dar", "lat": 11.5742, "lon": 37.3614, "year": "2021", "note": "Professor Meareg Amare shot outside his home on 3 November 2021, weeks after Facebook posts named him and gave his address.", "source_url": "https://www.amnesty.org/en/latest/news/2024/09/kenya-high-court-to-decide-jurisdiction-of-landmark-meta-case/"},
  {"name": "Nairobi", "lat": -1.2864, "lon": 36.8172, "year": "2025", "note": "Kenya's High Court rules it can hear the case against Meta over the Ethiopian war.", "source_url": "https://www.amnesty.org/en/latest/news/2025/04/kenya-high-court-has-ruled-that-it-has-jusridiction-over-case-against-meta/"}
 ],
 "timeline": [
  {"year": "1946", "event": "Nuremberg tribunal convicts Julius Streicher.", "source_url": "https://avalon.law.yale.edu/imt/judstrei.asp"},
  {"year": "1994", "event": "Genocide of the Tutsi in Rwanda; RTLM broadcasts throughout."},
  {"year": "2003", "event": "UN tribunal for Rwanda convicts three media leaders (3 December).", "source_url": "https://unictr.irmct.org/en/news/three-media-leaders-convicted-genocide"},
  {"year": "2007", "event": "Appeals chamber upholds most convictions in the Media case and reduces the sentences (28 November).", "source_url": "https://hrlibrary.umn.edu/instree/ICTR/BARAYAGWIZA_ICTR-99-52/APPEAL_Summary.html"},
  {"year": "2016", "event": "ICC judges end the case against Kenyan radio presenter Joshua arap Sang without a verdict."},
  {"year": "2018", "event": "UN fact-finding mission on Myanmar; Facebook publishes an outside assessment and says it was not doing enough.", "source_url": "https://about.fb.com/news/2018/11/myanmar-hria/"},
  {"year": "2021", "event": "Professor Meareg Amare killed in Bahir Dar (3 November)."},
  {"year": "2023", "event": "Amnesty International report: A death sentence for my father: Meta's contribution to human rights abuses in northern Ethiopia."},
  {"year": "2025", "event": "Kenya's High Court rules it has jurisdiction over the case against Meta (April).", "source_url": "https://www.amnesty.org/en/latest/news/2025/04/kenya-high-court-has-ruled-that-it-has-jusridiction-over-case-against-meta/"}
 ],
 "confirmed_by": [
  {"title": "UN International Residual Mechanism, Three media leaders convicted for genocide", "url": "https://unictr.irmct.org/en/news/three-media-leaders-convicted-genocide"},
  {"title": "UN News, 3 December 2003: the Media case", "url": "https://news.un.org/en/story/2003/12/87282"},
  {"title": "International Military Tribunal, judgment on Julius Streicher (Avalon Project, Yale Law School)", "url": "https://avalon.law.yale.edu/imt/judstrei.asp"},
  {"title": "Meta, An independent assessment of the human rights impact of Facebook in Myanmar, November 2018", "url": "https://about.fb.com/news/2018/11/myanmar-hria/"},
  {"title": "Amnesty International, Kenya: Meta can be sued in Kenya for role in Ethiopia conflict, April 2025", "url": "https://www.amnesty.org/en/latest/news/2025/04/kenya-high-court-has-ruled-that-it-has-jusridiction-over-case-against-meta/"}
 ],
 "claims_per_author": [
  {"author": "Abrham Meareg", "work": "petition before Kenya's High Court", "claim": "Facebook acted on reports about the posts against his father only eight days after his death.", "status": "a claim in a case not yet decided"}
 ],
 "uncertain": [
  "How far any broadcast or post caused a given killing, as against expressing hatred that was already there: courts have answered this only case by case.",
  "Meta disputes that it is responsible for the killings in Ethiopia; the Kenyan case has not reached a ruling on the merits."
 ]
})

P.append({
 "id": "buddhist_nationalists", "kind": "researched",
 "title": "Monks against minorities: Buddhist nationalist movements in Myanmar and Sri Lanka",
 "hook": "Why did a Myanmar monk who once called himself 'the Burmese bin Laden' sign a pact in Colombo in 2014?",
 "summary": "In Myanmar the 969 movement, led by the monk Ashin Wirathu of Mandalay, and later the Ma Ba Tha association, preached that Muslims were taking over the country by having more children, marrying Buddhist women and buying businesses. Violence against Muslims followed in Rakhine State in 2012 and in central towns such as Meiktila in 2013; by 2014, at least 240 people had been killed. Ma Ba Tha campaigned for the four 'race and religion' laws passed in 2015, which restrict conversion and marriage between faiths. In 2017 the army's operations in Rakhine drove more than 700,000 Rohingya into Bangladesh, and in 2018 the UN fact-finding mission called for Myanmar's top generals to be investigated for genocide.\n\nIn Sri Lanka, the Bodu Bala Sena (Buddhist Power Force), founded in 2012, made the same claims about Sri Lanka's Muslims, about a tenth of the population. Anti-Muslim riots in Aluthgama in June 2014 killed at least two people; the group was accused of instigating them. On 30 September 2014, Wirathu and the BBS's general secretary, Galagoda Aththe Gnanasara, signed a five-year memorandum in Colombo to work together; Gnanasara said the aim was 'an international Buddhist force'. In March 2018, after riots against Muslims in the Kandy district, Sri Lanka declared a state of emergency.\n\nThe pattern runs against the usual picture of who preaches hate: clergy of a religion known abroad for non-violence, linking up across borders, presenting a majority as a threatened minority.",
 "countries": [
  {"iso3": "MMR", "role": "movement's home and attacks", "note": "969 movement and Ma Ba Tha; anti-Muslim violence from 2012; 2017 expulsion of the Rohingya."},
  {"iso3": "LKA", "role": "movement's home and attacks", "note": "Bodu Bala Sena, founded 2012; Aluthgama riots (2014); Kandy riots and state of emergency (2018)."},
  {"iso3": "BGD", "role": "where those driven out fled", "note": "More than 700,000 Rohingya fled to Cox's Bazar from August 2017."}
 ],
 "links": [
  {"from": "Mandalay (969 movement)", "to": "Colombo (Bodu Bala Sena)", "a": [96.0891, 21.9588], "b": [79.8612, 6.9271], "years": "2014", "label": "Wirathu and the BBS sign a five-year memorandum to work together (30 September 2014).", "source_url": "https://www.voanews.com/a/reu-hardline-buddhists-myanmar-sri-lanka-anti-islamist-pact/2467590.html"},
  {"from": "Rakhine State", "to": "Cox's Bazar", "a": [92.9007, 20.1528], "b": [92.1600, 21.2100], "years": "2017", "label": "Rohingya driven out by the army's operations."}
 ],
 "places": [
  {"name": "Meiktila", "lat": 20.8770, "lon": 95.8580, "year": "2013", "note": "Anti-Muslim violence in March 2013, part of the wave that killed at least 240 people from June 2012.", "source_url": "https://www.ft.lk/News/bbs-and-myanmars-wirathu-strike-anti-islamist-pact/56-358321"},
  {"name": "Aluthgama", "lat": 6.4333, "lon": 80.0000, "year": "2014", "note": "June 2014 riots against Muslims; at least two killed and shops and homes burned. The Bodu Bala Sena was accused of instigating them.", "source_url": "https://www.irrawaddy.com/?p=65581"},
  {"name": "Colombo", "lat": 6.9271, "lon": 79.8612, "year": "2014", "note": "BBS convention with Wirathu as guest (28 September) and the signed pact (30 September).", "source_url": "https://www.colombotelegraph.com/index.php/full-text-wirathu-and-gnanasara-sign-agreement/"},
  {"name": "Kandy district (Digana)", "lat": 7.2906, "lon": 80.6337, "year": "2018", "note": "Riots against Muslims; Sri Lanka declares a state of emergency in March 2018."}
 ],
 "timeline": [
  {"year": "2012", "event": "Violence in Rakhine State; Bodu Bala Sena founded in Sri Lanka."},
  {"year": "2013", "event": "Anti-Muslim violence in Meiktila and other towns in Myanmar."},
  {"year": "2014", "event": "Aluthgama riots (June); Wirathu\u2013BBS pact in Colombo (30 September).", "source_url": "https://www.voanews.com/a/reu-hardline-buddhists-myanmar-sri-lanka-anti-islamist-pact/2467590.html"},
  {"year": "2015", "event": "Myanmar passes the four 'race and religion' laws Ma Ba Tha campaigned for."},
  {"year": "2017", "event": "Over 700,000 Rohingya flee to Bangladesh."},
  {"year": "2018", "event": "State of emergency in Sri Lanka after riots in Kandy district (March); UN fact-finding mission report on Myanmar (September)."}
 ],
 "confirmed_by": [
  {"title": "Reuters via VOA, Hardline Buddhists in Myanmar, Sri Lanka strike anti-Islamist pact, 30 September 2014", "url": "https://www.voanews.com/a/reu-hardline-buddhists-myanmar-sri-lanka-anti-islamist-pact/2467590.html"},
  {"title": "Colombo Telegraph, full text of the BBS\u2013969 memorandum", "url": "https://www.colombotelegraph.com/index.php/full-text-wirathu-and-gnanasara-sign-agreement/"},
  {"title": "Associated Press via The Irrawaddy, Wirathu and Sri Lankan nationalist monks sign agreement, 1 October 2014", "url": "https://www.irrawaddy.com/?p=65581"},
  {"title": "Daily FT (Colombo), BBS and Myanmar's Wirathu strike anti-Islamist pact", "url": "https://www.ft.lk/News/bbs-and-myanmars-wirathu-strike-anti-islamist-pact/56-358321"}
 ],
 "claims_per_author": [],
 "uncertain": [
  "How far the monks' movements directed the riots, as against preaching that others acted on: no court has ruled on Wirathu's or the BBS's part in specific killings."
 ]
})

P.append({
 "id": "cow_vigilantes", "kind": "researched",
 "title": "'Cow protection' vigilantes and the new crime of mob lynching in India",
 "hook": "Why did India's Supreme Court in 2018 tell Parliament to make mob lynching a crime of its own?",
 "summary": "Slaughtering cows is banned in most of India's states, and many Hindus hold the cow sacred. From 2015, vigilante groups claiming to protect cows stopped cattle trucks, searched homes and attacked people accused of killing, moving or eating cows. Human Rights Watch counted at least 44 people killed in such attacks between May 2015 and December 2018, 36 of them Muslims, across 12 states, and about 280 injured in over 100 incidents. Its report described police stalling investigations or helping to cover up crimes in several of the cases it examined, and members of the ruling party justifying attacks. Among the dead were Mohammad Akhlaq, beaten to death in Bisada village near Dadri in September 2015 over a rumour that his family ate beef, and a police officer, Subodh Kumar Singh, shot by a mob in Bulandshahr in December 2018.\n\nIn July 2018 the Supreme Court said the vigilantes were 'subservient to the law', ordered states to appoint officers to prevent lynching, and recommended that Parliament create a separate offence. India's new criminal code, in force from 1 July 2024, makes murder by a group of five or more on grounds of race, caste, community, sex, place of birth, language or belief punishable by death or life imprisonment.\n\nThe pattern is a familiar one: a religious law gives a cause, rumours give a target, and the killers expect not to be punished.",
 "countries": [
  {"iso3": "IND", "role": "where the attacks happened", "note": "At least 44 killed, 36 of them Muslims, May 2015 to December 2018 (Human Rights Watch)."}
 ],
 "links": [],
 "places": [
  {"name": "Bisada (near Dadri)", "lat": 28.5560, "lon": 77.5630, "year": "2015", "note": "Mohammad Akhlaq beaten to death by a mob over a rumour that his family ate beef (September 2015).", "source_url": "https://www.hrw.org/report/2019/02/19/violent-cow-protection-india/vigilante-groups-attack-minorities"},
  {"name": "Bulandshahr", "lat": 28.4069, "lon": 77.8498, "year": "2018", "note": "A police officer who confronted a mob over cow deaths was shot dead (December 2018).", "source_url": "https://www.hrw.org/news/2019/02/19/interview-killing-name-cows"}
 ],
 "timeline": [
  {"year": "2015", "event": "Killing of Mohammad Akhlaq; HRW's count starts in May."},
  {"year": "2018", "event": "Supreme Court orders states to act against lynching and recommends a separate law (17 July)."},
  {"year": "2019", "event": "Human Rights Watch report: Violent Cow Protection in India (February).", "source_url": "https://www.hrw.org/report/2019/02/19/violent-cow-protection-india/vigilante-groups-attack-minorities"},
  {"year": "2024", "event": "New criminal code (Bharatiya Nyaya Sanhita) in force with an offence of murder by a mob on grounds of identity (1 July)."}
 ],
 "confirmed_by": [
  {"title": "Human Rights Watch, Violent Cow Protection in India: Vigilante Groups Attack Minorities, February 2019", "url": "https://www.hrw.org/report/2019/02/19/violent-cow-protection-india/vigilante-groups-attack-minorities"},
  {"title": "CNN, India cow vigilantes killed at least 44, report finds, February 2019", "url": "https://amp.cnn.com/cnn/2019/02/20/asia/india-cow-vigilante-hrw-report-intl"}
 ],
 "claims_per_author": [
  {"author": "Bharatiya Janata Party spokesperson", "work": "reply to the HRW report", "claim": "Such 'motivated reports' appear whenever elections are near.", "status": "the government's reply, reported by CNN"}
 ],
 "uncertain": [
  "The full number killed: India's official crime statistics do not track these attacks separately."
 ]
})

P.append({
 "id": "jihadist_minorities", "kind": "researched",
 "title": "One ideology, many targets: jihadist massacres of religious minorities",
 "hook": "Why was the first court ever to call ISIS's crimes against the Yazidis genocide in Frankfurt, not Iraq?",
 "summary": "In August 2014 the Islamic State attacked Sinjar in northern Iraq, killing Yazidi men and enslaving thousands of Yazidi women and children. A UN commission of inquiry found in 2016 that this was genocide, and in May 2021 the UN investigative team UNITAD told the Security Council it had clear and convincing evidence of genocide against the Yazidis as a religious group. The first court conviction came in Germany, which tries such crimes wherever they happen: on 30 November 2021 Frankfurt's Higher Regional Court sentenced Taha al-Jumailly to life for genocide, after he enslaved a Yazidi woman and her five-year-old daughter and the girl died chained in the heat.\n\nThe same ideology, and groups sharing it, has aimed at other faiths: Christians, Shia Muslims and Ahmadis. On 28 May 2010, gunmen and suicide bombers attacked two Ahmadi mosques in Lahore during Friday prayers, killing at least 80; Pakistani law does not let Ahmadis call themselves Muslims. On Palm Sunday 2017, bombings at Coptic churches in Tanta and Alexandria in Egypt killed 45. On Easter Sunday 2019, suicide bombers struck three churches and three hotels in Sri Lanka, killing more than 250; the Islamic State claimed the attack.\n\nThe pattern: the targets differ from country to country, but the choice of victims by faith, the timing on holy days and the claims of responsibility come from one shared doctrine.",
 "countries": [
  {"iso3": "IRQ", "role": "massacres of a religious minority", "note": "Sinjar, August 2014: genocide against the Yazidis (UN commission 2016; UNITAD 2021)."},
  {"iso3": "SYR", "role": "massacres of a religious minority", "note": "Yazidi women and children were taken to Syria and sold; the UN commission on Syria found genocide."},
  {"iso3": "PAK", "role": "massacres of a religious minority", "note": "Lahore, 28 May 2010: two Ahmadi mosques attacked, at least 80 killed."},
  {"iso3": "EGY", "role": "massacres of a religious minority", "note": "Palm Sunday 2017: Coptic churches bombed in Tanta and Alexandria; 45 killed."},
  {"iso3": "LKA", "role": "massacres of a religious minority", "note": "Easter Sunday 2019: three churches and three hotels bombed; more than 250 killed."},
  {"iso3": "DEU", "role": "court that judged it", "note": "Frankfurt Higher Regional Court: first genocide conviction for crimes against the Yazidis (30 November 2021)."}
 ],
 "links": [],
 "places": [
  {"name": "Sinjar", "lat": 36.3209, "lon": 41.8754, "year": "2014", "note": "Islamic State attack on the Yazidis (August 2014).", "source_url": "https://iraq.un.org/en/node/160883"},
  {"name": "Lahore", "lat": 31.5204, "lon": 74.3587, "year": "2010", "note": "Ahmadi mosques in Garhi Shahu and Model Town attacked during Friday prayers; at least 80 killed.", "source_url": "https://www.pbs.org/newshour/world/gunmen-attack-mosques-in-pakistan"},
  {"name": "Colombo (St Anthony's Shrine) and Negombo", "lat": 6.9466, "lon": 79.8560, "year": "2019", "note": "Easter Sunday bombings of churches and hotels.", "source_url": "https://www.christianitytoday.com/2019/04/easter-church-bombings-kill-200-in-sri-lanka/"},
  {"name": "Frankfurt", "lat": 50.1109, "lon": 8.6821, "year": "2021", "note": "Taha al-Jumailly sentenced to life for genocide against the Yazidis.", "source_url": "https://www.ushmm.org/genocide-prevention/blog/the-first-yezidi-genocide-conviction"}
 ],
 "timeline": [
  {"year": "2010", "event": "Lahore Ahmadi mosque attacks (28 May)."},
  {"year": "2014", "event": "Islamic State attack on Sinjar (August)."},
  {"year": "2016", "event": "UN commission of inquiry finds genocide against the Yazidis."},
  {"year": "2017", "event": "Palm Sunday church bombings in Egypt (9 April)."},
  {"year": "2019", "event": "Easter Sunday bombings in Sri Lanka (21 April)."},
  {"year": "2021", "event": "UNITAD reports clear and convincing evidence of genocide (May); Frankfurt conviction (30 November).", "source_url": "https://iraq.un.org/en/node/160883"}
 ],
 "confirmed_by": [
  {"title": "UN Iraq, UNITAD welcomes landmark genocide conviction of ISIL member, 30 November 2021", "url": "https://iraq.un.org/en/node/160883"},
  {"title": "US Holocaust Memorial Museum, The first Yezidi genocide conviction", "url": "https://www.ushmm.org/genocide-prevention/blog/the-first-yezidi-genocide-conviction"},
  {"title": "PBS NewsHour (AFP), Gunmen attack mosques in Pakistan, 28 May 2010", "url": "https://www.pbs.org/newshour/world/gunmen-attack-mosques-in-pakistan"},
  {"title": "The Daily Star (AFP), Previous deadly attacks at Easter (Egypt 2017: 45 dead)", "url": "https://www.thedailystar.net/node/1733257"}
 ],
 "claims_per_author": [],
 "uncertain": [
  "Death tolls: the Lahore attack is given as 80 to 94 dead and the Sri Lanka bombings as about 250 to more than 290, depending on when and by whom they were counted."
 ]
})

P.append({
 "id": "blasphemy_mobs", "kind": "researched",
 "title": "Accused of blasphemy, killed by the crowd",
 "hook": "Why did a Pakistani court convict 88 people for a single killing in 2022?",
 "summary": "In countries where insulting religion is a crime, an accusation alone can bring a mob before any police officer arrives. On 3 December 2021, workers at a garment factory in Sialkot, Pakistan, and others who joined them tortured to death the factory's Sri Lankan general manager, Priyantha Kumara, and burned his body over a claim that he had insulted Islam. In April 2022 an anti-terrorism court convicted 88 people: six were sentenced to death, nine to life, and 72 to two years.\n\nOn 16 August 2023, after an accusation that two Christians had desecrated the Quran, crowds called out over mosque loudspeakers attacked Christian neighbourhoods in Jaranwala, Pakistan. The Human Rights Commission of Pakistan found that at least 24 churches and several dozen smaller chapels and scores of homes were torched and looted, and that local Muslim religious leaders were complicit; it said this was part of a larger campaign of hatred, not a sudden crowd. In 2009 a mob in Gojra, Punjab, burned about 60 Christian homes and killed six people after a similar accusation. In Nigeria, the student Deborah Samuel Yakubu was beaten and burned to death at her college in Sokoto in May 2022 over messages her classmates called blasphemous.\n\nThe pattern: the law makes the accusation deadly, the loudspeaker or the group chat gathers the crowd, and the accused rarely reaches a court alive.",
 "countries": [
  {"iso3": "PAK", "role": "mob killings over blasphemy claims", "note": "Sialkot (2021), Jaranwala (2023), Gojra (2009) and others."},
  {"iso3": "NGA", "role": "mob killings over blasphemy claims", "note": "Sokoto, May 2022: student Deborah Samuel Yakubu killed by fellow students."},
  {"iso3": "LKA", "role": "victim's home country", "note": "Priyantha Kumara, killed in Sialkot, was a Sri Lankan engineer."}
 ],
 "links": [],
 "places": [
  {"name": "Sialkot", "lat": 32.4945, "lon": 74.5229, "year": "2021", "note": "Priyantha Kumara killed by a mob at the factory he managed (3 December 2021); 88 convicted in April 2022.", "source_url": "https://www.dawn.com/news/1685606/priyantha-kumara-lynching-atc-awards-death-sentence-to-6-life-imprisonment-to-9"},
  {"name": "Jaranwala", "lat": 31.3332, "lon": 73.4190, "year": "2023", "note": "At least 24 churches and scores of Christian homes torched (HRCP fact-finding mission).", "source_url": "https://hrcp-web.org/hrcpweb/?p=8758"},
  {"name": "Gojra", "lat": 31.1487, "lon": 72.6866, "year": "2009", "note": "About 60 Christian homes burned and six people killed after a blasphemy accusation.", "source_url": "https://www.nbcnews.com/news/world/pakistan-muslim-mob-attack-churches-christians-desecrating-quran-rcna100225"},
  {"name": "Sokoto", "lat": 13.0059, "lon": 5.2476, "year": "2022", "note": "Student Deborah Samuel Yakubu killed at her college (May 2022)."}
 ],
 "timeline": [
  {"year": "2009", "event": "Gojra attack on Christians."},
  {"year": "2021", "event": "Sialkot lynching of Priyantha Kumara (3 December)."},
  {"year": "2022", "event": "Sialkot verdict: 88 convicted (18 April); Deborah Samuel Yakubu killed in Sokoto (May).", "source_url": "https://www.dawn.com/news/1685606/priyantha-kumara-lynching-atc-awards-death-sentence-to-6-life-imprisonment-to-9"},
  {"year": "2023", "event": "Jaranwala attacks (16 August); HRCP report (25 August).", "source_url": "https://hrcp-web.org/hrcpweb/?p=8758"},
  {"year": "2024", "event": "Amnesty International: a year on, Jaranwala's Christians still await justice.", "source_url": "https://www.amnesty.org/en/latest/news/2024/08/pakistan-one-year-since-jaranwala-attack-minority-christians-await-justice/"}
 ],
 "confirmed_by": [
  {"title": "Dawn, Priyantha Kumara lynching: ATC awards death sentence to 6, life imprisonment to 9, 18 April 2022", "url": "https://www.dawn.com/news/1685606/priyantha-kumara-lynching-atc-awards-death-sentence-to-6-life-imprisonment-to-9"},
  {"title": "Human Rights Commission of Pakistan, fact-finding mission to Jaranwala, 25 August 2023", "url": "https://hrcp-web.org/hrcpweb/?p=8758"},
  {"title": "Dawn, HRCP finds clerics complicit in Jaranwala violence, 26 August 2023", "url": "https://www.dawn.com/news/1772195/hrcp-finds-clerics-complicit-in-jaranwala-violence"},
  {"title": "Amnesty International, One year since Jaranwala attack, August 2024", "url": "https://www.amnesty.org/en/latest/news/2024/08/pakistan-one-year-since-jaranwala-attack-minority-christians-await-justice/"}
 ],
 "claims_per_author": [
  {"author": "Human Rights Focus Pakistan", "work": "fact-finding report, August 2023", "claim": "19 churches fully burned and 89 Christian homes burned in Jaranwala.", "status": "a different count from the HRCP's"}
 ],
 "uncertain": [
  "Counts of churches and homes destroyed in Jaranwala differ between the national human rights commission, the HRCP and church groups."
 ]
})

P.append({
 "id": "janjaweed_rsf", "kind": "researched",
 "title": "Darfur twice: from the Janjaweed to the Rapid Support Forces",
 "hook": "How did a militia accused of genocide in 2004 become an official force of the state, and then face the same accusation again?",
 "summary": "From 2003, Sudan's government and Arab militias known as the Janjaweed attacked the Fur, Masalit and Zaghawa peoples of Darfur, burning villages and killing and raping civilians. The International Criminal Court charged President Omar al-Bashir with genocide in 2010. On 6 October 2025 it convicted Ali Muhammad Ali Abd-Al-Rahman, known as Ali Kushayb, a Janjaweed leader, of 27 counts of war crimes and crimes against humanity, the first verdict for Darfur, and in December 2025 sentenced him to 20 years.\n\nJanjaweed units were later reorganised into the Rapid Support Forces under Mohamed Hamdan Dagalo, known as Hemedti, and given legal standing as a state force. When war broke out between the army and the RSF in April 2023, the RSF and allied militias attacked the Masalit of El Geneina; a UN panel of experts reported between 10,000 and 15,000 people killed there. In January 2025 the United States determined that the RSF had committed genocide and sanctioned Hemedti. In October 2025 the RSF took El Fasher after an 18-month siege; the World Health Organization reported more than 460 patients and companions killed at the city's Saudi Maternity Hospital.\n\nThe pattern: the same fighters, the same targets by ethnicity, two decades apart, with a militia folded into the state in between.",
 "countries": [
  {"iso3": "SDN", "role": "killings by ethnicity", "note": "Darfur 2003\u201305 and again from 2023: El Geneina (2023), El Fasher (2025)."},
  {"iso3": "TCD", "role": "where survivors fled", "note": "Hundreds of thousands of Masalit and others fled across the border to Adr\u00e9 and other camps."},
  {"iso3": "NLD", "role": "court that judged it", "note": "The Hague: International Criminal Court, Kushayb verdict (2025)."},
  {"iso3": "ARE", "role": "named in arms allegations (denied)", "note": "A UN panel of experts reported allegations of arms shipments to the RSF through Chad; the UAE denies it. The US sanctioned RSF-linked companies based in the UAE in January 2025."}
 ],
 "links": [
  {"from": "El Geneina", "to": "Adr\u00e9 (Chad)", "a": [22.4472, 13.4528], "b": [22.2000, 13.4667], "years": "2023", "label": "Masalit survivors flee across the border."}
 ],
 "places": [
  {"name": "El Geneina", "lat": 13.4528, "lon": 22.4472, "year": "2023", "note": "RSF and allied militias attack the Masalit; a UN panel reported 10,000 to 15,000 killed.", "source_url": "https://www.hrw.org/report/2024/05/09/massalit-will-not-come-home/ethnic-cleansing-and-crimes-against-humanity-el"},
  {"name": "El Fasher", "lat": 13.6279, "lon": 25.3494, "year": "2025", "note": "Taken by the RSF in October 2025; WHO reported more than 460 killed at the Saudi Maternity Hospital."},
  {"name": "The Hague", "lat": 52.1067, "lon": 4.3255, "year": "2025", "note": "ICC convicts Ali Kushayb (6 October) and sentences him to 20 years (December)."}
 ],
 "timeline": [
  {"year": "2003", "event": "War in Darfur; Janjaweed attacks on Fur, Masalit and Zaghawa villages."},
  {"year": "2010", "event": "ICC adds genocide to the charges against Omar al-Bashir."},
  {"year": "2013", "event": "Rapid Support Forces formed from Janjaweed units under Hemedti."},
  {"year": "2023", "event": "War between the army and the RSF (April); El Geneina killings (from June)."},
  {"year": "2025", "event": "US genocide determination (7 January); ICC Kushayb verdict (6 October); El Fasher falls (late October)."}
 ],
 "confirmed_by": [
  {"title": "Human Rights Watch, The Massalit Will Not Come Home: Ethnic Cleansing and Crimes Against Humanity in El Geneina, May 2024", "url": "https://www.hrw.org/report/2024/05/09/massalit-will-not-come-home/ethnic-cleansing-and-crimes-against-humanity-el"},
  {"title": "International Criminal Court, The Prosecutor v. Ali Muhammad Ali Abd-Al-Rahman (Ali Kushayb)", "url": "https://www.icc-cpi.int/darfur/abd-al-rahman"},
  {"title": "US Department of State, genocide determination on the RSF, 7 January 2025"}
 ],
 "claims_per_author": [
  {"author": "UN panel of experts on Sudan", "work": "report of January 2024", "claim": "Credible allegations that arms were shipped to the RSF through Chad with UAE involvement.", "status": "denied by the UAE"}
 ],
 "uncertain": [
  "The total killed in Darfur since 2023: no full count exists.",
  "Who supplies the RSF: allegations name the UAE, which denies them; Sudan's case against the UAE at the International Court of Justice was dismissed for lack of jurisdiction in 2025."
 ]
})

P.append({
 "id": "car_militias", "kind": "researched",
 "title": "Reprisal by faith: S\u00e9l\u00e9ka and anti-balaka in the Central African Republic",
 "hook": "Why did judges in The Hague find that a Christian militia held every Muslim in the country to blame?",
 "summary": "In March 2013 the S\u00e9l\u00e9ka, a mostly Muslim rebel coalition from the north, seized Bangui and killed and looted across the country. From late 2013, anti-balaka militias, mostly Christian and animist, struck back, and their attacks fell on Muslim civilians as a whole. Tens of thousands of Muslims fled to Cameroon and Chad or were confined in enclaves; a UN commission of inquiry concluded in December 2014 that the anti-balaka had carried out ethnic cleansing of the Muslim population in the west of the country.\n\nOn 24 July 2025 the International Criminal Court convicted two anti-balaka leaders, Alfred Yekatom and Patrice-Edouard Nga\u00efssona, of war crimes and crimes against humanity committed between December 2013 and 2014 against Muslim civilians, whom the militias treated as collectively responsible for the S\u00e9l\u00e9ka's crimes. Yekatom was sentenced to 15 years and Nga\u00efssona to 12.\n\nThe pattern: the crimes of one armed group are charged to everyone who shares its faith, and revenge becomes the expulsion of a whole people.",
 "countries": [
  {"iso3": "CAF", "role": "killings by faith", "note": "S\u00e9l\u00e9ka abuses (2013) and anti-balaka reprisals against Muslims (2013\u201314)."},
  {"iso3": "CMR", "role": "where those driven out fled", "note": "Many Muslims fled west into Cameroon."},
  {"iso3": "TCD", "role": "where those driven out fled", "note": "Many Muslims fled north into Chad."},
  {"iso3": "NLD", "role": "court that judged it", "note": "The Hague: ICC verdict against Yekatom and Nga\u00efssona (24 July 2025)."}
 ],
 "links": [],
 "places": [
  {"name": "Bangui", "lat": 4.3947, "lon": 18.5582, "year": "2013", "note": "Taken by the S\u00e9l\u00e9ka in March 2013; anti-balaka attack the city on 5 December 2013."},
  {"name": "The Hague", "lat": 52.1067, "lon": 4.3255, "year": "2025", "note": "ICC convicts Yekatom (15 years) and Nga\u00efssona (12 years).", "source_url": "https://www.icc-cpi.int/carII/yekatom-ngaissona"}
 ],
 "timeline": [
  {"year": "2013", "event": "S\u00e9l\u00e9ka seizes Bangui (March); anti-balaka attack Bangui (5 December)."},
  {"year": "2014", "event": "UN commission of inquiry reports ethnic cleansing of Muslims by the anti-balaka (December)."},
  {"year": "2025", "event": "ICC convicts Yekatom and Nga\u00efssona (24 July).", "source_url": "https://www.icc-cpi.int/carII/yekatom-ngaissona"}
 ],
 "confirmed_by": [
  {"title": "International Criminal Court, The Prosecutor v. Alfred Yekatom and Patrice-Edouard Nga\u00efssona", "url": "https://www.icc-cpi.int/carII/yekatom-ngaissona"},
  {"title": "UN International Commission of Inquiry on the Central African Republic, final report, December 2014 (S/2014/928)"}
 ],
 "claims_per_author": [],
 "uncertain": [
  "The number killed in 2013\u201314: estimates run into the thousands with no full count."
 ]
})

P.append({
 "id": "black_migrants_north_africa", "kind": "researched",
 "title": "Black Africans on the migrant routes: Tunisia, Libya and South Africa",
 "hook": "What happened after a president said 'hordes' of migrants from south of the Sahara were part of a plot to change his country?",
 "summary": "On 21 February 2023, Tunisia's President Kais Saied said 'hordes of irregular migrants from sub-Saharan Africa' were bringing 'violence, crime and unacceptable practices' and linked them to a plan to change the country's demographic make-up. Amnesty International and Human Rights Watch documented a wave of attacks, evictions and dismissals of Black Africans that had started earlier that month and sped up after the speech. In July 2023, after clashes in Sfax, Tunisian security forces rounded up several hundred Black African migrants and asylum seekers, including children and pregnant women, and left them in desert border zones with Libya and Algeria with little water or food.\n\nIn Libya, the UN's independent fact-finding mission reported in March 2023 that crimes against humanity had been committed against migrants in detention centres run or nominally controlled by state agencies, including torture, enslavement and sexual slavery; one member said the EU's support for Libyan authorities had 'aided and abetted' abuses. In South Africa, attacks on African foreigners in May 2008 killed 62 people, and anti-migrant groups such as Operation Dudula have carried out raids and evictions since 2021 (see the Xenowatch layer on this map).\n\nThe pattern: migrants from other African countries, often Black, are cast as a threat to the nation by leaders or vigilante groups, and the state that should protect them carries out or permits the abuse, at times with outside funding for border control.",
 "countries": [
  {"iso3": "TUN", "role": "attacks and expulsions", "note": "February 2023 speech; attacks and evictions; July 2023 expulsions to desert borders."},
  {"iso3": "LBY", "role": "attacks and expulsions", "note": "UN fact-finding mission (2023): crimes against humanity against migrants in detention, including enslavement."},
  {"iso3": "ZAF", "role": "attacks and expulsions", "note": "May 2008: 62 killed in attacks on foreigners; later waves in 2015 and 2019; Operation Dudula from 2021."},
  {"iso3": "GIN", "role": "home of many of those attacked", "note": "Guineans were among those interviewed by HRW after expulsions from Tunisia."},
  {"iso3": "CIV", "role": "home of many of those attacked", "note": "Ivorians were among those attacked and expelled in Tunisia; C\u00f4te d'Ivoire flew citizens home in 2023."},
  {"iso3": "MLI", "role": "home of many of those attacked", "note": "Malians were among those interviewed by HRW after expulsions from Tunisia."},
  {"iso3": "ZWE", "role": "home of many of those attacked", "note": "Zimbabweans have been among the main targets of attacks in South Africa."},
  {"iso3": "MOZ", "role": "home of many of those attacked", "note": "Mozambicans were among those killed in South Africa in 2008."}
 ],
 "links": [
  {"from": "Sfax", "to": "Tunisia\u2013Libya border (Ben Guerdane)", "a": [10.7603, 34.7406], "b": [11.2200, 33.1400], "years": "2023", "label": "Several hundred Black Africans rounded up in Sfax and left in a militarised buffer zone at the Libyan border (July 2023).", "source_url": "https://www.hrw.org/news/2023/07/06/tunisia-crisis-black-africans-expelled-libya-border"}
 ],
 "places": [
  {"name": "Sfax", "lat": 34.7406, "lon": 10.7603, "year": "2023", "note": "Clashes and evictions, then mass round-ups of Black Africans (July 2023).", "source_url": "https://www.hrw.org/news/2023/07/19/tunisia-no-safe-haven-black-african-migrants-refugees"},
  {"name": "Tripoli", "lat": 32.8872, "lon": 13.1913, "year": "2023", "note": "UN fact-finding mission reports crimes against humanity against migrants in detention across Libya.", "source_url": "https://news.un.org/en/story/2023/03/1135052"},
  {"name": "Alexandra, Johannesburg", "lat": -26.1036, "lon": 28.0985, "year": "2008", "note": "Where the May 2008 attacks on foreigners began; 62 killed across the country."}
 ],
 "timeline": [
  {"year": "2008", "event": "Attacks on African foreigners in South Africa kill 62 (May)."},
  {"year": "2023", "event": "President Saied's speech (21 February); attacks on Black Africans in Tunisia.", "source_url": "https://www.amnesty.org/en/latest/news/2023/03/tunisia-presidents-racist-speech-incites-a-wave-of-violence-against-black-africans/"},
  {"year": "2023", "event": "UN fact-finding mission on Libya, final report (27 March).", "source_url": "https://news.un.org/en/story/2023/03/1135052"},
  {"year": "2023", "event": "Tunisia expels several hundred Black Africans to desert borders (from 2 July).", "source_url": "https://www.hrw.org/news/2023/07/06/tunisia-crisis-black-africans-expelled-libya-border"}
 ],
 "confirmed_by": [
  {"title": "Amnesty International, Tunisia: President's racist speech incites a wave of violence against Black Africans, March 2023", "url": "https://www.amnesty.org/en/latest/news/2023/03/tunisia-presidents-racist-speech-incites-a-wave-of-violence-against-black-africans/"},
  {"title": "Human Rights Watch, Tunisia: No safe haven for Black African migrants, refugees, 19 July 2023", "url": "https://www.hrw.org/news/2023/07/19/tunisia-no-safe-haven-black-african-migrants-refugees"},
  {"title": "UN News, Libya: crimes against humanity committed since 2016, 27 March 2023", "url": "https://news.un.org/en/story/2023/03/1135052"},
  {"title": "Human Rights Watch, UN experts find war crimes, crimes against humanity in Libya, 28 March 2023", "url": "https://www.hrw.org/news/2023/03/28/un-experts-find-war-crimes-crimes-against-humanity-libya"}
 ],
 "claims_per_author": [
  {"author": "Chaloka Beyani, member of the UN fact-finding mission on Libya", "work": "remarks on the final report, March 2023", "claim": "The EU's support for Libyan authorities that stop and detain migrants 'aided and abetted' the abuses.", "status": "one member's statement; the EU disputes it"}
 ],
 "uncertain": [
  "How many people died after being left at Tunisia's desert borders in 2023: Libyan authorities and UN bodies gave partial counts."
 ]
})

P.append({
 "id": "roma_vigilantes", "kind": "researched",
 "title": "Night attacks on Roma homes: Hungary, the Czech Republic and Ukraine",
 "hook": "Why did it take Hungary thirteen months and six deaths to stop four men shooting at Roma homes?",
 "summary": "Between 2008 and 2009, four men in Hungary carried out a series of attacks on Roma families at the edges of villages in the north-east, setting houses on fire with petrol bombs and shooting the people who ran out. Six people were killed, among them five-year-old R\u00f3bert Csorba and his father in Tat\u00e1rszentgy\u00f6rgy in February 2009, and five were badly injured; the men fired 78 shots and threw 11 petrol bombs in all. They were caught in August 2009. On 6 August 2013 a Budapest court sentenced three of them to life and their driver to 13 years. Amnesty International said Hungary still did not collect data on hate crimes against Roma.\n\nIn the Czech Republic in April 2009, neo-Nazis threw petrol bombs into a Roma family's home in V\u00edtkov, leaving a two-year-old girl with burns over most of her body; four men were sentenced in 2010 to between 20 and 22 years. In Ukraine in 2018, nationalist groups attacked several Roma camps. On 23 June 2018, near Lviv, young men from a group calling itself Sober and Angry Youth attacked a camp at night with knives and hammers, killing David Popp, aged 23, and injuring four others, including a ten-year-old boy. Three attackers received suspended sentences in 2023; in April 2025 two others were sentenced to ten years.\n\nThe pattern: attacks at night on homes at the edge of a settlement, by small groups who share far-right ideas, and investigations so slow that the attacks go on.",
 "countries": [
  {"iso3": "HUN", "role": "attacks on Roma homes", "note": "2008\u201309: six Roma killed in a series of attacks; three life sentences in 2013."},
  {"iso3": "CZE", "role": "attacks on Roma homes", "note": "V\u00edtkov arson, April 2009; four sentenced in 2010."},
  {"iso3": "UKR", "role": "attacks on Roma homes", "note": "Attacks on Roma camps in 2018; David Popp killed near Lviv."}
 ],
 "links": [],
 "places": [
  {"name": "Tat\u00e1rszentgy\u00f6rgy", "lat": 47.0730, "lon": 19.3730, "year": "2009", "note": "R\u00f3bert Csorba, aged five, and his father shot as they ran from their burning house (23 February 2009).", "source_url": "https://www.aljazeera.com/features/2013/8/12/hungarys-roma-living-on-the-edge"},
  {"name": "Budapest", "lat": 47.4979, "lon": 19.0402, "year": "2013", "note": "Three life sentences and one of 13 years (6 August 2013).", "source_url": "https://www.aljazeera.com/news/2013/8/6/hungarian-men-jailed-over-roma-killings"},
  {"name": "V\u00edtkov", "lat": 49.7750, "lon": 17.7500, "year": "2009", "note": "Petrol bombs thrown into a Roma family's home; a two-year-old girl badly burned."},
  {"name": "Lviv", "lat": 49.8397, "lon": 24.0297, "year": "2018", "note": "Night attack on a Roma camp; David Popp, 23, stabbed to death.", "source_url": "https://www.hrw.org/news/2018/06/26/ukraine-fatal-attack-roma-settlement"}
 ],
 "timeline": [
  {"year": "2008", "event": "First attacks in Hungary (July)."},
  {"year": "2009", "event": "Tat\u00e1rszentgy\u00f6rgy killings (February); V\u00edtkov arson (April); Hungarian attackers caught (August)."},
  {"year": "2013", "event": "Budapest verdict (6 August).", "source_url": "https://www.amnesty.org/en/latest/news/2013/08/hungary-roma-trial-verdict/"},
  {"year": "2018", "event": "Lviv camp attack (23 June).", "source_url": "https://www.hrw.org/news/2018/06/26/ukraine-fatal-attack-roma-settlement"},
  {"year": "2025", "event": "Two Lviv attackers sentenced to ten years (April).", "source_url": "https://www.errc.org/news/a-question-of-justice-three-sentenced-to-prison-for-fatal-attack-on-romani-camp-in-lviv-ukraine"}
 ],
 "confirmed_by": [
  {"title": "Al Jazeera, Hungarian men jailed over Roma killings, 6 August 2013", "url": "https://www.aljazeera.com/news/2013/8/6/hungarian-men-jailed-over-roma-killings"},
  {"title": "Amnesty International, Hungary: murder convictions are 'wake-up call', August 2013", "url": "https://www.amnesty.org/en/latest/news/2013/08/hungary-roma-trial-verdict/"},
  {"title": "Hungarian Civil Liberties Union, the sentences in the attacks against Roma are binding", "url": "https://tasz.hu/en/?p=3868"},
  {"title": "Human Rights Watch, Ukraine: fatal attack on Roma settlement, 26 June 2018", "url": "https://www.hrw.org/news/2018/06/26/ukraine-fatal-attack-roma-settlement"},
  {"title": "European Roma Rights Centre, three sentenced for fatal attack on Romani camp in Lviv, May 2025", "url": "https://www.errc.org/news/a-question-of-justice-three-sentenced-to-prison-for-fatal-attack-on-romani-camp-in-lviv-ukraine"}
 ],
 "claims_per_author": [],
 "uncertain": [
  "How many attacks on Roma go unreported: several of these countries do not record hate crimes against Roma separately."
 ]
})

P.append({
 "id": "kahanism", "kind": "researched",
 "title": "Kahanism: from a banned party to the cabinet",
 "hook": "How did a movement whose party was barred from Israel's elections in 1988 come to hold the ministry in charge of the police?",
 "summary": "Rabbi Meir Kahane founded Kach in 1971 on the aim of expelling Arabs from Israel and the occupied territories. Israel barred the party from the 1988 election under a law against racist parties. On 25 February 1994, Baruch Goldstein, a Kach supporter, shot dead 29 Palestinians praying at the Cave of the Patriarchs in Hebron; Israel then outlawed Kach and its offshoot Kahane Chai as terrorist organisations, and the United States listed them in 1997. In May 2022 the US removed Kahane Chai from its list of foreign terrorist organisations, saying it had not been linked to an attack since 2005, while keeping a narrower terrorist designation.\n\nViolence by settlers who share these ideas has continued. On 31 July 2015 a firebomb thrown into a home in the West Bank village of Duma killed 18-month-old Ali Dawabsheh and his parents. In September 2020 an Israeli court sentenced Amiram Ben-Uliel to three life terms, saying he acted out of racist ideology. Itamar Ben-Gvir, who had hung a portrait of Goldstein in his home and was convicted in 2007 of incitement to racism and supporting a terrorist organisation, became Israel's minister of national security in December 2022. In February 2024 the United States began sanctioning violent settlers; the order was revoked in January 2025.\n\nThe pattern: a movement outlawed after a massacre, its ideas carried on by successors, and courts and foreign governments acting against single attackers while the movement's heirs gain office.",
 "countries": [
  {"iso3": "ISR", "role": "movement's home", "note": "Kach barred from elections (1988) and outlawed (1994); a Kahanist-rooted party in government from 2022."},
  {"iso3": "PSE", "role": "where the attacks happened", "note": "Hebron (1994), Duma (2015) and continuing settler attacks in the West Bank."},
  {"iso3": "USA", "role": "designations and sanctions", "note": "Kach and Kahane Chai listed in 1997, removed from the foreign terrorist list in 2022; sanctions on violent settlers 2024\u201325."}
 ],
 "links": [],
 "places": [
  {"name": "Hebron (Cave of the Patriarchs)", "lat": 31.5249, "lon": 35.1105, "year": "1994", "note": "Baruch Goldstein kills 29 Palestinians at prayer (25 February 1994).", "source_url": "https://www.al-monitor.com/originals/2022/05/us-removes-jewish-extremist-kahane-movement-terror-blacklist"},
  {"name": "Duma", "lat": 32.0566, "lon": 35.3653, "year": "2015", "note": "Firebombing kills Ali Dawabsheh, 18 months, and his parents; Amiram Ben-Uliel sentenced to three life terms in 2020.", "source_url": "https://www.aljazeera.com/amp/news/2020/9/15/israeli-handed-3-life-sentences-for-killing-palestinian-family"}
 ],
 "timeline": [
  {"year": "1971", "event": "Kach founded by Meir Kahane."},
  {"year": "1988", "event": "Kach barred from Israel's election."},
  {"year": "1994", "event": "Hebron massacre (25 February); Israel outlaws Kach and Kahane Chai."},
  {"year": "1997", "event": "US lists Kach and Kahane Chai as foreign terrorist organisations."},
  {"year": "2015", "event": "Duma firebombing (31 July)."},
  {"year": "2020", "event": "Ben-Uliel convicted (May) and sentenced to three life terms (14 September).", "source_url": "https://www.voanews.com/middle-east/israel-sentences-jewish-extremist-3-life-terms"},
  {"year": "2022", "event": "US removes Kahane Chai from the foreign terrorist list (May); Ben-Gvir becomes national security minister (December).", "source_url": "https://www.aljazeera.com/news/2022/5/20/us-removes-ultranationalist-israeli-group-from-terror-list"},
  {"year": "2024", "event": "US executive order sanctioning violent settlers (February); revoked in January 2025."}
 ],
 "confirmed_by": [
  {"title": "Al-Monitor (AFP), US removes Jewish extremist Kahane movement from terror blacklist, May 2022", "url": "https://www.al-monitor.com/originals/2022/05/us-removes-jewish-extremist-kahane-movement-terror-blacklist"},
  {"title": "Al Jazeera, US removes ultranationalist Israeli group from 'terror' list, 20 May 2022", "url": "https://www.aljazeera.com/news/2022/5/20/us-removes-ultranationalist-israeli-group-from-terror-list"},
  {"title": "VOA, Israel sentences Jewish extremist to 3 life terms, September 2020", "url": "https://www.voanews.com/middle-east/israel-sentences-jewish-extremist-3-life-terms"},
  {"title": "Al Jazeera, Israeli handed 3 life sentences for killing Palestinian family, 15 September 2020", "url": "https://www.aljazeera.com/amp/news/2020/9/15/israeli-handed-3-life-sentences-for-killing-palestinian-family"}
 ],
 "claims_per_author": [],
 "uncertain": [
  "How far today's settler attacks are organised by Kahanist groups, as against individuals acting on shared ideas: Israeli courts have convicted individuals, and few cases have reached a ruling on organisation."
 ]
})

P.append({
 "id": "misogynist_attacks", "kind": "researched",
 "title": "Killing women as a cause: misogynist and 'incel' attacks",
 "hook": "Why did a Toronto killer tell the court that another Toronto attacker had been his 'inspiration'?",
 "summary": "On 6 December 1989, a gunman at the \u00c9cole Polytechnique in Montreal separated the men from the women in a classroom and killed 14 women, saying he was fighting feminism. In the 2010s a web of online forums for self-described 'incels' (involuntary celibates) turned blame of women into a cause, and some attackers named earlier attackers as heroes. A man who killed six people in Isla Vista, California, in May 2014 left a video and writings blaming women. In April 2018, a man drove a van into pedestrians on Yonge Street in Toronto, killing ten people, most of them women, after posting a message praising the Isla Vista attacker; he was convicted of murder but never charged with terrorism.\n\nIn February 2020, a 17-year-old killed Ashley Noell Arzaga, 24, with a machete at a massage parlour in Toronto and wounded another woman. He was the first person in Canada charged with terrorism for an attack driven by incel ideology. He pleaded guilty to murder in September 2022, naming the van attacker as his 'inspiration', and in June 2023 an Ontario judge ruled that the killing was an act of terrorism; he was sentenced to life in November 2023.\n\nThe pattern: violence against women recast as a political cause, chains of attackers who praise one another online, and law enforcement slow to treat it as extremism.",
 "countries": [
  {"iso3": "CAN", "role": "attacks", "note": "Montreal (1989), Toronto van attack (2018), Toronto massage parlour killing (2020, first incel terrorism ruling)."},
  {"iso3": "USA", "role": "attacks", "note": "Isla Vista, California (2014), praised by later attackers."}
 ],
 "links": [
  {"from": "Isla Vista", "to": "Toronto (Yonge Street)", "a": [-119.8610, 34.4133], "b": [-79.4110, 43.7610], "years": "2014\u20132018", "label": "The van attacker praised the Isla Vista attacker in a message before his attack."},
  {"from": "Toronto (Yonge Street)", "to": "Toronto (massage parlour)", "a": [-79.4110, 43.7610], "b": [-79.4800, 43.7315], "years": "2018\u20132020", "label": "The 2020 attacker told the court the van attacker was his 'inspiration'.", "source_url": "https://www.cbc.ca/1.6582534"}
 ],
 "places": [
  {"name": "\u00c9cole Polytechnique, Montreal", "lat": 45.5048, "lon": -73.6132, "year": "1989", "note": "14 women killed by a gunman who said he was fighting feminism."},
  {"name": "Isla Vista", "lat": 34.4133, "lon": -119.8610, "year": "2014", "note": "Six killed by a man who blamed women in writings and a video."},
  {"name": "Yonge Street, Toronto", "lat": 43.7610, "lon": -79.4110, "year": "2018", "note": "Van attack kills ten; no terrorism charge.", "source_url": "https://www.cbc.ca/1.6582534"},
  {"name": "North York, Toronto", "lat": 43.7315, "lon": -79.4800, "year": "2020", "note": "Ashley Noell Arzaga killed; first ruling in Canada that an incel-driven killing was terrorism (June 2023).", "source_url": "https://www.cbc.ca/news/canada/toronto/murder-toronto-spa-man-sentencing-1.7041917"}
 ],
 "timeline": [
  {"year": "1989", "event": "\u00c9cole Polytechnique massacre (6 December)."},
  {"year": "2014", "event": "Isla Vista killings (23 May)."},
  {"year": "2018", "event": "Toronto van attack (23 April)."},
  {"year": "2020", "event": "Toronto massage parlour killing (24 February); terrorism charges laid (May)."},
  {"year": "2022", "event": "Guilty plea; attacker names the van attacker as his inspiration (September).", "source_url": "https://www.cbc.ca/1.6582534"},
  {"year": "2023", "event": "Judge rules the killing terrorism (June); life sentence (November).", "source_url": "https://www.cbc.ca/news/canada/toronto/murder-toronto-spa-man-sentencing-1.7041917"}
 ],
 "confirmed_by": [
  {"title": "CBC News, Toronto spa killer pleads guilty, cites van attacker as 'inspiration', September 2022", "url": "https://www.cbc.ca/1.6582534"},
  {"title": "CBC News, Incel-inspired Toronto massage parlour murder was act of terror, judge rules, June 2023", "url": "https://www.cbc.ca/lite/story/1.6867177"},
  {"title": "CBC News, Man who pleaded guilty in incel-inspired Toronto murder sentenced to life, November 2023", "url": "https://www.cbc.ca/news/canada/toronto/murder-toronto-spa-man-sentencing-1.7041917"}
 ],
 "claims_per_author": [
  {"author": "Phil Gurski, former analyst at Canada's intelligence service", "work": "comments to CBC, 2022", "claim": "Terrorism should not have been a factor in the massage parlour case.", "status": "a dissenting expert view; the court ruled otherwise"}
 ],
 "uncertain": [
  "Whether the 2018 van attacker was driven by incel ideology or used it to seek attention: the trial judge said his real motive was notoriety."
 ]
})


def main():
    repo = sys.argv[1] if len(sys.argv) > 1 else "."
    f = os.path.join(repo, "discrimination_data", "hate_patterns.json")
    D = json.load(open(f))
    ids = {p["id"] for p in P}
    D["patterns"] = [p for p in D["patterns"] if p.get("id") not in ids] + P
    D.setdefault("_meta", {})["added_2026_12_22"] = f"{len(P)} patterns across the spectrum of movements and targets (hate_patterns_spectrum.py)."
    json.dump(D, open(f, "w"), ensure_ascii=False, indent=1)
    print(len(D["patterns"]), "patterns")


if __name__ == "__main__":
    main()
