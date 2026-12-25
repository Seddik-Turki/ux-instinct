from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-382').resolve()))
from rotate import *
from check import angles
from concurrent.futures import ThreadPoolExecutor
folder=Path('refocus')
folder.mkdir(exist_ok=True)
modes=['tab']
stages=['writing','initial','first','undo','moving','interrupted','late','released','redo','texts','reopen']
draft='Check the pivot spacing.'
paste='Cast brass and enamel. '
def trial(tab,f,mode,r):
 n=f.stem;c=cfg[n].copy()
 if n.endswith('astra-control'):
  for k in ['pivot','grip']:c[k]=[c[k][0],c[k][1]+118]
 p=tab();p.wait_for_timeout(790)
 p.set_default_timeout(5500)
 if mode=='away':
  q=p.context.new_page()
  for z in [p,q]:
   p.context.new_cdp_session(z).send('Emulation.setFocusEmulationEnabled',dict(enabled=False))
  p.bring_to_front()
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
 p.evaluate('scrollTo(0,0)')
 p.wait_for_timeout(350)
 top(p,n)
 p.wait_for_timeout(320)
 p.evaluate("""()=>{window.rec=[];for(const k of ['blur','focus','visibilitychange','pointerdown','pointerup','pointercancel','lostpointercapture','keydown'])window.addEventListener(k,e=>rec.push([e.type,e.isTrusted,e.target===window?'window':e.target.id||e.target.tagName,e.key||'',document.hasFocus(),document.hidden]),true)}""")
 def snap(k):
  p.wait_for_timeout(270)
  d=view(p,n,k,None)
  r[k]=dict(angles=angles(f,d),text=text(),scroll=p.evaluate('scrollY'),focus=p.evaluate("document.activeElement.id||document.activeElement.tagName"))
  image(k)
 def move(g,a):
  x,y=stroke(c['pivot'],g,a)
  p.mouse.move(x,y,steps=14)
 def down(g):
  p.mouse.move(*g);p.mouse.down()
 snap('initial')
 grip=c['grip'];down(grip);move(grip,20);p.mouse.up()
 snap('first')
 p.keyboard.press('Control+z')
 snap('undo')
 actual=r['undo']['angles'][0]-r['initial']['angles'][0]
 g=stroke(c['pivot'],grip,actual)
 r['grip']=g
 r['before']=p.evaluate('rec.length')
 down(g);move(g,28);snap('moving')
 p.evaluate('window.priorTarget=document.activeElement')
 if mode=='away':
  q.bring_to_front();q.wait_for_timeout(530)
  r['away']=p.evaluate('[document.hasFocus(),document.hidden]')
  p.bring_to_front()
 elif mode=='tab':p.keyboard.press('Tab')
 else:p.keyboard.press('Escape')
 snap('interrupted')
 r['left']=p.evaluate('document.activeElement!==window.priorTarget')
 move(g,37);snap('late')
 p.mouse.up();snap('released')
 if mode=='tab' and r['left']:p.keyboard.press('Shift+Tab')
 r['focusBack']=p.evaluate('document.activeElement===window.priorTarget')
 r['stageFocus']=p.evaluate("!!document.activeElement.closest('[data-scene]')")
 r['focusId']=p.evaluate('document.activeElement.id')
 if (r['focusBack'] or r['stageFocus']) and r['undo']['text']==wanted and abs(r['undo']['angles'][0]-r['initial']['angles'][0])<=1:
  p.keyboard.press('Control+Shift+z');r['redoKey']=True
 snap('redo')
 p.evaluate('scrollTo(0,document.documentElement.scrollHeight)');p.wait_for_timeout(230)
 r['observed']=text()
 image('texts')
 r['events']=p.evaluate('rec')
 p.reload(timeout=15000);p.wait_for_timeout(900)
 r['reopen']=[value(field(p,n,k)) for k in ['note','chat']]
 p.evaluate('scrollTo(0,document.documentElement.scrollHeight)');p.wait_for_timeout(230)
 image('reopen')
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
 with ThreadPoolExecutor(2) as pool:list(pool.map(run,[(n,m) for m in modes for n in cfg if not sys.argv[1:] or n in sys.argv[1:]]))
