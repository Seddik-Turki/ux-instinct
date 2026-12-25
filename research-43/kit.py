"""Local-only offline ballots. Include generated outputs only within their isolated review frames."""
from pathlib import Path
import json,hashlib,tempfile,zipfile,shutil,re,sys,subprocess
root=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def add(relative,src):
 assert src.is_file(),src
 files[relative]=src.read_bytes()
files={}
targets=[38,40,43,49]
for n in targets:
 path=root.parent/f'research-{n}'
 for name in ['Review.html','Results.html','outcomes.csv','protocol.md','findings.md','supplemental.csv']:
  add(f'research-{n}/'+name,path/name)
 for name in ('repeats.csv','tom-check.png','tom-after-fit.png','After-Reopen.html','Conflict.html','versions.csv','overall.csv','same-phrase.csv','footprint.csv'):
  if (path/name).is_file():add(f'research-{n}/'+name,path/name)
 metrics=json.loads((path/'metrics.json').read_text())
 assert len(metrics)=={38:12,40:8,43:12,49:4}[n],n
 for record in metrics.values():
  for stem in record['files'].values():
   for w in (390,1280):
    name='pilot/'+stem+str(w)+'.png'
    add(f'research-{n}/'+name,path/name)
add('research-39/Recovery.html',root.parent/'research-39/Recovery.html')
add('research-43/Ballots.html',root/'Ballots.html')
add('research-43/Start.html',root/'Start.html')
files['START.html']=b'<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>UX Instinct</title><meta http-equiv=refresh content="0;url=research-43/Start.html"><p><a href="research-43/Start.html">Open the review desk</a></p></html>'
files['README.txt']=b'Extract the full archive. Open START.html in Edge. Use synthetic examples only. Vote before opening the results or reading CSV files. Each ballot saves choices in this browser only. Export each ballot and retain its original name to load it in the local ballot analyzer. Archive contains simulations and study data. No installation or payment is required to review.\n'
for k,v in files.items():
 if k.endswith('.html'):
  assert not re.search(rb'C:[/\\]Users[/\\]',v),k
files['checksums.json']=json.dumps({k:sha(v) for k,v in files.items()},indent=2).encode()
with tempfile.TemporaryDirectory() as temp:
 folder=Path(temp)
 path=folder/'kit.zip'
 with zipfile.ZipFile(path,'w') as z:
  for k,v in sorted(files.items()):z.writestr(zipfile.ZipInfo(k),v,compress_type=zipfile.ZIP_DEFLATED)
 unpack=folder/'unpacked'
 with zipfile.ZipFile(path) as z:z.extractall(unpack)
 for k,v in files.items():
  assert (unpack/k).read_bytes()==v
 for k in files:
  if not k.endswith('.html'):continue
  for href in re.findall(r'(?:href|src)="([^"]+)"',(unpack/k).read_text(encoding='utf8')):
   if href.startswith(('#','data:','blob:')):continue
   dest=((unpack/k).parent/href).resolve()
   assert dest.is_relative_to(unpack) and dest.is_file(),(k,href)
 for script in ['desk','ballot_check']:
  shutil.copyfile(root/(script+'.py'),unpack/'research-43'/(script+'.py'))
  subprocess.run([sys.executable,'-X','utf8',script+'.py'],check=True,cwd=unpack/'research-43')
 dest=root/('UX-Instinct-Reviews-38-49.zip' if 49 in targets else 'UX-Instinct-Reviews-38-43.zip')
 dest.write_bytes(path.read_bytes())
 print(dest.name,len(files),dest.stat().st_size,sha(dest.read_bytes()))

