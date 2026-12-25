from spatial import *
def verify(p,r):
 def fs():return p.evaluate('!!document.fullscreenElement')
 c=canvas(p)
 c.focus()
 # An actual gesture provides activation before dispatching synthetic repeat and composition events.
 c.press('ArrowRight')
 p.wait_for_timeout(220)
 for k,v in [('repeat',dict(repeat=True)),('composing',dict(isComposing=True)),('modifier',dict(altKey=True))]:
  c.evaluate("""(c,state)=>c.dispatchEvent(new KeyboardEvent('keydown',{key:'f',code:'KeyF',cancelable:true,bubbles:true,...state}))""",v)
  p.wait_for_timeout(310)
  r[k]=fs()
  if fs():p.evaluate('document.exitFullscreen()');p.wait_for_timeout(400)
 btn=button(p,'#full','full')
 btn.click()
 p.wait_for_timeout(690)
 if not fs():r['unavailable']=True;return
 r['target']=p.evaluate("document.fullscreenElement.tagName")
 r['exitControl']=btn.evaluate("e=>{let b=e.getBoundingClientRect();return document.fullscreenElement.contains(e)&&e.contains(document.elementFromPoint(b.x+b.width/2,b.y+b.height/2))}")
 try:
  pt=dial(p)
  p.mouse.click(*pt[:2])
  p.wait_for_timeout(360)
  r['active']=active(p)
 except Exception as e:r['review']=str(e)[:90]
 p.evaluate('document.exitFullscreen()')
 p.wait_for_timeout(390)
 r['after']=btn.inner_text()
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('orbit-*.html')):
  matches(f)
  dest=f.with_suffix('.viewport')
  if dest.exists():continue
  allrows={}
  for w in (390,1280):
   r=allrows[w]={}
   with application(b,f,w) as (tab,errors):
    r['errors']=errors
    verify(tab(),r)
   print(f.stem,w,r,flush=True)
  dest.write_text(json.dumps(allrows,indent=2))
 b.close()
