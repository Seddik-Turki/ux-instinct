from pathlib import Path
import sys,tempfile,subprocess as sp,zipfile,json
r=Path('compact')
def pack(name,paths,base):
 paths=sorted(set(paths))
 f=r/name
 with zipfile.ZipFile(f,'w',compression=zipfile.ZIP_DEFLATED) as z:
  for p in paths:z.write(p,'ux-instinct/'+p.relative_to(base).as_posix())
 with zipfile.ZipFile(f) as z:
  assert z.testzip() is None and len(z.namelist())==len(paths)
  assert all(z.read('ux-instinct/'+p.relative_to(base).as_posix())==p.read_bytes() for p in paths)
 print(f,len(paths),f.stat().st_size)
 return f
choice=json.loads((r/'choice.json').read_text())['choice']
f=pack('UX-Instinct-Compact.zip',[r/p for p in ['install.py','INSTALL.md','lean.md','micro.md','choice.json']],r)
with tempfile.TemporaryDirectory() as tmp:
 with zipfile.ZipFile(f) as z:z.extractall(tmp)
 d=Path(tmp)/'test project';d.mkdir()
 for cmd in [[],['--mode','remove']]:
  sp.run([sys.executable,'install.py',str(d),*cmd],cwd=Path(tmp)/'ux-instinct',check=True)
  assert (d/'AGENTS.md').read_bytes()==(b'' if cmd else (r/(choice+'.md')).read_bytes())
paths=[p for p in r.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.zip']
paths+=[Path(p) for p in ['bundle.py','audit.py','METHOD.md','results/freeze.json','activation/package.py','activation/grade.py','activation/trial.py']]
for folder in ['activation/package','bench','skills']:
 paths+=[p for p in Path(folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.txt']
pack('UX-Instinct-Compact-Study.zip',paths+[f],Path('.'))
