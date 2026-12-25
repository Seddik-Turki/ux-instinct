from score import *
import zipfile
assert len(rows)==16 and len(extras)==8
assert sha((root/'candidate.md').read_bytes())=='d7e93bdff5dbc90e5efe2b9b0dd25e3cc67c3453a0b5ca6e622ef16c5482d1f8'
data=[]
for f in (root/'revision').glob('*.html'):
 meta=matches(f)
 v=read(f.with_suffix('.extension'))
 z=read(f.with_suffix('.idb')) if 'astra' in f.name else v
 a=z['retired'];e=z['stale'];fault=z.get('failure',z.get('fault'))
 assert fault['attempts'] and a['shared'] and e['confirmed']
 for w,checks in v['checks'].items():
  r=dict(width=w,retired=a['filed'] and not a['resurrected'],both=e['changed'] and e['filed'],retry=fault['held'] and fault['clear'] and fault['filed'],pointer=checks['pointer']['honored'],clear=checks['filing']['empty'] and checks['filing']['once'])
  for k in ['selection','headline','caret']:r[k]=all(checks[k][t] for t in ['replacement','range','saved','quiet'])
  assert all(r.values())
  r.update(model=meta['model'],output=meta['output'],prompt=meta['prompt'])
  data.append(r)
assert len(data)==4
with open('revision.csv','w',newline='') as c:
 writer=csv.DictWriter(c,fieldnames=data[0]);writer.writeheader();writer.writerows(data)
dest=root/'Folio-Review-65.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
 for k in 'Start.html Review.html Return.html After.html README.md checks.csv followup.csv revision.csv candidate.md protocol.md'.split():z.write(root/k,k)
with tempfile.TemporaryDirectory() as td,zipfile.ZipFile(dest) as z,sync_playwright() as pw:
 assert z.testzip() is None
 z.extractall(td)
 for k in z.namelist():assert (Path(td)/k).read_bytes()==(root/k).read_bytes()
 b=pw.chromium.launch(channel='msedge')
 for w in [390,1280]:
  p=b.new_page(offline=True,viewport=dict(width=w,height=820))
  p.goto((Path(td)/'Start.html').as_uri())
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  assert all(a.get_attribute('href') in z.namelist() for a in p.locator('a').all())
  for i in range(3):
   p.locator('nav a').nth(i).click()
   assert p.locator('#trial option').count()==4
   p.locator('iframe').first.content_frame.locator('button').first.wait_for(state='attached',timeout=4000)
   p.go_back()
  print(w,'verified')
 b.close()
print(dest.stat().st_size,sha(dest.read_bytes()))
