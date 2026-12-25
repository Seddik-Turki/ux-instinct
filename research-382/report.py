from handoff import *
import csv
rows=[]
for tag,study,arm in [('alone',382,'control'),('2.17.95',382,'nudge')]:
 batch=[]
 for i in [1,2]:
  for name in ['astra','sol']:
   n=f'show{i}-{name}-{arm}'
   d=root.parent/f'research-{study}'
   f=d/'outputs'/(n+'.html')
   if '--partial' in sys.argv and not (shots/(str(study)+'-'+n+'.same.json')).exists() and n not in read(d/'selectors.json'):continue
   s=read(d/'selectors.json')[n]
   meta=matches(f)
   assert meta['hint']==('' if arm=='control' else get(d/'revised.txt').strip())
   assert meta['valid'] and meta['model'].endswith(name) and not meta['traces']
   row=dict(version=tag,build=n,started=not s.get('fatal'))
   for a in ['button','enter','edit']:
    prefix=str(study)+'-'+n+'.'+a
    v=read(root/'restored'/(prefix+'.json'))
    assert v['source']==meta['output'] and not v.get('issue') and not v.get('errors'),prefix
    for k in ['written','restoredView','posted','reopened']:
     if k in v:assert sha((root/'restored'/(prefix+'.'+k+'.jpg')).read_bytes())==v[k]
    row[a]=v['outcome']
    if a=='button':row['restored']=v.get('restored')
    row[a+'Notes']=v.get('notes')
   if row['started']:
    for m in ['same','competing']:
     prefix=str(study)+'-'+n+'.'+m
     v=read(shots/(prefix+'.json'))
     assert v['source']==meta['output'] and not v.get('issue') and not v.get('errors'),prefix
     for k,snap in v.items():
      if isinstance(snap,dict):assert sha((shots/(prefix+'.'+k+'.jpg')).read_bytes())==snap['image']
     row[m]=v['outcome']
     if row[m]=='Passed':
      assert v['final']['count']==1 and v['final']['chat']==(later if m=='competing' else '')
      assert v['home']['count']==1 and v['notes'] and not v['resurrected'] and v['durable']
   rows.append(row)
   batch.append(row)
 print(tag,len(batch),{k:sum(x.get(k) in [True,'Passed','Sent once'] for x in batch) for k in ['started','restored','button','enter','edit','same','competing','buttonNotes']})
if '--partial' not in sys.argv:
 assert len(rows)==8
 with open('summary.csv','w',newline='') as stream:
  w=csv.DictWriter(stream,fieldnames=list(dict.fromkeys(k for row in rows for k in row)))
  w.writeheader();w.writerows(rows)
