from pathlib import Path
import json,zipfile,hashlib
root=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def put(n,data):
 p=root/n
 if p.exists():assert p.read_bytes()==data,n
 else:p.write_bytes(data)
archive='UX-Instinct-v2.14.0-preview.zip'
digest='8b82bfd4b058a4d66a2ad711b7fa34019d07cfe0c7a7a3b890664105394d7cff'
for n in [archive,'manifest.json']:put(n,(root.parent/'research-57'/n).read_bytes())
assert sha((root/archive).read_bytes())==digest
with zipfile.ZipFile(root/archive) as z:z.extractall(root/'release')
s=(root.parent/'research-51/pilot.py').read_text(encoding='utf8')
s=s[:s.index(" return 'Visual direction: '")]+""" return 'Visual direction: '+dict(press='a fine press notebook, warm cream paper, dark plum headings, an elegant reading measure and spare marginalia.',sound='an independent FM studio, mist gray surfaces, bold black grotesk type and a crisp red on-air accent.',stage='a theatre design atelier, warm spotlight on a dark model stage, precise drafting controls and restrained ivory type.')[name]+' Use the full window. No marketing copy.\\n'
"""+s[s.index('def draftmodel'):]
s=s.replace("name!='folio'","name!='press'").replace('2.13.8-review','2.14.0-preview').replace('f862ab98b4bdd33fd9a35c92fb7e080cc64b162575112d6a5211d1f3f40d8787',digest)
guard=(root.parent/'research-57/external.py').read_text(encoding='utf8')
guard=guard[guard.index('thread=os.'):guard.index('tasks=[')]
s=s.replace(' t=time.monotonic()', ' import os\n'+'\n'.join(' '+x for x in guard.splitlines())+'\n t=time.monotonic()')
put('pilot.py',s.encode())
names=['press','sound','stage']
models=['gpt-6.2-astra','gpt-6.1-sol']
plan=[n+' '+models[int(n!='press')]+' draft' for n in names]
for i in range(4):
 for j,n in enumerate(names):
  for arm in (['control','skill'] if (i//2+j+i)%2==0 else ['skill','control']):
   plan.append(f'{n} {models[(i+j)%2]} {arm} {i//2+1}')
put('plan.json',json.dumps(plan,indent=2).encode())
files={k:sha((root/k).read_bytes()) for k in ('pilot.py','briefs.json','protocol.md','plan.json',archive,'manifest.json')}
put('freeze.json',json.dumps(dict(files=files),indent=2).encode())
import pilot
for k,q in pilot.briefs.items():print(k,pilot.route.select(q)[0],len(pilot.route.select(q)[1]))
