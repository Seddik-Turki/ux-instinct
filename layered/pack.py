"""Package from repository root. Include public host references by pin only."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import subprocess as sp,tempfile,sys,json
base=Path('layered')
def files(p):
 return [f for f in p.rglob('*') if f.is_file() and '__pycache__' not in f.parts and f.suffix in {'.js','.json','.md','.py','.csv','.html','.yaml'} and f.name!='refine.py']
def archive(name,folder,paths,origin):
 zipfile=base/(name+'.zip')
 with ZipFile(zipfile,'w',ZIP_DEFLATED) as z:
  for p in sorted(set(paths)):
   z.write(p,folder+'/'+p.relative_to(origin).as_posix())
 with ZipFile(zipfile) as z:
  assert not z.testzip()
  for n in z.namelist():
   payload=z.read(n)
   assert payload==(origin/n.split('/',1)[1]).read_bytes()
   assert all(x not in payload.lower() for x in [b'c'+b':\\users\\',b'c'+b':\\\\users\\\\',b'authorization: '+b'bearer',b'openai_'+b'api_key'])
 print(zipfile,zipfile.stat().st_size)
 return zipfile
release=base/'release'
z=archive('UX-Instinct-Layered','ux-instinct',files(release),release)
with tempfile.TemporaryDirectory() as d:
 with ZipFile(z) as f:f.extractall(d)
 cwd=Path(d)/'ux-instinct'
 sp.run([sys.executable,'test_router.py'],cwd=cwd,check=True)
 p=sp.run([sys.executable,'package/route.py','preview'],cwd=cwd,input='Create a 3D website',text=True,capture_output=True,check=True)
 assert 'media' in json.loads(p.stdout)[0]
if '--release' in sys.argv:sys.exit()
assert len(list((base/'scores').rglob('*.json')))==132
paths=files(base)+files(Path('bench'))+files(Path('skills'))+[Path(x) for x in ['activation/trial.py','activation/grade.py','activation/package.py','audit.py','bundle.py','METHOD.md','results/freeze.json','compact/lean.md']]
archive('UX-Instinct-Layered-Study','ux-instinct-study',paths,Path('.'))


