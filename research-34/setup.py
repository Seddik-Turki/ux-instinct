from pathlib import Path
import hashlib,json
root=Path(__file__).resolve().parent
prev=root.parent/'research-33'
out=root/'pilot'
out.mkdir(exist_ok=True)
def put(p,s):
 if p.exists():assert p.read_bytes()==s
 else:p.write_bytes(s)
def clone(f):put(root/f,(prev/f).read_bytes())
for f in ['briefs.json','gallery.py','lab.py','harness.html','real.py','extra.py','errata.py','roster.py','viewer.py']:
 clone(f)
for app,model in [('errata','sol'),('roster','astra'),('escapement','astra')]:
 for ext in ['json','html']:clone('pilot/'+app+'-'+model+'-draft.'+ext)
s=(prev/'pilot.py').read_text(encoding='utf8').replace('v2.11.2.zip','v2.12.zip').replace('3af862c8836388da7b8fdaf2f6eb7d193aadc5238003cfad24f0b45a1a36a93d','e3ac2e2ce98b0e83f33a021eee6f921a850b52fd4d95839788a14933a0c23413')
put(root/'pilot.py',s.encode())
files={f:hashlib.sha256((root/f).read_bytes()).hexdigest() for f in ['briefs.json','pilot.py','UX-Instinct-v2.12.zip','manifest.json']}
put(root/'freeze.json',json.dumps(dict(files=files),indent=2).encode())
import pilot
for k in pilot.briefs:
 print(k,pilot.route.select(pilot.briefs[k])[0],len(pilot.route.select(pilot.briefs[k])[1]))
