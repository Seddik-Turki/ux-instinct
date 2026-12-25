from study import *
import csv
assert json.loads(json.dumps(sign()))==read(root/'freeze.json')
assert len(list(csv.DictReader(open('checks.csv'))))==12
assert len(list(csv.DictReader(open('typing.csv'))))==12
assert len({read(f)['output'] for f in out.glob('*.json')})==4
assert all(read(f)['hint']==get(root/'proposed.txt').strip() for f in out.glob('*.json'))
with zipfile.ZipFile('Rackhouse-88.zip','w',zipfile.ZIP_DEFLATED) as z:
 for n in ['README.md','Review.html','Revision.html','Results.html','checks.csv','typing.csv','proposed.txt','protocol.md','freeze.json','brief.txt','UX-Instinct-v2.17.1-candidate.zip','unit.log','coverage.log','install.log']:z.write(n)
with zipfile.ZipFile('Rackhouse-88.zip') as z:assert z.testzip() is None
