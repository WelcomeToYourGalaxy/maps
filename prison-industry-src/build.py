import json,sys
head=open('shell_head.html').read(); plate=open('plate.html').read(); bm=open('basemaps.html').read()
data=open('/home/claude/wr/payload.json').read(); app=open('app.js').read()
out=head+plate+"\n"+bm+"\n<script>\nvar DATA = "+data+";\n</script>\n<script>\n"+app+"\n</script>\n</body>\n</html>\n"
open(sys.argv[1],'w').write(out); print(len(out))
