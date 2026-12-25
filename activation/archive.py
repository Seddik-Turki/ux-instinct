"""Package the project installer and optionally all reproducibility artifacts."""
from pathlib import Path
import sys,zipfile,tempfile,subprocess as sp
root=Path(__file__).resolve().parent
repo=root.parent
def pack(name,paths,base):
 paths=sorted(set(paths))
 f=root/name
 with zipfile.ZipFile(f,'w',compression=zipfile.ZIP_DEFLATED) as z:
  for p in paths:z.write(p,'ux-instinct/'+p.relative_to(base).as_posix())
 with zipfile.ZipFile(f) as z:
  assert z.testzip() is None
  assert len(z.namelist())==len(paths)
  for p in paths:
   assert z.read('ux-instinct/'+p.relative_to(base).as_posix())==p.read_bytes()
 print(name,len(paths),f.stat().st_size)
 return f
files=[root/n for n in ['install.py','test_install.py','package.py','INSTALL.md']]+[p for p in (root/'package').rglob('*') if p.is_file()]
installer=pack('UX-Instinct-Auto.zip',files,root)
with tempfile.TemporaryDirectory() as d:
 with zipfile.ZipFile(installer) as z:z.extractall(d)
 src=Path(d)/'ux-instinct'
 target=Path(d)/'test project'
 target.mkdir()
 def invoke(*args):sp.run([sys.executable,'install.py',str(target),*args],check=True,cwd=src)
 invoke()
 assert (target/'AGENTS.md').read_bytes()==(root/'package/project.md').read_bytes()
 invoke('--remove')
 assert not (target/'AGENTS.md').exists()
 sp.run([sys.executable,'test_install.py'],check=True,cwd=src)
if '--full' in sys.argv:
 paths=[p for p in root.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix not in ['.zip','.pending']]
 paths.extend([repo/n for n in ['bundle.py','audit.py','results/freeze.json','METHOD.md','RESULTS.md','REPLAY.md','transfer-plan.json']])
 for d in ['bench','skills']:
  paths.extend(p for p in (repo/d).rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.txt')
 assert len(list((root/'scores').rglob('*.json')))==106
 assert all((root/f).is_file() for f in ['Report.html','RESULTS.md','scores.csv','README.md'])
 pack('UX-Instinct-Auto-Research.zip',paths+[installer],repo)
