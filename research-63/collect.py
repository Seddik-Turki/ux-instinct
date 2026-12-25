from pathlib import Path
import hashlib,json,time,subprocess,sys,shutil
root=Path(__file__).resolve().parent
target=root/'valid'
read=lambda p:json.loads(p.read_text(encoding='utf8'))
def run(script):
 with (root/(script+'-final.log')).open('a',encoding='utf8') as log:
  x=subprocess.run([sys.executable,'-X','utf8',script+'.py'],cwd=root,stdout=log,stderr=subprocess.STDOUT,timeout=380)
  if x.returncode:print('inspect',script,flush=True)
def completed():
 for p in (root/'shared').glob('*.json'):
  q=target/p.name
  if not q.exists():
   shutil.copyfile(p.with_suffix('.html'),q.with_suffix('.html'))
   shutil.copyfile(p,q)
 current=list(target.glob('*.json'))
 for p in current:
  meta=read(p)
  assert meta['prompt']==read(root/'exclusions.json')['expected'] and meta['valid']
  assert meta['output']==hashlib.sha256(p.with_suffix('.html').read_bytes()).hexdigest()
 return current
deadline=time.monotonic()+580
while time.monotonic()<deadline:
 current=completed()
 if any(not p.with_suffix('.results').exists() for p in current):run('loomcheck')
 if any(not p.with_suffix('.keys').exists() for p in current):run('keys')
 if any(not p.with_suffix('.overlap').exists() for p in current):run('stale')
 if len(current)==10:
  for script in ['buildreview','fallback','verify']:run(script)
  print('Measured',len(current))
  break
 time.sleep(5)
else:raise TimeoutError('check generation')
