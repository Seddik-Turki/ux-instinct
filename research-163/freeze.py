from pathlib import Path
import hashlib,zipfile,subprocess,json,sys,shutil
assert not Path('freeze.json').exists()
src=Path('../research-157')
archive=next(Path('../research-160').glob('UX*.zip'))
def write(name,s):Path(name).write_bytes(s.encode())
write('brief.txt',(src/'brief.txt').read_text())
write('protocol.md',"""Plinth development retest. Generate four apps with frozen 2.17.32 and the unchanged museum prompt. Pair by model and ordinal with study 157 unassisted apps and 2.17.30 apps. Astra 6.3 and Sol 6.2 medium, no additional design skill or quality retries. Use the local hook output inline. Compare the same primary endpoint as 157. Separately score the variable-length undo test, instant typing and fit at 320 to 390 pixels. Design is a human vote. Historical comparators and a repeated prompt limit inference.

"""+(src/'protocol.md').read_text().split('\n\n')[1])
for f in src.iterdir():
 if f.suffix not in ('.py','.js','.html') or f.stem in ['freeze','Review','add_cycle','add_edge','patch','clarify']:continue
 s=f.read_text(encoding='utf8')
 if f.stem=='host':s=s.replace('research-156','research-160').replace('2.17.30','2.17.32').replace('103d9d5bf09465635f9d8023f29cba151b2a5f2c2b4f285d93ac0471a79913c9',hashlib.sha256(archive.read_bytes()).hexdigest())
 if f.stem=='study':s=s.replace(' for args in plan:'," for args in plan:\n  if args[2]!='nudge':continue")
 if f.stem=='watch':s=s.replace('len(files)==8','len(files)==12')
 if f.stem in ['compare','live','check_sequence','report','ballot_test','retry']:
  s=s.replace('157','163').replace('research-145','research-157').replace("['Review']","['Review','Revision']").replace("[('Review','control')]","[('Review','control'),('Revision','prior')]").replace("'2.17.30 on '","'2.17.32 on '")
 if f.stem=='report':
  s=s.replace('in plan:',"in [(k,m,a) for k in tasks for m in models for a in ['control','prior','nudge']]:").replace("meta['arm']==a","meta['arm']==('nudge' if a=='prior' else a)").replace("else get(root/'revised.txt')","else get((root.parent/'research-157' if a=='prior' else root)/'revised.txt')").replace('Without | 2.17.30 |','Without | 2.17.30 | 2.17.32 |').replace('|---|---:|---:|','|---|---:|---:|---:|').replace("in ['control','nudge']","in ['control','prior','nudge']").replace('==640','==1280').replace('[Blind comparison]', '[Previous vs revised](http://127.0.0.1:48731/163/Revision) · [Blind comparison]')
 if f.stem=='check_sequence':s=s.replace('==640','==1280')
 write(f.name,s)
Path('fix').mkdir(exist_ok=True)
with zipfile.ZipFile(archive) as z:
 for n in ['route.py','library.json']:Path('fix',n).write_bytes(z.read('package/'+n))
from study import *
cfg={}
for k,v in read(src/'selectors.json').items():
 name=k.replace('nudge','prior')
 cfg[name]=v
 for f in (src/'outputs').glob(k+'.*'):
  if f.suffix in ['.invalid','.attempt']:continue
  dest=out/f.name.replace(k,name)
  shutil.copyfile(f,dest)
  assert f.read_bytes()==dest.read_bytes()
event=subprocess.check_output([sys.executable,'fix/route.py','hook-inline'],input=json.dumps({'prompt':prompt('show1')}),encoding='utf8')
hint=json.loads(event or '{}').get('hookSpecificOutput',{}).get('additionalContext','')
write('revised.txt',hint)
write('freeze.json',json.dumps(sign(),indent=2))
write('selectors.json',json.dumps(cfg,indent=2))
print(len(hint),hint[-230:])
