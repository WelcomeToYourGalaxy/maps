import re, json, sys
g = lambda f: json.loads(re.search(r'const D = (\{.*?\});\n', open(f, encoding='utf-8').read(), re.S).group(1))
a, b = g(sys.argv[1]), g(sys.argv[2])
for k in sorted(set(a) | set(b)):
    if json.dumps(a.get(k), sort_keys=True, ensure_ascii=False) != json.dumps(b.get(k), sort_keys=True, ensure_ascii=False): print('DIFF ' + k)
s=lambda f: re.sub(r'const D = \{.*?\};\n','',open(f,encoding='utf-8').read(),flags=re.S)
print("code identical:", s(sys.argv[1])==s(sys.argv[2]))
