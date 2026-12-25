from pathlib import Path
import shutil,json,hashlib
old=Path('../research-398')
def copy(f):
 t=f.relative_to(old)
 t.parent.mkdir(exist_ok=True)
 if t.exists():assert t.read_bytes()==f.read_bytes()
 else:shutil.copyfile(f,t)
assert Path('brief.txt').read_bytes()==(old/'brief.txt').read_bytes()
cfg=json.loads(Path('selectors.json').read_text())
for n,v in json.loads((old/'selectors.json').read_text()).items():
 if not n.endswith('control'):continue
 f=old/'outputs'/(n+'.html')
 meta=json.loads(f.with_suffix('.json').read_text())
 assert meta['arm']=='control' and meta['hint']=='' and meta['output']==hashlib.sha256(f.read_bytes()).hexdigest()
 assert len(list((old/'checks').glob(n+'.*.json')))==4
 copy(f);copy(f.with_suffix('.json'))
 for group in ['checks','survey']:
  for path in (old/group).glob(n+'.*'):
   if path.suffix in ['.json','.jpg']:copy(path)
 cfg[n]=v
Path('selectors.json').write_text(json.dumps(cfg,indent=2))
print(len(cfg))
