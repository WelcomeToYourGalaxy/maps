import subprocess,sys,os,json,shutil
H=os.path.dirname(os.path.abspath(__file__)); D=H+'/../legislative-bodies-src/data/official_committees.json'; os.makedirs('/tmp/raw',exist_ok=True)
if os.path.exists(D): shutil.copy(D,'/tmp/raw/')
subprocess.run([sys.executable,H+'/../legislative-bodies-src/tools/fetch_official.py','/tmp/raw'],check=True); shutil.copy('/tmp/raw/official_committees.json',H+'/oc.json')
