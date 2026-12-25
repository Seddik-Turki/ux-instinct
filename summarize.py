"""Rebuild the summary from raw scored observations. No model calls."""
from pathlib import Path
import json, csv, itertools, statistics as st, collections,sys, math
sys.path.insert(0,'bench')
import run
def get(f):return json.loads(Path(f).read_text())
lock=get('results/freeze.json')
assert lock['files']==run.freeze()
jobs=lock['jobs']+get('transfer-plan.json')
assert len(jobs)==len(set(map(tuple,jobs)))==82
rows=[]
for task,arm,i in jobs:
 rel=Path(task)/(arm+'-'+str(i)+'.json')
 path=Path('scores')/rel
 if not path.exists():continue
 s=get(path);meta=get(Path('results')/rel)
 assert meta['prompt_sha256']==run.digest(run.request(task,arm).encode()) and not meta['tools'] and meta['returncode']==0
 assert meta['model']==lock['model']
 assert s['browser']=='159.0.8154.59'
 p=s['pairs'];c=s['core']
 assert len(p)==dict(dashboard=9,editor=4,viewer=4,landing=1)[task] and all(len(x)==2 for x in p.values())
 assert all(type(b)==bool for b in list(c.values())+sum(p.values(),[]))
 row=dict(task=task,arm=arm,block=i,score=sum(map(all,p.values())),possible=len(p),core=sum(c.values()),features=len(c),errors=len(s['errors']),flags=' / '.join(s.get('hazards',[])),seconds=meta['seconds'],**meta['usage'])
 for k,(a,b) in p.items():row[k+' A']=int(a);row[k+' B']=int(b);row[k]=int(a and b)
 for k,v in c.items():row['feature '+k]=int(v)
 rows.append(row)
def take(t,a):return sorted([r for r in rows if r['arm']==a and r['task']==t],key=lambda r:r['block'])
def total(rs,k):return sum(r[k] for r in rs)
def score(rs):return 100*total(rs,'score')/total(rs,'possible')
def metric(rs):
 return [round(score(rs),1),str(total(rs,'core'))+'/'+str(total(rs,'features')),sum(bool(r['flags']) for r in rs),sum(bool(r['errors']) for r in rs),round(st.mean(r['seconds'] for r in rs),1),round(st.mean(r['output_tokens'] for r in rs))]
for a in run.arms:
 rs=take('dashboard',a)
 if rs:print(a,[r['score'] for r in rs],metric(rs))
print(len(rows),'of',len(jobs))
if len(rows)<len(jobs):sys.exit(0)
with open('results.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
out=[]
def table(cols,data):
 out.append('| '+' | '.join(cols)+' |')
 out.append('|'+'---|'*len(cols))
 for r in data:out.append('| '+' | '.join(map(str,r))+' |')
 out.append('')
def title(s):out.append('## '+s+'\n')
out.append('# UX Instinct benchmark · frozen screening results\n')
title('Dashboard')
table(['Context','Pairs passed in each build (of 9)','Pairs %','Core','Flagged builds','With probe errors','Mean seconds','Mean output tokens'],[[a,', '.join(str(r['score']) for r in take('dashboard',a)),*metric(take('dashboard',a))] for a in run.arms])
title('Increment from the companion')
def diff(a,b,exclude=()):
 def value(r):return 100*(r['score']-sum(r[k] for k in exclude))/(9-len(exclude))
 d=[value(x)-value(y) for x,y in zip(take('dashboard',a),take('dashboard',b))]
 draws=sorted(st.mean(x) for x in itertools.product(d,repeat=5))
 return [f'{st.mean(d):+.1f}',f'{draws[78]:+.1f} to {draws[-79]:+.1f}',sum(v>0 for v in d),sum(v<0 for v in d)]
table(['Difference','Points','95% bootstrap interval','Blocks up','Blocks down'],[[a+' minus '+b,*diff(a,b)] for a,b in [('instinct','bare'),('combined','both'),('combined','generic'),('combined','matched')]])
out.append('The blocks randomize order, without shared model seeds. Each interval resamples five whole block differences with replacement using all 3,125 sequences. Only five builds per condition means low precision. No adjustment for multiple comparisons. Zero-width intervals reflect identical observed differences.\n')
title('Dashboard behaviors')
keys=list(get('scores/dashboard/bare-0.json')['pairs'])
table(['Passing builds of five',*run.arms],[[k,*[total(take('dashboard',a),k) for a in run.arms]] for k in keys])
title('Sensitivity to product choices')
table(['Removed from all builds','Comparison','Points','95% interval','Up','Down'],[[', '.join(x),'combined minus '+b,*diff('combined',b,x)] for x in [('draft','late save'),('selection boundary',),('draft','late save','selection boundary')] for b in ['both','matched']])
out.append('Exploratory exclusions follow observed confirmation prompts and persistent selection. The frozen primary score stays unchanged. A dismissed discard confirmation blocks the draft and navigation probes. Explicit cross-filter selection can be reasonable in some products.\n')
title('Observed flags')
flags=sorted(set(f for r in rows for f in r['flags'].split(' / ') if f))
table(['Pattern',*run.arms],[[f,*[sum(f in r['flags'] for r in take('dashboard',a)) for a in run.arms]] for f in flags])
out.append('Counts refer to fixture outcomes. An unchanged resubmit after acknowledgement loss means another click issued an additional commit. Selection across filters may be deliberate. Neither flag on its own establishes harm in a real product. Errors and unavailable journeys remain in the denominator.\n')
title('Held-out transfer')
for t in ['viewer','editor']:
 out.append('### '+t.title()+'\n')
 table(['Host','Host pairs','With UX','Host core','With UX core','Binding counts','Repeat counts'],[[h,*[str(total(take(t,a),'score'))+'/8' for a in [h,u]],*[metric(take(t,a))[1] for a in [h,u]],*[str(total(take(t,h),k))+' → '+str(total(take(t,u),k)) for k in ['binding','repeat']]] for h,u in [('both','combined'),('pro','pro+ux'),('flow','flow+ux'),('impeccable','impeccable+ux'),('vercel','vercel+ux')]])
 out.append('Two generations per cell. The four pairs cover state synchronization, typing, contextual binding and key repeat. Binding and repeat share the same underlying shortcut, so they do not measure independent improvements.\n')
out.append('Landing control scores for both and combined respectively are '+str([take('landing',a)[0]['score'] for a in ['both','combined']])+' out of one each.\n')
title('Resource use')
table(['Task','Builds','Input','Cached input','Output','Summed seconds'],[[t,len(rs),*[round(total(rs,k),1) for k in ['input_tokens','cached_input_tokens','output_tokens','seconds']]] for t in ['dashboard','viewer','editor','landing'] for rs in [[r for r in rows if r['task']==t]]])
out.append('Cached tokens are part of input. Codex CLI supplied no dollar charge. Concurrent durations are summed, so they exceed elapsed wall time. Only successful generation metadata appears here. See results/failed.jsonl if present for launch failures.\n')
Path('RESULTS.md').write_text('\n'.join(out),encoding='utf8')

