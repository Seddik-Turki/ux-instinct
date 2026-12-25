from pathlib import Path
import hashlib,json
files=sorted(Path('../research-530/outputs').glob('wardrobe-*.html'))
assert len(files)==8
n=short=duplicates=0
for i,f in enumerate(files):
 def read(filename):
  d=json.loads(Path(filename+'.json').read_text())
  assert not d['errors'] and d['source']==hashlib.sha256(f.read_bytes()).hexdigest()
  return d
 full=read(str(i))['states']
 assert len(full)==13
 if full[0]['range']==0:duplicates+=sum(len(s['rows']) for s in full[1:])
 for s in full:
  assert all(r[3] for r in s['rows'])
  n+=len(s['rows'])
 a=read(f'{i}-access')
 assert a['pins'] and {a['before'][1],a['after'][1]}=={'true','false'}
 assert abs(int(a['before'][0][-1])-int(a['after'][0][-1]))==1
 d=read(f'edit-{i}')
 assert all(d[k]['same'] and d[k]['focus'] and d[k]['max']>0 for k in ('initial','manual','landscape','portrait','selection','again'))
 assert d['initial']['top']>0 and d['manual']['top']==d['landscape']['top']==d['portrait']['top']==0 and d['selection']['sel']==d['again']['sel']==[8,12] and d['edited']
 j=read(f'{i}-jump')
 assert len(j['rows'])==9 and len(set(r[0] for r in j['rows']))==9
 assert sum(r[5] for r in j['rows'])==0
 short+=sum(r[4] for r in j['rows'])
 if any(r[2] for r in j['rows']):
  assert j.get('gap')==0 or read(f'{i}-retry')['gap']==0
 print(i,sum(bool(r[3]) for r in j['rows']))
print(n,duplicates,short,n-duplicates+short)
