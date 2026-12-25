from host import *
p=root/'candidate'
p.mkdir(exist_ok=True)
with zipfile.ZipFile(archive) as z:
 for n in ('route.py','library.json'):
  b=z.read('package/'+n)
  if n=='route.py':
   old=b"   cue=fallback(ids)\n"
   assert b.count(old)==1
   b=b.replace(old,old+b"""   if 'outbox' in ids:
    cue+=' If a room draft changes in another tab during composition, cancel adopts the newer draft without writing. On confirmation keep both drafts across reload with a quiet switch beside the composer only on conflict. Never send either automatically.'
""")
  (p/n).write_bytes(b)
sys.path.insert(0,str(p))
import route
q=(root/'brief.txt').read_text(encoding='utf8').strip()
h=route.guidance(q,True)
assert 'only on conflict' in h
(root/'proposed.txt').write_text(h,encoding='utf8')
print(len(h))
