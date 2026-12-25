"""Reuse only the two relevant shared drafts and their generic revisions."""
from pathlib import Path
import json,hashlib
root=Path(__file__).resolve().parent
prev=root.parent/'revision'
out=root/'pilot'
out.mkdir(exist_ok=True)
def stage(dest,payload):
 if dest.exists():assert dest.read_bytes()==payload,dest
 else:dest.write_bytes(payload)
for key in ['doc-astra','resume-sol']:
 for arm in ['draft','control']:
  f=prev/'pilot'/(key+'-'+arm+'.html')
  assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_text())['output']
  for x in (f,f.with_suffix('.json')):stage(out/x.name,x.read_bytes())
for f in ('gallery.py','harness.html','visual.py','form_probe.py','collision.py','edit_history.py','orphan.py','test_models.py'):
 stage(root/f,(prev/f).read_bytes())
s=(prev/'pilot.py').read_text(encoding='utf8').replace('3f815c469a0cfed59703bc025a5d19d92f2126fca963e04f0efddb845ce12786','b1bc06748fb7e9824a1caee9e08ec47c199190ee7a6259317efc8253e593aac6').replace('2.8.1.zip','2.8.2.zip')
stage(root/'pilot.py',s.encode())
stage(root/'gallery.template.html',(prev/'gallery.template.html').read_text(encoding='utf8').replace('2.8.1','2.8.2').encode())
import pilot
for key in ['doc','resume']:
 ids,body=pilot.route.select(pilot.briefs[key])
 print(key,ids,len(body))
 assert ('proposal status' if key=='doc' else 'reopen it') in body
