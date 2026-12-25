from test import *
from collections import Counter
stats=Counter()
for n,run,model,arm,f,r in jobs():
 key=f'{n}-{f.stem}'
 for category,modes in [('phone',['default','space','size']),('narrow',['original','spaced'])]:
  base=Path(category)/key
  d=read(base.with_suffix('.json'))
  assert d['source']==r['output'] and not d['errors'] and not d.get('issue')
  for m in modes:
   assert d[m]['image']==sha(Path(str(base)+'-'+m+'.jpg').read_bytes())
   stats['captures']+=1
   stats[m+' overflow']+=d[m]['overflow']>0
   stats[m+' over2']+=d[m]['overflow']>2
 if n==515:
  for i in range(2):
   v=d['angle'+str(i)]
   assert v['hit'] and v['before']==v['restore'] and v['now']==[x+int(k==i) for k,x in enumerate(v['before'])]
   stats['angle steps']+=1
 else:
  assert d['draft']
  stats['drafts']+=1
  stats['sent']+=d['sent']==[True,1]
  stats['fully reachable']+=d['hit']
assert stats['captures']==180
print(dict(stats))
Path('summary.json').write_text(json.dumps(stats,indent=2))
