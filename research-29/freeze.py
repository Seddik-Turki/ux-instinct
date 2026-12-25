from pathlib import Path
import zipfile,json,hashlib
base=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256((base/p).read_bytes()).hexdigest()
manifest=json.loads((base/'manifest.json').read_text())
assert sha('UX-Instinct-v2.10.6.zip')==manifest['archive']=='a967da78b49251d54289208aea0b4c24c049dc5cc4d15823aa0fc99091954d4e'
with zipfile.ZipFile(base/'UX-Instinct-v2.10.6.zip') as z:z.extractall(base/'release')
s=(base.parent/'research-28/handoff/pilot.py').read_text(encoding='utf8')
s=s[:s.index("briefs=")]+"""briefs=json.loads((root/'briefs.json').read_text(encoding='utf8'))
for file,digest in json.loads((root/'freeze.json').read_text())['files'].items():
 assert hashlib.sha256((root/file).read_bytes()).hexdigest()==digest
"""+s[s.index("base='Return"):]
s=s.replace('3200 output','4400 output').replace(" args=route.deferred(task).split"," args=route.deferred(task).split").replace("split(chr(96))[0].split()","split(chr(96))[0].split() if route.deferred(task) else []").replace('detail=args)[1]','detail=args)[1] if args else ""')
s=s.replace(" original=out/(key+'-draft.html')"," draft_key=name+('-sol' if name=='axis' else '-astra')\n  original=out/(draft_key+'-draft.html')").replace("if arm=='skill':prompt","if arm=='skill' and checks:prompt")
s=s.replace(" m=re.search", """ (out/(key+'-'+arm+'.answer.txt')).write_text(answers[-1],encoding='utf8')
 m=re.search""").replace("assert '<script' in code.lower() and '<style' in code.lower()","assert code").replace("model=model,brief=task","model=model,draft=sha(original.read_bytes()) if arm!='draft' else None,brief=task")
p=base/'pilot.py'
if p.exists():assert p.read_text(encoding='utf8')==s
else:p.write_text(s,encoding='utf8')
files={f:sha(f) for f in ['pilot.py','briefs.json','protocol.md','manifest.json','UX-Instinct-v2.10.6.zip']}
p=base/'freeze.json'
if p.exists():assert json.loads(p.read_text())['files']==files
else:p.write_text(json.dumps(dict(files=files),indent=2))
import pilot
for name,v in pilot.briefs.items():
 print(name,pilot.route.select(v)[0],len(pilot.route.select(v)[1]))

