"""Consolidate supplemental results without inferring that a stored key is visible."""
from pathlib import Path
import json,csv
root=Path(__file__).resolve().parent
def export():
 rows=[]
 for f in sorted(root.glob('liner-*-collision.json')):
  rec=json.loads(f.read_text(encoding='utf8'))
  stem,order,_=f.stem.rsplit('-',2)
  row=dict(output=stem,order=order,overlap=rec.get('overlap'),writes=rec.get('writes'),control=rec.get('control') or '',unclear=rec.get('unclear','') or rec.get('errors') or '')
  for k in ['present_in_store','initial','opened','available','reopened']:
   row[k]=''.join('AB'[i] for i,ok in enumerate(rec[k]) if ok) if k in rec else '?'
  for k in ['opening_wrote','primary_changed','both_survive']:row[k]=rec.get(k,'?')
  rows.append(row)
 if not rows:return
 with (root/'same-phrase.csv').open('w',encoding='utf8',newline='') as f:
  wr=csv.DictWriter(f,fieldnames=rows[0].keys());wr.writeheader();wr.writerows(rows)
 for r in rows:
  if r['order']=='forward':print(r['output'],r['overlap'],r['control'],r['initial'],r['available'],r['reopened'])
if __name__=='__main__':export()
