from verify import *
from press import marks,values
def check(b,w,url):
 p=b.new_page(offline=True,viewport=dict(width=w,height=860))
 p.set_default_timeout(4500)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)[:140]))
 p.goto(url)
 for i in range(p.locator('#trial option').count()):
  p.select_option('#trial',str(i))
  for j,label in enumerate('AB'):
   p.click('#solo'+label)
   key,arm=p.evaluate("j=>[records[index].id,j===sides[index]?'skill':'control']",j)
   trial,order=key.rsplit('-order',1)
   r=read(root/(trial+'-'+arm+'-recovery-'+order+'.json'))
   f=p.locator('iframe').nth(j).content_frame
   f.locator('textarea:visible').first.wait_for()
   assert values(f)==r['main'],(key,arm,w,values(f),r['main'])
   f.get_by_role('button',name=re.compile('history|versions',re.I)).first.click()
   p.wait_for_timeout(250)
   for x in f.locator('summary:visible').all()[:10]:
    if not x.evaluate('e=>e.parentElement.open'):x.click()
   text=f.locator('body').inner_text()
   actual=[m in text or r['main'][idx] for idx,m in enumerate(marks)]
   assert actual==r['seen'],(key,arm,w,actual,r['seen'])
   f.locator('body').evaluate("e=>e.dataset.prev='1'")
   p.click('[data-reopen="'+label+'"]')
   f.locator('body:not([data-prev]) textarea:visible').first.wait_for()
   assert values(f)==r['reopen'],(key,arm,w)
 assert not errors,errors
 p.close()
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  url=(root/'Conflict.html').as_uri()
  for w in (390,1280):
   check(b,w,url)
   print('Recovery OK',w)
  b.close()
