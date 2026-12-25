from common import *
import base64
assert json.loads(json.dumps(sign()))==read(root/'freeze.json')
rows=[]
data=[]
for m in models:
 for a in ['control','inline']:
  f=out/f"stall-{m.split('-')[-1]}-{a}.html"
  if not f.with_suffix('.motion').exists():continue
  meta=matches(f)
  assert meta['arm']==a and meta['model']==m and bool(meta['hint'])==(a=='inline')
  inspect,motion,camera=[read(f.with_suffix(x)) for x in ['.inspect','.motion','.verified']]
  assert all(not x.get('review') and not x.get('errors') for x in [inspect,motion,camera])
  assert all(not x.get('review') for x in motion.values() if isinstance(x,dict))
  row=dict(model=m,arm=a,overflow=inspect['overflow'],commands=len(meta['traces']),hint=len(meta['hint']))
  for mode,fields in [('basic',['drag','undo','redo']),*[(k,['preview','capture','stopped','restored']) for k in ['escape','blur','cancel','loss']],('branch',['eligible','preserved'])]:
   for field in fields:row[mode+'_'+field]=motion[mode].get(field)
  for field in ['orbit','dragAfterOrbit','cameraOnly']:row[field]=camera.get(field)
  row.update(inputTokens=sum(u['input_tokens'] for u in meta['usage']),cached=sum(u['cached_input_tokens'] for u in meta['usage']),outputTokens=sum(u['output_tokens'] for u in meta['usage']),promptSHA=meta['prompt'],outputSHA=meta['output'])
  print(m,a,[k for k,v in row.items() if (v is False and k!='overflow') or v is None])
  rows.append(row)
  data.append(dict(model=m,arm=a,motion=motion,camera=camera,image='data:image/png;base64,'+base64.b64encode(f.with_suffix('.png').read_bytes()).decode()))
assert len(rows)==4 and len(set(r['promptSHA'] for r in rows))==1
contexts={read(f)['hint'] for f in out.glob('*inline.json')}
assert len(contexts)==1
(root/'context.txt').write_text(contexts.pop(),encoding='utf8')
with open('checks.csv','w',newline='') as c:
 writer=csv.DictWriter(c,fieldnames=rows[0]);writer.writeheader();writer.writerows(rows)
(root/'Results.html').write_text(get(root/'evidence.tpl').replace('DATASET',json.dumps(data)),encoding='utf8')
for r in data:r.pop('image')
(root/'measurements.json').write_text(json.dumps(data,indent=1))
if (root/'README.md').exists():
 assert get(root/'qa.log').count('passed')==2 and get(root/'results.log').count('passed')==2
 with zipfile.ZipFile('Arcade-85.zip','w',zipfile.ZIP_DEFLATED) as z:
  for name in ['Review.html','Results.html','README.md','protocol.md','brief.txt','context.txt','checks.csv','measurements.json','freeze.json','qa.log','results.log']:z.write(name)
 with zipfile.ZipFile('Arcade-85.zip') as z:
  assert z.testzip() is None and all((root/name).read_bytes()==z.read(name) for name in z.namelist())
  print(sha(Path('Arcade-85.zip').read_bytes()))

