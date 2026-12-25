from review449 import *
from secondary import report
import metrics
from collections import Counter
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
rows=[]
for name,model,arm in plan:
 n=f"{name}-{model.split('-')[-1]}-{arm}"
 f=out/(n+'.html')
 if n not in cfg or not all((store/(n+'.'+m+'.json')).exists() for m in groups if not cfg[n].get('blockedChat') or m=='fold'):continue
 info=matches(f)
 s=read(root/'survey'/(n+'.json'))
 assert all(not v['errors'] for v in s.values())
 d=replays.grade(n)|report(n)
 if any(t not in d for t in ['arrowsHeldUndo','verticalHeldUndo','escapeCancel','blurCancel']):continue
 assert cfg[n].get('noHistory') or 'editionCycle' in d,n
 blocked=cfg[n].get('blockedChat')
 r=read(root/'preview-checks'/(n+('.issue' if blocked else '.json')))
 if blocked:assert 'not visible' in r['issue'] and read(here/'blocked.json')['hidden']
 assert all(r[k] for k in (fields[:2] if blocked else fields)) and not r['errors'] and r['source']==info['output']
 assert sha(render449.app(f).replace('__SAVED__','[]',1).encode())==r['preview']
 if any(not grade(n,m) for m in modes if not (m=='chat' and cfg[n].get('blockedChat'))):continue
 if not blocked and not all((follow.diag/(n+'.'+m+'.json')).exists() for m in follow.method_labels):continue
 for method in ([] if blocked else follow.method_labels):
  stats,_=follow.checked_send(f,method)
  d[method+'Delivered']=stats['delivered']
  d[method+'Cycle']=stats['cycle']
 if not all((resize.base/(n+'.'+m+'.json')).exists() for m in resize.methods):continue
 movement=metrics.compare(n)
 assert movement['matched'],n
 d.update({k:v for k,v in movement.items() if k not in ['arm','app']})
 d['primary']=bool(d.get('clickDelivered') and d.get('clickCycle'))
 d['duplicateIDs']=max(sum(len(v) for v in t['duplicateIDs']) for t in s.values())
 pics=gallery_pair(f,'Review')
 assert len(pics)==140
 d.update(bothTexts=None if blocked else d['description'] and d['notes'],keyUndo=d['arrowsHeldUndo'] or d['verticalHeldUndo'],overflow=max(v['overflow'] for v in s.values()),images=sum(bool(pic) for pic,label in pics.values()),model=model)
 d.update({k:sum(a[k] for a in info['usage']) for k in ['input_tokens','output_tokens']})
 rows.append(d)
print(len(rows),'fully checked')
for arm in ['control','prior','nudge']:
 group=[r for r in rows if r['arm']==arm]
 keys=['primary','addedJump','cleanResize','clickDelivered','enterDelivered','bothTexts','allFour','wholeChat','wholePose','keyUndo','escapeCancel','blurCancel','editionCycle','images','input_tokens','output_tokens']
 print(arm,len(group),{k:sum(r.get(k) or 0 for r in group) for k in keys})
if len(rows)+len(read(here/'failures.json'))==12:
 with open('combined.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
else:print('pending',set(cfg)-{r['app'] for r in rows})

