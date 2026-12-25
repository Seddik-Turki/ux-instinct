from pathlib import Path
import json,hashlib,re,subprocess,shutil
src=Path('../research-295')
for f in src.glob('*.py'):
 if f.name not in ['study.py','host.py','common.py','probe.py','choices.py','workflow.py','focus.py','repeat.py','inside.py','scout.py','frames.py','measure.py']:continue
 shutil.copyfile(f,f.name)
for s in ['brief.txt','freeze.json']:shutil.copyfile(src/s,s)
out=Path('outputs')
out.mkdir(exist_ok=True)
p=src/'outputs/show2-sol-nudge.html'
m=json.loads(p.with_suffix('.json').read_text())
sha=lambda b:hashlib.sha256(b).hexdigest()
assert m['output']==sha(p.read_bytes())
a=b'longDayFormat.format(printDay(book)))}'
assert p.read_bytes().count(a)==1
result=p.read_bytes().replace(a,a[:-2]+b'}')
for data,expect in [(p.read_bytes(),1),(result,0)]:
 raw=re.findall(rb'<script[^>]*>(.*?)</script>',data,re.S)
 assert len(raw)==1
 r=subprocess.run(['node','--check'],input=raw[0],capture_output=True)
 print(expect,r.returncode,r.stderr.splitlines()[0:1])
 assert r.returncode==expect
m.update(manual=True,source=m['output'],output=sha(result))
(out/p.name).write_bytes(result)
(out/p.with_suffix('.json').name).write_text(json.dumps(m,indent=2))
print(m['source'],m['output'])
