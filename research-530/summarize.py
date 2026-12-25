"""Use after blind ratings. Reads only study capture metadata and generated app receipts."""
from prepare import *
from collections import defaultdict
def summarize(groups,frames):
 if len(groups)!=8 or any(set(g)!={'control','skill'} for g in groups.values()):raise ValueError('Require all eight verified pairs')
 buckets=defaultdict(list)
 for (app,model,rep),files in groups.items():
  for w,h in sizes:
   pair={}
   for arm,file in files.items():
    path=frames/(file.stem+'-'+str(w)+'.jpg')
    meta=read(path.with_suffix('.json'))
    assert meta['app']==sha(render(file).encode()) and meta['image']==sha(path.read_bytes())
    assert not meta['errors'] and meta['stats'][:2]==[w,h]
    d=meta['contrast']
    scored=[x for x in d['rows'] if 'ratio'in x]
    low=[x for x in scored if x['ratio']<(3 if x['large'] else 4.5)]
    assert len(scored)==d['scored'] and len(d['rows'])==d['candidates']
    assert d['low']==(len(low) if scored else None)
    assert d['actions']==(sum(t['action'] for t in low) if scored else None)
    pair[arm]={k:d[k] for k in ('low','actions','scored','candidates')}
   buckets[model,w].append(dict(app=app,repeat=rep,**pair))
 return [summarize_bucket(m,w,pairs) for (m,w),pairs in sorted(buckets.items())]
def summarize_bucket(model,w,pairs):
 valid=[r for r in pairs if r['control']['scored'] and r['skill']['scored']]
 summary=dict(model=model,width=w,total=len(pairs),matched=len(valid),missing=len(pairs)-len(valid),pairs=pairs)
 for arm in ['control','skill']:
  summary[arm]={k:sum(p[arm][k] for p in valid) for k in ['low','scored','candidates']}
  summary[arm]['screens_with_flagged_actions']=sum(p[arm]['actions']>0 for p in valid)
  summary[arm]['missing']=sum(not p[arm]['scored'] for p in pairs)
  summary[arm]['flag_rate']=summary[arm]['low']/summary[arm]['scored'] if valid else None
 diff=[p['skill']['low']*p['control']['scored']-p['control']['low']*p['skill']['scored'] for p in valid]
 summary['lower_equal_higher']=[sum((x>0)-(x<0)==sign for x in diff) for sign in [-1,0,1]]
 return summary
if __name__=='__main__':
 report=summarize(pairs(),root/'frames')
 assert len(report)==6 and all(s['total']==4 for s in report)
 with (root/'contrast-results.json').open('x') as f:json.dump(report,f,indent=2)

