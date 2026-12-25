from verify import *
from margin import edit,value
def recovery(b,w,url):
 p=b.new_page(offline=True,viewport=dict(width=w,height=860))
 p.set_default_timeout(5500)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)[:140]))
 p.goto(url)
 for i in range(p.locator('#trial option').count()):
  p.select_option('#trial',str(i))
  for j,label in enumerate('AB'):
   p.click('#solo'+label)
   f=p.locator('iframe').nth(j).content_frame
   key,side=p.evaluate('([i,j])=>[records[i].id,sides[i]===j?"skill":"control"]',[i,j])
   stem,order=key.rsplit('-',1)
   r=read(root/f'{stem}-{side}-{order}-snapshot.json')
   f.locator('textarea:visible,[contenteditable=true]:visible').first.wait_for()
   def get():
    text=value(edit(f))
    return [k in text for k in ('Amber 236','Basil 574')]
   assert get()==r['after_close'],(key,side,w,get(),r['after_close'])
   f.locator('body').evaluate("e=>e.dataset.prev='1'")
   p.click('[data-reopen="'+label+'"]')
   f.locator('body:not([data-prev])').wait_for()
   assert get()==r['after_close'],(key,side,w,get())
   btn=f.get_by_role('button',name=__import__('re').compile('conflict copy',__import__('re').I))
   if btn.count():
    active=get()
    btn.first.click()
    assert all(a or b for a,b in zip(active,get()))
 assert not errors,errors
 p.close()
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for w in (390,1280):
   url=(root/'After-Reopen.html').as_uri()
   recovery(b,w,url)
   print('Storage and ballots',w,len(test(b,w,url)),flush=True)
  b.close()
