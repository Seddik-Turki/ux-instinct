from workflow import *
from collections import Counter
def exercise(tab,name,r):
 p=tab()
 p.wait_for_timeout(640)
 interact(p,'home',name)
 c=cfg[name]
 if 'orderTab' in c:interact(p,'orderTab',name)
 def order():return p.locator(c['titles']).evaluate_all("els=>els.map(e=>(e.value??e.innerText).trim())")
 initial=r['initial']=order()
 assert len(set(initial))>=2
 if 'keymove' not in c and 'move' not in c:
  r.update(reachable=False,moved=False,focus=False)
  return
 if 'openOrder' in c:interact(p,'openOrder',name)
 target=getloc(p,'keymove' if 'keymove' in c else 'move',name)
 r['reachable']=False
 for i in range(75):
  if target.evaluate("e=>e===document.activeElement"):
   r['reachable']=True
   break
  p.keyboard.press('Tab')
 if r['reachable']:
  for key in c.get('keyseq',['Enter']):p.keyboard.press(key)
  p.wait_for_timeout(650)
 end=r['end']=order()
 r['moved']=initial!=end and Counter(initial)==Counter(end)
 r['focusInfo']=p.evaluate("()=>{let a=document.activeElement;return [a.tagName,a.title,a.getAttribute('aria-label'),a.outerHTML.slice(0,200)]}")
 r['focus']=r['moved'] and p.evaluate("()=>document.activeElement!==document.body && document.hasFocus()")
 if r['moved']:
  p.close()
  q=tab()
  q.wait_for_timeout(710)
  interact(q,'home',name)
  p=q
  if 'orderTab' in c:interact(p,'orderTab',name)
  r['persisted']=order()==end
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name,c in cfg.items():
  if 'titles' not in c or (len(sys.argv)>1 and sys.argv[1] not in name):continue
  f=out/(name+'.html')
  dest=f.with_suffix('.keyboardMove')
  if dest.exists():continue
  matches(f)
  with application(b,f,1280) as (tab,errors):
   r=dict(source=sha(f.read_bytes()),errors=errors)
   try:exercise(tab,name,r)
   except Exception as ex:r['issue']=repr(ex)[:230]
   dest.write_text(json.dumps(r))
   print(name,r.get('moved'),r.get('focus'),r.get('issue'),flush=True)
 b.close()
