# -*- coding: utf-8 -*-
# The bird's-eye diagram: two charts of every entity and step the story names.
# Each box: id, name, a short line saying what it does in relation to the rest, its place in the grid (column, row),
# and the bodies on the map it stands for (by key, or by type with "t:").
W, H, GX, GY = 172, 50, 196, 72   # box size and grid spacing, in diagram units

CHARTS = [
 {"id": "S", "t": "The structure", "d": "Who is who: the bodies that make up the market, from the regulators at the top to the savers at the bottom.",
  "cols": None,
  "nodes": [
   ("iosco", "IOSCO", "World club of regulators; sets standards, cannot enforce", 0.5, 0, ["iosco"]),
   ("reg", "Securities regulators", "License exchanges and brokers, police fraud, can halt trading", 0, 1, ["sec", "csrc", "fsaj", "sebi", "fca", "ojk", "esma", "sfc"]),
   ("cb", "Central banks", "Lend in a crisis, and sometimes buy shares or bonds", 1, 1, ["fed", "boj", "hkma"]),
   ("exch", "Exchanges", "Keep the order book, write listing rules, earn fees", 0, 2, ["t:ex"]),
   ("idxp", "Index providers", "Write the lists that index funds must copy", 1, 2, ["t:idx"]),
   ("clr", "Clearing and settlement", "Guarantee each trade, then move shares and cash", 0, 3, ["t:clr"]),
   ("ibank", "Investment banks", "Price and sell new shares; publish research", 1, 3, ["t:bank"]),
   ("brok", "Brokers", "Hold your account and pass your order on", 0, 4, ["robinhood"]),
   ("mm", "Market makers", "Always quote a buying and a selling price; keep the gap", 1, 4, []),
   ("offx", "Off-exchange venues", "Fill orders away from the public order book", 0, 5, ["cboe"]),
   ("co", "Listed companies", "Sell shares once; then report, buy back and pay out", 1, 5, []),
   ("fund", "Fund managers", "Pool savers' money, buy the shares, cast the votes", 0, 6, ["t:am"]),
   ("saver", "Savers and traders", "Own shares directly or through funds and pensions", 1, 6, []),
   ("comp", "Compensation schemes", "Pay out if a firm fails, not if prices fall", 0, 7, ["sipc"]),
   ("wfeb", "Exchanges' federation", "Collects and publishes the exchanges' figures", 1, 7, ["wfe"]),
  ],
  "edges": [("iosco", "reg"), ("reg", "exch"), ("reg", "brok"), ("reg", "clr"), ("reg", "ibank"), ("cb", "clr"), ("cb", "ibank"),
            ("exch", "brok"), ("exch", "mm"), ("idxp", "fund"), ("clr", "brok"), ("clr", "mm"), ("ibank", "co"), ("exch", "co"),
            ("brok", "saver"), ("mm", "brok"), ("offx", "brok"), ("offx", "mm"), ("fund", "saver"), ("fund", "co"), ("comp", "saver"), ("wfeb", "exch")]},
 {"id": "W", "t": "How it works", "d": "The inner workings: what is traded, how a company gets in and out, the path of one trade, what bends the price, what happens in a crash, and who gains.",
  "cols": ["What is traded", "Getting in and out", "One trade", "What bends the price", "When it breaks", "Who gains"],
  "nodes": [
   ("share", "The share", "A vote, a possible dividend, a claim on what is left", 0, 0, []),
   ("classes", "Classes of share", "Founders' shares can carry many votes each", 0, 1, []),
   ("fundu", "Funds and ETFs", "Hold many shares at once for many savers", 0, 2, ["t:am"]),
   ("index", "The index", "A list a fund copies, written by a private firm", 0, 3, ["t:idx"]),
   ("deriv", "Options and futures", "Bets on a price without owning the share", 0, 4, ["cboe"]),
   ("bonds", "Bonds and packaged products", "Loans, convertibles, and bets wrapped as notes", 0, 5, []),
   ("esop", "Employee shares", "Pay and savings held in the employer", 0, 6, []),
   ("priv", "The private company", "Owned by founders and backers before listing", 1, 0, []),
   ("route", "The route in", "Flotation, direct listing or SPAC", 1, 1, ["t:bank"]),
   ("offer", "The offer price", "Set in private by the banks the night before", 1, 2, ["t:bank"]),
   ("firstday", "The first day", "The jump goes to buyers the banks chose", 1, 3, []),
   ("lockup", "The lock-up ends", "Insiders free to sell, usually after 180 days", 1, 4, []),
   ("exit", "The way out", "Takeover, buyout or delisting", 1, 5, []),
   ("order", "The order", "Market order: now. Limit order: this price or better", 2, 0, []),
   ("broker", "The broker", "Routes the order to a venue", 2, 1, ["robinhood"]),
   ("venue", "The venue", "Exchange, market maker or off-exchange pool", 2, 2, ["t:ex"]),
   ("book", "The order book", "Bids, asks and the spread between them", 2, 3, []),
   ("price", "The price", "The last trade, applied to every share", 2, 4, []),
   ("clear", "Clearing", "The clearing house guarantees; brokers post margin", 2, 5, ["dtcc"]),
   ("settle", "Settlement", "Shares and cash move a day later", 2, 6, ["t:clr"]),
   ("hold", "Holding and lending", "Held in a nominee's name; may be lent out", 2, 7, ["dtcc", "euroclear"]),
   ("buyb", "Buybacks", "The company buys its own shares", 3, 0, []),
   ("earn", "Managed earnings", "Results smoothed to meet forecasts", 3, 1, []),
   ("analy", "Analysts", "Forecasts and ratings, from the banks", 3, 2, ["t:bank"]),
   ("insid", "Insiders", "Executives and officials who know more", 3, 3, []),
   ("short", "Short sellers", "Borrow and sell; gain if the price falls", 3, 4, []),
   ("passive", "Index funds' buying", "Buy whatever is on the list, at any price", 3, 5, ["t:am"]),
   ("classif", "Index decisions", "Joining a list, or a country's class, moves billions", 3, 6, ["msci", "spdji", "ftse"]),
   ("margin", "Margin calls", "Lenders demand cash as prices fall", 4, 0, []),
   ("forced", "Forced selling", "Sales by those with no choice push prices lower", 4, 1, []),
   ("brakes", "Brakes", "Circuit breakers, daily limits, closures", 4, 2, ["t:ex"]),
   ("rescue", "Rescue", "A central bank lends, or a government buys", 4, 3, ["fed", "boj", "hkma"]),
   ("whole", "Who is made whole", "Those still holding, in proportion to holdings", 4, 4, []),
   ("owners", "The owners", "The richest tenth holds most household shares", 5, 0, ["t:am"]),
   ("pay", "Pay in shares", "Executives paid mostly in stock", 5, 1, []),
   ("early", "First in line", "Clients given flotation shares at the offer price", 5, 2, ["t:bank"]),
   ("fast", "The fastest traders", "Speed, data and the public's orders", 5, 3, []),
   ("small", "Small traders and savers", "Buy late, mostly lose, last to know", 5, 4, []),
  ],
  "edges": [("share", "classes"), ("share", "fundu"), ("fundu", "index"), ("deriv", "bonds"),
            ("priv", "route"), ("route", "offer"), ("offer", "firstday"), ("firstday", "lockup"), ("lockup", "exit"),
            ("order", "broker"), ("broker", "venue"), ("venue", "book"), ("book", "price"), ("price", "clear"), ("clear", "settle"), ("settle", "hold"),
            ("buyb", "earn"), ("earn", "analy"), ("analy", "insid"), ("insid", "short"), ("short", "passive"), ("passive", "classif"),
            ("margin", "forced"), ("forced", "brakes"), ("brakes", "rescue"), ("rescue", "whole"),
            ("owners", "pay"), ("pay", "early"), ("early", "fast"), ("fast", "small"), ("whole", "owners")]},
]

def build(PLAY):
    """Lays out both charts and resolves each box's bodies. Returns the data the page needs."""
    out = []; ids = {}
    for ch in CHARTS:
        nodes = []; heads = []
        if ch["cols"]:   # sections stacked top to bottom, two boxes to a row, so the chart suits a tall, narrow panel
            y = 8; place = {}
            for si, title in enumerate(ch["cols"]):
                heads.append({"t": title, "x": 8 + GX - (GX - W) / 2, "y": y + 16}); y += 28
                sec = sorted([n for n in ch["nodes"] if n[3] == si], key=lambda n: n[4])
                for j, n in enumerate(sec): place[n[0]] = (8 + (j % 2) * GX, y + (j // 2) * GY)
                y += ((len(sec) + 1) // 2) * GY + 6
        for nid, name, sub, cx, cy, pl in ch["nodes"]:
            ks = []
            for k in pl:
                if k.startswith("t:"): ks += [p["k"] for p in PLAY if p["t"] == k[2:]]
                else:
                    assert any(p["k"] == k for p in PLAY), (nid, k); ks.append(k)
            assert nid not in ids, nid; ids[nid] = ch["id"]
            x, y = place[nid] if ch["cols"] else (8 + cx * GX, 8 + cy * GY)
            nodes.append({"id": nid, "n": name, "s": sub, "x": round(x), "y": round(y), "pl": sorted(set(ks))})
        by = {n["id"]: n for n in nodes}
        for a, b in ch["edges"]: assert a in by and b in by, (a, b)
        wmax = max(n["x"] for n in nodes) + W + 8; hmax = max(n["y"] for n in nodes) + H + 10
        out.append({"id": ch["id"], "t": ch["t"], "d": ch["d"], "cols": ch["cols"] or [], "gx": GX, "w": wmax, "h": hmax, "bw": W, "bh": H,
                    "heads": heads, "nodes": nodes, "edges": [list(e) for e in ch["edges"]]})
    return out, ids
