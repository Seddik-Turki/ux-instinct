from study import *
old=root.parent/'research-392'
for n in ['selectors','grips']:
 f=root/(n+'.json')
 d=read(f) if f.exists() else {}
 for key,v in read(old/f.name).items():
  if not key.endswith('-control'):continue
  if key in d:assert d[key]==v
  d[key]=v
 f.write_text(json.dumps(d,indent=2))
for n in read(root/'selectors.json'):
 if not n.endswith('-control'):continue
 assert (old/'outputs'/(n+'.html')).read_bytes()==(out/(n+'.html')).read_bytes()
 for folder in ['captures','layout','drags','recovery','books','local-edit','bindings']:
  (root/folder).mkdir(exist_ok=True)
  for item in (old/folder).glob(n+'.*'):
   if item.suffix not in ['.json','.jpg']:continue
   dest=root/folder/item.name
   if not dest.exists():shutil.copyfile(item,dest)
   assert dest.read_bytes()==item.read_bytes()
print('Matched control evidence only')

