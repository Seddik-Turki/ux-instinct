"""Import the original assisted study under a distinct filename, retaining its metadata and hashes."""
from study import *
old=root.parent/'research-226'
assert get(root/'brief.txt')==get(old/'brief.txt')
assert read(old/'freeze.json')['guide']=='75e7d93be68a11b9836b17a37e5b1340d9352cef87e5e5a88be047c253714cff'
assert all((out/(k+'-'+m.split('-')[-1]+'-nudge.sweep')).exists() for k,m,a in plan)
manifest={}
for folder in ['.','revisit','pending','outputs']:
 for p in (old/folder).glob('show*-nudge.*'):
  if not p.is_file() or p.suffix in ['.attempt','.initial','.log','.jpg']:continue
  d=root/folder/p.name.replace('-nudge.','-prior.')
  d.parent.mkdir(exist_ok=True)
  if not d.exists():d.write_bytes(p.read_bytes())
  assert p.read_bytes()==d.read_bytes()
  manifest[d.relative_to(root).as_posix()]=sha(d.read_bytes())
for f in out.glob('*-prior.html'):
 r=read(f.with_suffix('.json'))
 assert r['arm']=='nudge' and r['output']==sha(f.read_bytes())
 assert r['hint']==get(old/'revised.txt').strip()
assert len(list(out.glob('*-prior.html')))==4
Path('provenance.json').write_text(json.dumps(manifest,indent=2))
