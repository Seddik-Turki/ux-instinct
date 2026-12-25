from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import sys,subprocess,time
def run(n):
 for script in ['motion','probe','delivery']:
  if script=='motion' and n not in Path('grips.json').read_text():continue
  with Path(n+'.log').open('a',encoding='utf8') as h:
   cp=subprocess.run([sys.executable,'-X','utf8','-u',script+'.py',n],stdout=h,stderr=subprocess.STDOUT)
   issues=[f.name for f in Path('checks').glob(n+'*.issue') if not f.with_suffix('.json').exists()]
  print(n,script,cp.returncode,issues,flush=True)
with ThreadPoolExecutor(2) as e:list(e.map(run,sys.argv[1:]))
