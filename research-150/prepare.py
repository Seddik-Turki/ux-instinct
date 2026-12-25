from pathlib import Path
import hashlib,json,zipfile,shutil
source=Path('../research-145')
release=Path('../research-148')
archive=next(release.glob('UX*.zip'))
assert not Path('freeze.json').exists()
def write(name,s):Path(name).write_bytes(s.encode())
for f in source.iterdir():
 if f.suffix not in ('.py','.js','.html') or f.stem in 'Review Revision prepare add_stale add_continuity'.split():continue
 s=f.read_text(encoding='utf8')
 if f.stem in ['compare','report','ballot_test','live','check_sequence']:
  s=s.replace('145','150').replace('research-142','research-145').replace('2.17.27','2.17.28').replace('2.17.26','2.17.27')
 if f.stem=='host':s=s.replace('research-144','research-148').replace('2.17.27','2.17.28').replace('086d0e1f3ed8377a4bca5bf5e23cdae00071adbd32396781ddfb0dd2a78c5cad',hashlib.sha256(archive.read_bytes()).hexdigest())
 if f.stem=='compare':s=s.replace('before reconnecting.', 'before reconnecting. Click Send and immediately type another message without clicking back.')
 if f.stem=='report':s=s.replace("arms=['control'", """tests['Recovery, chat history and next draft']=tests['Combined recovery and chat history']+' continuity.both'
arms=['control'""")
 write(f.name,s)
shutil.copyfile(source/'brief.txt','brief.txt')
shutil.copyfile(release/'revised.txt','revised.txt')
Path('fix').mkdir(exist_ok=True)
with zipfile.ZipFile(archive) as z:
 for name in ['route.py','library.json']:Path('fix',name).write_bytes(z.read('package/'+name))
from study import *
cfg={}
for k,v in read(source/'selectors.json').items():
 if k.endswith('prior'):continue
 target=k.replace('nudge','prior')
 cfg[target]=v
 for f in (source/'outputs').glob(k+'.*'):
  if f.suffix in ['.invalid','.attempt']:continue
  dest=out/f.name.replace(k,target)
  shutil.copyfile(f,dest)
  assert dest.read_bytes()==f.read_bytes()
write('selectors.json',json.dumps(cfg,indent=2))
write('protocol.md',get(source/'protocol.md').replace('2.17.27','2.17.28').replace('2.17.26 builds from 142','2.17.27 builds from 145')+"""
Study 150 adds a required next-draft test to that primary outcome. Click Send, wait 400 ms and type Iris 174 with no additional click. Verify the first message arrives once and the complete new draft stays unsent both online and offline through reconnection. Also report this endpoint alone. Keep the separate same-draft two-tab overwrite check exploratory. Retain the earlier comparisons unchanged.
""")
write('freeze.json',json.dumps(sign(),indent=2))
print(len(cfg),sign()['guide'])
