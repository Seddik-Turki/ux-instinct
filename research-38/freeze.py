from pathlib import Path
import json,hashlib,zipfile
root=Path(__file__).resolve().parent
old=root.parent/'research-37'
def put(n,data):
 p=root/n
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
archive='UX-Instinct-v2.12.2.zip'
for f in (archive,'manifest.json','lab.py','gallery.py','extra.py','real.py','harness.html'):
 put(f,(old/f).read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha((root/archive).read_bytes())=='201e7d9d07f24e64cc9bc01dcc934069bc861ecce3f98bda33ca4c8d8d1b0449'
with zipfile.ZipFile(root/archive) as z:z.extractall(root/'release')
s=(old/'pilot.py').read_text(encoding='utf8')
s=s.replace('def run(name,model,arm):',"""def direction(name):
 return style if name!='prism' else 'Visual direction: compact precision instrument, dark anodized graphite, warm ivory type, spare engraved detailing and a large uninterrupted stage. Use the full window.\\n'
def draftmodel(name):return 'sol' if name=='margin' else 'astra'
def run(name,model,arm,repeat='0'):
 assert repeat in (('0',) if arm=='draft' else ('1','2'))""")
s=s.replace(" key=name+'-'+model.split('-')[-1]"," key=name+'-'+model.split('-')[-1]+('' if arm=='draft' else '-r'+repeat)").replace("base+style+task","base+direction(name)+task").replace("name+('-sol' if name in ('soundcheck','errata') else '-astra')","name+'-'+draftmodel(name)").replace("meta=dict(model=model","meta=dict(repeat=int(repeat),model=model")
assert "draft_key=name+'-'+draftmodel(name)" in s
put('pilot.py',s.encode())
names=['beacon','margin','prism']
models=['gpt-6.1-sol','gpt-6.2-astra']
plan=[]
for i in range(4):
 for j,n in enumerate(names):
  model=models[(i+j)%2]
  if not i:plan.append(n+' '+models[1-j%2]+' draft')
  for arm in (['control','skill'] if (i//2+j+i)%2==0 else ['skill','control']):
   plan.append(f'{n} {model} {arm} {i//2+1}')
put('plan.json',json.dumps(plan,indent=2).encode())
files={k:sha((root/k).read_bytes()) for k in ('pilot.py','briefs.json','protocol.md','plan.json',archive,'manifest.json')}
put('freeze.json',json.dumps(dict(files=files),indent=2).encode())
import pilot
for k,q in pilot.briefs.items():print(k,pilot.route.select(q)[0],len(pilot.route.select(q)[1]))
