from experiment import *
from dualtab import primary,flags,visible
import csv
def exercise(b,w):
 p=b.new_page(offline=True,viewport=dict(width=w,height=860))
 p.set_default_timeout(4500)
 p.goto((here/'Compare.html').as_uri())
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)[:140]))
 for i in [0,1]:
  p.select_option('#trial',str(i))
  assert not p.inner_text('#result')
  p.click('#design button:last-child')
  for j,label in enumerate('AB'):
   p.click('#solo'+label)
   alt=p.evaluate('sides[index]')==j
   f=p.locator('iframe').nth(j).content_frame
   before=primary(f)
   assert sum(flags(before))==1
   f.get_by_role('button',name='Conflict · Tale 01').first.press('Enter')
   shown=f.locator('dialog[open] pre').inner_text()
   assert sum(flags(shown))==1 and (shown!=before)==alt
   f.get_by_role('button',name='Close preview').press('Enter')
   f.locator('body').evaluate("e=>e.dataset.old='1'")
   p.click('[data-reopen="'+label+'"]')
   f.locator('body:not([data-old]) textarea:visible').first.wait_for()
   assert primary(f)==before
  p.click('#behavior button:last-child')
  p.click('#show')
  assert 'Intervention on' in p.inner_text('#result')
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
 with p.expect_download() as dl:p.click('#export')
 rows=list(csv.DictReader(dl.value.path().read_text().splitlines()))
 assert len(rows)==2 and all(r['intervention'] in ['A','B'] and r['interaction_after_reveal']=='false' for r in rows)
 assert not errors,errors
 print(w,'both orderings and exports passed',flush=True)
 p.close()
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [390,1280]:exercise(b,w)
 b.close()
