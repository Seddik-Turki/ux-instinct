from loomcheck import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted((root/'valid').glob('loom-*.html')):
  dest=f.with_suffix('.keys')
  if dest.exists() or not f.with_suffix('.json').exists():continue
  results={}
  for w in (390,1280):
   r=results[w]={}
   try:
    with application(b,f,w) as (tab,errors):
     p=tab()
     r['errors']=errors
     x=field(p)
     for i,flags in enumerate([dict(isComposing=True,keyCode=13),dict(isComposing=False,keyCode=229)]):
      token='Ash '+str(i+234)
      x.fill(token)
      prevented=x.evaluate("""(e,props)=>!e.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',code:'Enter',bubbles:true,cancelable:true,...props}))""",flags)
      p.wait_for_timeout(100)
      r['ime'+str(i)]=x.input_value()==token and token not in body(p) and not prevented
     r['overflow']=p.evaluate('document.documentElement.scrollWidth>innerWidth')
     x.fill('Flax 638')
     x.press('Enter')
     p.wait_for_timeout(180)
     r['plain']=body(p).count('Flax 638')==1 and not x.input_value()
     r['lines']=x.input_value().count('\n')
   except Exception as e:r['unclear']=str(e)[:100]
  dest.write_text(json.dumps(results,indent=2))
  print(f.stem,results[390],flush=True)
 b.close()
