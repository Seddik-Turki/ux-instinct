from common import *
import subprocess
deadline=time.monotonic()+990
seen=set()
while time.monotonic()<deadline:
 for f in out.glob('*nudge.json'):
  if f in seen:continue
  seen.add(f)
  d=read(f)
  if not d.get('valid'):print(f.name,d.get('errors'),flush=True);continue
  s=get(f.with_suffix('.html'))
  flags=re.findall(r'<iframe[^>]*>|contentDocument|srcdoc|\.getContext\(["\x27]webgl2?',s)
  print(f.stem,d['usage'][0]['output_tokens'],flags[:5],flush=True)
  if any(t.startswith('<iframe') for t in flags):continue
  for args in [['scout.py',f.stem],['rotate.py','scout',f.stem]]:
   z=subprocess.run([sys.executable,'-X','utf8',*args],cwd=root)
   if z.returncode:break
 if len(seen)==4:break
 time.sleep(7)
