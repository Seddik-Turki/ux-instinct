"""Same tests except focus before skip click, real nested targets, safe ID bindings."""
import score
from pathlib import Path
import json
from concurrent.futures import ThreadPoolExecutor
from playwright.sync_api import sync_playwright
def worker(jobs):
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='chrome')
  for mode,k in jobs:
   src=Path('runs')/mode/(k+'.js')
   dst=Path('checked')/mode/(k+'.json')
   if not src.exists() or dst.exists():continue
   tests=[]
   js=src.read_text(encoding='utf8')
   for test in score.cases[k]['tests']:
    if k=='skip' and test.startswith('a|'):test='@a|'+test
    tests.append(score.probe(b,k,js,test,True))
   dst.parent.mkdir(parents=True,exist_ok=True)
   dst.write_text(json.dumps(dict(browser=b.version,answer=score.sha(js),tests=tests),indent=2))
   if not all(x['ok'] for x in tests):print(mode,k,[x.get('step','error') for x in tests if not x['ok']],flush=True)
  b.close()
if __name__=='__main__':
 import sys
 jobs=[(m,k) for m in sys.argv[1:] for k in score.cases]
 with ThreadPoolExecutor(3) as pool:list(pool.map(worker,[jobs[i::3] for i in range(3)]))
