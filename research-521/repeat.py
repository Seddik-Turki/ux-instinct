import sys
from pathlib import Path
sys.path.insert(0,str(Path('../research-518').resolve()))
from chatcheck import *
import common,extra
exec(common.source.replace('timeout=16000','timeout=180000'),vars(extra))
pin=Path('follow.js').read_text()
with browser() as b:
 for n,_,_,_,file,r in jobs():
  if n==515:continue
  key=f'{n}-{file.stem}-resize'
  old=read(dest/(key+'.json'))
  if old['2']['bottomGap']<12:continue
  out=Path('repeat-'+key+'.json')
  if out.exists():continue
  with extra.application(b,file,390) as (tab,errors):
   p=tab();p.bring_to_front();p.wait_for_timeout(700);p.set_default_timeout(3000)
   p.set_viewport_size(dict(width=390,height=844));p.wait_for_timeout(400)
   p.wait_for_timeout(1100)
   def layout():return p.evaluate("()=>Array.from(document.body.querySelectorAll('*'),e=>e.getBoundingClientRect().toJSON())")
   before=layout()
   initial=p.screenshot(animations='disabled')
   p.evaluate(pin)
   p.wait_for_timeout(150)
   data=dict(layout=layout()==before,unchanged=p.screenshot(animations="disabled")==initial,source=sha(file.read_bytes()),patch=sha(pin.encode()),errors=errors)
   typein(p,draft)
   def resize(w,h):
    p.set_viewport_size(dict(width=w,height=h));p.wait_for_timeout(600)
   for i,(w,h) in enumerate([(390,844),(390,430),(680,360),(390,844)]):
    resize(w,h)
    data[str(i)]=field(p).evaluate("e=>[e===document.activeElement,e.selectionStart===e.value.length,e.scrollHeight-e.clientHeight-e.scrollTop]")
    assert value(p)==draft
    p.screenshot(path=f'repeat-{key}.{i}.jpg',quality=85)
   resize(680,360);p.mouse.click(*center(button(p)));p.wait_for_timeout(650)
   data['sent']=[value(p)=='',p.locator('body').inner_text().count('Bring two stands')]
   long='one line\n'*12+'Last word'
   resize(390,844);typein(p,draft);resize(390,430);resize(680,360)
   data['second']=field(p).evaluate("e=>[e===document.activeElement,e.selectionStart===e.value.length,e.scrollHeight-e.clientHeight-e.scrollTop]")
   assert value(p)==draft
   typein(p,long)
   for name,js in [('manual','e.scrollTop=0'),('selection','e.setSelectionRange(2,6);e.scrollTop=0'),('earlier','e.setSelectionRange(4,4);e.scrollTop=0')]:
    resize(390,844);field(p).evaluate('e=>{'+js+'}');p.wait_for_timeout(300);resize(680,360)
    data[name]=field(p).evaluate('e=>[e.scrollTop,e.selectionStart,e.selectionEnd,e.scrollHeight-e.clientHeight]')
    assert value(p)==long
   out.write_text(json.dumps(data));print(key,data,flush=True)

