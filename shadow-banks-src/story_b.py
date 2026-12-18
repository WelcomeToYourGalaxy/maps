# -*- coding: utf-8 -*-
"""The Shadow Half: parts 5 to 8 (where you meet it; when it breaks; crime; why it stays; the whole in one view)."""
from common import *

FLOWS = []

# =====================================================================================  PART 5
FLOWS.append(F("home", 4, "At Your Door: Your Mortgage and Your Landlord",
 "The system that began in Basel ends at a front door. In the United States most home loans, and a growing number of rented houses, belong to firms that are not banks.",
 """
The chapters so far stayed high up: committees, giant firms, registration addresses, the links to banks. This part comes down to street level and takes the places where a household meets a shadow bank one at a time.

The first is the home. For most families a mortgage is the largest debt they will ever have, and rent or mortgage is the largest monthly bill. In the United States the firm on the other side of that bill has changed since 2008. Banks pulled back from home loans after the crisis. Companies that are not banks took their place. Other investment firms bought houses by the tens of thousands and rent them out.

The loan and the lease look the same as before. What has changed is who stands behind them, what rules that firm follows and what happens to the family if it fails.
""",
 "The first slide shows how much of American home lending has moved to firms that are not banks, and who their customers are. The second shows what those firms depend on to stay open and who is exposed if one stops. The third takes one landlord and shows, from a government case, how a fund-built company treated its tenants.",
 "In the United States, firms that are not banks make about two-thirds of home loans. They rely on short-term borrowing, and the public guarantees most of the loans they handle.",
 [
  S("The Company That Collects Your Mortgage", """
In 2008 companies that were not banks made 39 per cent of new home loans in the United States. By 2022 they made about two-thirds. That is the finding of a report by the Financial Stability Oversight Council in May 2024.

The change is even larger in servicing. The servicer is the firm that collects the monthly payment and decides what happens when a family falls behind. Nonbank companies handled 4 per cent of mortgage balances in 2008 and 54 per cent in 2022.

In 2025 the two largest home lenders in the country were United Wholesale Mortgage, with 6.8 per cent of all new loans, and Rocket Mortgage, with 4.8 per cent. The largest bank, JPMorgan Chase, had 2.8 per cent.

The same report notes who these firms serve. In 2022 they made more than 70 per cent of the home loans that went to Black and Hispanic borrowers. For many families they are the only lender that will say yes.
""", p="United States", y="2008 to 2025", at="Detroit", z=3.4, pins=[("Detroit", "Rocket Mortgage, Detroit"), ("Pontiac", "United Wholesale Mortgage, Pontiac")], add={"United States": 0}, ex=["mort23"], src=FSOCMORT, pl=["rocket", "uwm", "fsoc", "jpm"]),
  S("What Happens If It Fails", """
A bank that makes home loans funds them with deposits and can turn to the central bank in an emergency. A mortgage company has neither. It pays for each loan with a short-term credit line from a bank and repays the line when it sells the loan, usually within weeks.

The Council's report called the weaknesses in this funding considerable. The auditors who work for Congress reported that the share of government-backed home loans serviced by nonbank companies rose from 27 per cent in 2014 to 66 per cent in 2024. They warned that these firms depend on short-term credit that can disappear in a downturn, and that the failure of a large one could disrupt the mortgage market and raise costs to the federal government.

That last point is where the taxpayer comes in. Most of these loans carry a government guarantee. If a servicer collapses, the homeowner's debt does not vanish, but the public bodies behind the guarantee have to keep the payments flowing and find another firm to take over.
""", p="United States", y="2014 to 2024", at="Washington", z=3.4, add={"United States": 0}, ex=["gao66"], src=GAOMORT, pl=["gao", "fsoc"]),
  S("Regional Example: The Landlord With 100,000 Houses", """
After the housing crash of 2008, millions of American families lost their homes and prices fell. In 2012 the investment firm Blackstone set up a company called Invitation Homes to buy houses in bulk and rent them out. Blackstone sold the last of its shares in 2019. The company today owns or manages more than 100,000 houses and is the largest landlord of single-family homes in the country.

In September 2024 the Federal Trade Commission, the consumer protection agency, brought a case against it. The agency said the company advertised rents that left out compulsory fees of up to 1,700 dollars a year, kept deposits it should have returned, and failed to inspect houses before tenants moved in. The company agreed to pay 48 million dollars without admitting wrongdoing. In March 2026 the agency began sending out 47.2 million dollars in refunds.

This is the system seen from the doorstep: a fund's purchase after a crisis, and a tenant paying fees the advert did not mention.
""", p="United States", y="2012 to 2026", at="Dallas", z=3.6, pins=[("Dallas", "Invitation Homes, Dallas")], add={"United States": 0}, reg=True, ex=["ih48"], src=FTCIH, pl=["invitation", "blackstone", "ftc"]),
 ],
 src=[{"t": "Financial Stability Oversight Council, Report on Nonbank Mortgage Servicing (May 2024)", "u": FSOCMORT},
      {"t": "US Government Accountability Office, GAO-26-107436 (2026)", "u": GAOMORT},
      {"t": "Federal Trade Commission, FTC v. Invitation Homes Inc.", "u": FTCIH}]))

FLOWS.append(F("work", 4, "Your Job, Your Hospital, Your Parents' Care Home",
 "Buyout funds own the places where people work and are cared for. The debt used to buy a company is placed on the company, and the people inside it carry the result.",
 """
The second place a household meets this system is at work, and at the services it depends on.

The buyout funds described earlier own supermarkets, factories, software firms, vets, nurseries, hospitals and care homes. An employee or a patient usually has no idea, because the name over the door does not change.

What changes is the arithmetic of the business. A fund buys a company mostly with borrowed money, and that debt is then owed by the company itself. The fund may also sell the company's buildings and have it rent them back. Both steps return cash to the fund quickly. Both leave the company with a bill it did not have before, to be paid every year out of the same income.

A company with rising sales can carry the new bill, and some leave fund ownership larger than they entered it. A hospital or a nursing home has less room, because most of what it spends goes on staff and care. The evidence in this chapter comes from those two: a hospital chain and the nursing homes of the United States.
""",
 "The first slide uses small numbers to show how a buyout shifts the debt onto the company and what a sale of its buildings adds, because the next two slides depend on it. The second follows one hospital chain through exactly those steps. The third reports the largest study of what fund ownership did to residents of nursing homes.",
 "A buyout puts the purchase debt on the company bought. In one hospital chain the owners took out about 800 million dollars before it went bankrupt, and a national study linked fund-owned nursing homes to 20,150 extra deaths.",
 [
  S("How a Buyout Moves the Debt", """
A fund wants to buy a company that is for sale at 100 million dollars. The company earns 10 million dollars a year and has no debt.

The fund puts in 30 million dollars of its investors' money and borrows 70 million. On the day of the purchase the 70 million becomes a debt of the company, not of the fund. At 8 per cent interest the company now pays 5.6 million dollars a year to lenders, more than half of everything it earns.

Next the fund has the company sell its buildings for 40 million dollars and rent them back for 3 million a year. The 40 million is paid out to the fund as a dividend. The fund has already recovered more than it put in.

The company is left earning 10 million dollars and owing 8.6 million a year in interest and rent before it pays for anything else. One bad year is enough to put it under. If that happens, the fund has lost nothing, and the workers and customers are the ones who bear it.
""", w=1),
  S("Regional Example: Steward's Hospitals", """
In 2010 the buyout firm Cerberus paid 246 million dollars for six Catholic non-profit hospitals in Massachusetts and turned them into a company called Steward Health Care.

In 2016 Steward sold its hospital buildings to a property company, Medical Properties Trust, for 1.25 billion dollars and began renting them back. Part of that money was paid out to the owners. Cerberus sold its stake in 2020. Its spokesperson told the Boston Globe in 2024 that the firm's total profit was about 800 million dollars.

By then Steward ran more than 30 hospitals in several states and could not pay its rent or its suppliers. It filed for bankruptcy in May 2024. A report from a United States senator's office counted eight hospitals closed by Steward across four states between 2014 and 2024. In September 2024 the Senate voted unanimously to hold the chief executive in contempt for refusing to testify.

The steps are the ones in the previous slide. The owners were paid from the sale of the buildings, and the hospitals were left to pay the rent.
""", p="Massachusetts and Texas", y="2010 to 2024", at=(-84, 37), z=3.4, pins=[("Boston", "Steward's first hospitals, Boston"), ("Dallas", "Steward Health Care, Dallas"), ("Birmingham AL", "Medical Properties Trust, Birmingham")],
    add={"United States": 0}, reg=True, ex=["steward"], src=GLOBESTEW, pl=["steward", "cerberus", "mpt"]),
  S("Care Homes: The Study That Counted Deaths", """
One group of researchers set out to measure what fund ownership does to patients. They were economists at the Wharton School, New York University and the University of Chicago, and they used the records of the government health scheme for older Americans.

Their data covered more than 18,000 nursing homes between 2000 and 2017. Buyout funds had bought 1,674 of them. The researchers compared what happened to similar patients in homes that were bought and homes that were not.

They found that going to a fund-owned home raised the chance of dying in the short term by about 10 per cent. Across the twelve years they studied, that came to about 20,150 lives. They also found fewer nurses per resident and more use of sedating drugs.

The authors' own summary is cautious: they describe the effects as mixed, with harm to a subset of patients. Their explanation is the one this chapter began with. A home with new debts and rent to pay cuts its largest cost, which is staff.
""", p="United States", y="2000 to 2017", at="Chicago", z=3.2, add={"United States": 0}, ex=["nh20150"], src=BFINH, pl=["booth"]),
 ],
 src=[{"t": "Boston Globe, Cerberus confirms its profit on Steward (2 April 2024)", "u": GLOBESTEW}, {"t": "Brookings Institution, Lessons from the collapse of Steward Health Care", "u": BROOKSTEW},
      {"t": "Gupta, Howell, Yannelis and Gupta, Owner Incentives and Performance in Healthcare: Private Equity Investment in Nursing Homes (NBER Working Paper 28474)", "u": NBERNH}]))

FLOWS.append(F("pension", 4, "Your Pension and Your Savings",
 "The money shadow banks lend is collected from savers. Pension funds have long supplied it, and the rules were changed in 2026 to bring in ordinary retirement accounts.",
 """
The third meeting point is the one most people never see: their own savings.

Every loan and purchase in this map is made with money that came from somewhere. A large part of it comes from pension funds, which need to earn a return on contributions for decades. The managers of private funds have sold to pension funds for forty years. In 2025 they began to reach for a much larger pool: the individual retirement accounts that workers manage themselves.

This matters because private funds differ from ordinary investments in two ways that a saver feels directly. Their fees are several times higher. And the saver cannot always get the money out, because the things the fund owns, such as loans to private companies, cannot be sold quickly.
""",
 "The first slide follows the change in American law that opened workers' retirement accounts to private funds, from the order to the final rule. The second shows what was happening inside such funds in the same months: savers asking for their money and being limited in what they could take.",
 "In December 2026 the United States cleared the way for private funds in workers' retirement accounts. In the same year, funds of that kind were limiting how much savers could withdraw.",
 [
  S("The Retirement Account Door Opens", """
Most American workers save for retirement through an account at work called a 401(k). The employer picks a menu of funds and the worker chooses among them. Until recently the menus held almost nothing but ordinary funds of shares and bonds. Employers feared being sued if they offered anything riskier or more costly. About 4 per cent of plans included private investments.

On 7 August 2025 the President signed an order titled Democratizing Access to Alternative Assets for 401(k) Investors. It told the Department of Labor to remove the legal risk. The department proposed a rule on 30 March 2026 and made it final on 8 December 2026. An employer who follows a set process in choosing funds is now protected from lawsuits, whatever the funds contain.

The department says this gives workers the options pension funds already have. Critics say it moves savers who cannot judge these products into funds with high fees and no easy exit. The firms in the Owners chapter had pressed for the change for years.
""", p="Washington", y="2025 and 2026", at="Washington", z=4.4, pins=[("Washington", "Department of Labor")], add={"United States": 0}, ex=["k401"], src=DOL401, pl=["dol", "blackstone", "apollo"]),
  S("Funds That Limit the Exit", """
While the rule was being written, the funds built for ordinary savers were under strain.

The products in question are lending companies that sell shares to the public but are not traded on a stock exchange. A saver who wants out must ask the fund to buy the shares back, and the fund may refuse part of the request.

The Federal Reserve reported in November 2026 that requests to withdraw from these funds had been running high through the year. The funds had kept using their right to limit withdrawals. More money was leaving than arriving, and new money had slowed notably.

The Federal Reserve judged that this protected the system: a fund that can refuse to pay out is not forced to dump its loans. That is true, and it is also the point for a saver. In a bank, the public guarantee stands behind your money so that you can always have it. In these funds the safety comes from the opposite direction. The fund is safe because you may be told to wait.
""", p="United States", y="2026", at="New York", z=3.0, add={"United States": 0}, ex=["bdcgate"], src=FSR, pl=["fed", "blackstone", "blueowl"]),
 ],
 src=[{"t": "US Department of Labor, news release of 8 December 2026", "u": DOL401},
      {"t": "Board of Governors of the Federal Reserve System, Financial Stability Report, November 2026", "u": FSR}]))

FLOWS.append(F("street", 4, "The Loan on Your Phone",
 "For people banks turn away, a shadow lender may be the only lender. That is the best argument for the system, and the place where borrowers are least protected.",
 """
The last meeting point is the smallest loan.

A bank account, a credit history and a regular payslip are what a bank asks for. A large share of the world's people lack at least one. For them credit comes from somewhere else: a finance company, a pawnbroker, a pay-later scheme, and more and more often an app on a phone that approves a loan in minutes.

This is the strongest case made for shadow banking, and it is a fair one. These lenders reach people banks do not. The Board in Basel says in its own reports that lending outside banks supports borrowers who would otherwise go without.

The cost is that such borrowers have the fewest protections of anyone in this map. Their lender may be licensed by nobody.
""",
 "The first slide gives the fair case: where banks are thin on the ground, other lenders fill the space, and the map shows how large they are in countries the Basel count leaves out. The second gives the cost in one country, from its central bank's own inquiry into lending apps.",
 "Shadow lenders reach people banks refuse. India's central bank found that about 600 of the 1,100 lending apps on offer were illegal.",
 [
  S("The Fair Case: Lending Where Banks Do Not", """
The Board's count covers 29 economies. To see further, the map uses a World Bank series that measures the assets of financial firms other than banks against each country's yearly output, for every country that reports it.

The series shows this kind of finance is not only a feature of rich countries. In South Africa it equals 84 per cent of yearly output, in Thailand 60 per cent and in Morocco 59.5 per cent.

There are good reasons for it. A bank branch is costly to run where customers are poor or far apart. A finance company or a phone lender can make a small loan a bank would not bother with. In the United States, as an earlier chapter showed, nonbank companies make most of the home loans that go to Black and Hispanic families and to households on low incomes.

A fair account of shadow banking has to include this. For many people the alternative to a shadow lender is no loan. What they need to know is the price of the loan and who will help them if the lender cheats.
""", y="2015 to 2021", data="wbn", src=WBGFDD),
  S("Regional Example: India's Lending Apps", """
In January 2021 India's central bank, the Reserve Bank of India, set up a working group to look at loans sold through phone apps. Complaints had been rising: 2,562 reached the bank between January 2020 and March 2021.

The group searched the app stores available to Indian users of Android phones over two months. It found about 1,100 apps offering loans. About 600 of them were illegal. Some copied the names of real lenders. The group warned of fraud, identity theft and the unlawful collection of personal data.

The group reported in November 2021. It asked for a law against unlicensed digital lending and an agency to verify apps. A member of the group told reporters that apps, and not only the fake ones, had used illegal methods to collect debts.

The borrower in this case is as far from Basel as it is possible to be. The loan is a few thousand rupees, the lender is an app with no address, and the regulator learns it exists from a complaint.
""", p="India", y="2020 and 2021", at="Mumbai", z=3.8, pins=[("Mumbai", "Reserve Bank of India, Mumbai")], add={"India": 0}, reg=True, ex=["rbi600"], src=RBIAPPS, pl=["rbi"]),
 ],
 src=[{"t": "World Bank, Global Financial Development Database", "u": WBGFDD},
      {"t": "Jurist, India central bank working group recommends new law to prevent illegal digital lending (November 2021)", "u": RBIAPPS}]))

# =====================================================================================  PART 6
FLOWS.append(F("run", 5, "When It Breaks: 2008",
 "A shadow bank can suffer the same panic as a bank, with no insurance to stop it. In 2008 that happened across the whole system, and the public paid.",
 """
The first chapter listed three protections that banks have and shadow banks do without. This part shows what the absence means on the day it counts.

The danger common to every bank and every shadow bank is a run. A run happens when the people who supplied the money all want it back at once, while the firm has lent it out for years. No lender can meet that demand, however sound its loans. Deposit insurance was invented to stop runs on banks, and since it existed they have been rare.

Shadow banks were supposed not to need it. Their investors were professionals who had accepted the risk. September 2008 tested that idea. The investors ran, the firms could not pay, and governments decided within days that they could not let the losses fall where the rules said they should.

That decision is the most important fact about shadow banking. It has no formal protection, and it was rescued all the same.
""",
 "The first slide shows a run in small numbers, so that the two real events that follow are easy to read. The second is the day a money market fund failed to pay a dollar for a dollar. The third adds up what governments then spent on firms that were not banks and that they had never promised to protect.",
 "In September 2008 a run on shadow banks followed the failure of one investment firm. The United States guaranteed money market funds and authorised 182 billion dollars for one insurer.",
 [
  S("A Run Without a Queue", """
A fund has collected 100 dollars from savers and promised each of them their money back whenever they ask. It has lent the 100 dollars to businesses for five years.

Bad news arrives about one borrower. Thirty savers ask for their money in the same week. The fund has no cash, so it must sell some of its loans. Nobody wants to buy in a hurry, and it gets 80 cents for each dollar of loans. To raise 30 dollars it has to sell loans worth 37.50.

The remaining savers can now work out that the fund has 62.50 dollars of loans left and owes them 70. Whoever asks next will be paid, and whoever asks last will not. So they all ask at once.

Nobody stands in a line outside a building. The requests arrive by computer and the whole thing takes hours. The fund's loans may have been perfectly good. What ruined it was the promise to repay on demand money that it had tied up for years.
""", w=1),
  S("The Fund That Fell Below a Dollar", """
The Reserve Primary Fund was the oldest money market fund in the United States. On Friday 12 September 2008 it held 62.6 billion dollars. Of that, 785 million was in short loans to the investment firm Lehman Brothers.

Lehman went bankrupt on Monday 15 September. The loans were now worth almost nothing. They were just over one per cent of the fund, but its investors did not wait. By the next afternoon they had asked for about half the fund's money. At four o'clock on Tuesday the fund announced that a share was worth 97 cents instead of one dollar.

It was a small loss. The damage came from what it proved, which was that a money market fund could lose money. Companies and savers began pulling cash out of other such funds across the country, and the funds stopped lending to the banks and businesses that relied on them for day-to-day cash.

Researchers at the Federal Reserve Bank of New York later found that at least 29 funds had losses large enough to fall below a dollar, and were saved only by cash from the firms that ran them.
""", p="New York", y="September 2008", at="New York", z=4.4, pins=[("New York", "Reserve Primary Fund, New York")], add={"United States": 0}, ex=["rpf97"], src=RPFYALE, pl=["reserve"]),
  S("The Bill for Firms Nobody Had Promised to Save", """
On Friday 19 September 2008, three days after the fund's announcement, the United States Treasury said it would guarantee the one-dollar price of every money market fund that paid to join. It set aside up to 50 billion dollars from a public fund normally used to steady the currency. Overnight, a product with no insurance had been given insurance.

The same week the insurer AIG ran out of cash. It had sold banks around the world promises to cover their losses on bundled mortgages. The Federal Reserve and the Treasury went on to authorise 182.3 billion dollars to keep it standing, by the count of the auditors who work for Congress.

The same auditors found that the Federal Reserve's emergency loans to the financial system peaked at more than one trillion dollars late in 2008. A large part went to dealers and funds that had no right to borrow from a central bank.

The lesson firms drew is the one the next chapter tests: a shadow bank that is large enough will be treated as a bank when it fails.
""", p="Washington and New York", y="2008", at=(-75.5, 39.8), z=5.0, pins=[("Washington", "Treasury and Federal Reserve"), ("New York", "AIG, New York")], add={"United States": 0}, ex=["tre50", "aig182", "fed1tn"], src=GAOAIG, pl=["fed", "aig", "gao"]),
 ],
 src=[{"t": "Yale Program on Financial Stability, The Reserve Primary Fund (Journal of Financial Crises)", "u": RPFYALE}, {"t": "US Department of the Treasury, press release hp-1147 (19 September 2008)", "u": TREMMF},
      {"t": "US Government Accountability Office, GAO-11-616 (2011)", "u": GAOAIG}, {"t": "US Government Accountability Office, GAO-11-696 (2011)", "u": GAOFED}]))

FLOWS.append(F("again", 5, "It Kept Happening",
 "After 2008 the rules for banks were tightened and shadow banks grew. The same kind of failure has returned every few years, in a different corner each time.",
 """
It would be reasonable to assume that 2008 was dealt with. For banks, to a large extent, it was. For shadow banks the pattern has repeated, and each case in this chapter involved a kind of firm that officials had not been watching.

In 2020 it was funds selling government bonds. In 2021 it was one family's private investment office. In 2022 it was funds used by British pension schemes. Each time the trouble was traced to borrowed money that the authorities had not known about until the selling began. Twice a central bank had to step in.

None of these events was caused by a bank. In every one, the loss or the rescue landed on a bank or on the public.
""",
 "The three slides are three failures in three years. For each, the slide says which kind of shadow bank was involved, what the authorities had been unable to see beforehand, and who took the loss, because those three answers together are the argument of this map.",
 "Shadow banks needed central bank help in 2020 and again in Britain in 2022. In 2021 one private investment office cost banks more than 10 billion dollars in a week.",
 [
  S("March 2020: Everyone Sells at Once", """
When the pandemic shut economies in March 2020, companies and funds everywhere wanted cash at the same moment.

Money market funds faced withdrawals. Investment funds that had promised daily access had to sell bonds to pay departing investors. Hedge funds that had borrowed to hold United States government bonds were forced to sell them. For several days the market for those bonds, normally the easiest in the world to trade, stopped working properly.

Central banks stepped in, buying bonds and lending to funds and dealers. The Board in Basel reviewed the episode for the governments of the twenty largest economies that November. It concluded that without the central banks the stress would very likely have become much worse, and that the episode showed the need to make finance outside banks more resilient.

The banks themselves came through well. The new rules had made them stronger. The panic was in the part of the system those rules had not reached.
""", p="The whole world", y="March 2020", at="Basel", z=2.2, pins=[("Basel", "Financial Stability Board review, Basel")], ex=["mar2020"], src=FSBMAR, pl=["fsb", "fed"]),
  S("Regional Example: Archegos", """
Archegos Capital Management was the private investment office of one man, Bill Hwang, in New York. Because it managed only his family's money, it did not have to register as a fund or publish what it held.

The Securities and Exchange Commission later set out what happened. In March 2020 the firm was worth about 1.5 billion dollars. By March 2021 it was worth more than 36 billion. It had built huge positions in a handful of companies using contracts with banks that gave it the gains and losses on the shares without owning them. Each bank saw only its own contracts, and none of them knew the total.

When the shares fell that month the firm could not meet its margin calls and collapsed within days. The banks lost more than 10 billion dollars, and Credit Suisse alone lost 5.5 billion. Two years later Credit Suisse was taken over by its rival UBS.

In November 2024 a court sentenced Hwang to 18 years in prison for fraud and market manipulation and ordered him to repay more than nine billion dollars. He has appealed.
""", p="New York and Zurich", y="2020 to 2024", at=(-35, 46), z=2.4, pins=[("New York", "Archegos, New York"), ("Zurich", "Credit Suisse, Zurich")], arcs=[("New York", "Zurich")],
    add={"United States": 0, "Switzerland": 0}, reg=True, ex=["arch10"], src=DOJHWANG, pl=["archegos", "cs", "ubs", "nomura", "sec"]),
  S("Regional Example: Britain's Pension Funds", """
On 23 September 2022 the British government announced tax cuts funded by borrowing, and the price of its bonds dropped.

Company pension schemes in Britain held those bonds through funds that had borrowed against them. As prices fell, lenders demanded more security. Researchers at the Bank of England later put these demands at about 66 billion pounds in a few days. To raise the cash the funds sold bonds, which pushed prices down further and triggered more demands.

On 28 September the Bank of England announced that it would buy up to 65 billion pounds of long-dated government bonds over thirteen working days. It ended up buying 19.3 billion pounds, and the selling stopped. The Bank said afterwards that without its action many of these funds would have been left worth less than nothing.

The pensions of millions of workers had been tied to borrowed money. The central bank learned the scale from the fund managers themselves, in the days before it acted.
""", p="London", y="September 2022", at="London", z=4.6, pins=[("London", "Bank of England")], add={"United Kingdom": 0}, reg=True, ex=["boeldi"], src=BOEBU, pl=["boe"]),
 ],
 src=[{"t": "Financial Stability Board, Holistic Review of the March Market Turmoil (17 November 2020)", "u": FSBMAR},
      {"t": "US Attorney's Office, Southern District of New York, press release on the sentencing of Bill Hwang", "u": DOJHWANG},
      {"t": "Bank Underground, Lifting the lid on a liquidity crisis (18 July 2023)", "u": BOEBU}]))

FLOWS.append(F("today", 5, "The Cracks of the Last Three Years",
 "Since 2024 a Chinese lender has gone under owing tens of billions of dollars, two American borrowers have collapsed with banks' money inside them, and officials have begun to warn in public.",
 """
The failures in the last chapter were stopped quickly. The ones in this chapter are recent, and some are still running through the courts.

They are worth telling apart from the earlier ones. In 2008 and 2020 the problem was a sudden rush for cash. In these cases the problem is slower and simpler: loans that will not be repaid, hidden for a time by the privacy that shadow lending allows. A fund can go on valuing a bad loan at full price for as long as nobody outside can check.

The chapter ends with what the main watchdogs were saying at the end of 2026, and with the question that every case in this part of the map raises.
""",
 "The first slide is the largest shadow bank failure in China and shows what happens to savers where no rescue comes. The second is a pair of American collapses in 2025 that showed banks how much of their money was inside private lending. The third collects the warnings officials gave in 2026. The fourth draws the cases together and says who has paid each time.",
 "Zhongzhi failed in China owing up to 460 billion yuan. First Brands and Tricolor failed in the United States in 2025. By late 2026 the Federal Reserve was reporting record borrowing by hedge funds.",
 [
  S("Regional Example: Zhongzhi", """
Zhongzhi Enterprise Group, founded in Beijing in 1995, was one of the largest private financial groups in China. It took money from wealthy savers and from companies and lent it on, much of it to property developers. At its peak it managed more than 140 billion dollars.

China's property market turned down from 2021. In August 2023 one of Zhongzhi's companies began missing payments. In November 2023 the group wrote to its investors to say it was heavily insolvent. It put its debts at 420 to 460 billion yuan, up to about 64 billion dollars, against assets of about 200 billion yuan. The police opened a criminal investigation that month.

A court in Beijing accepted its bankruptcy on 5 January 2024. In February 2026 the court widened the case to 316 companies in the group, because their assets and debts were too tangled to separate.

No rescue came. The savers were wealthy individuals and companies, and they are now creditors in a liquidation where the assets cover less than half of the debts.
""", p="Beijing", y="2023 to 2026", at="Beijing", z=4.2, pins=[("Beijing", "Zhongzhi Enterprise Group, Beijing")], add={"China": 0}, reg=True, ex=["zz460"], src=ZZCAIXIN, pl=["zhongzhi", "nfra"]),
  S("Regional Example: First Brands and Tricolor", """
In September 2025 two American companies failed within weeks of each other.

Tricolor, based in Dallas, sold used cars and lent the buyers the money, mostly to people with little or no credit history. It is accused of pledging the same loans as security to more than one bank. First Brands made car parts and had grown by buying rivals with borrowed money, much of it arranged outside the public markets. It went bankrupt owing more than 10 billion dollars, and investigators began looking for 2.3 billion dollars that could not be accounted for.

The losses turned up at well-known names. JPMorgan Chase wrote off 170 million dollars on Tricolor. UBS reported more than 500 million dollars tied to First Brands, and a fund run by the investment bank Jefferies reported 715 million.

On a call with investors that October, JPMorgan's chief executive Jamie Dimon said: "when you see one cockroach, there are probably more." Private lenders replied that the banks' own checks had failed. Both statements can be true, and that is how the pipes described earlier work.
""", p="Texas and New York", y="September and October 2025", at=(-88, 38), z=3.6, pins=[("Dallas", "Tricolor, Dallas"), ("New York", "JPMorgan Chase, New York")],
    add={"United States": 0}, reg=True, ex=["fb10"], src=DIMON, pl=["tricolor", "jpm", "jefferies", "ubs"]),
  S("What the Watchdogs Were Saying in 2026", """
By 2026 the bodies at the top of this map were warning in plainer language than before.

In April the chair of the Board in Basel wrote to finance ministers that the risk of several weaknesses breaking at the same time had increased. In May the Board published its report on private credit, which said the sector had never been tested by a long downturn.

In November the Federal Reserve reported that hedge fund borrowing was at a record, that borrowing at the largest life insurers was historically high, and that savers were still being limited in what they could withdraw from private lending funds.

The same report measured a new source of debt. Borrowing in public markets linked to the building of artificial intelligence data centres had passed 1.1 trillion dollars by October 2026. It added that large deals were also being done in private credit, which made the true total hard to measure.

The officials who published these warnings do not have the power to act on most of them. The next chapters explain why.
""", p="Basel and Washington", y="2026", at=(-35, 46), z=2.4, pins=[("Basel", "Financial Stability Board"), ("Washington", "Federal Reserve")], ex=["warn26"], src=FSR, pl=["fsb", "fed"]),
  S("Who Has Paid Each Time", """
Put the cases of this part side by side.

In 2008 investors in money market funds were made whole by a Treasury guarantee, and the public authorised 182 billion dollars for one insurer. In 2020 central banks bought bonds so that funds could meet withdrawals. In 2022 the Bank of England bought bonds so that pension funds would not collapse. In each of these the firms were large and connected enough that the authorities judged a failure would hurt everyone.

Where no rescue came, the loss fell on those least able to see it coming: 800 billion yuan owed to small savers in China's lending platforms, and the creditors of Zhongzhi.

In the years between, the gains stayed private. Managers were paid their fees and their share of profits every year.

So shadow banking has turned out to carry a public guarantee after all. The guarantee is unwritten, nobody pays for it in advance, and it applies only to firms large enough to frighten a government.
""", data="chg", src=GAOAIG, pl=["fed", "boe"]),
 ],
 src=[{"t": "Caixin Global, China court widens Zhongzhi's bankruptcy case (9 February 2026)", "u": ZZCAIXIN}, {"t": "Fortune, Jamie Dimon issues private credit warning (15 October 2025)", "u": DIMON},
      {"t": "Fortune via AOL, Wall Street might be panicking over private credit (October 2025)", "u": FIRSTB},
      {"t": "Board of Governors of the Federal Reserve System, Financial Stability Report, November 2026", "u": FSR}]))

# =====================================================================================  PART 7
FLOWS.append(F("crime", 6, "The Dark End: Money That Is Not Asked Questions",
 "Banks must ask where a customer's money came from. Most shadow banks need not, and that gap is useful to people with money to hide.",
 """
Everything so far has been legal. This chapter is about the people who use the same openings on purpose.

A bank in almost every country must do three things with a new customer. It must find out who the customer really is, ask where the money came from, and report anything suspicious to the authorities. These duties are a nuisance to honest customers and a real obstacle to criminals.

Large parts of shadow banking were never given these duties, or were given them late. A private fund in the United States is still not required to check its investors in this way. Beyond the funds lies a layer that is not registered at all: networks that move money across the world on trust, with no bank in between.

Drug cartels, corrupt officials, tax evaders and fraudsters need what everyone else needs from finance, which is a way to move money and make it grow. They need to do it without being asked questions, and they go where the questions are fewest.
""",
 "The first slide shows the check that banks must make and how the equivalent rule for American fund managers has been postponed. The second reports what the Federal Bureau of Investigation wrote about private funds in a document that was not meant to be public. The third shows the unregistered networks that move drug money, with the sum American banks have reported. The fourth is the largest fraud at a firm that took the public's money without being a bank.",
 "American fund managers are not yet required to check investors for dirty money; the rule has been postponed to 2028. Banks reported 312 billion dollars of suspicious payments linked to underground Chinese networks in five years.",
 [
  S("The Check That Was Postponed", """
In August 2024 the United States Treasury's financial crime office, known as FinCEN, adopted a rule that would have made investment advisers, the firms that run funds, do what banks do. They would have had to set up a programme against money laundering and report suspicious activity. Money laundering means passing the proceeds of crime through enough hands that it looks legitimate. The rule was due to start on 1 January 2026.

On 21 July 2025 the Treasury announced it would postpone the rule and reconsider its scope. A final notice at the end of 2025 moved the start date to 1 January 2028 at the earliest.

In practice a private fund in the United States can still accept millions of dollars from a company registered on an island without being legally bound to find out which human being owns that company. The bank that handles the transfer sees only one fund sending money to another.

The Treasury's stated reason was to reduce the burden on the industry while it reviewed the rule. The delay was welcomed by the industry's law firms as a significant win.
""", p="Washington", y="2024 to 2028", at="Washington", z=4.4, pins=[("Vienna VA", "FinCEN"), ("Washington", "Treasury")], add={"United States": 0}, ex=["iaaml"], src=FINCENIA, pl=["fincen", "fatf"]),
  S("What the FBI Wrote", """
In May 2020 the Federal Bureau of Investigation circulated an intelligence bulletin inside American law enforcement. It became public that summer when hackers leaked a large set of police files, and the Reuters news agency reported it.

The bulletin's title was Threat Actors Likely Use Private Investment Funds To Launder Money, Circumventing Regulatory Tripwires. It said the Bureau had high confidence that criminals and foreign adversaries were using hedge funds and private equity funds to bring dirty money into the financial system. It said such funds had been used in fraud, organised crime and the evasion of sanctions. It pointed out that they take money from companies registered in places where the real owner can be hidden.

Lawyers for the fund industry replied that proven cases were rare and that the Bureau had misunderstood the business. The Bureau's point was that cases are rare because nobody is required to look.
""", p="Washington", y="May to July 2020", at="Washington", z=4.4, pins=[("Washington", "Federal Bureau of Investigation")], add={"United States": 0}, ex=["fbi2020"], src=FBIBULL, pl=["occrp", "fincen"]),
  S("Underground Banks", """
Some shadow banks have no licence, no office and no name. They are networks of traders and brokers who settle debts among themselves across borders.

The method is old. A customer hands cash to a broker in one country. The broker's partner in another country pays out the same amount to whoever the customer names. No money crosses the border. The two brokers square up later through trade or other customers going the opposite way.

In August 2025 FinCEN warned American banks about Chinese networks of this kind working for Mexican drug cartels. The cartels have dollars in cash from drug sales in the United States. Wealthy people in China want dollars abroad and are limited by law in how much they can send out. The networks match the two.

FinCEN examined 137,153 reports filed by financial firms from 2020 to 2024 that pointed to these networks. The reports covered about 312 billion dollars of suspicious activity. More than 53.7 billion dollars of it involved property.
""", p="United States, Mexico and China", y="2020 to 2025", at=(-100, 30), z=3.0, pins=[("Vienna VA", "FinCEN"), ("Mexico City", "Mexico")], add={"United States": 0, "Mexico": 0, "China": 0}, ex=["fincen312"], src=FINCENCMLN, pl=["fincen"]),
  S("Regional Example: FTX", """
FTX was a company for trading digital coins, run from the Bahamas by Sam Bankman-Fried. Customers around the world sent it ordinary money and left the balances there, as they would in a bank account. It was valued at tens of billions of dollars. It was not a bank, had no deposit insurance and was not inspected like one.

In November 2022 customers tried to withdraw and the money was not there. Prosecutors showed that billions of dollars of customer balances had been passed to a trading firm Bankman-Fried also owned, which used them for its own bets, for property and for political donations.

A jury in New York convicted him on seven counts in November 2023. In March 2024 he was sentenced to 25 years in prison and ordered to forfeit 11 billion dollars. The court found that customers had lost about 8 billion dollars.

The firm had taken deposits in all but name. Its customers learned that their money carried no protection only when they asked for it back.
""", p="The Bahamas and New York", y="2019 to 2024", at=(-76, 32), z=4.0, pins=[("Nassau", "FTX, Nassau"), ("New York", "Federal court, New York")], add={"Bahamas": 0, "United States": 0}, reg=True, ex=["ftx8"], src=DOJSBF, pl=["ftx"]),
 ],
 src=[{"t": "FinCEN, final rule postponing the investment adviser rule to 2028", "u": FINCENIA}, {"t": "OCCRP, BlueLeaks: FBI Aware Large Investment Funds Enable Money Laundering (21 July 2020)", "u": FBIBULL},
      {"t": "FinCEN, Advisory and Financial Trend Analysis on Chinese Money Laundering Networks (28 August 2025)", "u": FINCENCMLN},
      {"t": "US Department of Justice, press release on the sentencing of Samuel Bankman-Fried", "u": DOJSBF}]))

# =====================================================================================  PART 8
FLOWS.append(F("stays", 7, "Why It Stays",
 "Every weakness in this map has been described by officials in their own reports. Three things keep the system as it is: its size, its usefulness and the careers of the people who regulate it.",
 """
A reader who has come this far will have a question. The bodies in Basel have published the risks. National regulators have watched four rescues in fifteen years. Why has so little changed?

There is an honest answer on the side of the system, and it should be heard first. Shadow banks do lend to people and businesses that banks refuse. Spreading risk among many investors can be safer than piling it into a few banks. And the system is now so large that nobody knows how to shrink it without causing the crisis they are trying to avoid.

There is also a less comfortable answer. The firms that benefit are among the richest in the world. They employ former regulators, they fund campaigns, and they go to court. Between 2024 and 2026, in the country that matters most, almost every rule that would have reached them was struck down, withdrawn or postponed.
""",
 "The first slide gives the case for leaving shadow banks alone, in the words of the officials who make it. The second names senior officials who went to work for the firms they had overseen. The third lists, by date, what happened to the rules in the United States from 2024 to 2026, which shows the direction of travel better than any argument.",
 "Shadow banking is defended as useful and too large to unwind. From 2024 to 2026 the main American rules aimed at it were struck down, withdrawn or delayed.",
 [
  S("The Argument for Leaving It Alone", """
The case for shadow banking is made by the watchdogs themselves. The Board's report on private credit says such lending is essential for supporting real economic activity, particularly for borrowers that banks serve poorly. It notes that a fund whose investors are locked in for years cannot suffer a run in the way a bank can.

There is a second argument that is rarely said aloud. Banks benefit. They can pass their riskier lending to funds, earn fees for arranging it, and lend to the funds at lower risk to themselves.

The third argument is size. With more than half of the world's financial assets outside banks, any rule strict enough to shrink the sector would cut lending to businesses and households and lower the value of pension savings. Governments fear that outcome more than they fear the next rescue.

The map shows how far each country has gone down this road since 2008. The share held outside banks has risen in nearly every one. Each year it rises, the argument that nothing can be done gets stronger.
""", y="2008 to 2025", data="chg", ex=["shift"], src=PCR, pl=["fsb"]),
  S("The Door Between Office and Firm", """
The people who decide how shadow banks are treated often go on to work for them.

Timothy Geithner ran the Federal Reserve Bank of New York during the 2008 rescues and was then Treasury Secretary until 2013. In 2014 he became president of the buyout firm Warburg Pincus.

Ben Bernanke chaired the Federal Reserve from 2006 to 2014. In 2015 he became a senior adviser to Citadel, one of the largest hedge fund firms.

David Petraeus, a former head of the Central Intelligence Agency, joined the buyout firm KKR in 2013. Cerberus, the firm that owned Steward's hospitals, employed a former Vice President, Dan Quayle, and a former Treasury Secretary, John Snow.

None of this is illegal. What it does is shape the choices of officials still in their jobs. A regulator who expects to spend the second half of a career at one of these firms, at many times a public salary, has a reason to avoid becoming known as the person who made its life difficult.
""", p="Washington and New York", y="2013 to 2015", at=(-75.5, 39.8), z=5.0, pins=[("Washington", "Treasury and Federal Reserve"), ("New York", "Warburg Pincus, KKR and Cerberus")], arcs=[("Washington", "New York")],
    add={"United States": 0}, ex=["door"], src=REVDOOR, pl=["warburg", "citadel", "kkr", "cerberus", "fed"]),
  S("The Rules, 2024 to 2026", """
Here is what happened in the United States to the rules that touched shadow banks, in order.

<b>5 June 2024.</b> A court cancels the Securities and Exchange Commission's rules requiring private funds to report fees and performance to their investors.

<b>21 July 2025.</b> The Treasury postpones the rule requiring fund managers to check for dirty money. The new date is 2028.

<b>7 August 2025.</b> The President orders agencies to open workers' retirement accounts to private funds.

<b>December 2025.</b> Two bank regulators withdraw guidance from 2013 that had discouraged banks from making very highly indebted company loans.

<b>8 December 2026.</b> The Department of Labor's final rule protects employers who put private funds in retirement plans.

<b>10 December 2026.</b> The Financial Stability Oversight Council rewrites, for the third time, its guidance on naming risky firms. It has named none since 2014.

In the same thirty months the Board in Basel and the Federal Reserve published the warnings quoted in this map. The warnings and the rules moved in opposite directions.
""", p="Washington", y="2024 to 2026", at="Washington", z=4.4, pins=[("Washington", "Washington")], add={"United States": 0}, ex=["sec5th", "iaaml", "k401", "llg", "fsoc0"], src=LEVLEND, pl=["sec", "fincen", "dol", "fsoc"]),
 ],
 src=[{"t": "Financial Stability Board, Report on Vulnerabilities in Private Credit (6 May 2026)", "u": PCR}, {"t": "Fortune, 5 financial crisis regulators cashing in on new careers (16 April 2015)", "u": REVDOOR},
      {"t": "White & Case, Migration of corporate lending from banks to private credit", "u": LEVLEND}]))

FLOWS.append(F("whole", 7, "The Whole System in One View",
 "From a committee in Basel to a loan on a phone, each level explains the one below it.",
 """
The map has gone from the top of the system to the bottom and then through its failures. This last chapter puts the levels back together, so that each can be seen as a result of the one above.

It is worth doing because news about shadow banking arrives in pieces: a fund in trouble, a hospital closing, a new rule on retirement accounts, a warning from a central bank. Each piece is hard to judge alone. Set in its place on the ladder, it usually makes sense.
""",
 "The first slide walks down the whole ladder in one pass and names what each level passes to the next. The second shows the bodies that carry the most weight, which are the ones to watch when the next piece of news arrives.",
 "Rules that only advise, national watchdogs without powers, giant managers, funds registered elsewhere and bank money behind them lead to the lender at your door, and to a bill for the public when it fails.",
 [
  S("From Basel to Your Front Door", """
<b>At the top</b> a board in Basel counts the money and advises. Its decisions bind nobody, and it can see only part of what it counts.

<b>Below it</b> national watchdogs hold the real powers. In the largest market those powers have been split up, left unused or removed by courts.

<b>In that space</b> a few giant managers have grown. They run other people's savings for a fee, so the gains reach them every year and the losses fall on the savers.

<b>Their funds</b> are registered in small places far from where they are run, so no single authority sees a whole fund.

<b>Banks</b> supply much of the money, so risk pushed out of banks can return to them.

<b>At street level</b> the result is the mortgage company, the corporate landlord, the indebted hospital, the retirement account holding private loans and the lending app.

<b>When one fails</b> and it is large, the public rescues it. When it is small, its savers lose.

The rings show where the money sits. The shading shows how much of each country's finance is now held outside banks.
""", y="2025", at=(-40, 34), z=1.7, data="share", rings=1, src=GMR, pl=["fsb"]),
  S("The Bodies With the Most Weight", """
The map now shows only the bodies that carry the most weight in this system.

They fall into four groups. The first is the rule-writers: the Board and the Basel Committee in Basel, and in Washington the Federal Reserve, the Securities and Exchange Commission and the Financial Stability Oversight Council. What they do next to shadow banks matters more than anything else in this map.

The second is the largest managers: BlackRock, Blackstone, Apollo, KKR and Brookfield. Their choices decide where pension money goes.

The third is the regulators of the three registration centres, in Luxembourg, Dublin and the Cayman Islands, who see the funds the others cannot.

The fourth is the large banks that lend to all of them.

When the next shadow bank is in the news, ask three questions. Whose money was it? Who could see what it was doing? And if it fails, who will be asked to pay?
""", y="Today", top=1, src=GMR, pl=["fsb", "bcbs", "fed", "sec", "fsoc", "blackrock", "blackstone", "apollo", "kkr", "brookfield", "cssf", "cbi", "cima", "jpm"]),
 ],
 src=[{"t": "Financial Stability Board, Global Monitoring Report on Nonbank Financial Intermediation 2026", "u": GMR}]))
