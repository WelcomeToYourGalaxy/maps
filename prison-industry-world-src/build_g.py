import sys
head = open('/home/claude/scripts/shell_head.html').read()
head = head.replace('<title>The Captive Market</title>', '<title>The Captive Market, Worldwide</title>').replace('<h1>The Captive Market</h1>', '<h1>The Captive Market, Worldwide</h1>')
bm = open('/home/claude/scripts/basemaps.html').read()
data = open('/home/claude/glob/payload.json').read(); app = open('/home/claude/glob/app_g.js').read()
out = head + bm + "\n<script>\nvar DATA = " + data + ";\n</script>\n<script>\n" + app + "\n</script>\n</body>\n</html>\n"
open(sys.argv[1], 'w').write(out); print(len(out))
