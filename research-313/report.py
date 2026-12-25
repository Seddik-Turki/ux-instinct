from pathlib import Path
import hashlib,json
for dirname,count in [('alpha',5),('clip',3)]:
 scans=[]
 for f in Path(dirname).glob('*.json'):
  rev,name=f.stem.split('-',1)
  source=Path('../research-'+rev)/'outputs'/(name+'.html')
  result=json.loads(f.read_text())
  assert hashlib.sha256(source.read_bytes()).hexdigest()==result['source']
  assert len(result['cases'])==count
  for c in result['cases']:
   assert not c['errors']
   if c['alerts']:print(f,c['width'],c['alerts'])
   scans.append((f.name,c['width'],bool(c['alerts'])))
 print(dirname,len(scans),sum(s[-1] for s in scans))
 assert len(scans)==count*12
