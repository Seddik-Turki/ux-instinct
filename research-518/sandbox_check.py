"""Exercise browser capture and voting with archived apps, never creating production records."""
from pathlib import Path
from unittest.mock import patch
import tempfile,sys,os,json,shutil
import jobs as j,build as g
sys.path.insert(0,str(j.folder('hub').parent/'review-hub'))
import server,subprocess
from functools import lru_cache
default_render=j.render
@lru_cache(None)
def historic_render(f):
 if f.parent.parent!=j.folder(488):return default_render(f)
 return subprocess.check_output([sys.executable,'-X','utf8','-c','from render449 import app,Path;import sys;sys.stdout.buffer.write(app(Path(sys.argv[1])).encode())',str(f)],cwd=j.folder(488)).decode()
j.render=g.render=historic_render
root=j.here
with tempfile.TemporaryDirectory(prefix='gallery-check-') as tmp:
 base=Path(tmp)
 def folder(n):return base/f'research-{n}'
 for n in [518,519]:folder(n).mkdir()
 rows=[]
 for n,past in [(509,504),(515,488),(516,497)]:
  for run,model,arm in j.read(j.folder(n)/'freeze.json')['plan']:
   f=j.folder(past)/'outputs'/f"{run}-{model.split('-')[-1]}-{arm}.html"
   assert j.sha(f.read_bytes())==j.read(f.with_suffix('.json'))['output']
   rows.append((n,run,model,arm,f,dict(valid=True)))
 # Exercise all 36 source conversions, using one app per scenario for the slower capture check.
 for *_,f,r in rows:
  assert 'snapshot-63' in j.render(f)
 print('36 archived preview conversions passed',flush=True)
 old=os.getcwd()
 try:
  os.chdir(base)
  with patch.object(j,'jobs',lambda:iter(rows[::12])):
   exec((root/'capture.py').read_text(),{'__name__':'fixtures'})
 finally:os.chdir(old)
 for n,run,model,arm,file,r in rows:
  ref=next(x[4] for x in rows if x[0]==n)
  for w,h in j.sizes:
   src=base/'frames'/f'{n}-{ref.stem}-{w}.jpg'
   t=j.read(src.with_suffix('.json'))
   assert t['stats'][:2]==[w,h] and not t['errors'] and t['stats'][3]>0,t
   if ref==file:continue
   dst=base/'frames'/f'{n}-{file.stem}-{w}.jpg'
   shutil.copyfile(src,dst)
   t['app']=j.sha(j.render(file).encode())
   dst.with_suffix('.json').write_text(json.dumps(t))
 with patch.object(g,'here',base),patch.object(g,'folder',folder),patch.object(g,'jobs',lambda:iter(rows)),patch.object(server,'ROOT',base):
  for n,arm in [(518,'control'),(519,'prior')]:
   g.build(n,arm)
   assert len(server.discover(n)[f'{n}/Review'][1])==12
   exec((j.folder(n)/'ballot.py').read_text(),{'__name__':'disposable'})
 print('Both temporary ballot workflows passed. No new generation results.',flush=True)
