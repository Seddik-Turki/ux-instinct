from common import *
from tasks import two,three
import followup
for mod,file in [(sys.modules['study'],'freeze.json'),(followup,'candidate-freeze.json')]:
 assert json.loads(json.dumps(mod.sign()))==read(root/file)
rows=[]
for k,m,a in plan+followup.plan:
 f=out/f'{k}-{m.split("-")[-1]}-{a}.html'
 if not f.with_suffix('.ime').exists():continue
 meta=matches(f)
 assert bool(meta['hint'])==(a=='patched')
 row=dict(model=m,arm={'inline':'miss','control':'plain','patched':'inline'}[a],hintChars=len(meta['hint']),commands=len(meta['traces']))
 for x in ['dom','keys','offline','shared','ime']:
  data=read(f.with_suffix('.'+x))
  assert not data.get('review') and not data['errors'],(f,x,data.get('review',data['errors']))
  row.update({k:v for k,v in data.items() if type(v)==bool})
  if x=='offline':
   row['keptLive']=data['live']['draft']==two and data['boothLive']['draft']==three
   row['bothDrafts']=row['newer'] and row['isolated']
  if x=='ime':row['liveConfirmed']=data['live']['draft']=='港'
 row.update(inputTokens=sum(u['input_tokens'] for u in meta['usage']),cached=sum(u['cached_input_tokens'] for u in meta['usage']),outputTokens=sum(u['output_tokens'] for u in meta['usage']),promptSHA=meta['prompt'],outputSHA=meta['output'])
 rows.append(row)
 print(m,a,[k for k,v in row.items() if type(v)==bool and v==(k in ['stored','secondSend','overflow','stale'])])
if len(rows)==6:
 assert len(set(r['promptSHA'] for r in rows))==1
 contexts={read(f)['hint'] for f in out.glob('*patched.json')}
 assert len(contexts)==1
 (root/'context.txt').write_text(contexts.pop(),encoding='utf8')
 with open('checks.csv','w',newline='') as c:
  writer=csv.DictWriter(c,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));writer.writeheader();writer.writerows(rows)
 if (root/'README.md').exists():
  assert get(root/'qa.log').count('passed')==6
  with zipfile.ZipFile('Signal-Room-84.zip','w',zipfile.ZIP_DEFLATED) as z:
   for name in ['Review.html','Replay.html','Miss.html','README.md','protocol.md','followup.md','brief.txt','context.txt','checks.csv','freeze.json','candidate-freeze.json','qa.log','selectors.json','inline.py','candidate/route.py','candidate/library.json']:z.write(name)
  with zipfile.ZipFile('Signal-Room-84.zip') as z:
   assert z.testzip() is None and all((root/name).read_bytes()==z.read(name) for name in z.namelist())
   print(sha(Path('Signal-Room-84.zip').read_bytes()))

