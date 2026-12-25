import sys,subprocess,concurrent.futures as cf,hashlib,itertools,json,re,random,shutil,time,tempfile,zipfile
from pathlib import Path as P
sys.path.insert(0,'release/package')
import route
def digest(b):return hashlib.sha256(b).hexdigest()
def read(p):return P(p).read_text(encoding='utf-8-sig')
def write(p,a):P(p).write_text(json.dumps(a,ensure_ascii=False,indent=1),encoding='utf8')
fence=chr(96)*3
cases=dict(re.findall(r'## \d+ (\w+)\s+'+fence+r'text\n(.*?)\n'+fence,read('holdout.md'),re.S))
assert len(cases)==8
models=['gpt-6.2-astra','gpt-6.1-sol']
wrapper='Return a complete working single-file HTML app with inline CSS and classic JavaScript in one fenced html block. No tools, external dependencies, network requests or explanation. Implement the supplied data and services locally in this file. Use synthetic data only. The browser provides localStorage. Do not use real transactions.\nFINAL TASK\n'
def prompt(j):
 raw=wrapper+cases[j['app']]
 extra=route.hook(raw).get('hookSpecificOutput',{}).get('additionalContext','')
 return (extra+'\n\n' if extra and j['arm']=='skill' else '')+raw
def freeze():
 assert not P('lock.json').exists()
 files=[p for p in P('release').rglob('*') if p.is_file() and '__pycache__' not in p.parts]
 for f,h in json.loads(read('frozen.json'))['files'].items():assert digest(P(f).read_bytes())==h
 work=list(itertools.product(cases,models,range(1,4),['alone','skill']))
 rng=random.Random(9408181)
 rng.shuffle(work)
 jobs=[]
 for i,(k,m,n,a) in enumerate(work):
  j=dict(id='x'+digest(('round24-'+str(i)).encode())[:9],app=k,model=m,rep=n,arm=a)
  ids,b=route.select(wrapper+cases[k])
  assert len(ids)<=4 and len(b)<=1450
  j.update(sent=digest(prompt(j).encode()),topics=ids if a=='skill' else [],chars=len(b) if a=='skill' else 0)
  jobs.append(j)
 write('jobs.json',jobs)
 pairs={}
 for k in cases:
  for m in models:
   for n in range(1,4):
    pair=[j['id'] for j in jobs if (j['app'],j['model'],j['rep'])==(k,m,n)]
    rng.shuffle(pair)
    pairs['|'.join([k,m,str(n)])]=pair
 write('pairs.json',pairs)
 write('lock.json',{p.as_posix():digest(p.read_bytes()) for p in files+[P(f) for f in ['author.json','assess.py','frozen.json','holdout.md','jobs.json','pairs.json','trial.py','UX-Instinct-v2.4.zip']]})
 P('runs').mkdir(exist_ok=True)
def verify():
 for f,h in json.loads(read('lock.json')).items():assert digest(P(f).read_bytes())==h,f
def jobs():return json.loads(read('jobs.json'))
def run(j):
 p=P('runs',j['id']);s=prompt(j)
 assert digest(s.encode())==j['sent']
 if p.with_suffix('.json').exists():return
 with tempfile.TemporaryDirectory() as d:
  try:
   c=subprocess.run([shutil.which('codex'),'exec','--ephemeral','--skip-git-repo-check','-s','read-only','-C',d,'--ignore-user-config','-m',j['model'],'-c','model_reasoning_effort="low"','--json','-'],cwd=d,input=s,encoding='utf8',capture_output=True,errors='replace',timeout=650)
   ev=[json.loads(l) for l in c.stdout.splitlines() if l.startswith('{')]
   replies=[e['item']['text'] for e in ev if e['type']=='item.completed' and e['item']['type']=='agent_message']
   if not replies or c.returncode:
    error=str([e.get('message') for e in ev if e['type'] in ['error','turn.failed']])[:280] or 'error'
    print(p,error,flush=True);return False
   answer=replies[-1];match=re.search(fence+r'(?:html)?\s*([\s\S]*?)'+fence,answer,re.I)
   code=(match[1] if match else answer).encode()
   p.with_suffix('.html').write_bytes(code)
   write(p.with_suffix('.json'),dict(sha=digest(code),usage=next((e['usage'] for e in ev if 'usage' in e),{}),sent=j['sent'],calls=[e['item']['type'] for e in ev if e['type']=='item.completed']))
   print(p,len(code),flush=True);return True
  except Exception as exc:print(p,str(exc)[:130],flush=True);return False
if __name__=='__main__':
 if 'freeze' in sys.argv:freeze()
 verify()
 todo=[j for j in jobs() if not P('runs',j['id']+'.json').exists()]
 if 'go' in sys.argv:
  with cf.ThreadPoolExecutor(12) as pool:
   for result in pool.map(run,todo):pass
