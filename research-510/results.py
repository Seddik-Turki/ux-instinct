from pathlib import Path
import csv,json,collections
rows=[]
for p in sorted(Path('frames').glob('*.json')):
 r=json.loads(p.read_text())
 assert not r['errors']
 for state in ['start','short','wide','return']:
  d=r[state];btn=d['send'];t=d['chat']
  row=dict(app=r['app'],study=r['study'],assisted=r['app'].endswith('nudge'),state=state,draft=d['draft'],focus=t['focus'],field=t['points'][0],send=btn['points'][0] and d['enabled'],allpoints=all(btn['points']),feed=r[state]['log']['pixels'],overflow=d['overflow'])
  if row['feed']<40 or not all(row[k] for k in ['field','draft','focus','send','allpoints']) or row['overflow']:print(p.stem,state,row['feed'],[k for k,v in row.items() if v is False and k!='assisted'])
  rows.append(row)
if len(rows)==64:
 with open('results.csv','w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 for flag in (False,True):
  for state in ['start','short','wide','return']:
   a=[x for x in rows if x['state']==state and x['assisted']==flag]
   print(flag,state,len(a),[sum(x[k] for x in a) for k in ['draft','focus','field','send','allpoints','overflow']],sorted(x['feed'] for x in a))
