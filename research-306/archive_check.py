from pathlib import Path
import sys,subprocess,json
from zipfile import ZipFile
from tempfile import TemporaryDirectory
results=[]
for rev in [301,306]:
 with TemporaryDirectory() as td:
  script=Path(td)/'.codex/ux-instinct/route.py'
  script.parent.mkdir(parents=True)
  with ZipFile(next(Path('../research-'+str(rev)).glob('UX*.zip'))) as z:
   for name in ['library.json','route.py']:
    (script.parent/name).write_bytes(z.read('package/'+name))
    assert z.read('package/'+name)==z.read('ux-instinct/scripts/'+name)
  for f in sorted(Path('..').glob('research-2[0-7][0-9]/brief.txt')):
   n=int(f.parent.name[-3:])
   if n>278:continue
   q=f.read_text(encoding='utf8').strip()
   response=subprocess.check_output([sys.executable,str(script),'hook-inline'],input=json.dumps(dict(prompt=q)),cwd=td,encoding='utf8')
   h=json.loads(response or '{}').get('hookSpecificOutput',{}).get('additionalContext','')
   results.append(dict(rev=rev,study=n,size=len(h),external='load local interaction checks' in h,arrows='Arrow keys nudge' in h,fit='Measure canvas labels' in h,moved='Move hit areas too' in h,cue=h))
for a,b in zip(results[:len(results)//2],results[len(results)//2:]):
 assert a['study']==b['study']
 print(a['study'],a['size'],b['size'],b['external'],b['arrows'],b['moved'],a['cue']==b['cue'])
Path('archived.json').write_text(json.dumps(results,indent=2))





