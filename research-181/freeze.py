from pathlib import Path
import hashlib,zipfile,subprocess,json,sys,shutil,re
assert not Path('freeze.json').exists()
src=Path('../research-177')
archive=next(Path('../research-180').glob('UX*.zip'))
def write(name,s):Path(name).write_bytes(s.encode())
shutil.copyfile(src/'brief.txt','brief.txt')
write('protocol.md',"""Development retest. Four new 2.17.37 builds using the unchanged Limelight brief, two per model. Compare with four unaided and four 2.17.35 historical builds from 177, matched by model and run. Automatic inline activation, no quality retries or other design skill. Retain the primary sequence below. Measure reload after a committed keyboard move and after interrupting a subsequent drag separately. Include two-finger ownership. No inference about unseen briefs.

"""+(src/'protocol.md').read_text().split('\n\n')[1])
for f in src.iterdir():
 if f.suffix not in ['.py','.js','.html'] or f.stem in ['freeze','gallery','Review','Revision']:continue
 s=f.read_text(encoding='utf8')
 if f.stem=='host':
  s=s.replace('research-174','research-180').replace('2.17.35','2.17.37')
  s=re.sub('[0-9a-f]{64}',hashlib.sha256(archive.read_bytes()).hexdigest(),s)
 if f.stem=='study':s=re.sub('(?m)^plan=.*$',"plan=[(k,m,'nudge') for k in tasks for m in models]",s)
 if f.stem in ['compare','live','check_sequence','report','ballot_test']:
  s=s.replace('177','181').replace('research-114','research-177').replace("['Review']","['Review','Revision']")
 if f.stem=='compare':s+="\nbuild('Revision','prior','nudge')\n"
 if f.stem=='live':s=s.replace("181/Review'","181/'+sys.argv[1]").replace("'live.json'","'live'+sys.argv[1]+'.json'")
 if f.stem=='report':
  s=s.replace('for k,m,a in plan:',"for k,m,a in [(k,m,a) for k in tasks for m in models for a in ['control','prior','nudge']]:").replace("meta['arm']==a","meta['arm']==('nudge' if a=='prior' else a)").replace("get(root/'revised.txt')","get((src if a=='prior' else root)/'revised.txt')").replace('rows=[]',"src=root.parent/'research-177'\nrows=[]").replace('Without | 2.17.35 |','Without | 2.17.35 | 2.17.37 |').replace('|---|---:|---:|','|---|---:|---:|---:|').replace("in ['control','nudge']","in ['control','prior','nudge']").replace("len(read(root/'live.json'))==16","all(len(read(root/('live'+page+'.json')))==16 for page in ['Review','Revision'])").replace('[Blind review]', '[Version comparison](http://127.0.0.1:48731/181/Revision) · [Blind review]')
 if f.stem in ['report','check_sequence']:s=s.replace('==512','==1024')
 if f.stem=='watch':s=s.replace('len(files)==8','len(files)==12')
 write(f.name,s)
Path('fix').mkdir(exist_ok=True)
with zipfile.ZipFile(archive) as z:
 for n in ['route.py','library.json']:Path('fix',n).write_bytes(z.read('package/'+n))
from study import *
event=subprocess.check_output([sys.executable,'fix/route.py','hook-inline'],input=json.dumps({'prompt':prompt('show1')}),encoding='utf8')
hint=json.loads(event or '{}').get('hookSpecificOutput',{}).get('additionalContext','')
assert 'never mid-drag' in hint
write('revised.txt',hint)
write('adapters.json',get(src/'adapters.json').replace('nudge','prior'))
for f in (src/'outputs').glob('show*'):
 if f.suffix in ['.initial','.attempt']:continue
 dest=out/f.name.replace('nudge','prior')
 shutil.copyfile(f,dest)
 assert sha(dest.read_bytes())==sha(f.read_bytes())
write('freeze.json',json.dumps(sign(),indent=2))
print(len(hint),plan)
