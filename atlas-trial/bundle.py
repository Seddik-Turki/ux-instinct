from deck import *
import csv,io
def pack(path,entries):
 with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
  for k,v in entries.items():z.writestr(k,v)
 with zipfile.ZipFile(path) as z:assert z.testzip() is None and all(z.read(k)==v for k,v in entries.items())
def build():
 verify()
 local=read('serve.py')
 local=local[:local.index('from deck import')]+"""from pathlib import Path
import json,os
os.chdir(Path(__file__).parent)
def render(ports):
 return Path('review.html').read_text(encoding='utf8').replace('PORTS_HERE',json.dumps(ports))
def mapping():return json.loads(Path('sides.json').read_text(encoding='utf8'))
def pagecode(uid,offline):return Path('apps',uid+'.html').read_text(encoding='utf8')
"""+local[local.index('def start(html):'):]
 a=local.index('   ports[uid]=');b=local.index('\n url=start',a)
 local=local[:a]+'   ports[uid]=start(pagecode(uid,False))'+local[b:]
 s=read('shell.html').replace('PAIRS_HERE',safe(mapping())).replace('BRIEFS_HERE',safe({k:wrapper+v for k,v in cases.items()})).replace('PAGES_HERE','{}')
 localfiles={'review.html':s.encode(),'serve.py':local.encode(),'sides.json':safe(mapping()).encode(),'README.md':read('Local.md').encode(),'Compare.html':P('Compare.html').read_bytes()}
 for j in jobs():localfiles['apps/'+j['id']+'.html']=pagecode(j['id'],False).encode()
 pack('Local-review.zip',localfiles)
 if 'review' in sys.argv:return
 results={n:P(n).read_bytes() for n in ['quality.py','sensitivity.csv','sensitivity.py','offline.log','live.log','diagnostics.csv','metrics.html','metrics.py','Review.html','Compare.html','check_results.py','activation.csv','checks.csv','builds.csv','runtime.csv','breakdown.csv','Results.md','METHOD.md','holdout.md','lock.json','jobs.json','pairs.json','trial.py','assess.py','probes.py','browser.py','detail.py','detail_browser.py','deck.py','shell.html','offline.js','report.py','smoke.py','UX-Instinct-v2.3.zip']}
 for d in ['runs','reviews','observed','detail_observed','sensitivity']:
  for p in P(d).iterdir():
   if p.suffix=='.json':results[p.as_posix()]=p.read_bytes()
   if p.suffix=='.html':results[p.as_posix()+'.txt']=p.read_bytes()
 pack('Evidence.zip',results)
if __name__=='__main__':build()

