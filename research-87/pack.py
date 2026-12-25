from study import *
assert json.loads(json.dumps(sign()))==read(root/'freeze.json')
meta=[read(f) for f in out.glob('*.json')]
assert len(meta)==len(set(x['output'] for x in meta))==8
assert len(set(x['hint'] for x in meta if x['arm']=='inline'))==1
assert all(not x['hint'] for x in meta if x['arm']=='control')
assert all(not read(f)['overflow'] for f in out.glob('*.mobile'))
with zipfile.ZipFile('Rackhouse-87.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in ['README.md','Review.html','Results.html','checks.csv','freeze.json','brief.txt','protocol.md','points.json','proposed.txt']:z.write(f)
 for f in out.glob('*.result'):z.write(f)
 z.writestr('tested.txt',next(x['hint'] for x in meta if x['arm']=='inline'))
with zipfile.ZipFile('Rackhouse-87.zip') as z:assert z.testzip() is None
