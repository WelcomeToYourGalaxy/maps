import os,subprocess,sys
os.makedirs('probe/raw',exist_ok=True)
subprocess.run([sys.executable,'-u','probe/t/tools/house_officers.py','probe/raw'])
print(os.path.getsize('probe/raw/house_officers.json') if os.path.exists('probe/raw/house_officers.json') else 'none')
