"""Run from the UX Instinct root. Reuse the prior generator and grader."""
import sys,json,random,concurrent.futures as cf
from pathlib import Path
sys.path.insert(0,'activation')
import trial as t
import grade as g
root=Path('compact')
modes=['none','full','lean','micro']
def plan():
 rng=random.Random(3119)
 jobs=[]
 for i in range(5):
  cases=[('dashboard',h) for h in ['bare','both']]
  if i<2:cases+=[(task,h) for task in ['viewer','editor'] for h in ['both','pro','flow','vercel','impeccable']]+[('landing','both')]
  rng.shuffle(cases)
  for task,h in cases:
   for mode in rng.sample(modes,4):jobs.append((task,h+'_'+mode,i,h,mode))
 return jobs
orig=t.prep
def prep(d,mode):
 orig(d,'project' if mode=='full' else 'none')
 if mode in ['lean','micro']:(d/'AGENTS.md').write_bytes((root/(mode+'.md')).read_bytes())
def check():
 assert t.run.freeze()==json.loads(Path('results/freeze.json').read_text())['files']
 paths=[root/p for p in ['lean.md','micro.md','experiment.py']]+[Path(p) for p in json.loads(Path('activation/lock.json').read_text())['files']]+list(map(Path,['activation/grade.py','audit.py']))
 lock=dict(files={str(p):t.run.digest(p.read_bytes()) for p in paths},model=t.run.MODEL,plan=plan(),prompts={a+'-'+h:t.run.digest(t.prompt(a,h).encode()) for a,_,_,h,_ in plan()},metric='Compare fresh full with micro and lean. Prefer smallest matching or exceeding full on dashboard pairs per host, transfer pairs, core checks and no more hidden archives or duplicate writes. Report replay separately. No statistical equivalence inferred.')
 f=root/'lock.json'
 if not f.exists():f.write_text(json.dumps(lock,indent=2))
 assert json.loads(f.read_text())==json.loads(json.dumps(lock))
t.prep=prep
t.A=g.A=root
t.OUT=root/'runs'
g.plan=plan
if __name__=='__main__':
 check()
 if 'score' in sys.argv:
  with cf.ThreadPoolExecutor(2) as pool:list(pool.map(lambda i:g.work(i,2),range(2)))
 else:
  with cf.ThreadPoolExecutor(4) as pool:list(pool.map(t.generate,plan()))
