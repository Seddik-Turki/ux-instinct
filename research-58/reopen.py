from review import *
from playwright.sync_api import sync_playwright
def exercise(b,w):
 p=b.new_page(offline=True,viewport=dict(width=w,height=860))
 errors=[]
 p.on('pageerror',lambda e:errors.append((p.evaluate('records[index].id'),str(e)[:150])))
 p.set_default_timeout(4300)
 p.goto((root/'Review.html').as_uri())
 for i in range(p.locator('#trial option').count()):
  p.select_option('#trial',str(i))
  frames=[]
  for j,label in enumerate('AB'):
   p.click('#solo'+label)
   f=p.locator('iframe').nth(j).content_frame
   f.locator('body:has(button), body:has(canvas), body:has(textarea)').wait_for()
   f.locator('body').evaluate("""(e,label)=>{localStorage.namedSlot=label;sessionStorage.setItem('transient',label);localStorage.setItem('sample','mixed </script><i id=bad> '+label);e.dataset.previous='true'}""",label)
   frames.append(f)
  for j,label in enumerate('AB'):
   p.click('#solo'+label)
   p.click('[data-reopen="'+label+'"]')
   f=frames[j]
   try:p.wait_for_function("i=>document.querySelectorAll('iframe')[i].srcdoc.includes('mixed ')",arg=j)
   except Exception:
    print('reopen failed',i,label,errors,p.locator('#saved').inner_text(),f.locator('body').evaluate("e=>[document.title,e.dataset.previous,localStorage.getItem('sample'),localStorage.length]"),flush=True)
    raise
   f.locator('body:not([data-previous])').wait_for()
   assert f.locator('body').evaluate("e=>localStorage.getItem('sample')")=='mixed </script><i id=bad> '+label
   assert f.locator('body').evaluate("e=>sessionStorage.getItem('transient')") is None
   assert f.locator('body').evaluate("e=>Object.keys(localStorage).includes('namedSlot')&&localStorage.namedSlot") == label
   assert not f.locator('#bad').count()
   if not j:assert frames[1].locator('body').get_attribute('data-previous')=='true'
  p.click('#reset')
  for f in frames:
   f.locator('body:has(button), body:has(canvas), body:has(textarea)').wait_for()
   assert f.locator('body').evaluate("e=>localStorage.getItem('sample')") is None
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
 if p.locator('#trial option').count()>1:
  p.select_option('#trial','0')
  p.click('#next')
  assert p.locator('#trial').input_value()=='1'
 for pair,msg in errors:
  assert p.url.endswith('/Review.html') and any((root/'corrections'/(pair+'-'+arm)/'start.json').exists() and msg in read(root/'corrections'/(pair+'-'+arm)/'start.json')[str(w)]['errors'] for arm in ('control','skill')),errors
 if errors:print('Recorded original app startup errors',sorted(set(errors)))
 p.close()
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for w in [390,1280]:
   exercise(b,w)
   print('Reopen OK',w,flush=True)
  b.close()
