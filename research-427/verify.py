from gallery_build import *
import itertools
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
assert not (root/'events.jsonl').exists()
assert len(read(root/'tabChecks.json'))==len(read(root/'allFull.json'))==8
checks=read(root/'revision-checks.json')
assert sorted(tuple(a) for a in checks)==sorted(itertools.product([390,1280],range(4),'AB'))
rows=[]
for n in cfg:
 f=out/(n+'.html')
 meta=matches(f)
 assert meta['valid'] and not meta['traces'] and meta['rc']==0
 assert meta['hint']==(get(root/'revised.txt').strip() if meta['arm']=='nudge' else '')
 e=read(root/'full-edits'/('research-427-'+n+'.json'))
 assert e['ok'] and e['source']==meta['output']
 p=read(root/'preview-checks'/(n+'.json'))
 assert p['initial'] and p['sent'] and p['draft'] and not p['errors']
 for side in ('left','right'):
  z=read(dest/(n+'.projected'+side+'.json'))
  assert z['source']==meta['output'] and not z['errors'] and len(z['trace'])==160
 seq=pair(f)
 assert len(seq)==116
 rows.append(dict(build=n,positions=len(seq),images=sum(bool(x) for x,y in seq.values()),history=p.get('history')))
assert len(rows)==8
print(len(checks),sum(q['images'] for q in rows))
(root/'verified.json').write_text(json.dumps(rows,indent=2))
