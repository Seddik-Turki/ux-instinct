from pathlib import Path
import zipfile,json,hashlib,tempfile,re
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
target=root/'UX-Instinct-Review-2.10.6.zip'
files=['Review-desk.html','Findings.md','Review-hub.html','Results.md']+['saves/'+n for n in 'UX-Instinct-v2.10.2.zip manifest.json collision.json rooms.json rerun.json native.json Cue-tabs.html Proof-tabs.html'.split()]
files+=['labels/double.json','Index.html','Validation.md','saves/interleave.json','writes/proof-overlap.json','idle/caret.json','idle/collision.json','idle/burst.json','labels/UX-Instinct-v2.10.5.zip','labels/manifest.json']
for sub in ['idle','labels']:
 files.extend(sub+'/'+item for item in ['Proof.html','proof-overlap.json','reopen.json','gallery-check.json'])
files+=['handoff/selected-labels.png','handoff/selected-handoff.png','Review-lab.html','Evidence.md']
files+=['labels/'+n for n in 'Model-AB.html all-check.json cue-overlap.json native.json rerun.json queue-return.json orbit.json drift.json'.split()]
files+=['handoff/'+n for n in 'Replay.html retry-check.json screen.json queue-return.json identical.json previous-identical.json cue-overlap.json rerun.json museum-partial-results.json orbit.json drift.json manifest.json UX-Instinct-v2.10.6.zip'.split()]
for folder,items in [('actions','Model-AB.html Selection.html outline-check.json UX-Instinct-v2.10.zip dispatch-results.json dispatch-extra.json notes-results.json museum-results.json drift.json gallery-check.json'),('feedback','Replay.html UX-Instinct-v2.10.1.zip mark-2.png mark-3.png mark.json museum-partial-results.json drift.json manifest.json')]:
 files.extend(folder+'/'+name for name in items.split())
with tempfile.TemporaryDirectory() as tmp:
 tmp=Path(tmp)
 with zipfile.ZipFile(root/'UX-Instinct-Review-2.9.zip') as old,zipfile.ZipFile(tmp/target.name,'w',compression=8) as z:
  for name in old.namelist():
   if name!='README.txt':z.writestr(name,old.read(name))
  for name in files:z.write(root/name,name)
  z.writestr('README.txt','Extract everything first. Open Review-lab.html offline. Save votes before leaving each page. Read Evidence.md after voting. The latest skill is in handoff/UX-Instinct-v2.10.6.zip.')
  for n in z.namelist():assert not n.startswith('/') and '..' not in Path(n).parts
 with zipfile.ZipFile(tmp/target.name) as z:
  assert not z.testzip()
  for name in z.namelist():
   if name.endswith(('.html','.md','.txt','.json')):assert not re.search(rb'[A-Z]:[\\/]+Users|/home/|/Users/',z.read(name),re.I),name
  z.extractall(tmp)
 assert hashlib.sha256((tmp/'handoff/UX-Instinct-v2.10.6.zip').read_bytes()).hexdigest()==json.loads((tmp/'handoff/manifest.json').read_text())['archive']
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for w in [390,1280]:
   p=b.new_page(viewport=dict(width=w,height=860),offline=True)
   p.set_default_timeout(4200)
   errors=[]
   p.on('pageerror',lambda e:errors.append(str(e)[:120]))
   p.goto((tmp/'Review-lab.html').as_uri())
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
   links=p.locator('a').evaluate_all('a=>a.map(x=>x.getAttribute("href"))')
   assert len(links)==14 and all((tmp/n).is_file() for n in links)
   for n in links:
    if not n.endswith('.html'):continue
    p.goto((tmp/n).as_uri())
    if n=='Changes.html':continue
    if n.endswith('-tabs.html'):
     p.click('[data-v="B"]')
     with p.expect_download() as d:p.click('#download')
     assert d.value.path().read_text().strip().endswith('B,false')
     continue
    count=p.locator('#trial option').count()
    assert count=={'Review.html':10,'handoff/Replay.html':2,'labels/Model-AB.html':3,'actions/Model-AB.html':3}.get(n,1)
    p.click('#design button:last-child')
    p.click('#behavior button:nth-child(2)')
    p.click('#show')
    with p.expect_download() as d:p.click('#export')
    lines=d.value.path().read_text().splitlines()
    assert len(lines)==count+1 and lines[1].endswith('Tie,false,B,false'),lines[:2]
   assert not errors,errors
   print('passed',w,flush=True)
   p.close()
  b.close()
 target.write_bytes((tmp/target.name).read_bytes())
 print(target.stat().st_size,hashlib.sha256(target.read_bytes()).hexdigest())
