from study import *
import importlib.util
assert sha(guide)==read(root/'freeze.json')['guide']
base=root/'baseline'
stage=root/'candidate'
def load(p):
 spec=importlib.util.spec_from_file_location('router',p/'route.py')
 module=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(module)
 return module
with zipfile.ZipFile(archive) as z:
 for path in [base,stage]:
  path.mkdir(exist_ok=True)
  for n in ('library.json','route.py'):
   content=z.read('package/'+n)
   if n=='route.py' and path==stage:
    old=b"   return (stage+'Then, before finishing, apply this when relevant. '+fallback(ids)"
    assert content.count(old)==1
    content=content.replace(old,b"""   cue=fallback(ids)
   if 'manipulation' in ids:
    cue=('Only the grabbing pointer moves or commits an object. Release makes one undo step. '
         'Escape, cancel, capture loss or blur restore pose and keep redo. '
         'Use Ctrl/Cmd+Z and Shift+Ctrl/Cmd+Z outside text inputs. Keep camera separate. Reuse existing UI. Keep text clear of the model at phone and desktop widths.')
   return (stage+'Then, before finishing, apply this when relevant. '+cue""")
   (path/n).write_bytes(content)
a,b=map(load,[base,stage])
n=changed=0
for key in ['68/cases','68/fresh','69/holdout','70/transfer','70/unseen','75/cases','75/unseen','75/fresh','79/fresh','79/holdout','81/fresh','81/holdout']:
 i,f=key.split('/')
 for q,*_ in read(root.parent/f'research-{i}/{f}.json'):
  n+=1
  assert a.hook(q)==b.hook(q) and a.select(q)==b.select(q)
  if a.hook(q,True)!=b.hook(q,True):
   assert set(a.select(q)[0])=={'manipulation','media'}
   changed+=1
assert (n,changed)==(203,31)
q=prompt('rack1')
print(n,changed,len(a.guidance(q,True)),len(b.guidance(q,True)))
(root/'proposed.txt').write_text(b.guidance(q,True),encoding='utf8')


