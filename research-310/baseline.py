from study import *
previous=root.parent/'research-307'
assert get(previous/'brief.txt')==get(root/'brief.txt')
digests={}
for part in ['outputs','connected','camera']:
 base=previous/part
 (root/part).mkdir(exist_ok=True)
 paths=list(base.glob('show*-control.*'))
 if part=='outputs':
  assert len(list(base.glob('show*-control.row')))==4
  assert len(list(base.glob('show*-control.json')))==4
 if part=='connected':assert len(list(base.glob('show*-control.*.json')))==28
 if part=='camera':assert len(list(base.glob('show*-control.*.json')))==16
 for f in paths:
  if f.suffix=='.attempt':continue
  dest=root/part/f.name
  if not dest.exists():shutil.copyfile(f,dest)
  assert sha(dest.read_bytes())==sha(f.read_bytes())
  digests[part+'/'+f.name]=sha(f.read_bytes())
(root/'baseline.json').write_text(json.dumps(digests,indent=2))
print('Verified',len(digests),'files')
