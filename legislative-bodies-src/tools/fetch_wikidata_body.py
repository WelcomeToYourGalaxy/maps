BODY2 = """
SELECT ?x ?xLabel ?xDescription ?cls ?clsLabel ?any ?iso ?ll ?hqll ?web ?part ?partLabel ?jur ?jurLabel ?juriso ?chair ?chairLabel ?seats ?inc ?adm ?admLabel ?gone WHERE {
  VALUES ?x { %s }
  OPTIONAL { ?x wdt:P31 ?cls }
  OPTIONAL { ?x wdt:P576 ?gone }
  OPTIONAL { ?x wdt:P1705 ?any }
  OPTIONAL { ?x wdt:P17 ?c . ?c wdt:P298 ?iso }
  OPTIONAL { ?x wdt:P625 ?ll }
  OPTIONAL { ?x wdt:P159 ?hq . ?hq wdt:P625 ?hqll }
  OPTIONAL { ?x wdt:P856 ?web }
  OPTIONAL { ?x wdt:P361 ?part }
  OPTIONAL { ?x wdt:P1001 ?jur . OPTIONAL { ?jur wdt:P298 ?juriso } }
  OPTIONAL { ?x wdt:P488 ?chair }
  OPTIONAL { ?x wdt:P1342 ?seats }
  OPTIONAL { ?x wdt:P571 ?inc }
  OPTIONAL { ?x wdt:P131 ?adm }
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en,mul,fr,es,de,pt,ru,ar,zh,ja" }
}"""
