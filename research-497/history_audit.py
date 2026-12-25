import csv,json
from pathlib import Path
rows=[]
for mode in ['chat','typed']:
 for f in sorted(Path(mode).glob('show*.json')):
  data=json.loads(f.read_text(encoding='utf8'))
  keys=['undo','again','redo','reopen']
  vals=[data[k]['text'] for k in keys]
  a,b=data['draft']['text'],data['next']['text']
  assert a=='Print 62' and b=='Ink 93'
  row=dict(app=f.stem,mode=mode,**dict(zip(keys,vals)),sentOnce=all(data[k]['sent']==1 for k in ['sent','next']+keys),returned=any(a in v for v in vals),persisted=a in vals[-1],onlyNew=all(b.startswith(v) for v in vals),restored=vals[-2:]==[b,b],errors=len(data['errors']))
  rows.append(row)
  print(mode,f.stem,vals)
if len(rows)==24:
 with open('history.csv','w',newline='') as file:
  w=csv.DictWriter(file,fieldnames=rows[0]);w.writeheader();w.writerows(rows)

