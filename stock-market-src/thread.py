# -*- coding: utf-8 -*-
# "How the parts connect": one line through the bodies and things the story describes, following a share from the company that sells it
# to the people who end up holding it. Each stop names what it does; the line under it says how it is tied to the next stop.
# ch: the chapters in which the stop is the subject (it lights up there, and a click opens the first of them). pl: the kinds of body it stands for on the map.
STOPS = [
 dict(id="co", t="The company", d="Sells slices of itself once, and is paid only then.", link="hires, to price and sell its first shares", ch=["big", "ipo", "inside", "exit"], pl=[]),
 dict(id="bank", t="Investment banks", d="Set the first price, pick the buyers and take a fee.", link="who bring the shares to be listed on", ch=["ipo", "rigged"], pl=["t:bank"]),
 dict(id="exch", t="The exchange", d="A business that hosts the reselling and writes the listing rules.", link="licensed and watched, inside one country, by", ch=["doors", "big", "book", "brakes", "exit"], pl=["t:ex"]),
 dict(id="reg", t="Regulators", d="Approve listings and police fraud. Each one's reach ends at its border.", link="who also license, between you and the exchange", ch=["doors", "brakes", "rigged"], pl=["sec", "csrc", "sebi", "esma", "fsaj", "fca", "iosco", "ojk", "sfc"]),
 dict(id="broker", t="Your broker", d="Takes your order and passes it on.", link="who usually sends the order to", ch=["middle"], pl=["robinhood"]),
 dict(id="mm", t="Trading firms", d="Take the other side of the order and keep the gap between prices.", link="after which the trade is guaranteed by", ch=["middle", "rigged"], pl=[]),
 dict(id="clear", t="The clearing house", d="Stands between buyer and seller, and demands security from brokers.", link="and the share comes to rest in", ch=["settle"], pl=["t:clr"]),
 dict(id="depo", t="The depository", d="Holds the share in a firm's name, where it can be lent out.", link="mostly on behalf of", ch=["settle"], pl=["t:clr"]),
 dict(id="fund", t="Fund managers", d="Hold most shares for savers, and cast the votes.", link="who buy whatever is on the lists written by", ch=["products", "index", "owners"], pl=["t:am"]),
 dict(id="index", t="Index providers", d="Decide which companies and countries the funds must hold.", link="and all of that buying and selling produces", ch=["index", "products"], pl=["t:idx"]),
 dict(id="price", t="The price", d="The last trade, applied to every share, and leaned on from several sides.", link="which, when it falls far enough, is caught by", ch=["price", "contracts", "book", "inside", "crash"], pl=[]),
 dict(id="cb", t="Central banks and governments", d="Lend or buy with public money to stop a fall.", link="to the gain of", ch=["rescue", "crash"], pl=["fed", "boj", "hkma"]),
 dict(id="hold", t="Whoever holds the shares", d="In America the richest tenth of households holds 88 per cent.", link="", ch=["owners", "rigged", "rescue", "gains"], pl=[]),
]
def build(PLAY, flow_ids):
    keys = {p["k"] for p in PLAY}; types = {p["t"] for p in PLAY}; out = []
    for s in STOPS:
        pl = []
        for x in s["pl"]:
            if x.startswith("t:"):
                assert x[2:] in types, x; pl += [p["k"] for p in PLAY if p["t"] == x[2:]]
            else:
                assert x in keys, x; pl.append(x)
        for c in s["ch"]: assert c in flow_ids, c
        out.append({"id": s["id"], "t": s["t"], "d": s["d"], "link": s["link"], "ch": s["ch"], "pl": sorted(set(pl))})
    for fid in flow_ids:
        assert fid == "chain" or any(fid in s["ch"] for s in STOPS), ("chapter lights no stop", fid)
    return out
