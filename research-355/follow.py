from common import *
import subprocess
end=time.monotonic()+3200
seen=set()
while time.monotonic()<end and len(seen)<8:
 for f in out.glob('*.queue'):
  n=f.stem
  if n.endswith('.original') or n in seen:continue
  try:d=read(f)
  except ValueError:continue
  if d.get('issue'):continue
  seen.add(n)
  if f.with_suffix('.delivery').exists():continue
  s=subprocess.run([sys.executable,'-X','utf8','delivery.py',n],cwd=root,timeout=180,capture_output=True,encoding='utf8')
  print(n,s.stdout[-130:],s.stderr[-110:],flush=True)
 time.sleep(5)
