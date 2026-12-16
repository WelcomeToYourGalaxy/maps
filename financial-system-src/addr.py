# Street addresses of headquarters, written from the bodies' own published addresses; geocoded with OpenStreetMap's Nominatim by geo2.py.
A = {
"axa": "25 Avenue Matignon, Paris", "pingan": "Ping An Finance Centre, Futian, Shenzhen", "chinalife": "16 Financial Street, Xicheng, Beijing",
"prudential": "751 Broad Street, Newark", "metlife": "200 Park Avenue, New York", "nipponlife": "Imabashi 3-5-12, Chuo-ku, Osaka", "zurichins": "Mythenquai 2, Zürich",
"generali": "Piazza Duca degli Abruzzi 2, Trieste", "munichre": "Königinstraße 107, München", "swissre": "Mythenquai 50, Zürich", "lloyds": "1 Lime Street, London",
"aig": "1271 Avenue of the Americas, New York", "lic": "Jeevan Bima Marg, Nariman Point, Mumbai", "aia": "1 Connaught Road Central, Hong Kong", "manulife": "200 Bloor Street East, Toronto",
"lgim": "1 Coleman Street, London", "gpif": "Toranomon Hills Mori Tower, Minato, Tokyo", "nbim": "Bankplassen 2, Oslo", "nps": "180 Giji-ro, Deokjin-gu, Jeonju",
"tsp": "77 K Street NE, Washington", "abp": "Oude Lindestraat 70, Heerlen", "calpers": "400 Q Street, Sacramento", "cpp": "1 Queen Street East, Toronto",
"aussuper": "130 Lonsdale Street, Melbourne", "epfo": "Bhikaiji Cama Place, New Delhi", "vanguard": "100 Vanguard Boulevard, Malvern, Pennsylvania", "fidelity": "245 Summer Street, Boston",
"capital": "333 South Hope Street, Los Angeles", "amundi": "91 Boulevard Pasteur, Paris", "pimco": "650 Newport Center Drive, Newport Beach", "invesco": "1331 Spring Street NW, Atlanta",
"troweprice": "1307 Point Street, Baltimore", "franklin": "1 Franklin Parkway, San Mateo", "kkr": "30 Hudson Yards, New York", "carlyle": "1001 Pennsylvania Avenue NW, Washington",
"brookfield": "181 Bay Street, Toronto", "ares": "1800 Avenue of the Stars, Los Angeles", "eqt": "Regeringsgatan 25, Stockholm", "tpg": "301 Commerce Street, Fort Worth",
"blueowl": "399 Park Avenue, New York", "citadelsec": "200 South Biscayne Boulevard, Miami", "citadel": "200 South Biscayne Boulevard, Miami", "virtu": "1633 Broadway, New York",
"janestreet": "250 Vesey Street, New York", "schwab": "3000 Schwab Way, Westlake, Texas", "ibkr": "1 Pickwick Plaza, Greenwich", "robinhood": "85 Willow Road, Menlo Park",
"nomura": "Nihonbashi 1-chome 13-1, Chuo, Tokyo", "tpicap": "135 Bishopsgate, London", "ice": "5660 New Northside Drive, Atlanta", "nasdaq": "151 West 42nd Street, New York",
"cme": "20 South Wacker Drive, Chicago", "lseg": "10 Paternoster Square, London", "dboerse": "Mergenthalerallee 61, Eschborn", "euronext": "Beursplein 5, Amsterdam",
"hkex": "Exchange Square, 8 Connaught Place, Hong Kong", "jpx": "Nihonbashi Kabutocho 2-1, Chuo, Tokyo", "szse": "2012 Shennan Avenue, Futian, Shenzhen", "six": "Pfingstweidstrasse 110, Zürich",
"cboe": "433 West Van Buren Street, Chicago", "asx": "20 Bridge Street, Sydney", "jse": "2 Gwen Lane, Sandown, Sandton", "tmx": "100 Adelaide Street West, Toronto",
"sgx": "2 Shenton Way, Singapore", "lch": "33 Aldgate High Street, London", "lchsa": "18 Rue du Quatre-Septembre, Paris", "iceclearcredit": "353 North Clark Street, Chicago",
"iceclear": "60 Chiswell Street, London", "eurexclearing": "Mergenthalerallee 61, Eschborn", "occ": "125 South Franklin Street, Chicago", "jscc": "Nihonbashi Kabutocho 2-1, Chuo, Tokyo",
"ccil": "College Lane, Dadar West, Mumbai", "nasdaqclearing": "Tullvaktsvägen 15, Stockholm", "kdpwccp": "Książęca 4, Warszawa", "ecc": "Augustusplatz 9, Leipzig",
"bmeclearing": "Plaza de la Lealtad 1, Madrid", "cdcc": "1190 Avenue des Canadiens-de-Montréal, Montréal", "dtcc": "55 Water Street, New York", "euroclear": "Boulevard du Roi Albert II 1, Bruxelles",
"clearstream": "42 Avenue John F. Kennedy, Luxembourg", "csdc": "17 Taipingqiao Street, Xicheng, Beijing", "nsdl": "Kamala Mills Compound, Lower Parel, Mumbai", "cdsl": "Marathon Futurex, Lower Parel, Mumbai",
"ksd": "40 Munhyeongeumyung-ro, Nam-gu, Busan", "nsdru": "12 Spartakovskaya Street, Moscow", "caceis": "89 Rue Gabriel Péri, Montrouge", "bbh": "140 Broadway, New York",
"tch": "1114 Avenue of the Americas, New York", "fedwire": "Eccles Building, Constitution Avenue NW, Washington", "t2": "Sonnemannstraße 20, Frankfurt am Main", "chaps": "Threadneedle Street, London",
"bojnet": "Nihonbashi Hongokucho 2-1-1, Chuo, Tokyo", "spfs": "12 Neglinnaya Street, Moscow", "npci": "Bandra Kurla Complex, Mumbai", "pix": "Banco Central do Brasil, Setor Bancário Sul, Brasília",
"visa": "300 Toni Stone Crossing, San Francisco", "mastercard": "2000 Purchase Street, Purchase, New York", "amex": "200 Vesey Street, New York", "jcb": "Minami-Aoyama 5-1-22, Minato, Tokyo",
"paypal": "2211 North First Street, San Jose", "tenpay": "Tencent Binhai Mansion, Nanshan, Shenzhen", "mpesa": "Safaricom House, Waiyaki Way, Nairobi", "westernunion": "7001 East Belleview Avenue, Denver",
"stripe": "354 Oyster Point Boulevard, South San Francisco", "adyen": "Simon Carmiggeltstraat 6, Amsterdam", "sp": "55 Water Street, New York", "moodys": "250 Greenwich Street, New York",
"fitch": "300 West 57th Street, New York", "dbrs": "181 University Avenue, Toronto", "jcr": "Ginza 5-15-8, Chuo, Tokyo", "msci": "250 Greenwich Street, New York",
"bloomberg": "731 Lexington Avenue, New York", "deloitte": "1 New Street Square, London", "pwc": "1 Embankment Place, London", "ey": "1 More London Place, London",
"kpmg": "Laan van Langerhuize 1, Amstelveen", "experian": "Newenham House, Malahide Road, Dublin", "equifax": "1550 Peachtree Street NW, Atlanta", "transunion": "555 West Adams Street, Chicago",
"bcbs": "Centralbahnplatz 2, Basel", "fsb": "Centralbahnplatz 2, Basel", "cpmi": "Centralbahnplatz 2, Basel", "iais": "Centralbahnplatz 2, Basel", "iadi": "Centralbahnplatz 2, Basel",
"gleif": "St. Alban-Vorstadt 5, Basel", "iosco": "Calle Oquendo 12, Madrid", "ifrs": "7 Westferry Circus, London", "fasb": "801 Main Avenue, Norwalk", "isda": "10 East 53rd Street, New York",
"icma": "Dreikönigstrasse 8, Zürich", "fatf": "2 Rue André Pascal, Paris", "iif": "1333 H Street NW, Washington", "sec": "100 F Street NE, Washington", "cftc": "1155 21st Street NW, Washington",
"occreg": "400 7th Street SW, Washington", "fdic": "550 17th Street NW, Washington", "finra": "1735 K Street NW, Washington", "cfpb": "1700 G Street NW, Washington",
"fca": "12 Endeavour Square, London", "pra": "Threadneedle Street, London", "ssm": "Sonnemannstraße 20, Frankfurt am Main", "esma": "201 Rue de Bercy, Paris",
"eba": "20 Avenue André Prothin, Courbevoie", "eiopa": "Westhafenplatz 1, Frankfurt am Main", "bafin": "Graurheindorfer Straße 108, Bonn", "finma": "Laupenstrasse 27, Bern",
"amf": "17 Place de la Bourse, Paris", "consob": "Via Giovanni Battista Martini 3, Roma", "jfsa": "Kasumigaseki 3-2-1, Chiyoda, Tokyo", "nfra": "15 Jinrong Street, Xicheng, Beijing",
"csrc": "19 Jinrong Street, Xicheng, Beijing", "sfc": "18 Westlands Road, Quarry Bay, Hong Kong", "sebi": "SEBI Bhavan, Bandra Kurla Complex, Mumbai", "mas": "10 Shenton Way, Singapore",
"apra": "1 Martin Place, Sydney", "asic": "100 Market Street, Sydney", "osfi": "255 Albert Street, Ottawa", "cvm": "Rua Sete de Setembro 111, Rio de Janeiro",
"cnbv": "Avenida Insurgentes Sur 1971, Ciudad de México", "fsca": "41 Matroosberg Road, Ashlea Gardens, Pretoria", "fsckr": "209 Sejong-daero, Jongno-gu, Seoul", "ojk": "Jalan M.H. Thamrin 2, Jakarta",
"rabobank": "Croeselaan 18, Utrecht", "desjardins": "100 Rue des Commandeurs, Lévis", "navyfed": "820 Follin Lane SE, Vienna, Virginia", "woccu": "5710 Mineral Point Road, Madison",
"scotiabank": "44 King Street West, Toronto", "bmo": "129 Rue Saint-Jacques, Montréal", "cibc": "81 Bay Street, Toronto", "hannoverre": "Karl-Wiechert-Allee 50, Hannover",
"scor": "5 Avenue Kléber, Paris", "adia": "211 Corniche Street, Abu Dhabi", "cic": "1 Chaoyangmen North Street, Dongcheng, Beijing", "pif": "King Abdullah Financial District, Riyadh",
"gic": "168 Robinson Road, Singapore", "temasek": "60B Orchard Road, Singapore", "millennium": "399 Park Avenue, New York", "man": "2 Swan Lane, London",
"elliott": "360 South Rosemary Avenue, West Palm Beach", "federated": "1001 Liberty Avenue, Pittsburgh", "schufa": "Kormoranweg 5, Wiesbaden", "crif": "Via Mario Fantin 1, Bologna",
"fico": "5 West Mendenhall Street, Bozeman", "aba": "1333 New Hampshire Avenue NW, Washington", "bpi": "1300 I Street NW, Washington", "sifma": "140 Broadway, New York",
"ukfinance": "1 Angel Court, London", "afme": "25 Canada Square, London", "cdic": "50 O'Connor Street, Ottawa", "fscs": "15 St Botolph Street, London",
"kdic": "30 Cheonggyecheon-ro, Jung-gu, Seoul", "kfw": "Palmengartenstraße 5, Frankfurt am Main", "cdb": "18 Fuxingmennei Street, Xicheng, Beijing", "bndes": "Avenida República do Chile 100, Rio de Janeiro",
"eib": "98 Boulevard Konrad Adenauer, Luxembourg", "cdc": "56 Rue de Lille, Paris", "jbic": "Otemachi 1-4-1, Chiyoda, Tokyo", "aiib": "1 Tianchen East Road, Chaoyang, Beijing",
"ifsb": "2 Jalan Dato' Onn, Kuala Lumpur", "maybankis": "100 Jalan Tun Perak, Kuala Lumpur", "brac": "75 Mohakhali, Dhaka", "compartamos": "Avenida Insurgentes Sur 1458, Ciudad de México",
"circle": "One World Trade Center, New York", "coinbase": "100 Pine Street, San Francisco", "pbocdci": "32 Chengfang Street, Xicheng, Beijing", "boj_jm": "Nethersole Place, Kingston",
"moneygram": "2828 North Harwood Street, Dallas", "cbbahamas": "Market Street, Nassau", "cbn": "Central Bank of Nigeria, Central Business District, Abuja", "grameen": "Grameen Bank Bhaban, Mirpur, Dhaka",
"alrajhi": "Al Rajhi Bank, King Fahd Road, Riyadh", "tadawul": "King Fahd Road, Riyadh", "unionpay": "China UnionPay, Pudong, Shanghai", "ant": "Ant Group, Xihu, Hangzhou",
}
A['lic'] = 'Yogakshema, Nariman Point, Mumbai'
A['aia'] = 'AIA Central, Hong Kong'
A['hkex'] = 'Two Exchange Square, Hong Kong'
A['szse'] = 'Shenzhen Stock Exchange, Futian'
A['ccil'] = 'Dadar West, Mumbai'
A['nsdru'] = 'Spartakovskaya ulitsa 12, Moscow'
A['tenpay'] = 'Tencent Binhai Mansion, Shenzhen'
A['sfc'] = 'One Island East, Hong Kong'
A['sebi'] = 'SEBI Bhavan, Bandra East, Mumbai'
A['ibkr'] = 'Pickwick Plaza, Greenwich, Connecticut'
A['fasb'] = 'Merritt 7, Norwalk, Connecticut'
A['cdb'] = 'Fuxingmennei Street, Xicheng, Beijing'
A['grameen'] = 'Mirpur 2, Dhaka'
A['iif'] = '1333 H Street Northwest, Washington'
A['fsca'] = 'Ashlea Gardens, Pretoria'
A['unionpay'] = 'Pudong, Shanghai'
