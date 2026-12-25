from common import *
assert json.loads(json.dumps(sign()))==read(root/'freeze.json')
old=get(root/'prior.txt');new=get(root/'revised.txt')
assert len(new)<=1450 and new.startswith(old) and 'matching pointer press' in old and 'Never revive A.' in new and 'Never revive A.' not in old
prior=next(Path('../research-494').glob('UX-*.zip'))
assert sha(prior.read_bytes())=='2b3717650058cf90ce5095f538c2cc41a6ec8745195d09a4a3d78b34027f3fd6'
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




