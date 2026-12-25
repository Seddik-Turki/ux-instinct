from pathlib import Path
import json,zipfile,hashlib
root=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def put(n,data):
 p=root/n
 if p.exists():assert p.read_bytes()==data,n
 else:p.write_bytes(data)
archive='UX-Instinct-v2.13.8-review.zip'
digest='f862ab98b4bdd33fd9a35c92fb7e080cc64b162575112d6a5211d1f3f40d8787'
for n in [archive,'manifest.json']:put(n,(root.parent/'research-50'/n).read_bytes())
assert sha((root/archive).read_bytes())==digest
with zipfile.ZipFile(root/archive) as z:z.extractall(root/'release')
s=(root.parent/'research-49/pilot.py').read_text(encoding='utf8')
s=s[:s.index(' return dict(wing')]+""" return 'Visual direction: '+dict(folio='literary quarterly, ivory pages, pine green ink, quiet serif hierarchy and engraved botanical motifs.',relay='modern rail signage, charcoal and amber, sharp compact timetable typography and color-coded lines.',burr='industrial design monograph, cool pale blue studio backdrop, sculptural lighting, technical type and restrained chrome.')[name]+' Use the full window. No marketing copy.\\n'
"""+s[s.index('def draftmodel'):]
s=s.replace("name!='liner'","name!='folio'").replace('2.13.7','2.13.8').replace('25d34bdda6e36b8cb4dbe15fa39681bb754f85d4a7dc2655c80d0f273a9a1211',digest)
put('pilot.py',s.encode())
names=['folio','relay','burr']
models=['gpt-6.2-astra','gpt-6.1-sol']
plan=[n+' '+models[int(n!='folio')]+' draft' for n in names]
for i in range(4):
 for j,n in enumerate(names):
  for arm in (['control','skill'] if (i//2+j+i)%2==0 else ['skill','control']):
   plan.append(f'{n} {models[(i+j)%2]} {arm} {i//2+1}')
put('plan.json',json.dumps(plan,indent=2).encode())
files={k:sha((root/k).read_bytes()) for k in ('pilot.py','briefs.json','protocol.md','plan.json',archive,'manifest.json')}
put('freeze.json',json.dumps(dict(files=files),indent=2).encode())
import pilot
for k,q in pilot.briefs.items():print(k,pilot.route.select(q)[0],len(pilot.route.select(q)[1]))
