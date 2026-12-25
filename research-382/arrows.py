from rotate import *
from check import angles,delta,equal
def probe(p,f,r):
 n=f.stem
 p.wait_for_timeout(650)
 top(p,n)
 def snap(k):
  v=view(p,n,k,out/(n+'.arrow.'+k+'.jpg'))
  r[k]=v
  return angles(f,v)
 a=snap('start')
 grip=cfg[n].get('grip') or r['start']['blue']['grip']
 assert p.evaluate("([x,y])=>!!document.elementFromPoint(x,y)?.matches('#stage[role=application],#elevation-view,#installation-view') || !!document.elementFromPoint(x,y)?.closest('canvas,svg,[data-uxscene]')",grip)
 p.mouse.click(*grip)
 start=snap('picked')
 p.keyboard.down('ArrowRight')
 once=snap('once')
 for _ in range(4):p.keyboard.down('ArrowRight')
 p.keyboard.up('ArrowRight')
 held=snap('held')
 p.keyboard.press('Control+z');undo=snap('undo')
 p.keyboard.press('Control+Shift+z');redo=snap('redo')
 t=field(p,n,'chat')
 write(p,t,'Elm 346')
 t.press('ArrowLeft')
 p.keyboard.insert_text('x')
 r['text']=value(t)
 if 'sceneTab' in cfg[n]:act(p,n,'sceneTab')
 final=snap('typingView')
 r.update(pick=equal(a,start),step=delta(start[0],once[0]),heldStep=delta(start[0],held[0]),neighbors=all(equal(start[1:],v[1:]) for v in (once,held,undo,redo)),grouped=not equal(start,held) and equal(undo,start) and equal(redo,held),typing=equal(final,redo) and r['text']=='Elm 34x6')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n,c in cfg.items():
  f=out/(n+'.html')
  dest=f.with_suffix('.arrow')
  if c.get('broken') or dest.exists() or (len(sys.argv)>1 and not any(x in n for x in sys.argv[1:])):continue
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   try:probe(tab(),f,r)
   except Exception as e:r['issue']=str(e)[:150] or type(e).__name__
   dest.write_text(json.dumps(r))
   print(n,{k:v for k,v in r.items() if k!='source' and type(v)!=dict},flush=True)
 b.close()
