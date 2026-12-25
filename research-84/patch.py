from study import *
import importlib.util
stage=root/'candidate'
stage.mkdir(exist_ok=True)
with zipfile.ZipFile(archive) as z:
 for name in ('library.json','route.py'):
  b=z.read('package/'+name)
  if name=='route.py':
   src=b'(?:(?:the|its|a|our) )?(?:only )?backend'
   assert b.count(src)==1
   b=b.replace(src,b'(?:(?:the|its|a|our) )?(?:(?:only|simulated|mock|local|in-browser) ){0,2}backend')
  (stage/name).write_bytes(b)
def module(p):
 s=importlib.util.spec_from_file_location('router',p/'route.py')
 m=importlib.util.module_from_spec(s)
 s.loader.exec_module(m)
 return m
old=module(root.parent/'research-81/release/package')
new=module(stage)
assert not old.deferred(prompt('radio'))
assert new.deferred(prompt('radio'))==old.deferred(prompt('radio').replace('simulated backend','backend'))
assert {'chat','outbox'}<=set(new.select(prompt('radio'))[0])
for store in ('localStorage','IndexedDB','browser storage'):
 for adjective in ['simulated','mock','local','in-browser','only','only simulated']:
  assert 'chat' in new.select(f'Build a team chat using {store} as the {adjective} backend.')[0]
for q in ['Implement a backend-only chat worker.', 'Write tests for a chat backend using localStorage as the simulated backend.', 'Implement a database migration for a chat backend.', 'Build a backend for chat with a mock API endpoint.']:
 assert not new.deferred(q),q
total=0
for key in ['68/cases','68/fresh','69/holdout','70/transfer','70/unseen','75/cases','75/unseen','75/fresh','79/fresh','79/holdout','81/fresh','81/holdout']:
 n,f=key.split('/')
 for q,*_ in read(root.parent/f'research-{n}/{f}.json'):
  assert new.select(q)==old.select(q),q
  total+=1
print(total,'historical prompts unchanged',new.deferred(prompt('radio')))

