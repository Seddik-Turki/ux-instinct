from common import *
assert json.loads(json.dumps(sign()))==read(root/'freeze.json')
old=get(root/'prior.txt');new=get(root/'revised.txt')
assert len(old)==1450 and len(new)==1449 and 'unchanged since press' in new and 'unchanged since press' not in old
prior=next((root.parent/'research-477').glob('UX-*.zip'))
assert sha(prior.read_bytes())=='e0d41828edb829b8fc2aa761f2d276391382f9749d6fe82e69e45ade019350c6'
for folder,archive_path in [('prior',prior),('fix',archive)]:
 with zipfile.ZipFile(archive_path) as z:
  for k in ['route.py','library.json']:assert (root/folder/k).read_bytes().replace(b'\r\n',b'\n')==z.read('package/'+k).replace(b'\r\n',b'\n')
counts={}
for name,model,arm in plan:
 f=out/f"{name}-{model.split('-')[-1]}-{arm}.html"
 if not f.with_suffix('.json').exists():
  phase='attempted' if f.with_suffix('.attempt').exists() else 'queued'
 elif not f.exists():
  phase='invalid'
  print(f.stem,read(f.with_suffix('.json')).get('errors'))
 else:
  m=matches(f)
  assert (m['app'],m['model'],m['arm'])==(name,model,arm) and m['hint']==dict(control='',prior=old,nudge=new)[arm]
  assert m['rc']==0 and m['valid'] and not m['traces']
  phase='ready'
  try:extra.wrap(get(f))
  except AssertionError:phase='inspect'
  print(f.stem,phase,len(get(f)),m['usage'][-1]['output_tokens'])
 counts[phase]=counts.get(phase,0)+1
print(counts)




