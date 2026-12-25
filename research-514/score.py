from pathlib import Path
import json,hashlib,csv
from fix import patch
sha=lambda b:hashlib.sha256(b).hexdigest()
rows=[]
for p in sorted(Path('frames').glob('*-prior-*.json')):
 r=json.loads(p.read_text())
 n=r['app']
 original=json.loads((Path('../research-512/frames')/p.name).read_text())
 f=Path('../research-488/outputs')/(n+'.html')
 assert sha(f.read_bytes())==original['source']
 assert not r['errors'] and r['source']==sha(patch(n,f.read_text(encoding='utf8')).encode())==sha((p.parent/f.name).read_bytes())
 if r['w']==680:
  a,b,c,changed,focus=r['pointer']
  assert a==b==c and changed and focus
 for k in ['start','leftView','rightView']:
  assert sha(p.with_suffix('.'+k+'.jpg').read_bytes())==r[k]
 for i,k in enumerate(['left','right']):
  t=r[k];a=t['before'];b=t['after']
  assert b[i]>a[i] and b[1-i]==a[1-i] and t['back']==a and all(t[j]['focus'] and all(t[j]['points']) for j in ['start','end'])
  rows.append([n,r['w'],k,r['over'],original['start']==r['start'],original[k+'View']==r[k+'View'],t['tabs']])
assert len(rows)==32
with open('score.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['app','width','slider','overflow','same_opening','same_focused','tabs']);w.writerows(rows)
print('checks',len(rows),'outside landscape mismatches',[r for r in rows if r[1]!=680 and not all(r[4:6])],'overflow',sum(r[3] for r in rows))
