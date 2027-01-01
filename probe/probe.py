import sys
sys.path.insert(0,'probe/t/tools'); import house_officers as O, re
for f in (O.bundestag,O.dutch_senate): print(f())
h=O.F.get('https://www.bundestag.de/parlament/fraktionen').decode('utf8','replace'); print(sorted(set(re.findall(r'[\w:/.]*parlament/fraktionen/[^"]*',h))))
