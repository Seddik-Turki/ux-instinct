import both_fields,queue_summary,outcomes
from pathlib import Path
import json
def check():
 allowed=list(json.loads(Path('failures.json').read_text()).values())
 for f,n in [('revision-checks',16),('rev-steps',16),('tabChecks',8),('rev-tabs',8),('allFull',8),('rev-full',8)]:
  a=json.loads(Path(f+'.json').read_text())
  assert len(a)==n
  if 'tab' in f.lower():
   assert sum(r[3] for r in a)==7 and sum(r[2] for r in a)==1
   for r in a:
    for err in r[-1]:assert any(token in err for token in allowed)
 events=Path('events.jsonl').read_text().splitlines()
 for line in events:assert any(k in json.loads(line)[-1] for k in allowed)
 for i in [1,2]:
  d=Path('diagnostic'+('2' if i==2 else ''))
  for k,count in [('original',0),('renamed',1)]:
   r=json.loads((d/(k+'.json')).read_text())
   assert r['reload']['copies']==count and bool(r['errors'])==(count==0)
  for m in ['undo','essay']:
   r=json.loads((d/('show'+str(i)+'-astra-nudge.'+m+'.json')).read_text())
   assert not r['errors'] and r['undo']['values']==r['latest']['values'] and r['redo']['values']==r['restored']['values']
 print('QA verified')
if __name__=='__main__':check()
