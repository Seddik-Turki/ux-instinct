from common import *
import shutil
src=root.parent/'research-167'
cfg=read(root/'selectors.json')
old=read(src/'selectors.json')
assert len(old)==8
for k,v in old.items():
 name=k.replace('nudge','prior')
 cfg[name]=v
 for f in (src/'outputs').glob(k+'.*'):
  if f.suffix in ['.invalid','.attempt','.initial']:continue
  dest=out/f.name.replace(k,name)
  if not dest.exists():shutil.copyfile(f,dest)
  assert f.read_bytes()==dest.read_bytes()
 matches(out/(name+'.html'))
tmp=root/'selectors.tmp'
tmp.write_text(json.dumps(cfg,indent=2))
tmp.replace(root/'selectors.json')
