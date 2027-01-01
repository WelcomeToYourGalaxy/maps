import sys
head = open('prison-industry-src/shell_head.html').read()
head = head.replace('<title>The Captive Market</title>', '<title>The Captive Market</title>')
bm = open('prison-industry-world-src/basemaps.html').read()
data = open('prison-industry-world-src/combined.json').read(); app = open('prison-industry-world-src/essays.js').read() + "\n" + open('prison-industry-world-src/app_c.js').read()
out = head + bm + "\n<script>\nvar DATA = " + data + ";\n</script>\n<script>\n" + app + "\n</script>\n</body>\n</html>\n"
open(sys.argv[1], 'w').write(out); print(len(out))
