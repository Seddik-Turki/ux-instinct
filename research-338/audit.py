from check import *
rows=list(csv.DictReader(Path('results.csv').open()))
assert len(rows)==8
for arm in ['control','nudge']:
 names=[r['build'] for r in rows if r['build'].endswith(arm)]
 assert len(names)==4
 for mode in ['direct','switch','typed','browser']:
  vals=[]
  for n in names:
   d=read(lab/(n+'.'+mode+'.cause'))
   assert d['source']==matches(out/(n+'.html'))['output'] and not d.get('issue') and not d['errors']
   vals.append((d['restored'],d.get('chat',True)))
  print(arm,mode,sum(a and b for a,b in vals),sum(not b for a,b in vals))
for f in ['steps_check.json','tabChecks.json','fullscreen-check-338.json']:
 print(f,read(lab/f))

