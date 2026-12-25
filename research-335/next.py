from common import *
import subprocess
def invoke(*args):
 return subprocess.run([sys.executable,'-X','utf8',*args],check=True)
handled=set()
limit=time.monotonic()+1750
while time.monotonic()<limit:
 work=[]
 for folder in [root,root.parent/'research-337']:
  for f in (folder/'outputs').glob('show*.json'):
   if folder!=root and 'control' in f.stem:continue
   if not read(f)['valid']:print('Invalid',f.stem,read(f).get('errors'));quit()
   if f in handled:continue
   if folder!=root and not f.with_suffix('.768').exists():
    subprocess.run([sys.executable,'-X','utf8','scout.py'],cwd=folder,check=True)
   if not f.with_suffix('.768').exists():continue
   if not f.with_suffix('.resize').exists():
    work.append((folder,f))
   else:handled.add(f)
 for folder,f in work:
  subprocess.run([sys.executable,'-X','utf8','movement.py',f.stem],cwd=folder,check=True)
  handled.add(f)
 if len(handled)==12:break
 time.sleep(6)
