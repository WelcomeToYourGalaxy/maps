#!/bin/bash
# usage: q.sh out.json 'SPARQL'
curl -s -m 120 -A "WelcomeToYourGalaxy-maps/1.0 (github.com/WelcomeToYourGalaxy/maps)" -H "Accept: application/sparql-results+json" --data-urlencode "query=$2" https://query.wikidata.org/sparql -o "$1" -w "%{http_code} %{size_download}\n"
