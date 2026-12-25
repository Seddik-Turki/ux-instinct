from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from experiment import original,file
import difflib,tempfile,subprocess as sp,sys,shutil,hashlib,json
def files(root):return [p for p in root.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.log']
changes={file:Path('variants/final.tsx')}
changes.update({p.relative_to('fix').as_posix():p for p in files(Path('fix'))})
assert len(changes)==7
patch=''.join(''.join(difflib.unified_diff(original(k).splitlines(True),f.read_text(encoding='utf8').splitlines(True),fromfile='a/'+k,tofile='b/'+k)) for k,f in changes.items())
Path('tasks.patch').write_bytes(patch.encode())
with tempfile.TemporaryDirectory() as tmp:
 for k in changes:
  p=Path(tmp)/k;p.parent.mkdir(exist_ok=True,parents=True);p.write_bytes(original(k).encode())
 for flags in [['--check'],[]]:sp.run(['git','apply',*flags,str(Path('tasks.patch').resolve())],cwd=tmp,check=True)
 for k,f in changes.items():assert (Path(tmp)/k).read_text(encoding='utf8')==f.read_text(encoding='utf8')
print('Patch replay matched seven source files')
def pack(name,paths,folder,prefix):
 with ZipFile(name,'w',ZIP_DEFLATED) as z:
  for p in sorted(paths):
   content=p.read_bytes()
   assert not any(x in content.lower() for x in [b'c'+b':\\users\\',b'c'+b':\\\\users\\\\',b'authorization: '+b'bearer',b'openai_'+b'api_key']),p
   z.writestr((prefix+'/'+p.relative_to(folder).as_posix()).lstrip('/'),content)
 with ZipFile(name) as z:
  assert not z.testzip()
  for p in paths:assert z.read((prefix+'/'+p.relative_to(folder).as_posix()).lstrip('/'))==p.read_bytes()
 print(name,len(paths),Path(name).stat().st_size)
release=Path('release')
pack('UX-Instinct-Field.zip',files(release),release,'ux-instinct-field')
pack('ux-instinct.zip',files(release/'ux-instinct'),release,'')
shutil.copyfile('dashboard/package-lock.json','dashboard-lock.json')
paths=[p for p in Path('.').iterdir() if p.is_file() and p.suffix not in ['.zip','.log'] and p.name not in ['upgrade.py','.gitignore']]
for directory in ['artifacts','previous','release','alternative','first-router','variants','fix']:
 paths.extend(files(Path(directory)))
pack('Dashboard-Study.zip',paths,Path('.'),'field')
with tempfile.TemporaryDirectory() as tmp:
 with ZipFile('UX-Instinct-Field.zip') as z:z.extractall(tmp)
 sp.run([sys.executable,'test_router.py'],cwd=Path(tmp)/'ux-instinct-field',check=True)
