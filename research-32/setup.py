from pathlib import Path
import shutil,json,hashlib
root=Path(__file__).resolve().parent
prev=root.parent/'research-31'
out=root/'pilot'
out.mkdir(exist_ok=True)
def put(p,s):
 if p.exists():assert p.read_bytes()==s
 else:p.write_bytes(s)
def clone(f):put(root/f,(prev/f).read_bytes())
for f in ['briefs.json','gallery.py','lab.py','harness.html','real.py','extra.py','decisions.py','save_boundary.py','folio.py','folio_overlap.py','history.py','validate.py']:
 put(root/f,((root.parent/"research-30" if f=="history.py" else prev)/f).read_bytes())
for app in ['folio']:
 for ext in ['json','html']:
  clone('pilot/'+app+('-astra-draft.' if app=='folio' else '-sol-draft.')+ext)

s=(root.parent/'research-30/pilot.py').read_text(encoding='utf8').replace('v2.11.zip','v2.11.2.zip').replace('9240b92afca086e6b8c9211a09258860fa47e81d459d468870fde0e647e57ef4','3af862c8836388da7b8fdaf2f6eb7d193aadc5238003cfad24f0b45a1a36a93d')
put(root/'pilot.py',s.encode())
files={f:hashlib.sha256((root/f).read_bytes()).hexdigest() for f in ['briefs.json','pilot.py','UX-Instinct-v2.11.2.zip','manifest.json']}
put(root/'freeze.json',json.dumps(dict(files=files),indent=2).encode())
import pilot
for k in ['folio']:
 print(k,pilot.route.select(pilot.briefs[k])[0],len(pilot.route.select(pilot.briefs[k])[1]))
