import json,csv,sys
from pathlib import Path
def score(d):
 v=[d[k]['text'] for k in ['draft','sent','next','undo','again','redo','reopen']]
 a,b='Print 62','Ink 93'
 once=all(d[k]['sent']==1 and not d[k]['other'] for k in ['sent','next','undo','again','redo','reopen'])
 clean=not d['errors'] and d['enabled'] and v[:3]==[a,'',b] and not d['draft']['sent'] and once
 new=all(b.startswith(t) for t in v[3:])
 undo=len(v[4])<=len(v[3])<len(b)
 redo=len(v[4])<len(v[5]) and v[5]==v[6]
 return dict(ready=clean,returned=any(a in t for t in v[3:]),stored=a in v[6],prefix=new,undo=undo,redo=redo,full=v[5:]==[b,b],ok=clean and new and undo and redo)
if __name__=='__main__':
 rows=[]
 for folder in ['chat','typed']:
  for f in sorted(Path(folder).glob('show*.json')):
   rows.append(dict(app=f.stem,mode=folder,arm=f.stem.split('-')[-1],**score(json.loads(f.read_text()))))
 for mode in ['chat','typed']:
  for arm in ['control','prior','nudge']:
   part=[r for r in rows if r['mode']==mode and r['arm']==arm]
   if part:print(mode,arm,len(part),{k:sum(r[k] for r in part) for k in list(rows[0])[3:]})
 if len(rows)==24:
  with open('recovery.csv','w',newline='') as g:
   w=csv.DictWriter(g,fieldnames=rows[0]);w.writeheader();w.writerows(rows)

