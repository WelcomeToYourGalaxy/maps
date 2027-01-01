# -*- coding: utf-8 -*-
"""What the United States State Department's human rights reports for 2021 say about subjects the 2023 reports leave out.
The 2021 edition still went through the rights of people on trial, bail, visits and access to a lawyer country by country.
Every country line below was typed after reading the passage in the copy kept by ecoi.net (ids in data/usdos21.json)."""
from inside import parse

# the law gives people on trial the right to be there
PRESENT = '''ARE AUS AZE BGD BRA BTN CAN COG CRI DNK DOM ECU ESP EST FJI GAB GHA GMB GNB GTM GUY HKG HTI IRQ ISL ISR JAM JPN KAZ KEN KGZ KOR
LBR LIE LKA LSO LTU MAC MDV MEX MNG MOZ MRT MWI MYS NAM NER NGA NOR NZL PAN PER PHL PNG POL PRT PRY QAT RWA SAU SDN SEN SGP SOM SSD SUR SVN SWE TGO THA
TKM TLS TTO TWN TZA UGA URY UZB VNM XKX ZAF ZMB'''.split()
# trials without the accused
ABSENT = parse('''
BDI|S|In Burundi the supreme court announced in February 2021 that it had convicted seven journalists who live in exile. They got life in prison for the attempted coup of 2015, and they were not at the trial.
BGR|S|In Bulgaria a court can convict you in your absence. You can then ask for a new trial, unless you were hiding from the court the first time.
BHR|S|In Bahrain the state can put people on trial in their absence. In 2021 it did so in several cases on terrorism charges, and some people got up to 15 years.
CAF|S|In the Central African Republic a court in Bangui gave Jean Serge Wafio four years in prison in May 2021 for insulting a former prime minister. He was not there.
EGY|S|In Egypt courts sentence people who are not in the room. In June 2021 a criminal court in Cairo gave a man 10 years that way.
IRN|S|In Iran a judge called in a man named Shargi in November 2020 to tell him that his trial had taken place without him. He had 10 years in prison for spying.
LBN|S|In Lebanon the military court can sentence people in their absence. In November 2021 it gave somebody 13 months that way.
MKD|S|In North Macedonia the law lets courts try people who have fled. In 2021 two defendants in one big case were on trial while they were believed to be in Kosovo.
TJK|S|In Tajikistan a court gave the newspaper founder Saymuddin Dustov seven years in April 2021 for "extremism". He lives in Poland and was not there.
TUN|S|In Tunisia courts sentenced a former president and a former member of parliament to prison in December 2021, while neither was there.
TUR|S|In Turkey a court gave the former newspaper editor Can Dundar 27 years in his absence, for a report on arms shipments to Syria. He lives abroad.
UKR|S|In Ukraine parliament changed the law in May 2021 so that prosecutors can investigate somebody who is not there. They needed it for people who had fled to Russia or to land that Russia held.
SLV|S|In El Salvador the law lets a court try people accused of belonging to a gang by video or without them there, as long as a defence lawyer is present.
''')

# a lawyer soon after the arrest: A usually happens, L the law says so
LAWYER_OK = dict([(i, 'A') for i in 'BEN CHL FJI HKG KOR LIE MLI MNG MOZ ROU'.split()] + [(i, 'L') for i in 'AUS GRC GTM HUN IRL LBR PHL PRT PAN PRY SRB ISL'.split()])
INCOM = parse('''
AUT||In Austria you have the right to a lawyer. If you cannot pay for one, the state has to find you one only after a judge orders you to stay in jail, and that can be 96 hours after the arrest.
BHR||In Bahrain officials sometimes delayed the first meeting with a lawyer, or limited it, in 2021.
BLR||In Belarus the police held some people for several days in 2021 without telling anyone where they were, mostly people arrested over politics.
CYP||In Cyprus the law lets you talk to a lawyer at any time. European inspectors said in 2018 that police officers regularly kept people from calling one until they had signed a statement.
DJI||In Djibouti most people can see a lawyer soon after an arrest. In some political cases in 2021 the police let nobody see a lawyer or their family before they let them go.
DNK||In Denmark the police often put off the call to a lawyer until the first hearing. Some people met theirs in the courtroom, a few minutes before the judge decided whether to keep them in jail.
DOM||In the Dominican Republic the office that gives people a free lawyer does not have enough staff. Many people who could not pay did not see a lawyer soon after the arrest in 2021.
DZA||In Algeria you may see a lawyer only if the police extend the first 48 hours, and then for 30 minutes.
ECU||In Ecuador the law says that you can see a lawyer and your family quickly. Whether it happens depends on the guards and the local court.
EGY||In Egypt many people could not see a lawyer or their family regularly in 2021. In political cases the authorities sometimes refused both.
GAB||In Gabon people did not always see their family or the lawyer of their choice soon after an arrest in 2021.
GMB||In the Gambia officials sometimes did not let people see a lawyer or their family soon after an arrest in 2021.
HND||In Honduras the law gives you a lawyer soon after the arrest. The public defenders are short of staff, and the authorities did not always keep to the law in 2021.
IND||In India human rights groups recorded that the police in Jammu and Kashmir often kept people from a lawyer and from a doctor in 2021.
KAZ||In Kazakhstan the police have to let you meet a lawyer before they question you. In 2021 people in custody found it hard to talk to one in private.
KEN||In Kenya families often had to pay a bribe to see somebody after an arrest in 2021.
KHM||In Cambodia the police may keep you from a lawyer for the first 24 hours. In practice they often held people for several days in 2021 with no contact at all.
LBN||In Lebanon the law lets you call your family and a lawyer as soon as the police arrest you. The police can hold you for 48 hours, and another 48, before they let you do it.
LVA||In Latvia European inspectors heard in 2017 that police officers questioned people "informally" first, children included, and called the lawyer only for the official statement.
MDA||In Moldova some people saw a lawyer only after the police had questioned them. European inspectors reported that in 2020.
MDV||In the Maldives the police can limit private talks with a lawyer for seven days if the case is about terrorism. That was the law in 2021.
MRT||In Mauritania you may contact a lawyer only after the prosecutor has charged you. That was the rule in 2021.
NER||In Niger the police held terrorism suspects in 2021 without letting them contact anyone. For other people they generally did not do that.
OMN||In Oman most people saw a lawyer soon after an arrest in 2021. People arrested over politics did not always get one.
PAK||In Pakistan the police and other forces held people in 2021 without letting them see a lawyer or their family. The anti-corruption agency may do so for 15 days before a charge.
PNG||In Papua New Guinea the police have to tell you the charge and let you see a lawyer. They did not always do so in 2021.
POL||In Poland European inspectors said in 2020 that hardly anyone in police custody saw a lawyer before the first hearing. They called the problem persistent.
PSE||In the West Bank human rights groups said in 2021 that the Palestinian security forces cut some people off from lawyers and family for as long as the questioning lasted.
RUS||In Russia you may meet a lawyer for two hours before the first questioning. Investigators sometimes chose a lawyer friendly to the prosecution, and the security services held some people in secret first. That was the picture in 2021.
SGP||In Singapore the police have to let you see a lawyer within a "reasonable" time, and no law says how long that is.
SUR||In Suriname a prosecutor or a police inspector can order that nobody may contact you, if they think that it would harm the investigation.
TGO||In Togo lawyers and families may see somebody only after 48 to 96 hours, and the authorities often put it off or refused in 2021.
TJK||In Tajikistan the police often questioned people first and let the lawyer in later, whatever the law says. That was the picture in 2021.
''')

# bail. N none for a whole class of crimes; R the law has it and judges rarely give it; H it costs more than people have
BAIL_OK = '''ALB ARG AUS AUT BEL BGR BIH BRA BTN CAF CAN CHE CHL CRI CYP DEU DNK DOM ESP EST FJI FRA GAB GBR GMB GNB GRC GTM HRV HUN IRL JAM KGZ KOR KWT LIE LSO
LTU LUX MAC MAR MKD MNE MNG MLT MOZ NPL NZL OMN POL SGP SVN SWE TUN TWN TLS XKX'''.split()
BAIL = parse('''
AZE|R|In Azerbaijan the law has a bail system, and judges did not use it in 2021.
BDI|R|In Burundi a judge can let you go home on bail before the trial, and judges rarely do it.
BGD|R|In Bangladesh courts grant bail, and the police then often arrest the same person again on a new charge. The Supreme Court has told them to stop.
BHR|R|In Bahrain judges often refused bail in 2021 and gave no reason, even when nobody had been violent.
BLR|R|Belarus has no working bail system.
BOL|R|In Bolivia the law allows bail. Most people waited in jail all the same in 2021, or could not pay it.
CHN|R|In China you can ask to go home before the trial if somebody vouches for you, and the authorities let few people go.
CMR|R|In Cameroon the law allows bail, and judges gave it only to some people in 2021.
COD|R|The Democratic Republic of Congo has a bail system in its law, and in practice it mostly did not work in 2021.
CUB|R|In Cuba people arrested over politics usually did not get bail in 2021.
CZE|N|In the Czech Republic a judge can refuse bail if the crime is serious or if you might put pressure on witnesses.
DJI|R|In Djibouti the law allows bail, and the authorities rarely used it in 2021.
ERI|R|In Eritrea officials often refused bail in 2021 and gave no clear reason. When they did allow it, the sum was anybody's guess.
GNQ|R|In Equatorial Guinea courts rarely gave bail in 2021.
HND|N|In Honduras the law allows bail for some serious crimes and not for others.
HTI|R|Haiti has bail in its criminal code, and courts rarely used it in 2021.
IDN|R|Indonesia has no bail system. You can ask the investigator, the prosecutor or the judge to put off your detention, and they decide.
IRQ|R|In Iraq the authorities rarely let anyone go home on bail in 2021.
JOR|R|In Jordan the law allows bail, and many people still waited in jail for the whole case in 2021.
JPN|R|In Japan nobody can get bail before the charge, and that can take 23 days. Lawyers say that it is very hard to get afterwards unless you confess.
KHM|R|In Cambodia many prisoners had no chance to ask for bail in 2021, mostly because they had no lawyer. Judges refused it in political cases as a matter of course.
LAO|R|Laos has a bail system, and nobody could predict how officials would use it in 2021.
LBR|N|In Liberia it is very hard to get bail if the crime carries the death penalty or is a serious sexual crime. Some judges asked for bribes in 2021.
LBY|R|In Libya most people in detention had no way to get bail or a lawyer in 2021.
LVA|R|In Latvia judges seldom gave bail in 2021, and when they did it was mostly in cases about money.
MDA|R|In Moldova the law allows bail, and the authorities mostly did not use it in 2021 because nobody had set up a way to handle it.
MDG|R|In Madagascar the authorities often refused bail in 2021 and gave no reason.
MDV|R|In the Maldives you have the right to a decision on bail within 36 hours. Lawyers said in 2021 that the courts rarely considered it.
MMR|R|In Myanmar courts regularly refused bail in 2021 to people who supported democracy.
MWI|R|In Malawi police officers often asked for a bribe before they would allow bail in 2021.
MYS|N|In Malaysia bail is usually not available if the crime carries life in prison or the death penalty.
NER|N|In Niger bail is available only if the crime carries less than 10 years.
NGA|R|In Nigeria whether you got bail in 2021 often depended on the officer or the judge, and sometimes on a bribe.
NIC|N|In Nicaragua the criminal code lists crimes that a judge tries without a jury, and people accused of those cannot get bail.
PAK|R|In Pakistan judges sometimes held back bail in 2021 until somebody paid a bribe. People accused of blasphemy often face a terrorism charge as well, and then there is no bail at all.
PRK|R|North Korea has no working bail system, and no other way to go home before the trial.
PAN|R|In Panama judges rarely gave bail in 2021. They used a cheaper kind of release for some people instead.
QAT|N|In Qatar you cannot get bail if you are accused of a violent crime. For other crimes it was uncommon in 2021, and citizens got it more often than foreigners.
ROU|R|Romania has a bail system, and courts seldom used it in 2021.
RWA|N|In Rwanda bail exists only for crimes that carry five years or less. For others a judge can still let you go if you are not likely to run.
SAU|N|In Saudi Arabia bail is there for less serious crimes only.
SEN|R|In Senegal bail was rarely available in 2021.
SOM|R|In Somalia the law allows bail. Few people knew about it in 2021, and officials did not always respect it.
SRB|R|In Serbia the law allows bail and house arrest, and in 2021 prosecutors and judges mostly chose jail.
SSD|R|In South Sudan the law allows bail. Hardly anyone knew about it in 2021, and officials rarely told people.
SVK|R|Slovakia has a bail system, and courts rarely used it in 2021.
TCD|R|In Chad the law allows bail and a lawyer, and in some cases in 2021 people got neither.
TGO|R|In Togo the authorities often held people for a long time without bail in 2021, whatever the judge had decided.
TKM|R|Turkmenistan has bail in its law, and the authorities did not use it in 2021.
TTO|N|In Trinidad and Tobago people charged with murder, treason, piracy or kidnapping for ransom ordinarily cannot get bail for the first 120 days.
TUR|N|In Turkey a judge can ask for a guarantee such as bail and let you go if the crime carries less than three years.
TZA|N|In Tanzania there is no bail if the charge is murder, treason, terrorism, drugs, armed robbery, money laundering or another crime on a long list.
URY|R|Uruguay has a bail system, and courts rarely used it in 2021.
VNM|R|In Vietnam the law allows bail, and courts seldom gave it in 2021.
YEM|R|In Yemen the Houthi authorities reportedly gave bail in 2021 only to people who paid a bribe.
ZWE|R|In Zimbabwe a prosecutor can overrule a judge who grants bail and keep you in jail for up to seven more days. The Constitutional Court had already said that this was unlawful.
''')
BAILH = parse('''
COG||In the Republic of Congo there is a bail system. About seven in ten people there are poor, and most of those in jail could not pay it in 2021.
EGY||In Egypt some defendants said in 2021 that judges set bail far too high.
GHA||In Ghana judges can set bail as high as they like, and often they set it out of reach. That was the picture in 2021.
IRN||In Iran the courts routinely set bail very high, even for small crimes. Families often had to hand over the deeds to their home. Somebody who might lose the family house stays quiet.
KEN||In Kenya everyone accused of a crime can get bail. Many still stayed in jail for months in 2021 because they could not pay it.
LBN||In Lebanon bail is available whatever the charge, and the sum can be far more than people have.
MRT||In Mauritania judges sometimes refused bail without a reason in 2021, or set it very high.
NAM||In Namibia many people could not afford bail in 2021, which is one reason why so many were waiting in jail.
PRY||In Paraguay judges often set bail too high for poor people, even for small crimes. Defendants with money or friends in politics paid little or nothing, campaigners and lawyers said in 2021.
SLE||In Sierra Leone courts sometimes asked for too much money for bail in 2021, and two similar cases could get very different sums.
UGA||In Uganda judges generally grant bail. Many people did not know that in 2021, or could not pay.
UKR||In Ukraine the law allows bail, and many people could not pay the sum in 2021.
ZAF||In South Africa bail was often more than people could pay in 2021.
''')

# the ban on arbitrary arrest: the government generally kept to it
LAWFUL_OK = '''ALB ARG AUT BEL BGR BIH BRA BTN BWA CHE COL CRI CYP CZE DEU DNK ESP EST FIN FRA GRC GUY HRV HUN ISL ITA LIE LTU LUX LVA MAC MKD MLT NLD NOR PAN PRT
ROU SRB SUR SVK SVN SWE TLS TWN URY XKX'''.split()
ADMIN = parse('''
AFG||In Afghanistan, under the government that fell in August 2021, the police and some prosecutors held people without a charge over things that were not crimes in any law. The Taliban have ruled since then.
BEN||In Benin the police often held people without a limit "at the disposal of" the prosecutor before a judge saw the case, in 2021.
CIV||In Côte d'Ivoire human rights groups said in 2021 that the authorities often held people without a charge, sometimes past the 48 hours the law allows.
COD||In the Democratic Republic of Congo the security forces regularly held protesters and campaigners for long periods in 2021, without a charge and without contact with anyone.
ETH||In Ethiopia the police arrested large numbers of people in November 2021 under a state of emergency. The country's own human rights commission said that they seemed to choose them by ethnic group.
GAB||In Gabon the police held somebody in 2021 without a charge for longer than the law allows, over a video.
GHA||In Ghana the police often held people for more than 48 hours in 2021 without a charge or a valid warrant.
GIN||In Guinea the authorities arrested more than 30 people in the capital in February 2020 and held them in an army camp for over a month, without a charge.
GMB||In the Gambia two old military decrees let the intelligence agency and the interior minister hold people without a limit or a charge "in the interest of national security". They were still on the books in 2021.
JAM||In Jamaica the police often held people in small lock-ups, meant for 48 hours, for much longer and without a charge. That was the picture in 2021.
LKA||In Sri Lanka the anti-terrorism law let the police hold people for up to 18 months without a charge. In practice they held some for more than 10 years. That was the law in 2021.
LSO||In Lesotho the acting chief justice visited the prison in Maseru in 2019. People there had been inside for up to eight years without a charge.
MDV||In the Maldives the prisons held some people without a charge for long periods in 2021.
MYS||In Malaysia the police can hold people they suspect of terrorism, gang crime or trafficking for two years without a judge, and the government can renew it again and again. That was the law in 2021.
PRK||In North Korea the security forces send people accused of political crimes to prison camps without a trial.
QAT||In Qatar the prime minister can keep somebody locked up without a limit if the case is about national security. That was the law in 2021.
SAU||In Saudi Arabia the security services can hold people without telling a judge, without a charge and without a limit. In 2021 they did it to critics, religious leaders and people linked to human rights campaigners.
TGO||In Togo the police held one opposition figure for eight days without a charge in 2021.
TUR||In Turkey a law from 2018 lets the police hold people suspected of terrorism for up to 12 days without a charge.
UKR||In Ukraine a prosecutor could hold somebody suspected of terrorism for up to 30 days without a charge or a warrant, under the law of 2021.
VNM||In Vietnam the police routinely kept activists locked in their own homes in 2021 without charging them with anything.
''')

# seeing visitors
VISITS_OK = 'BHR BRA LBR MDG MLI MRT ROU SGP SLE SOM'.split()
VISITS = parse('''
ARE||In the United Arab Emirates some people held in security cases could not have visitors in 2021, or had fewer than other prisoners. One activist had no visits or calls for more than a year.
BEN||In Benin prison staff sometimes charged visitors a fee in 2021, and for an average person it was a lot of money.
BLR||In Belarus prisons refused family visits to people held over politics in 2021. They also took visits away as a punishment.
CAF||In the Central African Republic guards reportedly charged prisoners and their visitors unofficial fees in 2021.
CHN||In China the authorities kept many prisoners from seeing their families or writing to them in 2021.
CMR||In Cameroon a visitor needs written permission from the prosecutor. Without it, people paid a bribe to get in. That was the picture in 2021.
COD||In the Democratic Republic of Congo families had to pay guards in money or food in 2021 to see somebody.
ERI||In Eritrea the authorities generally let nobody visit people held over national security.
ETH||In Ethiopia the police did not let some people who were waiting for a trial see their family or a lawyer in 2021.
GIN||In Guinea prisoners said in 2021 that guards regularly kept their families out. Those who got in often had to pay.
GNQ||In Equatorial Guinea visitors had to pay the guards a small bribe in 2021, and political prisoners had few visits.
IND||In India some families said in 2021 that prisons had kept them out, mostly in areas with a lot of violence.
KEN||In Kenya families who wanted to visit met one obstacle after another in 2021, and a bribe usually removed them.
NGA||In Nigeria prisons allow visitors at set times. Few came in 2021, because the prisons are far away and families are poor. Staff sometimes asked for a bribe.
NIC||In Nicaragua the government limited visits to political prisoners in 2021, including from doctors and lawyers.
OMN||In Oman prisoners did not always have regular visits in 2021.
PRK||In North Korea there is little sign that prisoners can see visitors at all.
TCD||In Chad human rights groups said in 2021 that the authorities sometimes let prisoners have no visitors.
TKM||In Turkmenistan some prisoners said in 2021 that they had had no visitor and no parcel for a year.
UGA||In Uganda the military intelligence service held people in a basement at its headquarters, former prisoners said in 2021, and let nobody visit them.
VNM||In Vietnam the law allows visits of one to three hours a month. In 2021 prisons mostly allowed one visit of up to an hour.
YEM||In Yemen the Houthi authorities took money from families in 2021 before they would allow a visit.
''')

# prisoners who are disabled, old or transgender
NEEDS = parse('''
ARM||In Armenia most prisons had nothing in place for people with disabilities in 2021. Gay and transgender prisoners lived in separate cells in much worse conditions, and staff approved of it.
BDI||In Burundi the prisons had nothing in place for people with disabilities in 2021.
CIV||In Côte d'Ivoire human rights groups said in 2021 that the prisons gave no special care to people with disabilities.
COD||In the Democratic Republic of Congo prisons rarely make changes for people with disabilities. Many have no fresh air and no proper toilet.
ECU||In Ecuador staff often failed in 2021 to spot people with a disability or a mental illness when they arrived, so they ended up in with everyone else.
GAB||In Gabon the prisons had nothing in place for people with disabilities in 2021.
GHA||In Ghana a study from 2016 found that the prison buildings put people with disabilities at a disadvantage.
HND||In Honduras there was little help in prison for people with a disability or a mental illness in 2021.
LSO||In Lesotho the prisons had no ramps or railings for people with disabilities in 2021, and no rules to protect them.
MOZ||In Mozambique people with disabilities often shared ordinary cells with everyone else in 2021.
NER||In Niger the prisons offered nothing special for people with disabilities in 2021.
PRY||In Paraguay the prisons were not suitable for people with physical disabilities in 2021. Gay and transgender prisoners could not have the partner visits that other prisoners get.
TCD||In Chad the conditions were hardest in 2021 on children and on people with disabilities.
UGA||In Uganda most prisons had nothing in place for people with disabilities in 2021.
ZMB||In Zambia the prisons did too little for people with disabilities in 2021.
''')

SOLI = parse('''
ARE||In the United Arab Emirates foreign prisoners told their embassies in 2021 about long periods alone in a cell. One activist reportedly spent eight months alone in a secret place.
AZE||In Azerbaijan guards sometimes punished prisoners in 2021 by shutting them in a cell alone, or by beating them.
ERI||In Eritrea the authorities keep political prisoners alone in a cell more often than other prisoners.
FIN||In Finland prisoners who ask for protection from others end up almost completely alone. European inspectors said so in a report quoted in 2021.
HKG||In Hong Kong activists said in 2021 that people waiting for a trial under the national security law spent long periods alone in a cell.
LTU||In Lithuania people who ask for protection from other prisoners have spent months or even years in small, run-down cells with nothing to do and nobody to talk to. European inspectors found this, and a report for 2021 repeats it.
RUS||In Russia prisons punished political prisoners in 2021 by keeping them alone in a cell or by sending them to a psychiatric unit.
SVK||In Slovakia European inspectors criticised the way prisons keep people alone in a cell, in a report from 2018.
''')

SEX = parse('''
ARM||In Armenia prisoners force men whom they believe to be gay, and men convicted of rape, to live apart and do humiliating work. That was the picture in 2021.
CAN||In Canada women in federal prisons reported in 2021 that male staff had sexually assaulted and harassed them. The prison service said that it did not count such complaints.
DOM||In the Dominican Republic there were reports of sexual abuse in some prisons in 2021.
HRV||In Croatia some prisoners reported sexual violence by other prisoners in 2021.
NGA||In Nigeria guards demanded sex from prisoners in 2021 in return for food or for a ride to court. Women faced the threat of rape by staff, and by men in places that did not keep men and women apart.
PAK||In Pakistan a children's rights group said in 2021 that prisoners and staff had raped children in prison.
ROU||In Romania European inspectors reported in 2019 that prisoners had sexually abused young cellmates for long periods, and that staff at several prisons did not step in.
RUS||In Russia guards beat and sexually abused prisoners across the system in 2021. In March the authorities arrested the head of a prison colony in Irkutsk after reports of a rape.
''')

LABOUR = parse('''
AZE||In Azerbaijan courts can order forced work as part of a sentence, and they have used it against people over their political views. That was the law in 2021.
BEN||In Benin a court can sentence you to prison with forced work. That was the law in 2021.
BGD||In Bangladesh the law bans forced work everywhere except in prison.
BLR||In Belarus the law makes everyone in prison who is able to work do so. Officials once put the share at 97 in every hundred.
BTN||In Bhutan the law bans forced work and makes an exception for prisoners.
BWA||In Botswana courts can add forced work to a prison sentence, even for printing something that the president has banned. That was the law in 2021.
CHN||In China prisoners have to work, and so do people in drug centres and in the camps in Xinjiang.
COD||In the Democratic Republic of Congo courts can sentence people to hard labour. People who break the rules on strikes can get six months in prison with forced work.
EGY||In Egypt a court can add hard labour to a prison sentence. In 2020 a woman got three years with hard labour for her videos on TikTok.
ERI||In Eritrea the law does not count the work of convicted prisoners as forced labour, so nothing protects them.
GIN||In Guinea courts can sentence people to forced work in prison, even for political or religious speech. That was the law in 2021.
HND||In Honduras the law makes prisoners work at least five hours a day, six days a week.
KEN||In Kenya several laws, the penal code among them, allow forced work in prison, even for political offences.
KWT||In Kuwait courts can add hard labour to a prison sentence. That was the law in 2021.
MLI||In Mali courts can add hard labour to a prison sentence. That was the law in 2021.
MNG||In Mongolia the constitution bans forced work, except as part of a sentence.
NGA||In Nigeria the law bans most forced work and makes an exception for prisoners.
SEN||In Senegal people can get prison with forced work for joining some kinds of strike. That was the law in 2021.
TGO||In Togo prisoners have to work. It was not clear in 2021 whether private companies got the use of them.
TKM||In Turkmenistan a court can order forced work as a punishment, and the prison chooses the job. It can be at a private company.
TZA||In Tanzania prisoners work without pay and without a choice, on roads, farms and government buildings.
UGA||In Uganda the law counts prison work as forced labour only if the prison hires people out to a private company.
ZWE||In Zimbabwe a prison can make people do any kind of work. They may not work for a private person, unless the head of the prison orders it.
''')
LABOUR_OK = {'PHL': 'according to a United States government report for 2021, people in prison work only if they ask to',
             'JPN': 'according to a government white paper from 2025, the law no longer makes everyone in prison work'}

HEALTH_OK = 'AUS AUT CHE DNK KWT MAC QAT SGP SWE TWN'.split()
HEALTH = parse('''
BGD|M|In Bangladesh 11 prison doctors looked after 83,837 prisoners in 2021. Nurses and pharmacists did much of the work.
DJI|W|In Djibouti prisoners got regular meals in 2021. Medical care was poor, and there was little drinking water and little fresh air.
FRA|W|In France the prisons generally meet international standards. Some were dirty and overcrowded in 2021. A court stepped in over one where 173 people slept on mattresses on the floor.
IRL|W|In Ireland 42 prisoners still had to use a chamber pot in August 2021, because their cells had no toilet. Many others had to use a toilet in front of a cellmate.
ITA|M|In Italy 29 in every hundred cells had no hot water in 2021, and in several prisons the medical and psychiatric care was not enough.
RUS|F|In Russia prison food was poor in 2021 and drinking water was sometimes rationed. It was also hard to see a doctor.
''')

# strip searches. y the edition (2021 or 2023)
STRIP = parse('''
ARM|2023|In Armenia police raided a club in 2023 and took about 40 people away. The owners said that officers beat some of them and made them undress for a search.
BGR|2021|In Bulgaria a former prisoner told a court that staff at the prison in Sliven strip searched her before and after every meal. In February 2021 the court ordered the prison to pay her 700 levs.
CZE|2023|In the Czech Republic the prison service wrote new rules on body searches. The ombudsman said in 2023 that they still fell short of international standards.
ECU|2021|In Ecuador visitors had to undress at the prison gate in 2021 and jump while staff shone a torch between their legs.
GTM|2023|In Guatemala women in prison reported in 2023 that guards searched their bodies without any need.
IRN|2023|In Iran guards searched naked prisoners in front of others during raids in 2023, human rights groups say.
LBY|2023|In Libya male guards routinely strip searched women held in centres for migrants, the United Nations human rights office said in 2023.
NIC|2023|In Nicaragua women in prison regularly faced strip searches in 2023. Guards also made visiting relatives undress and squat.
NOR|2023|In Norway the ombudsman criticised the country's detention centre for migrants in 2023. Staff there carried out intrusive body searches as a routine.
PSE|2023|In the West Bank 69 in every hundred children held by Israeli forces told a children's rights group that soldiers or guards had strip searched them. That is in the report for 2023.
SEN|2023|In Senegal human rights groups criticised strip searches in prisons and police stations in 2023.
SLV|2021|In El Salvador gay and transgender people said in 2021 that police officers strip searched them when they came to report an attack.
TUR|2023|In Turkey prisons used strip searches as a punishment in 2023, against prisoners and against their visitors, human rights groups say. One group had counted 174 complaints in 2020.
VEN|2023|In Venezuela prison staff sometimes made visitors undress for a search in 2023.
''')
STRIP_OK = ['FRA']

# the reports say outright that the system for bail works
BAIL_WORKS = 'ALB AUT BEL BGR BIH CAF CHE CYP DOM ESP EST FRA GAB GBR GMB GNB GRC HUN KGZ LTU LUX MAC MKD MLT NPL OMN POL SGP TUN'.split()

DEAD = parse('''
BDI||In Burundi 46 prisoners died in 2021, all of them in a fire at the prison in Gitega. That is the official count.
BLR||In Belarus a woman in custody became very ill in 2021 and died after the prison was slow to send her to hospital.
CIV||In Côte d'Ivoire 156 prisoners died in the first seven and a half months of 2021, the government said. It did not say what they died of. Human rights groups heard of deaths from hunger.
COD||In the Democratic Republic of Congo the United Nations counted 154 deaths in detention in the first half of 2021. Hunger, dirt, lack of medicine and violence by guards were the main causes.
COG||In the Republic of Congo a few people died in prison in 2021 from violence, neglect and overcrowding. Nobody publishes a full count.
GNQ||In Equatorial Guinea people told of prisoners who died in 2021 after beatings by staff. The state publishes no figures.
KAZ||In Kazakhstan prison visitors reported many suicides and deaths in 2021. The government does not publish a count.
KHM||In Cambodia at least 120 people died in custody in the first half of 2021, according to the prison service.
LBN||In Lebanon 19 people died in detention in 2021, according to the police. Families said that staff had not given some of them the care they needed.
LBR||In Liberia 15 prisoners died in the first nine months of 2021. Hospitals mostly wrote down illnesses such as tuberculosis and diabetes.
MDG||In Madagascar 177 prisoners died in the first nine months of 2021. Hunger, lung infections and a lack of water were the main causes.
MDV||In the Maldives there were three reports of deaths in custody in 2021. The human rights commission has the right to see the body before the burial.
MKD||In North Macedonia five people died in custody in the first months of 2021. One killed themselves and the others had been ill for a long time. The ombudsman looked into all five.
MLI||In Mali 17 prisoners died in 2021. The prison service named heart attacks and stress. The national human rights commission blamed the conditions.
MRT||In Mauritania a prisoner died in Aleg in July 2021 after many transfers between prisons, and other prisoners rioted over it.
MYS||In Malaysia a human rights group counted 19 deaths in custody in 2021, and said that the real number was much higher. Officers rarely face a punishment.
SEN||In Senegal 24 prisoners died in 2020. The government did not say what they died of.
SLE||In Sierra Leone eight prisoners died in the first eight months of 2021, of malaria, typhoid and infections. Human rights groups blamed overcrowding and dirt.
TGO||In Togo 26 prisoners died in the first nine months of 2021, of malaria and of illnesses that come from overcrowding.
TKM||In Turkmenistan a news site run from abroad reported in 2021 that prisoners had died of hunger and disease. The state says nothing.
ZAF||In South Africa many prisoners kill themselves, and the prisons do not look properly into deaths. That was the picture in 2021.
ZMB||In Zambia several prisoners died in 2021 after prisons failed to keep sick people apart from everyone else.
''')
CIVMIL = parse('''
BFA||In Burkina Faso military courts can try civilians in certain rare cases. That was the law in 2021.
KAZ||In Kazakhstan a military court can try a civilian if the case also involves a soldier. That was the law in 2021.
LBY||In Libya the forces that control the east have put dozens of civilians, journalists among them, on trial in military courts. That was the picture in 2021.
''')
CIVMIL_OK = 'CIV MAR NGA NPL SWZ'.split()
