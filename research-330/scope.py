from pathlib import Path
import importlib.util,sys,hashlib,json,csv
def load(rev):
 spec=importlib.util.spec_from_file_location('m'+str(rev),Path('../research-'+str(rev)+'/release/package/route.py'))
 m=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(m)
 return m
fields={
'book editing':['chapter','manuscript','short story'],
'technical publishing':['document','field report','reference guide'],
'education':['lesson','course introduction','tutorial'],
'communications':['announcement','bulletin','press release'],
'media':['script','transcript','episode summary'],
'editorial':['article','feature article','essay'],
'commerce':['product description','listing copy','catalog entry'],
'planning':['creative brief','agenda','proposal']}
rows=[]
for area,nouns in fields.items():
 for n in nouns:
  for action in ['edit','revise','draft']:
   for kind,obj in [('body',n),('title',n+' title'),('schedule',n+' publication date')]:
    q='Build a '+area+' workspace for three projects. For each project a writer can '+action+' the '+obj+' and chat with a teammate. Include an offline mode switch. Use localStorage as the simulated backend. Return one standalone HTML file.'
    rows.append(dict(area=area,field=n,verb=action,kind=kind,q=q))
for rev in sys.argv[1:]:
 m=load(rev)
 data=[]
 for r in rows:
  h=m.guidance(r['q'],True)
  data.append(dict(**r,active=bool(h),scope='Scope undo and redo' in h,remote='Also on remote Send.' in h,size=len(h)))
 with open('routing-'+rev+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
 print(rev,len(rows),hashlib.sha256(json.dumps(rows).encode()).hexdigest())
 for kind in ['body','title','schedule']:
  d=[x for x in data if x['kind']==kind]
  print(kind,len(d),*[sum(x[k] for x in d) for k in ['active','scope','remote']])
 print('misses',[(n,sum(x['remote'] for x in data if x['field']==n and x['kind']=='body')) for l in fields.values() for n in l if not all(x['remote'] for x in data if x['field']==n and x['kind']=='body')])
