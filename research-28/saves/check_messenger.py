from messenger import *
from cue import view
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in (390,1280):
  p=b.new_page(offline=True,viewport=dict(width=w,height=860))
  p.set_default_timeout(3200)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:130]))
  p.goto((root/'Cue-tabs.html').as_uri())
  for x in 'ab':
   p.click('#'+x)
   g=p.locator('article:visible')
   for cancel in [False,True]:
    p.click('#reset')
    a,d=[g.locator('iframe').nth(j).content_frame for j in range(2)]
    view(a,'Stage')
    a.locator('#draft').fill('Lights up')
    a.locator('#scheduleToggle').click()
    a.locator('#submit').click()
    saved=g.locator('aside')
    saved.filter(has_text='Lights up').wait_for()
    if cancel:
     g.get_by_role('button',name='Reopen tab 2').click()
     p.wait_for_timeout(360)
     view(a,'Scheduled')
     a.locator('[data-cancel]').first.click()
     saved.filter(has_text='Scheduled · 0').wait_for()
    view(d,'Sound')
    d.locator('#draft').fill('Ready 793')
    d.locator('#submit').click()
    saved.filter(has_text='Ready 793').wait_for()
    print(w,x,cancel,'Lights up' in saved.inner_text(),flush=True)
  p.click('[data-v="B"]')
  p.click('#reveal')
  with p.expect_download() as d:p.click('#download')
  assert d.value.path().read_text().endswith('B,false')
  assert not errors,errors
  print(p.locator('[role=status]').inner_text())
  p.close()
 b.close()
