from pathlib import Path
import sys,json,subprocess,zipfile,shutil,hashlib,re
assert not Path('freeze.json').exists()
src=Path('../research-186')
archive=next(Path('../research-187').glob('UX*.zip'))
def write(name,s):Path(name).write_bytes(s.encode())
shutil.copyfile(src/'brief.txt','brief.txt')
write('protocol.md',"""Development retest of 2.17.39 on the unchanged 186 prompt. Four fresh builds, two per model. Pair by model and run against the original four unassisted and four 2.17.38 builds. Supply the automatic inline hook output with no other design skill or quality retries. Preserve the original analyses and add checks for immediately typing after Send, explicit retyping offline and the width sweep. Retain the original samples. Test recovery buttons as well as selectors. A repeat of a development prompt with historical comparisons cannot establish generalization.

"""+(src/'protocol.md').read_text().split('\n\n')[1])
for f in src.iterdir():
 if f.suffix not in ('.py','.js','.html') or f.stem in ['freeze','Review','Revision']:continue
 s=f.read_text(encoding='utf8')
 if f.stem=='host':
  s=s.replace('research-184','research-187').replace('2.17.38','2.17.39')
  s=re.sub('[0-9a-f]{64}',hashlib.sha256(archive.read_bytes()).hexdigest(),s)
 if f.stem=='study':s=re.sub('(?m)^plan=.*$',"plan=[(k,m,'nudge') for k in tasks for m in models]",s)
 if f.stem in ['check_sequence','report','compare','live','ballot_test','costs','split']:
  s=s.replace('186','189').replace('research-173','research-186').replace("['Review']","['Review','Revision']").replace("[('Review','control')]","[('Review','control'),('Revision','prior')]").replace('==416','==832').replace("len(rows)==8","len(rows)==12").replace("'control','nudge'","'control','prior','nudge'").replace('Without | 2.17.38 |','Without | 2.17.38 | 2.17.39 |').replace('|---|---:|---:|','|---|---:|---:|---:|').replace('[Without vs 2.17.38]', '[Previous vs revised](http://127.0.0.1:48731/189/Revision) · [Without vs 2.17.39]').replace('2.17.38 on ','2.17.39 on ')
 if f.stem=='watch':s=s.replace('len(files)==8','len(files)==12')
 if f.stem=='live':s=s.replace("name=='show1-astra-nudge'","name=='show1-astra-prior'")
 write(f.name,s)
from study import *
Path('fix').mkdir(exist_ok=True)
Path('repeat').mkdir(exist_ok=True)
with zipfile.ZipFile(archive) as z:
 for n in ['route.py','library.json']:Path('fix',n).write_bytes(z.read('package/'+n))
event=subprocess.check_output([sys.executable,'fix/route.py','hook-inline'],input=json.dumps({'prompt':prompt('show1')}),encoding='utf8')
hint=json.loads(event or '{}').get('hookSpecificOutput',{}).get('additionalContext','')
assert hint==get(archive.parent/'revised.txt').strip()
write('revised.txt',hint)
write('selectors.json',get(src/'selectors.json').replace('nudge','prior'))
for folder in ['.','repeat','outputs']:
 for f in (src/folder).glob('show*'):
  if f.suffix in ['.attempt','.initial']:continue
  dest=Path(folder)/f.name.replace('nudge','prior')
  shutil.copyfile(f,dest)
  assert sha(dest.read_bytes())==sha(f.read_bytes())
write('freeze.json',json.dumps(sign(),indent=2))
print(len(hint),plan)
