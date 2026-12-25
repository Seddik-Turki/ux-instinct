from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-382').resolve()))
from rotate import *
from check import angles
from concurrent.futures import ThreadPoolExecutor
folder=Path('captures')
folder.mkdir(exist_ok=True)
modes=['held','empty']
stages=['writing','focused','action','undo','redo','texts']
draft='Check the pivot spacing.'
paste='Cast brass and enamel. '
def trial(tab,f,mode,r):
 n=f.stem;c=cfg[n]
 p=tab();p.wait_for_timeout(790)
 p.set_default_timeout(5500)
 def image(k):
  r['images'][k]=sha(p.screenshot(path=folder/(n+'.'+mode+'.'+k+'.jpg'),quality=78))
 def text():
  return [value(loc(p,n,k)) for k in ['note','chat']]
 t=field(p,n,'note')
 orig=value(t)
 write(p,t,paste);write(p,field(p,n,'chat'),draft)
 wanted=r['wanted']=[paste+orig,draft]
 assert text()==wanted
 image('writing')

 t=p.locator({'show1-sol-nudge':'button.reading','show2-sol-nudge':'button.angle','show2-astra-nudge':'.angle-control[role=slider]'}.get(n,'input[type=range]')).first
 assert t.is_visible()
 t.evaluate("e=>e.scrollIntoView({block:'center'})")
 if t.evaluate("e=>e.tagName")=='BUTTON':t.click()
 else:t.focus()
 p.evaluate("()=>{window.rec=[];for(const k of ['keydown','keyup','input'])window.addEventListener(k,e=>rec.push([e.type,e.isTrusted,e.target.id||e.target.tagName,e.key||'',e.repeat]),true)}")
 def snap(k):
  p.wait_for_timeout(270)
  d=view(p,n,k,None)
  r[k]=dict(angles=angles(f,d),text=text(),scroll=p.evaluate('scrollY'),focus=p.evaluate("document.activeElement.id||document.activeElement.tagName"))
  image(k)

 snap('focused')
 if mode=='held':
  for j in range(5):
   p.keyboard.down('ArrowRight');p.wait_for_timeout(85)
  p.keyboard.up('ArrowRight')
 snap('action')
 p.keyboard.press('Control+z')
 snap('undo')
 p.keyboard.press('Control+Shift+z')
 snap('redo')
 r['events']=p.evaluate('rec')
 loc(p,n,'chat').evaluate("e=>e.scrollIntoView({block:'center'})")
 snap('texts')
def run(a):
 n,mode=a;f=out/(n+'.html')
 path=folder/(n+'.'+mode+'.json')
 if path.exists():return
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],mode=mode,images={},errors=errors)
   try:trial(tab,f,mode,r)
   except Exception as e:r['issue']=repr(e)[:210]
   path.write_text(json.dumps(r))
   print(n,mode,r.get('issue'),errors,r.get('left'),r.get('focusBack'),[r[k]['angles'][0] for k in stages[1:9] if k in r],flush=True)
  b.close()
if __name__=='__main__':
 with ThreadPoolExecutor(3) as pool:list(pool.map(run,[(n,m) for m in modes for n in cfg if not sys.argv[1:] or n in sys.argv[1:]]))
