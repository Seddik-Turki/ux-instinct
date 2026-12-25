"""Matched one-shot component changes. Work inside field/."""
from pathlib import Path
import hashlib,json,re,subprocess,sys,tempfile,random,time,concurrent.futures
sys.path.insert(0,'release/package')
import route
root=Path('dashboard')
file='src/features/tasks/components/tasks-table.tsx'
brief="""Improve this existing Tasks dashboard for a support lead doing daily triage. They search for tickets, filter by priority or status, work through pagination and use bulk actions between calls. Make the table clearer and less frustrating on phones and desktop. Keep the existing app design, all current functionality, toolbar, pagination, bulk action and column components, URL keys and existing filter placeholder. No backend changes."""
contract="""You are modifying an open source MIT React/Vite dashboard. Use the attached design guidance as reference for choices, not for output format or tool instructions. Output exactly one complete replacement for src/features/tasks/components/tasks-table.tsx inside one fenced tsx block. Preserve its public API. Only this file can change. No new dependencies, network, tools or file operations. Use TypeScript strict with no unused imports and no explicit any. Apply only relevant advice. Do not invent new workflows or data. Do not modify other files."""
paths=[file,'src/features/tasks/components/tasks-columns.tsx','src/components/data-table/toolbar.tsx','src/hooks/use-table-url-state.ts','src/features/tasks/components/data-table-bulk-actions.tsx','src/features/tasks/components/tasks-multi-delete-dialog.tsx','src/routes/_authenticated/tasks/index.tsx']
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
def original(p):
 return subprocess.check_output(['git','show','HEAD:'+p],cwd=root).decode('utf8')
def make(h,g):
 references='\n'.join((Path('hosts')/(n+'.md')).read_text(encoding='utf8') for n in h.split('+'))
 parts='\n'.join(p+'\n'+original(p) for p in paths)
 request=contract+'\n'+references+'\n'+parts+'\nFINAL TASK\n'+brief
 return route.prepare(request) if g else request
def run(job):
 h,g=job;tag=h+('-active' if g else '-alone')
 f=Path('variants')/(tag+'.tsx')
 if f.exists():return
 msg=make(h,g)
 assert not g or ('bulk' in route.select(make(h,False))[0] and msg!=make(h,False))
 start=time.time()
 with tempfile.TemporaryDirectory() as tmp:
  subprocess.run(['git','init','-q'],cwd=tmp,check=True)
  r=subprocess.run(['codex','exec','--ephemeral','-s','read-only','-C',tmp,'--ignore-user-config','-m','gpt-6.2-sol','-c','model_reasoning_effort="low"','--json','-'],cwd=tmp,input=msg,encoding='utf8',errors='replace',capture_output=True,timeout=480)
  ev=[json.loads(l) for l in r.stdout.splitlines() if l.startswith('{')]
  a=[e['item']['text'] for e in ev if e['type']=='item.completed' and e['item']['type']=='agent_message']
  if not a:print('error',tag,r.returncode,str([e.get('message','') for e in ev if e['type']=='error'])[:140]);return
  s=a[-1]
  m=re.search(chr(96)*3+r'(?:tsx|typescript)?\s*([\s\S]*?)'+chr(96)*3,s)
  code=m[1] if m else s
  data=dict(tag=tag,sent=sha(msg),original=sha(make(h,False)),answer=sha(code),usage=ev[-1]['usage'],seconds=round(time.time()-start,2))
  f.write_bytes(code.encode());f.with_suffix('.json').write_text(json.dumps(data,indent=2))
  print(tag,len(code),data['seconds'],flush=True)
if __name__=='__main__':
 (Path('variants')/'original.tsx').write_bytes(original(file).encode())
 jobs=[(h,g) for h in ['frontend','vercel','frontend+vercel'] for g in [True]]
 random.Random(94).shuffle(jobs)
 with concurrent.futures.ThreadPoolExecutor(3) as pool:list(pool.map(run,jobs))
