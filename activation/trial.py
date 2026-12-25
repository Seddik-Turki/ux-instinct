"""Fresh project per generation. Run from repository root."""
import sys,random,hashlib,os,tempfile,json,time,subprocess as sp,re,concurrent.futures as cf,threading
from pathlib import Path
import package
sys.path.insert(0,'bench')
import run
sys.path.insert(0,str(Path.cwd()))
import bundle
A=Path('activation')
OUT=A/'runs'
arms={'bare':('bare','none'),'solo':('bare','project'),'pro':('pro','none'),'flow':('flow','none'),'hosts':('both','none'),'generic':('generic','none'),'matched':('matched','none'),'auto':('both','project'),'original':('both','old'),'discovery':('both','skill')}
def plan():
 rng=random.Random(239911)
 jobs=[]
 for i in range(5):
  batch=[('dashboard',a,i,*x) for a,x in arms.items()]
  if i<2:
   for h in ['both','pro','flow','impeccable','vercel']:
    for task in ['viewer','editor']:
     for mode in ['none','project']+(['old','skill'] if h=='both' else []):
      batch.append((task,h+'_'+mode,i,h,mode))
   for mode in ['none','project','old','skill']:batch.append(('landing','both_'+mode,i,'both',mode))
  rng.shuffle(batch)
  jobs+=batch
 return jobs
def prompt(task,host):
 docs='\n\n'.join(run.context(task,host).values())
 brief=run.dashboard.prompt() if task=='dashboard' else run.transfer.prompt(task)
 brief=brief.replace('Do not use tools.','').replace('No tools, libraries, network, files or external dependencies.','No libraries, network or external dependencies.')
 msg='Return only the requested script in the final answer. Do not modify files, run the solution or use the network. If necessary, you may read local instructions. Apply relevant supplied references within the task contract.\n\n'+docs+'\n\nFINAL TASK\n'+brief
 assert not re.search('ux.instinct|build-web-interactions|agents\\.md',msg,re.I)
 return msg
def prep(d,mode):
 sp.run(['git','init','-q'],cwd=d,check=True)
 if mode=='old':
  f=d/'.agents/skills/ux-instinct/SKILL.md'
  f.parent.mkdir(parents=True)
  f.write_bytes(bundle.build().encode())
 elif mode in ['project','skill']:package.install(d,mode=='project')
def call(d,msg):
 r=sp.run(['codex','exec','--ephemeral','-s','read-only','-C',str(d),'--ignore-user-config','-m',run.MODEL,'-c','model_reasoning_effort="low"','--json','-'],cwd=d,input=msg,encoding='utf8',errors='replace',capture_output=True,timeout=300)
 events=[json.loads(l) for l in r.stdout.splitlines() if l.startswith('{')]
 items=[e['item'] for e in events if e['type']=='item.completed']
 text=next((i['text'] for i in reversed(items) if i['type']=='agent_message'),'')
 evidence=[]
 for item in items:
  if item['type'] in ['command_execution','tool_call']:
   raw=json.dumps(item)
   evidence.append(dict(kind=item['type'],fields=list(item),attempt=bool(re.search(r'ux-instinct|build-web-interactions|SKILL\.md',raw,re.I)),exit=item.get('exit_code'),status=item.get('status'),content=bool(re.search('Preserve the existing design system|Separate last confirmed value|For an immersive media viewer',raw))))
 if r.returncode or not text:raise RuntimeError(str([e.get('message','') for e in events if e['type']=='error'])[:180])
 return text,dict(usage=events[-1].get('usage',{}),items=[i['type'] for i in items],reads=evidence)
def path(job):return OUT/job[0]/(job[1]+'-'+str(job[2]))
def generate(job):
 task,arm,i,host,mode=job
 f=path(job);f.parent.mkdir(parents=True,exist_ok=True)
 if f.with_suffix('.json').exists():return
 msg=prompt(task,host)
 t=time.monotonic()
 try:
  with tempfile.TemporaryDirectory(dir='.') as tmp:
   d=Path(tmp).resolve()
   prep(d,mode)
   files={p.relative_to(d).as_posix():run.digest(p.read_bytes()) for p in d.rglob('*') if p.is_file() and '.git' not in p.parts}
   text,info=call(d,msg)
  m=re.search(r'\x60{3}(?:javascript|js)?\s*([\s\S]*?)\x60{3}',text,re.I)
  js=m[1] if m else text
  f.with_suffix('.js').write_bytes(js.encode())
  info.update(model=run.MODEL,task=task,arm=arm,block=i,host=host,mode=mode,files=files,seconds=round(time.monotonic()-t,2),prompt=run.digest(msg.encode()),answer=run.digest(js.encode()))
  f.with_suffix('.json').write_text(json.dumps(info,indent=2))
  print(f,info['seconds'],len(info['reads']),flush=True)
 except Exception as e:
  with (A/'failures.jsonl').open('a') as log:log.write(json.dumps([job,type(e).__name__,str(e)[:190]])+'\n')
  print('FAILED',f,type(e).__name__,flush=True)
def lock():
 assert run.freeze()==json.loads(Path('results/freeze.json').read_text())['files']
 return dict(model=run.MODEL,jobs=plan(),files={p.as_posix():run.digest(p.read_bytes()) for p in [A/'package.py',A/'trial.py',Path('bundle.py'),*(A/'package').rglob('*')] if p.is_file()},metric='Original frozen pairs, equal build weights. Primary auto minus hosts. Discovery and old kept separate. Alternate error credit per previous replay. No adaptive repairs.')
if __name__=='__main__':
 f=A/'lock.json'
 if not f.exists():f.write_text(json.dumps(lock(),indent=2))
 assert json.loads(f.read_text())==json.loads(json.dumps(lock()))
 with cf.ThreadPoolExecutor(4) as pool:
  list(pool.map(generate,plan()))


