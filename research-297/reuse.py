from study import *
old=root.parent/'research-295'
folder=root/'conflicts'
folder.mkdir(exist_ok=True)
cfg=read(root/'selectors.json')
for f in out.glob('*-control.json'):
 name=f.stem
 assert f.read_bytes()==(old/'outputs'/f.name).read_bytes()
 m=read(f)
 assert m['arm']=='control' and m['prompt']==sha(prompt(m['app']).encode())
 assert sha(f.with_suffix('.html').read_bytes())==m['output']
 files=[(old/'outputs'/(name+'.'+ext)) for ext in ['offline','peer','focus','repeat',*[str(w)+suffix for w in [320,390,600,768,1280] for suffix in ['', '.jpg']],*['fit'+str(w) for w in [320,390,600,768,1280]]]]
 files.extend([old/'conflicts'/(name+'.'+k+'.'+ext) for k in ['note','chat'] for ext in ['json','choice','jpg']])
 if not all(x.exists() for x in files):print('in progress',name);continue
 for x in files:
  if x.suffix!='.jpg':
   d=read(x)
   assert d['source']==m['output'] and not d.get('issue') and not d['errors'],x.name
  dest=root/x.relative_to(old)
  if not dest.exists():shutil.copyfile(x,dest)
  assert dest.read_bytes()==x.read_bytes()
 cfg[name]=read(old/'selectors.json')[name]
 print(name,len(files),'files verified')
(root/'selectors.json').write_text(json.dumps(cfg,indent=2))
