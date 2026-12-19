import sys
head = open('prison-industry-src/shell_head.html').read()
head = head.replace('<title>The Captive Market</title>', '<title>The Captive Market</title>')
bm = open('basemaps.html').read()
data = open('/home/claude/glob/combined.json').read(); app = open('/home/claude/glob/app_c.js').read()
out = head + bm + "\n<script>\nvar DATA = " + data + ";\n</script>\n<script>\n" + app + "\n</script>\n</body>\n</html>\n"
open(sys.argv[1], 'w').write(out); print(len(out))
