from overlap import *
import csv,zipfile
for page in ['Review','Revision']:
 assert len(read(work/('qa'+page+'.json')))==64
rows=[]
for name in cfg:
 f=item(name)
 meta=verify(f)
 r=dict(name=name,sha256=meta['output'],hintChars=len(meta['hint']))
 for mode in cases+['replace']:
  d=read(work/'outputs'/(name+'.'+mode))
  assert not d['errors'] and not d.get('issue')
  if mode=='replace':assert d['before']==[a,b]
  r[mode]=d['pass' if mode=='replace' else 'passed']
  if mode!='replace':r[mode+'Storage']=all(d['second'])
 rows.append(r)
 print(name,*[int(r[k]) for k in cases+['replace']])
with open('checks.csv','w',newline='') as fp:
 w=csv.DictWriter(fp,fieldnames=rows[0])
 w.writeheader()
 w.writerows(rows)
for stem in ['cue-astra-delta','cue-sol-delta']:
 assert verify(item(stem))['hint']==get(work/'proposed.txt').strip()
 for mode in ['native','keyboard','sent','afterSend','ime','access','phone','fast','offline','project','branch','empty','selection','typing','reloadnote','reloadmsg']:
  d=read(work/'outputs'/(stem+'.'+mode))
  assert not d.get('errors') and not d.get('issue'),(stem,mode)
  if not all(not x if k in ['injected','overflow'] else x for k,x in d.items() if type(x)==bool):print('miss',stem,mode)
  if mode.startswith('reload'):assert d['tests']==[True]*3
timings=[]
for f in sorted((work/'outputs').glob('*.timing*')):
 d=read(f)
 assert not d['errors'] and d['before']==[a,b]
 timings.append(dict(app=f.stem,run=f.suffix[-1],holdMs=d['delay'],expectedCount=d['moon'][2],otherDraftSent=d['moon'][3],newerDraftRemains=d['moon'][1]==b,passed=d['pass']))
with open('timings.csv','w',newline='') as fp:
 w=csv.DictWriter(fp,fieldnames=timings[0])
 w.writeheader()
 w.writerows(timings)
print('timings',len(timings))
if Path('README.md').exists():
 assert len(timings)==18
 with zipfile.ZipFile('Cuehouse-99.zip','w',zipfile.ZIP_DEFLATED) as z:
  for n in ['README.md','Review.html','Revision.html','qaReview.json','qaRevision.json','protocol.md','brief.txt','proposed.txt','freeze.json','checks.csv','timings.csv','unit.log','coverage.log','install.log','UX-Instinct-v2.17.8-candidate.zip','overlap.py','replace.py','timing.py','imecheck.py','imecheck.json','pin.py','pinned_test.py','guard.py','reopen.py','qa.py']:z.write(n)
  for f in (work/'outputs').glob('cue-*'):
   if f.suffix not in ['.attempt','.json','.stale']:z.write(f,'evidence/'+f.name)
 with zipfile.ZipFile('Cuehouse-99.zip') as z:assert not z.testzip()


