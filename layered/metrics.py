"""Validate routes, provenance and scores before reporting."""
from scale import *
import csv,itertools,collections,re
def total(rows,k):return sum(r[k] for r in rows)
def avg(rows,k):return stats.mean(r[k] for r in rows)
def collect():
 assert read(root/'freeze.json')==json.loads(json.dumps(dict(model=t.run.MODEL,jobs=plan(),files=lock(),metric=read(root/'freeze.json')['metric'])))
 assert read(root/'extension.json')==json.loads(json.dumps(dict(files=lock(),jobs=jobs(),extension=t.run.digest((root/'expanded.py').read_bytes()))))
 enc=tiktoken.get_encoding('o200k_base')
 rows=[];seen={}
 for job in plan()+jobs():
  task,arm,i,h,m=job
  if not g.scorepath(job).exists():continue
  p=t.path(job);j=read(p.with_suffix('.json'));s=read(g.scorepath(job))
  msg=request(task,h) if task in samples else t.prompt(task,h)
  assert j['model']==t.run.MODEL and j['files']==({'AGENTS.md':t.run.digest(Path('compact/lean.md').read_bytes())} if m=='lean' else {})
  assert j['prompt']==t.run.digest(msg.encode())==seen.setdefault((task,h,i),j['prompt'])
  assert j['sent']==t.run.digest(actual(m,msg).encode())
  assert [j[k] for k in ['task','arm','block','host','mode']]==list(job)
  assert s['hash']==j['answer']==t.run.digest(p.with_suffix('.js').read_bytes())
  assert j['selected']==(released.select(msg)[0] if m=='routed' else [])
  assert released.prepare(msg)==route.prepare(msg)
  guide={'lean':Path('compact/lean.md').read_text(),'all':actual('all','').strip(),'routed':released.select(msg)[1]}[m]
  pairs=s['pairs'];u=j['usage']
  assert len(pairs)=={'dashboard':9,'viewer':4,'editor':4,'landing':1}.get(task,2)
  assert all(type(x)==bool for x in sum(pairs.values(),[])+list(s['core'].values()))
  r=dict(task=task,group=task+' '+h if task=='dashboard' else task,host=h,block=i,mode=m,selected=' '.join(j['selected']),guide=len(enc.encode(guide)),passed=sum(map(all,pairs.values())),eligible=len(pairs),core=sum(s['core'].values()),features=len(s['core']),input=u['input_tokens'],output=u['output_tokens'],cached=u['cached_input_tokens'],tokens=u['input_tokens']+u['output_tokens'],seconds=j['seconds'],reads=len(j['reads']),errors=len(s['errors']),hidden=int('archived hidden selection' in s.get('hazards',[])),duplicate=int(any('commit' in f or 'acknowledgement' in f for f in s.get('hazards',[]))),browser=s['browser'])
  for k,v in pairs.items(): r[k]=int(all(v))
  r['replay']=r['passed']
  if task=='dashboard':
   a=s['replay']['reject']
   if 'error' not in a and not r['recovery'] and pairs['recovery'][1] and a['retained'] and a['enabled'] and not a['writes'] and re.search('could|fail|retry|try again|unable',a['text'],re.I):r['replay']+=1
  rows.append(r)
 return rows
def rs(rows,m):return sorted([r for r in rows if r['mode']==m],key=lambda r:(r['task'],r['host'],r['block']))
def report(rows):
 print(len(rows),'of 132')
 groups=['dashboard both','dashboard bare','viewer','editor','landing','chat','tabs','dialog','suggestions']
 for m in modes:
  print(m,[(g,total(a,'passed'),total(a,'eligible'),total(a,'core'),total(a,'errors')) for g in groups for a in [[r for r in rs(rows,m) if r['group']==g]]])
 if len(rows)<132:return
 assert len(set(r['browser'] for r in rows))==1
 assert all(len(rs(rows,m))==44 for m in modes)
 with (root/'scores.csv').open('w',newline='',encoding='utf8') as f:
  w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
 out=[]
 def table(cols,items):
  out.extend(['| '+' | '.join(cols)+' |','|'+'---|'*len(cols)])
  for line in items:out.append('| '+' | '.join(map(str,line))+' |')
  out.append('')
 def note(s):out.extend([s,''])
 def frac(a,k='passed',n='eligible'):return str(total(a,k))+'/'+str(total(a,n))
 note('# UX Instinct · selective guidance')
 note('Each configuration received 44 requests. Lean uses the earlier project block. All supplies the entire library with the core. Routed supplies only selected text. The latter two use the same automatic prefix path. Every prompt and response hash was checked.')
 for label,subset in [('Original fixtures',[r for r in rows if r['task'] not in samples]),('New fixtures',[r for r in rows if r['task'] in samples]),('All fixtures',rows)]:
  note('## '+label)
  table(['Setup','Pairs','Replay','Core','Mean rule tokens','Mean input','Mean output','Mean total','Mean seconds','Probe errors'],[[m,frac(a),frac(a,'replay'),frac(a,'core','features'),*[round(avg(a,k),1) for k in ['guide','input','output','tokens','seconds']],total(a,'errors')] for m in modes for a in [rs(subset,m)]])
  a=rs(subset,'routed')
  table(['Routed vs','Rules saved','Mean input saved','Median input saved','Total tokens saved','Overall reduction'],[[m,f"{1-total(a,'guide')/total(b,'guide'):.1%}",round(avg(b,'input')-avg(a,'input'),1),stats.median(x['input']-y['input'] for x,y in zip(b,a)),total(b,'tokens')-total(a,'tokens'),f"{1-total(a,'tokens')/total(b,'tokens'):.2%}"] for m in ['lean','all'] for b in [rs(subset,m)]])
 note('## Behavior by task')
 table(['Task','Lean','All','Routed','Routed topics','Routed rule tokens'],[[group,*[frac(rs(a,m)) for m in modes],rs(a,'routed')[0]['selected'] or 'none',rs(a,'routed')[0]['guide']] for group in groups for a in [[r for r in rows if r['group']==group]]])
 note('## Dashboard risk flags and repeated runs')
 table(['Host','Mode','Scores out of nine','Hidden archive','Repeat commit','Core','Replay'],[[host,m,', '.join(str(r['passed']) for r in a),total(a,'hidden'),total(a,'duplicate'),frac(a,'core','features'),frac(a,'replay')] for host in ['both','bare'] for m in modes for a in [[r for r in rs(rows,m) if r['task']=='dashboard' and r['host']==host]]])
 note('## New checks')
 table(['Task','Pair','Lean','All','Routed'],[[task,k,*[str(total(rs(a,m),k))+'/3' for m in modes]] for task in samples for a in [[r for r in rows if r['task']==task]] for k in read(g.scorepath(next(j for j in jobs() if j[0]==task)))['pairs']])
 note('The original pairs expect a particular interaction convention. The dashboard replay accepts alternate visible error feedback. The supplementary city click replay is separate from pair scores. The autocomplete race check combines debounce and response handling. Chat composition uses synthetic keyboard events.')
 clicks=read(root/'replay.json')
 assert len(clicks)==9
 note(f"Visible-target click replay passed {sum(x['ok'] for x in clicks.values())}/9. A nested target was used in {sum(x.get('inner',False) for x in clicks.values())} build. This affects only the interpretation of core click success.")
 note('## Scaling')
 scale=read(root/'scale.json')
 table(['Entries','All tokens','Dashboard','Viewer','Static','Mixed','Max lookup ms'],[[x['n'],x['all'],*x['selected'],max(x['ms'])] for x in scale['growth']])
 note('Only 16 topics are real. Additional entries have unique nonmatching keywords and reused text. These are local selection tests. They measure text growth and a single timing observation per query, without claiming that larger libraries are equally accurate. Three-topic combinations were also checked with one known phrase per topic.')
 note('## Total model usage')
 table(['Setup','Input','Cached input','Output','Total','Tool events'],[[m,*[total(a,k) for k in ['input','cached','output','tokens','reads']]] for m in modes for a in [rs(rows,m)]])
 note('Cached input is included in input. A negative saving is an increase. No dollar price was reported. Small sample sizes and one model limit generalization. Full method and limitations are in README.md.')
 (root/'RESULTS.md').write_text('\n'.join(out),encoding='utf8')
if __name__=='__main__':report(collect())

