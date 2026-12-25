from study import *
import study
seed=root/'starter.txt'
assert sha(seed.read_bytes())==json.loads(load(root/'loom.freeze'))['loom.html']
before=root/'invalid-gallery.html'
if not before.exists():before.write_bytes((root/'loom.html').read_bytes())
(root/'loom.html').write_bytes(seed.read_bytes())
expected=sha(request('loom').encode())
assert expected.startswith('d1a70eaa58e0')
dest=root/'valid'
dest.mkdir(exist_ok=True)
invalid=[]
for f in out.glob('*.json'):
 meta=json.loads(load(f))
 if meta['prompt']==expected:
  for ext in ['.json','.html','.results','.overlap','.keys']:
   g=f.with_suffix(ext)
   if g.exists() and not (dest/g.name).exists():shutil.copyfile(g,dest/g.name)
 else:invalid.append(f.stem)
assert sorted(invalid)==['loom-astra-guide','loom-astra-inline','loom-astra-portable','loom-sol-inline']
(root/'exclusions.json').write_text(json.dumps(dict(rejected=invalid,expected=expected),indent=2))
study.out=dest
for k in ['loom-astra-guide','loom-astra-portable','loom-astra-inline','loom-sol-inline']:
 assert sha(seed.read_bytes())==sha((root/'loom.html').read_bytes())
 _,m,arm=k.split('-')
 study.generate('loom','gpt-6.2-astra' if m=='astra' else 'gpt-6.1-sol',arm)
assert len([p for p in dest.glob('*.json') if not p.stem.endswith('-atomic')])==8
assert all(json.loads(load(f))['prompt']==expected for f in dest.glob('*.json'))
