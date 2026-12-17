# Hover definitions (matched exactly as written, longest first) and the chain diagram's groups.
G = {}
def g(words, text):
    for w in words: G[w] = text
g(["shadow bank", "shadow banks", "Shadow banks"], "A firm that does a bank's work of taking in money and lending it out, without a banking licence and outside the rules for banks.")
g(["non-bank", "non-banks", "Non-bank"], "A financial firm that is not a licensed bank: a fund, insurer, pension fund, finance company or dealer.")
g(["deposit", "deposits"], "Money placed with a bank that the bank must repay on request or at a set date.")
g(["deposit insurance"], "A public promise to repay a bank's savers, up to a limit, if the bank fails. Banks pay premiums for it.")
g(["central bank", "central banks"], "The public bank that issues a country's money, sets its main interest rate and lends to banks in an emergency.")
g(["lender of last resort"], "The central bank's role of lending cash to sound banks when nobody else will, so that they need not sell loans in a panic.")
g(["capital"], "The part of a bank's or firm's funds that belongs to its owners. Losses fall on it first, before depositors or lenders.")
g(["bank run"], "A rush by savers or lenders to take their money out before others do, which can sink even a sound bank.")
g(["money market fund", "money market funds", "Money market funds"], "A fund that lends for days or weeks and aims to keep each share worth exactly one unit of currency. It works like a bank account and is not insured.")
g(["hedge fund", "hedge funds", "Hedge funds"], "An investment fund open only to institutions and the wealthy, lightly regulated, that usually trades with borrowed money.")
g(["family office"], "A firm that manages one wealthy family's money. It is excused most reporting rules.")
g(["private credit"], "Lending by funds directly to companies, with no bank in between and no trading of the loan.")
g(["private equity"], "Funds that buy whole companies, usually with borrowed money, to sell later at a profit.")
g(["leveraged buyout", "leveraged buyouts", "buyout", "buyouts"], "The purchase of a company mostly with borrowed money that the company itself must repay.")
g(["leverage", "Leverage"], "The use of borrowed money to make an investment larger than one's own funds allow. It multiplies gains and losses.")
g(["margin call", "margin calls"], "A lender's demand that a borrower put up more cash at once because the assets securing the loan have fallen in value.")
g(["prime broker"], "The department of a bank that lends to hedge funds and handles their trades.")
g(["repo", "Repo", "repurchase agreement"], "A short loan, usually overnight, made by selling a bond and agreeing to buy it back the next day for slightly more.")
g(["haircut"], "The gap between the value of a bond and the amount a lender will lend against it. It is the lender's safety margin.")
g(["securitisation", "Securitisation"], "Selling a bundle of loans to a paper company that pays for them by issuing bonds, so that the loans can be traded.")
g(["special purpose vehicle"], "A company with no staff or business of its own, set up only to hold assets such as a bundle of loans.")
g(["structured investment vehicle", "structured investment vehicles"], "A company set up by a bank, outside its accounts, to hold long-term bonds paid for with short-term borrowing.")
g(["rating agency", "rating agencies"], "A firm that grades how likely a bond is to be repaid. It is paid by the firm selling the bond.")
g(["credit default swap", "credit default swaps"], "A contract in which one side pays a yearly fee and the other pays up if a named bond is not repaid. It works as insurance on the bond.")
g(["swap", "swaps", "Swaps"], "A private contract whose payments depend on something else, such as an interest rate, a share price or whether a bond is repaid.")
g(["total return swap", "total return swaps"], "A contract under which a bank holds shares and passes all their gains and losses to a client, who puts up only part of the value.")
g(["futures contract"], "An agreement to buy or sell something at a set price on a set future date.")
g(["bond", "bonds"], "A loan that can be bought and sold. The borrower pays interest and repays the amount on a fixed date.")
g(["default", "defaults", "defaulted"], "Failure to pay a debt when it is due.")
g(["payment in kind"], "Adding unpaid interest to the amount of a loan in place of paying it in cash.")
g(["asset manager", "asset managers"], "A firm that invests other people's money for a yearly fee.")
g(["investment fund", "investment funds", "Investment funds"], "A pool of many investors' money, invested together by a manager.")
g(["pension fund", "pension funds", "Pension funds"], "A fund that invests workers' and employers' contributions to pay pensions later.")
g(["annuity", "annuities"], "A contract with an insurer that turns a sum of savings into a fixed income, usually for retirement.")
g(["reinsurer", "reinsurers", "reinsurance"], "An insurer of insurers: a company that takes over another insurer's obligations, and the assets behind them, for a fee.")
g(["broker-dealer", "broker-dealers", "Broker-dealers"], "A firm that trades securities for clients and for itself, and lends against them.")
g(["finance company", "finance companies", "Finance companies"], "A firm that lends to households or businesses, for cars or equipment for example, without taking deposits.")
g(["trust company", "trust companies", "Trust companies"], "A firm that manages money on behalf of others. In China, trust companies take wealthy investors' money and lend it on.")
g(["liability-driven investment"], "A way for pension schemes to hold assets that move in step with what they owe. In Britain it was often done with borrowed money.")
g(["carried interest"], "A fund manager's share of the fund's profits, usually a fifth.")
g(["business development company"], "An American fund that lends to private companies, may be sold to individual investors and pays no company tax if it distributes most of its income.")
g(["narrow measure"], "The Financial Stability Board's count of non-bank activity that works like banking and could be run on.")
g(["regulatory arbitrage"], "Arranging business so that it falls under the lighter of two sets of rules.")
g(["offshore"], "Registered in a place, usually small, chosen for its low taxes and light rules, away from where the business is really run.")
g(["subsidy"], "A benefit given at public expense, in cash or by bearing a risk for free.")
g(["premium", "premiums"], "The regular payment made for insurance.")
g(["collateral"], "Something of value pledged to a lender, who may take it if the loan is not repaid.")
g(["wound up", "liquidation", "liquidated"], "Closed down, with what the firm owns sold to pay what it owes.")
g(["insolvent", "insolvency"], "Unable to pay debts as they fall due, or owing more than is owned.")
g(["nationalised"], "Taken into ownership by the state.")
g(["indicted"], "Formally charged with a serious crime in the United States.")
g(["stablecoin", "stablecoins"], "A digital token that its issuer promises will always be worth one unit of a currency, usually the dollar.")
g(["hawala", "Hawala"], "An old system for sending money through a network of brokers who pay out on trust and settle with each other later.")
g(["money laundering", "launder", "laundering"], "Passing the proceeds of crime through transactions that make the money look legitimate.")
g(["insider trading", "Insider trading"], "Buying or selling shares using important information the public does not have, obtained in breach of a duty to keep it secret.")
g(["payday loan", "payday lender", "payday lenders"], "A small loan for a few weeks, repaid from the borrower's next wages, for a fee that amounts to a very high yearly rate.")
g(["wealth management product", "wealth management products"], "In China, a savings product sold by a bank or trust that pays more than a deposit and is kept off the bank's books.")
g(["entrusted loan", "entrusted loans"], "In China, a loan from one company to another arranged through a bank, which acts only as go-between.")
g(["peer-to-peer lending"], "Lending arranged through a website that matches people with savings to people who want loans.")
g(["supply-chain finance"], "Paying a company's suppliers early, at a discount, and collecting the full amount from the company later.")
g(["crore"], "An Indian unit of ten million. A thousand crore rupees is ten billion rupees.")
g(["remittances"], "Money sent home by people working abroad.")
g(["endowment", "endowments"], "A fund of donated money that a university or charity invests and lives off.")
g(["notional"], "The face amount on which a contract's payments are calculated, as distinct from the money actually at risk.")
g(["rebate", "rebates"], "Part of a payment handed back to the payer.")
g(["subsidise", "subsidised"], "To bear part of a cost on someone else's behalf, usually at public expense.")

# The chain in one column: groups, and in each the links (key, name, what it does in relation to the rest).
DG = [
 ["Whose Money", [
  ["saver", "Households", "wages and savings, paid into pensions, insurers and funds"],
  ["pension", "Pension funds", "hold retirement savings for decades and hand them to managers"],
  ["insurer", "Life insurers", "hold annuity savings; many now owned by private lenders"],
  ["mmf", "Money market funds", "take cash that can be withdrawn any day and lend it for weeks"]]],
 ["Who Manages It", [
  ["am", "Asset managers", "run the funds; a few firms hold most of the money"],
  ["fund", "Investment funds", "promise cash on demand against assets that may not sell"],
  ["hedge", "Hedge funds", "trade with borrowed money, lightly reported"],
  ["pe", "Buyout firms", "buy companies with debt placed on the company"],
  ["pcfund", "Private credit funds", "lend directly and value the loans themselves"]]],
 ["Who Lends to the Lenders", [
  ["bank", "Banks", "fund the funds, because it needs less capital than lending directly"],
  ["prime", "Prime brokers", "the bank departments that lend to hedge funds"],
  ["repo", "Repo market", "overnight loans against bonds, renewed each morning"],
  ["swap", "Swaps", "contracts that give the bet without showing the borrowing"],
  ["capital", "Capital rules", "apply to banks and stop at the bank's door"]]],
 ["How Loans Are Repackaged", [
  ["lender", "Loan makers", "make the loan, sell it on and stop caring if it is repaid"],
  ["spv", "Paper companies", "buy bundles of loans and issue bonds in slices"],
  ["siv", "Off-book vehicles", "held banks' bonds outside their accounts until 2008"],
  ["rater", "Rating agencies", "grade the slices, paid by the seller"],
  ["cds", "Credit default swaps", "insurance on bonds with nothing set aside"],
  ["ldi", "Leveraged pension funds", "borrowed against government bonds for pension schemes"]]],
 ["Who Borrows", [
  ["company", "Companies", "bought with debt, paying the interest from their earnings"],
  ["worker", "Staff", "lose jobs when the debt cannot be paid"],
  ["borrower", "Households", "pay the highest rates where no bank will lend"],
  ["retail", "Non-bank lenders", "payday, car, mortgage and phone lenders at the retail end"],
  ["trust", "Trusts and wealth products", "the Chinese route round bank lending limits"]]],
 ["Where the Rules Stop", [
  ["offshore", "Offshore registers", "where funds and promises are booked, beyond easy reach"],
  ["taxoffice", "Tax law", "leaves funds untaxed and managers' gains lightly taxed"],
  ["lobby", "Trade bodies", "argue, sue and delay to keep the exemptions"],
  ["court", "Courts", "have struck down the naming of firms and the fee rules"],
  ["regulator", "Regulators", "count what they can see and say they cannot see enough"]]],
 ["Outside the Law, and New", [
  ["underground", "Underground banks", "move criminal and restricted money with no records"],
  ["stable", "Stablecoins", "dollar tokens that work like uninsured money funds"],
  ["cryptolender", "Crypto lenders", "took deposits and paid interest with no licence"]]],
 ["Who Rescues", [
  ["centralbank", "Central banks", "have stepped in for firms they do not supervise, five times since 1998"]]],
]
