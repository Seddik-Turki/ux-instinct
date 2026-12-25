"""Create an immutable review snapshot, test from a clean extraction."""
from pathlib import Path
import json,sys,re,tempfile,zipfile,subprocess,hashlib,shutil
root=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
files={}
def add(n):
 p=root.parent/n
 files[n]=p.read_bytes()
def current(n):add('research-51/'+n)
for n in 'Start.html Insights.html additional.csv reach.csv Review.html Messages.html Conflict.html Ballots.html Results.html protocol.md findings.md metrics.json outcomes.csv supplemental.csv README.md'.split():current(n)
for n in ['Compare.html','README.md','runs.json']:add('research-52/'+n)
metrics=json.loads(files['research-51/metrics.json'])
for r in metrics.values():
 for stem in r['files'].values():
  for w in (390,1280):current('pilot/'+stem+str(w)+'.png')
count=len(metrics)
assert count>0
files['START.html']=b'<!doctype html><html lang=en><meta charset=utf-8><title>UX Instinct</title><meta http-equiv=refresh content="0;url=research-51/Start.html"><a href="research-51/Start.html">Start the blind review</a></html>'
files['README.txt']=f'Extract the complete archive and open START.html in Edge. Snapshot with {count} measured pairs from a planned 12. Reloading this extracted snapshot will not fetch new pairs. Export each ballot and retain the original filenames. Use synthetic text. Inspect the data and experiment notes after voting. Reproduction scripts live in the separate working study folder.'.encode()
files['checksums.json']=json.dumps({k:sha(v) for k,v in files.items()},indent=2).encode()
with tempfile.TemporaryDirectory() as tmp:
 path=Path(tmp)/'kit.zip'
 with zipfile.ZipFile(path,'w') as z:
  for k,v in sorted(files.items()):z.writestr(zipfile.ZipInfo(k),v,compress_type=zipfile.ZIP_DEFLATED)
 dest=Path(tmp)/'clean'
 with zipfile.ZipFile(path) as z:z.extractall(dest)
 for k,v in files.items():
  p=dest/k
  assert p.read_bytes()==v
  if not k.endswith('.html'):continue
  assert not re.search(rb'C:[/\\]Users[/\\]',v),k
  for href in re.findall(r'(?:href|src)="([^"]+)"',v.decode()):
   if href.startswith(('data:','blob:','#')):continue
   target=(p.parent/href).resolve()
   assert target.is_relative_to(dest) and target.is_file(),(k,href)
 for script in ['desk.py','ballot_check.py','report_check.py']:
  wd=dest/'research-51'
  shutil.copyfile(root/script,wd/script)
  subprocess.run([sys.executable,'-X','utf8',script],cwd=wd,check=True)
 final=root/f'UX-Instinct-51-{count}-pairs.zip'
 if final.exists():assert final.read_bytes()==path.read_bytes()
 else:final.write_bytes(path.read_bytes())
 print(final.name,final.stat().st_size,sha(final.read_bytes()))
