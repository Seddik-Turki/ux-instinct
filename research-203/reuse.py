from study import *
old=root.parent/'research-200'
assert get(old/'brief.txt')==get(root/'brief.txt')
assert read(old/'freeze.json')['prompts']==read(root/'freeze.json')['prompts']
cfg=read(root/'selectors.json')
prior=read(old/'selectors.json')
assert len(prior)==8
manifest={}
for name,selector in prior.items():
 new=name.replace('-nudge','-prior')
 cfg[new]=selector
 f=old/'outputs'/(name+'.html')
 assert sha(f.read_bytes())==read(f.with_suffix('.json'))['output']
 for folder in [Path('.'),Path('outputs'),Path('revisit')]:
  (root/folder).mkdir(exist_ok=True)
  for src in (old/folder).glob(name+'.*'):
   if src.suffix in ['.initial','.attempt'] or not src.is_file():continue
   dest=root/folder/src.name.replace(name,new,1)
   assert not dest.exists() or dest.read_bytes()==src.read_bytes(),dest
   if not dest.exists():shutil.copyfile(src,dest)
   manifest[str(src.relative_to(old))]=sha(dest.read_bytes())
(root/'selectors.json').write_text(json.dumps(cfg,indent=2))
(root/'reuse.json').write_text(json.dumps(manifest,indent=2))
print(len(manifest),len(cfg))
