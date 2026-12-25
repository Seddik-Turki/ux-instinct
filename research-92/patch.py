from study import *
import importlib.util
target=Path('experiment')
target.mkdir(exist_ok=True)
for f in ['route.py','library.json']:
 data=Path('candidate',f).read_bytes()
 if f=='route.py':
  s=data.decode()
  old="  if not detail and set(ids) in tested and ('media' not in ids or scene):"
  assert s.count(old)==1
  s=s.replace(old,"""  # Separate prose and messaging fields can share a native undo stack.
  mixed=(not detail and not scene and set(ids)<={'editor','edits','versions','outbox','chat'}
         and set(ids)&{'chat','outbox'} and 'versions' in ids
         and re.search(r'\\b(?:document|manuscript|notes|text|article) editor\\b',msg,re.I)
         and not re.search(r'\\b(?:read.only|without|disable|omit|exclude|no)\\s+(?:an? |the )?(?:editor|chat|editing|messages?|autosave|versions?)\\b',msg,re.I))
  if mixed or (not detail and set(ids) in tested and ('media' not in ids or scene)):""")
  old2="   return (stage+'Then, before finishing, apply this when relevant. '+cue"
  assert s.count(old2)==1
  s=s.replace(old2,"""   if mixed:
    cue=('Keep native typing and undo. Use distinct text controls per project and field. '
         'Retire the old composer on successful send. Never reuse a textarea across rooms. '
         'Test undo then redo after switching. No text may cross rooms or revive sent drafts. '
         'Autosave only changed notes and per-room drafts. Exclude IME preedit. '
         'Queue once by room and draft revision. Keep newer typing and intentional repeats. '
         'Check that Offline stays off until reconnect.')
"""+old2)
  data=s.encode()
 (target/f).write_bytes(data)
def load(f):
 spec=importlib.util.spec_from_file_location('r',Path(f,'route.py'))
 mod=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(mod)
 return mod
a,b=map(load,['candidate','experiment'])
n=diff=0
for key in ['68/cases','68/fresh','69/holdout','70/transfer','70/unseen','75/cases','75/unseen','75/fresh','79/fresh','79/holdout','81/fresh','81/holdout']:
 i,f=key.split('/')
 for q,*_ in read(root.parent/f'research-{i}/{f}.json'):
  n+=1
  assert a.hook(q)==b.hook(q)
  if a.guidance(q,True)!=b.guidance(q,True):diff+=1
print(n,diff)
for q in ['Build a chat app with message versions and offline send.','Create a 3D layout editor with chat and versions.','Build a document editor with chat, previous versions and threaded replies.','Build a document editor without chat, with saved versions.','Create a chat app with a read-only document editor and versions.']:
 assert a.guidance(q,True)==b.guidance(q,True),q
for q in [prompt('cue'),'Build a manuscript editor with autosave, saved versions, and an offline team chat with queued messages.','Build a document editor with cast chat and saved versions.']:
 assert 'distinct text controls' in b.guidance(q,True)
Path('experimental.txt').write_text(b.guidance(prompt('cue'),True),encoding='utf8')

