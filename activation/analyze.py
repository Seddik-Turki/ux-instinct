"""Recompute figures from immutable candidates and browser observations."""
from pathlib import Path
import json,csv,itertools,statistics as st,re,sys,collections
from trial import A,path,plan,prompt,lock,run,bundle,package
from grade import scorepath
def read(p):return json.loads(p.read_text(encoding='utf8'))
def total(rows,k):return sum(r[k] for r in rows)
def count(rows,k):return f"{total(rows,k)}/{len(rows)}"
def percent(x):return f'{x:.1f}%'
def rate(rows):return 100*total(rows,'passed')/total(rows,'eligible')
def inputs(rows):return st.mean(r['input'] for r in rows)
def expected(mode):
 if mode=='none':return {}
 if mode=='old':return {'.agents/skills/ux-instinct/SKILL.md':run.digest(bundle.build().encode())}
 folder=A/'package'/package.NAME
 files={'.agents/skills/'+p.relative_to(folder.parent).as_posix():run.digest(p.read_bytes()) for p in folder.rglob('*') if p.is_file()}
 if mode=='project':files['AGENTS.md']=run.digest((A/'package'/'project.md').read_bytes())
 return files
def load():
 assert read(A/'lock.json')==json.loads(json.dumps(lock()))
 rows=[]
 for job in plan():
  task,arm,i,host,mode=job
  f=path(job)
  if not scorepath(job).exists():continue
  s=read(scorepath(job));m=read(f.with_suffix('.json'))
  assert s['hash']==m['answer']==run.digest(f.with_suffix('.js').read_bytes())
  assert m['model']==run.MODEL and m['files']==expected(mode)
  assert [m[k] for k in ['task','arm','block','host','mode']]==list(job)
  assert m['prompt']==run.digest(prompt(task,host).encode())
  assert s['browser']=='159.0.8154.59'
  pairs=s['pairs']
  assert len(pairs)==dict(dashboard=9,viewer=4,editor=4,landing=1)[task]
  assert all(type(x)==bool for x in sum(pairs.values(),[])+list(s['core'].values()))
  row=dict(task=task,arm=arm,block=i,host=host,mode=mode,prompt=m['prompt'],passed=sum(map(all,pairs.values())),eligible=len(pairs),core=sum(s['core'].values()),features=len(s['core']),errors=len(s['errors']),flags=' / '.join(s.get('hazards',[])),attempt=int(any(x['attempt'] for x in m['reads'])),returned=int(any(x['content'] for x in m['reads'])),failed_reads=sum(x['attempt'] and x['status']=='failed' for x in m['reads']),elapsed=m['seconds'],input=m['usage']['input_tokens'],output=m['usage']['output_tokens'],cached=m['usage']['cached_input_tokens'])
  for k,(x,y) in pairs.items():
   row[k]=int(x and y);row[k+' first']=int(x);row[k+' second']=int(y)
  if task=='dashboard':
   b=s['replay']['reject'];d=s['replay']['draft']
   row['failed replay']=int('error' in b or 'error' in d)
   row['alternate']=int('error' not in b and not row['recovery'] and pairs['recovery'][1] and b['retained'] and b['enabled'] and not b['writes'] and bool(re.search('could|fail|retry|try again|unable',b['text'],re.I)))
   row['protected']=int(bool(d['dialogs']) and d.get('stayed',False) and d.get('value')=='one')
   row['revised']=row['passed']+row['alternate']
   row['hidden']=int('archived hidden selection' in row['flags'])
   row['resubmit']=int('unchanged resubmit' in row['flags'])
  rows.append(row)
 return rows
def diff(x,y,k='passed',drop=()):
 def val(r):return 100*(r[k]-sum(r[a] for a in drop))/(r['eligible']-len(drop))
 ds=[val(a)-val(b) for a,b in zip(x,y,strict=True)]
 draws=sorted(st.mean(d) for d in itertools.product(ds,repeat=5))
 return [f'{st.mean(ds):+.1f}',f'{draws[78]:+.1f} to {draws[-79]:+.1f}',sum(d>0.01 for d in ds),sum(d<-.01 for d in ds)]
def report(rows):
 def take(t,a):return sorted([r for r in rows if r['task']==t and r['arm']==a],key=lambda r:r['block'])
 def dash(a):return take('dashboard',a)
 arms=['bare','solo','pro','flow','hosts','generic','matched','original','discovery','auto']
 print(len(rows),'of',len(plan()))
 for a in arms:
  rs=dash(a)
  if rs:print(a,[r['passed'] for r in rs],total(rs,'alternate'),total(rs,'attempt'),total(rs,'hidden'))
 if len(rows)!=len(plan()):return
 assert len(rows)==106
 with (A/'scores.csv').open('w',newline='',encoding='utf8') as f:
  w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
 out=['# Automatic activation · Browser results','']
 def table(headers,data):
  out.extend(['| '+' | '.join(headers)+' |','|'+'---|'*len(headers)])
  for row in data:out.append('| '+' | '.join(map(str,row))+' |')
  out.append('')
 def note(s):out.extend([s,''])
 note('All 106 fresh builds used Codex '+run.MODEL+' with the same frozen Chrome checks as the first experiment. No task prompt named the companion. Run hashes link [individual scores](scores.csv) to generated code. The optional project setup supplies guidance through AGENTS.md. It does not establish a native skill invocation.')
 note('## Dashboard · five builds per setup')
 note('Hosts = UI UX Pro Max plus UX Flow excerpts. Original = hosts with the first single-file skill installed. Discovery = hosts with renamed skill and updated metadata. Auto = discovery plus the project rule. Solo = project setup without host guidance. Generic and matched are the original short and detailed checklists added to hosts. Each test pair requires two observations.')
 table(['Setup','Pairs per build / 9','Pairs / 45','Frozen','Replay','Core / 35','Hidden archive','Repeated commit','Error runs'],[[a,', '.join(str(r['passed']) for r in rs),total(rs,'passed'),percent(rate(rs)),percent(100*total(rs,'revised')/45),total(rs,'core'),total(rs,'hidden'),total(rs,'resubmit'),sum(bool(r['errors']) for r in rs)] for a in arms for rs in [dash(a)]])
 note('## Change in dashboard score')
 table(['Comparison','Points','95% bootstrap range','Blocks up','Down'],[[x+' vs '+y,*diff(dash(x),dash(y))] for x,y in [('auto','hosts'),('auto','original'),('auto','discovery'),('discovery','original'),('auto','matched'),('solo','bare')]]+[['Auto vs hosts, replay',*diff(dash('auto'),dash('hosts'),'revised')],['Auto vs hosts, omit selection boundary',*diff(dash('auto'),dash('hosts'),drop=['selection boundary'])],['Auto vs hosts, omit draft and late save',*diff(dash('auto'),dash('hosts'),drop=['draft','late save'])]])
 note('Intervals resample five whole randomized block differences with replacement, using all 3,125 sequences. The model offered no common seed. Small samples make these descriptive ranges unstable. Identical observations produce zero-width ranges. These are exploratory comparisons on one fixture.')
 keys=list(read(scorepath(next(j for j in plan() if j[0]=='dashboard')))['pairs'])
 table(['Passing builds / 5',*arms],[[k,*[total(dash(a),k) for a in arms]] for k in keys+['alternate','protected','failed replay']])
 note('Replay allows clear visible alternate error feedback outside the original status element when retry succeeded, input remained and nothing committed on failure. Protected counts retained drafts behind dismissed prompts. Frozen scores leave unavailable observations at zero. Hidden selections and intentional repeat saves can be valid in some products.')
 note('## Transfer · two independent builds per host and mode')
 for t in ['viewer','editor','landing']:
  note('### '+t.title())
  table(['Host','Mode','Pairs','Core','Binding','Repeat','Errors'],[[h,m,str(total(rs,'passed'))+'/'+str(total(rs,'eligible')),str(total(rs,'core'))+'/'+str(total(rs,'features')),count(rs,'binding') if t!='landing' else '—',count(rs,'repeat') if t!='landing' else '—',total(rs,'errors')] for h in ['both','pro','flow','impeccable','vercel'] for m in ['none','old','skill','project'] for rs in [take(t,h+'_'+m)] if rs])
 note('The viewer treats focused F as an expected shortcut. The editor already uses it for framing. Binding and repeat test overlapping behavior. A static page should stay unchanged. The old and skill modes were tested only with both hosts. Each host is supplied as pinned source excerpts, not its installed workflow.')
 note('## Trace evidence and overhead')
 table(['Mode','Builds','Read attempted','Content in trace','Failed commands','Mean input','Mean output','Mean seconds'],[[m,len(rs),total(rs,'attempt'),total(rs,'returned'),total(rs,'failed_reads'),round(inputs(rs)),round(st.mean(r['output'] for r in rs)),round(st.mean(r['elapsed'] for r in rs),1)] for m in ['none','old','skill','project'] for rs in [[r for r in rows if r['mode']==m]]])
 note('These mode averages mix tasks. The same-prompt dashboard comparison is more useful for cost.')
 table(['Setup','Mean input','Mean output','Mean seconds'],[[a,round(inputs(dash(a))),round(st.mean(r['output'] for r in dash(a))),round(st.mean(r['elapsed'] for r in dash(a)),1)] for a in ['hosts','original','discovery','auto']])
 note('A read attempt means a recorded tool event mentioned a skill name or SKILL.md. Content means a distinctive guide phrase appeared in a recorded tool event. Neither is an exhaustive log of model context. Project instructions arrive without a read command. CLI input includes prompt overhead, caching and any repeated turns. No price was returned.')
 note('## Diagnostics outside the 106 builds')
 table(['Installation','Name listed','Random project label recovered'],[[x['mode'],x['listed'],x['verified_label']] for x in read(A/'probes.json')])
 note('Only the project probe had a random verification label appended to its instructions. It was never in the prompt. This checks availability in a separate session. See [probe results](probes.json).')
 table(['Pointer only','Attempts','Failed reads','Pairs passed'],[[t,sum(x['attempt'] for x in j['reads']),sum(x['status']=='failed' for x in j['reads']),sum(map(all,j['result']['pairs'].values()))] for t in ['viewer','editor','landing'] for j in [read(A/'router'/(t+'.json'))]])
 note('The pointer-only diagnostic asked the agent via project policy to open a file. The read-only CLI could reject the request. We removed Markdown code fences before rescoring those three original outputs, with the same extraction as the main harness. No model regeneration was involved.')
 (A/'RESULTS.md').write_text('\n'.join(out),encoding='utf8')
if __name__=='__main__':report(load())
