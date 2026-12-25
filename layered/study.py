from pathlib import Path
import json,sys,random,concurrent.futures as cf
sys.path[:0]=['activation','layered/package']
import trial as t,grade as g,route
root=Path('layered')
modes=['lean','all','routed']
origprep=t.prep
origcall=t.call
import threading
ctx=threading.local()
def prep(d,mode):
 origprep(d,'none')
 ctx.mode=mode
 if mode=='lean':(d/'AGENTS.md').write_bytes(Path('compact/lean.md').read_bytes())
def actual(mode,msg):
 if mode=='lean':return msg
 if mode=='all':return route.CORE+'\n'+'\n'.join(e['text'] for e in route.library())+'\n\n'+msg
 return route.prepare(msg)
def call(d,msg):
 final=actual(ctx.mode,msg)
 text,info=origcall(d,final)
 info.update(sent=t.run.digest(final.encode()),selected=route.select(msg)[0] if ctx.mode=='routed' else [])
 return text,info
def plan():
 rng=random.Random(458)
 jobs=[]
 for i in range(5):
  cases=[('dashboard','both'),('dashboard','bare')]
  if i<2:cases+=[(a,h) for a in ['editor','viewer'] for h in ['both','flow','pro','vercel','impeccable']]+[('landing','both')]
  rng.shuffle(cases)
  for task,h in cases:
   for m in rng.sample(modes,len(modes)):jobs.append((task,h+'_'+m,i,h,m))
 return jobs
def lock():
 assert t.run.freeze()==json.loads(Path('results/freeze.json').read_text())['files']
 paths=[root/'study.py',root/'package/library.json',root/'package/route.py',Path('compact/lean.md'),Path('activation/trial.py'),Path('activation/grade.py'),Path('audit.py')]
 return {str(p):t.run.digest(p.read_bytes()) for p in paths}
def main():
 f=root/'freeze.json'
 obj=dict(model=t.run.MODEL,jobs=plan(),files=lock(),metric='Compare original frozen pairs, core, replay, hazards, tokens and errors separately. Goal preserve Lean and reduce overhead versus all.')
 if not f.exists():f.write_text(json.dumps(obj,indent=2))
 assert json.loads(f.read_text())==json.loads(json.dumps(obj))
 if 'score' in sys.argv:
  with cf.ThreadPoolExecutor(2) as pool:list(pool.map(lambda i:g.work(i,2),range(2)))
 else:
  with cf.ThreadPoolExecutor(4) as pool:list(pool.map(t.generate,plan()))
t.prep=prep;t.call=call;t.A=g.A=root;t.OUT=root/'runs';g.plan=plan
if __name__=='__main__':main()
