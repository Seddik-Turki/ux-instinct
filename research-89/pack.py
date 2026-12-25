from study import *
import csv
rows=[]
for f in sorted(out.glob('*-*-*-*.json')):
 r=read(f)
 assert r['firstLive']==[1,0] and r['secondLive']==[0,1] and r['firstSaved'] and not r['errors'],f
 row={k:r[k] for k in ['app','model','arm','mode','success','sha']}
 for stage in ['afterWrite','saved']:
  for mark in ['Cobalt 481','Amber 269']:row[stage+mark.split()[0]]=any(mark in v for k,v in r[stage])
 row.update(firstCount=r['restored'][0][0],secondCount=r['restored'][1][1])
 rows.append(row)
assert len(rows)==36
with open('checks.csv','w',newline='') as fp:
 w=csv.DictWriter(fp,fieldnames=rows[0])
 w.writeheader()
 w.writerows(rows)
for m in ['sol','astra']:
 for suffix,keys in [('restored',['correct','atomic','redoCorrect','survived','baseIntact','duringIntact','pairsIntact']),('switch',['switchBack','reopened','savedSnapshot','independent'])]:
  r=read(out/f'folio-{m}-revised.{suffix}')
  assert all(r[k] for k in keys) and not r['errors']
for app in ['folio','radio']:
 for arm in ['control','inline','revised']:
  q=[r for r in rows if r['app']==app and r['arm']==arm and r['mode']!='serial']
  print(app,arm,sum(r['success'] for r in q),len(q))
assert 'OK' in get(root/'unit.log') and 'Pass 13' in get(root/'install.log')
with zipfile.ZipFile('Two-tabs-89.zip','w',zipfile.ZIP_DEFLATED) as z:
 for n in ['README.md','Original.html','Review.html','Revision.html','checks.csv','proposed.txt','protocol.md','freeze.json','brief.txt','UX-Instinct-v2.17.2-candidate.zip','unit.log','coverage.log','install.log']:z.write(n)
with zipfile.ZipFile('Two-tabs-89.zip') as z:assert not z.testzip()

