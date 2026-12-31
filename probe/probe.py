import subprocess,shutil
shutil.copy('legislative-bodies-src/data/local_units.json','probe/local_units.json')
subprocess.run(['python3','legislative-bodies-src/tools/local_units.py','probe'])
