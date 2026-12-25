from study import *
import time,concurrent.futures
def run(script):
 r=subprocess.run([sys.executable,'-X','utf8',*script.split()],capture_output=True,text=True,encoding='utf8')
 print(script,r.returncode,r.stdout[-230:],r.stderr[-160:],flush=True)
for _ in range(150):
 if len(list(out.glob('*.390')))==8:break
 time.sleep(5)
with concurrent.futures.ThreadPoolExecutor(3) as pool:
 list(pool.map(run,['keyboard.py','mobile.py','persist.py show','ids.py','costs.py']))
