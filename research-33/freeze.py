from pathlib import Path
import zipfile,json,hashlib
root=Path(__file__).resolve().parent
prev=root.parent/'research-32'
def put(f,data):
 p=root/f
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
def clone(f):put(f,(prev/f).read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
archive='UX-Instinct-v2.11.2.zip'
for f in [archive,'manifest.json','gallery.py','lab.py','extra.py','real.py','harness.html']:clone(f)
assert sha((root/archive).read_bytes())=='3af862c8836388da7b8fdaf2f6eb7d193aadc5238003cfad24f0b45a1a36a93d'
with zipfile.ZipFile(root/archive) as z:z.extractall(root/'release')
s=(prev/'pilot.py').read_text(encoding='utf8').replace("name=='axis'","name in ('soundcheck','errata')")
put('pilot.py',s.encode())
files={k:sha((root/k).read_bytes()) for k in ('pilot.py','protocol.md','briefs.json',archive,'manifest.json')}
put('freeze.json',json.dumps(dict(files=files),indent=2).encode())
import pilot
for k,q in pilot.briefs.items():
 ids,checks=pilot.route.select(q)
 print(k,ids,len(checks))
