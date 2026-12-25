from study import *
src=root.parent/'research-278'
assert read(src/'freeze.json')['prompts']==read(root/'freeze.json')['prompts']
assert read(src/'freeze.json')['plan']==read(root/'freeze.json')['plan']
def copy(f):
 dest=root/f.relative_to(src)
 if dest.exists():
  assert sha(dest.read_bytes())==sha(f.read_bytes())
 else:shutil.copyfile(f,dest)
cfg=read(root/'selectors.json')
for f in sorted((src/'outputs').glob('*-control.html')):
 name=f.stem
 if not all(f.with_suffix('.'+k).exists() for k in ['offline','peer','1280','768','600','390','320']):continue
 d=read(f.with_suffix('.json'))
 assert d['output']==sha(f.read_bytes()) and d['arm']=='control' and not d['hint']
 assert d['prompt']==sha(prompt(d['app']).encode())
 for folder in ['outputs']:
  for p in (src/folder).glob(name+'.*'):
   if p.suffix not in ['.initial','.attempt']:copy(p)
 cfg[name]=read(src/'selectors.json')[name]
 print(name,d['output'][:10])
(root/'selectors.json').write_text(json.dumps(cfg,indent=2))
