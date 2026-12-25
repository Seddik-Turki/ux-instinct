from common import *
src=root.parent/'research-173'/'outputs'
for f in out.glob('show*.html'):
 if 'nudge' in f.stem:continue
 old=src/f.name.replace('prior','nudge')
 assert matches(f)['output']==sha(old.read_bytes())
 for key in ['.keyboardMove','.interleave','.online','.offline','.interrupt','.edit','.cross']:
  if not f.with_suffix(key).exists():shutil.copyfile(old.with_suffix(key),f.with_suffix(key))
  r=read(f.with_suffix(key))
  assert r.get('source',r.get('sha',sha(f.read_bytes())))==sha(f.read_bytes())
  if r.get('issue'):print(f.stem,key,r['issue'])
