from experiment import *
import tempfile,csv,re,statistics as st,itertools,collections,tiktoken
def read(p): return json.loads(p.read_text())
def avg(rs,k):return st.mean(r[k] for r in rs)
def total(rs,k):return sum(r[k] for r in rs)
def collect():
 check()
 seen={}
 rows=[]
 installed={}
 with tempfile.TemporaryDirectory() as tmp:
  for mode in modes:
   d=Path(tmp)/mode;d.mkdir()
   prep(d,mode)
   installed[mode]={p.relative_to(d).as_posix():t.run.digest(p.read_bytes()) for p in d.rglob('*') if p.is_file() and '.git' not in p.parts}
 for job in plan():
  task,arm,i,host,m=job
  if not g.scorepath(job).exists():continue
  p=t.path(job);j=read(p.with_suffix('.json'));s=read(g.scorepath(job))
  assert j['model']==t.run.MODEL and j['files']==installed[m]
  assert j['prompt']==t.run.digest(t.prompt(task,host).encode())==seen.setdefault((task,host,i),j['prompt'])
  assert [j[k] for k in ['task','arm','block','host','mode']]==list(job)
  assert s['hash']==j['answer']==t.run.digest(p.with_suffix('.js').read_bytes())
  pairs=s['pairs'];u=j['usage']
  assert len(pairs)=={'dashboard':9,'editor':4,'viewer':4,'landing':1}[task]
  assert all(type(x)==bool for x in sum(pairs.values(),[])+list(s['core'].values()))
  row=dict(task=task,host=host,block=i,mode=m,passed=sum(map(all,pairs.values())),eligible=len(pairs),core=sum(s['core'].values()),features=len(s['core']),input=u['input_tokens'],output=u['output_tokens'],cached=u['cached_input_tokens'],tokens=u['input_tokens']+u['output_tokens'],seconds=j['seconds'],reads=len(j['reads']),errors=len(s['errors']),hidden=int('archived hidden selection' in s.get('hazards',[])),duplicate=int(any('commit' in f or 'acknowledgement' in f for f in s.get('hazards',[]))),browser=s['browser'])
  for k,v in pairs.items(): row[k]=int(all(v))
  row['replay']=row['passed']
  if task=='dashboard':
   a=s['replay']['reject']
   if 'error' not in a and not row['recovery'] and pairs['recovery'][1] and a['retained'] and a['enabled'] and not a['writes'] and re.search('could|fail|retry|try again|unable',a['text'],re.I):row['replay']+=1
   row['protected']=int(bool(s['replay']['draft']['dialogs']) and s['replay']['draft'].get('stayed',False))
  rows.append(row)
 return rows
def select(rows,m,task=None,host=None):
 return sorted([r for r in rows if r['mode']==m and (not task or r['task']==task) and (not host or r['host']==host)],key=lambda r:(r['task'],r['host'],r['block']))
groups=[('dashboard','both'),('dashboard','bare'),('viewer',None),('editor',None),('landing',None)]
def report(rows):
 print(len(rows),'of',len(plan()),flush=True)
 for m in modes:
  rs=select(rows,m)
  if rs:print(m,[(len(a),total(a,'passed'),total(a,'replay')) for a in [select(rows,m,*k) for k in groups]],total(rs,'errors'))
 if len(rows)<len(plan()):return
 assert len(rows)==128 and len({x['browser'] for x in rows})==1
 with (root/'scores.csv').open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
 enc=tiktoken.get_encoding('o200k_base')
 sizes={m:len(enc.encode(p.read_text())) for m,p in [('full',Path('activation/package/project.md')),('lean',root/'lean.md'),('micro',root/'micro.md')]}
 out=['# Automatic guidance and context cost','']
 def table(cols,data):
  out.extend(['| '+' | '.join(cols)+' |','|'+'---|'*len(cols)])
  for r in data:out.append('| '+' | '.join(map(str,r))+' |')
  out.append('')
 def note(s):out.extend([s,''])
 rs={m:select(rows,m) for m in modes}
 baseline=avg(rs['none'],'input')
 added=avg(rs['full'],'input')-baseline
 note('## Mean tokens per build')
 table(['Mode','Rule text','Input','Added input','Overhead saved','Output','Input + output','Cached input','Seconds'],[[m,sizes.get(m,0),round(avg(a,'input'),1),round(avg(a,'input')-baseline,1),f"{1-(avg(a,'input')-baseline)/added:.1%}" if m!='none' else '—',*[round(avg(a,k),1) for k in ['output','tokens','cached','seconds']]] for m,a in rs.items()])
 note('Rule text uses o200k_base on normalized newlines. Added input subtracts the no-guidance mean over the same 32 requests. Full includes the installed skill. The short variants contain the automatic block alone. Cached input is a subset of input. Overall means reflect the task mix, including 20 media and editor runs per mode. No monetary cost was provided.')
 note('## Matched requests')
 def compare(m):
  r=rs[m]
  deltas=[a['input']-b['input'] for a,b in zip(r,rs['none'])]
  control=[a['input']-b['input'] for a,b in zip(rs['full'],rs['none'])]
  savings=[a['input']-b['input'] for a,b in zip(rs['full'],r)]
  return [m,st.median(deltas),f'{1-st.median(deltas)/st.median(control):.1%}',st.median(savings),round(avg(rs['full'],'input')-avg(r,'input'),1),f"{1-total(r,'tokens')/total(rs['full'],'tokens'):.2%}"]
 table(['Mode','Median added input','Median overhead saved','Median input saved vs full','Mean input saved vs full','Total saved vs full'],[compare(m) for m in modes[1:]])
 note('Pairs match task, host and randomized block. Median overhead saved compares medians of paired deltas against no guidance. Total savings include outputs. A negative saving means a larger request. These additional cost summaries were chosen after seeing large between-session fluctuations. They do not change behavioral grading.')
 note('## What stayed working')
 eligible=['full']
 checks={}
 for m in ['micro','lean']:
  issues=[]
  for task,host in groups:
   x=select(rows,m,task,host);y=select(rows,'full',task,host)
   for k in ['passed','core','hidden','duplicate']:
    if (total(x,k)-total(y,k))*(-1 if k in ['hidden','duplicate'] else 1)<0:issues.append([task,host,k])
  checks[m]=issues
  if not issues:eligible.insert(0,m)
  note(m.title()+' · '+('No observed drop on the prespecified group checks.' if not issues else 'Below full on '+', '.join(' '.join(filter(None,p)) for p in issues)+'.'))
 best=min(eligible,key=lambda m:sizes[m])
 (root/'choice.json').write_text(json.dumps(dict(choice=best,sizes=sizes,issues=checks),indent=2))
 for task,host in groups:
  note('### '+task.title()+(' · '+host if host else ''))
  sets={m:select(rows,m,task,host) for m in modes}
  table(['Mode','Pairs','Replay','Core','Mean input','Mean output','Hidden archives','Repeat flags','Probe errors'],[[m,str(total(a,'passed'))+'/'+str(total(a,'eligible')),total(a,'replay'),str(total(a,'core'))+'/'+str(total(a,'features')),round(avg(a,'input')),round(avg(a,'output')),total(a,'hidden'),total(a,'duplicate'),total(a,'errors')] for m,a in sets.items()])
  keys=list(read(g.scorepath(next(j for j in plan() if j[0]==task)))['pairs'])
  table(['Passing builds',*modes],[[k,*[total(a,k) for a in sets.values()]] for k in keys])
  if task=='dashboard':
   for m in ['micro','lean']:
    ds=[100*(x['passed']-y['passed'])/9 for x,y in zip(sets[m],sets['full'])]
    draws=sorted(st.mean(seq) for seq in itertools.product(ds,repeat=5))
    note(f"{m.title()} minus full {st.mean(ds):+.1f} points. Descriptive 95% block bootstrap range {draws[78]:+.1f} to {draws[-79]:+.1f}.")
 note('## Total usage for each set of 32 builds')
 table(['Mode','Input','Output','Total','Tool events'],[[m,*[total(a,k) for k in ['input','output','tokens','reads']]] for m,a in rs.items()])
 note('A tie in this small sample cannot establish equivalence. Compare per-behavior counts for tradeoffs masked by totals. The bootstrap resamples whole matched blocks, with all 3,125 sequences and no shared model seeds. See the methods for limitations.')
 (root/'RESULTS.md').write_text('\n'.join(out),encoding='utf8')
if __name__=='__main__':report(collect())

