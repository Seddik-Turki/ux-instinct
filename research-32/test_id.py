"""Paired diagnostic, hand patch only. No generated trial or ballot entry."""
from pathlib import Path
import sys,hashlib,json
here=Path(__file__).resolve().parent
base=here.parent/'research-31'
sys.path.insert(0,str(base))
from save_boundary import check,one,application,sync_playwright
from history import run
before=base/'pilot/folio-sol-skill.html'
original=before.read_bytes()
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(original)==json.loads(before.with_suffix('.json').read_text())['output']
start=b'function review(s,yes){'
assert original.count(start)==1
edit=b's=d().list.find(current=>current.id===s.id);if(!s)return;'
data=original.replace(start,start+edit)
after=here/'manual-diagnostic.html'
after.write_bytes(data)
after.with_suffix('.json').write_text(json.dumps(dict(output=sha(data),source=sha(original),type='manual diagnostic, excluded from benchmark',edit=edit.decode()),indent=2))
results={}
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for path in [after,before]:
  label='manual' if path==after else 'original'
  results[label]={}
  for w in [390,1280]:
   rows=results[label][w]={}
   for delay in [850,10]:
    with application(b,path,w) as (tab,errors):
     result=check(tab,delay)
     assert not errors
     rows[delay]=result
     print(label,w,delay,result['status'],result['visible']['text'],result['reopened']['closed'],flush=True)
   if path==after:
    for action in ['accept','reject']:
     with application(b,path,w) as (tab,errors):
      rows[action]=one(tab,action,'keyboard')
      assert not errors
    with application(b,path,w) as (tab,errors):
     rows['sequence']={}
     run(tab,rows['sequence'])
     assert not errors
 b.close()
(here/'diagnostic.json').write_text(json.dumps(results,indent=2))
for w,r in results['manual'].items():
 for delay in [10,850]:
  for key in ['visible','reopened']:assert all(r[delay][key].values())
 for a in ['accept','reject']:assert all(r[a].values())
 assert all(v!=k.startswith('second_undo_erased') for k,v in r['sequence'].items())
 assert not results['original'][w][850]['reopened']['closed']
print('Controlled comparison reproduced at both widths')
