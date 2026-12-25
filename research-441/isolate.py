from grade441 import *
import inspect
# Repeat only the anomalous case. Alter one action at a time.
n='show2-sol-prior'
folder=base/'diagnoses';folder.mkdir(exist_ok=True)
original=inspect.getsource(test)
assert original.count("if m!='wait':")==2
with browser() as b:
 for variant in ['openOnly','otherEditOnly','repeat']:
  s=original.replace("log=base/",f"log=folder/'{variant}'/")
  (folder/variant).mkdir(exist_ok=True)
  if variant=='openOnly':s=s.replace("gesture(q,grips[n]['right'])","q.wait_for_timeout(250)")
  if variant=='otherEditOnly':s=s.replace("if m!='wait':","if False:")
  scope=dict(globals());exec(s,scope)
  scope['test'](b,n,'competing')
  log=folder/variant/(n+'.competing.json')
  r=read(log)
  assert r['hidden'] and not r['errors'] and r['source']==matches(out/(n+'.html'))['output']
  assert r['start']['angles']==r['undo']['angles']==r['inherited']['angles']
  assert r['return']['angles']==r['release']['angles']==r['away']['angles']
  assert (r['drag']['angles']!=r['start']['angles'])==(variant!='otherEditOnly')
  assert (r['away']['angles'][1]!=r['start']['angles'][1])==(variant!='openOnly')
  assert r['redo']['angles']==r['reopen']['angles']
  assert r['redo']['angles'][1]==r['away']['angles'][1]
  print(variant,'Redone',r['redo']['angles'][0]==r['move']['angles'][0])

