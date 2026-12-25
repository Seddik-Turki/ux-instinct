from pathlib import Path
import json,hashlib,csv
rows=[]
for f in sorted(Path('../research-284/outputs').glob('*.html')):
 a,b=[json.loads((Path('../research-'+str(i))/(f.stem+'.json')).read_text()) for i in (293,294)]
 for d in [a,b]:
  assert d['source']==hashlib.sha256(f.read_bytes()).hexdigest() and d['setup'] and not d.get('issue') and not d['errors']
 assert b['again']==b['camera']
 rows.append(dict(build=f.stem,typing=a['typing'],isolated=a['isolated'],grouped=a['grouped'],camera=b['cameraSafe'],repeat=b['repeatSafe'],resume=b['resume'],undo=b['undo']))
assert len(rows)==8
with open('focus.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=list(rows[0]))
 w.writeheader()
 w.writerows(rows)
for arm in ['control','nudge']:
 print(arm,{k:sum(r[k] for r in rows if r['build'].endswith(arm)) for k in list(rows[0])[1:]})
