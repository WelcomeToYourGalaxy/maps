"""Hand-written government descriptions for the countries the general wording gets wrong.

Every statement is taken from the CIA World Factbook record (cited on every
country) or from the country's constitution as published by the Constitute
Project, unless a `src` entry on that country names another source.
Writes scripts/hand.json.
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CACHE = os.environ.get('GOVPROFILE_CACHE', os.path.join(HERE, '.cache'))
import json

H = {}

def h(iso, cls, parts, **facts):
    src = facts.pop('src', None)
    rec = {'cls': cls, 'parts': parts, 'facts_hand': facts}
    if src:
        rec['src_extra'] = src
    H[iso] = rec

# ------------------------------------------------------------------ absolute monarchies
h('SAU', 'abs-mon', [
  "Saudi Arabia is an absolute monarchy. The King has the final say over making, carrying out and judging the law, and there is no elected national legislature.",
  "The Shura Council has 151 members, all appointed by the King for four-year terms. It can propose a new law or an amendment and studies the drafts it is given, but it cannot pass a law: laws are issued and amended by royal decree after the Council has reviewed them.",
  "The Crown Prince is Prime Minister and leads the Council of Ministers, which the King appoints and which drafts most laws and regulations.",
  "Political parties are not allowed. The only elections are for municipal councils.",
  "Courts apply Islamic law (sharia). Senior judges are appointed by royal decree on the recommendation of the Supreme Judiciary Council.",
  "Below the national government, the country is divided into 13 regions, each headed by an emir, and the regions into governorates; governors of the larger governorates are appointed by order of the Prime Minister."],
  legislature='appointed', legpower='advisory', lawmaker='the King, by royal decree', elections='local', parties='none', head='King')

h('OMN', 'abs-mon', [
  "Oman is an absolute monarchy. The Sultan is head of state and also Prime Minister, and laws are issued by him as royal decrees.",
  "The Council of Oman has two chambers: the Shura Council (90 members, elected by voters) and the State Council (87 members, appointed by the Sultan). The Council reviews draft laws and can propose laws and changes, but the Sultan issues them.",
  "The Sultan appoints the Cabinet.",
  "Organised political parties are banned, so candidates stand as individuals.",
  "At the top of the courts is the Supreme Court.",
  "Below the national government, the country is divided into 11 governorates."],
  legislature='mixed', legpower='advisory', lawmaker='the Sultan, by royal decree', elections='national', parties='none', head='Sultan')

h('BRN', 'abs-mon', [
  "Brunei is an absolute monarchy. The Sultan is head of state and also Prime Minister, and appoints and presides over the Council of Ministers.",
  "The Sultan has the power to make laws. A bill passed by the Legislative Council, whose members are all appointed, becomes law only if the Sultan assents, and he may amend it; if the Council fails to pass a bill he wants, he can give it effect anyway.",
  "There are no national elections; voting is limited to village-level elections.",
  "The courts have two branches: civil courts, headed by the Supreme Court, and Sharia courts.",
  "Below the national government, the country is divided into 4 districts."],
  legislature='appointed', legpower='advisory', lawmaker='the Sultan', elections='local', parties='restricted', head='Sultan')

h('QAT', 'abs-mon', [
  "Qatar is an absolute monarchy ruled by the Amir, whose post is hereditary.",
  "The Shura Council has 49 members, all appointed by the Amir. It votes on draft laws, and a law takes effect only when the Amir ratifies it.",
  "The Amir appoints the Prime Minister and the Council of Ministers, which drafts most laws.",
  "Political parties are banned.",
  "At the top of the courts are the Court of Cassation and the Supreme Constitutional Court.",
  "Below the national government, the country is divided into 8 municipalities."],
  legislature='appointed', legpower='shared', lawmaker='the Amir, after the Shura Council has voted', elections='local', parties='none', head='Amir')

h('ARE', 'abs-mon', [
  "The United Arab Emirates is a federation of seven emirates, each ruled by a hereditary ruler. The seven rulers together form the Federal Supreme Council, the country's highest authority, which chooses the President from among them.",
  "The Federal National Council has 40 members: 20 chosen by electoral colleges and 20 appointed by the rulers. Federal bills go to it for discussion, and it may approve, amend or reject them, but the final approval of a federal law belongs to the President and the Federal Supreme Council.",
  "The Prime Minister, appointed by the President, leads the federal Council of Ministers.",
  "Political parties are banned, and candidates run as independents.",
  "Each emirate keeps its own government and makes its own laws in many fields. The Federal Supreme Court hears federal cases, and some emirates run their own court systems.",
  "Below the federal government, the country is divided into 7 emirates."],
  legislature='mixed', legpower='advisory', lawmaker='the President and the Federal Supreme Council, and each emirate’s ruler for its own laws', elections='limited', parties='none', head='President')

h('SWZ', 'abs-mon', [
  "Eswatini is an absolute monarchy. The King appoints the Prime Minister and the Cabinet, and his assent is needed for every law.",
  "Parliament has two chambers: the House of Assembly, most of whose members are elected by voters, and the Senate, ten of whose members are elected by the House of Assembly and twenty appointed by the King.",
  "Political parties exist, but candidates stand for election as individuals rather than as party nominees.",
  "At the top of the courts are the Supreme Court and the High Court.",
  "Below the national government, the country is divided into 4 regions."],
  legislature='mixed', legpower='shared', lawmaker='Parliament, with the King’s assent', elections='national', parties='restricted', head='King')

h('VAT', 'abs-mon', [
  "Vatican City is an elective absolute monarchy. The Pope holds full legislative, executive and judicial power, and is elected for life by cardinals under 80.",
  "Laws for the city-state are drafted by the Pontifical Commission for Vatican City State, seven cardinals appointed by the Pope, and are considered by the Pope.",
  "There are no elections other than the election of a Pope, and no political parties.",
  "At the top of the courts is the Supreme Tribunal of the Apostolic Signatura.",
  "Vatican City has no administrative divisions."],
  legislature='appointed', legpower='advisory', lawmaker='the Pope', elections='none', parties='none', head='Pope')

h('KWT', 'exec-mon', [
  "Kuwait is a hereditary emirate. The Amir is head of state and appoints the Prime Minister.",
  "Under the constitution, laws are passed by the elected National Assembly and sanctioned by the Amir, who can send a bill back; the Assembly can then pass it again by a two-thirds majority. But in May 2024 the Amir dissolved the National Assembly and suspended several articles of the constitution for up to four years, and the Amir and the Cabinet have taken over the Assembly's role, issuing laws by decree.",
  "The government does not recognise or allow political parties.",
  "At the top of the courts are the Constitutional Court and the Court of Cassation.",
  "Below the national government, the country is divided into 6 governorates."],
  legislature='suspended', legpower='suspended', lawmaker='the Amir and the Cabinet, by decree, while the National Assembly is suspended', elections='suspended', parties='none', head='Amir')

h('BHR', 'exec-mon', [
  "Bahrain is a constitutional monarchy in which the King holds wide powers: he appoints the Prime Minister and the Cabinet, proposes laws, and ratifies them.",
  "The National Assembly has two chambers: the Council of Representatives (40 members, elected by voters) and the Shura Council (40 members, appointed by the King). No law can be issued unless both chambers approve it and the King ratifies it, and between sessions the King can issue decrees with the force of law.",
  "Political parties are prohibited, but political societies have been legal since 2005.",
  "At the top of the courts are the Court of Cassation and the Constitutional Court.",
  "Below the national government, the country is divided into 4 governorates."],
  legislature='mixed', legpower='shared', lawmaker='the National Assembly, with the King’s ratification', elections='national', parties='restricted', head='King')

h('JOR', 'exec-mon', [
  "Jordan is a constitutional monarchy in which the King holds wide powers: he appoints the Prime Minister and the Cabinet, appoints the whole Senate, and must ratify every law.",
  "Parliament has two chambers: the House of Representatives (138 members, elected by voters) and the Senate (69 members, appointed by the King). The government sends each draft law to the House, which can accept, amend or reject it, and then to the Senate; no law takes effect until both houses pass it and the King ratifies it. If the King refuses and sends it back, both houses can overturn that with a two-thirds vote of all their members (Article 93).",
  "At the top of the courts are the Court of Cassation and the Constitutional Court.",
  "Below the national government, the country is divided into 12 governorates."],
  legislature='mixed', legpower='shared', lawmaker='Parliament, with the King’s ratification', elections='national', parties='multi', head='King')

h('MAR', 'exec-mon', [
  "Morocco is a constitutional monarchy in which the King keeps wide powers. He appoints the Prime Minister from the party that wins the legislative elections, appoints the ministers of Interior, Foreign Affairs, Islamic Affairs and Defence, and can ask Parliament to read any bill a second time, which it cannot refuse.",
  "Parliament has two chambers: the House of Representatives (395 members, elected by voters) and the House of Councillors (120 members, chosen by local councillors and professional bodies).",
  "Citizens have a constitutional right to present motions on legislation to Parliament, under conditions set by an organic law.",
  "At the top of the courts are the Court of Cassation and the Constitutional Court.",
  "Below the national government, the country is divided into 12 regions."],
  legislature='mixed', legpower='passes', lawmaker='Parliament, promulgated by the King', elections='national', parties='multi', head='King')

h('LIE', 'exec-mon', [
  "Liechtenstein is a constitutional monarchy in which the Prince keeps real power: every law needs his sanction, and he can refuse it.",
  "The Landtag has 25 members, all elected by voters. It passes laws, and the government it elects is confirmed by the Prince.",
  "Citizens have strong direct-democracy rights: with enough signatures they can propose a law or a constitutional change themselves, and can force a referendum on one the Landtag has passed.",
  "At the top of the courts are the Supreme Court and the Constitutional Court.",
  "Below the national government, the country is divided into 11 communes."],
  legislature='elected', legpower='shared', lawmaker='the Landtag, with the Prince’s sanction', elections='national', parties='multi', head='Prince')

h('MCO', 'exec-mon', [
  "Monaco is a constitutional monarchy in which the Prince holds executive power, exercised through a Council of Government led by a Minister of State whom he appoints.",
  "The National Council has 24 members, all elected by voters. Laws are made jointly: the Prince proposes them and the National Council votes on them.",
  "At the top of the courts is the Supreme Court.",
  "Monaco has no regions, only 4 quarters."],
  legislature='elected', legpower='shared', lawmaker='the Prince and the National Council together', elections='national', parties='multi', head='Prince')

h('TON', 'exec-mon', [
  "Tonga is a constitutional monarchy. The King appoints the Prime Minister, whom the Legislative Assembly elects, and the Cabinet the Prime Minister nominates, and his assent is needed for laws.",
  "The Legislative Assembly has 17 members elected by voters and 9 chosen by and from the nobility, plus ministers.",
  "At the top of the courts is the Court of Appeal.",
  "Below the national government, the country is divided into 5 island divisions."],
  legislature='mixed', legpower='shared', lawmaker='the Legislative Assembly, with the King’s assent', elections='national', parties='multi', head='King')

# ------------------------------------------------------------------ one-party states
h('CHN', 'party', [
  "China is a one-party state led by the Chinese Communist Party, whose leadership the constitution names as the defining feature of the system. Decisions on major laws are taken by the Party leadership before they reach the state bodies that pass them.",
  "The National People's Congress has about 3,000 deputies, chosen by the provincial-level people's congresses rather than by voters. It meets once a year for about two weeks, and its Standing Committee of about 170 members passes most laws in between.",
  "The President is head of state and the Premier leads the State Council, the cabinet; both are chosen by the National People's Congress. The ministries of the State Council draft most laws and write the regulations under them.",
  "Voters elect deputies directly only at the county and township level. The Communist Party and eight smaller parties that accept its leadership are the only parties allowed.",
  "At the top of the courts is the Supreme People's Court. Courts cannot strike down laws; the Standing Committee of the National People's Congress interprets the constitution.",
  "Below the national government, the country is divided into 23 provinces, 5 autonomous regions, 4 municipalities and 2 special administrative regions (Hong Kong and Macau). Each level has its own people's congress and government, and its own Party committee."],
  legislature='indirect', legpower='party', lawmaker='the National People’s Congress and its Standing Committee, under the leadership of the Communist Party', elections='local', parties='single', head='President')

h('VNM', 'party', [
  "Vietnam is a one-party state: the constitution names the Communist Party of Vietnam as the leading force of the state and society.",
  "The National Assembly has 500 members, elected by voters from candidates approved through the Party-led Vietnam Fatherland Front. It passes laws, and it chooses the President, who is head of state, and confirms the Prime Minister, who leads the government.",
  "The government's ministries draft most laws.",
  "The Communist Party is the only party allowed.",
  "At the top of the courts is the Supreme People's Court.",
  "Below the national government are provinces and centrally run cities, each with its own People's Council and People's Committee. Their number was cut sharply when provinces were merged in 2025."],
  legislature='elected', legpower='party', lawmaker='the National Assembly, under the leadership of the Communist Party', elections='national', parties='single', head='President')

h('LAO', 'party', [
  "Laos is a one-party state led by the Lao People's Revolutionary Party.",
  "The National Assembly's members are elected by voters, and it passes laws. It chooses the President, who is head of state, and elects the Prime Minister, whom the President nominates.",
  "The Lao People's Revolutionary Party is the only party allowed.",
  "At the top of the courts is the People's Supreme Court.",
  "Below the national government, the country is divided into 17 provinces and the capital prefecture of Vientiane."],
  legislature='elected', legpower='party', lawmaker='the National Assembly, under the leadership of the Party', elections='national', parties='single', head='President')

h('CUB', 'party', [
  "Cuba is a one-party state: the constitution names the Communist Party of Cuba as the leading force of society and the state.",
  "The National Assembly of People's Power has 470 members, elected by voters from a single approved slate, one candidate per seat. It passes laws, and its Council of State acts for it between sessions.",
  "The National Assembly chooses the President, who is head of state, and the Prime Minister leads the government.",
  "The Communist Party is the only party allowed.",
  "At the top of the courts is the People's Supreme Court.",
  "Below the national government, the country is divided into 15 provinces and 1 special municipality."],
  legislature='elected', legpower='party', lawmaker='the National Assembly, under the leadership of the Communist Party', elections='national', parties='single', head='President')

h('PRK', 'party', [
  "North Korea is a one-party state led by the Workers' Party of Korea, headed by the President of the State Affairs Commission.",
  "The Supreme People's Assembly has 687 members, elected with one candidate per seat; the Workers' Party selects all candidates, and the CIA World Factbook describes the Assembly as a rubber-stamp legislature. Its Standing Committee acts between its short sessions.",
  "The smaller parties that exist operate under the Workers' Party's control.",
  "At the top of the courts is the Central Court.",
  "Below the national government, the country is divided into 9 provinces and 4 special cities."],
  legislature='elected', legpower='party', lawmaker='the Supreme People’s Assembly and its Standing Committee, under the Workers’ Party', elections='noncompetitive', parties='single', head='President of the State Affairs Commission')

h('ERI', 'party', [
  "Eritrea has been governed by the same President since independence in 1993. Its 1997 constitution has never been put into effect, and no national election has been held.",
  "A Transitional National Assembly was set up to act as the legislature until elections could be held; those elections have not taken place, and laws are issued by the government as proclamations.",
  "The President is head of state and of the government and appoints the State Council.",
  "The People's Front for Democracy and Justice is the only party the government recognises.",
  "At the top of the courts is the High Court.",
  "Below the national government, the country is divided into 6 regions."],
  legislature='none', legpower='none', lawmaker='the President and the government, by proclamation', elections='none', parties='single', head='President')

# ------------------------------------------------------------------ theocracies
h('IRN', 'theo', [
  "Iran is an Islamic republic in which supreme authority lies with the Supreme Leader, a senior cleric appointed for life by the Assembly of Experts. He commands the armed forces and appoints the head of the judiciary and half of the Guardian Council.",
  "Laws are passed by the Islamic Parliament (Majles), 290 members elected by voters. Every bill it passes must then be approved by the Guardian Council as consistent with Islam and the constitution; when the two disagree, the Expediency Council decides.",
  "The President, elected by voters, leads the government and the Council of Ministers. Candidates for Parliament and for President must be approved by the Guardian Council.",
  "At the top of the courts is the Supreme Court.",
  "Below the national government, the country is divided into 31 provinces."],
  legislature='elected', legpower='vetted', lawmaker='the Parliament, subject to approval by the Guardian Council', elections='national', parties='restricted', head='Supreme Leader')

h('AFG', 'theo', [
  "Afghanistan has been ruled by the Taliban since August 2021. Their leader rules as head of state and effectively head of government, and laws are issued by his decree.",
  "There is no legislature. The 2004 constitution, which provided for an elected parliament and president, is not applied, and the Taliban have given no sign of restoring elections.",
  "The Taliban have banned other political parties.",
  "The courts are staffed by clerics appointed by the Taliban, including the Supreme Court.",
  "Below the national government, the country is divided into 34 provinces, run by governors the Taliban appoint."],
  legislature='none', legpower='none', lawmaker='the Taliban leader, by decree', elections='none', parties='none', head='Taliban leader')

# ------------------------------------------------------------------ military and transitional governments
h('MMR', 'pres', [
  "Myanmar is governed under its 2008 constitution by a government the military controls. The army seized power in February 2021 and dissolved the elected parliament, then held an election from December 2025 from which more than 80 parties, including the National League for Democracy, had been banned.",
  "Laws are passed by the Assembly of the Union, which has two chambers: the House of Representatives and the House of Nationalities. It met on 16 March 2026 for the first time since the coup. A quarter of the seats are held by serving military officers rather than elected members, and the army-backed Union Solidarity and Development Party won most of the elected seats.",
  "On 3 April 2026 the Assembly elected Min Aung Hlaing, the coup leader, as President, after he gave up the post of commander-in-chief. The President is head of state and leads the government.",
  "At the top of the courts is the Supreme Court of the Union.",
  "Below the national government, the country is divided into 7 regions, 7 states and a union territory."],
  legislature='mixed', legpower='passes', lawmaker='the Assembly of the Union, a quarter of whose seats are held by the military, and the President', elections='restricted', parties='restricted', head='President',
  src=[{'l': 'Al Jazeera, "Myanmar parliament dominated by pro-military party convenes after 5 years", 16 March 2026', 'u': 'https://www.aljazeera.com/news/2026/3/16/myanmar-parliament-dominated-by-pro-military-party-convenes-after-5-years'},
       {'l': 'Anadolu, "Myanmar\u2019s former junta chief elected president by parliament", 3 April 2026', 'u': 'https://aa.com.tr/en/asia-pacific/myanmar-s-former-junta-chief-elected-president-by-parliament/3890153'}])

h('MLI', 'mil', [
  "Mali has been run by a military-led transitional government since the coups of 2020 and 2021. The National Assembly was dissolved in 2020.",
  "Laws are passed by the National Transitional Council, 147 members all appointed rather than elected. In July 2025 it adopted a revised transitional charter giving the transitional President a five-year mandate that can be renewed without limit, after all political parties had been dissolved in May 2025.",
  "A new constitution was approved by referendum in 2023. No legislative elections have been announced.",
  "At the top of the courts are the Supreme Court and the Constitutional Court.",
  "Below the national government, the country is divided into 19 regions and the Bamako district."],
  legislature='appointed', legpower='passes', lawmaker='the National Transitional Council and the transitional President', elections='suspended', parties='none', head='transitional President')

h('BFA', 'mil', [
  "Burkina Faso has been run by a military junta since the coups of 2022, and parts of its constitution and laws were suspended.",
  "The elected National Assembly was replaced by an assembly of 71 members appointed by the junta. A transitional charter adopted in 2022 set the rules for the transition, and in May 2024 the transition was extended to July 2029.",
  "On 27 March 2026 the assembly replaced the transitional charter with a Charter of the Revolution, which renamed it the People's Legislative Assembly (until then the Transitional Legislative Assembly) and confirmed the dissolution of political parties, whose seats in the assembly were given to other appointed members.",
  "The President is head of state and appoints the Prime Minister.",
  "At the top of the courts are the Court of Cassation, the Council of State and the Constitutional Council.",
  "Below the national government, the country is divided into 17 regions (13 until July 2025)."],
  legislature='appointed', legpower='passes', lawmaker='the People\u2019s Legislative Assembly and the President', elections='suspended', parties='none', head='President',
  leg='People\u2019s Legislative Assembly',
  src=[{'l': 'Sidwaya, "Charte de la Révolution: l\u2019Assemblée législative de transition devient Assemblée législative du peuple", March 2026',
        'u': 'https://www.sidwaya.info/charte-de-la-revolution-lassemblee-legislative-de-transition-devient-assemblee-legislative-du-peuple/'}])

h('NER', 'mil', [
  "Niger has been ruled by a military junta, the National Council for the Safeguard of the Homeland, since a coup in July 2023. The junta dissolved the constitution and the National Assembly and rules by decree.",
  "In March 2025 its leader issued a Charter of the Refoundation and was sworn in as President for a five-year transition. An Advisory Council for the Refoundation of 194 members, all appointed by him, first met in June 2025.",
  "All political party activity has been prohibited since the coup.",
  "Below the national government, the country is divided into 7 regions and the capital district of Niamey."],
  legislature='appointed', legpower='advisory', lawmaker='the junta, by decree', elections='suspended', parties='none', head='President')

h('GIN', 'pres', [
  "Guinea is a presidential republic under a constitution adopted in 2025. The army seized power in September 2021, suspended the old constitution and dissolved the National Assembly; the coup leader was elected President in the presidential election that followed and took office in January 2026.",
  "Laws are passed by Parliament. The 2025 constitution gives it two chambers, the National Assembly and the Senate. The National Assembly of 147 members, elected by voters on 31 May 2026, took office on 17 July 2026 and replaced the appointed National Transitional Council. The Senate is not yet sitting: two thirds of its members are to be chosen by indirect election on 20 December 2026, not by voters directly, and the other third appointed by the President.",
  "The President is head of state and appoints the Prime Minister.",
  "At the top of the courts is the Supreme Court.",
  "Below the national government, the country is divided into 7 administrative regions and the governorate of Conakry."],
  legislature='elected', legpower='passes', lawmaker='the National Assembly and the President', elections='national', parties='multi', head='President',
  leg='Parliament',
  src=[{'l': 'Afrique-sur7, "Élections sénatoriales en Guinée: qui choisira les sénateurs?", 2026',
        'u': 'https://www.afrique-sur7.fr/elections-senatoriales-guinee-20-decembre'},
       {'l': 'Wakat Séra, "Guinée: Dansa Kourouma élu président de l\u2019Assemblée nationale", 17 July 2026', 'u': 'https://www.wakatsera.com/?p=144579'},
       {'l': 'Guinéenews, "Guinée: le CNT adopte deux textes clés pour l\u2019installation du Parlement bicaméral"', 'u': 'https://guineenews.org/2025/11/27/guinee-le-cnt-adopte-deux-textes-cles-pour-linstallation-du-parlement-bicameral/?amp=1'}])

h('SDN', 'mil', [
  "Sudan has no elected government. Its parliament was dissolved after the 2019 coup, the Transitional Legislative Council that was meant to replace it was never created, and since April 2023 the country has been at war between the army and the Rapid Support Forces.",
  "The Sovereign Council, chaired by the army's commander-in-chief and made up of generals, acts as head of state and head of government, and most ministries are run by senior civil servants serving as acting ministers.",
  "At the top of the courts is the National Supreme Court; the Constitutional Court called for in 2019 has not been set up.",
  "Below the national government, the country is divided into 18 states."],
  legislature='none', legpower='none', lawmaker='the Sovereign Council', elections='none', parties='restricted', head='Chair of the Sovereign Council')

h('SYR', 'mil', [
  "Syria is under a transitional government. President Bashar al-Asad was overthrown in December 2024, the 2012 constitution was rescinded in January 2025, and in March 2025 the interim authorities announced a transitional constitution to remain in effect for up to five years.",
  "The People's Assembly has 210 members: 140 chosen by local selection bodies rather than by voters directly, and 70 appointed by the President.",
  "The President is head of state and leads the government.",
  "Below the national government, the country is divided into 14 provinces."],
  legislature='mixed', legpower='passes', lawmaker='the People’s Assembly and the President, under the transitional constitution', elections='limited', parties='restricted', head='President')

h('LBY', 'mil', [
  "Libya is in transition and politically divided. A Presidential Council and an interim Government of National Unity sit in Tripoli, while a rival administration governs much of the east and south.",
  "The House of Representatives, elected in 2014, is the legislature, but its authority is disputed. The first direct presidential election was not held as planned, and a draft constitution approved in 2017 has not been ratified.",
  "Libya's courts consist of a Supreme Court, high courts in Tripoli, Benghazi and Sabha, and lower courts.",
  "Below the national government, the country is divided into 22 governorates."],
  legislature='elected', legpower='disputed', lawmaker='the House of Representatives, whose authority is disputed', elections='suspended', parties='multi', head='Presidential Council')

h('YEM', 'mil', [
  "Yemen is divided by war. The internationally recognised government is led by an eight-member Presidential Leadership Council, while the Houthi movement controls the capital, Sanaa, and much of the north.",
  "Parliament has two chambers, but the last legislative election was held in 2003 and the House of Representatives' term expired in 2009; the Shura Council was appointed in 2021.",
  "At the top of the courts is the Supreme Court.",
  "Below the national government, the country is divided into 22 governorates."],
  legislature='expired', legpower='disputed', lawmaker='the Presidential Leadership Council and the government it appoints', elections='suspended', parties='multi', head='Presidential Leadership Council')

h('HTI', 'mil', [
  "Haiti has had no functioning parliament since its last senators' terms ran out, and no elected president since President Moïse was assassinated in 2021.",
  "A nine-member Presidential Transitional Council held presidential powers from April 2024 until 7 February 2026; the presidency is vacant and the Prime Minister leads the government. Without a parliament, laws are made by executive decree.",
  "At the top of the courts is the Court of Cassation. The Constitutional Court called for in the 1987 constitution has not been set up.",
  "Below the national government, the country is divided into 10 departments."],
  legislature='suspended', legpower='suspended', lawmaker='the executive, by decree, while there is no parliament', elections='suspended', parties='multi', head='Prime Minister')

h('MDG', 'mil', [
  "Madagascar is under a transitional government. In October 2025 a colonel commanding an elite army unit took power and announced a civilian transitional government to rule for two years.",
  "The constitution, the High Constitutional Court and the electoral commission were suspended, and a new constitution is to be put to a referendum. The National Assembly was not suspended.",
  "The Prime Minister leads the transitional government.",
  "Below the national government, the country is divided into 6 provinces."],
  legislature='elected', legpower='passes', lawmaker='the National Assembly and the transitional authorities', elections='suspended', parties='multi', head='President')

h('GNB', 'mil', [
  "Guinea-Bissau is under military rule. A coup on 26 November 2025, three days after general elections and before their results were announced, removed the sitting President and installed a transitional President, General Horta N'Tam.",
  "A constitutional referendum in August 2026 strengthened the President's powers. In November 2026 the military government postponed the presidential and legislative elections, which had been set for 6 December 2026, to 26 November 2028.",
  "The 2026 constitution makes the President head of the government as well as head of state, and renames the legislature the National Assembly. No National Assembly has been elected under it: until the elections, laws are passed by the National Transitional Council, which the military set up in place of the dissolved National People's Assembly, and which adopted the new constitution in January 2026.",
  "At the top of the courts is the Supreme Court, which also rules on constitutional questions.",
  "Below the national government, the country is divided into 9 regions."],
  legislature='appointed', legpower='passes', lawmaker='the National Transitional Council and the transitional President', elections='suspended', parties='multi', head='transitional President',
  leg='National Transitional Council', ch=['National Transitional Council'],
  src=[{'l': 'RTP, "Guiné-Bissau. Militares aprovam nova Constituição com Presidente como \u201cchefe único\u201d"',
        'u': 'https://www.rtp.pt/noticias/mundo/guine-bissau-militares-aprovam-nova-constituicao-com-presidente-como-chefe-unico_n1709992'},
       {'l': 'Africanews, "Guinea-Bissau\u2019s military government defends postponement of elections", 27 November 2026', 'u': 'https://www.africanews.com/2026/11/27/guinea-bissaus-military-government-defends-postponement-of-elections/'}])

h('PSE', 'other', [
  "Palestine is governed by the Palestinian Authority, led by its President. The Palestinian Legislative Council has not met since 2007 and was dissolved in 2018, so the President makes laws by decree.",
  "The Gaza Strip has not been under the Palestinian Authority's control since 2007, and much of the West Bank remains under Israeli military control.",
  "Below the national level are governorates and elected local councils."],
  legislature='none', legpower='none', lawmaker='the President, by decree', elections='suspended', parties='multi', head='President',
  src=[{'l': 'Palestinian Basic Law (2003, amended 2005), via the Constitute Project', 'u': 'https://www.constituteproject.org/constitution/Palestine_2005?lang=en'}])

# ------------------------------------------------------------------ other systems
h('CHE', 'dir', [
  "Switzerland is a federal republic run by a seven-member Federal Council, elected by Parliament, which acts collectively as head of state and as the government. Its presidency rotates each year and carries no extra power.",
  "Laws are passed by the Federal Assembly, whose two chambers have equal power: the National Council (200 members, elected by voters in proportion to population) and the Council of States (46 members, elected by voters in each canton). There is no veto.",
  "Voters can call a referendum on any law Parliament passes with 50,000 signatures, and can propose a change to the constitution with 100,000 signatures, which then goes to a national vote.",
  "At the top of the courts is the Federal Supreme Court, which must apply federal laws even where they conflict with the constitution.",
  "The 26 cantons have their own constitutions, parliaments and governments and make many laws themselves, and below them the municipalities (communes) govern themselves."],
  legislature='elected', legpower='passes', lawmaker='the Federal Assembly, subject to a referendum if voters call one', elections='national', parties='multi', head='Federal Council')

h('BIH', 'parl', [
  "Bosnia and Herzegovina was set up by the 1995 Dayton peace agreement. A three-member Presidency, one Bosniak, one Croat and one Serb, each elected by voters, acts as head of state, and its chair rotates every eight months.",
  "Laws are passed by the Parliamentary Assembly, which has two chambers: the House of Representatives (42 members, elected by voters) and the House of Peoples (15 members, chosen by the parliaments of the two entities). A law must pass both.",
  "The Council of Ministers, approved by the House of Representatives, is the state-level government.",
  "At the top of the courts are the Constitutional Court and the Court of Bosnia and Herzegovina.",
  "Most government is done below the state level, by its two entities, the Federation of Bosnia and Herzegovina and Republika Srpska, each with its own parliament and government, and by Brcko District. The Federation is further divided into 10 cantons."],
  legislature='mixed', legpower='passes', elections='national', parties='multi', head='Presidency')

h('SMR', 'parl', [
  "San Marino is a parliamentary republic with two heads of state, the Captains Regent, chosen by Parliament for six months at a time.",
  "Laws are passed by the Great and General Council, 60 members all elected by voters. It also elects the government, the Congress of State, which is led by the Secretary of State for Foreign and Political Affairs.",
  "At the top of the courts is the Council of Twelve.",
  "Below the national government, the country is divided into 9 municipalities (castelli)."],
  legislature='elected', legpower='passes', elections='national', parties='multi', head='Captains Regent')

h('AND', 'parl-mon', [
  "Andorra is a parliamentary democracy with two heads of state, the co-princes: the President of France and the Bishop of Urgell in Spain.",
  "Laws are passed by the General Council, 28 members all elected by voters. It elects the head of government, who is formally appointed by the co-princes.",
  "At the top of the courts are the Supreme Court of Justice and the Constitutional Court.",
  "Below the national government, the country is divided into 7 parishes, each run by its own elected council (comú)."],
  legislature='elected', legpower='passes', elections='national', parties='multi', head='co-princes')

h('TKM', 'pres', [
  "Turkmenistan is a presidential republic: the President is head of state and of the government and appoints the Cabinet of Ministers.",
  "Laws are passed by the Assembly (Mejlis), whose members are elected by voters.",
  "The registered parties all support the President, according to the CIA World Factbook.",
  "At the top of the courts is the Supreme Court.",
  "Below the national government, the country is divided into 5 provinces and the capital, Ashgabat."],
  legislature='elected', legpower='passes', elections='national', parties='restricted', head='President')

h('BLR', 'pres', [
  "Belarus is a presidential republic, described by the CIA World Factbook as a dictatorship in practice. The President is directly elected, appoints the Prime Minister and the Council of Ministers, and holds most power.",
  "Laws are passed by the National Assembly, which has two chambers: the House of Representatives (elected by voters) and the Council of the Republic (mostly chosen by local councils, with some members appointed by the President).",
  "At the top of the courts are the Supreme Court and the Constitutional Court.",
  "Below the national government, the country is divided into 6 regions and Minsk City."],
  legislature='mixed', legpower='passes', elections='national', parties='restricted', head='President')

h('NIC', 'pres', [
  "Nicaragua is a presidential republic: the presidency is both head of state and head of the government.",
  "Laws are passed by the National Assembly, 91 members elected by voters, and promulgated by the presidency.",
  "At the top of the courts is the Supreme Court.",
  "Below the national government, the country is divided into 15 departments and 2 autonomous regions."],
  legislature='elected', legpower='passes', elections='national', parties='restricted', head='President')

# ------------------------------------------------------------------ self-governing territories with country status on Wikidata
for iso, nm, legn, n, kingdom in [('ABW', 'Aruba', 'Parliament (Staten)', 21, 'the Netherlands'),
                                   ('CUW', 'Curaçao', 'Parliament (Staten)', 21, 'the Netherlands'),
                                   ('SXM', 'Sint Maarten', 'Parliament (Staten)', 15, 'the Netherlands')]:
    h(iso, 'parl-mon', [
      nm + " is a self-governing country within the Kingdom of the Netherlands. The Dutch monarch is head of state, represented locally by a Governor.",
      "Laws are passed by its " + legn + ", " + str(n) + " members elected by voters, and the government is led by a Prime Minister who depends on the Parliament's support.",
      "Defence and foreign affairs are handled by the Kingdom as a whole."],
      legislature='elected', legpower='passes', elections='national', parties='multi', head='Governor')
h('COK', 'parl-mon', [
  "The Cook Islands is a self-governing country in free association with New Zealand. The British monarch is head of state, represented by the King's Representative.",
  "Laws are passed by Parliament, 24 members elected by voters, and the government is led by the Prime Minister.",
  "Below the national level are island councils."],
  legislature='elected', legpower='passes', elections='national', parties='multi', head='Prime Minister')
h('NIU', 'parl-mon', [
  "Niue is a self-governing country in free association with New Zealand. The British monarch is head of state.",
  "Laws are passed by the Niue Assembly, 20 members elected by voters, which also elects the Premier to lead the government.",
  "Below the national level are village councils."],
  legislature='elected', legpower='passes', elections='national', parties='multi', head='Premier')

h('BGD', 'parl', [
  "Bangladesh is a parliamentary republic: the government is formed from Parliament (the Jatiya Sangsad) and depends on its support, and it is led by the Prime Minister. The President is head of state, chosen by Parliament, with a mostly formal role.",
  "Parliament was dissolved in August 2024 after Prime Minister Sheikh Hasina resigned, and an interim government led by Muhammad Yunus ran the country until national elections in February 2026.",
  "Parliament has 300 members elected by voters in single-seat constituencies and 50 seats reserved for women, filled by the parties in proportion to their seats.",
  "At the top of the courts is the Supreme Court.",
  "Below the national government, the country is divided into 8 divisions, and those into districts."],
  legislature='elected', legpower='passes', elections='national', parties='multi', head='Prime Minister')


# ------------------------------------------------------------------ new constitution, 2026
# Kazakhstan's constitution approved by referendum on 15 March 2026 took effect on 1 July 2026
# (Constitute Project, Kazakhstan_2026). The two-chamber Parliament (Senate and Mazhilis) ended
# that day; the first Kurultai was elected on 23 August 2026. The IPU's chamber list still showed
# a Senate when retrieved on 17 November 2026, so the chamber list is set here.
h('KAZ', 'pres', [
  "Kazakhstan is a presidential republic. Under the constitution that took effect on 1 July 2026, the President, elected by voters, is head of state and appoints the Prime Minister, who runs the government day to day, with the consent of the legislature.",
  "Laws are passed by the Kurultai, a single chamber of 145 members elected by voters from party lists in one nationwide constituency. It replaced the two-chamber Parliament (the Senate and the Mazhilis), and its first members were elected in August 2026.",
  "Only the President, members of the Kurultai and the Government can put a bill forward. The President can object to a law the Kurultai has passed; the objection stands unless two thirds of all members vote to overrule it (three quarters for a constitutional law).",
  "The President appoints a Vice-President with the Kurultai's consent. A People's Council (Halyk Kenesi) advises on matters put to it, but does not pass laws.",
  "At the top of the courts are the Supreme Court and the Constitutional Court. The Constitutional Court checks laws before the President signs them, and citizens can ask it to review a law that directly affects their own constitutional rights.",
  "Below the national government, the country is divided into 17 regions and three cities of national standing (Astana, Almaty and Shymkent). Each has an elected council (maslikhat) and an akim, its head, who is appointed by the President with the council's consent."],
  legislature='elected', legpower='passes', elections='national', parties='multi', head='President',
  veto=True, override='two thirds', initiative=False, referendum=True, review=True, ch=['Kurultai'],
  src=[{'l': 'Constitution of Kazakhstan 2026, Articles 49, 53, 56, 60, 70, 79, 88 and 89, via the Constitute Project',
        'u': 'https://www.constituteproject.org/constitution/Kazakhstan_2026?lang=en'},
       {'l': 'Al-Ahram, "Kazakhstan votes in 1st Kurultai elections under new constitution", 23 August 2026',
        'u': 'https://english.ahram.org.eg/News/575095.aspx'}])

# ------------------------------------------------------------------ corrections only
H.setdefault('GBR', {})['courts'] = ("At the top of the courts is the Supreme Court. Courts cannot strike down an Act of "
    "Parliament; where one conflicts with human rights law they can declare it incompatible, which leaves the change to Parliament.")
H.setdefault('NZL', {})['courts'] = ("At the top of the courts is the Supreme Court. Courts cannot strike down an Act of Parliament.")
H.setdefault('NLD', {})['courts'] = ("At the top of the courts is the Supreme Court. Courts may not review whether an Act of "
    "Parliament is constitutional, though they can set one aside where it conflicts with a binding treaty.")
ECSC = ("At the top of the courts is the Eastern Caribbean Supreme Court, which is shared by several eastern Caribbean states.")
for iso in ['ATG','DMA','GRD','KNA','LCA','VCT']:
    H.setdefault(iso, {})['courts'] = ECSC
H.setdefault('GEO', {})['sys'] = ("Georgia is a parliamentary republic: the government is formed from Parliament and depends on its support, and it is "
    "led by the Prime Minister. The President is head of state, with a mostly formal role, and since 2024 has been chosen by an electoral college "
    "rather than by voters.")
H.setdefault('GEO', {})['cls'] = 'parl'
H.setdefault('DNK', {})['below'] = ("Below the national government, Denmark is divided into 5 regions and 98 municipalities. "
    "Greenland and the Faroe Islands are self-governing parts of the Danish realm with their own parliaments.")
H.setdefault('GBR', {})['below'] = ("The United Kingdom is made up of England, Scotland, Wales and Northern Ireland. Scotland, Wales and Northern "
    "Ireland have their own elected legislatures, which make laws in many fields; England has none of its own, and its laws are made "
    "by the UK Parliament. Below these are local councils.")
H.setdefault('SGP', {})['below'] = "Singapore has no regional level of government."
H.setdefault('TWN', {})['below'] = "Below the central government, Taiwan is divided into 6 special municipalities, 13 counties and 3 cities."
H.setdefault('KGZ', {})['sys'] = ("Kyrgyzstan is a presidential republic: under the 2021 constitution the President, elected by voters, "
    "heads the executive, and the Chairman of the Cabinet of Ministers, whom the President appoints, runs the government day to day.")
H.setdefault('KGZ', {})['cls'] = 'pres'
H.setdefault('MHL', {})['sys'] = ("The Marshall Islands has a mixed presidential and parliamentary system: the Parliament (Nitijela) elects the "
    "President from among its own members, and the President is both head of state and head of the government.")
H.setdefault('MHL', {})['cls'] = 'parl'
H.setdefault('ISL', {})['add'] = ("If the President refuses to sign a bill, it still takes effect, but it must then be put to a referendum.")
H.setdefault('MYS', {})['sys'] = ("Malaysia is a federal constitutional monarchy with a parliamentary government. The King (Yang di-Pertuan Agong) "
    "is head of state, chosen every five years from among the hereditary rulers of nine states, and the government, led by the Prime "
    "Minister, is formed from Parliament and depends on its support. Its 13 states have governments and law-making powers of their own.")
H.setdefault('RUS', {})['below'] = ("Below the federal government, the country is divided into federal subjects (republics, territories, provinces, "
    "federal cities and autonomous areas), each with its own legislature and governor.")
H.setdefault('TUN', {})['sys'] = ("Tunisia is a presidential republic under its 2022 constitution: the President, elected by voters, holds "
    "executive power and appoints the head of government and the ministers, who answer to the President.")
H.setdefault('TUN', {})['cls'] = 'pres'
H.setdefault('TGO', {})['sys'] = ("Togo has been a parliamentary republic since its 2024 constitution: executive power lies with the President of "
    "the Council of Ministers, the leader of the majority in the National Assembly, while the President of the Republic, chosen by "
    "Parliament, is head of state with a mostly formal role.")
H.setdefault('TGO', {})['cls'] = 'parl'
for iso in ['GMB', 'ZWE']:
    H.setdefault(iso, {})['sys'] = ("{N} is a presidential republic: the president is head of state and also leads the government, and is "
        "elected by voters separately from the legislature, so each can check the other.")
    H[iso]['cls'] = 'pres'
H.setdefault('JPN', {})['rename'] = {'Senate': 'House of Councillors'}

for iso, party in [('CHN','Chinese Communist Party'),('VNM','Communist Party of Vietnam'),('LAO',"Lao People's Revolutionary Party"),
                   ('CUB','Communist Party of Cuba'),('PRK',"Workers' Party of Korea"),('ERI',"People's Front for Democracy and Justice")]:
    H[iso]['facts_hand']['party'] = party
json.dump(H, open(os.path.join(HERE,'hand.json'), 'w'), ensure_ascii=False, indent=1)
print(len(H), 'hand entries')
