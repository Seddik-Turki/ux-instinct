from pathlib import Path
import sys,subprocess,re
root=Path(__file__).resolve().parent
sys.path.append(str(root.parent/'research-56'))
from feedback import inspect,ask,sync_playwright,save,read,sha
folder=root/'corrections'
folder.mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted((root/'pilot').glob('*.html')):
  if not f.with_suffix('.json').exists():continue
  meta=read(f.with_suffix('.json'))
  assert sha(f.read_bytes())==meta['output']
  bad=False
  scripts=re.findall(r'<script[^>]*>([\s\S]*?)</script>',f.read_text(encoding='utf8'),re.I)
  assert scripts
  for script in scripts:
   cp=subprocess.run(['node','--check','-'],input=script,capture_output=True,encoding='utf8')
   if cp.returncode:bad=True
  if not bad:continue
  d=folder/f.stem
  d.mkdir(exist_ok=True)
  if not (d/'start.json').exists():save(d/'start.json',inspect(b,f))
  errors=read(d/'start.json')
  assert all(v['errors'] for v in errors.values())
  print(f.name,errors,flush=True)
  if 'repair' in sys.argv:
   fixed=ask(f,errors,meta['model'],d)
   if not (d/'after.json').exists():save(d/'after.json',inspect(b,fixed))
   print(read(d/'after.json'),flush=True)
 b.close()
