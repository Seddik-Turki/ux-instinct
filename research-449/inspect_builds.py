from common import *
assert json.loads(json.dumps(sign()))==read(root/'freeze.json')
old=get(root/'prior.txt');new=get(root/'revised.txt')
assert len(old)==1445 and len(new)==1448 and all(t in new and t not in old for t in ['Use IIFE','Avoid edge-on starts','Clear sent draft on same rev','Test tab content'])
for folder,archive_path in [('prior',root.parent/'research-440/UX-Instinct-v2.18.15-candidate.zip'),('fix',archive)]:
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



