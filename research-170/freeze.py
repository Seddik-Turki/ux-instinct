from pathlib import Path
import hashlib,zipfile,subprocess,json,sys,shutil
assert not Path('freeze.json').exists()
src=Path('../research-167')
archive=next(Path('../research-168').glob('UX*.zip'))
def write(name,s):Path(name).write_bytes(s.encode())
write('brief.txt',(src/'brief.txt').read_text())
write('protocol.md',"""Airshift development retest. Generate four apps with frozen 2.17.33 using the exact same brief as study 167. Pair by model and run with unassisted and 2.17.32 apps. Astra 6.3 and Sol 6.2 medium, no additional design skill or quality retries. Use the automatic hook output inline. Keep the original primary outcome. Include keyboard reachability, focus and saved order as secondary measures. A repeated prompt and historical controls limit inference.

"""+(src/'protocol.md').read_text().split('\n\n')[1])
for f in src.iterdir():
 if f.suffix not in ('.py','.js','.html') or f.stem in ['freeze','Review','Revision']:continue
 s=f.read_text(encoding='utf8')
 if f.stem=='host':s=s.replace('research-160','research-168').replace('2.17.32','2.17.33').replace('3a774b67725d7721d9d8d2ae22663436749bfe4354e67603038f124f06976b16',hashlib.sha256(archive.read_bytes()).hexdigest())
 if f.stem=='study':s=s.replace(' for args in plan:'," for args in plan:\n  if args[2]!='nudge':continue")
 if f.stem in ['compare','live','verified','check_sequence','report','ballot_test','typecheck']:
  s=s.replace('167','170').replace('research-157','research-167').replace("['Review']","['Review','Revision']").replace("[('Review','control')]","[('Review','control'),('Revision','prior')]").replace("'2.17.32 on '","'2.17.33 on '")
 if f.stem=='report':
  s=s.replace('Without | 2.17.32 |','Without | 2.17.32 | 2.17.33 |').replace('|---|---:|---:|','|---|---:|---:|---:|').replace("in ['control','nudge']","in ['control','prior','nudge']").replace('==768','==1536').replace('[Blind comparison]', '[Previous vs revised](http://127.0.0.1:48731/170/Revision) · [Blind comparison]')
 if f.stem=='check_sequence':s=s.replace('==768','==1536')
 if f.stem=='watch':s=s.replace('len(files)==8',"len(list(out.glob('*nudge.json')))==4")
 write(f.name,s)
Path('fix').mkdir(exist_ok=True)
with zipfile.ZipFile(archive) as z:
 for n in ['route.py','library.json']:Path('fix',n).write_bytes(z.read('package/'+n))
from study import *
event=subprocess.check_output([sys.executable,'fix/route.py','hook-inline'],input=json.dumps({'prompt':prompt('show1')}),encoding='utf8')
hint=json.loads(event or '{}').get('hookSpecificOutput',{}).get('additionalContext','')
assert hint==get(Path('../research-168/revised.txt')).strip()
write('revised.txt',hint)
write('freeze.json',json.dumps(sign(),indent=2))
write('selectors.json','{}')
print(len(hint))
