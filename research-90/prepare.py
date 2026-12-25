from pathlib import Path
import zipfile,sys,shutil
prev=Path('../research-89')
for f in ['brief.txt','probe.py','versions.py','isolate.py']:shutil.copyfile(prev/f,f)
p=Path('candidate')
p.mkdir(exist_ok=True)
with zipfile.ZipFile(next(prev.glob('*candidate.zip'))) as z:
 for n in ['route.py','library.json']:
  b=z.read('package/'+n)
  if n=='route.py':
   a=b'Preserve newer edits from other tabs.'
   assert b.count(a)==1
   b=b.replace(a,b'If another tab changes the same text during typing or IME, preserve both confirmed drafts through the existing versions UI. Cancel keeps the newer draft. Never overwrite unseen edits.')
  (p/n).write_bytes(b)
sys.path.insert(0,'candidate')
import route
Path('proposed.txt').write_text(route.guidance(Path('brief.txt').read_text().strip(),True),encoding='utf8')
s=(prev/'host.py').read_text().replace('88/UX-Instinct-v2.17.1','89/UX-Instinct-v2.17.2').replace('cf12475efad0508caf9d7f386b08ada11bfb9c179ab751d94ccb074db00a66c5','c4c66a66de022240bb92d10d6fb8aa7fbffe735f8009c355f60da7c2100ceb68')
Path('host.py').write_text(s)
Path('study.py').write_text((prev/'study.py').read_text().replace("'revised'","'recovery'").replace('reversed(models)','models'))
