import subprocess,time
for c in (['python3','legislative-bodies-src/tools/office_lists.py','probe/raw/office_lists.json'],['python3','legislative-bodies-src/tools/fetch_official.py','probe/raw']):
    t=time.time(); r=subprocess.run(c,capture_output=True,text=True); print(r.stdout,r.stderr[-1500:],'took',int(time.time()-t),'s',flush=True)
