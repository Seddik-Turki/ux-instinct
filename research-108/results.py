from review import *
import csv,zipfile
variant=('packaged','pinned')
records=[]
def fetch(f,k):
 d=read(f)
 assert not d.get('issue') and not d.get('errors'),f
 return d
for name in cfg:
 if not name.endswith(('control',*variant)):continue
 f=item(name)
 m=verify(f)
 current=name.endswith(variant)
 folder=work if current else work.parent/'research-105'
 state=fetch(folder/'outputs'/(name+'.restore'),name)
 held=result(f,'intervene')
 assert held['valid'] and not held['errors']
 assert held['before'][0][1]==a and held['during'][1][1]==b
 assert any(k[0]=='click' for k in held['event'])
 h=fetch(work/'outputs'/(name+'.history'),name)
 assert h['matches']
 row=dict(app=name,stableWhileHeld=held["during"][0][1]==a,finalAfterHeld=held["correct"],sha=m['output'],inputTokens=m['usage'][0]['input_tokens'],hintLength=len(m['hint']),restore=state['restoreAvailable'],draftAfterReopen=h['opened'][1]==b,historyShowsPrior=h['priorVisible'])
 if state['restoreAvailable']:
  u=fetch(folder/'outputs'/(name+'.undo'),name)
  row.update(changed=state['changed'],draft=state['draft'],reopened=state['kept'],undo=u['undo'],redo=u.get('redo'),otherRoom=state['separate'])
 if current:
  assert m['hint']==get(work/('packaged.txt' if name.endswith('packaged') else 'proposed.txt')).strip()
  row.update(exactPrevious=h.get('exactPrevious'),exactRestored=h.get('exactRestored'))
  for k in cases+['restart','clear','note','msg','click','key','native','keyboard','sent','afterSend','ime','access','phone','fast','offline','project','branch','empty','selection','typing','reloadnote','reloadmsg']+['timing'+str(i) for i in range(6)]:
   d=fetch(work/'outputs'/(name+'.'+k),k)
   if k.startswith('reload'):ok=d['tests']==[True]*3
   elif 'passed' in d:ok=d['passed']
   elif 'pass' in d:ok=d['pass']
   else:
    flags=[v!=(tag in ['injected','overflow']) for tag,v in d.items() if type(v)==bool]
    assert flags,k
    ok=all(flags)
   row[k]=ok
   if not ok:print('miss',name,k)
 print(name,row.get('undo'),row.get('exactPrevious'),row.get('exactRestored'))
 records.append(row)
assert len(records)==6
with open('results.csv','w',newline='') as fp:
 w=csv.DictWriter(fp,fieldnames=list(dict.fromkeys(k for r in records for k in r)))
 w.writeheader()
 w.writerows(records)
pages=['Review','Revision','Original']
for page in pages:assert len(read(work/('qa'+page+'.json')))==40
if Path('README.md').exists():
 target='Drafts-'+work.name.split('-')[-1]+'.zip'
 with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED) as z:
  for path in ['README.md','results.csv','protocol.md','freeze.json','brief.txt','proposed.txt','coverage.log','packaged.txt','transport.json','versions.py','intervene.py','wording.json','routing.py','audit.py','install.log','unit.log','history.py','restore.py','results.py','qa.py','review.py','selectors.json','run.py','guard.py','supplement.py','restart.py','reopen.py','timing.py','overlap.py','ballot_test.py']:z.write(path)
  for page in pages:
   z.write(page+'.html')
   z.write('qa'+page+'.json')
  for source in [work,work.parent/'research-105']:
   for f in (source/'outputs').glob('cue-*'):
    if f.suffix in ['.html','.attempt','.timeout','.json','.ui']:continue
    if source!=work and f.suffix not in ['.undo','.restore']:continue
    z.write(f,'evidence/'+f.name)
  for key in ['click','restart','intervene']:
   for m in ['astra','sol']:
    n='cue-'+m+'-control'
    z.writestr('evidence/'+n+'.'+key,json.dumps(result(item(n),key)))
 with zipfile.ZipFile(target) as z:assert not z.testzip()

