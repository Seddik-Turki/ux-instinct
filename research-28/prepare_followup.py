"""Prepare follow-up prompts offline. Never initiate inference from this script."""
import json,shutil,hashlib,sys
from pathlib import Path
root=Path(__file__).resolve().parent
rev=root/'revision'
target=rev/'pilot'
target.mkdir(exist_ok=True)
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
original='616bed43c880785f29046bc2117bda11ddd51ed26cb2fda1fb5c68b2471ebc67'
patched='3f815c469a0cfed59703bc025a5d19d92f2126fca963e04f0efddb845ce12786'
assert sha(rev/'UX-Instinct-v2.8.1.zip')==patched
assert sha(root/'UX-Instinct-v2.8.zip')==original
for folder in (root,rev):
 manifest=json.loads((folder/'manifest.json').read_text())
 for name,digest in manifest['files'].items():
  assert sha(folder/'release'/name)==digest
def stage(name,data):
 if name.exists():assert name.read_bytes()==data,name
 else:name.write_bytes(data)
for key in ['chat-sol','doc-astra']:
 for arm in ['draft','control']:
  path=root/'pilot'/(key+'-'+arm+'.html')
  assert sha(path)==json.loads(path.with_suffix('.json').read_text())['output']
  for f in [path,path.with_suffix('.json')]:stage(target/f.name,f.read_bytes())
s=(root/'pilot.py').read_text(encoding='utf8')
s=s.replace(original,patched).replace('UX-Instinct-v2.8.zip','UX-Instinct-v2.8.1.zip')
stage(rev/'pilot.py',s.encode())
for name in ['gallery.py','test_models.py','harness.html','visual.py']:
 stage(rev/name,(root/name).read_bytes())
stage(rev/'gallery.template.html',(root/'gallery.template.html').read_text(encoding='utf8').replace('UX Instinct 2.8 ','UX Instinct 2.8.1 ').encode())
sys.path.insert(0,str(rev))
import pilot
assert pilot.root==rev
checks={}
for key,q in pilot.briefs.items():
 ids,body=pilot.route.select(q)
 assert 'Simulate failures only in tests' in body
 if key=='chat':assert 'Deliver once' in body
 if key=='doc':assert 'reviewedits' in ids and 'suggestions' not in ids
 checks[key]=dict(ids=ids,chars=len(body),sha256=hashlib.sha256(body.encode()).hexdigest())
stage(rev/'preflight.json',json.dumps(checks,indent=2).encode())
print('Offline checks passed',[(k,v['ids']) for k,v in checks.items()])
