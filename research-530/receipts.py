from run import *
from collections import Counter
read=lambda p:json.loads(p.read_text(encoding='utf8'))
plan=validated()
keys=set(j['id'] for j in plan)
for ext in ['attempt','html','json']:
 assert keys==set(p.stem for p in (root/'outputs').glob('*.'+ext))
stats=Counter()
for j in plan:
 f=root/'outputs'/j['id']
 r=read(f.with_suffix('.json'))
 assert r['valid'] and r['rc']==0 and r['job']==j
 assert not r['traces']
 assert r['output']==sha(f.with_suffix('.html').read_bytes())
 q,hint=message(j)
 assert r['hint']==hint and sha(q.encode())==j['digest']
 stats[(j['app'],j['model'],j['arm'])]+=1
 for w,h in [(390,844),(680,360),(1280,860)]:
  p=root/'frames'/f"{j['id']}-{w}.jpg"
  meta=read(p.with_suffix('.json'))
  assert not meta['errors'] and meta['stats'][:2]==[w,h] and meta['image']==sha(p.read_bytes())
assert len(stats)==8 and set(stats.values())=={2}
print('16 attempts, 16 valid outputs, 8 paired comparisons, 48 views with matching digests, no command traces')
print('Verified both models and both conditions twice per app.')
