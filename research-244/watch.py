from common import *
import importlib
exec(get(root/'scout.py').split('with sync_playwright() as pw:')[0])
blocked=set()
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for _ in range(510):
  files=list(out.glob('show*.html'))
  for f in files:
   if not f.with_suffix('.json').exists() or f.with_suffix('.390').exists():continue
   try:scout(b,f)
   except Exception as e:
    if f.name not in blocked:print('Inspect',f.name,repr(e)[:85],flush=True)
    blocked.add(f.name)
  if len(files)==8 and all(f.with_suffix('.390').exists() for f in files):break
  if blocked:
   import frames
   frames.extra.wrap=frames.buildreview.wrap=frames.old
   importlib.reload(frames)
  time.sleep(4)
 b.close()
for s in ['layout.py','sweep.py','costs.py']:
 subprocess.run([sys.executable,s],check=True)
