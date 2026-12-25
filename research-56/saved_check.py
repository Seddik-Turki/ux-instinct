from verify import *
from preview import flags,visible,primary
from delivery import inspect_versions as inspect
def check(b,w,url):
 p=b.new_page(offline=True,viewport=dict(width=w,height=860))
 p.set_default_timeout(4500)
 p.goto(url)
 for i in range(p.locator('#trial option').count()):
  p.select_option('#trial',str(i))
  for j,label in enumerate('AB'):
   p.click('#solo'+label)
   key,arm=p.evaluate("j=>[records[index].id,j===sides[index]?'skill':'control']",j)
   trial,order=key.rsplit('-',1)
   path=root/(trial+'-'+arm+'-actions.json')
   r=read(path if path.exists() else old/path.name)['1280']['competing'][order]
   f=p.locator('iframe').nth(j).content_frame
   f.locator('textarea:visible').first.wait_for()
   before=primary(f)
   assert flags(before)==r['initial'],(key,arm,w,flags(before),r['initial'])
   inspect(f)
   p.wait_for_timeout(1400)
   actual=flags(visible(f))
   assert actual==r['seen'],(key,arm,w,actual,r['seen'])
   f.locator('body').evaluate("e=>e.dataset.prev='1'")
   p.click('[data-reopen="'+label+'"]')
   f.locator('body:not([data-prev]) textarea:visible').first.wait_for()
   assert (primary(f)==before)==r['unchanged'],(key,arm,w)
 p.close()
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  url=(root/'Conflict.html').as_uri()
  for w in [390,1280]:
   check(b,w,url)
   print(w,'saved',len(test(b,w,url)),flush=True)
  b.close()

