"""Consolidate separately collected extra checks without changing outcome totals."""
from review import *
import csv
def collect():
 rows=[]
 def result(name,r):
  outcome='?' if r.get('errors') or 'success' not in r else ('pass' if r['success'] else 'fail')
  if name.startswith('Delayed') and not r.get('overlap'):return 'no overlap'
  return outcome
 for v in read(root/'audit.json'):
  if not v['verified'] or 'draft' in v['file']:continue
  stem=Path(v['file']).stem
  for kind,label,keys in [('density','Tap lid and knob after orbit',['1.5','2']),('cross','Send and draft in different tabs',['send-first','draft-first']),('jump','Quote the second identical message',['390','1280']),('lag','Delayed Web Lock request',['forward','reverse'])]:
   p=root/f'{stem}-{kind}.json'
   if not p.exists():continue
   obs=read(p)
   for k in keys:
    r=obs[k]
    rows.append([stem,label,k,result(label,r),json.dumps({a:b for a,b in r.items() if a not in ('storage','errors')},ensure_ascii=False)])
 with (root/'additional.csv').open('w',encoding='utf8',newline='') as f:
  writer=csv.writer(f)
  writer.writerow(['revision','task','condition','result','observations'])
  writer.writerows(rows)
 print(len(rows),'secondary observations')
if __name__=='__main__':collect()
