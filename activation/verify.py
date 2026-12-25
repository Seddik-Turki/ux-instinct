"""Cross-check provenance, HTML, raw scores, controls and installation inputs."""
from pathlib import Path
from analyze import *
from playwright.sync_api import sync_playwright
def verify():
 rows=load()
 assert len(rows)==106
 ids=set()
 for r in rows:
  key=(r['task'],r['arm'],r['block'])
  assert key not in ids
  ids.add(key)
 for task in ['dashboard','viewer','editor','landing']:
  rs=[r for r in rows if r['task']==task and r['host']=='both']
  assert len({r['prompt'] for r in rs})==1
  assert set(r['mode'] for r in rs)=={'none','old','skill','project'}
 assert len(set(r['prompt'] for r in rows if r['host']=='bare'))==1
 assert len(list((A/'runs').rglob('*.js')))==len(list((A/'scores').rglob('*.json')))==106
 assert len(list(csv.DictReader((A/'scores.csv').open())))==106
 assert read(A/'preflight.json')['jobs']==read(A/'lock.json')['jobs']
 body=(A/'package'/package.NAME/'SKILL.md').read_text().split('# UX Instinct',1)[1]
 assert body==bundle.build().split('# UX Instinct',1)[1]
 assert body.strip() in (A/'package/project.md').read_text()
 meta=read(A/'probes.json')
 assert [r['mode'] for r in meta if r['verified_label']]==['project']
 with sync_playwright() as pw:
  browser=pw.chromium.launch(channel='chrome')
  p=browser.new_page()
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto((A/'Report.html').resolve().as_uri())
  for w in [1280,390]:
   p.set_viewport_size(dict(width=w,height=860))
   assert p.evaluate('document.documentElement.scrollWidth')==w
   assert p.locator('#all tbody tr').count()==10
   assert p.locator('#media tbody tr').count()==12
   assert p.locator('#cases tbody tr').count()==9
   for key in ['passed','revised']:
    p.select_option('#metric',key)
    for arm in ['bare','discovery','original','matched','hosts']:
     p.select_option('#baseline',arm)
     totals=[sum(r[key] for r in rows if r['arm']==a and r['task']=='dashboard') for a in [arm,'auto']]
     assert p.locator('#summary strong').all_text_contents()[:2]==[f'{100*v/45:.1f}%' for v in totals]
   p.select_option('#metric','passed')
   if w==1280:
    p.screenshot(path=str(A/'preview.png'),clip=dict(x=0,y=0,width=1280,height=840))
  assert not errors,errors
  browser.close()
 print('Verified 106 prompt and output hashes, 4 same-prompt comparisons, package content, dashboard controls and report layouts.')
if __name__=='__main__':verify()
