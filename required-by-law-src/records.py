# -*- coding: utf-8 -*-
# Documented records: the counts and findings the story rests on. One source each, placed at the body that published it or the place it concerns.
from story import *
R = {}
def r(k, n, c, lat, lng, y, status, d, inside, cite, url, org=""):
    R[k] = dict(n=n, c=c, lat=lat, lng=lng, y=y, status=status, d=d, inside=inside, cite=cite, url=url, org=org, who="")
r("dodge_div", "A court ordered Ford to pay a dividend of 19,275,385 dollars", "United States", 42.4056, -83.0977, 1919, "ruling",
  "The trial court ordered the directors of the Ford Motor Company to declare a dividend of 19,275,385 dollars, and the Michigan Supreme Court upheld that order in 1919. The shareholders also received about 1.5 million dollars in interest. Henry Ford bought out all the minority shareholders later that year.",
  "The dividend Henry Ford had refused was paid by court order.", "Dodge v. Ford Motor Co., 204 Mich. 459 (1919); Encyclopaedia Britannica", DODGE2, "ford")
r("bhopal", "Bhopal claims were settled for 470 million dollars", "India", 23.2814, 77.4104, 1989, "settled",
  "A Union Carbide pesticide plant leaked more than forty tons of methyl isocyanate gas in December 1984. American lawsuits were dismissed in 1986 in favour of India. In 1989 India's Supreme Court approved a settlement of 470 million dollars. Unofficial estimates range up to 7,000 to 8,000 initial deaths and 15,000 to 20,000 later deaths. Dow, which bought Union Carbide in 2001, states that it never owned or operated the plant.",
  "Every civil claim over the leak ended with one payment by the parent company.", "Business and Human Rights Resource Centre, Union Carbide/Dow lawsuit (re Bhopal)", BHRRC, "ucc")
r("black_count", "Justice Black counted who the Fourteenth Amendment had protected", "United States", 38.8905, -77.0045, 1938, "ruling",
  "Dissenting in Connecticut General Life Insurance Co. v. Johnson, Justice Hugo Black wrote that of the cases in which the Supreme Court had applied the Fourteenth Amendment during its first fifty years, less than one half of one per cent invoked it to protect Black Americans, and more than fifty per cent asked that its benefits be extended to corporations. He argued that the word person in the amendment does not include corporations. No other justice joined him.",
  "An amendment written for freed slaves was used mostly by corporations.", "Connecticut General Life Insurance Co. v. Johnson, 303 U.S. 77 (1938), Black, J., dissenting", BLACK, "scotus")
r("epi_arb", "60.1 million American workers are bound by mandatory arbitration", "United States", 38.9030, -77.0300, 2018, "study",
  "A survey of 627 private-sector employers by Professor Alexander Colvin of Cornell University found that 56.2 per cent of private-sector workers outside unions are subject to mandatory arbitration, which corresponds to 60.1 million people. Among workers covered, 41 per cent have also given up the right to join a class action. About one covered worker in 10,400 files a claim in a year.",
  "More than half of non-union private-sector workers cannot take their employer to court.", "Economic Policy Institute, The growing use of mandatory arbitration (2018)", EPI, "epi")
r("cfs_seed", "Monsanto filed 144 lawsuits involving 410 farmers", "United States", 38.9070, -77.0420, 2013, "study",
  "The Center for Food Safety counted, as of January 2013, 144 seed patent lawsuits filed by Monsanto involving 410 farmers and 56 small farm businesses in at least 27 states.",
  "Patents on seed are enforced against farmers in court.", "Center for Food Safety, Seed Giants vs. U.S. Farmers (2013)", CFS, "monsanto")
r("dark_2024", "1.9 billion dollars of dark money in the 2024 federal elections", "United States", 40.7300, -73.9960, 2025, "study",
  "The Brennan Center counted more than 1.9 billion dollars from groups that do not reveal their donors in the 2024 federal election cycle, against a previous record of 1 billion in 2020. Much of it reached super PACs as transfers from non-profit groups.",
  "The source of a large share of election money is not public.", "Brennan Center for Justice, Dark money hit a record high of 1.9 billion dollars in 2024 federal races (2025)", BRENNAN, "brennan")
r("taxobs_shift", "About one trillion dollars of profit shifted to tax havens in 2022", "France", 48.8222, 2.3376, 2023, "study",
  "The Global Tax Evasion Report 2024 estimates that multinational companies shifted about one trillion dollars of profit to tax havens in 2022, equal to 35 per cent of the profit they booked outside their headquarter countries, and that the corporate tax lost is close to 10 per cent of corporate tax collected worldwide.",
  "A third of multinational profit earned abroad is booked where little tax is charged.", "EU Tax Observatory, Global Tax Evasion Report 2024", TAXOBS, "taxobs")
GLOSS = {
 "dividend": "A payment a company makes to its shareholders out of profit.",
 "dividends": "Payments a company makes to its shareholders out of profit.",
 "shareholders": "The people and funds that own a company's shares, and so own the company.",
 "stockholders": "Another word for shareholders: the owners of a company's shares.",
 "directors": "The people elected by shareholders to run a company. Together they are the board.",
 "subsidiary": "A company owned and controlled by another company, called its parent.",
 "statute": "A law passed by a legislature, as opposed to a rule made by judges.",
 "doctrine": "A principle that judges apply from one case to the next.",
 "punitive damages": "Money a court orders a wrongdoer to pay as punishment, on top of repaying the loss.",
 "class actions": "Lawsuits in which many people with the same claim sue together.",
 "arbitration": "A private way of settling a dispute before a hired decision-maker in place of a court.",
 "royalty": "A share of the value of something taken or used, paid to its owner.",
 "patent": "The sole right to make and sell an invention for a set number of years.",
 "super PACs": "American political groups that may raise and spend unlimited sums as long as they do not coordinate with a candidate.",
 "tax havens": "Countries or territories that charge little or no tax on profit booked there.",
 "eminent domain": "The power of a government to take private property for public use, with payment.",
 "forfeiture": "The loss of property to the government because it is said to be linked to a crime.",
 "bankruptcy": "A court process for a company that says it cannot pay its debts. It freezes lawsuits against the company.",
}
