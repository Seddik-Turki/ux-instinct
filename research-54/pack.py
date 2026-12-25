from pathlib import Path
import json,subprocess,sys,tempfile,zipfile,hashlib
root=Path(__file__).resolve().parent
def read(k):return json.loads((root/k).read_text(encoding='utf8'))
def run(where,*names):
 for name in names:
  print(name,flush=True)
  subprocess.run([sys.executable,'-X','utf8',name+'.py'],cwd=where,check=True)
sha=lambda b:hashlib.sha256(b).hexdigest()
run(root,'review','compare')
assert len(read('metrics.json'))==4
assert len(read('audit.json'))==9 and all(x['verified'] for x in read('audit.json'))
outputs='Review.html Conflict.html Results.html metrics.json versions.csv outcomes.csv audit.json supplemental.csv'.split()
items=set(outputs+'review.template.html report.template.html Ballots.html README.md protocol.md findings.md harness.html freeze.json'.split())
items.update(read('freeze.json')['files'])
items.update(p.name for p in root.glob('*.py') if p.name not in ('freeze','observe'))
items.update('prior/'+p.name for p in (root/'prior').glob('*') if p.is_file())
items.update('release/'+n for n in read('manifest.json')['files'])
items.update(p.name for p in root.glob('before-*.json'))
for o in read('audit.json'):
 k=Path(o['file']).stem
 items.update('pilot/'+k+suffix for suffix in ['.html','.json','390.png','1280.png'])
 items.update(k+'-'+suffix+'.json' for suffix in (['layout','actions'] if k=='folio-sol-r2-skill' else ['layout','actions','lag']))
files={n:(root/n).read_bytes() for n in sorted(items)}
for k,v in files.items():assert b'C'+b':\\Users\\' not in v and b'C'+b':/Users/' not in v,k
files['checksums.json']=json.dumps({k:sha(v) for k,v in files.items()},indent=2).encode()
with tempfile.TemporaryDirectory() as tmp:
 dest=Path(tmp)/'study.zip'
 with zipfile.ZipFile(dest,'w') as z:
  for k,v in files.items():z.writestr(zipfile.ZipInfo(k),v,compress_type=zipfile.ZIP_DEFLATED)
 clean=Path(tmp)/'replay'
 with zipfile.ZipFile(dest) as z:z.extractall(clean)
 assert all((clean/k).read_bytes()==v for k,v in files.items())
 run(clean,'syntax','review','compare')
 for k in outputs:assert files[k]==(clean/k).read_bytes(),k
 run(clean,'ballot_check','report_check','verify','reopen','saved_check')
 target=root/'UX-Instinct-Round-54.zip'
 if target.exists():assert target.read_bytes()==dest.read_bytes()
 else:target.write_bytes(dest.read_bytes())
 print(target.name,len(files),target.stat().st_size,sha(target.read_bytes()),flush=True)
