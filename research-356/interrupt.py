from rotate import *
from check import angles,delta,equal
def probe(p,f,r):
 n=f.stem
 c=cfg[n]
 p.wait_for_timeout(640)
 top(p,n)
 p.evaluate("""()=>{window.__uxGestureJournal=[];for(const k of ['pointerdown','pointerup','keydown','focusin','focusout','lostpointercapture'])addEventListener(k,e=>window.__uxGestureJournal.push([k,e.key,e.target.tagName,e.target.id,e.isTrusted]),true)}""")
 def snap(k):
  v=r[k]=view(p,n,k,out/(n+'.interrupt.'+k+'.jpg'))
  v['focus']=p.evaluate('()=>[document.activeElement.tagName,document.activeElement.id]')
  return angles(f,v)
 a=snap('start')
 x=c['pivot']
 def drag(k,deg):
  grip=c.get('grip') if equal(a,angles(f,r[k])) else None
  grip=grip or r[k]['blue']['grip']
  assert p.evaluate('([x,y])=>document.elementFromPoint(x,y)?.tagName==="CANVAS"',grip)
  p.mouse.move(*grip);p.mouse.down()
  for j in range(1,13):p.mouse.move(*stroke(x,grip,deg*j/12))
  return grip
 drag('start',24)
 p.mouse.up()
 b=snap('first')
 p.keyboard.press('Control+z')
 u=snap('undone')
 g=drag('undone',-24)
 h=snap('drag')
 p.evaluate('()=>{window.originalFocus=document.activeElement}')
 p.keyboard.press('Tab')
 t=snap('tab')
 r['left']=p.evaluate('document.activeElement!==originalFocus')
 p.mouse.move(*stroke(x,g,-37))
 p.mouse.up()
 z=snap('late')
 p.evaluate('()=>{if(originalFocus.isConnected)originalFocus.focus({preventScroll:true})}')
 p.keyboard.press('Control+Shift+z')
 d=snap('redo')
 r['events']=p.evaluate('window.__uxGestureJournal')
 assert all(x[-1] for x in r['events'])
 r['moved']=delta(a[0],b[0])>8 and delta(u[0],h[0])>8
 r['undo']=equal(a,u)
 r['cancel']=r['moved'] and r['left'] and equal(t,u) and equal(z,u)
 r['redoOK']=r['cancel'] and r['undo'] and equal(d,b)
 p.reload(timeout=16000)
 p.wait_for_timeout(660)
 top(p,n)
 last=snap('reload')
 r['persist']=r['redoOK'] and equal(last,b)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n,c in cfg.items():
   f=out/(n+'.html')
   dest=f.with_suffix('.interrupt')
   if dest.exists() or c.get('broken') or (len(sys.argv)>1 and not any(x in n for x in sys.argv[1:])):continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=matches(f)['output'],errors=errors)
    try:probe(tab(),f,r)
    except Exception as e:r['issue']=str(e)[:180] or type(e).__name__
    dest.write_text(json.dumps(r))
    print(n,{k:v for k,v in r.items() if type(v)==bool or k in ['issue','errors']},flush=True)
  b.close()
