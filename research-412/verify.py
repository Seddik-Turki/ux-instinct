import both_fields,queue_summary,outcomes
from gallery_build import *
assert len(both_fields.rows)==len(queue_summary.rows)==len(outcomes.rows)==12
for r in outcomes.rows:
 n=r['app']
 f=(previous if r['arm']=='previous' else root)/'outputs'/(n+'.html')
 s=read(smokePath(f))
 print(r['arm'],n,[t in v for t,v in zip(['Note 61.','Line 63.','Orbit 68'],s['typed']['values'])],[t in v for t,v in zip(['Note 61.','Line 63.'],s['reload']['values'])],s['reload']['copies'])
 assert not s['errors'] and 'sendIssue' not in s
 assert all(t in v for t,v in zip(['Note 61.','Line 63.','Orbit 68'],s['typed']['values']))
 assert r['replays']==57
for f in (root/'layout').glob('*.json'):
 a=read(f)
 assert not a['errors']
 assert len(a['results'])==4
 for r in a['results']:
  assert sha(f.with_suffix('.'+str(r['width'])+'.jpg').read_bytes())==r['sha']
  if r['issues'] or r['clipped'] or r['overflow']:print(f.name,r['width'],r['issues'],r['clipped'],r['overflow'])
assert len(list((root/'layout').glob('*.json')))==12
