from pathlib import Path
import types,hashlib,tempfile,json,sys
hub=Path('../review-hub').resolve()
def module(filename):
 s=types.ModuleType('server')
 s.__file__=str(hub/'server.py')
 exec(compile(Path(filename).read_bytes(),str(filename),'exec'),s.__dict__)
 return s
old=module('server.v2')
new=module('server.next')
for n in (518,519,522):
 key=str(n)+'/Review'
 a=old.discover(n)[key]
 b=new.discover(n)[key]
 assert new.review(b)==old.review(a)
 rows=[dict(side='A',design='B',behavior=None,designSeen=False,behaviorSeen=False,seen=False) for _ in a[1]]
 assert new.choices(rows,b[1])==old.choices(rows,a[1])
 with tempfile.TemporaryDirectory() as td:
  new.DB=Path(td)/'qa.db'
  payload=dict(ballot='1'*32,revision=0,digest=a[-1],rows=rows)
  assert new.submit(key,payload,b[1],b[-1])[0]==200
  assert new.submit(key,payload,b[1],b[-1])[1]['revision']==1
  rows[0]['behavior']='Tie'
  assert new.submit(key,payload,b[1],b[-1])[0]==409
 print(n,len(rows),'identical responses, idempotency and stale protection passed')
record=[dict(taskCheck=1,id='test',model='qa')]
def choice():return dict(side='A',design='Tie',behavior='A',designSeen=False,behaviorSeen=False,seen=False,task=dict(first=['done','stuck'],prompted=[None,None],hint=False))
def reject(row):
 try:new.choices([row],record)
 except ValueError:return
 raise AssertionError(row)
for change in [dict(first=['done','invalid']),dict(first=[None,None],hint=True),dict(prompted=['done','done']),dict(first=['stuck']),dict(hint=1),dict(other='x')]:
 row=choice();row['task'].update(change);reject(row)
for change in [dict(design=None),dict(seen=True),dict(task=None),dict(designSeen=True)]:
 row=choice();row.update(change);reject(row)
print('10 malformed or premature rows rejected')
