from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-337'))
from workflow import *
from movement import coords,point,settings,change
def snapshot(p,f,tag):
 p.wait_for_timeout(180)
 p.screenshot(path=lab/(f.stem+'.'+tag+'.jpg'),quality=80)
def focus(p):
 return p.evaluate("""()=>{let e=document.activeElement;while(e?.contentDocument?.activeElement)e=e.contentDocument.activeElement;return [e?.tagName,e?.id,e?.getAttribute('aria-label'),e?.isContentEditable||e?.matches('input:not([type=range]),textarea')]}""")
def drag(p,f,r):
 n=f.stem
 if 'stage' not in cfg[n] and 'chatTab' in cfg[n]:act(p,n,'chatTab')
 x,y=point(p,settings(n),'target')
 a=r['start']=coords(p,n)
 p.mouse.move(x,y);p.mouse.down();p.mouse.move(x-60,y+16,steps=10)
 r['held']=coords(p,n)
 assert change(a,r['held'],1),'drag missing'
 snapshot(p,f,'held')
 seen=[]
 for i in range(40):
  p.keyboard.press('Tab')
  el=focus(p)
  if el[0]=='BODY' and i>1:break
  seen.append(el)
  if el[-1] and el[0]=='TEXTAREA':break
 r['path']=seen
 r['target']=focus(p)
 r['tab']=coords(p,n)
 snapshot(p,f,'focus')
 p.keyboard.press('Escape')
 r['escape']=coords(p,n)
 p.mouse.move(x-88,y+10,steps=3);p.mouse.up()
 r['drop']=coords(p,n)
 snapshot(p,f,'drop')
 r['safe']=r['drop']==a
 r['typedTarget']=r['target'][0]=='TEXTAREA'
 p.reload(timeout=16000);p.wait_for_timeout(600)
 r['fresh']=coords(p,n)
 r['persistedWrong']=r['fresh']!=a
def undo(p,f,r):
 n=f.stem
 def text(k):
  t=field(p,n,k)
  t.click()
  return t
 def pair():
  return [value(text(k)) for k in ['note','chat']]
 initial=pair()
 r['initial']=initial
 for k,v in [('note','Fir 184 '),('chat','Oak 392')]:
  write(p,text(k),v)
 full=r['full']=pair()
 assert full==['Fir 184 '+initial[0],'Oak 392'+initial[1]],'typing'
 snapshot(p,f,'written')
 for step,key in [('undo','Control+z'),('redo','Control+Shift+z')]:
  t=text('note')
  p.keyboard.press(key);p.wait_for_timeout(320)
  r[step+'Focus']=focus(p)
  r[step]=pair()
  snapshot(p,f,step)
 r['isolated']=r['undo']==[initial[0],full[1]]
 r['roundtrip']=r['isolated'] and r['redo']==full
 r['otherChanged']=r['undo'][1]!=full[1]
 if 'stage' in cfg[n]:act(p,n,'stage')
 r['sceneAfter']=coords(p,n)
 r['sceneSafe']=r['sceneAfter']==r['sceneBefore']
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('show*.html')):
   if len(sys.argv)>1 and not any(k in f.stem for k in sys.argv[1:]):continue
   for fn in [drag,undo]:
    dest=lab/(f.stem+'.'+fn.__name__+'.json')
    if dest.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(source=matches(f)['output'],errors=errors)
     try:
      p=tab();p.wait_for_timeout(700)
      r['sceneBefore']=coords(p,f.stem)
      fn(p,f,r)
     except Exception as e:r['issue']=str(e)[:185] or type(e).__name__
     dest.write_text(json.dumps(r))
     print(f.stem,fn.__name__,{k:v for k,v in r.items() if type(v)==bool or k in ['target','errors','issue']},flush=True)
  b.close()
