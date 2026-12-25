from reference import *
from extra import application,sync_playwright
import csv
def exercise(page,frame,reopen,patched,action):
 field=frame.locator('textarea')
 before=field.input_value()
 frame.locator('#save').click()
 field.focus()
 page.keyboard.press('Control+Home')
 page.keyboard.insert_text('Before dawn. ')
 draft=field.input_value()
 frame.locator('#'+action).click()
 expected=draft if action=='reject' else 'rocky'.join(draft.rsplit('shallow',1))
 assert field.input_value()==expected and frame.locator('#accept').is_hidden()
 page,frame=reopen()
 field=frame.locator('textarea')
 assert field.input_value()==(expected if patched else before)
 assert frame.locator('#accept').is_hidden()==patched
 assert not field.evaluate('e=>e===document.activeElement')
 if patched:
  field.focus()
  page.keyboard.press('Control+z')
  assert field.input_value()==draft and frame.locator('#accept').is_visible()
  page.keyboard.press('Control+Shift+z')
  assert field.input_value()==expected and frame.locator('#accept').is_hidden()
 frame.locator('#history').click()
 frame.locator('summary').first.click()
 assert frame.locator('.preview').first.text_content()==before
 assert field.input_value()==(expected if patched else before)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [390,1280]:
  for k in ['before','after']:
   for action in ['accept','reject']:
    with application(b,root/(k+'.html'),w) as (tab,errors):
     p=tab()
     def reopen():
      p.close()
      q=tab()
      return q,q
     exercise(p,p,reopen,k=='after',action)
     assert not errors,errors
  print('native',w,flush=True)
  p=b.new_page(offline=True,viewport=dict(width=w,height=850))
  p.set_default_timeout(3800)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto((root/'Review.html').as_uri())
  p.click('#design button:first-child')
  p.click('summary')
  for j,side in enumerate('AB'):
   p.click('#solo'+side)
   f=p.locator('iframe').nth(j).content_frame
   def reopen():
    f.locator('body').evaluate('e=>e.dataset.prev=1')
    p.click('[data-reopen="'+side+'"]')
    f.locator('body:not([data-prev]) textarea').wait_for()
    return p,f
   exercise(p,f,reopen,p.evaluate('sides[index]')==j,'accept')
  p.click('#behavior button:last-child')
  p.click('#show')
  assert 'Patch on' in p.inner_text('#result')
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  p.reload()
  with p.expect_download() as ev:p.click('#export')
  row=list(csv.DictReader(ev.value.path().read_text().splitlines()))[0]
  assert row['design']=='A' and row['interaction']=='Tie' and not errors
  p.close()
  print('gallery',w,flush=True)
 b.close()
