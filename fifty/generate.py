"""Run from fifty. Each generation is isolated, one-shot and read-only."""
import json,sys,re,hashlib,random,subprocess,tempfile,time,concurrent.futures
from pathlib import Path
from more import cases
model='gpt-6.2-sol'
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
def prompt(c):
 return c['task']+'\nUse this existing HTML. Preserve IDs and controls. Return only a single fenced javascript block with the added classic JavaScript. No tools, files, libraries, external requests or explanations.\n<!doctype html>'+c['html']
def run(job):
 k,mode=job
 dst=Path('runs')/mode/k
 dst.parent.mkdir(parents=True,exist_ok=True)
 if dst.with_suffix('.json').exists():return
 msg=prompt(cases[k]);sent=msg
 if not mode.startswith('bare'):
  sys.path.insert(0,'release/package')
  import route
  sent=route.prepare(msg)
 start=time.time()
 try:
  with tempfile.TemporaryDirectory() as tmp:
   subprocess.run(['git','init','-q'],cwd=tmp,check=True)
   r=subprocess.run(['codex','exec','--ephemeral','-s','read-only','-C',tmp,'--ignore-user-config','-m',model,'-c','model_reasoning_effort="low"','--json','-'],cwd=tmp,input=sent,capture_output=True,encoding='utf8',errors='replace',timeout=240)
   events=[json.loads(l) for l in r.stdout.splitlines() if l.startswith('{')]
   answers=[e['item']['text'] for e in events if e['type']=='item.completed' and e['item']['type']=='agent_message']
   if r.returncode or not answers:raise ValueError(str([e.get('message','') for e in events if e['type']=='error'])[:160] or r.stderr[-130:])
   answer=answers[-1]
   m=re.search(chr(96)*3+r'(?:js|javascript)?\s*([\s\S]*?)'+chr(96)*3,answer,re.I)
   js=m[1] if m else answer
   data=dict(model=model,topic=k,mode=mode,request=sha(msg),sent=sha(sent),answer=sha(js),usage=events[-1]['usage'],seconds=round(time.time()-start,1))
   dst.with_suffix('.js').write_bytes(js.encode())
   dst.with_suffix('.json').write_text(json.dumps(data,indent=2))
   print(mode,k,data['seconds'],flush=True)
 except Exception as exc:
  print('FAILED',k,str(exc)[:175],flush=True)
if __name__=='__main__':
 plan=list(cases.items())
 random.Random(421).shuffle(plan)
 mode=sys.argv[1]
 frozen=json.dumps(cases,indent=2)
 f=Path('fixtures.json')
 if not f.exists():f.write_bytes(frozen.encode())
 assert f.read_text()==frozen
 with concurrent.futures.ThreadPoolExecutor(int(sys.argv[2])) as pool:
  jobs=[(k,mode) for k,_ in plan]
  if mode=='repeat':
   jobs=[(k,m) for k,_ in plan for m in ['bare2','routed2']]
   random.Random(4325).shuffle(jobs)
  list(pool.map(run,jobs))

