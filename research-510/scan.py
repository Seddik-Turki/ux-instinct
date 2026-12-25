from pathlib import Path
from urllib.parse import urlsplit
import json,hashlib,sqlite3,gzip,re,collections,csv
base=Path('../collection')
hosts=['www.w3.org','design-system.service.gov.uk','designsystem.gov.scot','fluent2.microsoft.design','www.carbondesignsystem.com','m3.material.io','spectrum.adobe.com']
def scan():
 db=sqlite3.connect('file:../collection/harvest.sqlite?mode=ro',uri=True)
 seen=set()
 for url,path,stamp,sha in db.execute("select seed,path,stamp,sha from batches where source='pages' order by seed"):
  host=urlsplit(url).hostname
  if host not in hosts:continue
  assert path.startswith('raw/pages/') and '..' not in path
  f=base/path
  record=dict(host=host,url=url,path=path,stamp=stamp,sha=sha)
  if not f.exists():
   yield dict(**record,status='missing'),''
   continue
  raw=f.read_bytes()
  contents=gzip.decompress(raw)
  found=sha in [hashlib.sha256(v).hexdigest() for v in (raw,contents)]
  d=json.loads(contents)
  s=re.sub(r'\s+',' ',d.get('text','')).strip()
  key=hashlib.sha256(s.encode()).hexdigest()
  status='candidate'
  if not found:status='unverified'
  elif urlsplit(d['url']).hostname not in hosts:status='redirect'
  elif len(s)<450:status='short'
  elif key in seen:status='duplicate'
  else:seen.add(key)
  yield dict(**record,status=status,digest=key,chars=len(s),actual=d['url']),s
if __name__=='__main__':
 rows=[r for r,s in scan()]
 Path('inventory.json').write_text(json.dumps(rows,indent=1))
 with open('coverage.csv','w',newline='') as f:
  w=csv.writer(f);keys=['candidate','duplicate','short','redirect','unverified','missing'];w.writerow(['host','total']+keys)
  for h in hosts:
   cnt=collections.Counter(r['status'] for r in rows if r['host']==h);w.writerow([h,sum(cnt.values())]+[cnt[k] for k in keys])
 print(Path('coverage.csv').read_text())
