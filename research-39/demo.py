from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
s=(root/'demo.template.html').read_text(encoding='utf8').replace('__MERGE__',(root/'merge.js').read_text(encoding='utf8'))
s=s.replace("const locks=navigator.locks||fallback;","""const locks=navigator.locks||fallback;
let activeSaves=0;
function busy(delta){
 activeSaves+=delta;
 for(const id of ['reset','separate','overlap','reload'])$(id).disabled=activeSaves>0;
}""").replace("save.disabled=true;","save.disabled=true;busy(1);").replace("save.disabled=false","save.disabled=false;busy(-1)").replace("slot.state.dataset.dirty='false'","slot.state.dataset.dirty='false'")
dest=root/'Recovery.html'
dest.write_text(s,encoding='utf8')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in (390,1280):
  p=b.new_page(offline=True,viewport=dict(width=w,height=920))
  p.set_default_timeout(3300)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.on('dialog',lambda d:d.accept())
  p.goto(dest.as_uri())
  def save(i):
   p.get_by_role('button',name='Save tab '+str(i)).click()
   p.locator("#reload:enabled").wait_for()
  for first in (1,2):
   p.click('#separate')
   save(first)
   save(3-first)
   p.click('#reload')
   p.reload()
   text=p.inner_text('#saved')
   assert text.startswith('Warm the pan.') and text.endswith('Serve immediately.')
   p.click('#overlap')
   save(first)
   save(3-first)
   save(3-first)
   p.click('#reload')
   p.reload()
   terms=['walnut oil','sesame oil']
   assert terms[first-1] in p.inner_text('#saved')
   assert p.locator('#copies pre').count()==1 and terms[2-first] in p.inner_text('#copies pre')
   p.get_by_role('button',name='Open in tab 1').click()
   assert terms[2-first] in p.input_value('#draft0')
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  p.click('#reset')
  p.fill('#draft0','Retry 851')
  p.evaluate("""()=>{window.restore=Storage.prototype.setItem;Storage.prototype.setItem=()=>{throw Error('write failure')}}""")
  save(1)
  assert p.input_value('#draft0')=='Retry 851' and p.inner_text('#message')
  p.evaluate("()=>{Storage.prototype.setItem=window.restore}")
  save(1)
  p.reload()
  assert p.input_value('#draft0')=='Retry 851'
  p.click('#reset')
  p.click('#separate')
  p.screenshot(path=root/f'sample{w}.png')
  assert not errors,errors
  print('Passed',w,flush=True)
  p.close()
 b.close()

