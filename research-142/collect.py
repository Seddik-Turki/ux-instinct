from study import *
source=root.parent/'research-139'
assert (root/'brief.txt').read_bytes()==(source/'brief.txt').read_bytes()
configs=read(root/'selectors.json') if (root/'selectors.json').exists() else {}
for key,value in read(source/'selectors.json').items():
 dest=key.replace('-nudge','-prior')
 configs[dest]=value
 for f in (source/'outputs').glob(key+'.*'):
  if f.suffix in ['.attempt','.invalid']:continue
  p=out/f.name.replace(key,dest)
  if not p.exists():shutil.copyfile(f,p)
  else:assert p.read_bytes()==f.read_bytes(),f
(root/'selectors.json').write_text(json.dumps(configs,indent=2))

