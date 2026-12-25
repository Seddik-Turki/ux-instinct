from common import *
assert json.loads(json.dumps(sign()))==read(root/'freeze.json')
old=get(root/'prior.txt');new=get(root/'revised.txt')
assert len(new)<=1450 and new.replace(' Tab switch alone keeps the press. Send once only on a matching click. Cancel on pointercancel or outside release.','')==old and 'matching pointer press' in old and 'Never revive A.' in new and 'Tab switch alone' in new
prior=next(Path('../research-496').glob('UX-*.zip'))
assert sha(prior.read_bytes())=='e7023f72bc3ddfde4761568bdddf1a5b640278769a6c794464334de39c77c8a9'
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




