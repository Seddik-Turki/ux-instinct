from verify import *
from preview import preview
from collision import flags,value,edit
def check(b,w,url):
 p=b.new_page(offline=True,viewport=dict(width=w,height=860))
 p.set_default_timeout(5000)
 p.goto(url)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 for i in range(p.locator('#trial option').count()):
  p.select_option('#trial',str(i))
  for j,label in enumerate('AB'):
   p.click('#solo'+label)
   key,arm=p.evaluate("j=>[records[index].id,j===sides[index]?'skill':'control']",j)
   trial,order=key.rsplit('-',1)
   r=read(root/(trial+'-'+arm+'-'+order+'-collision.json'))
   f=p.locator('iframe').nth(j).content_frame
   def view():
    f.locator('textarea:visible,[contenteditable=true]:visible').first.wait_for()
    return flags(value(edit(f)))
   assert view()==r['initial'],(trial,arm,w,view())
   if r['control']=='preview':
    observed=preview(f)
    assert observed==r['opened'],(trial,w,observed,r['opened'])
    p.wait_for_timeout(1450)
   elif r['control']=='select':
    sel=f.locator('select:visible').filter(has=f.locator('option',has_text=__import__('re').compile('copy|conflict|recover|revision',__import__('re').I))).first
    sel.select_option(index=1)
    p.wait_for_timeout(1400)
    assert view()==r['opened'],(trial,arm,w,view())
   elif r['control']=='button':
    f.get_by_role('button',name=__import__('re').compile('copy|conflict|recover|alternate',__import__('re').I)).first.click()
    p.wait_for_timeout(1400)
    assert view()==r['opened']
   f.locator('body').evaluate("e=>e.dataset.prev='1'")
   p.click('[data-reopen="'+label+'"]')
   f.locator('body:not([data-prev])').wait_for()
   assert view()==r['reopened'],(trial,arm,w,view(),r['reopened'])
 assert not errors,errors
 p.close()
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 url=(root/'Conflict.html').as_uri()
 for w in (390,1280):
  check(b,w,url)
  print(w,'recovered',len(test(b,w,url)),flush=True)
 b.close()
