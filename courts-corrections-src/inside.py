# -*- coding: utf-8 -*-
"""Round 5: what happens inside prisons and police stations, trials without the accused, vagrancy laws.
Every country line below was typed after reading the passage in the source named beside it:
  the United States State Department's human rights report for 2023 (copies kept by ecoi.net, one per country, ids in data/usdos.json),
  the Southern Africa Litigation Centre's table of vagrancy laws (January 2018), the Council of Europe's survey of judgments in absentia (2013-14),
  the Council of Europe's SPACE I prison statistics for 31 January 2025, and Amnesty International's count of people under sentence of death."""
import zlib
def pick(i, salt, *o): return o[zlib.crc32((i + salt).encode()) % len(o)]

def parse(s):
    d = {}
    for l in s.strip().split('\n'):
        l = l.strip()
        if not l: continue
        k, t, x = l.split('|', 2); assert k not in d, k; d[k] = (t, x)
    return d

# M a doctor and medicine, F food, W water, toilets and dirt
HEALTH = parse('''
AFG|W|At Pul-e-Charkhi, the big prison in Kabul, people did not have enough clean water, decent food or medical care. The Taliban said that at least 120 prisoners died of the cold in January 2023.
AGO|F|In Angola the prisons do not always provide food, drinking water or a doctor, and it is normal for families to bring the meals.
ALB|M|In Albania a local human rights group found poor health care in the prisons at Lezha, Burrel and Vlore, and water not fit to drink at Fier. In April 2023 a Roma man who fell seriously ill at a police station in Tirana waited almost five days to be taken to hospital, where he died.
ARE|M|In the United Arab Emirates prisoners wait a long time to see a doctor. Some in Abu Dhabi said that they were punished for complaining to their embassies about it.
ARG|F|In Argentina many prisons give people too little decent food and too little medical and psychological care, by the account of groups that study them.
ARM|M|In Armenia the groups that inspect prisons found people harming themselves and not getting enough medical or psychological help. The women at Abovyan prison had damp cells and no hot water.
AZE|M|In Azerbaijan prisoners describe food they could not eat, cramped cells with bad air, and trouble getting to a doctor.
BDI|M|In Burundi prison clinics often have little more than painkillers. A man arrested in February 2023 on charges of homosexuality died in August, after a prosecutor refused the doctors' urgent requests to move him to a specialist.
BEL|M|In Belgium crowding, poor hygiene and the lack of medical care have made the prisons a risk to health.
BEN|M|In Benin prisoners have died because nobody treated them, in cells so packed that there was too little air.
BFA|M|At the high security prison in Ouagadougou, in Burkina Faso, one nurse and one volunteer nurse looked after more than 900 people. There was no doctor in the building, only one who could be called.
BGR|M|In Bulgaria prisoners could not use the national health insurance, because the prison hospitals had no contract with the insurance fund.
BHR|M|In Bahrain prisoners at Jaw went on a hunger strike in August 2023, partly over medical care. They say that appointments at outside hospitals are delayed or refused, above all for long illnesses.
BIH|M|In Bosnia and Herzegovina prisoners who need a specialist or an expensive test have sometimes gone without. Only one prison, the State Prison, was suitable for people with physical disabilities.
BLR|F|In Belarus prisoners go short of food, drinking water, medicine and warm clothes. Political prisoners get the worst of it. The artist Ales Pushkin, who was 57 and serving five years, died in intensive care in July 2023.
BOL|M|In Bolivia one doctor visits each prison about twice a month. Treatment is free, but there is rarely any medicine to give, and tuberculosis spreads where people sleep packed together.
BRA|M|In Brazil the council that oversees the courts counted 112,000 deaths in prisons between 2017 and 2021. Illness caused 62 per cent of them, and the study said that many deaths recorded as natural came after a long illness that nobody treated.
BTN|F|In Bhutan a man released from Chemgang prison in August 2023, after 29 years, said that prisoners went short of food and got poor medical care.
CAF|F|In the Central African Republic there is too little food and medicine in the prisons, and staff often take what there is.
CHL|M|In Chile human rights groups report poor health care in several prisons, along with old buildings and a poor water supply.
CHN|F|In China the food in detention is often poor and there is too little of it. Many people rely on meals, medicine and warm clothes from relatives, when relatives are allowed to send them.
CIV|M|In Côte d'Ivoire the government says that every prison has a nurse or a doctor day and night. People who work inside say that some have nobody at night, that medicine for diabetes and high blood pressure runs out, and that transfers to hospital are refused because of the paperwork.
CMR|W|In Cameroon several people in Kondengui, the central prison in Yaoundé, caught cholera, and at least three died of it in May 2023. Cholera spreads through dirty water.
COD|F|In the Democratic Republic of Congo the ministry often has no money for prison food or medicine, so prisoners eat what relatives and churches bring. Most prison doctors are not paid and work somewhere else to earn a living.
COG|F|In the Republic of Congo prison meals do not contain enough to live on, and families are allowed to make up the rest. Disease is common and there is very little medical care.
COL|M|In Colombia medicine does not arrive reliably, and it is worst for people held in police stations, which were never meant to keep anybody for long.
CRI|M|In Costa Rica prisoners have slept on worn mattresses on the floor and found it hard to see a doctor.
CUB|M|In Cuba prisoners and their families say that long illnesses are ignored and medicine is withheld. Drinking water is often not available, and many people rely on relatives for food.
CYP|W|In the part of Cyprus run by the Turkish Cypriot authorities the old central prison was dirty and crowded and had no full-time doctor.
CZE|M|In the Czech Republic prisons do not have enough medical staff, and prisoners with physical or mental disabilities are not properly provided for.
DOM|M|In the old prisons of the Dominican Republic illness is the main cause of death. Most people have to buy their own medicine or have relatives bring it.
DZA|M|In Algeria poor medical care, along with beatings, has made some prisons dangerous to live in.
ECU|F|In Ecuador gangs inside the prisons have controlled the food and handed it out as they pleased. Health workers were afraid to go in.
EGY|M|In Egypt detainees have gone on hunger strike to ask for a doctor and for family visits. Many live on food brought from outside or bought at the prison shop at very high prices.
ERI|F|In Eritrea former prisoners describe shortages of food so long that some of them needed hospital treatment. In some places drinking water had to be paid for, and in some military prisons the family had to provide the meals.
ETH|W|In Ethiopia prisoners often go without decent food, drinking water, light and medical care, in buildings that hold far too many people.
FJI|M|In Fiji there are too few beds and too little medical care, and some prisons are not suitable for older people or people with disabilities.
GAB|M|In Gabon prisoners have little access to a doctor and little clean water, and the food is poor.
GBR|M|In the United Kingdom prison health care has been described as poor, and the chief inspector of prisons reported in 2023 on women with very severe mental illness being held in prison.
GEO|M|In Georgia some of the older prisons do not have proper health care, and people with mental illness have been shut for long periods in bare "de-escalation" rooms.
GHA|F|In Ghana people who have not yet been tried are not given food by the authorities. If no relative brings any, prison officers have paid for it themselves.
GIN|F|In Guinea the ministry's own doctor said that most of the deaths in prison in 2022 were due to hunger. One doctor, based in the capital, was responsible for all eight central prisons.
GMB|F|In the Gambia there is not enough food, drinking water or medical care in the prisons.
GNB|F|In Guinea-Bissau people held for trial rely on their families for food. In August 2023 three detention centres served no meals for a week, because the supplier was on strike.
GNQ|F|In Equatorial Guinea the police do not feed the people they hold. Relatives may bring meals twice a day, and the police do not always pass them on.
GRC|M|In Greece European inspectors visited the psychiatric hospital for prisoners at Korydallos. They found run-down, crowded rooms and too few medical staff for 170 patients.
GTM|F|In Guatemala prisoners often have to pay for extra food and have trouble getting clean water. Small children living with their mothers in prison were not given enough to eat, and many were ill.
GUY|W|In Guyana prisoners report dirty conditions and a lack of drinking water.
HND|F|In Honduras prisoners have suffered from hunger and from the lack of medical care, in prisons that hold far more people than they were built for.
HRV|M|In Croatia most prisons have no doctor of their own and hire one by contract. Complaints about health care have been rising.
HTI|F|In Haiti 200 prisoners died between January and September 2023, of hunger and other causes. People with no money and no relatives had nothing to eat. Almost all medical care came from one charity.
HUN|M|In Hungary police officers have been in the room while detainees were examined by a doctor, which makes it hard to say where a bruise came from.
IDN|F|In Indonesia it is widely reported that prisons do not feed people enough, and families bring the rest. Some prisoners have no easy access to clean drinking water.
IND|M|In India food, medical care and sanitation in the prisons are often poor, and not every prison has drinking water for everyone.
IRN|M|In Iran prison officials have refused medical treatment as a punishment, above all to political prisoners and to people who complained.
IRQ|W|In Iraq the Ministry of Justice itself admitted in July 2023 that crowding was spreading disease in the prisons.
ISR|M|In Israel the rules allow the prison service to refuse treatment because of the cost, by the account of Physicians for Human Rights. In September 2023 a civil rights group told the Supreme Court about dozens of people kept for days in police stations without a toilet, proper food or a doctor.
JAM|M|In Jamaica prisoners have gone without medicine that they need, including medicine for HIV, by the account of the United Nations programme on AIDS.
JOR|M|In Jordan every prison has basic medical care, but the staff say that they lack equipment, supplies and colleagues.
JPN|M|In Japan some prisons lack proper medical and mental health care, and some are too cold in winter and too hot in summer. In 2021 a Sri Lankan woman, Wishma Sandamali, fell ill and died in an immigration centre in Nagoya. Nobody was charged.
KAZ|M|In Kazakhstan illnesses often go untreated, or are made worse by the cold, old buildings. Prisoners with HIV and prisoners with disabilities are treated worse than others.
KEN|W|In Kenya some prisons are short of drinking water, and the head of the prison service has said that tuberculosis is a serious problem inside.
KGZ|M|In Kyrgyzstan prisoners say that they cannot get proper treatment or medicine, and the places that hold people before trial lack medical staff.
KHM|W|In Cambodia 11 prisons could not give people clean water, by one group's estimate. Families who bring food or soap often have to pay a bribe to hand it over.
LAO|F|In Laos prisons do not provide enough food and families have to add to it. There is no treatment for serious illness.
LBN|F|In Lebanon the food has been too little and often not fit to eat, Human Rights Watch reported in August 2023.
LBR|F|In Liberia there is too little food and poor medical care in the prisons. Medical staff had been sent to 6 of the 16 prisons, which was an improvement.
LBY|M|In Libya most prisons have no working clinic and no ambulance. Whether a sick person gets to hospital can depend on somebody having a private car.
LKA|W|In Sri Lanka cells made for one person often hold three or four, with too few toilets and no room to lie down. In August 2023 there were 28,551 people in space for 13,241.
LSO|F|In Lesotho the prison food is poor and there is not enough money for clothes for the prisoners.
LTU|M|In Lithuania European inspectors found prison health teams without enough staff or money.
LVA|W|In Latvia prisoners complain of dirty, airless cells with little daylight, and of poor food.
MAR|M|In Morocco local groups say that prisons do not give proper access to a doctor and do not provide for prisoners with disabilities. Women find it hard to see a gynaecologist.
MDA|M|In Moldova the prisons are crowded and dirty, and there is little provision for people with disabilities. A man held in Transnistria, the part the government does not control, was refused treatment and put in a cell with somebody who had tuberculosis.
MDG|F|In Madagascar the state gives each prisoner one meal a day, about 300 grams of cassava. Anything more has to come from the family.
MDV|M|In the Maldives prisoners cannot get to a doctor in time, because hospitals do not give them appointments.
MEX|W|In Mexico 40 migrants died in March 2023 in a fire at a detention centre in Ciudad Juárez. It reportedly began when they burned their mattresses in protest at the crowding and the lack of food and water.
MKD|M|In North Macedonia only 5 of the 11 prisons had a full-time doctor, and some had trouble providing clean water.
MLI|W|In Mali the lack of toilets and washing facilities is the biggest danger to prisoners' health, and some have no drinking water.
MMR|M|In Myanmar poor medical care has contributed to deaths in custody. Prisoners are ill with malaria, tuberculosis and stomach infections made worse by spoiled food.
MNE|M|In Montenegro prisoners wait a long time to see a specialist, and people with an addiction or a mental illness have trouble getting treatment.
MNG|F|In Mongolia United Nations experts reported in July 2023 that prisons were not feeding people properly.
MOZ|M|In Mozambique food, hygiene and medical care are all poor, and when inspectors went round the police cells they had to send some people to hospital.
MRT|W|In Mauritania the toilets in some prisons cannot be used, and prisoners use containers instead. One of them is Dar Naim, the largest prison, which held about three times the number of people it was built for.
MWI|F|In Malawi the prison inspectors keep finding the same things: too little food, too little drinking water and no proper health care.
NAM|F|In Namibia the prisons are acceptable, but the police cells where people wait for trial are not. They are packed, dirty and short of food.
NER|F|In Niger people die in prison regularly, often of infections that spread from one person to the next. Food, water and medicine are short, and families are allowed to bring some.
NGA|M|In Nigeria prisoners die of illnesses that can be treated, such as malaria, tuberculosis and HIV. Only those with money or relatives have enough to eat.
NIC|W|In Nicaragua prisoners have been given dirty water and spoiled food, and many have parasites.
NLD|M|In the Dutch kingdom the worst conditions are in the Caribbean. In March 2023 guards and prisoners on Sint Maarten said that medical care there needed urgent attention, and inspectors found dirty, mouldy cells in Aruba and Curaçao.
NPL|M|In Nepal some detention centres see a health worker only once a week. People have been given dirty, unfiltered water and have slept on the floor.
NZL|M|In New Zealand the groups that watch the prisons say that mental illness is not treated properly, and that people at risk of harming themselves are restrained or kept alone.
PAK|F|In Pakistan prisoners whose families cannot bring food often do not get enough to eat, and paperwork delays getting to a doctor.
PAN|M|In Panama the prison system had one ambulance. It went unused for a second year, because there were no paramedics to go with it.
PER|M|In Peru most prisons offer little medical care, so illnesses are found late. Many prisoners have running water only some of the time.
PHL|M|In the Philippines 758 prisoners were reported dead between January and July 2023, and the prison authorities put most of the deaths down to illness.
PNG|F|In Papua New Guinea prisoners are short of food and say that they are not treated when they are ill.
PRK|F|In North Korea people who have escaped say that deaths from hunger, illness and torture were common in the camps. Those who did not finish their work were given less to eat.
PRT|M|In Portugal some prisons do not give people proper access to health care.
PRY|M|In Paraguay some prisons have no basic medical care, and prisoners have paid bribes to be treated.
PSE|M|In the West Bank and Gaza the prisons lack specialist medical care and facilities for people with disabilities.
ROU|F|In Romania prisoners say that the food is poor and sometimes too little, and hot water is available for only a short time.
RWA|F|In Rwanda the worst reports are about unofficial places of detention, where people get little food, water or medical care.
SAU|M|In Saudi Arabia prisoners have died because treatment was withheld, by the account of human rights groups. One was an academic, Abdulaziz al-Zahrani, who died of cancer after four and a half years in detention.
SDN|F|In Sudan food, clean water and medicine were short in the prisons before the war began in April 2023. Since then people have reportedly been starved in detention centres run by the fighting forces.
SEN|M|In Senegal prisoners report poor food, stifling heat, insects and little access to a doctor.
SLE|M|In Sierra Leone inspectors found too little medical care in several prisons, and some people did not have enough drinking water.
SLV|F|In El Salvador people released from two prisons said that a day's food was two tortillas, a spoonful of beans and a glass of water. Human rights groups had counted more than 70 deaths in custody by August 2023.
SOM|M|In Somalia the family of a prisoner usually has to pay for medical treatment. Somebody without a family or a clan to help gets very little.
SSD|M|In South Sudan crowding and the lack of medical care have led to illness and death in the prisons.
SUR|M|In Suriname lawyers have said several times that their clients were refused medical care in detention.
SVK|W|In Slovakia prisoners in some places complain of dirty conditions, and the ombudsperson found police cells that were badly equipped and far too hot.
SWZ|M|In Eswatini prison clinics are short of equipment and supplies, and the food is poor.
SYR|M|Under the government that fell in December 2024, prisoners in Syria with diabetes, asthma or cancer were refused treatment, and many died in the cells. This report is from 2023, and the map has not found a worldwide survey of the prisons there since.
TCD|M|In Chad the law says that a doctor should visit every prison three times a week. Often that is not allowed, and the few prisons that have a doctor are short of medicine.
TGO|W|In Togo people held in the main prison in Lomé say that they have no drinking water, and that disease is widespread.
THA|M|In Thailand medical care is poor in many prisons. A woman jailed in June 2023 could not get her medicine for bipolar disorder and was taken to hospital in August, after losing a tenth of her weight.
TJK|F|In Tajikistan almost all prisoners need food from relatives to survive. One man wrote of about 60 people in a single cell, with water not fit to drink.
TKM|M|In Turkmenistan an opposition news site reported in October 2023 that about 50 patients at a prison hospital were being treated in the open air, because they could not pay for a bed indoors.
TLS|M|In Timor-Leste medical care is poor, and one of the prisons, Gleno, runs short of water in the dry season.
TTO|W|In Trinidad and Tobago the men's prisons are packed, with poor light, little fresh air and poor sanitation.
TUN|M|In Tunisia medical care in prison is poor, and very few prisons have an ambulance.
TUR|M|In Türkiye prison governors, and not doctors, have often decided whether somebody may go to hospital. There are too few doctors, and some have refused to write down injuries for fear of trouble.
TZA|M|In Tanzania prison clinics can treat only simple things. Families have to bring medicine or pay for it, and some people said that they got no food except what relatives brought.
UGA|F|In Uganda prisoners do not get enough food, and the crowding makes sexual abuse easier.
UKR|M|In Ukraine prisoners lack proper medical care and decent food. In September 2023 a prisoner in Kyiv, Mykyta Mezentsev, died of cancer after repeated requests for specialist treatment.
URY|M|In Uruguay a United Nations expert and the national inspectors both reported poor medical care, in emergencies as well. There was no proper help for mental illness or addiction.
UZB|W|In Uzbekistan drinking water is scarce in the prisons of several regions, medical care is very poor and the cells are cold in winter.
VEN|F|In Venezuela a group that tracks the prisons counted 29 deaths between January and July 2023 and put most of them down to illness. Many prisoners showed signs of severe hunger. Guards stole food that families had bought.
VNM|M|In Vietnam prisoners describe unclean food, little drinking water and summer heat. Officials often delay or refuse requests to be treated outside the prison.
XKX|M|In Kosovo prisoners with a mental illness are not treated properly, and Dubrava prison is hard to live in for people with disabilities.
YEM|M|In Yemen an association of prisoners' mothers has recorded paralysis, lost sight and death after illnesses that nobody treated. Security officers often ignored court orders to take people to a doctor.
ZAF|M|In South Africa tuberculosis is common in the prisons and there are too few doctors. Inspectors counted 40 deaths that were not natural in three months of 2023.
ZMB|W|In Zambia prisoners are short of food and drinking water, and there are frequent outbreaks of disease.
ZWE|F|In Zimbabwe prisoners depend on relatives for a proper diet. Children under four living with their mothers in prison got no food of their own and shared their mother's.
''')
HEALTH_OK = 'DEU EST FIN ISL LIE LUX MUS NOR BWA POL SVN SRB'.split()

# cut off after arrest
INCOM = parse('''
AFG||In Afghanistan United Nations monitors found in 2023 that people held by the Taliban were regularly refused a lawyer and any way of asking a court whether the arrest was lawful.
ALB||In Albania the ombudsperson found that police had questioned people without a lawyer in the room, although the law promises one.
ARE||In the United Arab Emirates an investigation usually takes up to three months. During that time people are often held without anyone outside knowing where they are, and some were kept from lawyers and family with no end date.
AZE||In Azerbaijan the law promises a lawyer from the moment of arrest. In practice police often keep the lawyer out, in political cases and in ordinary ones.
BDI||In Burundi some suspects are held with no contact with the outside, and people who cannot pay a lawyer rarely see one.
BFA||In Burkina Faso people are often held for weeks or months without a lawyer.
CAF||In the Central African Republic suspects are often held with no contact with anyone outside.
CHE||In Switzerland the police can refuse you a lawyer when you are arrested and first questioned, although you may choose one before you are charged.
CHN||In China the police may hold somebody for up to six months with no contact with the outside, if the case is said to be about national security, terrorism or major bribery.
CIV||In Côte d'Ivoire most people can see a lawyer, but in cases about national security the authorities have sometimes kept lawyers and family away.
CMR||In Cameroon the law forbids holding people in secret. It still happens, mostly to people accused of supporting the separatists in the two English-speaking regions.
COD||In the Democratic Republic of Congo the intelligence service, the army and the presidential guard have held people in places that are not official prisons, and refused to admit it.
COG||In the Republic of Congo there are reports of people arrested in secret, without a judge's order, and held with no contact with the outside.
CRI||In Costa Rica a judge can allow a suspect to be held for 48 hours without contact with the outside, and in special cases for 10 days.
CUB||In Cuba people have been held for longer than the law allows without being told why, and without being allowed to call a relative or a lawyer.
ERI||In Eritrea holding people with no contact with the outside is widespread. Anyone held over national security gets no lawyer at all.
ESP||In Spain a judge can order up to 10 days without contact with the outside. Terrorism suspects held like this get a lawyer and a doctor, but they may not choose them.
ETH||In Ethiopia some suspects are held with no contact with anyone outside.
GBR||In the United Kingdom everyone who is arrested has the right to a lawyer, but a senior police officer can hold somebody without outside contact in serious cases such as terrorism.
GEO||In Georgia the public defender has reported problems with letting arrested people see a lawyer quickly and with telling their families.
GIN||In Guinea relatives have been kept out until they paid the guards a bribe.
GNQ||In Equatorial Guinea the law forbids holding people in secret. Police chiefs ignore it, above all when the person belongs to the opposition or a civic group.
GUY||In Guyana people do not always get the quick access to a lawyer that the law promises. In one case a woman was held for more than 72 hours without being allowed to speak to hers.
HTI||In Haiti many people in jail have never spoken to a lawyer, seen a judge or been given a date.
IRN||In Iran people have been held for days or weeks without being able to tell anyone where they were, and the authorities often refuse them a lawyer during that time.
IRQ||In Iraq the authorities often do not tell a family about an arrest or where the person is. Many people do not meet their lawyer until the day of the trial.
ITA||In Italy access to a lawyer can be delayed for up to five days in exceptional cases, such as organised crime.
JAM||In Jamaica there are reports of people held without seeing a lawyer and without being able to tell their families.
JOR||In Jordan suspects have been held for up to a week with no contact with the outside. Many say that they did not get a lawyer in time.
KGZ||In Kyrgyzstan the law gives you a lawyer at once. In some cases the first meeting was at the trial.
KWT||In Kuwait people accused over state security are regularly kept from their lawyers before hearings, and may not telephone their families.
LAO||In Laos an activist, Savang Phaleuth, was held from April to June 2023 with no contact with the outside, after coming home from Thailand to see his family.
LBY||In Libya both the authorities and armed groups hold people for long periods with no contact with the outside.
LKA||In Sri Lanka police have sometimes held people in secret. Lawyers need permission to meet a client, and police officers often stay in the room.
MAR||In Morocco the law lets the police keep you from a lawyer and your family for the first 24 hours, and for the first 96 hours in a terrorism case.
MDG||In Madagascar some suspects are held with no contact with the outside.
MEX||In Mexico people complain that the police held them alone for several days and did not let them call a lawyer or a relative.
MLT||In Malta the police can delay your lawyer for up to 36 hours if they believe that the meeting would harm the case.
MMR||In Myanmar it is common for people to be held in secret. Even when the prison is known, lawyers and families are regularly turned away.
MYS||In Malaysia the police have to tell you that you can call a relative and a lawyer. They often refuse it all the same, and ask their questions with no lawyer there.
NGA||In Nigeria the authorities have at times held people for long periods with no contact with the outside, although the law promises a judge within 48 hours.
NIC||In Nicaragua the police regularly hold political prisoners in secret, often in cells in the capital, even if they were arrested in another part of the country.
NPL||In Nepal police have held people for longer than the 24 hours allowed, without recording it, and in some cases without a lawyer, food or medicine.
PER||In Peru the police can hold a terrorism suspect for 10 days with no contact with the outside.
PRK||In North Korea nothing in practice stops the state from holding people in secret. There is no information on whether anyone sees a lawyer.
RWA||In Rwanda security officers have sometimes held people in secret and threatened them over what they said or whom they met.
SAU||In Saudi Arabia a suspect can be held for up to 12 months without a lawyer while the case is investigated, if a prosecutor agrees.
SDN||In Sudan people arrested for protesting against the 2021 military takeover were regularly kept from their families and from lawyers.
SLV||In El Salvador hearings have been held by video for hundreds of people at once, often with one defence lawyer who could not speak to them during it.
SSD||In South Sudan the police regularly hold people for long periods with no charge, no lawyer and no visitors.
SVK||In Slovakia police do not always tell people straight away that they can have a lawyer, or that it can be free.
SWE||In Sweden suspects are often held for longer than the law allows with no contact with the outside. European inspectors also found that access to a lawyer was sometimes delayed.
SYR||Under the government that fell in December 2024, people in Syria disappeared into the branches of the security services for months or years, and families were told nothing. The report this rests on is for 2023.
TCD||In Chad people arrested over protests against the government have been kept from lawyers, and some were held with no contact with the outside.
THA||In Thailand police have sometimes questioned people without a lawyer, by the account of lawyers and human rights groups. Emergency rules in the far south give no promise of quick contact with one.
TKM||In Turkmenistan people are held in secret, and many do not know that the law entitles them to a lawyer.
TUN||In Tunisia terrorism suspects can be held for the first 48 hours without a lawyer.
TUR||In Türkiye a judge can keep your lawyer away for the first 24 hours.
TZA||In Tanzania the police often do not tell people that they may call a lawyer or a relative.
UGA||In Uganda the security forces often hold members of the opposition with no contact with the outside.
UKR||In Ukraine the United Nations recorded 65 cases in which the security forces allegedly held people in secret, for anything from a few hours to four and a half months.
UZB||In Uzbekistan defence lawyers have been threatened and struck off, so it is hard to find one who will take a political case.
VEN||In Venezuela political prisoners have been held for 10 days with no contact with the outside, by their families' account.
VNM||In Vietnam bloggers and activists are often held for long periods with no contact with the outside. The police use paperwork to keep lawyers away.
YEM||In Yemen long detention with no contact with the outside is common, although the law forbids it.
ZMB||In Zambia most people who are arrested do not get to see a lawyer quickly.
ZWE||In Zimbabwe members of the opposition, activists and journalists have had little or no access to a lawyer after arrest.
''')
INCOM_OK = 'ARG BEL BRA BWA BTN BGR CAN COL DEU EST FIN FRA HRV LTU LUX LSO MAC MKD MNE NAM NOR NZL SVN SWZ TTO URY XKX'.split()

ADMIN = parse('''
ARE||In the United Arab Emirates somebody held over state security can be kept for up to 106 days without a charge.
AGO||In Angola you can be held for up to four months without a charge, and up to six if the case is called complex.
AUS||In Australia some laws on terrorism let the police hold a person for up to 14 days without a charge, and without asking them any questions.
CMR||In Cameroon a governor, who is not a judge, can order somebody held without a charge for 15 days, and can renew it.
CUB||In Cuba a rule on "extraordinary circumstances" lets the authorities hold a person with no charge and no end date.
CHN||In China the police can lock people up for long periods without an arrest or a charge. Communist Party investigators have their own system, called liuzhi, in which people are held in secret and cannot appeal.
FJI||In Fiji a minister can order up to 14 days of detention without a charge, under the public order law.
GBR||In the United Kingdom the police can hold a terrorism suspect for up to 14 days without a charge.
GEO||In Georgia somebody can be locked up for up to 15 days for a minor public order offence, with a weak right to a defence and no real appeal.
IND||In India the National Security Act lets the state hold a person for up to a year without charge or trial. In Jammu and Kashmir another law allows two years, with no visits from family.
IRL||In Ireland somebody suspected of drug trafficking can be held for up to seven days without a charge, if a judge agrees.
IRN||In Iran people are often held for long periods with no charge and no trial.
IRQ||In Iraq people picked up in security sweeps are often held for long periods with no charge, and sometimes with no record of it.
JOR||In Jordan a governor can order people held without a court. Human rights groups say that it is used for political reasons, and when a judge would otherwise have let somebody go.
LBY||In Libya the law lets the government hold a person for two months because of what they did before or whom they know. Armed groups hold most of their prisoners with no charge at all.
MMR||In Myanmar the law lets the authorities hold anyone, with no charge and no trial, if they believe that the person might act against the security of the state.
NPL||In Nepal the government can hold somebody for up to 12 months without a charge, and the courts have no real say in it.
NER||In Niger a terrorism suspect can be held for 15 days without a charge, and for another 15 after that.
PAK||In Pakistan the army can hold civilians in camps in the north-west with no charge and no end date. In those cases the word of one soldier can be enough to convict.
PHL||In the Philippines a terrorism suspect can be arrested without a warrant and held for up to 24 days without a charge.
POL||In Poland a terrorism suspect can be held for up to 14 days without a charge.
PSE||Under Israeli military law, Palestinians from the West Bank and Gaza can be held with no charge, no trial and no end date. This is called administrative detention, and thousands were held in this way in 2023.
RWA||In Rwanda people are held for weeks or months in "transit centres" without a charge, before being moved on or released.
SGP||In Singapore two laws let the government hold a person without trial, to protect public order or security.
SDN||In Sudan hundreds of people were held without a charge after the military takeover of October 2021, among them politicians and activists.
SSD||In South Sudan the law allows 24 hours without a charge, and people are regularly held for far longer.
TCD||In Chad people suspected of a crime are often held for long periods without a charge.
THA||In Thailand emergency rules in the far south allow 30 days without a charge, in places that are not official jails.
TTO||In Trinidad and Tobago the minister of national security can order somebody held to protect public order.
TUN||In Tunisia a terrorism suspect can be held for 15 days without a charge.
TZA||In Tanzania a regional or district commissioner, who is not a judge, can have somebody locked up for 48 hours without a charge.
UGA||In Uganda the law says that a suspect must be in court within 48 hours, and many are held for longer without a charge.
YEM||In Yemen people are commonly held for long periods with no charge, by all sides in the war.
''')

SOLI = parse('''
ARM||In Armenia a prisoner who died by suicide in 2023 had been alone in a cell for more than two months, reportedly after asking for it. Prison inspectors blamed the gang rules inside.
BDI||In Burundi there are reports of people being kept alone for long periods.
BHR||In Bahrain prisoners at Jaw went on a hunger strike in August 2023, partly over being kept alone for long periods as a punishment. Afterwards the ministry agreed to most of what they asked.
BLR||In Belarus one political prisoner spent more than 80 days alone, and was not allowed to go outside or to take a shower.
CAN||In Canada federal prisons have kept people alone for more than 15 days in a row.
CUB||In Cuba prisoners say that being kept alone is a common punishment for breaking a rule or criticising the government, and that it can go on for a long time.
EGY||In Egypt human rights groups report people being kept alone for long periods, without exercise or daylight.
GAB||In Gabon some prisoners have been kept alone for several months, without exercise or a shower.
GEO||In Georgia the public defender said that bare isolation rooms and punishment cells were used to punish people, and called that cruel and degrading.
GNQ||In Equatorial Guinea people have been left alone in a cell for long periods.
JOR||In Jordan people in several places of detention have complained of being kept alone.
MNG||In Mongolia United Nations experts reported that people serving life had been kept alone for 15 years.
NIC||In Nicaragua at least six people arrested over the protests of 2018 or the arrests of 2021 were kept alone in maximum security cells, some of them for months.
NZL||In New Zealand the groups that watch the prisons say that keeping people alone is overused, above all for people at risk of harming themselves.
PAK||In Pakistan many people accused of insulting religion are kept alone for long periods, some for more than a year.
SGP||In Singapore a prisoner who breaks a rule can be kept alone for up to 30 days, and can also be caned.
SWE||In Sweden there are cases of people being kept apart from everyone for long periods. Newspapers reported in November 2022 that more children were being isolated for longer than the three months allowed.
VNM||In Vietnam the usual stay alone in a punishment cell is three months.
''')

SEX = parse('''
AZE||In Azerbaijan people arrested in 2023, a journalist among them, said that police had threatened them with rape.
BGD||In Bangladesh rape has been reported among the methods used by the security forces on people in custody.
BLR||In Belarus there are reports of rape and sexual abuse by the security forces, often aimed at people thought to be gay or transgender.
BOL||In Bolivia women in prison face sexual assault regularly, and some are made to pay to avoid it. Groups that work inside have reported rape by guards.
BRA||In Brazil a guard at a youth detention centre in Rio de Janeiro was sentenced in February 2023 to 43 years for raping two teenage girls held there.
CAF||In the Central African Republic the United Nations reported that prisoners, some of them children, were raped by other prisoners, and that nobody was punished.
CHL||In Chile a court gave a prison guard six years in April 2023 for sexually abusing a woman he was taking from court to jail.
CHN||In China former detainees have described rape, along with electric shocks and beatings.
CIV||In Côte d'Ivoire human rights groups have reported that people were sexually exploited in the prisons.
COD||In the Democratic Republic of Congo the security forces have raped people they were holding, and rape between prisoners is common in the packed prisons.
COL||In Colombia an umbrella group for human rights organisations reported many cases of sexual violence by guards and by prisoners.
CUB||In Cuba prisoners have been threatened with sexual abuse, by officials or by other prisoners encouraged by guards.
DZA||In Algeria a former soldier, Mohamed Benhalima, told his trial that he had been sexually abused in prison.
ECU||In Ecuador five police officers were charged in 2023 with raping a person held at a police post in Guayaquil. The same year male prisoners got into the women's wing at Quevedo, attacked and raped women there, and were reportedly helped by staff.
EGY||In Egypt human rights groups say that sexual assault is used by police and prison guards as part of questioning.
GNQ||In Equatorial Guinea police have raped transgender women and lesbians in their cells.
GTM||In Guatemala women in prison face sexual abuse, and gay and transgender prisoners are often assaulted by others.
IND||In India police officers have been accused of raping people in their custody, and the national human rights commission has taken up cases.
IRN||In Iran rape, and the threat of raping a relative, are among the methods of torture reported from the prisons.
ISR||In Israel human rights groups reported sexual violence against Palestinian detainees in 2023.
JAM||In Jamaica the body that investigates the security forces had at least one report of sexual assault by a prison officer in 2023.
LBR||In Liberia an anti-drug commander was suspended in February 2023, accused of sexually assaulting a girl of 16.
LBY||In Libya women have been forced into prostitution in places of detention. The United Nations mission described it as a form of sexual slavery.
LSO||In Lesotho rape between prisoners has been reported, along with other violence.
LTU||In Lithuania European inspectors heard many credible accounts of prisoners beating and sexually abusing other prisoners.
MEX||In Mexico women have accused the police and the army of sexual torture during arrest. A court for the whole region ordered the country to keep track of such cases.
MMR||In Myanmar women in custody have been sexually abused, and those who reported it were abused again or threatened with being sued.
MNG||In Mongolia the police said that they were investigating nine complaints of rape by public officials in 2023.
NLD||In the Netherlands inspectors reported in May 2023 on sexual misconduct by staff in the women's prison at Utrecht, and newspapers reported it at others.
PHL||In the Philippines five police officers in Cebu were charged in 2023 with raping a woman whom they had detained illegally.
PRK||In North Korea a witness told the United Nations of guards raping women in detention. When the witness tried to report it, the guards beat them.
PSE||In the West Bank and Gaza some children held by Israeli forces told a children's rights group that they had been sexually abused, and most said that they had been strip searched.
SDN||In Sudan people held in detention centres by the fighting forces were reportedly raped and starved.
SSD||In South Sudan former detainees describe rape along with beatings and electric shocks.
SYR||Under the government that fell in December 2024, rape was widely used in Syria against men, women and children in detention, United Nations investigators found.
TJK||In Tajikistan a father said that police had threatened to rape his son, who was 16, if he did not confess to a theft.
TZA||In Tanzania women prisoners have reported sexual harassment and beatings by staff.
UGA||In Uganda police have forced people arrested for being gay to undergo anal examinations, which doctors say prove nothing.
UKR||In Ukraine prisoners have reported sexual violence by staff and by prisoners whom the staff use as helpers.
UZB||In Uzbekistan former prisoners have described rape and beatings by guards and by other prisoners. Devout Muslims were singled out.
VEN||In Venezuela women in prison have often been forced into sex in return for food or water.
ZAF||In South Africa rape between prisoners is common, and the inspectors had 10 complaints of sexual assault in three months of 2023.
ZWE||In Zimbabwe women prisoners have reported violence and sexual abuse.
''')

DEAD = parse('''
AFG||In Afghanistan at least 120 prisoners died of the cold in January 2023, by the Taliban's own account.
BEN||In Benin prisoners have died from a lack of medical care and from a lack of air in packed cells.
BGD||In Bangladesh the group Ain o Salish Kendra counted 77 deaths in the jails between January and September 2023. Of those people, 42 had not been convicted.
CMR||In Cameroon at least three people died of cholera in the main prison of the capital in May 2023.
CUB||In Cuba prisoners are reported to have died after officials ignored long illnesses.
ERI||In Eritrea people are reported to have died in detention from harsh conditions, lack of medical care and violence by guards. Nobody independent is allowed in to count them.
GAB||In Gabon the group SOS Prisonniers counted four deaths in the first part of 2023 caused by the lack of medical care.
GIN||In Guinea nearly half of all the prison deaths of 2022 happened in one prison, at Nzérékoré. The ministry's own doctor said that most were due to hunger.
HTI||In Haiti 200 prisoners died between January and 11 September 2023, by the prison service's own count, of hunger and other causes.
IRN||In Iran deaths in custody are reported often, and in most cases the authorities do not carry out a proper investigation.
LBY||In Libya a man of 72 died in Mitiga prison in February 2023 after six years inside, and a local group said that his illness had been deliberately left untreated.
MMR||In Myanmar poor medical care has contributed to deaths in custody, and the military gives out no figures.
NER||In Niger people die in prison regularly, often of infections that spread in the cells.
NGA||In Nigeria prisoners have died of tuberculosis, malaria and HIV, which can all be treated. Sick people are kept in with everyone else because there is nowhere to separate them.
PRK||In North Korea United Nations investigators spoke of an extremely high rate of deaths in custody, from hunger, disease, forced work and executions.
PSE||In the West Bank and Gaza people have died in the custody of the Palestinian Authority and of Hamas with little done about it. Six Palestinians died in Israeli custody in the last three months of 2023.
SAU||In Saudi Arabia human rights groups have recorded prisoners who died because treatment was withheld.
SDN||In Sudan dozens of people are reported to have died in detention centres since the war began in April 2023.
SSD||In South Sudan crowding and poor medical care have led to deaths in the prisons.
SYR||Under the government that fell in December 2024, detainees in Syria reported hundreds of deaths in the custody of the security services, from torture and from illness.
VEN||In Venezuela a group that tracks the prisons counted 29 deaths between January and July 2023, and put 59 per cent of them down to poor health.
VNM||In Vietnam there are reports of people dying in prison, or soon after release, because of the conditions and the lack of medical care.
YEM||In Yemen the mothers of people who were taken have recorded deaths in detention from illnesses that nobody treated.
''')

LABOUR = parse('''
CAF||In the Central African Republic a judge can sentence somebody to forced labour as well as to prison.
CUB||In Cuba prisoners are made to work, often on farms, with too little food and water, and in some cases without any link to their sentence.
JOR||In Jordan the law still gives prison with hard labour for serious crimes.
LBN||In Lebanon the law still gives hard labour as a punishment for serious crimes.
MDG||In Madagascar courts still give sentences of hard labour.
MRT||In Mauritania the law still gives forced labour as a punishment.
MWI||In Malawi the law still gives prison with hard labour.
PRK||In North Korea forced work runs through the whole prison system. People who did not finish their daily amount were beaten and given less food.
SYR||In Syria the law gives prison with hard labour for serious crimes, and it did so for publishing "false news".
TCD||In Chad prison officials have made prisoners work on private projects that had nothing to do with their sentence, and groups there say that it is common.
''')

CIVMIL = parse('''
CHE||In Switzerland a civilian accused of giving away military secrets can be tried by a military court.
CMR||In Cameroon military courts have been used against civilians and political opponents, without the protection that an ordinary court would give them.
COD||In the Democratic Republic of Congo a civilian can be tried by a military court if the case involves a gun.
CUB||In Cuba a military court can try a civilian if anyone else in the same case is or was a soldier or a police officer.
EGY||In Egypt the constitution says that civilians may not be tried by the army, and then lists the exceptions: crimes said to be linked to the military.
GNQ||In Equatorial Guinea a military court can try any civilian who disobeyed an officer. The defence may not question the person making the accusation.
LBN||In Lebanon the military court tries civilians accused of spying, treason, having a weapon or avoiding military service.
SOM||In Somalia military courts try some civilians, mostly in terrorism cases, on the strength of an emergency order from 2011.
TUN||In Tunisia a civilian can be tried by a military court for insulting the president, who is also head of the armed forces. Six civilian cases were sent there in 2021 and one in 2023.
UGA||In Uganda military courts could try a civilian for having a gun, or for helping a soldier commit a crime. Many were refused a public hearing, a lawyer of their choice and an appeal to an ordinary court.
''')

# judgments without the accused. C = Council of Europe survey, S = State Department
ABSENT = parse('''
AFG|S|In Afghanistan people have been refused the right to be at their own trial, along with almost everything else that makes a trial fair.
BLR|S|In Belarus people who have left the country are tried without being there. In February 2023 a court in Minsk convicted a former ambassador who had joined the opposition abroad.
CIV|S|In Côte d'Ivoire a court can go ahead without you if it decides that you have no good excuse for being away, and courts sometimes do.
DZA|S|In Algeria you can be tried without being there if you do not answer a summons.
GNQ|S|In Equatorial Guinea a military court can try you without you being there.
JOR|S|In Jordan courts sometimes try people who are not there.
KHM|S|In Cambodia the law lets a court convict somebody who is not there, and at times there was no lawyer for them either.
KWT|S|In Kuwait a student living abroad, Salman al-Khalidi, was sentenced in his absence several times over things he wrote on Twitter. One sentence was five years with hard labour.
MAR|S|In Morocco a journalist who had given evidence for a colleague left the country and was then tried without being there.
MMR|S|In Myanmar at least 119 people had been sentenced without being there since the military takeover. Of those, 43 were sentenced to death.
NIC|S|In Nicaragua political defendants have often been refused the right to be at their own trial.
NPL|S|In Nepal courts have sometimes refused people the right to be at their own trial.
SYR|S|Under the government that fell in December 2024, United Nations investigators found that people in Syria had been sentenced to death without being there and without a lawyer.
TCD|S|In Chad there are cases in which people were not allowed to be at their own trial.
VEN|S|In Venezuela the law allows trials without the accused in some cases. Opponents say that the constitution forbids them.
ALB|C|In Albania a court can convict somebody who is not there. If they are later sent back from abroad they are supposed to be able to ask for a new trial.
BEL|C|In Belgium judgments without the accused are very common, by the government's own account. Many suspects are released after four to six months and do not come back for the trial.
HRV|C|In Croatia a person on the run can be tried without being there if there are strong reasons and no other country will send them back.
CZE|C|In the Czech Republic somebody who is abroad or in hiding can be tried and sentenced without being there. They must have a lawyer.
FRA|C|In France a court can sentence you without you being there. You can usually ask for a new trial once you learn about it, if you do so in time.
GEO|C|In Georgia somebody who is avoiding the court can be tried without being there, as long as a lawyer is.
GRC|C|In Greece you can be tried without being there for a less serious crime. For a serious one the trial has to wait for you.
HUN|C|In Hungary a court can try and sentence somebody who cannot be found.
ITA|C|In Italy the accused does not have to be at the trial, and trials without them are an ordinary event.
LVA|C|In Latvia a court can decide a less serious case without you if you do not turn up, as long as a lawyer is there.
MDA|C|In Moldova somebody can be convicted without being there. If another country sends them back they have six months to ask for a new trial.
MCO|C|In Monaco anyone who does not come to court on the day in the summons is tried without being there.
MNE|C|In Montenegro somebody on the run can be tried without being there. If they are found, the trial has to be held again.
NLD|C|In the Netherlands you can be convicted without being there. Once that judgment is final there is no way to get a new trial.
ROU|C|In Romania you can be convicted without being there if you were properly summoned.
RUS|C|In Russia somebody who is abroad or cannot be found can be tried without being there.
SRB|C|In Serbia somebody on the run can be tried without being there.
SVK|C|In Slovakia somebody who is abroad or in hiding can be tried without being there.
CHE|C|In Switzerland you can be tried without being there if you were summoned, had a chance earlier to answer the accusation, and the evidence is strong enough.
GBR|C|In England and Wales a court can try and convict you without you being there.
''')
ABSENT_OK = {**{k: 'C' for k in 'AUT BIH CYP DEU FIN IRL MLT'.split()}, **{k: 'S' for k in 'BEN BFA MDG'.split()}}

# being poor or homeless as a crime, Africa only: first the countries where the 2018 table quotes the law
VAGR = parse('''
DZA||In Algeria somebody with no fixed home and no income, who could work and cannot show that they looked for it, can be given one to six months in prison.
MAR||In Morocco somebody with no fixed home and no income, who could work and cannot show that they looked for it, can be given one to six months in prison.
MRT||In Mauritania somebody with no home, no income and no regular work can be given three to six months in prison, and can then be banned from an area for five to ten years.
CMR||In Cameroon anyone found in a public place who cannot show a fixed address or a way of earning a living can be given six months to two years in prison.
TCD||In Chad having no fixed home, no income and no regular trade can mean 15 days to six months in prison.
COD||In the Democratic Republic of Congo a decree from 1896, when the country belonged to the king of Belgium, was still in force. It lets a court hand somebody who begs or has no home to the state for up to seven years.
COG||In the Republic of Congo having no home, no income and no regular work can mean six months in prison, and years under police supervision afterwards.
COM||In the Comoros having no home, no income and no regular work can mean three to six months in prison.
MDG||In Madagascar having no home, no income and no regular work can mean three to six months in prison.
NER||In Niger having no home, no income and no regular work can mean three to six months in prison.
SEN||In Senegal having no home, no income and no regular work can mean one to three months in prison.
ERI||In Eritrea somebody with no fixed home, who begs or refuses work they could do, can be given up to six months in prison.
ETH||In Ethiopia somebody with no home and no income, who is said to live an idle life and be a threat to security, can be given forced work or up to six months in prison.
NGA||In Nigeria a suspect with no visible income who cannot "give a good account" of themselves can be jailed for three months as a "rogue and vagabond", and for a year the next time.
SLE||In Sierra Leone somebody found sleeping or hanging about outside, with no visible income, can be jailed for up to a month as an "idle and disorderly person".
SYC||In Seychelles a suspect with no visible income who cannot "give a good account" of themselves can be jailed for three months as a "rogue and vagabond", and for a year the next time.
TZA||In Tanzania a suspect with no visible income who cannot "give a good account" of themselves can be jailed for three months as a "rogue and vagabond", and for a year the next time.
ZMB||In Zambia a suspect with no visible income who cannot "give a good account" of themselves can be jailed for three months as a "rogue and vagabond", and for a year the next time.
BWA||In Botswana a suspect with no visible income who cannot "give a good account" of themselves can be jailed for up to three months as a "rogue and vagabond", and for up to a year the next time.
MUS||In Mauritius somebody found sleeping in an empty building or a field, with no visible income, can be fined up to 50,000 rupees and jailed for up to a year.
NAM||In Namibia a law from 1920 lets a court jail somebody for up to three months for wandering about with no visible income. It allows for hard labour, a reduced diet and being kept alone.
SSD||In South Sudan somebody with no settled home and no visible income, who cannot explain themselves, can be jailed for up to a month.
LBY||In Libya the penal code has no crime of vagrancy, but it forbids begging.
TUN||In Tunisia the penal code has no crime of vagrancy, but it forbids begging.
''')
VAGR_OK = 'EGY CPV GNB LBR BDI CAF GNQ STP DJI SOM SDN LSO GHA KEN MOZ ZAF SWZ ZWE'.split()

# SPACE I 2025, table 14: people held under security measures or preventive detention as dangerous offenders, 31 January 2025, and the share of all prisoners
AFTER = {'AUT': (1529, 15.8), 'BEL': (1023, 8.1), 'CZE': (11, .1), 'DNK': (96, 2.3), 'DEU': (617, 1.1), 'ITA': (287, .5), 'POL': (73, .1), 'PRT': (109, .9), 'ESP': (529, .9), 'CHE': (128, 1.8), 'TUR': (861, .2)}

# Amnesty International, Death Sentences and Executions 2025: people known to be under sentence of death at the end of 2025. The second value says whether the figure is a minimum.
ROW = {'BRB': (1, 0), 'GRD': (1, 0), 'GUY': (24, 0), 'VCT': (1, 0), 'TTO': (38, 0), 'BGD': (2000, 1), 'IND': (574, 0), 'IDN': (500, 0), 'JPN': (110, 0), 'MYS': (97, 0), 'MDV': (20, 0), 'PAK': (3221, 0), 'SGP': (30, 1), 'KOR': (57, 0), 'LKA': (826, 0), 'TWN': (42, 0),
       'THA': (429, 0), 'VNM': (1200, 1), 'BLR': (1, 1), 'DZA': (273, 1), 'BHR': (26, 0), 'IRQ': (8000, 1), 'JOR': (200, 1), 'LBN': (57, 0), 'MAR': (63, 0), 'SAU': (98, 1), 'TUN': (165, 1), 'BWA': (14, 1), 'COM': (14, 0), 'SWZ': (1, 0), 'GMB': (18, 1), 'GHA': (91, 1), 'KEN': (119, 0),
       'LBR': (11, 0), 'MRT': (181, 1), 'NER': (30, 1), 'NGA': (3833, 1), 'SSD': (220, 1), 'SDN': (117, 1), 'TZA': (711, 1), 'UGA': (104, 1)}
ROWPLUS = 'AFG BRN CHN LAO MMR PRK EGY IRN KWT LBY OMN QAT SYR ARE YEM CMR COD ETH MWI MLI SOM'.split()      # more than one, number unknown
ROW0 = 'ATG BHS BLZ BRA CHL CUB DMA SLV GTM JAM PER KNA LCA TON RUS TJK ISR BFA GNQ ERI LSO ZWE'.split()
ROWX = {
 'JPN': ' They are kept alone for years. Nobody tells them the date, and the family is told only afterwards. The government says that this spares them the worry.',
 'TTO': ' Of those, 20 had been waiting for more than five years. Courts there treat a wait that long as too cruel for the execution to go ahead.',
 'IND': ' That was the highest number since 2016.', 'THA': ' About three quarters of them were convicted of drug offences. Of the 53 women, all but one were.', 'MYS': ' Fifty of them had no appeals left.',
 'IDN': ' Of the 68 people sentenced to death in 2025, 56 were convicted of drug offences. A bill before parliament would have them wait ten years on probation before a decision.',
 'VNM': ' The true figure is a state secret.', 'GRD': ' The sentence cannot be carried out, because courts there do not allow an execution after five years.', 'VCT': ' The sentence cannot be carried out, because courts there do not allow an execution after five years.'}

# no release before trial for a whole class of crimes (State Department, arrest section)
NOBAIL = parse('''
BWA||In Botswana a person charged with murder has to wait for the trial in prison, whatever the evidence.
COL||In Colombia bail is generally not available for serious charges such as murder, rebellion or drug trafficking.
ETH||In Ethiopia nobody charged with murder, treason or corruption can get bail.
GUY||In Guyana bail is generally not available if the charge is drug trafficking, or a crime that carries the death penalty.
KAZ||In Kazakhstan bail is not available for serious crimes, organised crime, terrorism or "extremism".
PHL||In the Philippines there is no right to bail if the charge carries life in prison.
SDN||In Sudan there is no bail if the charge carries life in prison or the death penalty.
SWZ||In Eswatini suspects can ask for bail the first time they see a judge, except in serious cases such as murder or rape.
VEN||In Venezuela people charged with certain crimes cannot be released on bail.
ZMB||In Zambia there is no bail if the charge is murder, armed robbery, a drug offence, spying or treason.
''')

# prisoners who are disabled, old or transgender
NEEDS = parse('''
BEN||In Benin the prisons do nothing for people with disabilities, mental disabilities included.
BFA||In Burkina Faso there is nothing in the prisons for people with disabilities. They depend on other prisoners to help them.
BIH||In Bosnia and Herzegovina only one prison, the State Prison, is suitable for somebody with a physical disability.
CYP||In the part of Cyprus run by the Turkish Cypriot authorities transgender people have been kept in a police station for the whole investigation, which can take up to three months.
CZE||In the Czech Republic conditions are poor for prisoners with physical or mental disabilities.
DOM||In the Dominican Republic some prisons have ramps, and most cannot be used properly by somebody in a wheelchair.
FJI||In Fiji some prisons are not suitable for older people or for people with disabilities.
GEO||In Georgia one medical unit is equipped for prisoners with disabilities. The public defender says that the ordinary prisons are not.
GIN||In Guinea transgender prisoners are put in crowded cells according to the sex on their birth certificate, and are attacked there.
GTM||In Guatemala gay and transgender prisoners are often sexually assaulted by others. The procedures that are meant to protect them when they arrive are not followed.
ISR||In Israel transgender women have been kept alone in a cell because they are transgender, by the account of a group that supports them.
JAM||In Jamaica prisoners with a mental disability have the hardest time, and men thought to be gay are badly beaten by others.
KAZ||In Kazakhstan some prisons cannot be used by people with disabilities. Inspectors also found that gay and transgender prisoners were singled out for harassment by officials.
KHM||In Cambodia the prisons do not have what people with disabilities need.
LBN||In Lebanon the prisons are not equipped for people with disabilities.
MAR||In Morocco local groups say that the prisons do not provide for people with disabilities.
MDA||In Moldova the prisons have little for people with disabilities.
MEX||In Mexico the national human rights commission found that many prisons did not look after older people, people with disabilities, Indigenous people or gay and transgender people properly.
MNE||In Montenegro people with a mental disability or an addiction have trouble getting treatment in custody.
NGA||In Nigeria the prisons make few efforts to help people with a mental illness.
NLD||In Aruba and Curaçao, which belong to the Dutch kingdom, European inspectors found no cell or toilet that somebody with a disability could use.
PAK||In Pakistan the law says that transgender people must be held separately. Transgender women have been put in with men all the same, and harassed.
PER||In Peru the ombudsperson found that the prisons were hard to use for people with disabilities, and there is little help for mental illness.
PSE||In the West Bank and Gaza all the prisons lack what people with disabilities need, including specialist doctors.
ROU||In Romania prisoners with HIV or a mental illness, and gay and transgender prisoners, are attacked by others more than anyone else.
SAU||In Saudi Arabia there are reports of prisoners with disabilities being mistreated by officials.
VEN||In Venezuela no place of detention is properly equipped for people with disabilities, in the findings of a group that tracks them.
XKX||In Kosovo the facilities and the toilets at Dubrava prison remain a problem for people with disabilities.
''')

VISITS = parse('''
CUB||In Cuba prisoners who criticise the government or refuse food have had their family visits cut.
EGY||In Egypt prisoners have been refused visits that they have a right to, and some went on hunger strike to get them back.
IRN||In Iran prison officials regularly refuse people visits, phone calls and letters.
IRQ||In Iraq many families have had to pay large bribes to see a relative in prison.
ISR||In Israel family visits have been restricted for some prisoners. After 7 October 2023 Palestinians in Israeli custody were allowed none.
KGZ||In Kyrgyzstan the officials who hold people before trial often refuse them visitors.
LIE||Liechtenstein is so small that it sends people with long sentences to prisons in Austria. Young people there have had little contact with their families, who live far away.
SAU||In Saudi Arabia families say that visits were cancelled or not allowed before the trial, and that some calls lasted less than five minutes.
SWE||In Sweden some prisons and jails have stopped visits because there were not enough staff.
UKR||In Ukraine some families have had to pay a bribe for a visit that the law gives them.
VEN||In Venezuela visits to political prisoners are heavily restricted.
''')

# privately run prisons. The detail, company by company, is on the prison industry map.
PRIVATE = {
 'NZL': ('In New Zealand one prison, Auckland South, is run by the company Serco. It has 960 beds and opened in 2015, and the contract lasts 25 years.', ['New Zealand Department of Corrections, Auckland South Corrections Facility contract', 'https://www.corrections.govt.nz/about_us/getting_in_touch/our_locations/auckland_south_corrections_facility/contract']),
 'ZAF': ('In South Africa two prisons were handed to companies for 25 years. The state had paid more than 7.7 billion rand for them by 2022. It took back the first, Mangaung, in the middle of 2026, and the contract for the second ends in February 2027.', ['Parliament of South Africa, statement on the takeover of Mangaung', 'https://www.parliament.gov.za/press-releases/media-statement-correctional-services-committee-assured-dcs-ready-takeover-private-mangaung-facility']),
 'JPN': ('In Japan the state has had prisons built and partly run by groups of private companies since 2007. The guards with legal powers are still public officers. The Harima centre, for 1,000 people, is one of them.', ['Ministry of Justice of Japan, Harima Rehabilitation Program Center', 'https://www.moj.go.jp/kyousei1/kyousei_kitsure-harima_index_kh.html']),
 'CHL': ('In Chile private companies have built and serviced several large prisons since 2002, among them Alto Hospicio, La Serena, Rancagua and Antofagasta. The guards are public.', ['Ministry of Public Works of Chile, prison concessions, groups 1 to 3', 'https://concesiones.mop.gob.cl/uploads/sites/4/2026/03/Diptico_G2_2025_12.pdf']),
 'MEX': ('In Mexico eight federal prisons were contracted to six companies, which built them and provide the services. The deals were worth over 32 billion pesos.', ['Forbes México, on the contracts for federal prisons', 'https://forbes.com.mx/?p=180584']),
 'BRA': ('In Brazil a group of companies built and runs the prison complex at Ribeirão das Neves, for more than 2,100 people, under a contract of 27 years. The state paid it 183 reais for each prisoner each day.', ['Gazeta do Povo, on the prison partnership at Ribeirão das Neves', 'https://www.gazetadopovo.com.br/brasil/ppp-alternativa-gestao-presidios/']),
 'NRU': ('On Nauru a company from the United States, MTC, has run the centre where Australia holds people who came by boat to ask for asylum, since 2023. The contract is worth about 422 million Australian dollars.', ['The Justice Map, on the contracts of MTC Australia', 'https://thejusticemap.substack.com/p/parklea-to-return-to-public-hands'])}
