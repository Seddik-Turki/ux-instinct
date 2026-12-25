from pathlib import Path
import sys,importlib.util,json
root=Path(__file__).resolve().parent
def route(n):
 path=root.parent/f'research-{n}/release/package/route.py'
 spec=importlib.util.spec_from_file_location('route'+str(n),path)
 mod=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(mod)
 return mod
def read(n,file):
 return json.loads((root.parent/f'research-{n}'/file).read_text(encoding='utf8'))
sets=[(41,'cases'),(41,'holdout'),(44,'cases'),(44,'unseen'),(45,'fresh'),(47,'external'),(47,'cases')]
stats={}
for n in [243,247]:
 mod=route(n)
 results={}
 for i,f in sets:
  key=str(i)+'-'+f
  wrong=[]
  data=read(i,f+'.json')
  for j,test in enumerate(data):
   q=test[1] if i==41 else test[0]
   ids,s=mod.select(q)
   assert len(s)<=1450
   if i==41:ok=(test[0].lstrip('!') in ids)==(test[0][0]!='!')
   else:ok=('reviewedits' in ids)==test[1] and (test[2]==None or ('suggestions' in ids)==test[2])
   if not ok:wrong.append(j+1)
  results[key]=dict(total=len(data),passed=len(data)-len(wrong),miss=wrong)
 print(n,[str(d['passed'])+'/'+str(d['total']) for d in results.values()])
 stats[n]=results
for i in (38,43,51):
 for app,q in read(i,'briefs.json').items():
  ids,body=mod.select(q)
  print(app,len(body),ids)
  if app in ('liner','margin','folio'):
   for part in ['Preview without saving','older acknowledgement','independent history','proposal status']:assert part in body
  if app in ('beacon','wing','relay'):assert 'at every width' in body and 'reply ID' in body
  if app in ('prism','kinetic','burr'):assert 'fullscreenchange' in body and 'mask scale' in body
(root/'coverage.json').write_text(json.dumps(stats,indent=2))
















































