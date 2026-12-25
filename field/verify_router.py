from experiment import *
import importlib.util,subprocess
from statistics import median
sys.path.insert(0,'release')
import pair
def load(p):
 spec=importlib.util.spec_from_file_location('prior',p+'/route.py')
 mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod
old=load('previous')
first=load('first-router')
alternative=load('alternative')
cases=json.loads(Path('fixtures.json').read_text())
assert all(k in route.select(c['task'])[0] for k,c in cases.items())
for name in ['frontend','vercel','frontend+vercel']:
 msg=make(name,False)
 assert not old.select(msg)[1]
 assert 'bulk' in route.select(msg)[0]
 paths=[Path('hosts')/(x+'.md') for x in name.split('+')]
 assert pair.compose(brief,paths)[1]==route.select(msg)[1]
 assert not pair.compose('Summarize a chat log',paths)[0]
 for suffix in ['alone','ux','active','release']:
  path=Path('variants')/(name+'-'+suffix+'.json')
  data=json.loads(path.read_text())
  assert data['original']==sha(msg)
  assert data['sent']==sha(alternative.prepare(msg) if suffix=='release' else make(name,suffix=='active'))
  assert data['answer']==sha(path.with_suffix('.tsx').read_bytes().decode())
for file in ['library.json','route.py']:
 assert (Path('release/ux-instinct/scripts')/file).read_bytes()==(Path('release/package')/file).read_bytes()
prompts=['Design a chat composer in a modal with a file picker','Build a dashboard for orders, no backend changes','Fix keyboard shortcuts in a 3D editor','Build a bulk edit toolbar for selected tasks and a sortable table with pagination','Implement a modal with a video player and a gallery','Build a checkout wizard and login form','Fix a date picker on a dashboard','Build a backend-only API for chat','Write release notes for the file picker','Summarize chat transcripts']
probe=[]
for i in range(1000):
 q=prompts[i%len(prompts)]
 t=time.perf_counter()
 ids,txt=route.select(q)
 probe.append(round((time.perf_counter()-t)*1000,3))
 assert bool(txt)==(i%len(prompts)<7) and len(txt)<=route.LIMIT and len(ids)<=4
stats=dict(median=median(probe),p95=sorted(probe)[949],max=max(probe))
print(stats)
Path('router-check.json').write_text(json.dumps(dict(prompts=prompts,lookups=1000,ms=stats,hosts=3,previous=50),indent=2))
subprocess.run([sys.executable,'release/test_router.py'],check=True)
