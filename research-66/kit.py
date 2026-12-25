from score import *
import zipfile
assert len(rows)==16 and len(cross)==8
assert all(r['intentional'] and r['enter'] and r['line'] and r['ime'] for r in rows)
assert all(r['once'] and r['queued'] and r['statusCleared'] and r['otherDraft'] for r in rows if r['condition']!='control')
assert len({r['prompt'] for r in rows})==1
assert all(r['safe'] and r['scheduled'] for r in cross if r['condition']=='revised')
dest=root/'Relay-Review-66.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
 for k in 'Start.html Review.html Compare.html Replay.html Retry.html README.md checks.csv tabs.csv candidate.md protocol.md'.split():z.write(root/k,k)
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
  for i in range(4):
   p.locator('nav a').nth(i).click()
   assert p.locator('#trial option').count()==[2,2,3,2][i]
   p.locator('iframe').first.content_frame.locator('button').first.wait_for(state='attached',timeout=4000)
   p.go_back()
  print(w,'verified')
 b.close()
print(dest.stat().st_size,sha(dest.read_bytes()))
