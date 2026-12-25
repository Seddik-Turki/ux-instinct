from common import *
import subprocess
deadline=time.monotonic()+2000
done=set()
while time.monotonic()<deadline:
 for folder in [root,root.parent/'research-343']:
  for f in (folder/'outputs').glob('show*.json'):
   if folder!=root and f.stem.endswith('control'):continue
   if f in done:continue
   if not read(f)['valid']:print(f.stem,read(f).get('errors'));quit()
   if not f.with_suffix('.768').exists():
    if folder==root:continue
    subprocess.run([sys.executable,'-X','utf8','scout.py'],check=True,cwd=folder)
   print(folder.name,f.stem,flush=True)
   subprocess.run([sys.executable,'-X','utf8','rotate.py','scout',f.stem],check=True,cwd=folder)
   done.add(f)
 if len(done)==12:break
 time.sleep(6)
