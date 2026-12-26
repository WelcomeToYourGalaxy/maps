# -*- coding: utf-8 -*-
# The directory of bodies named in the story. One neutral description each.
from common import *
TYPES = [
 ["intl", "International bodies", "The international police organisation and the worldwide groups that measure corruption, organised crime and abuse."],
 ["police", "Police forces and ministries", "The forces, squads and ministries named in the story, each at its headquarters."],
 ["over", "Courts, inspectorates and official statisticians", "The courts that ruled, the inspectors that checked and the government bodies that published the figures."],
 ["watch", "Researchers and press", "The universities, research groups and news organisations whose counts the story rests on."],
]
B = []
def b(k, n, t, c, city, lat, lng, url, sm, d, cite="", src=""):
    B.append(dict(k=k, n=n, t=t, c=c, city=city, lat=lat, lng=lng, url=url, sm=sm, d=d, cite=cite, src=src))

# ---------------------------------------------------------------- international
b("interpol", "Interpol", "intl", "France", "Lyon", 45.7821, 4.8483, "https://www.interpol.int/", 0,
  "The International Criminal Police Organization, through which national police forces share wanted notices and information. Two of its presidents, Jackie Selebi and Meng Hongwei, were later convicted of corruption in their own countries.")
b("ti", "Transparency International", "intl", "Germany", "Berlin", 52.5244, 13.3437, "https://www.transparency.org/", 0,
  "An anti-corruption organisation. Its Global Corruption Barometer surveys ask people in each country whether they paid a bribe to the police and other services.")
b("afro", "Afrobarometer", "intl", "Ghana", "Accra", 5.6508, -0.1870, "https://www.afrobarometer.org/", 0,
  "A research network that surveys the public in African countries. Its 2024/2025 round asked people in 38 countries whether they had to pay a bribe to the police, and how many police officers they think are corrupt.")
b("unodc", "United Nations Office on Drugs and Crime", "intl", "Austria", "Vienna", 48.2350, 16.4170, "https://www.unodc.org/", 0,
  "The United Nations body that collects crime and justice figures from governments. Its Global Study on Homicide gives the number of people convicted for every ten homicide victims, by region.")
b("echr", "European Court of Human Rights", "over", "France", "Strasbourg", 48.5967, 7.7740, "https://www.echr.coe.int/", 0,
  "The court of the 46 member states of the Council of Europe. In Osman v. United Kingdom (1998) it ruled that a state must act when its authorities know, or ought to know, of a real and immediate risk to a person's life.")
b("iacthr", "Inter-American Court of Human Rights", "over", "Costa Rica", "San José", 9.9281, -84.0907, "https://www.corteidh.or.cr/", 0,
  "The human rights court of the Americas, whose jurisdiction 20 countries accept. In the Cotton Field case (2009) it held Mexico responsible for failing to act when three young women were reported missing.")
b("uksc", "Supreme Court of the United Kingdom", "over", "United Kingdom", "London", 51.5005, -0.1283, "https://www.supremecourt.uk/", 0,
  "The highest court of the United Kingdom. In Michael v. Chief Constable of South Wales Police (2015) it ruled that police owed no duty of care in negligence to a woman who had called the emergency number.")
b("wjp", "World Justice Project", "intl", "United States", "Washington", 38.9007, -77.0288, "https://worldjusticeproject.org/", 0,
  "A research body that publishes the Rule of Law Index, scoring 142 countries from household and expert surveys, including on whether police and military officials use office for private gain.")
b("gitoc", "Global Initiative Against Transnational Organized Crime", "intl", "Switzerland", "Geneva", 46.2044, 6.1432, "https://globalinitiative.net/", 0,
  "A research organisation that publishes the Global Organized Crime Index, which scores every country, including for the influence of criminal actors inside the state.")
b("amnesty", "Amnesty International", "intl", "United Kingdom", "London", 51.5246, -0.1098, "https://www.amnesty.org/", 0,
  "A human rights organisation. Its 2020 report documented torture and killings by Nigeria's Special Anti-Robbery Squad.")
b("hrw", "Human Rights Watch", "intl", "United States", "New York", 40.7484, -73.9857, "https://www.hrw.org/", 0,
  "A human rights organisation. Its reports are the source here for informant-led terrorism prosecutions in the United States, enforced disappearances in Bangladesh, and evidence planted beside people shot by police in the Philippines.")

# ---------------------------------------------------------------- police forces and ministries
b("nypd", "New York City Police Department", "police", "United States", "New York", 40.7122, -74.0019, "https://www.nyc.gov/nypd", 0,
  "The largest police force in the United States. It is named in the story for the 30th Precinct arrests, the Mollen Commission, the Scarcella convictions, the Schoolcraft recordings and a former commissioner's guilty plea.")
b("cpd", "Chicago Police Department", "police", "United States", "Chicago", 41.8307, -87.6233, "https://www.chicagopolice.org/", 0,
  "The police force of Chicago. It is named for the torture of suspects under commander Jon Burge, the Homan Square facility and the convictions cancelled in the Watts cases.")
b("lapd", "Los Angeles Police Department", "police", "United States", "Los Angeles", 34.0523, -118.2449, "https://www.lapdonline.org/", 0,
  "The police force of the city of Los Angeles. It is named for the Rampart cases and for the misclassified crime figures reported in 2014.")
b("lasd", "Los Angeles County Sheriff's Department", "police", "United States", "Los Angeles", 34.0563, -118.2437, "https://lasd.org/", 0,
  "The largest sheriff's department in the United States. It is named for the survey of its deputy cliques and for the conviction of former sheriff Lee Baca.")
b("bpd", "Baltimore Police Department", "police", "United States", "Baltimore", 39.2896, -76.6079, "https://www.baltimorepolice.org/", 1,
  "The police force of Baltimore, whose Gun Trace Task Force was convicted of racketeering.")
b("hpd", "Houston Police Department", "police", "United States", "Houston", 29.7631, -95.3718, "https://www.houstontx.gov/police/", 1,
  "The police force of Houston. One of its narcotics officers, Gerald Goines, was convicted of murder over a raid based on a false sworn statement.")
b("fergpd", "Ferguson Police Department", "police", "United States", "Ferguson", 38.7442, -90.3054, "https://www.fergusoncity.com/", 1,
  "The police force of Ferguson, Missouri, examined by the federal justice department in 2015.")
b("fbi", "Federal Bureau of Investigation", "police", "United States", "Washington", 38.8952, -77.0251, "https://www.fbi.gov/", 0,
  "The main federal police body of the United States. It is named for the agent convicted with his informant in Boston and for informant-led terrorism cases.")
b("dea", "Drug Enforcement Administration", "police", "United States", "Arlington", 38.8620, -77.0596, "https://www.dea.gov/", 0,
  "The federal drug police of the United States. Its Special Operations Division was reported in 2013 to have told agents to conceal the origin of tips.")
b("met", "Metropolitan Police Service", "police", "United Kingdom", "London", 51.5028, -0.1247, "https://www.met.police.uk/", 0,
  "The police force of London and the largest in the United Kingdom. It is named for the Couzens and Carrick cases, its undercover units, Operation Tiberius and the Daniel Morgan panel.")
b("syp", "South Yorkshire Police", "police", "United Kingdom", "Sheffield", 53.4010, -1.4200, "https://www.southyorks.police.uk/", 1,
  "The force that policed the Hillsborough football ground in 1989. An independent panel found that 164 of its officers' statements had been altered.")
b("wmp", "West Midlands Police", "police", "United Kingdom", "Birmingham", 52.4830, -1.8950, "https://www.westmidlands.police.uk/", 1,
  "The force whose Serious Crime Squad, active from 1974 to 1989, was disbanded after fabricated confessions came to light.")
b("mvd", "Ministry of Internal Affairs of Russia", "police", "Russia", "Moscow", 55.7300, 37.6130, "https://en.mvd.ru/", 0,
  "The ministry that runs the Russian police. Five officers of a Moscow district drug unit were convicted in 2022 of planting drugs on a journalist.")
b("mps", "Ministry of Public Security of China", "police", "China", "Beijing", 39.9042, 116.4028, "https://www.mps.gov.cn/", 0,
  "The ministry that runs the Chinese police. Two of its vice-ministers, Meng Hongwei and Sun Lijun, were convicted of bribery in 2020 and 2022.")
b("pnp", "Philippine National Police", "police", "Philippines", "Quezon City", 14.6096, 121.0537, "https://pnp.gov.ph/", 0,
  "The national police of the Philippines. It is named for the deaths in its anti-drug operations and for the Senate inquiry into officers who resold seized drugs.")
b("polri", "Indonesian National Police", "police", "Indonesia", "Jakarta", -6.2386, 106.7999, "https://polri.go.id/", 0,
  "The national police of Indonesia. One of its inspector generals was convicted in 2023 of having seized methamphetamine sold.")
b("rtp", "Royal Thai Police", "police", "Thailand", "Bangkok", 13.7447, 100.5375, "https://www.royalthaipolice.go.th/", 0,
  "The national police of Thailand. A provincial station chief was convicted in 2022 of murdering a suspect by torture.")
b("npf", "Nigeria Police Force", "police", "Nigeria", "Abuja", 9.0513, 7.4914, "https://www.npf.gov.ng/", 0,
  "The national police of Nigeria. Its Special Anti-Robbery Squad, formed in 1992, was dissolved in October 2020.")
b("saps", "South African Police Service", "police", "South Africa", "Pretoria", -25.7461, 28.1881, "https://www.saps.gov.za/", 0,
  "The national police of South Africa. It is named for its former commissioner Jackie Selebi, the Marikana shootings and the sale of police guns to gangs.")
b("rab", "Rapid Action Battalion", "police", "Bangladesh", "Dhaka", 23.8512, 90.4086, "https://www.rab.gov.bd/", 0,
  "An elite unit of the Bangladesh police, formed in 2004 and placed under United States sanctions in 2021.")
b("vicpol", "Victoria Police", "police", "Australia", "Melbourne", -37.8226, 144.9520, "https://www.police.vic.gov.au/", 0,
  "The police force of the Australian state of Victoria, which used a defence barrister as an informant against her clients.")
b("qps", "Queensland Police Service", "police", "Australia", "Brisbane", -27.4667, 153.0190, "https://www.police.qld.gov.au/", 0,
  "The police force of the Australian state of Queensland. Its commissioner was jailed after the Fitzgerald Inquiry.")
b("nswpf", "New South Wales Police Force", "police", "Australia", "Sydney", -33.8160, 151.0030, "https://www.police.nsw.gov.au/", 0,
  "The police force of the Australian state of New South Wales, examined by the Wood Royal Commission from 1994 to 1997.")
b("sspmx", "Federal public security ministry of Mexico", "police", "Mexico", "Mexico City", 19.3900, -99.1900, "https://www.gob.mx/sspc", 0,
  "The ministry that ran Mexico's federal police. Its secretary from 2006 to 2012, Genaro García Luna, was convicted in New York in 2023.")
b("pmerj", "Police forces of the State of Rio de Janeiro", "police", "Brazil", "Rio de Janeiro", -22.9080, -43.1960, "https://www.rj.gov.br/", 0,
  "The military and civil police of Rio de Janeiro state. The city's militias began as protection rackets run by off-duty officers.")

# ---------------------------------------------------------------- courts, inspectorates, statisticians
b("scotus", "Supreme Court of the United States", "over", "United States", "Washington", 38.8906, -77.0044, "https://www.supremecourt.gov/", 0,
  "The highest court of the United States. In Castle Rock v. Gonzales (2005) it ruled that a person has no constitutional right to have a protection order enforced by police.")
b("doj", "United States Department of Justice", "over", "United States", "Washington", 38.8933, -77.0250, "https://www.justice.gov/", 0,
  "The federal justice ministry of the United States. Its Civil Rights Division published the 2015 report on the Ferguson police.")
b("nij", "National Institute of Justice", "over", "United States", "Washington", 38.8949, -77.0218, "https://nij.ojp.gov/", 1,
  "The research arm of the United States justice department, which published the 2000 survey of police officers on the code of silence.")
b("bjs", "Bureau of Justice Statistics", "over", "United States", "Washington", 38.8947, -77.0222, "https://bjs.ojp.gov/", 1,
  "The statistics office of the United States justice department, which counted complaints about police use of force for 2002.")
b("hmic", "His Majesty's Inspectorate of Constabulary and Fire and Rescue Services", "over", "United Kingdom", "London", 51.4957, -0.1353, "https://hmicfrs.justiceinspectorates.gov.uk/", 0,
  "The official inspectorate of police forces in England and Wales. Its 2014 inspection found that about one in five reported crimes was not recorded.")
b("upi", "Undercover Policing Inquiry", "over", "United Kingdom", "London", 51.5194, -0.1004, "https://www.ucpi.org.uk/", 1,
  "A public inquiry in England and Wales into two disbanded undercover police units.")
b("ncrb", "National Crime Records Bureau", "over", "India", "New Delhi", 28.5632, 77.1810, "https://ncrb.gov.in/", 0,
  "The Indian government office that publishes crime statistics, including deaths in police custody.")
b("nhrc", "National Human Rights Commission of India", "over", "India", "New Delhi", 28.5746, 77.2114, "https://nhrc.nic.in/", 0,
  "India's statutory human rights body, which counts complaints of staged police shootouts.")

# ---------------------------------------------------------------- researchers and press
b("bgsu", "Police Integrity Research Group, Bowling Green State University", "watch", "United States", "Bowling Green", 41.3780, -83.6400, "https://www.bgsu.edu/policeintegritylost", 0,
  "A university research group that records arrests of American police officers from news reports and court records.")
b("nre", "National Registry of Exonerations", "watch", "United States", "Ann Arbor", 42.2742, -83.7397, "https://www.law.umich.edu/special/exoneration/", 0,
  "A university project that records every known exoneration in the United States since 1989 and the causes of each wrongful conviction.")
b("ij", "Institute for Justice", "watch", "United States", "Arlington", 38.8816, -77.1150, "https://ij.org/", 0,
  "A public-interest law firm that collects forfeiture records from American governments and publishes Policing for Profit.")
b("pew", "Pew Research Center", "watch", "United States", "Washington", 38.9054, -77.0364, "https://www.pewresearch.org/", 1,
  "A research organisation. Its summary of government crime figures is the source for the share of crimes reported and closed.")
b("ihme", "Institute for Health Metrics and Evaluation", "watch", "United States", "Seattle", 47.6553, -122.3035, "https://www.healthdata.org/", 1,
  "A research institute at the University of Washington that led the Lancet study of deaths from police violence missing from death records.")
b("fe", "Fatal Encounters", "watch", "United States", "Reno", 39.5296, -119.8138, "https://fatalencounters.org/", 1,
  "A public project that listed deaths during encounters with American police from 2000 to 2021.")
b("rand", "RAND Corporation", "watch", "United States", "Santa Monica", 34.0098, -118.4912, "https://www.rand.org/", 1,
  "A research organisation that surveyed the Los Angeles County Sheriff's Department about its deputy subgroups in 2021.")
b("ucla", "UCLA School of Law", "watch", "United States", "Los Angeles", 34.0729, -118.4382, "https://law.ucla.edu/", 1,
  "The law school where Joanna Schwartz carried out the study of who pays damages in police misconduct cases.")
b("yale", "Yale Law Journal", "watch", "United States", "New Haven", 41.3118, -72.9280, "https://www.yalelawjournal.org/", 1,
  "The journal that published the 2020 study of dismissed officers rehired by other forces in Florida.")
b("ap", "Associated Press", "watch", "United States", "New York", 40.7128, -74.0146, "https://apnews.com/", 0,
  "A news agency. Its investigations counted officers who lost their licences for sex offences and officers disciplined for misusing police databases.")
b("wapo", "The Washington Post", "watch", "United States", "Washington", 38.9029, -77.0306, "https://www.washingtonpost.com/", 0,
  "A newspaper. Its investigations counted dismissed officers who were reinstated and the payments made over repeated misconduct claims.")
b("propublica", "ProPublica", "watch", "United States", "New York", 40.7222, -74.0050, "https://www.propublica.org/", 1,
  "A non-profit news organisation that examined roadside drug tests in 2016.")
b("latimes", "Los Angeles Times", "watch", "United States", "El Segundo", 33.9164, -118.3959, "https://www.latimes.com/", 1,
  "A newspaper that reviewed Los Angeles police crime records in 2014.")
b("guardian", "The Guardian", "watch", "United Kingdom", "London", 51.5348, -0.1218, "https://www.theguardian.com/", 0,
  "A newspaper that obtained the detention records of the Homan Square facility in Chicago.")
b("marshall", "FiveThirtyEight and The Marshall Project", "watch", "United States", "New York", 40.7536, -73.9832, "https://github.com/fivethirtyeight/police-settlements", 1,
  "Two news organisations that jointly obtained police misconduct settlement records from American cities.")
b("loompanics", "Loompanics Unlimited", "watch", "United States", "Port Townsend", 48.1170, -122.7604, "https://search.worldcat.org/search?q=bn%3A1559501014", 1,
  "The publisher of Dirty Tricks Cops Use (And Why They Use Them), by Bart Rommel, a 1993 handbook that says it is written for the new police officer.")

TOP = ["interpol", "ti", "gitoc", "unodc", "echr", "iacthr", "uksc", "nypd", "cpd", "lapd", "lasd", "fbi", "dea", "met", "mvd", "mps", "pnp", "polri", "rtp", "npf", "saps", "sspmx", "pmerj", "scotus", "doj"]
LINKS = {
 "doj": [["fergpd", "examined"], ["nij", "runs"], ["bjs", "runs"], ["fbi", "runs"], ["dea", "runs"]],
 "hmic": [["met", "inspects"], ["syp", "inspects"], ["wmp", "inspects"]],
 "upi": [["met", "is examining undercover units of"]],
 "rand": [["lasd", "surveyed"]],
 "amnesty": [["npf", "reported on"]],
}
