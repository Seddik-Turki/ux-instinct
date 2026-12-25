from review import *
import csv,zipfile
rows=[]
times=[]
def write(file,records):
 with open(file,'w',newline='') as fp:
  w=csv.DictWriter(fp,fieldnames=records[0])
  w.writeheader()
  w.writerows(records)
for name in cfg:
 if not name.endswith(('control','bound','durable')):continue
 f=item(name)
 meta=verify(f)
 arm=name.split('-')[-1]
 assert meta['hint']==('' if arm=='control' else get((work if arm=='durable' else recent)/'proposed.txt').strip())
 row=dict(name=name,sha256=meta['output'],hintChars=len(meta['hint']),inputTokens=meta['usage'][0]['input_tokens'])
 for case in cases+['restart','clear']:
  d=result(f,case)
  assert not d.get('errors') and not d.get('issue')
  row[case]=d['passed']
 for mode in ['note','msg','click','key']:
  d=result(f,mode)
  assert not d.get('errors') and not d.get('issue')
  if mode in ['note','msg']:
   assert d['focus'] and d['preedit'] and d['committed']
   for label in ['held','private','reopened']:row[mode+label]=d[label]
  else:
   assert d['before']==[a,b]
   row[mode+'Sent']=d['moon'][2:]==[1,0]
   row[mode+'OtherSent']=d['moon'][3]>0
   row[mode+'Recovered']=d['moon'][1]==b
  row[mode]=d['pass']
 if arm!='control':
  for i in range(6):
   d=read((work if arm=='durable' else recent)/'outputs'/(name+'.timing'+str(i)))
   assert d['before']==[a,b] and not d['errors']
   times.append(dict(name=name,run=i,holdMs=d['delay'],correct=d['moon'][2:]==[1,0],wrongSent=d['moon'][3]>0,recovered=d['moon'][1]==b,passed=d['pass']))
 print(name,*[int(row[k]) for k in list(cases)+['note','msg','click','key']])
 rows.append(row)
write('checks.csv',rows)
write('timing.csv',times)
assert len(rows)==6 and len(times)==24
for page in ['Review','Revision']:assert len(read(work/('qa'+page+'.json')))==72
for stem in ['cue-astra-durable','cue-sol-durable']:
 for mode in ['native','keyboard','sent','afterSend','ime','access','phone','fast','offline','project','branch','empty','selection','typing','reloadnote','reloadmsg']:
  d=read(work/'outputs'/(stem+'.'+mode))
  assert not d.get('errors') and not d.get('issue')
  if not all(not x if k in ['injected','overflow'] else x for k,x in d.items() if type(x)==bool):print('miss',stem,mode)
  if mode.startswith('reload'):assert d['tests']==[True]*3
if Path('README.md').exists():
 with zipfile.ZipFile('Cuehouse-101.zip','w',zipfile.ZIP_DEFLATED) as z:
  for n in ['README.md','Review.html','Revision.html','qaReview.json','qaRevision.json','protocol.md','brief.txt','proposed.txt','freeze.json','checks.csv','timing.csv','restart.py','unit.log','coverage.log','install.log','UX-Instinct-v2.17.10-candidate.zip','overlap.py','supplement.py','timing.py','review.py','ballot_test.py','pack.py','guard.py','reopen.py','qa.py','run.py','selectors.json']:z.write(n)
  for f in (work/'outputs').glob('cue-*'):
   if f.suffix not in ['.attempt','.json']:z.write(f,'evidence/'+f.name)
 with zipfile.ZipFile('Cuehouse-101.zip') as z:assert not z.testzip()

