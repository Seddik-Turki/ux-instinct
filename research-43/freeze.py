from pathlib import Path
import json,hashlib,zipfile
root=Path(__file__).resolve().parent
old=root.parent/'research-38'
prev=root.parent/'research-42'
def put(n,data):
 p=root/n
 if p.exists():assert p.read_bytes()==data,n
 else:p.write_bytes(data)
archive='UX-Instinct-v2.13.2.zip'
for f in [archive,'manifest.json']:put(f,(prev/f).read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
digest='b9db0271308d9541f82e02dfefdcb2ad4dbc61c40e8156c885e9ff1b6f538014'
assert sha((root/archive).read_bytes())==digest
with zipfile.ZipFile(root/archive) as z:z.extractall(root/'release')
s=(old/'pilot.py').read_text(encoding='utf8').replace('2.12.2','2.13.2').replace('201e7d9d07f24e64cc9bc01dcc934069bc861ecce3f98bda33ca4c8d8d1b0449',digest).replace("name=='margin'","name!='liner'")
s=s[:s.index(' return style if')]+""" return dict(wing='Visual direction: production call sheet, midnight blue and pale yellow, a dense but spare working console with crisp typography.',liner='Visual direction: modernist record sleeve, paper cream, ink and vermilion, expressive typesetting and abstract cover art.',kinetic='Visual direction: studio catalogue on a light neutral sweep, precise editorial labels, wide uninterrupted stage and restrained tools.')[name]+' Use the full window. No marketing copy.\\n'
"""+s[s.index('def draftmodel'):]
put('pilot.py',s.encode())
names=['wing','liner','kinetic']
models=['gpt-6.2-astra','gpt-6.1-sol']
plan=[n+' '+models[1-j%2]+' draft' for j,n in enumerate(names)]
for i in range(4):
 for j,n in enumerate(names):
  model=models[(i+j)%2]
  for arm in (['control','skill'] if (i//2+j+i)%2==0 else ['skill','control']):
   plan.append(f'{n} {model} {arm} {i//2+1}')
put('plan.json',json.dumps(plan,indent=2).encode())
files={k:sha((root/k).read_bytes()) for k in ('pilot.py','briefs.json','protocol.md','plan.json',archive,'manifest.json')}
put('freeze.json',json.dumps(dict(files=files),indent=2).encode())
import pilot
for k,q in pilot.briefs.items():
 print(k,pilot.draftmodel(k),pilot.route.select(q)[0],len(pilot.route.select(q)[1]))
 assert pilot.direction(k).endswith(chr(10))

